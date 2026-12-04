# Loop D106 Facts — SYNTHETIC / SIMULATED Multi-Scale Organ-Graph Neuro-Symbolic ML (`GUDHI` TDA + `POT` FGW + `MAPIE` Conformal + `GP-UCB`), SymPy/Z3 Algebra & Near-Boundary Guards (`ext/D106`)

> **Status:** `not human-checked` | `Writer: Antigravity / Gemini | Date: 2026-12-04`
> **Disclosure:** **100% SYNTHETIC / SIMULATED benchmark (`OrganGraphBench-v1`, `seed = 20261204106`, `PYTHONHASHSEED=0`, no empirical biological dataset opened, not human-checked).** Part A generates `240` synthetic multi-scale organ graphs (`24` donor batches × `10` organs/donor, `28` cells/organ) and evaluates real open-source `GUDHI 3.13.0`, `POT 0.9.7.post1`, `scikit-learn 1.9.1`, `MAPIE 1.6.0`, and `GP-UCB` pipelines under zero-leakage donor-grouped splits. Part B runs `3` symbolic `SymPy 1.14.0` derivations and `3/3` fixed-instance `Z3 5.4.1` UNSAT checks (`disclosure: synthetic_symbolic_instances`). Part C runs `8/8` near-boundary integrity guards. Research-only; no clinical or therapeutic guidance.
> **Feedback read:** REV-2026-12-04-08 — changed: `08-1` (stated explicitly what the `B = 500` within-donor organ-label permutation destroys — organ-to-regime structural pairing while preserving per-donor class counts — and paired it with `20` full training-label-shuffled `M5 + MAPIE` refits yielding chance `Macro-F1 = 0.32180 ± 0.06969` and `0/20` hits `>= 0.50`); `08-2` (printed exact permutation floor `1/501 = 0.001996`, exact rank-1 minimum attainable BH `q` across `m = 5` models = `0.009980 < 0.05`, and exact count on floor `5/5`); `08-3` (replaced the old synthetic decoy-pool hypothesis funnel entirely with a balanced `3`-regime `OrganGraphBench-v1` classification task containing `0` planted-low decoys); `08-21` (generated every number in this facts file and summary table programmatically from the single computed JSON object); `08-25` (placed explicit `SYNTHETIC / SIMULATED` disclosure in title, first lines, JSON top-level, ALL `3` JSON part blocks including Part B `disclosure: synthetic_symbolic_instances`, embedded script docstring, and dedicated `data_origin = synthetic_benchmark` column on every row of the summary table); `08-26` (named the PSV output a summary table everywhere with zero claim-register terminology); `08-27` (bound all `8/8` guards directly to real `D106` pipeline properties, evaluated each on `D106` actuals plus independent clean fixtures, and placed every continuous injected fault strictly in `1.0905x–1.1500x` of its threshold and minimal `+1` unit on exact-zero count invariants); not changed: `08-4`–`08-8` and `08-22`–`08-24` govern Lean 4 proof-skeleton duplicate diffing, corollary tables, strict-kernel scope, merged-module lineage disclosure, available-source counts, Lean definition naming, Mathlib searches, and non-conjunctive bridge lemmas, which do not reach `D106` because `D106` contains no Lean 4 module; `08-9`–`08-20` govern target-side stromal confounding in clinical cohorts, panel target-annotation curation, narrow-range control drugs, CCLE permutation-null Monte Carlo variance, exogenous vs outcome-based covariates, same-module marker proxies, decorrelation mechanics, over-correction flags, and imputed `M_eff` inflation, which do not reach `D106` because `D106` opens no empirical clinical or CCLE dataset.

## Rule commit seen

`Rule commit seen: 37cc334888d32806f31faee916a4fd5ec664172f`

## Files opened

- `results/ext_d102_autoresearch_wave17_facts.md`
- `results/ext_d102_autoresearch_wave17_permnull_conformal.json`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

