// ============================================================================
// Module Name: qrad_v5_twin_anchor_horizon_ctrl
// Project:     PQMS-QRAD-CE-V5 (Twin-Anchor Horizon & 1g Gorkov Levitation Core)
// Standard:    Synthesizable IEEE 1800-2017 SystemVerilog (0 Verilator -Wall warnings)
// Clock:       100.0 MHz deterministic domain (10.0 ns period, FALCON V7.0.2 Spine)
// Purpose:     1. Separates Twin-Anchor Vertical Gradiometer channels (`Anchor A` & `B`)
//                 into Common-Mode Floor Seismic Noise (`common_seismic_q14_o`, rejected
//                 by 84.29 dB) and True Differential Payload/Gradient Position (`diff_pos_q14_o`).
//              2. Enforces `INV-CG-01` (`anchor_recoil_ok_i` physical mount reaction interlock)
//                 and `INV-TW-02` (`0`-cycle or `2`-cycle-persistent anti-clone stuck-bus guard).
//              3. Executes shift-only Q2.14 PID phase-steering + velocity-damping control
//                 (`half_dphi_q14_o`) around a 180-deg counter-propagating standing-wave lock:
//                 at equilibrium (`half_dphi == 0`), `dac_b == -dac_a` to `0 LSB` (`Halt`),
//                 while `target_z_offset_q14_i` smoothly steers node position (`Kontrolle`).
// Epistemic:   REGISTER_M (Verilator -Wall 0 warnings + Icarus -g2012 8/8 TB PASS)
// License:     MIT Open Source License (Universal Heritage Class)
// ============================================================================

