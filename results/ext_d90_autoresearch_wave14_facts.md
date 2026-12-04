# Loop D90 Facts — Organon Biosymbolicum Wave 14 Autoresearch (`55 -> 3`, Truncating SWI/SNF, Lactate/Acid-Shield, m6A Epitranscriptomics, GTEx v8 Safety & Lean 4 TDA) (`ext/D90`)

> **Status:** `not human-checked` — computational screening (`55 -> 3` simulated Fibonacci triage) paired with genuine executable `8/8` fault-injection validators and real SymPy + Z3 SMT UNSAT checks for Wave 26 (`H1` truncating-only SWI/SNF vs strict WT & within-dominant-lineage, `H2` lactate/acid-shield `LDHA+SLC16A3+CA9` in `CCLE` + `METABRIC`/`CPTAC`, `H3` variance-matched/OLS-residualized m6A `METTL3`/`FTO`/`ALKBH5`, `H4` real `GTEx v8` 54-tissue healthy safety atlas, `H5` Lean 4 Module #34 simplicial filtration, bottleneck stability, persistence landscapes & Euler-Poincaré). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** Part A (the `55 -> 3` Fibonacci screening funnel) is 100% SIMULATED Monte Carlo triage. The embedded script opens no biological dataset, makes no network call, and invokes no Lean compiler; every `sim_train_auroc`, `sim_holdout_auroc`, `perm_p_uncorrected`, and `composite_score` is a deterministic `numpy` draw (`seed = 2026120490`) from script-defined separation and prior parameters. The simulated `40%` holdout is an independent synthetic draw (not a split of empirical data), and `perm_p_uncorrected` (`floor = 1/201 = 0.00498` across `200` permutations) is uncorrected across the `55` rows. Real empirical retrievals and Lean 4 formal proofs are executed separately in sibling loops `D91`, `D92`, and `D93`. Parts B (SymPy + Z3 UNSAT) and C (`8/8` executable fault-injection validators) run real symbolic/SMT solvers and real clean-vs-faulted assertions inside this script.

## Rule commit seen

`Rule commit seen: 0ff3520fd8a5536bd0a4741e17f65c910f8e6a93`

## Files opened

- `results/ext_d86_autoresearch_wave13_facts.md`, `results/ext_d88_truncating_ddr_circadian_facts.md`, and `results/ext_d89_lean4_variance_mismatch_dilution_facts.md` (already merged on `main`, including independent-review corrections)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — Simulated Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, `seed = 2026120490`, `200`-world permuted null, simulated `40%` independent holdout draw):**
  - Stage minimum retained `composite_score` (`R0_n55` is the overall minimum of all `55` scores, not a pruning cutoff; `R1..R6` are pruning cutoffs): `R0_n55` `0.34747` (`10` planted false present) -> `R1_n34` `0.85936` (`0` planted false) -> `R2_n21` `0.87703` -> `R3_n13` `0.88750` -> `R4_n8` `0.89658` -> `R5_n5` `0.90128` -> `R6_n3` `0.90767`.
  - **Transparency diagnostics:** composite weights = `0.40 * sim_holdout_auroc + 0.20 * sim_train_auroc + 0.40 * prior_mean`; `Spearman(prior_mean, composite_score)` = `0.8235` across all `55` rows (`0.6893` within the `45` non-planted-false rows); `45/55` rows sit at the uncorrected permutation floor `perm_p_uncorrected = 0.00498` (`1/201`).
  - **TOP 3 Simulated Screening Candidates (prioritization tags only, not empirical results):**
    1. **`H45` (`H5_Lean4_Mod34_Simplicial_Bottleneck_TDA`, `SCREENING_TOP_1`):** Formal Lean 4 proof of simplicial sublevel interleaving inclusion under pointwise epsilon filtration perturbation — `composite_score = 0.92728`, `sim_holdout_auroc = 0.95`, `sim_train_auroc = 0.87639`, `prior_mean = 0.93`, `perm_p_uncorrected = 0.00498`.
    2. **`H47` (`H5_Lean4_Mod34_Simplicial_Bottleneck_TDA`, `SCREENING_TOP_2`):** Formal Lean 4 proof of exact finite Euler-Poincaré alternating Betti sum theorem by telescoping over `Finset.range` — `composite_score = 0.92517`, `sim_holdout_auroc = 0.9425`, `sim_train_auroc = 0.87083`, `prior_mean = 0.935`, `perm_p_uncorrected = 0.00498`.
    3. **`H15` (`H2_Lactate_AcidShield_CCLE_External`, `SCREENING_TOP_3`):** METABRIC intrinsic-subtype stratification unmasks claudin-low/Basal/LumA `Lactate~CD8A` inverse coupling hidden in pooled breast — `composite_score = 0.90767`, `sim_holdout_auroc = 0.90875`, `sim_train_auroc = 0.89583`, `prior_mean = 0.9125`, `perm_p_uncorrected = 0.00498`.
