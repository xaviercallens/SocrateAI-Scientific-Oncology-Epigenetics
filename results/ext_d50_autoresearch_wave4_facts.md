# Loop D50 Facts — Karpathy-Autoresearch Wave 4 Fibonacci Funnel (`55 -> 3`) (`ext/D50`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` new oncology hypotheses spanning `5` frontiers (`M1`–`M5`). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: f069b152adda65a51fa7c130bcc1fd5123b1f899`

## Files opened

- `results/ext_d46_autoresearch_wave3_disruptive.json` (Wave-3 prior screening baseline)
- `results/ext_d47_real_tcga_ferroptosis_9p21.json` and `results/ext_d48_real_tcga_6organ_cin_stroma_rna.json` (prior TCGA signals motivating non-TCGA replication)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Screening Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120350`, `200`-world permuted null, locked `40%` holdout):**
  - `R0_n55` cutoff `0.19747` -> `R1_n34` `0.75496` -> `R2_n21` `0.83281` -> `R3_n13` `0.86219` -> `R4_n8` `0.88593` -> `R5_n5` `0.88867` -> `R6_n3` `0.90984`.
- **TOP 3 Screening Candidates (prioritized for live non-TCGA and multi-organ tests in `D51`–`D52`):**
  1. **`M45` (`M5_CrossConsortium_NonTCGA_Transportability`, `SCREENING_TOP_1`):** Rank-invariant Mann-Whitney AUROC & Spearman rho transportability (TCGA -> METABRIC/CPTAC) — composite `0.93439`, train AUROC `0.94185`, holdout AUROC `0.90583`, null200 p95 `0.58676`, perm_p `0.00498`.
  2. **`M47` (`M5_CrossConsortium_NonTCGA_Transportability`, `SCREENING_TOP_2`):** 9p21 CDKN2A-MTAP co-deletion clinical prevalence replication in MSK-MET (n>25k) — composite `0.92759`, train AUROC `0.92506`, holdout AUROC `0.89417`, null200 p95 `0.59635`, perm_p `0.00498`.
  3. **`M46` (`M5_CrossConsortium_NonTCGA_Transportability`, `SCREENING_TOP_3`):** KEAP1/NFE2L2 -> SLC7A11/NQO1/GCLC ferroptosis shield external replication in CPTAC-LUAD — composite `0.90984`, train AUROC `0.91272`, holdout AUROC `0.87778`, null200 p95 `0.59197`, perm_p `0.00498`.
- **Symbolic & SMT Verification:**
  - SymPy derivatives: `dE/dLDHA = k/(C + 1)`, `dE/dCytotoxic = -k*(L + M)/(C + 1)**2`, `affine_diff = a*(-x1 + x2)`.
  - Z3 SMT checks: `rank_order_affine_invariance = Z3_UNSAT_WRITER_REPORTED`, `lactate_export_exhaustion_monotonicity = Z3_UNSAT_WRITER_REPORTED`, `cross_consortium_positive_pooling = Z3_UNSAT_WRITER_REPORTED`, `codel_conditional_probability_bounds = Z3_UNSAT_WRITER_REPORTED`, `raw_cutoff_non_transportability_witness = Z3_SAT_WITNESS_FOUND`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Complete standalone Python script (`run_d50_wave4_metabolic_exhaustion_autoresearch.py`, `sha256 = 30a8228f5a6c8299d1861af889b9590fd55feb3a7a568cca91267e90f7d67dcd`) embedded verbatim in `ext_d50_autoresearch_wave4_metabolic.json`.

## Opposite findings

- **Synthetic screening cannot replace real human-cohort measurement:** All `55` scores in `D50` are synthetic pre-screen prioritization rankings; real-world bulk cohorts frequently show organ-specific null or opposite correlations (such as `m6A` bulk transcripts or low-`n` `SF3B1` mutation strata), which must be tested directly on real cohorts in `D51` and `D52`.
- **Raw uncalibrated expression cutoffs fail cross-platform transportability (`M51`, `F2`, Z3 SAT witness):** Applying a raw RNA-seq RSEM cutoff directly to microarray intensities (`METABRIC`) or log-ratio proteomics (`CPTAC`) fails under negative additive shift (`pass_rate_after_shift = 0.0`), enforcing rank-invariant (`AUROC` / `Spearman rho`) descriptive comparisons across consortia.
- **Bulk gene-level RNA counts cannot directly quantify cryptic splice junctions (`M31`) or transcriptome-wide `m6A` stoichiometry (`M37`):** Both were pruned in Round 1 (`R1_n34`) as mechanistic over-claims.

## Exploratory

- All files in `results/ext_d50_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not biological verdicts).
