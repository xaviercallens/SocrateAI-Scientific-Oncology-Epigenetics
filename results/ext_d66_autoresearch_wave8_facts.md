# Loop D66 Facts — Organon Biosymbolicum Wave 8 Autoresearch (`55 -> 3`, Post-Audit Gold Standard) (`ext/D66`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses directly incorporating all `4` independent-review upgrades (`H1` 39-lineage-demeaned 266-drug CCLE scan with BH-FDR, `H2` exact same-organ bulk-vs-organoid-vs-cell-line attribution, `H3` strictly patient-deduplicated all-10 iAtlas ICB with full BH-FDR/Bonferroni, `H4` Senescence/SASP axis, `H5` formal demeaning/ANOVA/FDR invariants). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- `results/ext_d59_real_icb_8cohorts_facts.md`, `results/ext_d60_functional_ccle_and_organoid_facts.md`, `results/ext_d61_lean4_agir_response_facts.md` (independent audit corrections integrated)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120366`, `200`-world permuted null, locked `40%` holdout):**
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
