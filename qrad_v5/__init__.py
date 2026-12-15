"""
qrad_v5/__init__.py

QRAD-CE-V5 (`PQMS-QRAD-CE-V5-TWIN-ANCHOR-HORIZON-CONTROL-REV-1.0`):
  - `conservation_gate_01`: Exact SI reaction-anchor momentum balance, hard-vacuum medium
    discriminator, and Landauer control-energy accounting (`INV-CG-01..04`).
  - `twin_horizon_levitation_sil`: `0-LSB` Python mirror of `rtl/qrad_v5_twin_anchor_horizon_ctrl.sv`,
    4-arm `1g` counter-gravity trajectory benchmark, and Twin-White-Hole cavity confinement.
  - `bom_v5`: Two-tier net retail laboratory BOM (`Tier A-V5` EUR 4,650 & `Tier B-V5` EUR 64,500).
"""

from qrad_v5.bom_v5 import evaluate_v5_twin_horizon_bom
from qrad_v5.conservation_gate_01 import (
    canonical_force_mechanisms,
    evaluate_conservation_gate,
)
from qrad_v5.twin_horizon_levitation_sil import (
    HardwareTwinAnchorHorizonModel,
    run_four_arm_levitation_benchmark,
    simulate_twin_white_hole_cavity,
)

__all__ = [
    "HardwareTwinAnchorHorizonModel",
    "canonical_force_mechanisms",
    "evaluate_conservation_gate",
    "evaluate_v5_twin_horizon_bom",
    "run_four_arm_levitation_benchmark",
    "simulate_twin_white_hole_cavity",
]