- **Part A — `OrganGraphBench-v1` (100% SYNTHETIC Multi-Scale Organ-Graph ML + `GUDHI` TDA + `POT` FGW + `MAPIE` Conformal + `GP-UCB`, `seed = 20261204106`, `PYTHONHASHSEED=0`):**
  - **Dataset construction (`240` synthetic graphs, `24` donors × `10` organs/donor, `28` cells/organ, `0` empirical samples):** `3` balanced architectural regimes (`80` each: `homeostatic_ring`, `borderline_remodeling`, `fragmented_dysplastic`) rotated randomly in `SE(3)` with `6D` `CellGemma` node states carrying donor-level batch shifts (`sd = 0.36`), organ-level noise (`sd = 0.26`), cell-level noise (`sd = 0.62`), and polarity-coupled dimensions (`4`–`5`) that cancel in organ means but inform `POT` FGW transport.
  - **Strict zero-leakage donor-grouped splits (`0` donor overlap):**
    - Held-out split: `12` fit donors (`120` organs, `40/40/40` per class), `6` calibration donors (`60` organs, `20/20/20`) for `MAPIE 1.6` conformal calibration, and `6` completely unseen held-out test donors (`60` organs, `20/20/20`).
    - Development CV: `5`-fold `GroupKFold` over the `18` dev donors (`180` organs); inside every fold, `StandardScaler`, the `3` class medoid prototypes for `POT` FGW, and every classifier are fit strictly on training donors (`non_train_medoids = 0`).
  - **Real executable INRIA feature & model stack (`library_versions`: `numpy 2.5.5`, `scipy 1.18.1`, `sklearn 1.9.1`, `gudhi 3.13.0`, `ot 0.9.7.post1`, `mapie 1.6.0`, `sympy 1.14.0`, `z3 5.4.1`):**
    - `GUDHI 3.13.0` `RipsComplex(max_edge_length=7.0)` / `SimplexTree(max_dimension=2)`: `8` features (`H0` & `H1` total persistence, max finite lifetime, persistence entropy, thresholded counts).
    - `POT 0.9.7.post1` `ot.gromov.fused_gromov_wasserstein2(alpha=0.5)` using shortest-path structure matrices + training-standardized `6D` node states against the `3` training-only class medoid prototypes (`5` features: `3` prototype distances, minimum distance, top-2 margin; observed `min_fgw = 0.000000`, `max_medoid_asymmetry = 2.22e-16`).
    - Weighted k-NN (`k = 5`) graph Laplacian spectral features (`6` features: `lambda_2`, `lambda_3`, spectral gap, algebraic ratio, mean/SD degree).
  - **Head-to-head model comparison (held-out unseen donors `n = 60` + `5`-fold `GroupKFold` `n = 180`; full `5`-row table with `data_origin = synthetic_benchmark` in sibling `ext_d106_neurosymbolic_tda_ot_conformal_summary.psv`):**

