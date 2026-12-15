# QRAD-CE Synthesizable SystemVerilog RTL (`rtl/`)

Synthesizable IEEE 1800-2017 SystemVerilog Twin-Anchor counter-gravity wave-potential steering, gradiometric seismic subtraction, quarter-wave DDS, and `0`-cycle ODOS gating modules aligned to the frozen Class-1 **`FALCON V7.0.2`** (`SHA-256: c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`) `100.0 MHz` deterministic clock domain.

## Verified Modules (`REGISTER_M / REGISTER_D` — `13 / 13` Assertions `PASS`, `0` Warnings)

| File | Target Spec | Engineering Role & Verification Scope |
| :--- | :---: | :--- |
| [`qrad_v5_twin_anchor_horizon_ctrl.sv`](./qrad_v5_twin_anchor_horizon_ctrl.sv) | **`QRAD-CE-V5`** | `100.0 MHz` Twin-Anchor Counter-Gravity & Horizon Controller: vertical gradiometer seismic cancellation (`84.29 dB` `Q2.14`), shift-only PID + velocity damper (`half_dphi_q14_o`), dual `0-LSB` `180 deg` standing-wave quarter-wave DDS (`dac_a + dac_b == 0` at lock), `INV-CG-01` physical reaction-anchor recoil interlock (`anchor_recoil_ok_i`), and `0`/`2`-cycle anti-clone guard. |
| [`tb_qrad_v5_twin_anchor_horizon_ctrl.sv`](./tb_qrad_v5_twin_anchor_horizon_ctrl.sv) | **`QRAD-CE-V5`** | Self-checking `8/8` SystemVerilog hardware assertion testbench (`0-LSB` matched to `HardwareTwinAnchorHorizonModel`). |
| [`qrad_dds_phase_core.sv`](./qrad_dds_phase_core.sv) | `M-04` | Standalone `20.000000 MHz @ 100.0 MHz` quarter-wave sine DDS (`556` Yosys post-techmap gates, `47` FFs). |
| [`test_qrad_dds_cocotb.py`](./test_qrad_dds_cocotb.py) & [`run_rtl_audit.py`](./run_rtl_audit.py) | `M-04` | `5/5` `cocotb` assertions + automated `Verilator` / `Icarus` / `Yosys` audit ([`../telemetry/QRAD_DDS_RTL_REPORT.json`](../telemetry/QRAD_DDS_RTL_REPORT.json)). |
