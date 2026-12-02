Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, live cBioPortal empirical verification of `F6_WithinStratum` and Simpson paradox resolution on `MSK-MET 2021` (`n = 25,775`) plus `TCGA PanCancer Atlas 2018` (`32` studies, `10,967` catalog samples), and explicit opposite findings for Stream D15 (`results/ext_d15_f6_within_stratum_cbioportal.json`, `results/ext_d15_f6_within_stratum_strata.psv`, `results/ext_d15_f6_simpson_genes.psv`).
Pure L1/L2 observational somatic-genomics progression analysis on public cBioPortal cohorts ONLY; zero NHANES data, zero clinical guidance, and zero treatment advice.

# Hand-Back Facts: Stream D15 — Empirical Verification of `F6_WithinStratum` & Simpson Paradox Resolution (`MSK-MET 2021` + `TCGA PanCancer Atlas 2018`)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D15 is `blind: no` (empirical public-API verification of Stream D13 `F6_WithinStratum` predictions against public cBioPortal somatic datasets). Files opened read-only:
1. Repository read-only gate checker: `sim/ext_pr_check.py` (at `22d4bb204a06f31ee8e859745a3f14d894b10b61`).
2. Scratch Wave-3/4 empirical and synthetic anchors (read-only): `fetch_d9_mskmet_civic_otmcp.py`, `d9_mskmet_civic_otmcp.json` (`MSK-MET 2021` `n = 25,775`, `18`-gene pan-cancer pooled ORs), `d13_payload/pr_files/ext_d13_alphaevolve_r3_results.json`, and `d13_payload/pr_files/ext_d13_alphaevolve_r3_facts.md` (`F6_WithinStratum` vs `F6_PooledConfounded`).