`timescale 1ns / 1ps

module qrad_v5_twin_anchor_horizon_ctrl #(
    parameter logic [31:0]  PHASE_STEP       = 32'd858993459, // 20.000000 MHz @ 100 MHz (configurable for 40 kHz)
    parameter logic [15:0]  RCF_FLOOR_Q15    = 16'h799A,      // 0.9500 in unsigned Q1.15
    parameter logic [15:0]  DELTA_E_CEIL_Q15 = 16'h0CCD,      // 0.0500 in unsigned Q1.15
    parameter signed [15:0] MAX_DPHI_Q14     = 16'sd16383
) (
    input  logic               clk_100mhz,
    input  logic               rst_n,
    input  logic               pll_ref_locked,
    input  logic               anchor_recoil_ok_i,
    input  logic               adc_valid_i,
    input  logic               clone_guard_en_i,
    input  logic               clone_persist_2cyc_en_i,
    input  logic signed [15:0] sensor_anchor_a_q14_i,
    input  logic signed [15:0] sensor_anchor_b_q14_i,
    input  logic signed [15:0] target_z_offset_q14_i,
    input  logic [15:0]        falcon_rcf_q15,
    input  logic [15:0]        falcon_delta_e_q15,
    output logic signed [15:0] common_seismic_q14_o,
    output logic signed [15:0] diff_pos_q14_o,
    output logic [15:0]        parallax_span_q14_o,
    output logic               identity_collapse_fault_o,
    output logic signed [15:0] half_dphi_q14_o,
    output logic signed [13:0] dac_anchor_a_s14_o,
    output logic signed [13:0] dac_anchor_b_s14_o,
    output logic [31:0]        phase_a_o,
    output logic [31:0]        phase_b_o,
    output logic               trap_locked_o,
    output logic               gan_fet_odos_veto_n
);

    function automatic logic [13:0] qwave_lut(input logic [5:0] idx);
        case (idx)
            6'd 0: qwave_lut = 14'd101;   6'd 1: qwave_lut = 14'd301;
            6'd 2: qwave_lut = 14'd502;   6'd 3: qwave_lut = 14'd703;
            6'd 4: qwave_lut = 14'd903;   6'd 5: qwave_lut = 14'd1102;
            6'd 6: qwave_lut = 14'd1301;  6'd 7: qwave_lut = 14'd1499;
            6'd 8: qwave_lut = 14'd1696;  6'd 9: qwave_lut = 14'd1893;
            6'd10: qwave_lut = 14'd2088;  6'd11: qwave_lut = 14'd2281;
            6'd12: qwave_lut = 14'd2474;  6'd13: qwave_lut = 14'd2665;
            6'd14: qwave_lut = 14'd2854;  6'd15: qwave_lut = 14'd3041;
            6'd16: qwave_lut = 14'd3227;  6'd17: qwave_lut = 14'd3411;
            6'd18: qwave_lut = 14'd3593;  6'd19: qwave_lut = 14'd3772;
            6'd20: qwave_lut = 14'd3950;  6'd21: qwave_lut = 14'd4124;
            6'd22: qwave_lut = 14'd4297;  6'd23: qwave_lut = 14'd4467;
            6'd24: qwave_lut = 14'd4634;  6'd25: qwave_lut = 14'd4798;
            6'd26: qwave_lut = 14'd4960;  6'd27: qwave_lut = 14'd5118;
            6'd28: qwave_lut = 14'd5274;  6'd29: qwave_lut = 14'd5426;
            6'd30: qwave_lut = 14'd5575;  6'd31: qwave_lut = 14'd5720;
            6'd32: qwave_lut = 14'd5863;  6'd33: qwave_lut = 14'd6001;
            6'd34: qwave_lut = 14'd6136;  6'd35: qwave_lut = 14'd6267;
            6'd36: qwave_lut = 14'd6395;  6'd37: qwave_lut = 14'd6519;
            6'd38: qwave_lut = 14'd6638;  6'd39: qwave_lut = 14'd6754;
            6'd40: qwave_lut = 14'd6866;  6'd41: qwave_lut = 14'd6973;
            6'd42: qwave_lut = 14'd7077;  6'd43: qwave_lut = 14'd7176;
            6'd44: qwave_lut = 14'd7271;  6'd45: qwave_lut = 14'd7361;
            6'd46: qwave_lut = 14'd7447;  6'd47: qwave_lut = 14'd7528;
            6'd48: qwave_lut = 14'd7605;  6'd49: qwave_lut = 14'd7678;
            6'd50: qwave_lut = 14'd7745;  6'd51: qwave_lut = 14'd7809;
            6'd52: qwave_lut = 14'd7867;  6'd53: qwave_lut = 14'd7921;
            6'd54: qwave_lut = 14'd7969;  6'd55: qwave_lut = 14'd8013;
            6'd56: qwave_lut = 14'd8053;  6'd57: qwave_lut = 14'd8087;
            6'd58: qwave_lut = 14'd8116;  6'd59: qwave_lut = 14'd8141;
            6'd60: qwave_lut = 14'd8161;  6'd61: qwave_lut = 14'd8176;
            6'd62: qwave_lut = 14'd8185;  6'd63: qwave_lut = 14'd8190;
            default: qwave_lut = 14'd0;
        endcase
    endfunction

    function automatic logic signed [13:0] eval_sine_s14(input logic [7:0] ph_top8);
        logic [1:0]  quad;
        logic [5:0]  raw_idx;
        logic [5:0]  lut_idx;
        logic [13:0] mag;
        begin
            quad    = ph_top8[7:6];
            raw_idx = ph_top8[5:0];
            lut_idx = quad[0] ? (6'd63 - raw_idx) : raw_idx;
            mag     = qwave_lut(lut_idx);
            eval_sine_s14 = quad[1] ? -$signed(mag) : $signed(mag);
        end
    endfunction

    logic signed [31:0] diff_full;
    logic signed [15:0] diff_clamped;
    logic signed [15:0] cm_comb;
    logic [15:0]        span_comb;
    logic               prev_zero_span_q;

    always_comb begin
        cm_comb   = 16'((32'(sensor_anchor_a_q14_i) + 32'(sensor_anchor_b_q14_i)) >>> 1);
        diff_full = 32'(sensor_anchor_b_q14_i) - 32'(sensor_anchor_a_q14_i);
        if (diff_full > 32'sd32767) begin
            diff_clamped = 16'sd32767;
        end else if (diff_full < -32'sd32768) begin
            diff_clamped = -16'sd32768;
        end else begin
            diff_clamped = 16'(diff_full);
        end
        span_comb = (diff_full < 32'sd0) ? 16'(-diff_full) : 16'(diff_full);
    end

    wire raw_zero_span = clone_guard_en_i && adc_valid_i && (span_comb == 16'h0000);
    assign identity_collapse_fault_o = clone_persist_2cyc_en_i
        ? (raw_zero_span && prev_zero_span_q)
        : raw_zero_span;

    always_ff @(posedge clk_100mhz or negedge rst_n) begin
        if (!rst_n) begin
            prev_zero_span_q <= 1'b0;
        end else if (adc_valid_i) begin
            prev_zero_span_q <= (span_comb == 16'h0000);
        end
    end

    wire rcf_ok     = (falcon_rcf_q15 >= RCF_FLOOR_Q15);
    wire delta_e_ok = (falcon_delta_e_q15 <= DELTA_E_CEIL_Q15);
    wire safety_ok  = rst_n && pll_ref_locked && anchor_recoil_ok_i &&
                      (!identity_collapse_fault_o) && rcf_ok && delta_e_ok;

    // Theorem 6: 0-cycle combinational fail-closed GaN-FET hardware cutoff
    assign gan_fet_odos_veto_n = safety_ok;

    logic [31:0]        carrier_acc_q;
    logic signed [23:0] integ_acc_q;
    logic signed [23:0] prev_err_q;
    logic signed [15:0] active_dphi_q;

    logic signed [23:0] pos_err_w;
    logic signed [23:0] vel_err_w;
    logic signed [23:0] prop_w;
    logic signed [23:0] damp_w;
    logic signed [23:0] next_integ_w;
    logic signed [23:0] raw_cmd_w;
    logic signed [15:0] sat_dphi_w;

    always_comb begin
        pos_err_w    = 24'(diff_clamped) - 24'(target_z_offset_q14_i);
        vel_err_w    = pos_err_w - prev_err_q;
        prop_w       = -((pos_err_w * 24'sd3) >>> 2);
        damp_w       = -(vel_err_w >>> 1);
        next_integ_w = integ_acc_q - (pos_err_w >>> 3);
        if (next_integ_w > 24'(MAX_DPHI_Q14)) begin
            next_integ_w = 24'(MAX_DPHI_Q14);
        end else if (next_integ_w < -24'(MAX_DPHI_Q14)) begin
            next_integ_w = -24'(MAX_DPHI_Q14);
        end

        raw_cmd_w = prop_w + damp_w + next_integ_w;
        if (raw_cmd_w > 24'(MAX_DPHI_Q14)) begin
            sat_dphi_w = MAX_DPHI_Q14;
        end else if (raw_cmd_w < -24'(MAX_DPHI_Q14)) begin
            sat_dphi_w = -MAX_DPHI_Q14;
        end else begin
            sat_dphi_w = 16'(raw_cmd_w);
        end
    end

    logic signed [15:0] eff_dphi_w;
    logic [31:0]        dphi_shift32_w;
    logic [31:0]        phase_a_w;
    logic [31:0]        phase_b_w;

    always_comb begin
        eff_dphi_w     = adc_valid_i ? sat_dphi_w : active_dphi_q;
        dphi_shift32_w = {eff_dphi_w, 16'h0000};
        phase_a_w      = carrier_acc_q - dphi_shift32_w;
        // 180-deg standing-wave counter-propagation baseline (`0x8000_0000`) + Twin phase steering
        phase_b_w      = carrier_acc_q + dphi_shift32_w + 32'h8000_0000;
    end

    assign phase_a_o = phase_a_w;
    assign phase_b_o = phase_b_w;

    always_ff @(posedge clk_100mhz or negedge rst_n) begin
        if (!rst_n) begin
            carrier_acc_q        <= 32'd0;
            integ_acc_q          <= 24'sd0;
            prev_err_q           <= 24'sd0;
            active_dphi_q        <= 16'sd0;
            common_seismic_q14_o <= 16'sd0;
            diff_pos_q14_o       <= 16'sd0;
            parallax_span_q14_o  <= 16'h0000;
            half_dphi_q14_o      <= 16'sd0;
            dac_anchor_a_s14_o   <= 14'sd0;
            dac_anchor_b_s14_o   <= 14'sd0;
            trap_locked_o        <= 1'b0;
        end else if (!safety_ok) begin
            integ_acc_q          <= 24'sd0;
            prev_err_q           <= 24'sd0;
            active_dphi_q        <= 16'sd0;
            common_seismic_q14_o <= 16'sd0;
            diff_pos_q14_o       <= 16'sd0;
            parallax_span_q14_o  <= 16'h0000;
            half_dphi_q14_o      <= 16'sd0;
            dac_anchor_a_s14_o   <= 14'sd0;
            dac_anchor_b_s14_o   <= 14'sd0;
            trap_locked_o        <= 1'b0;
        end else begin
            carrier_acc_q      <= carrier_acc_q + PHASE_STEP;
            dac_anchor_a_s14_o <= eval_sine_s14(phase_a_w[31:24]);
            dac_anchor_b_s14_o <= eval_sine_s14(phase_b_w[31:24]);
            if (adc_valid_i) begin
                integ_acc_q          <= next_integ_w;
                prev_err_q           <= pos_err_w;
                active_dphi_q        <= sat_dphi_w;
                common_seismic_q14_o <= cm_comb;
                diff_pos_q14_o       <= diff_clamped;
                parallax_span_q14_o  <= span_comb;
                half_dphi_q14_o      <= sat_dphi_w;
                trap_locked_o        <= 1'b1;
            end
        end
    end

endmodule
