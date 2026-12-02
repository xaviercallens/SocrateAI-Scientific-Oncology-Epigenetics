Written 2026-12-02 by SocrateAI Track D25 automated formal-verification agent; not human-checked.
Rule commit seen: 07ab535d4836b58a503e0c8769bbe47d49e686ec
Scope: Single-environment Lean 4 `v4.36.0` + pinned Mathlib4 `v4.36.0` kernel compilation of 3 new modules extending SocrateAI from 10 modules / 79 theorems to **13 modules / 110 kernel-verified theorems**.

## Summary of Kernel-Verified Results (`13/13` Modules, `110/110` Theorems, `4/4` Controls PASS)

- **Toolchain:** `leanprover/lean4:v4.36.0` (`commit 611c117bfaf7`), `Lake 5.0.0`, prebuilt `Mathlib4 v4.36.0` (`fc4f59e577fe`, `9,117` `.olean` files).
- **Real Kernel Controls (`4/4 PASS`):**
  - `PC_positive_rfl`: `rc=0`, axioms `[]` (`1.117s`)
  - `N1_sorry`: `sorryAx` caught (`1.13s`)
  - `N2_custom_axiom`: custom axiom `nc_bad` caught (`1.112s`)
  - `N3_false_rfl`: `rc=1`, rejected by kernel (`1.114s`)
- **All 10 prior modules (`D17`: 5 modules / 35 theorems; `D21`: 5 modules / 44 theorems):** verified byte-identical via SHA-256 comparison against the D21 audit baseline and re-compiled cleanly (`79/79` theorems PASS).
- **3 New D25 Pinned-Mathlib Modules (`31/31` theorems, `0` errors, `0` warnings, `0` `sorryAx`, `0` custom axioms, `0` blanket `import Mathlib`):**
  1. `GeneralKStratumMH.lean` (`SocrateAI.GeneralKStratumMH`, `9/9` theorems, `0` warnings, `2.176s`, sha256 `c02244068dbec1f0`): generalizes `SimpsonReversal.lean` from `k = 2` to arbitrary finite index sets `s : Finset ι` (`mhDen_pos`, `mhNum_eq_weighted_sum`, `mhOR_gt_one_of_all_gt_one`, `mhOR_lt_one_of_all_lt_one`, `mhOR_ge_lower_bound`, `mhOR_le_upper_bound`, `mhOR_convex_hull`, `mhOR_eq_const_of_uniform_or`, `mhOR_strict_between`).
  2. `F8_JacobianStability.lean` (`SocrateAI.F8JacobianStability`, `14/14` theorems, `0` warnings, `2.244s`, sha256 `588543c879e25700`): formalizes `(F1, F2, J11, J12, J21, J22)` verbatim from `lean/MethylationNecessity.lean` and kernel-certifies the complete exact rational three-equilibrium saddle-node bistable triad at `(k1=1/115, k2=4/9, k3=1, k4=1, a=88/115, b=56/9, c=0, d=0)` plus exact coupled clonal-growth gaps `(1/4)*g0*alpha` and `(38/77)*g0*alpha`.
  3. `CEGIS_GateSoundness.lean` (`SocrateAI.CEGISGateSoundness`, `8/8` theorems, `0` warnings, `2.666s`, sha256 `61318b302af9748c`): formalizes `symmetry_implies_non_injective` (0 axioms `[]`), `f2v2_convex_lower_bound`, `f2v2_convex_upper_bound`, `f2v2_excess_share_pos_and_le_one`, `bounded_prior_positivity`, `bounded_prior_ratio_bounds`, and both weak (`jensen_convex_two_point_exp`) and strict (`jensen_strict_two_point_exp`) two-point Jensen convexity of `Real.exp` showing bistable two-state mixture hazard strictly exceeds unimodal mean-state hazard.
- **Grand Total:** `13/13` modules, `110/110` theorems kernel-verified in `31.628s`, `100%` `#print axioms` coverage, exclusively standard axioms (`[]` or `[propext, Classical.choice, Quot.sound]`).

## Files opened

- Read-only repository references:
  - `lean/MethylationNecessity.lean` (verified verbatim polynomial definitions of `F1`, `F2`, `J11`, `J12`, `J21`, `J22`)
  - `sim/ext_pr_check.py` (mechanical PR format gate)
