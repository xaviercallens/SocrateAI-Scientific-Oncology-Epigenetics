Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, exact DOP853 bistable ODE & Jacobian eigenvalue verification, LOOP-D24 evolutionary repair log, integrated neuro-symbolic Gate E2+ (Z3 UNSAT + SymPy), 200-world Monte Carlo power sweeps, MAP-Elites archive, planted-fault audit (7/7), and opposite findings for Stream D24 AlphaEvolve Round 4 (`results/ext_d24_alphaevolve_r4_f8_bistable.json`, `results/ext_d24_alphaevolve_r4_f8_summary.psv`).
100% synthetic (0-issue) simulations ONLY (`layers/POLICY.md`). Zero NHANES, SEER, or patient-level outcome data accessed; zero clinical guidance or regimen advice.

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
- **Critical Dynamical Discovery on `D20` Z3 Witness (`k1=1/115, k2=4/9, k3=1, k4=1, a=88/115, b=56/9, c=0, d=0`):** The system IS genuinely bistable with **three exact rational open-simplex equilibria**, converging to `E_low = (345/352, 1/154)` and `E_high = (23/64, 1/2)` with max DOP853 error **`4.644e-13`** (and Lean `witness_cd_zero` max DOP853 error **`3.655e-13`**). Crucially, `D20`'s previously listed `(u1=5/8, m1=1/4)` is the **hyperbolic separatrix saddle** (`det = -20/69 < 0`, `lambda_max = +0.0827`), whereas the true low-methylated attracting node is **`(u0=345/352, m0=1/154)`** (`tr = -256637/106260 < 0`, `det = +3040/5313 > 0`, `eigs = [-2.1489144, -0.26626535]`).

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
| `F8a_BulkArrayMeanOnly` | `E0:P, E1:P, E2:P, E2+:F, E3:F, E4:P` | `23.61 ms` | `2/4` (`2`: 2D Lie sym.) | `150058.94` (`4190.81`) | `100%` | `5,514` / `>3000` | **`REJECT_BULK_ARRAY_UNIDENTIFIABLE`** |
| `F8b_BulkPlusEventCurvature` | `E0:P, E1:P, E2:P, E2+:P, E3:F, E4:P` | `22.43 ms` | `4/4` (`0`: 2x2 exp curv.) | `30862.0` (`786.06`) | `100%` | `612` / `1,000` | **`CONDITIONAL_HIGH_N_CURVATURE_ONLY`** |
| `F8c_SingleMoleculeHiFi_pacsomatic` | `E0:P, E1:P, E2:P, E2+:P, E3:P, E4:P` | `19.43 ms` | **`6/6`** (`0`: direct modes) | **`4483.33`** (Epi **`3.65`**) | **`0%`** | **`1`** / **`30`** | **`ARCHIVED_MODERATE_HIFI_PACSOMATIC`** |

### Table 3 — Bulk Methylation Array Sweeps (`F8a_BulkArrayMeanOnly` vs `F8b_BulkPlusEventCurvature`, `200`-World Exact Poisson MC)
- **`F8a_BulkArrayMeanOnly`** (realistic age-correlated bulk array: `r(a, m_bar) = 0.7931`, `std(m_bar) = 0.0721`): even when an oracle supplies exact `(m_low, m_high)`, bulk `m_bar_i` achieves only `Asimov LR = 1.424` vs `R8_LinearMethDrift` at `N = 1,000` events (`MC power = 0.110`, `Vuong = 0.045`), requiring **`min_N = 5,514` events** for `80%` separation!
- **`F8b_BulkPlusEventCurvature`** (idealized wide-range age-decoupled bulk cohort: `r(a, m_bar) = -0.0017`, `std(m_bar) = 0.197`): nonlinear hazard curvature separates `F8` from `R8_LinearMethDrift` at **`min_N = 612` events** Asimov (`MC power = 0.830` at `N = 1,000`, `0.995` at `N = 3,000`), yet still leaves unknown `m_high` 100% profile-flat (`max profile LR = 0.020` at `N = 1,000`).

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
- **MAP-Elites Archive:** Single passing cell `l1_epigenetic_bistable_coupling|k=1|moderate` occupied by **`F8c_SingleMoleculeHiFi_pacsomatic`** (`score = 6757.1321`, `code_sha256 = 1f56ae4c75923b2b`).
- **Lean 4 Obligation Emitted (`SocrateAI.F8_EpigeneticBistableCoupling`, `64` lines, targeted imports only, zero `sorry`/`admit`):** `growth_strict_sep`, `mixture_hazard_pos_and_bracket`, `jensen_gap_strict_pos`, and `d20_witness_three_equilibria_and_stability`.

## Search record
All Round-4 simulations, ODE integrations, neuro-symbolic proofs, and Monte Carlo sweeps ran locally on `2026-12-02` with zero external network calls and zero access to NHANES/SEER:
1. Audited the `D20` Z3 witness (`k1=1/115, k2=4/9, k3=1, k4=1, a=88/115, b=56/9`) and `lean/MethylationNecessity.lean:witness_cd_zero` analytically and via `DOP853` (`rtol=1e-12, atol=1e-14`), discovering the exact third rational equilibrium `E_low=(345/352, 1/154)` and identifying `(5/8, 1/4)` as the separatrix saddle.
2. Profiled `L-BFGS-B` survival MLEs across `200` worlds and implemented exact closed-form baseline hazard profiling (`c0_hat = sum(y) / sum(s_i)`), completing the entire 200-world benchmark across `F8a` (`7` event counts), `F8b` (`7` event counts), and `F8c` (`6` donor counts) in `121.989s`.
3. Verified all 3 payload files directly against `sim/ext_pr_check.check()` (`0` failures, `FORM OK`) and verified `0` matches to the advice/regimen regex across all outputs.