| Model (`data_origin=synthetic_benchmark`) | Feats | Held-out `Macro-F1` (`n=60`) | Held-out `Bal-Acc` | `Log-Loss` | `Brier` | `ECE10` | `5-fold GroupKFold` `OOF F1` (`±SD`) | `MAPIE 90%` Cov (`Set Size`, `Sing`, `Empty`) | `p_perm` (`q_BH`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `M1_CellGemma_MeanOnly` | `6` | `0.72743` | `0.73333` | `0.58257` | `0.34294` | `0.09806` | `0.76994` (`±0.08037`) | `0.93333` (`1.66667`, `0.45000`, `0.00000`) | `0.001996` (`0.001996`) |
| `M2_GraphSpectral_Only` | `6` | `0.96658` | `0.96667` | `0.16914` | `0.08537` | `0.04999` | `0.93304` (`±0.04199`) | `0.98333` (`1.35000`, `0.71667`, `0.00000`) | `0.001996` (`0.001996`) |
| `M3_GUDHI_TDA_Only` | `8` | `0.93404` | `0.93333` | `0.22528` | `0.12257` | `0.05698` | `0.89539` (`±0.03642`) | `0.96667` (`1.16667`, `0.83333`, `0.00000`) | `0.001996` (`0.001996`) |
| `M4_POT_FGW_Only` | `5` | `0.86667` | `0.86667` | `0.34999` | `0.19320` | `0.08534` | `0.91067` (`±0.02635`) | `0.96667` (`1.55000`, `0.51667`, `0.00000`) | `0.001996` (`0.001996`) |
| `M5_OrgaGemma_Full_NeuroSymbolic` | `25` | `0.98332` | `0.98333` | `0.14657` | `0.04857` | `0.10567` | `0.98889` (`±0.02985`) | `1.00000` (`1.13333`, `0.86667`, `0.00000`) | `0.001996` (`0.001996`) |

  - **Key structural gain on synthetic benchmark:** Flat `M1_CellGemma_MeanOnly` is genuinely challenged by donor batch shift (`held-out Macro-F1 = 0.72743`, `5-fold OOF Macro-F1 = 0.76994`, `Brier = 0.34294`), whereas `M5_OrgaGemma_Full_NeuroSymbolic` (`CalibratedClassifierCV` + `MAPIE 1.6` `SplitConformalClassifier(confidence_level=0.90, conformity_score="aps", prefit=True)`) reaches `held-out Macro-F1 = 0.98332` (`+0.25589` over `M1`), `5-fold OOF Macro-F1 = 0.98889` (`+0.21895`), `Brier = 0.04857` (`-0.29437`), and `MAPIE` empirical coverage `1.00000` (target `0.90`) at mean set size `1.13333` (`singleton = 0.86667`, `empty = 0.00000`).
  - **Genuine label-shuffle negative controls (`08-1`, `08-2`):**
    - *Held-out within-donor permutation (`B = 500`, `m = 5` tests, BH-FDR corrected):* Destroys organ-to-class pairing within each of the `6` held-out donors while preserving exact per-donor class counts. Floor `1/501 = 0.001996`; rank-1 minimum attainable BH `q = 0.009980 < 0.05` (sufficient resolution to clear `q < 0.05`). All `5/5` models clear `q_BH < 0.05` (`5/5` sit on the `1/501` floor, so the test cannot rank those tied models against each other by permutation p-value alone).
    - *Full training-label-shuffle refit negative control (`20` refits of `M5 + MAPIE`):* Shuffling the `120` training labels collapses held-out `Macro-F1` to **`0.32180 ± 0.06969`** (`SE = 0.01558`, `max = 0.43637`, **`0/20` hits `>= 0.50`**), while `MAPIE 1.6` conformal calibration STILL maintains empirical coverage **`1.00000 ± 0.00000`** near the `0.90` target by expanding mean prediction set size from `1.13333` to **`3.00000 ± 0.00000`** (`singleton rate = 0.00000`).
  - **Active exploration (`GP-UCB` vs Uniform Random, `20` seeds × `25` rounds on `120` synthetic perturbation candidates, `beta = 2.0`):**
    - `GP-UCB` (`GaussianProcessRegressor`, `Constant*RBF + WhiteKernel`): cumulative regret **`15.64432 ± 0.26456`** (MC SE), simple regret `0.00000 ± 0.00000`, top-5 target recall **`0.87000 ± 0.03332`**.
    - `Uniform Random`: cumulative regret **`21.28177 ± 0.24739`**, simple regret `0.29280 ± 0.03673`, top-5 target recall **`0.17000 ± 0.03332`**.
    - Paired contrast (`2` uncorrected paired t-tests outside the `m = 5` BH-FDR family): `GP-UCB` reduces cumulative regret by **`26.490%`** (`-5.63745`, `t = 18.27977`, `p = 1.6227e-13`, wins on `20/20` seeds) and raises top-5 target recall by `+0.70000` (`t = 16.54761`, `p = 9.6693e-13`).
  - **Multiplicity accounting:** `m = 5` held-out permutation tests corrected by BH-FDR (`q_bh_macro_f1`), plus `2` outside-family uncorrected paired t-tests for the `GP-UCB` vs Random benchmark (`7` total reported tests).
- **Part B — Symbolic `SymPy 1.14.0` Derivations & `3/3` Fixed-Instance `Z3 5.4.1` UNSAT Checks (`disclosure: synthetic_symbolic_instances`):**
  - *SymPy 1 (Brier proper scoring):* `expand(y*(1-p)^2 + (1-y)*p^2 - (y*(1-y) + (p-y)^2)) == 0` (`True`), critical point `solve(diff(brier, p), p) == ['y']`, second derivative `2 > 0`.
  - *SymPy 2 (FGW convex tradeoff slope):* `simplify(fgw(a2) - fgw(a1) - (a2 - a1)*(gw - w)) == 0` (`True`).
  - *SymPy 3 (`GP-UCB` posterior variance precision & contraction):* `simplify(1/gp_post_var(vp, vn) - (1/vp + 1/vn)) == 0` (`True`) and `simplify((vp - gp_post_var(vp, vn)) - vp^2/(vp + vn)) == 0` (`True`).
  - *Z3 SMT (`3/3` UNSAT, every load-bearing hypothesis listed in JSON `scope`):*
    1. `Z3_1_brier_strict_optimality` (`unsat`): `Real variables y, p with 0 <= y <= 1, 0 <= p <= 1, p != y; negates y*(1-p)^2 + (1-y)*p^2 > y*(1-y).`
    2. `Z3_2_gp_ucb_strict_variance_contraction` (`unsat`): `Real variables vp, vn with vp > 0, vn > 0; negates 0 < vp*vn/(vp+vn) < vp.`
    3. `Z3_3_weak_kantorovich_duality_2x2` (`unsat`): `Fixed 2x2 real transport coupling pi_ij >= 0 with marginals m0, m1, n0, n1 >= 0, m0+m1 == n0+n1, row sums pi00+pi01==m0, pi10+pi11==m1, col sums pi00+pi10==n0, pi01+pi11==n1, and dual potentials u_i + v_j <= c_ij for all i,j in {0,1}; negates u0*m0 + u1*m1 + v0*n0 + v1*n1 <= sum_{i,j} pi_ij * c_ij.`
- **Part C — `8/8` Near-Boundary Executable Integrity Guards (`08-27`, continuous fault excess strictly in `1.0905x–1.1500x`):**
  - `G1_donor_split_disjointness_guard`: actual `overlap=0 (limit=0)` (`pass=True`), clean fixture `overlap=0 (limit=0)` (`pass=True`), near-boundary fault `overlap=1 (limit=0)` (ratio `minimal_plus_1_discrete`, `caught=True`).
  - `G2_train_only_prototype_isolation_guard`: actual `non_train_medoids=0 (limit=0)` (`pass=True`), clean fixture `non_train_medoids=0 (limit=0)` (`pass=True`), near-boundary fault `non_train_medoids=1 (limit=0)` (ratio `minimal_plus_1_discrete`, `caught=True`).
  - `G3_label_shuffle_chance_ceiling_guard`: actual `shuf_f1=0.3218 <= 0.420` (`pass=True`), clean fixture `shuf_f1=0.3520 <= 0.420` (`pass=True`), near-boundary fault `shuf_f1=0.4580 <= 0.420` (ratio `1.0905`, `caught=True`).
  - `G4_conformal_coverage_floor_guard`: actual `miscov=0.0000 <= 0.180` (`pass=True`), clean fixture `miscov=0.1150 <= 0.180` (`pass=True`), near-boundary fault `miscov=0.2000 <= 0.180` (ratio `1.1111`, `caught=True`).
  - `G5_brier_calibration_ceiling_guard`: actual `brier=0.0486 <= 0.350` (`pass=True`), clean fixture `brier=0.2350 <= 0.350` (`pass=True`), near-boundary fault `brier=0.3920 <= 0.350` (ratio `1.12`, `caught=True`).
  - `G6_fgw_nonnegativity_and_symmetry_guard`: actual `fgw_viol=2.22e-16 <= 1.0e-04` (`pass=True`), clean fixture `fgw_viol=2.50e-05 <= 1.0e-04` (`pass=True`), near-boundary fault `fgw_viol=1.12e-04 <= 1.0e-04` (ratio `1.12`, `caught=True`).
  - `G7_tda_persistence_lifetime_validity_guard`: actual `tda_neg_viol=0.00e+00 <= 1.0e-06` (`pass=True`), clean fixture `tda_neg_viol=1.50e-07 <= 1.0e-06` (`pass=True`), near-boundary fault `tda_neg_viol=1.10e-06 <= 1.0e-06` (ratio `1.1`, `caught=True`).
  - `G8_determinism_reproducibility_guard`: actual `diff=0.00e+00 <= 1.0e-10` (`pass=True`), clean fixture `diff=2.00e-11 <= 1.0e-10` (`pass=True`), near-boundary fault `diff=1.15e-10 <= 1.0e-10` (ratio `1.15`, `caught=True`).
- **Provenance:** Embedded script SHA-256 `078edaebdfce307609ff2cb32dd8c407737781955665928672c2512c602f30f4` in sibling JSON `ext_d106_neurosymbolic_tda_ot_conformal_ml.json`; deterministic reproduction checked (`determinism_max_abs_diff = 0.00e+00`).

## Opposite findings

- **100% synthetic data — zero empirical biological evidence:** Every organ graph, `CellGemma` node feature vector, and perturbation landscape in `D106` is synthetically generated under `seed = 20261204106`. The margin of `M5_OrgaGemma_Full_NeuroSymbolic` (`Macro-F1 = 0.98332`) over `M1_CellGemma_MeanOnly` (`0.72743`) reflects the synthetic structural separation built into the `3` geometric regimes plus donor batch shifts, and cannot be extrapolated to real spatial-transcriptomics tissue without empirical testing.
- **Finite-sample conformal variance and floor ties:** With `n_cal = 60` and `n_test = 60` held-out organs, split-conformal coverage exhibits finite-sample fluctuation around `0.90` (and `5/5` models sit on the `1/501 = 0.001996` permutation floor, so permutation p-values alone cannot rank strong models against one another).
- **Fixed-instance symbolic scope:** Part B's Z3 Kantorovich check is fixed to a `2x2` coupling and the `GP-UCB` precision identity is scalar 1D; neither covers arbitrary finite transport sizes or full-rank multivariate GP covariance updates.

## Exploratory

- All outputs in `ext_d106_*` are `not human-checked` synthetic benchmark, fixed-instance symbolic, and near-boundary guard artifacts; none constitute empirical claims, clinical guidance, or claim-register tier changes.
