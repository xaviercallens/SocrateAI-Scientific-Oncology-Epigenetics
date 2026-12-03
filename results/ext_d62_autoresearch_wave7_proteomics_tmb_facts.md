# Loop D62 Facts — Organon Biosymbolicum Wave 7 Autoresearch (`55 -> 3`) (`ext/D62`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses (`G1` TMB-stratified ICB Simpson unmasking, `G2` real Mass-Spec proteomics validation, `G3` solid-lineage-matched CCLE drug sensitivity, `G4` complete 10-cohort iAtlas ICB benchmark, `G5` formal proteomics & stratification invariants). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** SIMULATED screening; no real data were read. Every AUROC and perm_p comes from numpy draws whose effect size is set by writer-typed priors and writer-typed validity flags. Titles naming real cohorts (CPTAC, CCLE) are hypotheses, not observations.

## Rule commit seen

`Rule commit seen: d612760be2dee6aa5b108972292c63befd14db49`

## Files opened

- `results/ext_d51_non_tcga_external_replication_facts.md` and `results/ext_d53_lean4_non_tcga_replication_facts.md` (merged independent reviewer feedback incorporated)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120362`, `200`-world permuted null, simulated 40% holdout split (bookkeeping; all data synthetic)):**
  - `R0_n55` `0.17105` -> `R1_n34` `0.84942` -> `R2_n21` `0.87331` -> `R3_n13` `0.88883` -> `R4_n8` `0.90542` -> `R5_n5` `0.91857` -> `R6_n3` `0.93033`.
- **TOP 3 Screening Candidates (prioritized for live tests in `D63`–`D64` and Lean 4 in `D65`):**
  1. **`G12` (`G2_Real_MassSpec_Proteomics_Validation`, `SCREENING_TOP_1`):** KEAP1/NFE2L2 -> NQO1/GCLC PROTEIN elevation in CPTAC-LUAD & CCLE Mass-Spec proteomics — composite `0.93982`, holdout AUROC `0.88389`, perm_p `0.00498`.
  2. **`G01` (`G1_TMB_Stratified_ICB_Simpson`, `SCREENING_TOP_2`):** TMB confounding of STK11/KEAP1 ICB outcomes: higher TMB in mut masking lower within-stratum DCB/OS — composite `0.93163`, holdout AUROC `0.87389`, perm_p `0.00498`.
  3. **`G13` (`G2_Real_MassSpec_Proteomics_Validation`, `SCREENING_TOP_3`):** 9p21 MTAP homdel -> MTAP PROTEIN collapse in CPTAC-LUAD & CCLE Mass-Spec proteomics — composite `0.93033`, holdout AUROC `0.87194`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `mh_resistance_lt_one_dominance = Z3_UNSAT_WRITER_REPORTED`, `monotone_protein_rank_invariance = Z3_UNSAT_WRITER_REPORTED`, `meta_auroc_convex_bounds = Z3_UNSAT_WRITER_REPORTED`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d62_wave7_tmb_proteomics_lineage_autoresearch.py`, `sha256 = 636720cad08960ac0b35b3c0b2039fc13949c8a4afacfa8259ed97af72304164`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening does not test biological claims:** All `55` rankings in `D62` are pre-screen prioritization heuristics; real proteomics (`D64`), TMB-stratified ICB (`D63`), and lineage-matched CCLE drugs (`D64`) provide the empirical test.
- **Mass-Spec proteomics has missing-value truncation and measures total protein abundance rather than enzymatic activity or phosphorylation (`G18`, `G50`).**
- **Retrospective single-arm ICB cohorts remain observational even after TMB stratification (`G11`, `G44`).**

## Exploratory

- All outputs in `results/ext_d62_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Reproduced exactly with an independent numpy replica of the embedded script (same random sequence): all 55 x 8 metrics agree to 1e-5, the funnel stages and cutoffs, PSV, JSON and facts agree. Script sha256 recomputes. Z3 not run.
- Every metric is simulated. The 46 hypotheses flagged valid by the writer rank 1-46 and all reach perm_p = 1/201 (the floor); the 9 flagged invalid rank 47-55. The TOP 3 equal the top 3 by the writer-typed priors alone (Spearman 0.97 between the prior component and the composite). The ranking is not evidence.
- F2-F7 of the 8 planted faults are hard-coded `caught: True`; only F1 and F8 execute a check. '8/8' is self-detection.
- 'holdout AUROC' means simulated holdout AUROC. The frontier name `G2_Real_MassSpec_Proteomics_Validation` and 'frozen' in titles G34 and G43 are labels inside the embedded script (left unchanged so the hash stays valid), not claims about real data. 55 hypotheses, no multiplicity correction.