- Scratch workspace inputs (never modifying the 10 prior `.lean` modules or the git repository):
  - `lean4_env/SocrateAI/SimpsonReversal.lean`
  - `lean4_env/SocrateAI/EpigeneticClonalCoupling.lean`
  - `lean4_env/SocrateAI/IdentifiabilityCerts.lean`
  - `run_lean4_kernel_audit.py`
  - `lean4_kernel_audit_report.json`
  - `assemble_d21_kernel_verified.py`

## Search record

- No external web searches or database queries were performed; Track D25 is purely formal mathematics and Lean 4 `v4.36.0` kernel compilation.
- Local symbolic algebraic inspection (Python `fractions` and `sympy`) was used once before authoring `F8_JacobianStability.lean` to compute the exact rational equilibria and exact Jacobian trace/determinant of the D20 Z3 witness.
- Lean 4 `v4.36.0` kernel compilation (`lake env lean`) ran iteratively until all 3 new modules compiled with exit code `0`, `0` errors, `0` warnings, `0` `sorryAx`, and `100%` `#print axioms` coverage, followed by a full 13-module + 4-control batch audit (`run_d25_full_13module_audit.py`).

## Opposite findings

- **Real mathematical catch on the D20 Z3 witness in `F8_JacobianStability.lean`:** The D20 Z3 query constrained `F1 = 0 ∧ F2 = 0` at two distinct open-simplex points `(5/8, 1/4)` and `(23/64, 1/2)` without constraining Jacobian determinants. Exact evaluation of the 2x2 Jacobian in D25 proved that `S_mid = (5/8, 1/4)` has `tr(J) = -154/45 < 0` but **strictly negative determinant `det(J) = -20/69 < 0`** — meaning `(5/8, 1/4)` is a **hyperbolic saddle separatrix**, NOT a locally asymptotically stable attractor! Solving the exact polynomial system for the same rational parameters (`k1=1/115, k2=4/9, k3=1, k4=1, a=88/115, b=56/9, c=0, d=0`) uncovered the true low-methylation locally asymptotically stable attractor `S_low = (345/352, 1/154)` (`tr = -256637/106260 < 0`, `det = 3040/5313 > 0`), certifying together with `S_high = (23/64, 1/2)` (`tr = -8399/1656 < 0`, `det = 608/1035 > 0`) a complete three-equilibrium bistable switch.
- **Governance & dual-environment caveat (single-env vs `Tier [A]`):** All `13/13` modules (`110/110` theorems) are genuinely compiled by the Lean 4 `v4.36.0` kernel inside a single local scratch environment (`lean4_env/`). Under SocrateAI governance, this constitutes a **Single-Environment Lean 4 `v4.36.0` Kernel-Verified candidate**, NOT yet `Tier [A]`. Promotion to `Tier [A]` in `program/CLAIMS.psv` still requires the host dual-environment `ENV_A` + `ENV_B` gate (`sim/lean_gate_file.py`) and human review.
- **Scope boundary:** These theorems prove algebraic, order-theoretic, and elementary real-analytic statements over `ℝ` and finite sets `Finset ι`. They do NOT prove Hartman-Grobman trajectory convergence, finite-sample statistical variance, biological tissue dynamics, or any clinical claim.

## Exploratory

- Future formalization candidates (not proved here):
  1. Formalizing the Hartman-Grobman / Lyapunov local asymptotic stability implication (`tr(J) < 0 ∧ det(J) > 0 → local exponential stability`) directly in Mathlib4 ODE analysis rather than certifying only the algebraic Routh-Hurwitz trace/determinant signs.
  2. Extending `GeneralKStratumMH.lean` with exact finite-sample Robins-Breslow-Greenland variance positivity and Breslow-Day homogeneity bounds.
  3. Connecting `jensen_strict_two_point_exp` in `CEGIS_GateSoundness.lean` directly to `bistable_growth_gap_attractors_exact` in `F8_JacobianStability.lean` via a cross-module theorem importing both SocrateAI namespaces once integrated into `lean/` under host dual-env governance.
