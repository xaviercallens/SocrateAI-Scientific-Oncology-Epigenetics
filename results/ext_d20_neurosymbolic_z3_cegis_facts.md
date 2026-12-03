Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61
Stream: GOAL-D20 / LOOP-D20 — Neuro-Symbolic Z3 SMT + SymPy CEGIS, Structural Identifiability, and CellGemma encoded policy checks (solver results writer-reported).

## Provenance and Engine Environment
- Python environment: `z3-solver 5.4.1`, `sympy 1.14.0`.
- Total live runtime: `2.425s` (writer-reported: the writer states every result was computed live with zero hardcoded outputs; no Z3 or SymPy source is in this branch, so this cannot be reproduced from it).
- Research-only scope (`layers/POLICY.md`): purely mathematical/symbolic verification and virtual-cell prior safety gating; zero NHANES outcome access, zero clinical guidance, zero regimen advice.

## Files opened
- `<repo>/lean/MethylationNecessity.lean` (sha256: `6c267c591ffe83df`)
- `<repo>/lean/DualModel.lean` (sha256: `b5675bde72f7aa9d`)
- `<repo>/sim/ext_pr_check.py`
- `d12_payload/d12_panel_spec.json` (45 perturbations; sha256: `2aeb19639f0b446a`)
- `d13_payload/pr_files/ext_d13_alphaevolve_r3_results.json` (sha256: `a6e175ef25cc1fab`)
- `d15_payload/pr_files/ext_d15_f6_within_stratum_cbioportal.json` (sha256: `c4affc56157c6663`)
- `d16_payload/pr_files/ext_d16_cellgemma_exvivo_calibration.json` (29 DepMap targets; sha256: `12d9a8dc9d9a1b54`)

## Search record
- Zero external web searches were required or performed in D20; all empirical inputs were loaded locally from verified D12/D13/D15/D16 artifacts and repository Lean files (`lean/MethylationNecessity.lean`, `lean/DualModel.lean`).
- Live SMT queries executed in Z3 (`QF_NRA`, `QF_NIA`, `QF_LRA`+Booleans): **20 core theorems/checks** across Modules A and C (`17 UNSAT` universal proofs + `3 SAT` exact rational/integer witnesses), plus **180 per-perturbation Z3 satisfiability checks** across the 45 D12 perturbations (provenance-verified and strict-bundled regimes), plus **6 Z3 + 2 SymPy live planted-fault checks** in Module D.
- Live symbolic algebra executed in SymPy: **7 structural identifiability Jacobians** (exact rank, nullspace basis, Lie scaling/shift symmetries, and closed-form symbolic inverses) plus 2 SymPy planted-fault rank-collapse verifications.

## Summary of Live Neuro-Symbolic Results

### Module A — Z3 SMT CEGIS Universal Invariants & Synthesized Witnesses
1. **DualModel monotonicity & risk bounds (`A1`)**: Z3 reported `UNSAT` (writer-reported) on violations of `r*rho >= 0`, `H > 0`, strict monotonicity in `E = exp(g*t) > 1` (0.00312s), and `0 <= 1 - E < 1`, `1 - E <= H`, monotonicity in `H` (0.0006s).
2. **F2 excess washout CEGIS (`A2`)**: Z3 automatically synthesized an exact rational `SAT` counterexample breaking `F2_v1` (`h_n=1, h_c2=3/2, w=1/2 => h_f_v1=3/4, excess_share=-1/2`), and proved `UNSAT` (zero negative excess shares across all reals `h_c2 > h_n > 0, w in (0, 1]`) for repaired `F2_v2`.
3. **F6 Simpson reversal vs Mantel-Haenszel convexity (`A3`)**: Z3 synthesized an exact positive-integer Simpson reversal witness (`SAT`): Stratum 1 `(1,1,49,50)` (`OR_1=50/49 > 1`), Stratum 2 `(2,3,27,50)` (`OR_2=100/81 > 1`), yet pooled `OR_pool=75/76 < 1` while `OR_MH=14200/12199 > 1`. Over ALL positive reals (`QF_NRA`), Z3 reported `UNSAT` (writer-reported) on `OR_MH <= 1` when `OR_1 > 1, OR_2 > 1` AND proved the full convex-hull bound `min(OR_1, OR_2) <= OR_MH <= max(OR_1, OR_2)` (`UNSAT`).
4. **F7b Antagonistic Competition (`A4`)**: Z3 reported `UNSAT` (writer-reported) on non-conservation `dW + dN + dP != 0` on `W + N + P = 1` (for both the spatial colonization-displacement field and the D13 replicator-mutator field), `UNSAT` on outward flow across all 3 simplex boundaries (`W=0, N=0, P=0`), and `UNSAT` on `dP >= 0` whenever `N>0, P>0, c_NP>0, mu_P=0` and `c_NP*N > r_P*W`.
5. **F8 Epigenetic Bistable Coupling (`A5`)**: Directly on all 10 real variables of `MethylationNecessity.lean`, Z3 reported `UNSAT` (writer-reported) in `0.00576s` when `a=0, d=0` (confirming at most one open-simplex steady state); when collaborative feedback `a>0, b>0` is enabled, Z3 synthesized an exact rational bistable pair (`m_1=1/4 < m_2=1/2`, `a=88/115, b=56/9`, exact zero fraction residuals); and Z3 reported `UNSAT` (writer-reported) on `g(m_high) <= g(m_low)` for `g(m) = g0*(1 + alpha*m)` with `g0 > 0, alpha > 0`.

