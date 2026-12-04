# Loop D78 Facts — Organon Biosymbolicum Wave 11 Autoresearch (`55 -> 3`, Same-Patient Paired HCMI Organoids & T-Cell Exhaustion vs Progenitor ICB Axis) (`ext/D78`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses covering `H1` same-patient paired Parent Tumor vs Derived Pure Model (`n=279` exact `HCMI` pairs, same TPM platform), `H2` within-patient `NQO1 - CAT` redox shift, `H3`/`H4` T-cell exhaustion (`TOX/PDCD1/LAG3/HAVCR2/TIGIT`) vs progenitor-memory (`TCF7/IL7R`) & `CD8A` confounding across `966` unique `iAtlas` ICB patients, and `H5` `31`-module / `430`-theorem Lean 4 formalization (`20/20` original proofs). Strictly research-only; zero clinical guidance; zero NHANES access.

> **Simulation disclosure:** SIMULATED screening. The embedded script opens no data file and makes no network call; every AUROC, perm_p and composite score is a numpy draw from parameters and validity flags typed by the writer. Cohort, patient-count, gene, organ, Lean-module and method names below are titles of simulated hypotheses, not analyses performed.

## Rule commit seen

`Rule commit seen: 0c2f68cf21cec450682bf028904b31421574a8cc`

## Files opened

- `results/ext_d72_nqo1_selectivity_facts.md` and `results/ext_d73_lean4_prodrug_selectivity_facts.md` (already merged on `main`, incorporating the independent reviewer's `HCMI` `SAMPLE_ANNOTATION` finding)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120378`, `200`-world permuted null, simulated `40%` holdout draw):**
  - `R0_n55` `0.31738` -> `R1_n34` `0.84745` -> `R2_n21` `0.86685` -> `R3_n13` `0.89202` -> `R4_n8` `0.90538` -> `R5_n5` `0.90772` -> `R6_n3` `0.92332` (`0` planted false hypotheses remaining from `R1` onward).
- **TOP 3 Screening Candidates:**
  1. **`H47` (`H5_Formal_Lean4_31Module_Paired_And_Exhaustion`, `SCREENING_TOP_1`):** Exact Finset paired variance reduction theorem: ∑(t_i - m_i)^2 < ∑t_i^2 + ∑m_i^2 whenever ∑(t_i * m_i) > 0 — composite `0.94040`, holdout AUROC `0.92875`, perm_p `0.00498`.
  2. **`H45` (`H5_Formal_Lean4_31Module_Paired_And_Exhaustion`, `SCREENING_TOP_2`):** 31-Module / 430-Theorem Lean 4 formalization with 20/20 completely original proofs (zero norm_num restatements, zero duplicate wrappers) — composite `0.93231`, holdout AUROC `0.86000`, perm_p `0.00498`.
  3. **`H12` (`H2_WithinPatient_Redox_NQO1_CAT_Shift`, `SCREENING_TOP_3`):** Direct same-patient paired test: does (NQO1 - CAT) strictly increase in pure derived tumor models vs parent bulk biopsy? — composite `0.92332`, holdout AUROC `0.84875`, perm_p `0.00498`.
- **SymPy & Z3 SMT:** `paired_confounder_cancel_diff = 0`, `paired_variance_strict_reduction_unsat = True`, `bulk_exhaustion_infiltration_sign_flip_unsat = True`, `within_patient_redox_shift_identity_unsat = True`.
- **Planted Adversarial Fault Suite:** `8/8` faults caught (`all_caught = True`).
- **Reproducibility:** Standalone Python script (`run_d78_autoresearch_wave11_paired_hcmi_exhaustion.py`, `sha256 = 29a078667be314ad31933f4103226c4cb0c71595c328d5467040c1b646a11a49`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening is prioritization only, never empirical evidence:** Real same-patient paired `HCMI` organoid contrasts (`D79`) and `966`-patient `iAtlas` ICB exhaustion/progenitor retrieval (`D80`) provide the empirical data.
- **In-vitro organoid culture conditions (atmospheric oxygen, growth media) can induce oxidative-stress transcription independently of pure compartment isolation (`H16`).**
- **Bulk pre-treatment RNA-seq cannot directly measure single-cell `Tex-prog` vs `Tex-term` fractions (`H38`).**

## Exploratory

- All outputs in `results/ext_d78_*` are `not human-checked` computational screening outputs (`SCREENING_TOP_1..3` are prioritization tags, not verdicts).

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Every metric is simulated. An independent numpy-only replica reproduced all 55 x 6 metrics, the ranking and the 7 funnel cutoffs exactly; the embedded script sha256 matches. No HCMI retrieval, paired test, BH-FDR, Bonferroni, CD8A normalisation, Spearman, deduplication or TBP control is computed; the script opens no data file and makes no network call.
- The counts typed into the hypothesis titles are right but are not retrieved here. Per the public cBioPortal API (2026-12-04), study `pancan_hcmi_2025` has 1,183 samples, of which 949 from 624 patients carry mRNA TPM; exactly 279 of those patients have both a cancer model aliquot and a matched tumour aliquot on that platform. The six largest cancer types among the 279 (colorectal 69, pancreatic 43, glioma 40, oesophagogastric 29, melanoma 19, NSCLC 10) cover 210 of 279, so that stratification is not exhaustive (19 types in all). The 966 iAtlas patients is the number merged earlier from D68, not recomputed here.
- The ranking largely follows the writer's priors, which carry 0.60 of the composite weight against 0.30 for the holdout AUROC (Spearman 0.910 overall, 0.829 within the 44 hypotheses typed true). Ranking by the priors alone gives H01, H45, H47, so the order inside the TOP 3 is simulation noise.
- The 11 hypotheses typed false occupy exactly ranks 45-55, and all 44 typed true clear the null threshold while none of the 11 does: '0 planted false remaining from R1' is true by construction. perm_p 0.00498 = 1/201 is the floor of the null and 44 of 55 sit at it, the TOP 3 among them. The 55 permutation tests are uncorrected. The '40% holdout' is a fresh independent draw, not a locked split.
- '8/8 planted faults caught' is a literal list of eight `(fault_id, True)` tuples; nothing is planted, run or caught. The SymPy and Z3 checks restate elementary algebra over free symbols: a patient offset cancelling in a paired difference, a variance difference equal to -2 times a covariance, a sign step, a direct contradiction of the form x > y and x <= y, and a double-difference rearrangement. The variance check assumes the identity rather than deriving it, and the bound labelled Cauchy-Schwarz follows from (a-b)^2 <= 2a^2 + 2b^2.
- The '31-module / 430-theorem Lean formalization' and the '30 prior modules with 4/4 kernel controls' are titles of simulated hypotheses: this branch has no Lean file, and D77, D79 and D80 were unmerged at review. 'Replication', 'confirming' and 'proves' in hypothesis titles name questions or named faults, not results; asking whether immune and stromal genes collapse in pure epithelial organoids is near-tautological. Nothing here bears on the safety or use of any drug.
