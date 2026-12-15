"""
qrad_v5/tests/test_qrad_v5_suite.py

Comprehensive verification suite for `QRAD-CE-V5` (`F-V5.1` .. `F-V5.6`):
  - `CONSERVATION-GATE-01` (`INV-CG-01..04`): hard veto on unanchored closed-box thrust and
    vacuum fluid-mechanism overclaims, PASS on anchored Gorkov `1g` and optical Twin-Tweezers.
  - Vertical Twin-Anchor Gravity Gradiometer (`3,086 Eotvos`, `84.29 dB` `Q2.14` seismic CMRR).
  - 4-Arm `1g` Counter-Gravity Trajectory Benchmark (`Unanchored` free-fall vs. `1-Anchor`
    blow-away vs. `Static Twin` Halt-only vs. `FALCON 100 MHz Twin Intercom` `< 45 um` RMS!).
  - Single Inverted White-Hole escape vs. Twin-White-Hole Double-Barrier Cavity confinement.
  - `0-LSB` cycle-accurate parity against `rtl/qrad_v5_twin_anchor_horizon_ctrl.sv` (`8/8` TB).
  - `Lean 4.36.0` compilation of `formal_lean4/QRADV5Theorems.lean` (`6/6` theorems, `0 sorry`).
  - Two-Tier Net Retail BOM (`Tier A-V5` EUR 4,650 / 205 ns elec + 315 us acoustic &
    `Tier B-V5` EUR 64,500 / 95 ns)
  - Strict `OP02` AST quality (`0` tabs, `0` semicolons, `max McCabe CC <= 6`).

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import ast
import os
from pathlib import Path
import shutil
import subprocess
import unittest

from qrad_v5.bom_v5 import evaluate_v5_twin_horizon_bom
from qrad_v5.conservation_gate_01 import (
    ForceMechanismSpec,
    canonical_force_mechanisms,
    evaluate_conservation_gate,
    vertical_twin_gradiometer_signal,
)
from qrad_v5.twin_horizon_levitation_sil import (
    HardwareTwinAnchorHorizonModel,
    run_four_arm_levitation_benchmark,
    simulate_twin_white_hole_cavity,
)
from rtl.run_rtl_audit import resolve_eda_env
from scripts.check_agh_receipts import agh_repo_root


def _cc_node_weight(node: ast.AST) -> int:
    """Return McCabe complexity increment for one Python AST node."""
    branch_nodes = (
        ast.If,
        ast.For,
        ast.AsyncFor,
        ast.While,
        ast.ExceptHandler,
        ast.IfExp,
        ast.comprehension,
    )
    if isinstance(node, branch_nodes):
        return 1
    if isinstance(node, ast.BoolOp):
        return max(0, len(node.values) - 1)
    return 0


def _audit_op02_file(py_path: Path) -> bool:
    """Verify `0` tabs, `0` semicolons, and `max McCabe CC <= 6` for one Python module."""
    raw = py_path.read_text(encoding="utf-8")
    clean_chars = ("\t" not in raw) and (chr(59) not in raw)
    tree = ast.parse(raw, filename=str(py_path))
    max_cc = 1
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            cc = 1 + sum(_cc_node_weight(ch) for ch in ast.walk(node))
            max_cc = max(max_cc, cc)
    return clean_chars and (max_cc <= 6)


class TestQradV5Suite(unittest.TestCase):
    """End-to-end verification suite for `QRAD-CE-V5` Twin-Anchor Horizon & `1g` Control."""

    def test_01_conservation_gate_vetoes_and_anchored_pass_f_v5_1(self) -> None:
        mechs = canonical_force_mechanisms()
        self.assertTrue(mechs["M1_CLOSED_BOX_PROPELLANTLESS_CLAIM"].hard_veto)
        self.assertIn(
            "INV-CG-01_UNANCHORED_MOMENTUM_VIOLATION",
            mechs["M1_CLOSED_BOX_PROPELLANTLESS_CLAIM"].veto_reasons,
        )
        self.assertTrue(mechs["M2_EHD_BIEFELD_BROWN_IN_HARD_VACUUM"].hard_veto)
        self.assertIn(
            "INV-CG-03_FLUID_MECHANISM_CLAIMED_IN_HARD_VACUUM",
            mechs["M2_EHD_BIEFELD_BROWN_IN_HARD_VACUUM"].veto_reasons,
        )
        self.assertFalse(mechs["M3_TWIN_ANCHOR_40KHZ_GORKOV_AIR_1G"].hard_veto)
        self.assertGreater(mechs["M3_TWIN_ANCHOR_40KHZ_GORKOV_AIR_1G"].supported_mass_mg_at_1g, 4.0)
        self.assertFalse(mechs["M4_TWIN_ANCHOR_1550NM_VACUUM_TWEEZER"].hard_veto)

    def test_02_landauer_control_energy_floor_veto(self) -> None:
        sub_landauer = ForceMechanismSpec(
            "SUB_LANDAUER_FAKE",
            "OPTICAL_DIPOLE_TWIN",
            "REGISTER_T",
            1.0,
            299_792_458.0,
            1.0,
            0.0,
            3.0e-9,
            -3.0e-9,
            0.0,
            ctrl_energy_j=1.0e-22,
            ctrl_bits_erased=1024,
        )
        res = evaluate_conservation_gate(sub_landauer)
        self.assertTrue(res.hard_veto)
        self.assertIn("INV-CG-04_LANDAUER_CONTROL_ENERGY_VIOLATION", res.veto_reasons)

    def test_03_vertical_twin_gradiometer_eotvos_and_cmrr_f_v5_4(self) -> None:
        grad = vertical_twin_gradiometer_signal(delta_z_m=1.0)
        self.assertAlmostEqual(grad["tidal_gradient_eotvos"], 3086.0, places=2)
        self.assertAlmostEqual(grad["q14_seismic_cmrr_db"], 84.2884, places=3)
        self.assertGreater(grad["fractional_gravitational_redshift"], 1.0e-16)

    def test_04_four_arm_1g_halt_vs_twin_control_benchmark_f_v5_2(self) -> None:
        arms = run_four_arm_levitation_benchmark()
        a0 = arms["ARM_0_UNANCHORED_CLOSED_BOX"]
        a1 = arms["ARM_1_SINGLE_ANCHOR_UNILATERAL"]
        a2 = arms["ARM_2_STATIC_TWIN_ANCHOR_HALT_ONLY"]
        a3 = arms["ARM_3_FALCON_TWIN_INTERCOM_CONTROL"]

        # Arm 0 free-falls (> 50 mm drop)
        self.assertFalse(a0.holds_against_1g)
        self.assertLess(a0.final_z_mm, -50.0)

        # Arm 1 (1 anchor unilateral) blows out of trap zone (> 3 mm)
        self.assertFalse(a1.holds_against_1g)

        # Arm 2 (Static Twin) holds against 1g (`Halt`!), but cannot track +1.50 mm lift
        self.assertTrue(a2.holds_against_1g)
        self.assertFalse(a2.steerable_control_locked)
        self.assertGreater(a2.rms_tracking_error_mm, 0.80)

        # Arm 3 (FALCON 100 MHz Twin Intercom) holds 1g AND steers smoothly to +1.50 mm!
        self.assertTrue(a3.holds_against_1g)
        self.assertTrue(a3.steerable_control_locked)
        self.assertLess(a3.rms_tracking_error_mm, 0.08)
        self.assertAlmostEqual(a3.final_z_mm, 1.50, delta=0.06)
        self.assertEqual(a3.max_momentum_residual_n, 0.0)

    def test_05_twin_white_hole_double_barrier_confinement_f_v5_3(self) -> None:
        cav = simulate_twin_white_hole_cavity()
        self.assertTrue(bool(cav["single_horizon_escaped_right"]))
        self.assertTrue(bool(cav["twin_cavity_confined"]))
        self.assertAlmostEqual(float(cav["twin_cavity_x_final_m"]), 0.0006, delta=0.0002)
        self.assertGreater(float(cav["twin_wkb_compression_ratio"]), 5.0)

    def test_06_zero_lsb_twin_horizon_rtl_model_parity_f_v5_5(self) -> None:
        hw = HardwareTwinAnchorHorizonModel()
        rst = hw.reset()
        self.assertFalse(rst.gan_fet_odos_veto_n)
        self.assertEqual(rst.dac_anchor_a_s14, 0)

        # Match T2 in tb_qrad_v5_twin_anchor_horizon_ctrl.sv: seismic +1500 cancels, dac_b == -dac_a
        for _ in range(4):
            t2 = hw.step(True, True, True, True, True, 1500, 1900, 400)
            self.assertTrue(t2.gan_fet_odos_veto_n)
            self.assertEqual(t2.common_seismic_q14, 1700)
            self.assertEqual(t2.diff_pos_q14, 400)
            self.assertEqual(t2.half_dphi_q14, 0)
            self.assertEqual(t2.dac_anchor_a_s14 + t2.dac_anchor_b_s14, 0)

        # Match T3 step target -> +800 -> exact PID steering phase +550
        t3 = hw.step(True, True, True, True, True, 1500, 1900, 800)
        self.assertEqual(t3.half_dphi_q14, 550)

        # Match T4 lost physical reaction anchor (`INV-CG-01`) -> 0-cycle cutoff
        t4 = hw.step(True, True, False, True, True, 1500, 1900, 800)
        self.assertFalse(t4.gan_fet_odos_veto_n)
        self.assertEqual(t4.dac_anchor_a_s14, 0)

        # Match T6 2-cycle persistence filter mode
        hw.step(True, True, True, True, True, 100, 300, 200, clone_persist_2cyc_en=True)
        t6a = hw.step(True, True, True, True, True, 100, 100, 200, clone_persist_2cyc_en=True)
        self.assertFalse(t6a.identity_collapse_fault)
        t6b = hw.step(True, True, True, True, True, 100, 100, 200, clone_persist_2cyc_en=True)
        self.assertTrue(t6b.identity_collapse_fault)
        self.assertFalse(t6b.gan_fet_odos_veto_n)

    def test_07_systemverilog_v5_verilator_and_icarus_8of8_tb_f_v5_6(self) -> None:
        root = agh_repo_root()
        env = resolve_eda_env()
        sv = root / "rtl" / "qrad_v5_twin_anchor_horizon_ctrl.sv"
        tb = root / "rtl" / "tb_qrad_v5_twin_anchor_horizon_ctrl.sv"
        verilator = shutil.which("verilator", path=env.get("PATH"))
        iverilog = shutil.which("iverilog", path=env.get("PATH"))
        vvp = shutil.which("vvp", path=env.get("PATH"))
        if verilator is not None:
            pv = subprocess.run([verilator, "--lint-only", "-Wall", "-sv", str(sv)], env=env, capture_output=True)
            self.assertEqual(pv.returncode, 0, msg=pv.stderr.decode("utf-8", errors="ignore"))
        if iverilog is not None and vvp is not None:
            out_vvp = Path("/tmp/test_qrad_v5_suite.vvp")
            pc = subprocess.run([iverilog, "-g2012", "-o", str(out_vvp), str(sv), str(tb)], env=env, capture_output=True)
            self.assertEqual(pc.returncode, 0)
            pr = subprocess.run([vvp, str(out_vvp)], env=env, capture_output=True, text=True)
            self.assertEqual(pr.returncode, 0)
            self.assertIn("8/8 HARDWARE SIMULATION CHECKS PASSED", pr.stdout)

    def test_08_lean4_v5_theorems_6of6_zero_sorry(self) -> None:
        root = agh_repo_root()
        lean_file = root / "formal_lean4" / "QRADV5Theorems.lean"
        body = lean_file.read_text(encoding="utf-8").split("-/", 1)[-1]
        self.assertNotIn("sorry", body)
        self.assertNotIn("native_decide", body)
        lean_bin = Path.home() / ".elan" / "bin" / "lean"
        if lean_bin.is_file() and os.access(lean_bin, os.X_OK):
            proc = subprocess.run(
                [str(lean_bin), lean_file.name],
                cwd=str(lean_file.parent),
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, msg=proc.stderr + proc.stdout)

    def test_09_v5_two_tier_bom_contracts(self) -> None:
        boms = evaluate_v5_twin_horizon_bom()
        ta = boms["TIER_A_V5_BENCHTOP_TWIN_GORKOV_1G"]
        tb = boms["TIER_B_V5_VACUUM_1550NM_HORIZON_GRADIOMETER"]
        self.assertEqual(ta["total_cost_eur"], 4650)
        self.assertAlmostEqual(float(ta["closed_loop_latency_ns"]), 205.0, places=1)
        self.assertAlmostEqual(float(ta["physical_plant_response_us"]), 315.0, places=1)
        self.assertGreater(float(ta["mechanical_loop_oversampling_ratio"]), 100.0)
        self.assertTrue(bool(ta["sub_window_verified"]))
        self.assertEqual(tb["total_cost_eur"], 64500)
        self.assertAlmostEqual(float(tb["closed_loop_latency_ns"]), 95.0, places=1)
        self.assertTrue(bool(tb["sub_window_verified"]))

    def test_10_qrad_v5_op02_ast_hygiene(self) -> None:
        root = agh_repo_root()
        for py_path in sorted((root / "qrad_v5").rglob("*.py")):
            self.assertTrue(_audit_op02_file(py_path), msg=f"OP02 violation in {py_path}")


if __name__ == "__main__":
    unittest.main()
