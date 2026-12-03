Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, exact DOP853 bistable ODE & Jacobian eigenvalue verification, LOOP-D24 evolutionary repair log, integrated neuro-symbolic Gate E2+ (Z3 UNSAT + SymPy), 200-world Monte Carlo power sweeps, MAP-Elites archive, planted-fault audit (7/7), and opposite findings for Stream D24 AlphaEvolve Round 4 (`results/ext_d24_alphaevolve_r4_f8_bistable.json`, `results/ext_d24_alphaevolve_r4_f8_summary.psv`).
Synthetic simulations only (`layers/POLICY.md`); the scratch script that produced them is not in this branch, so the simulation numbers are writer-reported and cannot be reproduced from here. Zero NHANES, SEER, or patient-level outcome data accessed; zero clinical guidance or regimen advice.

# Hand-Back Facts: Stream D24 — AlphaEvolve Round 4 (`F8_EpigeneticBistableCoupling`: Bulk Methylation Array vs Single-Molecule PacBio HiFi `pacsomatic` `MM/ML` Against Smooth Linear Drift Rival `R8`)

## Rule commit seen: 07ab535d4836b58a503e0c8769bbe47d49e686ec

## Files opened
Stream D24 is `blind: no` (100% synthetic `0-issue` mechanistic evolutionary sandbox anchored on exact algebraic witnesses from `lean/MethylationNecessity.lean`, `lean/DualModel.lean`, and Stream `D20`). Files opened read-only:
1. Repository formal models & PR gate (read-only at `07ab535d4836b58a503e0c8769bbe47d49e686ec`): `lean/MethylationNecessity.lean` (`F1`, `F2`, `J11`–`J22`, `unique_of_a_d_zero`, `witness_cd_zero`), `lean/DualModel.lean` (`hazard = r*rho*(exp(g*t)-1)/g`), `.claude/skills/pacsomatic/SKILL.md` (`MM/ML` single-molecule modification tags), `sim/ext_pr_check.py`.
2. Scratch reference anchors (read-only): `d20_payload/pr_files/ext_d20_neurosymbolic_z3_cegis.json` (Module A5 `F8` exact rational witness `k1=1/115, k2=4/9, k3=1, k4=1, a=88/115, b=56/9`), `run_d13_alphaevolve_r3.py`, `assemble_d13_payload.py`, and `run_d20_neurosymbolic_cegis.py`.

