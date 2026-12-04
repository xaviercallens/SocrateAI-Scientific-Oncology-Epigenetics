# Loop D87 Facts — Strictly Pre-Treatment, ICI-Treated-Only, OLS-Residualized T-Cell Exhaustion vs Progenitor Audit (`iAtlas`) (`ext/D87`)

> **Status:** `not human-checked` — pure descriptive retrieval strictly restricted to **pre-treatment (`SAMPLE_TREATMENT == 'Pre'`) AND checkpoint-inhibitor-treated (`ICI_RX` non-None)** unique patients across all `10` `iAtlas` studies (`1043` raw labeled samples -> excluded `111` on-treatment & `98` non-ICI -> **`834` strictly pre-treatment ICI unique patients**, `8` evaluable cohorts, `80` global tests). Directly resolves all `D80` independent-review catches (timepoint filtering, non-ICI exclusion, and arithmetic variance-mismatch elimination via exact OLS residualization). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 55f7e2c2aba453c1d113a2ff5e9abd7f58aaac10`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): all `10` `*_iatlas_*` cohorts (`SAMPLE_TREATMENT`, `ICI_RX`, `RESPONSE`, `RESPONDER`, and log-mRNA profiles)
- `results/ext_d80_icb_exhaustion_facts.md` (already merged on `main`, incorporating all independent-review filtering and variance-matching corrections)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Variance-Mismatch vs Exact OLS Orthogonality Diagnostic (across all `8` evaluable cohorts):**
  - Median `std(CD8A) = 1.885` vs `std(Exhaustion_5g) = 1.474` -> unscaled `Exhaustion_5g - CD8A` correlates strongly **negatively** with `CD8A` (`median r = -0.675`, pure arithmetic variance-mismatch!).
  - **Exact OLS residual `Exhaustion_5g_resid_CD8A`:** `max |r(resid, CD8A)| = 0.0` (`0.000000`, 100% orthogonal to `CD8A`!).
- **Patient-Weighted Meta-AUROC across ALL `10` Computed Markers (strictly pre-treatment ICI-treated patients, `80` global tests):**
  - **`CXCL9`:** weighted meta-AUROC = **`0.6391`** (`7/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 2`, `Bonf<0.05: 2`).
  - **`CD8A`:** weighted meta-AUROC = **`0.62023`** (`6/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 2`, `Bonf<0.05: 2`).
  - **`Exhaustion_5g`:** weighted meta-AUROC = **`0.60594`** (`6/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 2`, `Bonf<0.05: 2`).
  - **`TBP_control`:** weighted meta-AUROC = **`0.52104`** (`4/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 0`, `Bonf<0.05: 0`).
  - **`Progenitor_2g`:** weighted meta-AUROC = **`0.51431`** (`5/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 0`, `Bonf<0.05: 0`).
  - **`Exhaustion_5g_resid_CD8A`:** weighted meta-AUROC = **`0.51157`** (`3/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 0`, `Bonf<0.05: 0`).
  - **`z_Exhaustion_minus_z_CD8A`:** weighted meta-AUROC = **`0.48689`** (`3/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 0`, `Bonf<0.05: 0`).
  - **`Progenitor_2g_resid_Exh5g`:** weighted meta-AUROC = **`0.42123`** (`2/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 1`, `Bonf<0.05: 1`).
  - **`unscaled_Exhaustion_minus_CD8A`:** weighted meta-AUROC = **`0.42114`** (`2/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 1`, `Bonf<0.05: 1`).
  - **`Progenitor_2g_resid_CD8A`:** weighted meta-AUROC = **`0.41458`** (`2/8` cohorts > 0.50, `n=804` unique pre-treatment ICI patients, `FDR<0.05: 1`, `Bonf<0.05: 1`).
- **Global Multiple-Testing Survivors (`80` tests):** `BH-FDR < 0.05`: `9/80`; `Bonferroni < 0.05`: `9/80` (mel_iatlas_gide_2019:CXCL9 (0.82879, p_bonf=0.00012391), blca_iatlas_imvigor210_2017:Progenitor_2g_resid_CD8A (0.32174, p_bonf=0.00063962), mel_iatlas_gide_2019:CD8A (0.80076, p_bonf=0.00088736), mel_iatlas_gide_2019:unscaled_Exhaustion_minus_CD8A (0.21288, p_bonf=0.002181), blca_iatlas_imvigor210_2017:Progenitor_2g_resid_Exh5g (0.33632, p_bonf=0.0033042), mel_iatlas_gide_2019:Exhaustion_5g (0.77879, p_bonf=0.0037083), rcc_iatlas_immotion150_2018:CD8A (0.68875, p_bonf=0.011518), rcc_iatlas_immotion150_2018:Exhaustion_5g (0.68608, p_bonf=0.014294)).
- **Excluded Non-ICI Comparator Arm Check:** `IMmotion150` excluded sunitinib non-ICI arm (`n=82`): `CXCL9=0.52658`, `CD8A=0.44397`, `Exhaustion_5g_resid_CD8A=0.55675`.
- **Reproducibility:** Standalone Python script (`run_d87_strict_pretreat_icb_ols_residual.py`, `sha256 = d532533796c68ec14146e77c560a6ca3aa109b535fc57c89661fe37eafee2e26`) embedded verbatim in JSON.

## Opposite findings

- **Eliminating the arithmetic variance-mismatch completely overturns the `D80` subtraction drop:** While unscaled `Exhaustion_5g - CD8A` drops to `0.42114` purely because `std(CD8A) > std(Exhaustion_5g)` (`median r_CD8A = -0.675`), **exact orthogonal OLS-residualized `Exhaustion_5g_resid_CD8A` moves right back to null (`0.51157`, `0` global FDR/Bonferroni hits)**, and variance-matched `z_Exhaustion_minus_z_CD8A` is likewise null (`0.48689`, `0` global hits).
- **Progenitor residuals show an inverse bladder-cohort signal rather than positive prediction:** `Progenitor_2g_resid_CD8A` (`0.41458`) and `Progenitor_2g_resid_Exh5g` (`0.42123`) each have `1` **inverse** global Bonferroni survivor in `IMvigor210` (`AUROC = 0.322–0.336`, likely reflecting non-T-cell `TCF7`/`IL7R` bulk expression in urothelial tumors) and add zero positive predictive power over `CXCL9`/`CD8A`.
- **Clear scientific verdict on bulk pre-treatment ICB RNA-seq:** Once total T-cell abundance (`CD8A`) is properly orthogonalized out (without arithmetic variance-mismatch), **bulk T-cell exhaustion state adds ZERO predictive power (`0.51157`, `0` global hits)** and **progenitor residuals add zero positive predictive power** — all reproducible positive bulk signal resides in T-cell/chemokine infiltration (`CXCL9 = 0.6391`, `CD8A = 0.62023`).
- **Multiplicity note:** The `80` tests share nested gene components (`Exhaustion_5g`, `CD8A`, `Progenitor_2g`) rather than `80` independent hypotheses.

## Exploratory

- All outputs in `results/ext_d87_*` are `not human-checked` pure descriptive pre-treatment ICI retrieval outputs; none are verdicts or clinical guidance.

## Corrections after review (2026-12-04)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Independent live recomputation from the public cBioPortal API reproduced every printed number: the 1,043 / 111 / 98 / 834 funnel, 10 studies and 8 evaluable cohorts, all 10 weighted meta-AUROCs to five decimals, the 80-test family with its 9 BH and 9 Bonferroni survivors and their corrected p-values, the variance diagnostics (median std(CD8A) 1.885 against std(Exhaustion_5g) 1.474, median r -0.675, max |r(OLS residual, CD8A)| 0.0) and the excluded sunitinib arm (n=82; CXCL9 0.527, CD8A 0.444, residual 0.557). The script sha256 recomputes and the timepoint and treatment filters do what the file says.
- The pre-treatment and treated-patient restrictions are real, and they are this file's substantive advance over D80: every retained sample is labelled pre-treatment with a non-empty treatment field, and no patient contributed a second such sample, so the 834 are 834 distinct patients. The funnel mixes units, though: 1,043, 111 and 98 count response-labelled samples, not patients. Most excluded on-treatment biopsies belong to patients who stay in through their pre-treatment sample (43 of 56 in Riaz, 16 of 18 in Gide, 19 of 29 in Prince); the rest are patients with only an on-treatment biopsy and are dropped entirely (13 in Riaz, 15 in Prins, 10 in Prince, 2 in Gide, 1 in Hugo).
- 834 is not the analysed sample. Every meta-AUROC rests on n=804: the two cohorts that can never be evaluable (3 responders of 16 in Choueiri, 0 of 14 in Prins) account for the other 30. The per-cohort counts are 298, 165, 122, 73, 49, 40, 31 and 26.
- The residualisation does remove the variance mismatch rather than rename it. The residual's linear correlation with CD8A is zero by construction, and its rank correlation, which is not constrained, is also small and if anything positive: median +0.052, range -0.048 to +0.176 across the eight cohorts, against -0.78 to -0.41 for the unscaled difference. The inverted readout of D80 is gone. But 'max |r| = 0.0, 100% orthogonal' is an identity of least squares and should not be printed as a diagnostic result.
- 'Adds ZERO predictive power' overstates what a null residual AUROC can show. CD8A explains 70 to 93 per cent of the exhaustion score's variance in these cohorts (93 per cent in Gide, where most survivors sit), so residualising leaves 7 to 30 per cent of its spread; 0.51157 is a low-information result, not evidence that exhaustion state carries no signal. 'Clear scientific verdict' is withdrawn, since this is a parallel retrieval session that reaches no verdict, and so are 'completely overturns' and 'directly resolves all D80 catches': D80's corrections also recorded that the test family is nested and that its survivors concentrate in one cohort, and both remain true here.
- The 80 tests are not 80 independent hypotheses, as the body's own note says, and the family is inflated by a score this file itself calls an arithmetic artifact: the unscaled difference supplies 8 of the 80 tests and 1 of the 9 Bonferroni survivors. Five of the ten markers are transforms of the same three scores built from nine genes. Of the 9 survivors, 4 are Gide (73 patients), 3 IMvigor210 and 2 IMmotion150.
- The 10 sunitinib-arm tests sit outside the correction family and are reported uncorrected, and no test compares the arms, so the contrast that matters is not assessed: CD8A reaches 0.689 in the IMmotion150 checkpoint arm against 0.444 in its sunitinib arm. That arm holds 82 patients, not the 89 the script docstring claims, and Prince contributes 16 exclusions, not 24; the script is left unedited so its hash stays valid.
- The one inverse survivor among the progenitor residuals rests on a single cohort: 0.322 (p 8.0e-06) in IMvigor210 and 0.360 (p 0.041) in Gide, non-significant in the other six. It is not a CD8A artifact (rank correlation -0.023) and not a sign-flipped CXCL9 (-0.091), so the non-T-cell reading stays a conjecture that one cohort of eight cannot separate from chance.
- Checked and clean: TBP behaves as a real and failing control (0.52104, no survivor); the log-rescaling heuristic fired in no cohort because every profile is already on a log scale; the files named under 'Files opened' all exist on main; the rule commit is the D80 merge; the PSV fields are constant; no identity strings appear in the embedded script.
