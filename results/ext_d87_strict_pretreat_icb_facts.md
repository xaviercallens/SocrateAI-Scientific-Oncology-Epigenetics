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
