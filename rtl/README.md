# QRAD-CE Synthesizable SystemVerilog RTL (`rtl/`)

Synthesizable IEEE 1800-2017 SystemVerilog phase-coherent DDS and fail-closed hardware gating modules aligned to the frozen Class-1 **`FALCON V7.0.2`** (`SHA-256: c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`) `100.0 MHz` deterministic clock domain.

## Verified Modules (`REGISTER_M / REGISTER_D`)

| File | Engineering Role & Verification Scope |
| :--- | :--- |
| [`qrad_dds_phase_core.sv`](./qrad_dds_phase_core.sv) | `20.000000 MHz @ 100.0 MHz` quarter-wave sine DDS (`PHASE_STEP = 858993459`) with exact `0-LSB` `0 deg / 180 deg` antipodal phase toggle (`0x0000_0000` / `0x8000_0000`) and fail-closed synchronous `veto_pin_o` interlock (`556` Yosys post-techmap gates, `47` FFs). |
| [`test_qrad_dds_cocotb.py`](./test_qrad_dds_cocotb.py) | `5/5` `cocotb` hardware assertions (`SFDR > 45 dB`, `0-LSB` phase antisymmetry, `1`-cycle veto clamp). |
| [`run_rtl_audit.py`](./run_rtl_audit.py) | Automated `Verilator -Wall` (`0` warnings) + `Icarus Verilog -g2012` + `cocotb` + `Yosys` gate-level audit producing [`../telemetry/QRAD_DDS_RTL_REPORT.json`](../telemetry/QRAD_DDS_RTL_REPORT.json). |