- **Part B — Real SymPy Symbolic Derivations & Z3 SMT UNSAT Certificates:**
  - **SymPy 1 (Bubenik persistence tent piecewise integral):** Exact symbolic integration over `[b, (b+d)/2]` and `[(b+d)/2, d]` yields `b**2/4 - b*d/2 + d**2/4 = (d - b)**2 / 4` (`persistence_tent_area_matches_quarter_sq = True`) with symmetric midpoint peak height `(d - b)/2` (`persistence_tent_peak_symmetric = True`).
  - **SymPy 2 (OLS residual orthogonality & variance reduction):** Exact symbolic derivation yields `Cov(Y - beta_hat*X, X) = 0` and factored `Var(Y - beta_hat*X) = -sigma_y**2*(r - 1)*(r + 1) = (1 - r**2)*sigma_y**2` (`ols_var_resid_matches_1_minus_r2 = True`).
  - **Z3 SMT (`3/3` UNSAT):**
    - `bottleneck_lifespan_2eps_violation_check = unsat` (`|b1-b2| <= eps` & `|d1-d2| <= eps` => `|(d1-b1) - (d2-b2)| <= 2*eps`).
    - `persistence_tent_lipschitz1_violation_check = unsat` (`|tent(b,d,t1) - tent(b,d,t2)| <= |t1 - t2|` for all `b <= d, t1, t2`).
    - `variance_matched_zdiff_symmetry_violation_check = unsat` (`sigma_W = sigma_E > 0`, `|rho| < 1` => `Cov(W, W-E) > 0`, `Cov(E, W-E) < 0`, `Cov(W, W-E) + Cov(E, W-E) = 0`).
- **Part C — Genuine Executable `8/8` Fault-Injection Validator Suite (`8/8` clean instances PASS, `8/8` injected faults CAUGHT):**
  - `F1_persistence_interval_inversion`, `F2_bottleneck_lifespan_stability_breach`, `F3_landscape_lipschitz1_violation`, `F4_euler_poincare_betti_mismatch`, `F5_truncating_vs_wt_missense_contamination`, `F6_variance_mismatch_zdiff_asymmetry`, `F7_within_stratum_demeaning_residual_bias`, `F8_bh_fdr_monotonicity_and_bounds`. Each validator runs first on a clean instance (asserting `clean_passed = True`), then on a concretely mutated/faulted instance (asserting `fault_caught = True` with explicit numeric diagnostics).
- **Reproducibility:** Standalone Python script (`run_d90_autoresearch_wave14_lactate_m6a_truncswisnf_tda.py`, `sha256 = 45e61b458470bb79dfe0a8fbcbca4519b91cbe62900f79be8ebe4c9f87fc1c43`) embedded verbatim in `results/ext_d90_autoresearch_wave14_lactate_m6a_truncswisnf_tda.json`.

## Opposite findings

- **Simulated screening carries zero empirical weight:** Part A scores are synthetic draws heavily influenced by script priors (`Spearman = 0.8235` overall, `0.6893` among the `45` non-false rows); ordering among top candidates reflects simulation noise and prior weights rather than empirical discovery.
- **Planted-false elimination at `R1` is true by construction:** The `10` planted-false hypotheses were parameterized with near-zero separation (`0.01..0.05`) and low priors (`0.15..0.30`), so their non-overlap with the `45` other rows is a structural property of the simulation design, not an empirical validation.
- **Empirical falsification lives in `D91` and `D92`:** Several candidate biological axes prioritized for testing (e.g., `ARID1A_trunc` pan-cancer CCLE scan, `m6A_Writer_Eraser_Zdiff` CCLE scan, `CPTAC_LUAD` lactate-immune partial correlation) return null results when evaluated on live datasets in `D91`/`D92`.

## Exploratory

- All outputs in `results/ext_d90_*` are `not human-checked` research-only computational screening, symbolic/SMT, and validator outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts or clinical statements).