### Module B — SymPy Exact Structural Identifiability & Lie Symmetries (7 Models)
- **Rank-deficient (3/7)**: `DualModel_r_rho` (`rank 2/3`, nullspace `['-r/rho', '1', '0']`, Lie symmetry `r -> k*r, rho -> rho/k`), `F4_AgeOnly` (`rank 2/3`, nullspace `['-c0', '-c1', '1']`), `F7a_Unpaired_P_only` (`rank 2/3` over `[r_P, c_NP, N_unobs]`, nullspace `['0', '-c_NP/N_unobs', '1']`, and `rank 1/2` on single-timepoint `[r_P, c_NP]` with nullspace `['N_unobs/W1', '1']`).
- **Full rank (4/7)**: `F4_PairedMeth` (`3/3`), `F6_WithinStratum` (`3/3`, symbolic inverse `gamma = log(h_1_FGA2/h_1_FGA1)/(-FGA_1 + FGA_2)`), `F7b_Paired_N_and_P` (`3/3`, exact closed-form inverses for `r_N, r_P, c_NP`), and `U1ab_LinearPlusJumpClock` (`2/2`, `r_0 = (M_a1_s0 - M_a2_s0)/(a1 - a2)`, `Delta = -M_a2_s0 + M_a2_s1`).

### Module C — CellGemma encoded policy checks, tautological by construction (writer-reported Z3 over 45 D12 Perturbations + 29 D16 DepMap Targets)
- **Encoded policy checks (`4/4` `UNSAT`, writer-reported; each only shows that the hand-written policy encoding blocks what it was written to block, so it is not a safety proof of CellGemma)**: `T1_NoPanEssentialLeak`, `T2_NoMissingMHCI`, `T3_MeanShiftShrinkageInvariant`, and `T4_BoundedPriorOutput`.
- **Exact live Z3 partition of the 45 D12 perturbations (with D16 provenance-verified controls)**: `{"BLOCKED_PAN_ESSENTIAL_CONFOUNDER": 4, "ELIGIBLE_BUNDLED_LIVE_CLEAN": 14, "ELIGIBLE_BUNDLED_LIVE_VIABILITY_CAVEAT": 3, "ELIGIBLE_EXTERNAL_CTRL_CLEAN": 17, "ELIGIBLE_EXTERNAL_CTRL_VIABILITY_CAVEAT": 4, "NEGATIVE_CONTROL_CLEAN_ANCHOR": 3}`.
- **Exact live Z3 partition under strict live-bundled HF controls only (`k562` + `tahoe`)**: `{"ADMISSIBLE_BUNDLED_CLEAN": 14, "ADMISSIBLE_BUNDLED_VIABILITY_CAVEAT": 3, "BLOCKED_PAN_ESSENTIAL_CONFOUNDER": 4, "BLOCKED_PENDING_EXTERNAL_NATIVE_CONTROL": 22, "BUNDLED_NEGATIVE_CONTROL_CLEAN": 2}`.
- **Z3 satisfiability counts**: `41/45` prior-satisfiable and `38/45` `alpha`-calibration-satisfiable with provenance-verified controls; `19/45` prior-satisfiable and `17/45` `alpha`-satisfiable under strict live-bundled controls only.

### Module D — Planted-Fault Verification Harness
- **Writer-reported score `8/8`**: Every single deliberate sabotage (`PF1`–`PF8`: removing `F2_v2` positivity clamp, breaking `F7` area sum, inverting MH sign, leaking `MYC` into `alpha`, bypassing `|z|>=2.0`, collapsing `F4_PairedMeth` methylation variance, removing `U1ab` jump observations, and routing `B2M` into `k562`) was caught live by Z3 (`SAT` violation witness) or SymPy (exact Jacobian rank drop).