## Opposite findings
Honest negative results, rejected variants, structural ceilings, and analytical caveats discovered in Round 4:
1. **Bulk methylation array averaging (`F8a_BulkArrayMeanOnly`) destroys bistability identifiability (REJECTED):** SymPy proves an exact 2D affine Lie symmetry (`rank 2/4`, nullspace dim `2`) mapping `(m_low, m_high, p_i)` to identical bulk means `m_bar_i`. On realistic age-correlated tissue arrays (`r(a, m_bar) = 0.793`), the 5-parameter FIM is severely ill-conditioned (`corr_cond = 150,058.9`, `max_VIF = 17,589.5`), the `m_high` profile likelihood is **100% flat** even at `N = 1,000` events (`max LR = 0.031`), and **even with oracle knowledge of `(m_low, m_high)`**, separating the Jensen-convex bistable switch `F8` from smooth log-linear drift `R8_LinearMethDrift` requires **`min_N = 5,514` survival events** (at `N = 1,000`: `Asimov LR = 1.424`, `MC power = 0.110`, `Vuong = 0.045`).
2. **Even wide-range age-decoupled bulk cohorts (`F8b_BulkPlusEventCurvature`) fail mode identifiability (CONDITIONAL/REJECTED FOR `E3`):** Pushing bulk `m_bar` variance to an artificial age-decoupled extreme (`std = 0.197`, `r = -0.002`) allows nonlinear hazard curvature to separate `F8` from `R8_LinearMethDrift` at **`min_N = 612` events Asimov (`N = 1,000` MC power `= 0.830`, `Vuong = 0.280`)**, yet the unobserved mode `m_high` remains **100% profile-flat (`max LR = 0.020` at `N = 1,000`)**. Bulk array data cannot directly prove epigenetic bistability without external single-molecule or single-cell confirmation.
3. **Correction/refinement of `D20` witness point `(u1=5/8, m1=1/4)`:** Because `D20` synthesized `(5/8, 1/4)` and `(23/64, 1/2)` without Jacobian stability constraints (due to 10-var quartic QF_NRA timeout), `(5/8, 1/4)` turned out to be the **unstable separatrix saddle** (`det = -20/69 < 0`, `lambda_max = +0.0827`). Full cubic resolution proved the D20 parameter set IS genuinely bistable, with true attracting nodes at **`(345/352, 1/154)`** and **`(23/64, 1/2)`**.
4. **Errors-in-variables attenuation in `F8c_SingleMoleculeHiFi_pacsomatic` at `K = 20x` depth:** While `K = 20` PacBio HiFi reads/donor achieves `100%` (`200/200`) MC power for bimodal switching vs `R8_UnimodalDrift` at just `N = 30` donors (even down to `min_N = 3` donors at the tighter `m = 0.25 vs 0.50` contrast), finite binomial sampling noise on per-donor `p_hat_i` (`r(p_hat, p_true) = 0.78–0.79`) attenuates the downstream survival-coupling regression `alpha > 0`, inflating the survival-only event floor from **`223` (Asimov / noiseless `p_high`) to `500` events (`MC power = 0.805`)**. Deeper targeted HiFi coverage (`K = 50–100x`) or hierarchical errors-in-variables survival modeling is needed if one seeks to prove `alpha > 0` in cohorts of `N <= 300` donors.
5. **Raw vs correlation-normalized joint FIM scaling:** Concatenating high-precision single-molecule HiFi Fisher information (`I_epi ~ 4e5`) with finite-cohort survival information (`I_surv ~ 0.4–5e3`) yields a large unscaled `raw_cond = 1.30e6` purely from assay-precision unit mismatch, whereas pure parameter collinearity (`corr_cond = 4,483.3`, `I_epi raw_cond = 3.65`) improves **`33.5x`** over bulk array `F8a`.

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Pre-registration blueprint for `F8_EpigeneticBistableCoupling` using `nf-core/pacsomatic` (`PR #16`):** Any empirical test of collaborative epigenetic bistability (`lean/MethylationNecessity.lean`) coupled to clonal cancer risk (`DualModel`) should avoid Illumina 450k/EPIC bulk tissue averages as a stand-alone discriminator against smooth epigenetic drift (`R8_LinearMethDrift`). Instead, a two-stage PacBio HiFi `pacsomatic` (`MM/ML` retained) design splits the falsification cleanly:
  1. **Stage 1 (Epiallele Bistability Proof, `N >= 30` donors at `K >= 20x` HiFi depth over Polycomb CpG islands):** Directly tests 2-component bimodal single-molecule epiallele distributions against unimodal continuous drift (`R8_UnimodalDrift`), pinning down `(m_low, m_high)` to `< 0.003` SE.
  2. **Stage 2 (Clonal Growth Coupling Proof `alpha > 0`, `N >= 250–500` events or deeper `K >= 50x` targeted HiFi / age-matched clonal-size panel):** Uses the directly measured single-molecule switch fraction `p_high_i` to test whether Polycomb-locked epialleles accelerate clonal expansion (`g_high > g_low`).
