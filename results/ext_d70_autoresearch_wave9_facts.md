# Loop D70 Facts — Organon Biosymbolicum Wave 9 Autoresearch (`55 -> 3`, NQO1 Bioactivated Prodrug & Double-Lock Selectivity Axis) (`ext/D70`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses targeting the **`NQO1` + bioactivated prodrug research axis** (`H1` Quinone vs non-quinone HSP90i mechanistic controls & partial correlation, `H2` real MS proteomics vs mRNA & `NQO1*2 P187S` pharmacogenetics, `H3` `NQO1/CAT` & double-lock `NQO1+SLC7A11-2*CAT` selectivity window, `H4` same-organ tumor-intrinsic attribution, `H5` `20/20` original Lean 4 proofs with zero typed restatements or duplicate wrappers). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- `results/ext_d64_real_proteomics_and_solid_drugs_facts.md` and `results/ext_d65_lean4_proteomics_tmb_facts.md` (including independent review corrections merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120370`, `200`-world permuted null, locked `40%` holdout):**
  - `R0_n55` `0.23947` -> `R1_n34` `0.82465` -> `R2_n21` `0.86492` -> `R3_n13` `0.89164` -> `R4_n8` `0.90553` -> `R5_n5` `0.91252` -> `R6_n3` `0.91986` (`0` planted false hypotheses remaining from `R1` onward).
- **TOP 3 Screening Candidates:**
  1. **`H01` (`H1_Quinone_vs_NonQuinone_Control`, `SCREENING_TOP_1`):** Quinone HSP90i (Tanespimycin/17-AAG) vs non-quinone HSP90i (Luminespib, SNX-2112) mechanistic NQO1 separation — composite `0.92656`, holdout AUROC `0.88938`, perm_p `0.00498`.
  2. **`H45` (`H5_Formal_Lean4_Selectivity_And_PartialCorr`, `SCREENING_TOP_2`):** Formal Lean 4 20/20 original proofs (zero norm_num restatements, zero duplicate wrappers) on selectivity & OLS — composite `0.92441`, holdout AUROC `0.83250`, perm_p `0.00498`.
  3. **`H48` (`H5_Formal_Lean4_Selectivity_And_PartialCorr`, `SCREENING_TOP_3`):** Finset OLS orthogonal residualization <r_y, z> = 0 and exact cancellation of collinear bystander x = a*z — composite `0.91986`, holdout AUROC `0.83375`, perm_p `0.00498`.
- **SymPy & Z3 SMT Checks:** `double_lock_strictly_amplifies_selectivity_unsat = True`, `nqo1_star2_strictly_reduces_activity_unsat = True`, `collinear_bystander_exact_cancellation_unsat = True`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d70_autoresearch_wave9_nqo1_prodrug.py`, `sha256 = eff6b5dd785b9f313ec4fcdc1dac307355d34e67aa33fbdeeef41cc777ae3e9c`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening is prioritization only, never empirical evidence:** Real lineage-demeaned drug mechanics & MS proteomics (`D71`) and pan-cancer `NQO1/CAT` + same-organ attribution (`D72`) provide the descriptive measurements.
- **In-vitro cell-line bioactivation cannot establish in-vivo tolerance or methemoglobinemia safety (`H31`, `F6`):** `17-AAG` and free quinones have known historical formulation/toxicity limits; this axis exclusively informs future latent prodrug design research.
- **Single-lock `NQO1` mRNA stratification is vulnerable to `NQO1*2` (`P187S` / `rs1800566`) protein degradation and basal normal-tissue `NQO1` expression (`H15`, `H27`).**

## Exploratory

- All outputs in `results/ext_d70_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).
