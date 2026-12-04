# Loop D78 Facts — Organon Biosymbolicum Wave 11 Autoresearch (`55 -> 3`, Same-Patient Paired HCMI Organoids & T-Cell Exhaustion vs Progenitor ICB Axis) (`ext/D78`)

> **Status:** `not human-checked` — computational screening & symbolic/SMT triage across `55` hypotheses covering `H1` same-patient paired Parent Tumor vs Derived Pure Model (`n=279` exact `HCMI` pairs, same TPM platform), `H2` within-patient `NQO1 - CAT` redox shift, `H3`/`H4` T-cell exhaustion (`TOX/PDCD1/LAG3/HAVCR2/TIGIT`) vs progenitor-memory (`TCF7/IL7R`) & `CD8A` confounding across `966` unique `iAtlas` ICB patients, and `H5` `31`-module / `430`-theorem Lean 4 formalization (`20/20` original proofs). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 0c2f68cf21cec450682bf028904b31421574a8cc`

## Files opened

- `results/ext_d72_nqo1_selectivity_facts.md` and `results/ext_d73_lean4_prodrug_selectivity_facts.md` (already merged on `main`, incorporating the independent reviewer's `HCMI` `SAMPLE_ANNOTATION` finding)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fibonacci Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`, seed `2026120378`, `200`-world permuted null, locked `40%` holdout):**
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
