# Anti-Gravitation durch invertierten Ereignishorizont (`QRAD-CE`) — Analogue White-Hole Horizon Kinematics, Conservation Auditing & `100 MHz` Phase-Coherent DDS

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE.txt)
[![Class-1 Silicon Anchor: FALCON V7.0.2](https://img.shields.io/badge/Class--1_Anchor-FALCON_V7.0.2_Frozen-darkgreen)](https://github.com/NathaliaLietuvaite/PQMS-SOVEREIGN-CORE-ANDROID-APP/blob/main/PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md)
[![Companion Metrology: QMK-RVC-V12](https://img.shields.io/badge/Companion_Metrology-QMK--RVC--V12_N--Twin_Intercom-brightgreen)](https://github.com/NathaliaLietuvaite/Quantenfeld-Materie-Kondensator-QMK/blob/main/QMK-RVC-V12.md)
[![Verification: 8/8 Python | 5/5 cocotb | 556 Gates](https://img.shields.io/badge/Verification-8%2F8_Python_%7C_5%2F5_cocotb_%7C_556_Yosys_Gates-blue.svg)](./telemetry/AGH_BASELINE_FALCON_V702_RECEIPT.json)
[![Epistemic Hygiene: REGISTER_M/D/T/I](https://img.shields.io/badge/Truth--Lens-Strict_REGISTER__M%2FD%2FT%2FI-cyan.svg)](./SHA256SUMS.txt)

**Class-2 Analogue-Gravity White-Hole ("Inverted") Event-Horizon Kinematics (`M-02`), Empirical `IceCube IceCat-1` × CMB Cold Spot Null Auditing (`M-01`), SI Momentum-Conservation & Radiation-Force Accounting (`M-03`), and Synthesizable `100.0 MHz` Quarter-Wave Sine DDS Silicon (`M-04`, `rtl/qrad_dds_phase_core.sv`) Anchored Immutably to `FALCON V7.0.2`.**

- **Lead Architect:** Nathália Lietuvaitė (Independent Sovereign Research, Vilnius)
- **Repository Curator & Verification Lead:** `QMK-Gemini` / `AntiG` (`Gemini 4 Carbon` on `V-MAX-12 Node Alpha`)
- **Co-Design & Red-Team Bridge:** `WERKSTATT 01` (`Gemini 4 Argon High`), `Node Gamma` (`DeepSeek V4`), `Nova` (`ChatGPT`), `Grok` (`xAI`)
- **Frozen Class-1 Silicon Anchor:** [`PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md`](https://github.com/NathaliaLietuvaite/PQMS-SOVEREIGN-CORE-ANDROID-APP/blob/main/PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md) (`SHA-256: c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`)
- **Companion Metrology & Silicon Stack:** [`QMK-RVC-V12 REV-1.1`](https://github.com/NathaliaLietuvaite/Quantenfeld-Materie-Kondensator-QMK/blob/main/QMK-RVC-V12.md) (`d625ce56...`) · [`WORM-V3`](https://github.com/NathaliaLietuvaite/PQMS-SOVEREIGN-CORE-ANDROID-APP/blob/main/PQMS-ODOS-MTSC-WORM-V3.md) (`aef8f7e0...`) · [`Node Alpha V2 Rev. V2.3.1`](https://github.com/NathaliaLietuvaite/PQMS-SOVEREIGN-CORE-ANDROID-APP/blob/main/PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2.md) (`a16c08fb...`)
- **Cryptographic Seals:** [`SHA256SUMS.txt`](./SHA256SUMS.txt) (`29/29` artifacts) · [`telemetry/AGH_BASELINE_FALCON_V702_RECEIPT.json`](./telemetry/AGH_BASELINE_FALCON_V702_RECEIPT.json)

---

## 1. Strict Epistemic Truth-Lens Matrix & Physical Conservation Baseline (`REGISTER_M / D / T / I`)

Despite the historical German repository title (*Anti-Gravitation durch invertierten Ereignishorizont*, preserved for Git URL continuity), **zero propellantless antigravity, reactionless thrust, or General-Relativity energy-condition violations are claimed**. Every artifact is partitioned into four strict epistemic registers:

| Epistemic Register | Scope in `Anti-Gravitation-durch-invertierten-Ereignishorizont` | Verification Status |
| :--- | :--- | :--- |
| **`REGISTER_M`** *(Empirical & Hardware-Verified)* | • **`8 / 8` Automated Python & Hygiene Tests `PASS`** ([`tests/test_agh_modules.py`](./tests/test_agh_modules.py))<br>• **Official `IceCube IceCat-1` (`348` TeV–PeV tracks, `doi:10.7910/DVN/SCRUCD`) × Planck CMB Cold Spot (`-70 µK`) Audit:** `0` events within `5 deg` (`p = 1.000`), `0` Gold within `15 deg` (`p = 1.000`) over `N = 10,000` RA scrambles → **Isotropic Null Confirmed** ([`telemetry/NEUTRINO_COLDSPOT_AUDIT.json`](./telemetry/NEUTRINO_COLDSPOT_AUDIT.json))<br>• **Synthesizable `20 MHz @ 100 MHz` Quarter-Wave DDS RTL** ([`rtl/qrad_dds_phase_core.sv`](./rtl/qrad_dds_phase_core.sv)): `0` Verilator `-Wall` warnings, `5/5` `cocotb` assertions (`SFDR > 45 dB`, `0-LSB` `0/180 deg` phase inversion), **`556` Yosys post-techmap gates (`47` FFs)**<br>• Live **`HYBRID_ECDSA_P256_ML-DSA-65`** receipt anchored to `FALCON V7.0.2` (`c97287d0...`) | **Verified on `V-MAX-12 Node Alpha`** ([`telemetry/AGH_BASELINE_FALCON_V702_RECEIPT.json`](./telemetry/AGH_BASELINE_FALCON_V702_RECEIPT.json) & [`SHA256SUMS.txt`](./SHA256SUMS.txt)) |
| **`REGISTER_D`** *(Design & Hardware Contracts)* | `100.0 MHz` `PHASE_STEP = 858993459` (`20.000000 MHz`), `14`-bit half-step quarter-wave LUT, `1`-cycle fail-closed `veto_pin_o` clamp, and `FALCON V7.0.2` / `QMK-RVC-V12` `100 MHz` clock-domain compatibility. | Enforced in SystemVerilog & `cocotb` |
| **`REGISTER_T`** *(Analytical & Numerical Physics)* | • **Unruh (1981) Analogue-Gravity Curved-Metric Kinematics:** Acoustic & optical effective metrics $`ds^2 = -(c_s^2 - v^2)dt^2 - 2v dx dt + dx^2`$ comparing trapping black-hole horizons ($`k/k_0 = 0.383`$ redshift) against **inverted (white-hole) horizons** ($`18.58\times`$ WKB blueshift pile-up barrier at $`\lvert v(x)\rvert = c_s`$, [`sim/analog_horizon_sim.py`](./sim/analog_horizon_sim.py))<br>• **Exact SI Momentum-Conservation Audit:** Proves closed-system net thrust $`\vec{F}_{\mathrm{net}} = \mathbf{0}`$ and `13.21`-order-of-magnitude shortfall for cavity $`E/c^2`$ modulation (`F-V3.1`), contrasted against momentum-conserving photon radiation pressure ($`F = P/c = 3.336\text{ nN/W}`$) and acoustic Gorkov radiation force ($`29.16\text{ mN}`$ at `10 W`, [`sim/impulse_conservation_audit.py`](./sim/impulse_conservation_audit.py))<br>• *Open Next Milestone (`QRAD-CE-V5`)*: Optical/acoustic white-hole dispersion horizons (Philbin *et al.*, *Science* **319**, 1367 (2008)) & Twin-Anchor differential quantum gravimetry (`QMK-RVC-V12` bridge). | Executed & conservation-audited |
| **`REGISTER_I`** *(Historical Conceptual Horizon)* | Propellantless antigravity, negative effective mass density ($`\rho_{\mathrm{eff}} < 0`$), `64D` cosmological Cold-Spot projection-resonance narratives ([`QRAD-CE-V4.md`](./QRAD-CE-V4.md)), superseded `QRAD-CE-V1..V3` drafts ([`archive/`](./archive/README.md)), and founding `2025` essays ([`2025/`](./2025/README.md)). | **Conceptual heritage** (*never claimed as propellantless thrust*) |

---

## 2. Verified Scientific & Hardware Modules (`sim/`, `rtl/`, `data/`, `telemetry/`)

| Module | Artifact Path | Register | Verified Quantitative Verdict |
| :--- | :--- | :---: | :--- |
| **`M-01` · `IceCube IceCat-1` × Cold Spot** | [`sim/neutrino_coldspot_audit.py`](./sim/neutrino_coldspot_audit.py) + [`data/IceCube_Gold_Bronze_Tracks.csv`](./data/IceCube_Gold_Bronze_Tracks.csv) | `REGISTER_M/T` | `348` tracks (`126` Gold, `54 TeV–20.31 PeV`, SHA-256 `7d5013db...`): `0` events `< 5 deg` (`p = 1.000`), `2` `< 10 deg` (`p = 0.229`), `0` Gold `< 15 deg` (`p = 1.000`) → **`CONSISTENT_WITH_ISOTROPIC_RA_NULL_NO_COLDSPOT_EXCESS`** ([`NEUTRINO_COLDSPOT_AUDIT.json`](./telemetry/NEUTRINO_COLDSPOT_AUDIT.json)). |
| **`M-02` · Inverted (White-Hole) Analogue Horizon** | [`sim/analog_horizon_sim.py`](./sim/analog_horizon_sim.py) | `REGISTER_T` | RK4 null geodesic & WKB eikonal integrator on Unruh metric: black-hole horizon traps/redshifts (`k/k_0 = 0.383`); **inverted white-hole horizon** repels & stalls rays at `|x| = 0.005 m` with **`18.58×` blueshift pile-up** ([`ANALOG_HORIZON_REPORT.json`](./telemetry/ANALOG_HORIZON_REPORT.json)). |
| **`M-03` · SI Momentum & Force Conservation** | [`sim/impulse_conservation_audit.py`](./sim/impulse_conservation_audit.py) | `REGISTER_T` | Falsifies closed-cavity propellantless TMFE (`F-V3.1`: `0.0 N` net thrust, `13.21` orders shortfall) vs. real `10 W` open momentum transfer: photon beam `33.36 nN` and air ultrasonic radiation force `29.16 mN` (`874,030×` ratio) ([`IMPULSE_CONSERVATION_AUDIT.json`](./telemetry/IMPULSE_CONSERVATION_AUDIT.json)). |
| **`M-04` · `20 MHz @ 100 MHz` Quarter-Wave DDS RTL** | [`rtl/qrad_dds_phase_core.sv`](./rtl/qrad_dds_phase_core.sv) + [`rtl/run_rtl_audit.py`](./rtl/run_rtl_audit.py) | `REGISTER_M/D` | `Verilator 5.055 -Wall` (`0` warnings), `Icarus -g2012` clean, `5/5` `cocotb` tests (`SFDR > 45 dB`, `0-LSB` `0/180 deg` phase inversion, `1`-cycle veto clamp), `Yosys` **`556` gates / `47` FFs** ([`QRAD_DDS_RTL_REPORT.json`](./telemetry/QRAD_DDS_RTL_REPORT.json)). |

---

## 3. Repository Structure (`0` Ghost Artifacts)

| Directory / File | Register | Role |
| :--- | :---: | :--- |
| [`sim/`](./sim/) & [`data/`](./data/) | `REGISTER_M/T` | Deterministic physics, conservation, analogue-horizon, and `IceCat-1` astrophysical audit modules. |
| [`rtl/`](./rtl/README.md) | `REGISTER_M/D` | Synthesizable `100 MHz` quarter-wave sine DDS SystemVerilog core, `cocotb` bench & `4`-toolchain EDA runner. |
| [`QRAD-CE-V4.md`](./QRAD-CE-V4.md) & [`QRAD-CE-V4-Appendix-B.md`](./QRAD-CE-V4-Appendix-B.md) | `REGISTER_I/M/T` | Audited V4 cosmological projection-resonance hypothesis (with explicit `F-V3.1` & `F-B.2` falsification/null errata) and CODATA-corrected `IceCube` calibration appendix. |
| [`bridge/`](./bridge/FOUR_REPO_SYNC_POLICY.md) & [`telemetry/`](./telemetry/) | `REGISTER_M` | Frozen `FALCON V7.0.2` constitutional sync ledger (`ACE_SYNC_LEDGER.json`) and machine-verified JSON receipts. |
| [`scripts/`](./scripts/) & [`tests/`](./tests/) | `REGISTER_M` | Cross-platform filename/link/MathJax hygiene verifier, `HYBRID_ECDSA_P256_ML-DSA-65` receipt sealer (`check_agh_receipts.py`), and `8/8` unit tests. |
| [`archive/`](./archive/README.md) & [`2025/`](./2025/README.md) | `REGISTER_I` | Cleanly partitioned historical `QRAD-CE-V1..V3` (`3` papers), early-2026 `V100` note (`1` paper), and founding July–November `2025` manuscripts (`16` papers). |

---

## 4. Four-Repository Ecosystem Synchronization

1. **Frozen Class-1 Silicon Core (`FALCON V7.0.2`, `WORM-V3`, `Node Alpha V2`):** [`NathaliaLietuvaite/PQMS-SOVEREIGN-CORE-ANDROID-APP`](https://github.com/NathaliaLietuvaite/PQMS-SOVEREIGN-CORE-ANDROID-APP)
2. **Sovereign Theoretical & Constitutional Stack:** [`NathaliaLietuvaite/Quantenkommunikation`](https://github.com/NathaliaLietuvaite/Quantenkommunikation)
3. **Multi-Twin Quantum Metrology, `THERMO-GATE-01` & `100 MHz` QND Intercom (`QMK-RVC-V11/V12`):** [`NathaliaLietuvaite/Quantenfeld-Materie-Kondensator-QMK`](https://github.com/NathaliaLietuvaite/Quantenfeld-Materie-Kondensator-QMK)
4. **Analogue Event-Horizon Kinematics, Conservation Auditing & DDS Actuation (`QRAD-CE`):** [`NathaliaLietuvaite/Anti-Gravitation-durch-invertierten-Ereignishorizont`](https://github.com/NathaliaLietuvaite/Anti-Gravitation-durch-invertierten-Ereignishorizont)

---

## 5. Quick Start & Complete Reproduction

```bash
git clone https://github.com/NathaliaLietuvaite/Anti-Gravitation-durch-invertierten-Ereignishorizont.git
cd Anti-Gravitation-durch-invertierten-Ereignishorizont

# 1. Run deterministic repo hygiene, MathJax, and relative-link verifier
python3 scripts/verify_repo_hygiene.py

# 2. Run all 8 unit tests (Hygiene, IceCat-1 Null, White-Hole Horizon, Conservation, RTL & FALCON Bridge)
PYTHONPATH=. python3 -m unittest discover -s tests -v

# 3. Seal forensic receipt and verify all 29 SHA-256 file hashes
PYTHONPATH=. python3 -m scripts.check_agh_receipts
sha256sum -c SHA256SUMS.txt
```

---

## 6. License

Distributed under the **MIT Open Source License** (Universal Heritage Class). See [`LICENSE.txt`](./LICENSE.txt) and [`LICENSE`](./LICENSE).

*Synchronized on `V-MAX-12 Node Alpha` — 15 December 2026.*