## Opposite findings
- **SMT solver limitations on transcendental functions (`exp`, `log`)**: Z3's nonlinear real arithmetic engine (`QF_NRA` / `nlsat`) decides polynomial formulas over real closed fields (`R`), NOT native transcendental functions such as `exp(g*t)` or `exp(-H)`. Therefore, `A1` (`DualModel`) and `C_T3` (`exp(log_g)`) rely on exact algebraic abstractions (`E = exp(-H) in (0, 1]` with convexity inequality `1 - H <= E`, and `log_g == 0 => E_fac == 1`). Proving properties that depend on transcendental identities themselves (e.g., `exp(a+b) = exp(a)*exp(b)` or `exp(log(2)) = 2`) still requires an interactive theorem prover such as Lean 4 (`lean/DualModel.lean`).
- **QF_NRA degree scaling limit on simultaneous Jacobian stability**: While Z3 solved the 10-variable quadratic uniqueness proof `a = d = 0` in `0.00576s` and synthesized an unrestricted 10-variable rational steady-state pair for `a > 0, b > 0` in `0.00539s`, adding two simultaneous quartic Jacobian determinant inequalities (`det(J(u1,m1)) > 0` and `det(J(u2,m2)) > 0`) caused unrestricted `QF_NRA` to return `unknown` at a 15-second timeout. Formal asymptotic stability of bistable switches therefore benefits from hybrid witness-checking (Z3 or numerical discovery followed by Lean 4 / exact rational eigenvalue verification).
- **Structural vs practical identifiability gap**: SymPy's symbolic Jacobian rank (`Module B`) proves *local structural identifiability* in the zero-noise limit, NOT finite-sample statistical precision. A full-rank model (`F4_PairedMeth`, `F6_WithinStratum`, `F7b_Paired_N_and_P`, `U1ab`) can still exhibit a sloppy Fisher Information Matrix or insufficient statistical power if event counts or covariate dispersion are too small (as mapped empirically in D8 and D13).
- **CellGemma pre-GPU readiness boundary**: Under strict live-bundled controls only (`k562` and `tahoe`), `22/45` D12 perturbations remain blocked by Z3 (`BLOCKED_PENDING_EXTERNAL_NATIVE_CONTROL`) until external native control datasets (`hepg2`, `parse`, `tisch`, `sciplex`, `emeraldbay`) are locally staged and validated; additionally `4/45` (`DNMT1`, `UHRF1`, `MYC`, `GAPDH`) are permanently excluded from `calibration_slope_alpha` due to Open Targets DepMap pan-essentiality, and `7/45` carry context-selective viability caveats (`SETD2`, `SUZ12`, `EED`, `ARID1A`, `KMT2D`, `CREBBP`).

## Exploratory
- `F8_EpigeneticBistableCoupling` (`g(m) = g0*(1 + alpha*m)` coupled to the 8-constant collaborative methylation switch of `lean/MethylationNecessity.lean`) is an exploratory mechanistic bridge connecting epigenetic bistability to clonal growth bifurcation; it has NOT yet been integrated into `cellmodel/` or tested against empirical clonal-tracking data.
- Extending Module A's CEGIS loop to automatically synthesize Lean 4 proof terms (or exact rational stability certificates for `F8` Jacobian eigenvalues) and coupling Module B to differential-algebraic Lie-derivative global identifiability (for multi-compartment Riccati ODEs) are exploratory next steps.

## Corrections after review (2026-12-03)
Reviewer: Claude Sonnet 5.5 (correction pass); not human-checked. Rule commit seen unchanged.
- Relabelled Module C (`C_T1..C_T4`, JSON key `safety_theorems` renamed `encoded_policy_checks`, `safety_theorems_proved_count` renamed `encoded_policy_checks_unsat_count_writer_reported`, PSV ids `C_policy_check_T*`) as encoded policy checks, tautological by construction; removed 'formal safety proofs / Formal Safety Verification Engine' wording in the title, stream line and headings.
- Marked every Z3 and SymPy result (UNSAT/SAT statuses, timings, ranks, nullspaces, planted faults 8/8, `2.425s`, 'zero hardcoded outputs, live') writer-reported: no Z3 or SymPy source is in the branch, so none can be reproduced from it. `verified: true` keys in the JSON mean only 'solver reported as expected'; explained in `metadata.reviewer_note_2026_12_03`.
- Kept and flagged as recomputable by hand (reviewer recomputed, MATCH, per caller's check): Simpson witness (1,1,49,50)/(2,3,27,50); bistable witness `a=88/115, b=56/9, m=1/4, 1/2`; partition counts. Reviewer additionally recounted from `per_perturbation_z3_audit` in the JSON: provenance partition 14+3+4+17+4+3=45 MATCH; strict-bundled 14+3+4+22+2=45 MATCH; satisfiable totals 41/38/19/17 MATCH. This checks internal consistency of the JSON only, not the Z3 statuses behind it.
- A1 and C_T3 rest on algebraic abstractions of `exp`/`log` (the branch's own opposite finding); stated in JSON `review_status_2026_12_03.abstraction_caveat`.
- Merged D12 corrections (2026-12-02) say several Axis 2B rows (`B2M`, `HLA-A`, `GPNMB`, `STAT1`) do not match their decoders; D20 partition buckets (for example `ELIGIBLE_EXTERNAL_CTRL_CLEAN`) were computed on the uncorrected D12 panel and do not reflect that. Not recomputed.
- PSV: field count unchanged (6 fields); only text columns edited. JSON reloaded OK.
- Not fixable by editing: the Z3/SymPy results themselves.
- Second pass (2026-12-03): absolute host paths replaced by `<repo>`. Residual wording noted by the re-check and left as is: JSON keys `module_c_cellgemma_formal_safety_verifier` and `executive_counts.z3_module_c_safety_unsat` keep their names; read them as 'encoded policy checks', as relabelled in the corrections above.
