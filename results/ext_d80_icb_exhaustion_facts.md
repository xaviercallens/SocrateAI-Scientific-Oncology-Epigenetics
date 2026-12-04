# Loop D80 Facts — T-Cell Exhaustion vs Progenitor-Memory & Bulk `CD8A` Confounding Audit across All `10` Patient-Deduplicated `iAtlas` ICB Cohorts (`ext/D80`)

> **Status:** `not human-checked` — pure descriptive retrieval across all `10` public `iAtlas` ICB cohorts (`1043` samples -> **`966` strictly unique patients**, `1` deterministic sample/`patientId`), reporting **ALL `12` computed markers** across all evaluable cohorts (`96` global tests) with global BH-FDR and global Bonferroni correction. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 0c2f68cf21cec450682bf028904b31421574a8cc`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): all `10` `*_iatlas_*` ICB cohorts
- `results/ext_d68_same_organ_and_dedup_icb_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Patient-Weighted Meta-AUROC across ALL `12` Computed Markers (`8` evaluable cohorts, `96` global tests):**
  - **`CXCL9`:** weighted meta-AUROC = **`0.61806`** (`7/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 2`, `Bonf<0.05: 2`).
  - **`LAG3`:** weighted meta-AUROC = **`0.61226`** (`8/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 2`, `Bonf<0.05: 1`).
  - **`CD8A`:** weighted meta-AUROC = **`0.61049`** (`7/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 2`, `Bonf<0.05: 1`).
  - **`TIGIT`:** weighted meta-AUROC = **`0.60177`** (`7/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 2`, `Bonf<0.05: 1`).
  - **`Exhaustion_5g`:** weighted meta-AUROC = **`0.59412`** (`7/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 2`, `Bonf<0.05: 1`).
  - **`PDCD1`:** weighted meta-AUROC = **`0.58475`** (`8/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 1`, `Bonf<0.05: 1`).
  - **`TOX`:** weighted meta-AUROC = **`0.56512`** (`5/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 2`, `Bonf<0.05: 0`).
  - **`HAVCR2`:** weighted meta-AUROC = **`0.55183`** (`6/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 1`, `Bonf<0.05: 0`).
  - **`TBP_control`:** weighted meta-AUROC = **`0.52358`** (`6/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 0`, `Bonf<0.05: 0`).
  - **`Progenitor_2g`:** weighted meta-AUROC = **`0.50857`** (`6/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 0`, `Bonf<0.05: 0`).
  - **`Exhaustion_minus_CD8A`:** weighted meta-AUROC = **`0.42188`** (`1/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 1`, `Bonf<0.05: 1`).
  - **`Progenitor_minus_Exhaustion`:** weighted meta-AUROC = **`0.39333`** (`1/8` cohorts > 0.50, `n=922` unique patients, `FDR<0.05: 2`, `Bonf<0.05: 1`).
- **Direct Bulk `CD8A` Infiltration Confounding Measurement (median within-cohort Spearman `rho` with `CD8A`):**
  - `PDCD1=0.8712`, `TIGIT=0.8615`, `LAG3=0.8226`, `CXCL9=0.7875`, `TOX=0.7344`, `HAVCR2=0.6844`, `IL7R=0.6429`, `TCF7=0.4436`, `TBP=0.0056`.
- **Global Multiple-Testing Survivors (`96` total tests):**
  - **Global BH-FDR (`q_BH < 0.05`):** `17/96` tests (mel_iatlas_gide_2019:CD8A (0.79643, q=0.00054186), mel_iatlas_gide_2019:LAG3 (0.79143, q=0.00054186), blca_iatlas_imvigor210_2017:Progenitor_minus_Exhaustion (0.32826, q=0.00054186), mel_iatlas_gide_2019:CXCL9 (0.78286, q=0.00064013), mel_iatlas_gide_2019:Exhaustion_minus_CD8A (0.22929, q=0.00091472), mel_iatlas_gide_2019:TIGIT (0.76929, q=0.00091472), mel_iatlas_gide_2019:Exhaustion_5g (0.76857, q=0.00091472), mel_iatlas_gide_2019:PDCD1 (0.74536, q=0.0032352)).
  - **Global Bonferroni (`p_bonf < 0.05`):** `9/96` tests (mel_iatlas_gide_2019:CD8A (0.79643, p_bonf=0.00103), mel_iatlas_gide_2019:LAG3 (0.79143, p_bonf=0.0014471), blca_iatlas_imvigor210_2017:Progenitor_minus_Exhaustion (0.32826, p_bonf=0.0016256), mel_iatlas_gide_2019:CXCL9 (0.78286, p_bonf=0.0025605), mel_iatlas_gide_2019:Exhaustion_minus_CD8A (0.22929, p_bonf=0.0055958), mel_iatlas_gide_2019:TIGIT (0.76929, p_bonf=0.0061225), mel_iatlas_gide_2019:Exhaustion_5g (0.76857, p_bonf=0.006403), mel_iatlas_gide_2019:PDCD1 (0.74536, p_bonf=0.025882)).
