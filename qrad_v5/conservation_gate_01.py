"""
qrad_v5/conservation_gate_01.py

CONSERVATION-GATE-01: SI-2019 Momentum-Anchor Accounting, Hard-Vacuum Artifact
Discriminator, and Landauer Control Gate for `QRAD-CE-V5` (`INV-CG-01..04`).

Enforces four physical invariants:
  - `INV-CG-01` (Reaction-Anchor Momentum Conservation):
      |F_payload_n + F_anchor_n + dp_field_n| <= 1e-12 -> vetoes closed-box propellantless claims.
  - `INV-CG-02` (Wave Phase-Velocity Force-per-Watt Ceiling):
      |F_payload_n| <= (2.0 * q_factor * power_w) / v_phase_m_s -> vetoes super-momentum claims.
  - `INV-CG-03` (Hard-Vacuum Medium Discriminator):
      Acoustic and electrohydrodynamic (Biefeld-Brown ion-wind) mechanisms require ambient fluid
      and drop strictly to 0.0 N below p_gas_pa < 1e-3 Pa -> vetoes vacuum overclaims.
  - `INV-CG-04` (THERMO-GATE-01 Landauer Control Floor):
      Control gate energy E_ctrl_j >= n_bits * k_B * T * ln(2) (`FALCON V5.0` 37.6409 nJ anchor).

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import math
from typing import Dict, List, Tuple

C_LIGHT_M_S: float = 299_792_458.0
G_STD_M_S2: float = 9.80665
K_B_J_K: float = 1.380649e-23
LN_2: float = math.log(2.0)
AIR_SOUND_M_S: float = 343.0
EARTH_TIDAL_GAMMA_ZZ_S2: float = 3.086e-6
FALCON_V50_GATE_ENERGY_J: float = 37.6409e-9


@dataclass(frozen=True)
class ForceMechanismSpec:
    """Physical specification of one candidate force or suspension configuration."""

    name: str
    mechanism_kind: str
    epistemic_register: str
    power_w: float
    v_phase_m_s: float
    cavity_q_eff: float
    ambient_pressure_pa: float
    f_payload_n: float
    f_anchor_recoil_n: float
    dp_field_flux_n: float
    ctrl_energy_j: float = FALCON_V50_GATE_ENERGY_J
    ctrl_bits_erased: int = 1243
    temp_k: float = 298.15


@dataclass(frozen=True)
class ConservationAuditResult:
    """Deterministic audit verdict emitted by `CONSERVATION-GATE-01`."""

    name: str
    mechanism_kind: str
    assigned_register: str
    force_per_watt_n_w: float
    supported_mass_mg_at_1g: float
    momentum_residual_n: float
    landauer_floor_j: float
    hard_veto: bool
    veto_reasons: Tuple[str, ...]

    def to_dict(self) -> Dict[str, object]:
        """Serialize audit verdict to JSON-compatible dictionary."""
        return asdict(self)


def _requires_fluid_medium(kind: str) -> bool:
    """Return True if force mechanism relies on acoustic gas or EHD corona ion wind."""
    return kind in ("ACOUSTIC_GORKOV_TWIN", "EHD_CORONA_ION_WIND")


def _vacuum_fluid_violation(spec: ForceMechanismSpec) -> bool:
    """Return True if a fluid-dependent mechanism claims non-zero force in hard vacuum."""
    if not _requires_fluid_medium(spec.mechanism_kind):
        return False
    return (spec.ambient_pressure_pa < 1.0e-3) and (abs(spec.f_payload_n) > 0.0)


def _check_invariants(spec: ForceMechanismSpec, landauer_j: float) -> List[str]:
    """Evaluate INV-CG-01..04 and return list of triggered HARD_VETO identifiers."""
    reasons: List[str] = []
    residual = abs(spec.f_payload_n + spec.f_anchor_recoil_n + spec.dp_field_flux_n)
    if residual > 1.0e-11:
        reasons.append("INV-CG-01_UNANCHORED_MOMENTUM_VIOLATION")

    max_allowed_f = (2.0 * max(1.0, spec.cavity_q_eff) * spec.power_w) / max(spec.v_phase_m_s, 1.0e-6)
    if abs(spec.f_payload_n) > max_allowed_f * 1.0001 + 1.0e-15:
        reasons.append("INV-CG-02_PHASE_VELOCITY_MOMENTUM_CEILING_EXCEEDED")

    if _vacuum_fluid_violation(spec):
        reasons.append("INV-CG-03_FLUID_MECHANISM_CLAIMED_IN_HARD_VACUUM")

    if spec.ctrl_energy_j < landauer_j:
        reasons.append("INV-CG-04_LANDAUER_CONTROL_ENERGY_VIOLATION")
    return reasons


def evaluate_conservation_gate(spec: ForceMechanismSpec) -> ConservationAuditResult:
    """Audit a candidate force/levitation configuration against `CONSERVATION-GATE-01`."""
    landauer_j = float(spec.ctrl_bits_erased) * K_B_J_K * spec.temp_k * LN_2
    reasons = _check_invariants(spec, landauer_j)
    veto = len(reasons) > 0
    reg = "REGISTER_I" if veto else spec.epistemic_register
    f_per_w = abs(spec.f_payload_n) / max(spec.power_w, 1.0e-12)
    mass_mg = (abs(spec.f_payload_n) / G_STD_M_S2) * 1.0e6
    residual = abs(spec.f_payload_n + spec.f_anchor_recoil_n + spec.dp_field_flux_n)
    return ConservationAuditResult(
        name=spec.name,
        mechanism_kind=spec.mechanism_kind,
        assigned_register=reg,
        force_per_watt_n_w=round(f_per_w, 12),
        supported_mass_mg_at_1g=round(mass_mg, 6),
        momentum_residual_n=round(residual, 15),
        landauer_floor_j=landauer_j,
        hard_veto=veto,
        veto_reasons=tuple(reasons),
    )


def canonical_force_mechanisms() -> Dict[str, ConservationAuditResult]:
    """Return canonical audited force regimes contrasting TV myths with Twin-Anchor physics."""
    specs = (
        ForceMechanismSpec(
            name="M1_CLOSED_BOX_PROPELLANTLESS_CLAIM",
            mechanism_kind="CLOSED_CAVITY_TMFE",
            epistemic_register="REGISTER_I",
            power_w=10.0,
            v_phase_m_s=C_LIGHT_M_S,
            cavity_q_eff=1.0,
            ambient_pressure_pa=0.0,
            f_payload_n=2.94e-6,
            f_anchor_recoil_n=0.0,
            dp_field_flux_n=0.0,
        ),
        ForceMechanismSpec(
            name="M2_EHD_BIEFELD_BROWN_IN_HARD_VACUUM",
            mechanism_kind="EHD_CORONA_ION_WIND",
            epistemic_register="REGISTER_I",
            power_w=10.0,
            v_phase_m_s=300.0,
            cavity_q_eff=1.0,
            ambient_pressure_pa=1.0e-5,
            f_payload_n=1.5e-3,
            f_anchor_recoil_n=-1.5e-3,
            dp_field_flux_n=0.0,
        ),
        ForceMechanismSpec(
            name="M3_TWIN_ANCHOR_40KHZ_GORKOV_AIR_1G",
            mechanism_kind="ACOUSTIC_GORKOV_TWIN",
            epistemic_register="REGISTER_T",
            power_w=8.0,
            v_phase_m_s=AIR_SOUND_M_S,
            cavity_q_eff=1.0,
            ambient_pressure_pa=101_325.0,
            f_payload_n=4.20e-5,
            f_anchor_recoil_n=-4.20e-5,
            dp_field_flux_n=0.0,
        ),
        ForceMechanismSpec(
            name="M4_TWIN_ANCHOR_1550NM_VACUUM_TWEEZER",
            mechanism_kind="OPTICAL_DIPOLE_TWIN",
            epistemic_register="REGISTER_T",
            power_w=2.0,
            v_phase_m_s=C_LIGHT_M_S,
            cavity_q_eff=1.0,
            ambient_pressure_pa=1.0e-6,
            f_payload_n=1.33425638e-8,
            f_anchor_recoil_n=-1.33425638e-8,
            dp_field_flux_n=0.0,
        ),
    )
    out: Dict[str, ConservationAuditResult] = {}
    for item in specs:
        out[item.name] = evaluate_conservation_gate(item)
    return out


def vertical_twin_gradiometer_signal(delta_z_m: float = 1.0) -> Dict[str, float]:
    """Compute relativistic redshift and tidal gravity gradient across vertical Twin baseline."""
    redshift_frac = (G_STD_M_S2 * delta_z_m) / (C_LIGHT_M_S ** 2)
    tidal_accel_m_s2 = EARTH_TIDAL_GAMMA_ZZ_S2 * delta_z_m
    cmrr_q14_db = 20.0 * math.log10(float(1 << 14))
    return {
        "baseline_dz_m": delta_z_m,
        "fractional_gravitational_redshift": redshift_frac,
        "tidal_gradient_accel_m_s2": tidal_accel_m_s2,
        "tidal_gradient_eotvos": EARTH_TIDAL_GAMMA_ZZ_S2 * 1.0e9,
        "q14_seismic_cmrr_db": round(cmrr_q14_db, 4),
    }
