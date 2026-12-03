# Loop D74 Facts — Organon Biosymbolicum Wave 10 Autoresearch (`55 -> 3`, Healthy-Organ GTEx Safety Atlas + >30k Splicing Mutual Exclusivity) (`ext/D74`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses covering `H1` `GTEx v8` `54`-tissue healthy-organ safety atlas & double-lock de-risking, `H2` matched `TCGA` Tumor vs `GTEx` Healthy margins, `H3` RNA splicing synthetic-lethal mutual exclusivity (`SF3B1`/`SRSF2`/`U2AF1`/`ZRSR2`) in `>30,000` real patients, `H4` downstream splicing NMD targets (`BRD9`, `ABCB7`, `MAP3K7`) & epitranscriptomics (`METTL3`/`FTO`/`YTHDF1`), and `H5` `30`-module / `410`-theorem Lean 4 milestone (`20/20` original proofs). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- `results/ext_d64_real_proteomics_and_solid_drugs_facts.md` and `results/ext_d65_lean4_proteomics_tmb_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120374`, `200`-world permuted null, locked `40%` holdout):**
  - `R0_n55` `0.30595` -> `R1_n34` `0.83687` -> `R2_n21` `0.86546` -> `R3_n13` `0.88782` -> `R4_n8` `0.89821` -> `R5_n5` `0.90518` -> `R6_n3` `0.91870` (`0` planted false hypotheses remaining from `R1` onward).
- **TOP 3 Screening Candidates:**
  1. **`H23` (`H3_Splicing_Mutual_Exclusivity_30k`, `SCREENING_TOP_1`):** Synthetic-lethal mutual exclusivity of SF3B1, SRSF2, U2AF1, ZRSR2 in 3,323 real MDS patients (mds_iwg_2022) with BH-FDR — composite `0.92763`, holdout AUROC `0.85313`, perm_p `0.00498`.
  2. **`H12` (`H2_Matched_Tumor_vs_Healthy_Margin`, `SCREENING_TOP_2`):** Same-organ TBP-anchored TCGA Tumor vs GTEx Healthy margin across 8 matched organs (Lung, Pancreas, Liver, Stomach, Colon, Breast, Kidney, Bladder) — composite `0.92210`, holdout AUROC `0.93375`, perm_p `0.00498`.
  3. **`H48` (`H5_Formal_Lean4_30Module_Milestone`, `SCREENING_TOP_3`):** Exact 2x2 contingency-table mutual exclusivity equivalences: a*d < b*c <-> P(B|A) < P(B|not A) <-> a*N < (a+b)*(a+c) — composite `0.91870`, holdout AUROC `0.84188`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `tbp_platform_scale_cancellation_diff = 0`, `mutual_exclusivity_deficit_factored = a*d - b*c`, `double_lock_healthy_organ_rescue_unsat = True`, `mutual_exclusivity_deficit_equiv_unsat = True`, `minimax_bottleneck_organ_monotone_unsat = True`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d74_autoresearch_wave10_gtex_splicing.py`, `sha256 = 95e63535199f7608cf235a5b3fbe0fa1468b9315acbc05891c1fecb73d7d226c`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening is prioritization only, never empirical evidence:** Real `GTEx v8` healthy-organ profiles (`D75`) and `>30,000`-patient splicing & RNA-seq retrievals (`D76`) supply the descriptive measurements.
- **Bulk healthy-organ medians (`GTEx v8`) cannot resolve rare stem-cell or endothelial subpopulations and cannot substitute for preclinical toxicology (`H11`).**
- **Gene-level RNA-seq counts cannot directly measure cryptic 3'-splice-site isoforms (`H41`).**

## Exploratory

- All outputs in `results/ext_d74_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).