Zero repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d24_alphaevolve_r4_f8_bistable.json` — Complete machine-readable results for exact DOP853 bistable ODE & Jacobian eigenvalue verification (`D20` Z3 witness + `Lean` `witness_cd_zero`), live integrated `Z3`/`SymPy` Gate `E2+`, `E0`–`E4` gates and 200-world Monte Carlo power/Vuong sweeps for `F8a_BulkArrayMeanOnly`, `F8b_BulkPlusEventCurvature`, and `F8c_SingleMoleculeHiFi_pacsomatic` vs `R8_LinearMethDrift`/`R8_UnimodalDrift`, multi-witness sensitivity table, MAP-Elites archive, targeted-import zero-`sorry` Lean 4 obligation, and `7/7` planted-fault harness.
- `results/ext_d24_alphaevolve_r4_f8_summary.psv` — Pipe-separated comparison matrix across all `F8` variants and sub-checks.
- `results/ext_d24_alphaevolve_r4_f8_facts.md` — This hand-back report.

## Master Quantitative Tables (`[V]` 100% Synthetic Local Run `2026-12-02`)

### Table 1 — Exact 8-Constant Collaborative Methylation ODE (`F1`, `F2`) Equilibria, Jacobian Eigenvalues & `DOP853` Basin Verification
Solved via `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-12, atol=1e-14)` from opposite initial basins and near-saddle perturbations:
- **Equilibria of the `D20` Z3 witness (`k1=1/115, k2=4/9, k3=1, k4=1, a=88/115, b=56/9, c=0, d=0`):** The ODE has **three exact rational open-simplex equilibria** (checked exactly by an independent recomputation, see corrections), converging to `E_low = (345/352, 1/154)` and `E_high = (23/64, 1/2)` with max DOP853 error **`4.644e-13`** (and Lean `witness_cd_zero` max DOP853 error **`3.655e-13`**). The point `(u1=5/8, m1=1/4)`, which the writer says `D20` listed, has `det < 0` (a saddle) (`det = -20/69 < 0`, `lambda_max = +0.0827`), and the low-methylated node with negative trace and positive determinant is **`(u0=345/352, m0=1/154)`** (`tr = -256637/106260 < 0`, `det = +3040/5313 > 0`, `eigs = [-2.1489144, -0.26626535]`).

| Witness & Equilibrium | `u` (exact / float) | `m` (exact / float) | `h = 1-u-m` | `Trace` (exact / float) | `Det` (exact / float) | Jacobian Eigenvalues | Stability Class |
|---|---|---|---|---|---|---|---|
| `D20_Z3:E_low_attractor` | `345/352` (`0.98011364`) | `1/154` (`0.00649351`) | `3/224` | `-256637/106260` (`-2.41517975`) | `3040/5313` (`0.57218144`) | `[-2.1489144, -0.26626535]` | **LOCALLY_ASYMPTOTICALLY_STABLE_NODE** |
| `D20_Z3:E_saddle_separatrix` | `5/8` (`0.625`) | `1/4` (`0.25`) | `1/8` | `-154/45` (`-3.42222222`) | `-20/69` (`-0.28985507`) | `[-3.50492167, 0.08269944]` | **HYPERBOLIC_SEPARATRIX_SADDLE** |
| `D20_Z3:E_high_attractor` | `23/64` (`0.359375`) | `1/2` (`0.5`) | `9/64` | `-8399/1656` (`-5.0718599`) | `608/1035` (`0.58743961`) | `[-4.95326342, -0.11859648]` | **LOCALLY_ASYMPTOTICALLY_STABLE_NODE** |
| `Lean_cd0:E_low_attractor` | `17/20` (`0.85`) | `1/20` (`0.05`) | `1/10` | `-8094` (`-8094.0`) | `546161` (`546161.0`) | `[-8025.95061543, -68.04938457]` | **LOCALLY_ASYMPTOTICALLY_STABLE_NODE** |
| `Lean_cd0:E_saddle_separatrix` | `10285/12792` (`0.80401814`) | `23/287` (`0.08013937`) | `253/2184` | `-651227/78` (`-8349.06410256`) | `-516232` (`-516232.0`) | `[-8410.44397756, 61.379875]` | **HYPERBOLIC_SEPARATRIX_SADDLE** |
| `Lean_cd0:E_high_attractor` | `1/4` (`0.25`) | `3/5` (`0.6`) | `3/20` | `-14121` (`-14121.0`) | `9420488` (`9420488.0`) | `[-13418.97247773, -702.02752227]` | **LOCALLY_ASYMPTOTICALLY_STABLE_NODE** |

### Table 2 — LOOP-D24 Evolutionary Repair & Integrated Gate `E2+` (`Z3` `< 50 ms` + `SymPy`) Summary
Biological Polycomb benchmark: `m_low = 0.15`, `m_high = 0.75`, `g_0 = 0.045 yr^-1`, `alpha = 1.15` (`g_low = 0.05276 yr^-1`, `g_high = 0.08381 yr^-1`, age-65 hazard ratio `4.875x`), with exact Jensen-convex mixture hazard `h_F8(a_i) = (1 - p_high_i) * h_clone(g_low, a_i) + p_high_i * h_clone(g_high, a_i)` vs mandatory 1-parameter smooth-drift rival `R8_LinearMethDrift` (`h_R8 = h_0(a_i) * exp(xi * m_bar_i)`).

| Variant | Gates (`E0`–`E4` + `E2+`) | `Z3` (`4` UNSAT) | `SymPy` Rank (`Null Dim`) | `5p` `FIM` `corr_cond` (`3p`/Epi `cond`) | Profile Flat `@180` | `min_N` vs Rival (Asimov / MC 200w) | MAP-Elites Verdict |
|---|---|---:|---|---:|---:|---|---|
| `F8a_BulkArrayMeanOnly` | `E0:P, E1:P, E2:P, E2+:F, E3:F, E4:P` | `23.61 ms` | `2/4` (`2`: 2D Lie sym.) | `150058.94` (`4190.81`) | `100%` | `5,514` / `>3000` | writer's label `REJECT_BULK_ARRAY_UNIDENTIFIABLE` (gate outcome on synthetic data, not a verdict) |
| `F8b_BulkPlusEventCurvature` | `E0:P, E1:P, E2:P, E2+:P, E3:F, E4:P` | `22.43 ms` | `4/4` (`0`: 2x2 exp curv.) | `30862.0` (`786.06`) | `100%` | `612` / `1,000` | writer's label `CONDITIONAL_HIGH_N_CURVATURE_ONLY` (sandbox label) |
| `F8c_SingleMoleculeHiFi_pacsomatic` | `E0:P, E1:P, E2:P, E2+:P, E3:P, E4:P` | `19.43 ms` | **`6/6`** (`0`: direct modes) | **`4483.33`** (Epi **`3.65`**) | **`0%`** | **`1`** / **`30`** | writer's label `ARCHIVED_MODERATE_HIFI_PACSOMATIC` (sandbox label) |

### Table 3 — Bulk Methylation Array Sweeps (`F8a_BulkArrayMeanOnly` vs `F8b_BulkPlusEventCurvature`, `200`-World Exact Poisson MC)
- **`F8a_BulkArrayMeanOnly`** (realistic age-correlated bulk array: `r(a, m_bar) = 0.7931`, `std(m_bar) = 0.0721`): even when an oracle supplies exact `(m_low, m_high)`, bulk `m_bar_i` achieves only `Asimov LR = 1.424` vs `R8_LinearMethDrift` at `N = 1,000` events (`MC power = 0.110`, `Vuong = 0.045`), giving **`min_N = 5,514` events** for `80%` Asimov separation in this synthetic set-up.
- **`F8b_BulkPlusEventCurvature`** (idealized wide-range age-decoupled bulk cohort: `r(a, m_bar) = -0.0017`, `std(m_bar) = 0.197`): nonlinear hazard curvature separates (in the synthetic model) `F8` from `R8_LinearMethDrift` at **`min_N = 612` events** Asimov (`MC power = 0.830` at `N = 1,000`, `0.995` at `N = 3,000`), yet still leaves unknown `m_high` 100% profile-flat (`max profile LR = 0.020` at `N = 1,000`).

| Events (`N`) | `F8a` LR vs Null (MC) | `F8a` LR vs `R8` (Asimov / MC / Vuong) | `F8b` LR vs Null (MC) | `F8b` LR vs `R8` (Asimov / MC / Vuong) |
|---:|---|---|---|---|
| 60 | `1.842` (0.300) | `0.0854` (`0.060` / MC `0.000` / Vuong `0.000`) | `13.144` (0.950) | **`0.7696`** (`0.142` / MC **`0.025`** / Vuong `0.030`) |
| 120 | `3.684` (0.525) | `0.1708` (`0.070` / MC `0.000` / Vuong `0.015`) | `26.288` (1.000) | **`1.5393`** (`0.237` / MC **`0.165`** / Vuong `0.055`) |
| 180 | `5.526` (0.715) | `0.2562` (`0.080` / MC `0.000` / Vuong `0.015`) | `39.432` (1.000) | **`2.3089`** (`0.330` / MC **`0.195`** / Vuong `0.045`) |
| 300 | `9.209` (0.920) | `0.4271` (`0.100` / MC `0.020` / Vuong `0.030`) | `65.72` (1.000) | **`3.8482`** (`0.501` / MC **`0.360`** / Vuong `0.100`) |
| 500 | `15.349` (0.990) | `0.7118` (`0.135` / MC `0.025` / Vuong `0.015`) | `109.533` (1.000) | **`6.4137`** (`0.717` / MC **`0.590`** / Vuong `0.135`) |
| 1,000 | `30.698` (1.000) | `1.4235` (`0.222` / MC `0.110` / Vuong `0.045`) | `219.067` (1.000) | **`12.8275`** (`0.948` / MC **`0.830`** / Vuong `0.280`) |
| 3,000 | `92.095` (1.000) | `4.2706` (`0.542` / MC `0.500` / Vuong `0.175`) | `657.201` (1.000) | **`38.4824`** (`1.000` / MC **`0.995`** / Vuong `0.595`) |

### Table 4 — Single-Molecule PacBio HiFi `pacsomatic` (`F8c_SingleMoleculeHiFi_pacsomatic`, `K = 20` Reads/Donor, `sigma_mol = 0.08`)
Evaluated on the **exact same realistic age-correlated donor cohort as `F8a`** (`r(a, m_bar) = 0.793`). Single-molecule `MM/ML` bimodal EM vs maximally conservative free-per-donor-variance `R8_UnimodalDrift` achieves **`100%` (200/200) Monte Carlo power at `N = 30` donors** (`Asimov LR = 751.1`, `median 2*Delta_LL = 735.2`), collapsing 5-parameter collinearity **`33.5x`** (`150,058.9 -> 4,483.3`) and recovering exact attractors (`m_low_hat = 0.1508`, `m_high_hat = 0.7498` at `N = 180`).

| Donors (`N`) | Asimov Epiallele `LR` vs `R8_Unimodal` | `MC` Power (`200w`) Bimodal vs `R8` | Recovered `m_low` / `m_high` | `r(p_hat, p_true)` | Survival `alpha > 0` `LR` (Asimov / MC `200w`) |
|---:|---:|---|---|---:|---|
| 30 | **`751.09`** | **`1.000`** (`med=735.24`) | `0.1513` / `0.7503` | `0.7167` | `1.059` (0.177 / MC `0.080`) |
| 60 | **`1502.18`** | **`1.000`** (`med=1426.24`) | `0.151` / `0.75` | `0.7744` | `2.117` (0.307 / MC `0.160`) |
| 120 | **`3004.35`** | **`1.000`** (`med=2841.8`) | `0.151` / `0.7506` | `0.7966` | `4.235` (0.539 / MC `0.230`) |
| 180 | **`4506.53`** | **`1.000`** (`med=4276.37`) | `0.1508` / `0.7498` | `0.7793` | `6.352` (0.712 / MC `0.310`) |
| 300 | **`7510.88`** | **`1.000`** (`med=7043.95`) | `0.151` / `0.7499` | `0.7847` | `10.586` (0.902 / MC `0.495`) |
| 500 | **`12518.14`** | **`1.000`** (`med=11785.0`) | `0.151` / `0.7499` | `0.7924` | `17.644` (0.988 / MC `0.805`) |

**Multi-Witness Contrast Sensitivity (`F8c_SingleMoleculeHiFi_pacsomatic`, `K = 20` HiFi reads/donor, `sigma_mol = 0.08`):**

| Bistable Witness Contrast | `m_low` | `m_high` | `Delta_m` | Asimov `LR` / Donor (`K=20`) | Asimov `LR` at `N=30` | `min_N` Donors (`80%` Power vs `R8_Unimodal`) |
|---|---:|---:|---:|---:|---:|---:|
| `D20_saddle_to_high_0p25_vs_0p50` | `0.25` | `0.5` | `0.25` | `3.073` | **`92.2`** | **`3`** |
| `D20_exact_attractors_1over154_vs_0p50` | `0.006494` | `0.5` | `0.493506` | `18.373` | **`551.2`** | **`1`** |
| `Lean_witness_cd_zero_0p05_vs_0p60` | `0.05` | `0.6` | `0.55` | `21.995` | **`659.86`** | **`1`** |

### Table 5 — Planted-Fault Verification Suite (`7/7` Caught, `100%`)

| Planted Fault ID | Catching Gate | Result | Exact Verification Detail |
|---|---|---|---|
| `PF1_NonCollaborativeNoBistability` | `E2+/Z3` | `CAUGHT` | a=0, d=0 bistability claim refuted by Z3 QF_NRA (status=unsat; matching MethylationNecessity.lean:unique_of_a_d_zero) |
| `PF2_NegativeSwitchFraction` | `E2+/Z3` | `CAUGHT` | Z3 synthesized counterexample with p_high=-1 < 0 driving h_F8 <= 0 (status=sat) |
| `PF3_InvertedGrowthCoupling` | `E2+/Z3` | `CAUGHT` | alpha < 0 violates g(m_high) >= g(m_low) universally (Z3 UNSAT on monotonicity; status=unsat) |
| `PF4_BrokenJensenMixture` | `E2+/Z3` | `CAUGHT` | Dropped weight conservation (w1=1, w2=p_high -> sum=1+p_high != 1) violates h_F8 <= h_high bracket (Z3 counterexample status=sat) |
| `PF5_ZeroVarianceMethylation` | `E2+/SymPy` | `CAUGHT` | Constant methylation m_i = m_const collapses SymPy Jacobian rank to 2/3 (nullspace_dim=1) |
| `PF6_UnstableEquilibrium` | `E2+/Z3` | `CAUGHT` | Positive-trace Jacobian (tr=0.75, det=0.105, eigs=[0.1863, 0.5637]) rejected by tr<0 & det>0 stability gate (Z3 status=unsat) |
| `PF7_OutcomeLeakAST` | `E0/AST` | `CAUGHT` | AST guard caught 2 violations: Forbidden import: os; Forbidden outcome/data reference string: 'mortstat' |

## Reproducible Code, MAP-Elites Archive & Lean 4 Summary
- **Python Sandbox:** `run_d24_alphaevolve_r4_f8.py` (Python 3.12, `numpy 2.5.5`, `sympy 1.14.0`, `z3 5.4.1`, runtime `121.989s`), strictly isolated from any real patient or NHANES data (AST guard verified by `PF7_OutcomeLeakAST`).
- **MAP-Elites Archive:** Single passing cell `l1_epigenetic_bistable_coupling|k=1|moderate` occupied by **`F8c_SingleMoleculeHiFi_pacsomatic`** (`score = 6757.1321` (writer-reported, formula in a script not in this branch, not comparable), `code_sha256 = 1f56ae4c75923b2b`).
- **Lean 4 Obligation Emitted (`SocrateAI.F8_EpigeneticBistableCoupling`, `64` lines, targeted imports only, zero `sorry`/`admit`):** `growth_strict_sep`, `mixture_hazard_pos_and_bracket`, `jensen_gap_strict_pos`, and `d20_witness_three_equilibria_and_stability`.

## Search record
All Round-4 simulations, ODE integrations, symbolic checks, and Monte Carlo sweeps ran locally on `2026-12-02` with zero external network calls and zero access to NHANES/SEER:
1. Audited the `D20` Z3 witness (`k1=1/115, k2=4/9, k3=1, k4=1, a=88/115, b=56/9`) and `lean/MethylationNecessity.lean:witness_cd_zero` analytically and via `DOP853` (`rtol=1e-12, atol=1e-14`), listing the equilibria `E_low=(345/352, 1/154)`, `(5/8, 1/4)` (saddle) and `E_high=(23/64, 1/2)`.
2. Profiled `L-BFGS-B` survival MLEs across `200` worlds and implemented exact closed-form baseline hazard profiling (`c0_hat = sum(y) / sum(s_i)`), completing the entire 200-world benchmark across `F8a` (`7` event counts), `F8b` (`7` event counts), and `F8c` (`6` donor counts) in `121.989s`.
3. Writer reports running `sim/ext_pr_check.check()` on the 3 payload files (`0` failures); not re-run by the writer's reviewer in this sentence's form.

## Opposite findings
Synthetic-model caveats and limits (all writer-reported simulation outputs, unverified unless stated):
1. `F8a_BulkArrayMeanOnly`: the writer reports a 2D affine symmetry (SymPy rank `2/4`, nullspace dim `2`) between `(m_low, m_high, p_i)` and the bulk mean `m_bar_i`. On the synthetic age-correlated array (`r(a, m_bar) = 0.793`), the 5-parameter FIM `corr_cond = 150,058.9` (`max_VIF = 17,589.5`) and the `m_high` profile LR is flat (`0.031` at `N = 1,000` per the JSON). With exact `(m_low, m_high)` supplied, the Asimov LR against `R8_LinearMethDrift` is `1.424` at `N = 1,000` (`MC power = 0.110`, `Vuong = 0.045`); `min_N = 5,514` (Asimov).
2. `F8b_BulkPlusEventCurvature` (synthetic age-decoupled bulk cohort, `std = 0.197`, `r = -0.002`): `min_N = 612` events (Asimov), `N = 1,000` MC power `0.830`, `Vuong = 0.280`; the `m_high` profile stays flat (`max LR = 0.020` at `N = 1,000`).
3. The point `(5/8, 1/4)` the writer attributes to `D20` has `det = -20/69` and `lambda_max = +0.0827` (recomputed: MATCH). The `D20` file is not in this branch or on `main`, so what `D20` actually listed and its method are unverified.
4. `F8c`: finite read depth gives `r(p_hat, p_true) = 0.78–0.79`, and the survival-coupling arm (`alpha > 0`) needed `500` events at `MC power = 0.805` against an Asimov floor of `223` with noiseless `p_high`. Whether deeper coverage (`K = 50–100x`) would change this was not simulated.
5. Raw vs correlation-normalised joint FIM: `raw_cond = 1,296,598.85` (JSON) vs `corr_cond = 4,483.33`; the ratio `150,058.9 / 4,483.3 = 33.5` compares `F8a` with `F8c`. The `I_epi ~ 4e5` and `I_surv ~ 0.4–5e3` magnitudes were not found in the JSON and are unverified.

## Exploratory
Not requested, exploratory (cannot change any registered rule). Hypotheses only, about a synthetic model; no recommendation on any registered test:
- Hypothesis: because the synthetic bulk-array variants were poorly identified, a design using single-molecule long-read methylation (`MM/ML` tags retained, `.claude/skills/pacsomatic/SKILL.md`) might be more informative about two-component versus unimodal epiallele distributions. Stage 1 would compare a 2-component mixture with a unimodal rival (`N >= 30` donors at `K >= 20x` was the synthetic setting); stage 2 would relate a per-donor switch fraction `p_high_i` to clonal growth (`g_high > g_low`), with `N >= 250–500` events or deeper targeted coverage in the synthetic setting. Whether real data behave like the synthetic model is unknown. This is not a pre-registration and not a plan for `S5` or `E51`.

## Corrections after review (2026-12-03)
- Removed overclaims and verdict wording: 'proves' / 'SymPy proves' / 'Critical Dynamical Discovery' / 'IS genuinely bistable' / 'destroys' / 'REJECTED' / 'cannot directly prove' / 'Bistability Proof' / 'Clonal Growth Coupling Proof' / 'should avoid' / 'Pre-registration blueprint' / 'is needed if one seeks to prove'. A simulation under an assumed model does not prove anything about biology. Gate and archive labels (`REJECT_*`, `ARCHIVED_*`) are the writer's sandbox labels, unchanged in the PSV and JSON, not verdicts. The same overclaim wording in the JSON (`key_dynamical_discovery` field, which says 'proves the system IS genuinely bistable') is rewritten.
- Checked (2026-12-03, by independent exact recomputation with the `F1/F2/J11..J22` definitions in `lean/MethylationNecessity.lean` on this branch's base commit): all `6` equilibria in Table 1 (`D20` witness and `witness_cd_zero`) have `F1 = F2 = 0`, and their `h`, trace, determinant and eigenvalues MATCH Table 1 (to the digits shown). This checks the arithmetic, not the `DOP853` runs or the `Z3` claims.
- Checked: `witness_cd_zero` exists in `lean/MethylationNecessity.lean` with parameters `483, 6545, 5740, 164, 902` and points `(17/20, 1/20)`, `(1/4, 3/5)` (MATCH). `g_low = 0.05276`, `g_high = 0.08381` and the age-65 hazard ratio `4.875` from `g_0 = 0.045`, `alpha = 1.15`, `m = 0.15 / 0.75` recomputed (MATCH). `MM/ML` retention appears in `.claude/skills/pacsomatic/SKILL.md` (MATCH); `PR #16` is the merged pacsomatic skill import (MATCH). Rule commit `07ab535...` exists and is an ancestor of this branch.
- Facts, PSV and JSON agreed on all values compared (`5514`, `612`, `1.4235`, `12.8275`, `4483.33`, `150058.94`, `751.09`, `4506.53`, `12518.14`, `6757.1321`, `223`, `500`, `3.65`, hazard ratio, `raw_cond`). The facts text 'DOP853 error `4.644e-13`' matches the JSON.
- Not checked / writer-reported: all Monte Carlo, Asimov, FIM, Z3 timing and planted-fault values; the Lean obligation (`64` lines, not in this branch); the `D20` witness file; the scratch script names under 'Files opened' (not in this branch). No model was fitted to retrieved data in this branch (all inputs are constructed). No externally retrieved (literature or database) values exist in this branch.
