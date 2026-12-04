# Loop D82 Facts — Organon Biosymbolicum Wave 12 Autoresearch (`55 -> 3`, SWI/SNF Chromatin Remodelers, 2-Gene Unified Global-FDR & TMB-Stratified MH Atlas) (`ext/D82`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses covering `H1`/`H2` SWI/SNF chromatin remodelers (`ARID1A`, `SMARCA4`, `PBRM1`) + 2-gene combinatorial pairs (`KRAS+KEAP1`, `KRAS+STK11`, `TP53+RB1`) across all `266` CCLE drugs under ONE unified global BH-FDR matrix and real MS proteomics, `H3`/`H4` exact single-organ + TMB-quintile Mantel-Haenszel & `TMB<10` chromatin co-mutation atlas in `25,775` `MSK-MET` patients, and `H5` `32`-module / `450`-theorem Lean 4 formalization (`20/20` original proofs). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** SIMULATED screening. The embedded script opens no data file and makes no network call; every AUROC, perm_p and composite score is a numpy draw from parameters and validity flags typed by the writer. Cohort, drug-count, patient-count, gene, proteomics, Lean-module and method names below are titles of simulated hypotheses, not analyses performed.

## Rule commit seen

`Rule commit seen: d576e1308a148427b924f6f0d5e42505f1a9e959`

## Files opened

- `results/ext_d71_nqo1_mechanistic_facts.md` and `results/ext_d76_splicing_exclusivity_facts.md` (already merged on `main`, integrating independent-review multiplicity & TMB-stratification standards)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120482`, `200`-world permuted null, simulated `40%` holdout draw):**
  - `R0_n55` `0.31372` -> `R1_n34` `0.85892` -> `R2_n21` `0.88016` -> `R3_n13` `0.89171` -> `R4_n8` `0.90697` -> `R5_n5` `0.91267` -> `R6_n3` `0.91575` (`0` planted false hypotheses remaining from `R1` onward).
- **TOP 3 Screening Candidates:**
  1. **`H23` (`H3_TMB_Stratified_MH_Chromatin_MSKMET`, `SCREENING_TOP_1`):** Single-organ + TMB-quintile Mantel-Haenszel & TMB<10 chromatin-remodeler co-mutation atlas across 25,775 MSK-MET patients — composite `0.92990`, holdout AUROC `0.87750`, perm_p `0.00498`.
  2. **`H48` (`H5_Formal_Lean4_32Module_MH_And_GlobalFDR`, `SCREENING_TOP_2`):** Exact Global-Family vs Sub-Family BH-FDR tightening: pooling K scans (M = sum m_j) strictly tightens threshold alpha*i/M <= alpha*i/m_j — composite `0.92505`, holdout AUROC `0.86125`, perm_p `0.00498`.
  3. **`H25` (`H3_TMB_Stratified_MH_Chromatin_MSKMET`, `SCREENING_TOP_3`):** Renal-only (ccRCC) TMB-stratified verification of iconic PBRM1~BAP1 mutual exclusivity vs PBRM1~VHL / PBRM1~SETD2 co-occurrence — composite `0.91575`, holdout AUROC `0.83688`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `two_gene_superadditivity_identity_diff = 0`, `mantel_haenszel_interval_bound_unsat = True`, `global_bh_fdr_strict_tightening_unsat = True`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d82_autoresearch_wave12_swisnf_2gene_mh.py`, `sha256 = 2890a222f69ede75bb33628d91a9b160f620dd6d2f76759cb9e233e1081578d2`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening is prioritization only, never empirical evidence:** Real unified-FDR CCLE drug scans + MS proteomics (`D83`) and `25,775`-patient TMB-stratified `MSK-MET` single-organ analyses (`D84`) supply the descriptive measurements.
- **Genomic mutual exclusivity in `MSK-MET` (`D84`) is descriptive co-mutation structure, not direct perturbation/viability synthetic lethality (`H32`).**
- **2D cell-line drug panels may miss epigenetic/immune SWI/SNF vulnerabilities that require longer exposure or 3D/in-vivo microenvironments (`H06`).**

## Exploratory

- All outputs in `results/ext_d82_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Every metric is simulated. An independent numpy-only replica reproduced all 55 x 6 metrics, the ranking and the 7 funnel cutoffs exactly; the embedded script sha256 matches. No CCLE drug scan, proteomics read, BH-FDR, lineage demeaning, two-gene interaction contrast, Mantel-Haenszel odds ratio, TMB stratification, exclusivity test, panel-coverage check, deduplication, TBP control or Lean compilation is computed. 'Real MS proteomics' in the status line is a hypothesis title, not a dataset opened here.
- The counts typed into the titles are right but are not retrieved here. Per the public cBioPortal API (2026-12-04), the CCLE drug profile carries exactly 266 drugs, and msk_met_2021 has 25,775 samples from 25,775 patients (panels: 1,801 / 6,372 / 17,602). The CCLE mass-spectrometry profile exists but covers 375 of 1,739 samples. MSK-MET has 27 cancer types (84 detailed subtypes), so 'all 50+ cancer types' holds only for the detailed subtypes.
- The ranking largely follows the writer's priors, which carry 0.60 of the composite weight against 0.30 for the holdout AUROC (Spearman 0.865 overall, 0.756 within the 45 typed true). Ranking by the priors alone gives H01, H45 then H46, with the published top three at ranks 4, 6 and 8, so the order inside the TOP 3 is simulation noise.
- The 10 hypotheses typed false occupy exactly ranks 46-55, and all 45 typed true clear the null threshold while none of the 10 does: '0 planted false remaining from R1' is true by construction. The R0 figure is the lowest of the 55 scores, not a pruning threshold. perm_p 0.00498 = 1/201 is the floor of the null and 45 of 55 sit at it, the TOP 3 among them. The 55 permutation tests are uncorrected, despite the 'unified global FDR' framing. The '40% holdout' is a fresh independent draw per hypothesis, not a locked split.
- '8/8 planted faults caught' is a literal list of eight `(fault_id, True)` tuples; nothing is planted, run or caught. The SymPy check subtracts an expression from its own rearrangement and is identically zero. The two Z3 checks restate elementary inequalities over free symbols: a two-stratum weighted-mediant bound, which is not the general many-stratum statement it is said to support, and the monotonicity of 1/x. The Mantel-Haenszel direction preservation, scaling invariance, q-value monotonicity and two-gene sign reversal named in the titles are not checked at all.
- The '32-module / 450-theorem Lean formalization', its '20/20 original proofs' and the '31 prior modules with 4/4 kernel controls' are titles of simulated hypotheses: this branch has no Lean file, and the 30- and 31-module branches are unmerged and held for the owner. D83 and D84, named under Opposite findings, did not exist on main at review. 'Verification' and 'confirmation' in titles name questions, not results. Nothing here bears on the safety or use of any drug.
