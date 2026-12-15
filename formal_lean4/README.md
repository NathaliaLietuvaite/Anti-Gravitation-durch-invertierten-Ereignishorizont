# Formal Machine-Checked Proofs (`formal_lean4/` — `Lean 4.36.0`)

Machine-checked formal proofs for **[`../QRAD-CE-V5.md`](../QRAD-CE-V5.md)** (`0` `sorry`, `0` custom axioms, `0` `native_decide`, `REGISTER_M`).

## Verified Theorems in [`QRADV5Theorems.lean`](./QRADV5Theorems.lean) (`6 / 6 PASS`)

1. **`closed_system_zero_net_impulse` (`INV-CG-01`):** Under momentum conservation $`\vec{F}_{\mathrm{payload}} + \vec{F}_{\mathrm{anchor}} + \dot{\vec{p}}_{\mathrm{field}} = \mathbf{0}`$, vanishing anchor recoil and field momentum flux force $`\vec{F}_{\mathrm{payload}} = \mathbf{0}`$.
2. **`twin_anchor_steerable_restoring_well` (`INV-TW-01`):** A Twin-Anchor standing potential ($`k_z > 0`$) provides strictly restoring counter-gravity stability (*Halt*) and translates its zero-force equilibrium linearly with differential phase $`\Delta\phi_{AB}`$ (*Kontrolle*).
3. **`equivalence_principle_twin_gradiometer` (`INV-TW-02`):** A single sensor confounds $`g_0`$ and floor seismic acceleration $`a_{\mathrm{floor}}`$, whereas vertically separated Twin Anchors cancel $`a_{\mathrm{floor}}`$ identically and isolate $`\Gamma_{zz}(z_2 - z_1)`$.
4. **`twin_white_hole_double_barrier_confinement` (`INV-TW-03`):** Counter-oriented Twin inverted (white-hole) horizons repel rays inward at both boundaries $`[x_A, x_B]`$, whereas a single horizon leaks freely on one side.
5. **`twin_dds_differential_offset_exact`:** Symmetric differential `32`-bit phase offsets preserve both common carrier phase and `0-LSB` differential steering phase $`\Delta\phi_{AB}`$.
6. **`qrad_v5_odos_fail_closed`:** Combinational `0`-cycle hardware cutoff `gan_fet_odos_veto_n` asserts low (`false`) on reset, lost anchor recoil, stuck/cloned bus (`parallax_span == 0`), RCF drop, or $`\Delta E`$ breach.

## Local Verification

```bash
cd formal_lean4 && lean QRADV5Theorems.lean
```