- **Reproducibility:** Standalone Python script (`run_d80_icb_exhaustion_vs_progenitor.py`, `sha256 = 568945a22031afd6cb18aaf724fef7517e44551de9b62604888e752c9908f2df`) embedded verbatim in JSON.

## Opposite findings

- **Bulk T-cell exhaustion markers appear positively associated with ICB response in part because of collinearity with total `CD8A` T-cell abundance:** `PDCD1` (`rho_CD8A=0.8712`), `LAG3` (`0.8226`), `TIGIT` (`0.8615`), and `TOX` (`0.7344`) strongly track `CD8A` in bulk pre-treatment biopsies. Once `CD8A` is subtracted (`Exhaustion_minus_CD8A`), the weighted meta-AUROC flips **below `0.50`** to **`0.42188`** (`1` inverse global Bonferroni survivor in `Gide`: `0.229`) — and **`Progenitor_minus_Exhaustion`** flips to **`0.39333`** (`1` inverse Bonferroni survivor in `IMvigor210`: `0.328`), demonstrating unequal bulk `CD8A` loading (`TCF7=0.4436` vs `PDCD1=0.8712`) and showing that neither ratio beats simple `CXCL9` (`0.61806`) or `CD8A` (`0.61049`) in bulk pre-treatment RNA-seq!
- **Bulk RNA-seq cannot resolve `TCF7+` progenitor-exhausted CD8+ T cells (`Tex-prog`) from non-T cells expressing `TCF7` or `IL7R`:** True `Tex-prog` vs `Tex-term` separation requires single-cell RNA-seq (`scRNA-seq`) gated on `CD8A+` T cells.

## Exploratory

- All outputs in `results/ext_d80_*` are `not human-checked` pure descriptive patient-deduplicated ICB retrieval outputs; none are verdicts or clinical guidance.

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent live recomputation from the public cBioPortal API: every printed number reproduces, including all 12 weighted meta-AUROCs to five decimals, the 9 median correlations with CD8A, the 10 cohorts and 8 evaluable, 1,043 labelled samples reduced to 966 patients, the 96-test family, and the 17 BH and 9 Bonferroni survivors. Script sha256 recomputes; the per-patient deduplication is real.
- 'Pre-treatment' is withdrawn: the script never reads the treatment-timepoint field, which exists in all 10 cohorts, and 100 of the 966 retained samples are on-treatment biopsies (49 of 56 in Riaz, 18 of 75 in Gide, 18 of 66 in Prince, 14 of 28 in Prins, 1 of 27 in Hugo); in Gide the lexicographic pick chose the on-treatment sample for all 16 patients that had both. Restricted to pre-treatment samples (932 patients), the survivors and the ordering are unchanged (CXCL9 0.630, CD8A 0.608, TBP 0.535), so the ordering stands but the wording does not describe what was analysed.
- 'ICB cohorts' overstates the sample: 104 of the 966 patients received no checkpoint inhibitor (89 in the IMmotion150 sunitinib comparator arm, 24 in Prince). Restricted to treated patients (862), the ordering is again unchanged (CXCL9 0.628, CD8A 0.624).
- The AUROCs below 0.50 for the two subtraction scores are an arithmetic property of the subtraction, not a result about exhaustion. CD8A has the larger spread of the two terms in all 8 evaluable cohorts, so the difference tracks CD8A inversely (Spearman -0.78 to -0.44 across cohorts, against -0.62 to +0.16 with the exhaustion mean itself): subtracting one higher-variance gene from a lower-variance five-gene average yields an inverted CD8A readout. 'Purely' and 'demonstrating' are withdrawn: the collinearity is measured but no variance-matched or residualised adjustment was run.
- The 96 tests are heavily nested, so neither correction family is 96 independent hypotheses: the five-gene mean reuses five markers each tested alone, and the two subtraction scores reuse those plus CD8A, TCF7 and IL7R. Eight of the nine Bonferroni survivors come from one cohort (Gide, 75 patients), seven of them the same CD8A-correlated signal re-tested.
- 'All 10 cohorts' overstates: two can never be evaluable (3 responders of 16 in one, no responders at all among 28 in the other), so the analysis rests on 8 cohorts and 922 patients. '1,043 samples' counts response-labelled samples with RNA, not cohort sizes.
- Checked and clean: TBP is reported as a real and failing control (0.524, no survivor); the rescaling heuristic fired in no cohort because every profile is already log-scale; no CXCL9:SPP1 ratio is claimed here, and CXCL9 alone being top is consistent with the earlier D63 and D68 findings.
