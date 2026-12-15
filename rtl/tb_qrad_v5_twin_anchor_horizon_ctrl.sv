`timescale 1ns / 1ps

module tb_qrad_v5_twin_anchor_horizon_ctrl;

    logic               clk_100mhz = 1'b0;
    logic               rst_n = 1'b0;
    logic               pll_ref_locked = 1'b0;
    logic               anchor_recoil_ok_i = 1'b0;
    logic               adc_valid_i = 1'b0;
    logic               clone_guard_en_i = 1'b0;
    logic               clone_persist_2cyc_en_i = 1'b0;
    logic signed [15:0] sensor_anchor_a_q14_i = 16'sd0;
    logic signed [15:0] sensor_anchor_b_q14_i = 16'sd0;
    logic signed [15:0] target_z_offset_q14_i = 16'sd0;
    logic [15:0]        falcon_rcf_q15 = 16'h0000;
    logic [15:0]        falcon_delta_e_q15 = 16'hFFFF;

    logic signed [15:0] common_seismic_q14_o;
    logic signed [15:0] diff_pos_q14_o;
    logic [15:0]        parallax_span_q14_o;
    logic               identity_collapse_fault_o;
    logic signed [15:0] half_dphi_q14_o;
    logic signed [13:0] dac_anchor_a_s14_o;
    logic signed [13:0] dac_anchor_b_s14_o;
    logic [31:0]        phase_a_o;
    logic [31:0]        phase_b_o;
    logic               trap_locked_o;
    logic               gan_fet_odos_veto_n;

    always #5.0 clk_100mhz = ~clk_100mhz;

    qrad_v5_twin_anchor_horizon_ctrl dut (
        .clk_100mhz               (clk_100mhz),
        .rst_n                    (rst_n),
        .pll_ref_locked           (pll_ref_locked),
        .anchor_recoil_ok_i       (anchor_recoil_ok_i),
        .adc_valid_i              (adc_valid_i),
        .clone_guard_en_i         (clone_guard_en_i),
        .clone_persist_2cyc_en_i  (clone_persist_2cyc_en_i),
        .sensor_anchor_a_q14_i    (sensor_anchor_a_q14_i),
        .sensor_anchor_b_q14_i    (sensor_anchor_b_q14_i),
        .target_z_offset_q14_i    (target_z_offset_q14_i),
        .falcon_rcf_q15           (falcon_rcf_q15),
        .falcon_delta_e_q15       (falcon_delta_e_q15),
        .common_seismic_q14_o     (common_seismic_q14_o),
        .diff_pos_q14_o           (diff_pos_q14_o),
        .parallax_span_q14_o      (parallax_span_q14_o),
        .identity_collapse_fault_o(identity_collapse_fault_o),
        .half_dphi_q14_o          (half_dphi_q14_o),
        .dac_anchor_a_s14_o       (dac_anchor_a_s14_o),
        .dac_anchor_b_s14_o       (dac_anchor_b_s14_o),
        .phase_a_o                (phase_a_o),
        .phase_b_o                (phase_b_o),
        .trap_locked_o            (trap_locked_o),
        .gan_fet_odos_veto_n      (gan_fet_odos_veto_n)
    );

    task automatic fail_if(input bit cond, input string msg);
        if (cond) begin
            $display("[FAIL] %s", msg);
            $fatal(1);
        end
    endtask

    integer cyc;

    initial begin
        // V5-T1: Reset fail-closed & DAC outputs clamped to zero
        #12.0;
        fail_if(gan_fet_odos_veto_n !== 1'b0, "T1: veto_n must be 0 in reset");
        fail_if(dac_anchor_a_s14_o !== 14'sd0 || dac_anchor_b_s14_o !== 14'sd0, "T1: DACs != 0 in reset");

        // V5-T2: Neutral Standing-Wave Lock (`Halt`) with large common-mode floor vibration (+1500)
        // Anchor A = +1500 (seismic), Anchor B = +1900 (seismic +1500 + gradient +400), target = +400 -> pos_err = 0
        @(negedge clk_100mhz);
        rst_n                 = 1'b1;
        pll_ref_locked        = 1'b1;
        anchor_recoil_ok_i    = 1'b1;
        adc_valid_i           = 1'b1;
        clone_guard_en_i      = 1'b1;
        sensor_anchor_a_q14_i = 16'sd1500;
        sensor_anchor_b_q14_i = 16'sd1900;
        target_z_offset_q14_i = 16'sd400;
        falcon_rcf_q15        = 16'h7E14;
        falcon_delta_e_q15    = 16'h0189;

        #0.2;
        fail_if(gan_fet_odos_veto_n !== 1'b1, "T2: veto_n must release when all safety anchors hold");

        for (cyc = 0; cyc < 4; cyc = cyc + 1) begin
            @(posedge clk_100mhz);
            #0.5;
            fail_if(common_seismic_q14_o !== 16'sd1700, "T2: common seismic != 1700");
            fail_if(diff_pos_q14_o !== 16'sd400, "T2: floor vibration must cancel in diff_pos_q14_o (400)");
            fail_if(half_dphi_q14_o !== 16'sd0, "T2: zero error must keep half_dphi_q14_o == 0");
            // Exact 0-LSB 180-deg counter-propagating standing wave: dac_b == -dac_a!
            fail_if((dac_anchor_a_s14_o + dac_anchor_b_s14_o) !== 14'sd0, "T2: 0-LSB 180-deg standing-wave antisymmetry broken");
        end

        // V5-T3: Trajectory Steering Command (`Kontrolle`): step target from +400 to +800 -> pos_err = -400
        // prop = -(-400*3 >>> 2) = +300, damp = -(-400 >>> 1) = +200, integ = -(-400 >>> 3) = +50 -> +550!
        @(negedge clk_100mhz);
        target_z_offset_q14_i = 16'sd800;
        @(posedge clk_100mhz);
        #0.5;
        fail_if(half_dphi_q14_o !== 16'sd550, "T3: exact PID steering phase != +550");
        fail_if(trap_locked_o !== 1'b1, "T3: trap_locked_o must stay asserted");

        // V5-T4: INV-CG-01 Physical Reaction-Anchor Loss (`anchor_recoil_ok_i == 0`) -> 0-cycle ODOS cutoff
        @(negedge clk_100mhz);
        anchor_recoil_ok_i = 1'b0;
        #0.1;
        fail_if(gan_fet_odos_veto_n !== 1'b0, "T4: lost reaction anchor failed to trigger 0-cycle cutoff");
        @(posedge clk_100mhz);
        #0.5;
        fail_if(dac_anchor_a_s14_o !== 14'sd0 || dac_anchor_b_s14_o !== 14'sd0, "T4: DACs must clamp to 0 on anchor loss");
        fail_if(trap_locked_o !== 1'b0, "T4: trap_locked_o must clear on anchor loss");

        // Restore anchor recoil
        @(negedge clk_100mhz);
        anchor_recoil_ok_i = 1'b1;
        @(posedge clk_100mhz);
        #0.5;
        fail_if(trap_locked_o !== 1'b1, "T4b: trap must recover when reaction anchor returns");

        // V5-T5: INV-CG-04 Stuck/Cloned Sensor Bus (`A == B == 999`, 0-cycle mode)
        @(negedge clk_100mhz);
        sensor_anchor_a_q14_i = 16'sd999;
        sensor_anchor_b_q14_i = 16'sd999;
        #0.1;
        fail_if(identity_collapse_fault_o !== 1'b1, "T5: 0-LSB identical bus must assert clone fault");
        fail_if(gan_fet_odos_veto_n !== 1'b0, "T5: 0-cycle ODOS cutoff failed on clone fault");

        // V5-T6: 2-Cycle Persistence Filter Mode (`clone_persist_2cyc_en_i == 1`)
        @(negedge clk_100mhz);
        sensor_anchor_a_q14_i   = 16'sd100;
        sensor_anchor_b_q14_i   = 16'sd300;
        clone_persist_2cyc_en_i = 1'b1;
        @(posedge clk_100mhz);
        #0.2;
        @(negedge clk_100mhz);
        sensor_anchor_b_q14_i = 16'sd100; // 1st zero-span cycle -> ride through
        #0.1;
        fail_if(identity_collapse_fault_o !== 1'b0, "T6: 1st zero-span cycle must ride through in 2-cyc mode");
        fail_if(gan_fet_odos_veto_n !== 1'b1, "T6: veto_n must stay high on 1st zero-span cycle");
        @(posedge clk_100mhz);
        #0.5;
        fail_if(identity_collapse_fault_o !== 1'b1, "T6: 2nd consecutive zero-span cycle must trip fault");
        fail_if(gan_fet_odos_veto_n !== 1'b0, "T6: veto_n must drop on 2nd consecutive zero-span cycle");

        // Restore valid differential sensor span
        @(negedge clk_100mhz);
        clone_persist_2cyc_en_i = 1'b0;
        sensor_anchor_b_q14_i   = 16'sd350;
        @(posedge clk_100mhz);
        #0.2;

        // V5-T7: Delta-E breach (> 0x0CCD) -> 0-cycle ODOS cutoff
        @(negedge clk_100mhz);
        falcon_delta_e_q15 = 16'h0CCE;
        #0.1;
        fail_if(gan_fet_odos_veto_n !== 1'b0, "T7: Delta-E breach failed to cut off in 0 cycles");

        // V5-T8: RCF underflow (< 0x799A) -> fail-closed
        @(negedge clk_100mhz);
        falcon_delta_e_q15 = 16'h0100;
        falcon_rcf_q15     = 16'h7999;
        #0.1;
        fail_if(gan_fet_odos_veto_n !== 1'b0, "T8: RCF underflow must hold ODOS cutoff");

        $display("[QRAD-V5-TWIN-HORIZON-RTL-TB] 8/8 HARDWARE SIMULATION CHECKS PASSED");
        $finish;
    end

endmodule
