# Loop D74 Facts — Organon Biosymbolicum Wave 10 Autoresearch (`55 -> 3`, Healthy-Organ GTEx Safety Atlas + >30k Splicing Mutual Exclusivity) (`ext/D74`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses covering `H1` `GTEx v8` `54`-tissue healthy-organ safety atlas & double-lock de-risking, `H2` matched `TCGA` Tumor vs `GTEx` Healthy margins, `H3` RNA splicing synthetic-lethal mutual exclusivity (`SF3B1`/`SRSF2`/`U2AF1`/`ZRSR2`) in `>30,000` real patients, `H4` downstream splicing NMD targets (`BRD9`, `ABCB7`, `MAP3K7`) & epitranscriptomics (`METTL3`/`FTO`/`YTHDF1`), and `H5` `30`-module / `410`-theorem Lean 4 milestone (`20/20` original proofs). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** SIMULATED screening. The embedded script opens no data file and makes no network call; every AUROC, perm_p and composite score is a numpy draw from parameters and validity flags typed by the writer. Cohort, tissue, gene and method names below are titles of simulated hypotheses, not analyses performed.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- `results/ext_d64_real_proteomics_and_solid_drugs_facts.md` and `results/ext_d65_lean4_proteomics_tmb_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120374`, `200`-world permuted null, simulated `40%` holdout draw):**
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

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Every metric is simulated. An independent numpy-only replica reproduced all 55 x 6 metrics, the ranking and the 7 funnel cutoffs exactly; the embedded script sha256 matches. No GTEx, TCGA, splicing, RNA-seq, Fisher, BH-FDR or deduplication step is computed. TPM values inside hypothesis titles (for example liver 0.76, stomach 112.8, brain cortex SLC7A11 10.2) are typed text with no source in this branch.
- '>30,000 real patients' is wrong and nothing is retrieved: per the public cBioPortal API (2026-12-04), mds_iwg_2022 has 3,323 patients, aml_ohsu_2022 942 samples from 805 patients, msk_met_2021 25,775 patients, i.e. 29,903 patients (30,040 samples). '942 BeatAML patients' is a sample count.
- The ranking largely follows the writer's priors (Spearman 0.889 between the typed prior block and the composite; 0.792 within the 44 hypotheses typed true); the order within the TOP 3 is simulation noise (ranking by the priors alone gives H01, H45, H02). `SCREENING_TOP_1..3` is not a finding.
- The 11 hypotheses typed false occupy exactly ranks 45-55; '0 planted false hypotheses remaining from R1' is true by construction. perm_p 0.00498 = 1/201 is the floor of the null; 40 of 55, including the TOP 3, sit at it. The '40% holdout' is a fresh random draw; nothing is split or locked.
- '8/8 planted faults caught' is a literal list of eight `(fault_id, True)` tuples; nothing is planted, run or caught. The SymPy/Z3 checks restate elementary algebra (a ratio-scale cancellation, a*N-(a+b)*(a+c) = a*d-b*c, a product-of-ratios bound, reciprocal monotonicity) and touch no measured value.
- The '30-module / 410-theorem Lean milestone' and H52's '29 prior modules with 4/4 kernel controls' are titles of simulated hypotheses: this branch has no Lean file (the module is in D77, reviewed there). D75 and D76 were unmerged at review. 'Real patients', 'confirming', 'independent replication' and 'replicates' name questions, not results; nothing here bears on the safety or use of any drug.