Zero repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d15_f6_within_stratum_cbioportal.json` — Complete live-verified machine-readable JSON with cBioPortal REST API provenance URLs, exact `25,775`-sample and `18/18`-gene D9 parity checks, top-10 within-stratum `FGA`/`TMB`/`MSI` contrasts, 18-gene Pooled vs Mantel-Haenszel (`OR_MH`, Robins-Breslow-Greenland 95% CI, CMH $\chi^2$, Breslow-Day-Tarone heterogeneity) + Simpson Shift analysis, extended 6 solid-tumor driver sensitivity panel (`PTEN`, `RB1`, `CDKN2A`, `EGFR`, `BRAF`, `ATM`), exact MLE stratified vs pooled logistic regression (`beta_FGA` vs `beta_TMB` and `log1p(TMB)`), and `TCGA PanCancer Atlas 2018` primary Stage I/II vs Stage III/IV cross-anchor.
- `results/ext_d15_f6_within_stratum_strata.psv` — Pipe-separated table of the top-10 `msk_met_2021` cancer types (`11` columns: `cancer_type|n_primary|n_met|fga_med_prim|fga_med_met|fga_ratio|fga_mwu_p|tmb_med_prim|tmb_med_met|tmb_ratio|tmb_mwu_p`).
- `results/ext_d15_f6_simpson_genes.psv` — Pipe-separated table of the exact 18 `D9` genes (`8` columns: `gene|or_pooled|or_mh_stratified|mh_ci_low|mh_ci_high|simpson_shift_ratio|sign_reversed_by_pooling|top_stratum_driver`).
- `results/ext_d15_f6_within_stratum_facts.md` — This hand-back report.

## Cohort Verification & D9 Exact Parity (`[V]` Live cBioPortal API, `2026-12-02`)
- **`msk_met_2021` (PMID:35120664):** `25,775` total sequenced tumors (`15,632` Primary, `10,143` Metastasis) across `27` cancer types (all `27` contain both Primary and Metastasis samples). Exact `100%` count parity with `d9_mskmet_civic_otmcp.json` on total samples, Primary/Metastasis split, global `FGA` median ratio (`1.9039` vs D9 `1.904`), global `TMB` median ratio (`1.0000` vs D9 `1.0`), and all `18/18` D9 gene mutation counts.
- **Clinical attributes populated live:** `SAMPLE_TYPE` (`25,775`), `CANCER_TYPE` (`25,775`), `FRACTION_GENOME_ALTERED` (`25,775`), `TMB_NONSYNONYMOUS` (`25,775`), `ORGAN_SYSTEM` (`25,775`), `MSI_TYPE` (`25,774`), `MSI_SCORE` (`25,773`), `METASTATIC_SITE` (`10,143` metastatic samples).

## Master Quantitative Tables (`[V]` Live cBioPortal Run `2026-12-02`)

### Table 1 — Top-10 Cancer Types: Within-Stratum `FGA` vs `TMB` (`n = 20,729` tumors, `80.4%` of `MSK-MET 2021`)
Testing `F6_WithinStratum` strictly inside each cancer type (two-sided Mann-Whitney U, rank-biserial effect size $r_{rb} = 2U/(n_m n_p) - 1$, positive = Metastasis > Primary):
- **`FGA` significantly elevated in Metastasis vs Primary (`median_ratio > 1.0`, `p < 0.01`):** **`7/10`** cancer types (identical `7/10` by `mean_ratio > 1.0` and `r_rb > 0` at `p < 0.01`).
- **`TMB` significantly elevated in Metastasis vs Primary (`median_ratio > 1.0`, `p < 0.01`):** **`5/10`** cancer types (identical `5/10` by `mean_ratio > 1.0` and `r_rb > 0` at `p < 0.01`; Colorectal `TMB` is significantly *depleted* in Metastasis, `r_rb = -0.063`, `p = 2.19e-03`, matching MSI-H depletion `11.75% -> 3.14%`).

| Rank | Cancer Type | Prim `n` | Met `n` | `FGA` Med (P -> M) | `FGA` Ratio | `FGA` $r_{rb}$ | `FGA` MWU `p` | `TMB` Med (P -> M) | `TMB` Ratio | `TMB` $r_{rb}$ | `TMB` MWU `p` |
|---:|---|---:|---:|---|---:|---:|---:|---|---:|---:|---:|
| 1 | Non-Small Cell Lung Cancer | 2,923 | 1,787 | `0.0666 -> 0.2110` | **3.168x** | `+0.317` | `1.34e-74` | `5.19 -> 6.05` | `1.167x` | `+0.099` | `1.09e-08` |
| 2 | Colorectal Cancer | 2,401 | 1,147 | `0.1444 -> 0.2141` | **1.483x** | `+0.210` | `3.34e-24` | `6.05 -> 6.05` | `1.000x` | `-0.063` | `2.19e-03` |
| 3 | Breast Cancer | 1,561 | 1,048 | `0.1771 -> 0.2562` | **1.447x** | `+0.200` | `4.71e-18` | `2.59 -> 3.91` | **1.509x** | `+0.280` | `5.42e-34` |
| 4 | Prostate Cancer | 1,312 | 860 | `0.0670 -> 0.2114` | **3.158x** | `+0.523` | `1.29e-94` | `1.73 -> 2.94` | **1.698x** | `+0.296` | `6.41e-32` |
| 5 | Pancreatic Cancer | 1,170 | 820 | `0.0246 -> 0.1380` | **5.610x** | `+0.341` | `2.28e-38` | `3.46 -> 3.91` | `1.132x` | `+0.135` | `2.47e-07` |
| 6 | Endometrial Cancer | 972 | 343 | `0.0347 -> 0.1552` | **4.479x** | `+0.391` | `4.29e-27` | `6.05 -> 5.87` | `0.970x` | `-0.041` | `2.59e-01` |
| 7 | Ovarian Cancer | 443 | 740 | `0.3497 -> 0.3627` | `1.037x` | `+0.012` | `7.24e-01` | `3.33 -> 3.33` | `1.000x` | `+0.030` | `3.78e-01` |
| 8 | Bladder Cancer | 915 | 243 | `0.1238 -> 0.1467` | `1.185x` | `+0.027` | `5.13e-01` | `8.65 -> 7.78` | `0.900x` | `-0.086` | `3.97e-02` |
| 9 | Melanoma | 333 | 809 | `0.1770 -> 0.2232` | **1.261x** | `+0.115` | `2.29e-03` | `4.44 -> 11.74` | **2.647x** | `+0.270` | `6.36e-13` |
| 10 | Hepatobiliary Cancer | 638 | 264 | `0.1364 -> 0.0967` | `0.709x` | `-0.074` | `8.09e-02` | `2.94 -> 3.46` | `1.178x` | `+0.096` | `2.23e-02` |

### Table 2 — Empirical Simpson Paradox Test Across All 18 `D9` Genes (`N = 25,775`, 27 Cancer-Type Strata)
Mantel-Haenszel common odds ratios (`OR_MH`) with exact Robins-Breslow-Greenland 95% CIs, Cochran-Mantel-Haenszel `p`, Breslow-Day-Tarone heterogeneity `p`, and Simpson Shift (`OR_MH / OR_pooled`):

| Gene | `OR_pooled` (Fisher `p`) | `OR_MH` (All 27) | RBG 95% CI | `CMH p` | `OR_MH` (Top 10) | Simpson Shift | Sign Rev? | `BD-T p` | Key Empirical Finding |
|---|---:|---:|---|---:|---:|---:|---|---:|---|
| **`APC`** | **`0.8714`** (`2.0e-04`) | **`1.2334`** | `[1.109, 1.372]` | `1.1e-04` | `1.2950` | **`1.415x`** | **YES** | `2.4e-04` | **Textbook Simpson reversal:** pooled `PRIM_ENRICHED` flips to stratified `MET_ENRICHED` (CRC `OR=1.21`, Prostate `1.87`, NSCLC `1.40`, Melanoma `1.84`) |
| **`ARID1A`** | **`0.7685`** (`1.7e-09`) | **`0.9386`** | `[0.855, 1.030]` | `1.8e-01` | `0.9010` | **`1.221x`** | no | `5.5e-10` | Spurious pooled depletion collapses to null (`EQUIVALENT`); opposing strata (CRC `0.48`/Endometrial `0.62` vs NSCLC `1.47`/Melanoma `1.75`) |
| **`TP53`** | `1.2298` (`5.4e-16`) | **`1.3864`** | `[1.309, 1.468]` | `4.4e-29` | `1.4844` | **`1.127x`** | no | `1.7e-09` | Pooling attenuated true metastatic enrichment (Prostate `OR=2.05`, Melanoma `1.69`, NSCLC `1.60`, Endometrial `1.55`, CRC `1.47`) |
| **`PIK3CA`** | `0.7457` (`6.0e-15`) | **`0.8612`** | `[0.793, 0.935]` | `3.4e-04` | `0.8096` | **`1.155x`** | no | `2.1e-05` | Partially attenuated by pooling, yet remains `< 1.0` after stratification (CRC `0.64`, Endometrial `0.68`, Breast `0.84`) |
| **`KRAS`** | `0.8312` (`4.7e-09`) | **`0.8858`** | `[0.819, 0.958]` | `2.5e-03` | `0.8906` | `1.066x` | no | `1.3e-01` | Modest Simpson attenuation; remains weakly `< 1.0` (NSCLC `0.80`, Pancreatic `0.77`, CRC neutral `0.98`) |
| **`ESR1`** | `1.6163` (`4.4e-08`) | **`1.7674`** | `[1.480, 2.111]` | `2.5e-10` | `1.9014` | `1.093x` | no | `2.2e-17` | Massive Breast-specific enrichment (`2.1% -> 14.7%`, **`OR=7.98, p=1.3e-34`**) masked by pooling |
| **`AR`** | `1.0683` (`4.1e-01`) | `1.1005` | `[0.937, 1.293]` | `2.5e-01` | `1.1323` | `1.030x` | no | `9.2e-14` | Prostate-specific enrichment (`1.1% -> 9.1%`, **`OR=8.62, p=4.3e-19`**) offset by CRC depletion (`OR=0.50`); caught by `BD-T p=9.2e-14` |
| `NOTCH1` | `1.0044` (`9.5e-01`) | `0.9417` | `[0.820, 1.082]` | `4.0e-01` | `0.9733` | `0.938x` | yes (null) | `2.9e-02` | Null both ways; CRC `OR=0.53` (MSI-H depletion) |
| `TET2` | `1.0755` (`3.7e-01`) | `0.9588` | `[0.807, 1.139]` | `6.4e-01` | `0.9571` | `0.891x` | yes (null) | `1.3e-02` | Null both ways; CRC `OR=0.30` vs Melanoma `1.36` |
| `IDH2` | `0.5675` (`1.5e-03`) | `0.6157` | `[0.423, 0.897]` | `1.1e-02` | `0.6228` | `1.085x` | no | `6.2e-01` | Borderline shift (`PRIM_ENRICHED` -> `EQUIVALENT` at `p<0.01`, `p=0.011`) |
| `BRCA1` | `1.2260` (`1.6e-02`) | `1.1734` | `[0.987, 1.395]` | `7.1e-02` | `1.2422` | `0.957x` | no | `1.6e-05` | Null at `p<0.01` (`EQUIVALENT`); heterogeneous across strata |
| `BRCA2` | `1.0020` (`9.7e-01`) | `1.0198` | `[0.890, 1.168]` | `7.8e-01` | `1.0110` | `1.018x` | no | `6.0e-04` | Null both ways (`EQUIVALENT`) |
| `FAT1` | `1.0509` (`3.7e-01`) | `1.0164` | `[0.906, 1.141]` | `7.8e-01` | `1.0663` | `0.967x` | no | `2.6e-05` | Null both ways (`EQUIVALENT`) |
| `SETD2` | `1.0108` (`8.7e-01`) | `1.0724` | `[0.936, 1.228]` | `3.1e-01` | `1.0598` | `1.061x` | no | `4.9e-05` | Null both ways (`EQUIVALENT`) |
| `EZH2` | `1.0796` (`5.6e-01`) | `1.0719` | `[0.818, 1.404]` | `6.1e-01` | `1.1328` | `0.993x` | no | `2.2e-01` | Null both ways (`EQUIVALENT`) |
| `DNMT3A` | `0.8035` (`3.0e-02`) | `0.8105` | `[0.661, 0.994]` | `4.4e-02` | `0.8315` | `1.009x` | no | `1.3e-01` | Borderline depletion (`p=0.044`, `EQUIVALENT` at `p<0.01`) |
| `ASXL1` | `1.0531` (`5.4e-01`) | `1.0655` | `[0.899, 1.263]` | `4.6e-01` | `1.0315` | `1.012x` | no | `2.3e-01` | Null both ways (`EQUIVALENT`) |
| `IDH1` | `0.8881` (`3.3e-01`) | `0.8959` | `[0.700, 1.147]` | `3.8e-01` | `0.8699` | `1.009x` | no | `1.6e-01` | Null both ways (`EQUIVALENT`) |

*Extended 6 solid-tumor drivers sensitivity panel (in JSON):* `BRAF` exhibited dramatic opposite-direction Simpson inflation (**`OR_pooled = 1.4060` -> `OR_MH = 1.0039`**, 95% CI `[0.890, 1.133]`, `p = 0.95`, shift `0.714x`) driven by Melanoma's `70.8%` metastatic sampling rate; `PTEN` shifted `0.7549 -> 0.8827` (`p = 0.030`); `ATM` flipped across 1.0 (`0.9659 -> 1.0547`, null); `CDKN2A` (`1.1688 -> 1.0407`), `RB1` (`1.0980 -> 1.0890`), and `EGFR` (`1.0181 -> 1.0436`) were null after stratification.

### Table 3 — Exact MLE Stratified Logistic Regression: Standardized `beta_FGA` vs `beta_TMB` (Predicting Metastasis vs Primary)
Controlling jointly for standardized `FGA`, standardized `TMB` (linear and `log1p`-transformed sensitivity check), and cancer-type fixed effects (`N = 25,775` across all 27 strata; `N = 20,729` across top-10 strata):

| Scope & Model | `N` | `beta_FGA` (SE, `z`, `p`) | `OR / SD (FGA)` | `beta_TMB` (SE, `z`, `p`) | `OR / SD (TMB)` | `LR chi2(FGA \| TMB,CT)` vs `LR chi2(TMB \| FGA,CT)` |
|---|---:|---|---:|---|---:|---:|
| **All 27 strata (linear TMB)** | `25,775` | **`+0.4289`** (`0.0142`, `+30.27`, `2.63e-201`) | **`1.5356`** | `-0.0082` (`0.0157`, `-0.52`, `6.01e-01`) | `0.9918` | **`959.6` vs `0.3`** |
| **All 27 strata (`log1p(TMB)`)** | `25,775` | **`+0.4220`** (`0.0142`, `+29.72`, `4.05e-194`) | **`1.5250`** | `+0.1007` (`0.0157`, `+6.40`, `1.55e-10`) | `1.1059` | `|beta_FGA / beta_logTMB| = 4.19x` |
| **Top-10 strata (linear TMB)** | `20,729` | **`+0.4693`** (`0.0157`, `+29.85`, `9.66e-196`) | **`1.5989`** | `-0.0032` (`0.0170`, `-0.19`, `8.51e-01`) | `0.9968` | **`941.6` vs `0.0`** |
| **Top-10 strata (`log1p(TMB)`)** | `20,729` | **`+0.4631`** (`0.0157`, `+29.44`, `1.97e-190`) | **`1.5889`** | `+0.1157` (`0.0170`, `+6.80`, `1.02e-11`) | `1.1227` | `|beta_FGA / beta_logTMB| = 4.00x` |
| *Pooled unstratified (all 27)* | `25,775` | `+0.4389` (`+2.33%` pooling distortion) | `1.5511` | `+0.0320` (`+2.36`, `1.83e-02`) | `1.0325` | *Confounds cancer-type met rates* |

### Table 4 — Bonus Cross-Anchor: `TCGA PanCancer Atlas 2018` Primary Tumors (`Stage III/IV` vs `Stage I/II`)
Catalog verified live: `32` studies totaling `10,967` samples. Strictly restricted to `SAMPLE_TYPE == "Primary"` across 6 major solid tumor cohorts with AJCC pathologic staging (`PRAD` lacks AJCC anatomic stage in TCGA):

| TCGA Study | Stage I/II `n` | Stage III/IV `n` | `FGA` Med (I/II -> III/IV) | `FGA` Ratio (`p`) | `Aneuploidy` Med (I/II -> III/IV) | `Aneuploidy` $r_{rb}$ (`p`) | `TMB` Med (I/II -> III/IV) | `TMB` `p` |
|---|---:|---:|---|---:|---|---:|---|---:|
| `coadread` (Colorectal) | 324 | 256 | `0.191 -> 0.288` | **1.510x** (`1.47e-09`) | `9.0 -> 16.0` | **`+0.272`** (`2.26e-08`) | `3.70 -> 3.37` | `4.37e-03` (down) |
| `kirc` (Renal Clear Cell) | 303 | 209 | `0.113 -> 0.132` | **1.169x** (`1.22e-02`) | `3.0 -> 5.0` | **`+0.207`** (`1.00e-04`) | `1.60 -> 1.73` | `8.18e-01` |
| `brca` (Breast) | 797 | 268 | `0.249 -> 0.274` | `1.099x` (`2.53e-01`) | `10.0 -> 13.0` | **`+0.103`** (`1.29e-02`) | `1.33 -> 1.30` | `2.26e-01` |
| `blca` (Bladder) | 132 | 277 | `0.256 -> 0.292` | `1.141x` (`4.71e-01`) | `11.5 -> 15.0` | **`+0.167`** (`6.73e-03`) | `5.60 -> 5.98` | `5.07e-01` |
| `luad` (Lung Adeno) | 402 | 110 | `0.232 -> 0.248` | `1.067x` (`2.66e-01`) | `16.0 -> 17.0` | `+0.092` (`1.45e-01`) | `6.98 -> 6.25` | `4.72e-01` |
| `lusc` (Lung Squamous) | 394 | 90 | `0.384 -> 0.414` | `1.080x` (`1.09e-01`) | `16.0 -> 17.0` | `-0.008` (`9.03e-01`) | `7.50 -> 8.60` | `1.30e-01` |

**TCGA stage summary:** `FGA` median ratio exceeds `1.0` in `6/6` primary cohorts (`2/6` at `p < 0.05`: `COADREAD`, `KIRC`), arm-level `ANEUPLOIDY_SCORE` rises significantly (`p < 0.05`) in **`4/6`** cohorts (`COADREAD`, `KIRC`, `BLCA`, `BRCA`), whereas `TMB` rises in **`0/6`** cohorts (and drops significantly in `COADREAD`, independently replicating the MSK-MET MSI-H colorectal finding).

## Search record
All empirical statistics were fetched live on `2026-12-02` via `fetch_d15_within_stratum_f6.py` (`45.67s` runtime, Python 3.12, `numpy 2.5.5`, `scipy 1.18.1`) against public cBioPortal REST API endpoints:
1. Probed clinical attributes for `msk_met_2021` (`52` attributes) and discovered that `TCGA PanCancer Atlas 2018` is hosted as `32` per-cancer studies totaling `10,967` samples rather than a single combined study ID (`tcga_pan_can_atlas_2018` returned HTTP 404).
2. Queried `msk_met_2021` sample-level clinical attributes (`SAMPLE_TYPE`, `CANCER_TYPE`, `FRACTION_GENOME_ALTERED`, `TMB_NONSYNONYMOUS`, `MSI_SCORE`, `MSI_TYPE`, `METASTATIC_SITE`, `ORGAN_SYSTEM`) with pagination (`pageSize=10000`) and verified exact `25,775`-sample parity against `d9_mskmet_civic_otmcp.json`.
3. Queried `msk_met_2021_mutations` (`sampleListId=msk_met_2021_sequenced`, `53,055` mutation records) across the exact `18` D9 genes (verifying `18/18` exact primary/metastasis count parity) plus `6` additional solid-tumor drivers (`PTEN`, `RB1`, `CDKN2A`, `EGFR`, `BRAF`, `ATM`).
4. Queried `6` TCGA PanCancer Atlas 2018 studies (`luad`, `lusc`, `coadread`, `brca`, `kirc`, `blca`) for patient-level `AJCC_PATHOLOGIC_TUMOR_STAGE` and sample-level `SAMPLE_TYPE`, `FRACTION_GENOME_ALTERED`, `ANEUPLOIDY_SCORE`, and `TMB_NONSYNONYMOUS`.
5. Verified all `4` payload files in `d15_payload/pr_files/` directly against `sim/ext_pr_check.check()` (`0` failures, `FORM OK`).

## Opposite findings
Honest negative results, empirical exceptions, and boundary conditions discovered on live data:
1. **`FGA` does NOT rise significantly in `3/10` top cancer types:** `Ovarian Cancer` (`1.037x`, `p = 0.724`) already exhibits ceiling-high primary `FGA` (`0.3497` median, mostly high-grade serous), `Bladder Cancer` shows a non-significant shift (`1.185x`, `p = 0.513`, `bFGA = +0.0648`, `p = 0.36`), and `Hepatobiliary Cancer` trends *lower* in metastases (`0.709x`, `r_rb = -0.074`, `p = 0.0809`, `bFGA = -0.0220`, `p = 0.77`, likely reflecting histological mixing of hepatocellular carcinoma and cholangiocarcinoma/gallbladder subtypes). Thus `F6_WithinStratum` is strongly supported pan-solid (`7/10` strata, `z = +30.27`), NOT universally monotonic across every histology.
2. **`TMB` rises strongly — and exceeds `FGA` effect size — in specific cancer types:** In **Melanoma** (`TMB` `2.647x`, `r_rb = +0.270`, `p = 6.36e-13` vs `FGA` `1.261x`, `r_rb = +0.115`, `p = 2.29e-03`) and **Breast Cancer** (`TMB` `1.509x`, `r_rb = +0.280`, `p = 5.42e-34`, `bLogTMB = +0.4506` vs `FGA` `1.447x`, `r_rb = +0.200`, `bFGA = +0.3251`), mutational burden rises MORE strongly in metastases than `FGA` (reflecting UV-high cutaneous vs mucosal/uveal melanoma subtype composition and APOBEC/therapy-associated mutagenesis in metastatic breast cancer). Furthermore, once `TMB` is `log1p`-transformed to dampen MSI-H outliers, stratified `beta_log1p_TMB` becomes positive (`+0.1007`, `p = 1.55e-10`), though still `4.19x` smaller than `beta_FGA` (`+0.4220`).
3. **`KRAS` (`OR_MH = 0.8858`) and `PIK3CA` (`OR_MH = 0.8612`) remain modestly `< 1.0` even after cancer-type stratification:** Unlike `APC` (complete reversal `0.8714 -> 1.2334`) and `ARID1A` (full collapse to null `0.7685 -> 0.9386`), stratification only *partially* attenuates `KRAS` and `PIK3CA` depletion. Residual `< 1.0` ORs persist inside broad `CANCER_TYPE` strata (e.g., `PIK3CA` in CRC `0.64` and Endometrial `0.68`, linked to MSI-H/endometrioid subtype biology; `KRAS` in NSCLC `0.80` and Pancreatic `0.77`, potentially reflecting subtype/resectability selection). Broad `CANCER_TYPE` stratification alone does not remove within-organ histological subtype confounding (`CANCER_TYPE_DETAILED` / `SUBTYPE` stratification is required for finer dissection).
4. **Pooling distortion on `beta_FGA` in real `MSK-MET 2021` is small and positive (`+2.33%` all 27 / `+6.10%` top 10), NOT `-23.16%` negative as in `D13`'s synthetic stress-test:** In real `msk_met_2021`, high-FGA cancer types (e.g. Ovarian `62.6%` Met, Melanoma `70.8%` Met) have higher metastatic fractions, slightly *inflating* pooled `beta_FGA` (`+0.4389` vs `+0.4289`), whereas the dramatic Simpson distortion hits individual driver ORs (`APC` `1.415x` sign reversal, `BRAF` `0.714x` spurious inflation, `ARID1A` `1.221x`, `TP53` `1.127x`) and pan-cancer pooled `beta_TMB` (flips from spurious `+0.0320`, `p = 0.018` pooled to null `-0.0082`, `p = 0.601` stratified).
5. **Mantel-Haenszel common `OR_MH` alone still hides lineage-specific therapy-selected metastasis (`AR`):** `AR` looks completely null under both pooled (`1.0683`) and stratified MH (`1.1005`, `p = 0.25`) summaries, yet **Prostate Cancer** shows an `8.62x` metastatic enrichment (`p = 4.3e-19`) cancelled out by CRC MSI-H depletion (`OR = 0.50`, `p = 6.9e-04`). Breslow-Day-Tarone heterogeneity (`p = 9.17e-14`) is strictly necessary alongside `OR_MH`.
6. **TCGA primary Stage III/IV vs I/II `FGA` shifts are substantially smaller than MSK-MET Primary vs Metastasis shifts:** Inside TCGA primary tumors alone, `FGA` reaches `p < 0.05` in only `2/6` studies (`COADREAD`, `KIRC`; non-significant in `LUAD`, `LUSC`, `BRCA`, `BLCA`), whereas arm-level `ANEUPLOIDY_SCORE` reaches `p < 0.05` in `4/6` studies (`COADREAD`, `KIRC`, `BLCA`, `BRCA`). This suggests CIN rises modestly across local primary TNM stage and jumps sharply upon overt distant metastatic colonization (or selection of chromosomally unstable metastatic clones).

## Exploratory
- **Discrepancy noted in candidate gene lists:** `d9_mskmet_civic_otmcp.json` queried `18` genes (`TP53`, `KRAS`, `APC`, `PIK3CA`, `ARID1A`, `NOTCH1`, `FAT1`, `SETD2`, `EZH2`, `DNMT3A`, `TET2`, `ASXL1`, `IDH1`, `IDH2`, `BRCA1`, `BRCA2`, `ESR1`, `AR`); all `18` were kept as the primary parity-verified set in `ext_d15_f6_simpson_genes.psv`, while `6` additional solid-tumor drivers (`PTEN`, `RB1`, `CDKN2A`, `EGFR`, `BRAF`, `ATM`) were queried in the same live call and archived under `extended_6_solid_drivers` in the JSON (uncovering the striking `BRAF` `1.4060 -> 1.0039` Simpson inflation).
- **Suggested next L1/L2 analyses (pre-registration ideas only):** (a) Stratify `msk_met_2021` by `SUBTYPE` / `CANCER_TYPE_DETAILED` and `MSI_TYPE == "Stable"` (MSS-only) to separate MSI-H immunoediting from MSS CIN-driven metastasis in CRC, Endometrial, Ovarian, and Hepatobiliary cancers; (b) test metastatic-site tropism (`METASTATIC_SITE` — brain, bone, liver, lung) within `F6_WithinStratum` using the already-populated `10,143` site annotations.
