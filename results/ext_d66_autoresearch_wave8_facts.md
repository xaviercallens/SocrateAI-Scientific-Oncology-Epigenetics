# Loop D66 Facts — Organon Biosymbolicum Wave 8 Autoresearch (`55 -> 3`, Post-Audit Gold Standard) (`ext/D66`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses directly incorporating all `4` independent-review upgrades (`H1` 39-lineage-demeaned 266-drug CCLE scan with BH-FDR, `H2` exact same-organ bulk-vs-organoid-vs-cell-line attribution, `H3` strictly patient-deduplicated all-10 iAtlas ICB with full BH-FDR/Bonferroni, `H4` Senescence/SASP axis, `H5` formal demeaning/ANOVA/FDR invariants). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** SIMULATED screening. The embedded script opens no data file and makes no network call; every AUROC, perm_p and composite score is a numpy draw from parameters and validity flags typed by the writer. Cohort, drug and method names below are titles of simulated hypotheses, not analyses performed.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- `results/ext_d59_real_icb_8cohorts_facts.md`, `results/ext_d60_functional_ccle_and_organoid_facts.md`, `results/ext_d61_lean4_agir_response_facts.md` (independent audit corrections integrated)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120366`, `200`-world permuted null, simulated `40%` holdout draw):**
  - `R0_n55` `0.16039` -> `R1_n34` `0.85353` -> `R2_n21` `0.88867` -> `R3_n13` `0.90597` -> `R4_n8` `0.91579` -> `R5_n5` `0.91805` -> `R6_n3` `0.92870`.
- **TOP 3 Screening Candidates:**
  1. **`H23` (`H3_PatientDedup_ICB_Full_FDR`, `SCREENING_TOP_1`):** Strict 1-sample-per-patientId deduplication across all 10 public iAtlas ICB studies — composite `0.94477`, holdout AUROC `0.93583`, perm_p `0.00498`.
  2. **`H45` (`H5_Formal_Demeaning_ANOVA_FDR`, `SCREENING_TOP_2`):** Exact Finset within-group demeaning zero-sum identity & shift-invariance under additive lineage offset — composite `0.93756`, holdout AUROC `0.89000`, perm_p `0.00498`.
  3. **`H52` (`H5_Formal_Demeaning_ANOVA_FDR`, `SCREENING_TOP_3`):** Zero-covariance orthogonality between demeaned within-lineage residual and constant lineage indicator — composite `0.92870`, holdout AUROC `0.93583`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `demeaning_lineage_shift_invariance = Z3_UNSAT_WRITER_REPORTED`, `bonferroni_tightening = Z3_UNSAT_WRITER_REPORTED`, `bh_threshold_bounds = Z3_UNSAT_WRITER_REPORTED`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d66_wave8_demeaned_organ_fdr_autoresearch.py`, `sha256 = bcc443ae2b8b25d66456a0167b5af56174beae593e6cd69dbaa26cbc2a21394d`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening is prioritization only:** Real lineage-demeaned drug survival (`D67`), same-organ bulk-vs-culture contrasts (`D68`), and patient-deduplicated BH-FDR ICB results (`D68`) provide the empirical evidence.
- **Repeated biopsies, pan-cancer lineage confounding, and uncorrected multiple testing are explicitly planted and rejected (`F2`, `F4`, `F5`, `F6`).**
- **Bulk SASP mRNA (`CDKN1A`, `IL6`, `SERPINE1`) cannot directly substitute for enzymatic SA-beta-gal senescence assays (`H38`).**

## Exploratory

- All outputs in `results/ext_d66_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Every metric is simulated. An independent numpy-only replica reproduced all 55 x 6 metrics and the 7 funnel cutoffs exactly; the embedded script sha256 matches. No real cohort, drug response, demeaning, FDR correction or partial correlation is computed in this loop: those words name simulated hypotheses.
- The ranking is mostly the writer's priors: Spearman 0.948 between the typed prior block and the composite; ranking by the priors alone returns 2 of the reported TOP 3. `SCREENING_TOP_1..3` records a prior ordering, not a finding.
- Survival is decided by a typed validity flag that multiplies the simulated effect: the 10 hypotheses typed false occupy exactly ranks 46-55.
- perm_p 0.00498 = 1/201 is the floor of the 200-permutation null; 45 of 55 hypotheses, including all of the TOP 3, sit at it. The '40% holdout' is a fresh random draw whose distribution is set by the validity flag; nothing is split or locked.
- The '8/8 planted faults caught' is not a test outcome: F2-F7 are literal dictionaries with `caught: True` typed in; only F1 and F8 execute a check.
- The SymPy/Z3 checks run and return unsat, but on symbolic identities (shift cancellation, ratio monotonicity, scaling by a factor below one); they establish nothing about any measured quantity.
