# Loop D86 Facts — Organon Biosymbolicum Wave 13 Autoresearch (`55 -> 3`, Strict Pre-Treatment ICB OLS-Residualized Exhaustion + Truncating DDR & Circadian Clock) (`ext/D86`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses directly incorporating all `D80` independent-review upgrades (`H1` strictly pre-treatment ICI-treated-only `iAtlas` with orthogonal OLS-residualized `Exhaustion|CD8A` eliminating arithmetic variance-mismatch, `H2` truncating-only DDR `BRCA1/2`/`ATM`/`PALB2` unified global-FDR CCLE & MS proteomics, `H3` circadian clock `ARNTL+PER2+CRY1` in `CCLE` + `METABRIC`/`CPTAC`, `H5` `33`-module / `470`-theorem Lean 4 formalization). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** SIMULATED screening. The embedded script opens no biological dataset and makes no network call; every AUROC, `perm_p`, and composite score is a numpy draw from parameters and validity flags defined in the script. Cohort, gene, proteomics, and Lean-module names below are titles of simulated candidate hypotheses prioritized for downstream real retrieval (`D87`, `D88`) and Lean 4 formalization (`D89`), not empirical analyses performed in this branch.

## Rule commit seen

`Rule commit seen: 55f7e2c2aba453c1d113a2ff5e9abd7f58aaac10`

## Files opened

- `results/ext_d79_same_patient_paired_hcmi_facts.md` and `results/ext_d80_icb_exhaustion_facts.md` (already merged on `main`, including independent-review variance-mismatch & pre-treatment ICI filtering notes)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120486`, `200`-world permuted null, simulated `40%` holdout draw):**
  - `R0_n55` `0.31681` -> `R1_n34` `0.85450` -> `R2_n21` `0.87942` -> `R3_n13` `0.89350` -> `R4_n8` `0.90821` -> `R5_n5` `0.91393` -> `R6_n3` `0.92437` (`0` planted false hypotheses remaining from `R1` onward).
- **TOP 3 Screening Candidates:**
  1. **`H46` (`H5_Formal_Lean4_33Module_VarianceMismatch_And_Dilution`, `SCREENING_TOP_1`):** Exact Arithmetic Variance-Mismatch Artifact Theorem: Cov(X - Y, Y) = Cov(X, Y) - Var(Y) < 0 whenever Cov(X, Y) < Var(Y) — composite `0.93401`, holdout AUROC `0.87313`, perm_p `0.00498`.
  2. **`H47` (`H5_Formal_Lean4_33Module_VarianceMismatch_And_Dilution`, `SCREENING_TOP_2`):** Exact Cauchy-Schwarz proof that Var(X) < Var(Y) ALWAYS implies Cov(X - Y, Y) < 0 (spurious negative correlation with Y!) — composite `0.92579`, holdout AUROC `0.85313`, perm_p `0.00498`.
  3. **`H49` (`H5_Formal_Lean4_33Module_VarianceMismatch_And_Dilution`, `SCREENING_TOP_3`):** Exact Truncating-vs-Missense Passenger-Dilution Attenuation Theorem: mixing fraction q of neutral missense calls scales separation by (1 - q) — composite `0.92437`, holdout AUROC `0.89750`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `passenger_dilution_attenuation_factor = 1 - q`, `variance_mismatch_forces_negative_cov_unsat = True`, `missense_passenger_dilution_strict_loss_unsat = True`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d86_autoresearch_wave13_pretreat_icb_ddr.py`, `sha256 = a9bbe5f93712d6c9777eccb80384d058b219b47b147e4c163cf10058adbf29df`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening is prioritization only, never empirical evidence:** Real strictly pre-treatment ICI-treated OLS-residualized `iAtlas` analysis (`D87`) and truncating-DDR + circadian unified-FDR CCLE/METABRIC/CPTAC retrieval (`D88`) supply the descriptive measurements.
- **Static bulk biopsies lack time-of-day collection timestamps for circadian phase modeling (`H27`).**
- **2D cell-line drug panels cannot substitute for clinical HRD genomic-scar assays (`H21`).**

## Exploratory

- All outputs in `results/ext_d86_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).
