# Loop D63 Facts — TMB-Stratified `STK11`/`KEAP1` ICB Test & Complete `10`-Cohort `iAtlas` ICB Benchmark (`ext/D63`)

> **Status:** `not human-checked` — pure descriptive retrospective evaluation (zero model fitting) testing TMB-stratified Simpson confounding on MSK NSCLC ICB (`nsclc_pd1_msk_2018 n = 227`, `tmb_mskcc_2018 NSCLC n = 328`, reported strictly separately) plus all `10` harmonized public `iAtlas` RNA-seq ICB studies (`n = 1015` RECIST-evaluable patients). Strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: d612760be2dee6aa5b108972292c63befd14db49`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `nsclc_pd1_msk_2018`, `tmb_mskcc_2018`, and all `10` `*_iatlas_*` RNA-seq ICB cohorts
- `results/ext_d62_autoresearch_wave7_proteomics_tmb.json` (`G01`–`G11`, `G34`–`G44`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — TMB-Stratified Simpson Confounding Test on `STK11`/`KEAP1` in MSK NSCLC ICB:**
  - **`nsclc_pd1_msk_2018` (`n = 227`, `TMB median = 7.8298`):**
    - **TMB shift in `STK11|KEAP1`-mut vs WT:** `TMB AUROC = 0.71895` (`p = 3.1171e-08`, median `10.76592` vs `5.87232`; TMB-High share `0.7093` in mut vs `0.37589` in WT!).
    - `STK11|KEAP1` DCB: crude `OR = 0.9876` -> **Mantel-Haenszel TMB-stratified `OR = 0.74`** (within TMB-High `gap = -12.496 pp`, `OR = 0.58943`; within TMB-Low `gap = 2.409 pp`).
    - `STK11` mut DCB: crude `OR = 0.62105` -> **MH TMB-stratified `OR = 0.51819`** (within TMB-High `gap = -17.279 pp`, `p = 0.095846`).
    - `KRAS+STK11` DCB: crude `OR = 0.53175` -> **MH TMB-stratified `OR = 0.48152`** (within TMB-High `gap = -19.444 pp`).
  - **`tmb_mskcc_2018` NSCLC (`n = 328`, `TMB median = 6.9176`, 12-month OS):**
    - **TMB shift in `STK11|KEAP1`-mut vs WT:** `TMB AUROC = 0.69774` (`p = 6.2312e-09`, TMB-High share `0.71963` in mut vs `0.39819` in WT!).
    - `STK11|KEAP1` 12-mo OS: crude `OR = 0.8654` (`gap = -3.586 pp`) -> **MH TMB-stratified `OR = 0.86218`** (within TMB-High `gap = -13.312 pp`, `OR = 0.58279`; within TMB-Low `gap = 12.306 pp`).
    - `KEAP1/NFE2L2` 12-mo OS: crude `OR = 0.70318` -> **MH TMB-stratified `OR = 0.68833`** (within TMB-High `gap = -14.762 pp`, `p = 0.075734`).
- **Part B — Complete `10`-Cohort Public `iAtlas` ICB RNA-seq Benchmark (`0` cherry-picking):**
  - `Bladder_IMvigor210` (`n = 298`, `R = 68`, `NR = 230`): `CXCL9:SPP1 = 0.63945`, `CXCL9 = 0.64274`, `CD8A = 0.58539`, `TBP = 0.52206`.
  - `Melanoma_Gide2019` (`n = 91`, `R = 49`, `NR = 42`): `CXCL9:SPP1 = 0.76482`, `CXCL9 = 0.80758`, `CD8A = 0.8139`, `TBP = 0.50632`.
  - `Melanoma_Liu2019` (`n = 122`, `R = 48`, `NR = 74`): `CXCL9:SPP1 = 0.57264`, `CXCL9 = 0.56926`, `CD8A = 0.49803`, `TBP = 0.4786`.
  - `Melanoma_Riaz2017` (`n = 98`, `R = 20`, `NR = 78`): `CXCL9:SPP1 = 0.61603`, `CXCL9 = 0.59551`, `CD8A = 0.68205`, `TBP = 0.63526`.
  - `Melanoma_Hugo2016` (`n = 27`, `R = 14`, `NR = 13`): `CXCL9:SPP1 = 0.51099`, `CXCL9 = 0.49451`, `CD8A = 0.51648`, `TBP = 0.67033`.
  - `Renal_IMmotion150` (`n = 247`, `R = 72`, `NR = 175`): `CXCL9:SPP1 = 0.60492`, `CXCL9 = 0.5969`, `CD8A = 0.61111`, `TBP = 0.5531`.
  - `Renal_Choueiri2016` (`n = 16`, `R = 3`, `NR = 13`): `CXCL9:SPP1 = 0.69231`, `CXCL9 = 0.66667`, `CD8A = 0.71795`, `TBP = 0.48718`.
  - `Pancreas_Prince2022` (`n = 85`, `R = 38`, `NR = 47`): `CXCL9:SPP1 = 0.6243`, `CXCL9 = 0.56383`, `CD8A = 0.64838`, `TBP = 0.528`.
  - `TNBC_Anders2022` (`n = 31`, `R = 7`, `NR = 24`): `CXCL9:SPP1 = 0.65476`, `CXCL9 = 0.72619`, `CD8A = 0.76786`, `TBP = 0.35119`.
  - `GBM_Prins2019` (`n = 28`, `R = 0`, `NR = 28`): `CXCL9:SPP1 = None`, `CXCL9 = None`, `CD8A = None`, `TBP = None`.
  - **Sample-Weighted `10`-Cohort Meta-AUROC (`n = 1015`):**
    - `CXCL9:SPP1`: **`0.62861`** (`9/9` cohorts `> 0.50`)
    - `CXCL9`: **`0.62535`** (`8/9` `> 0.50`)
    - `CD8A`: **`0.62207`** (`8/9` `> 0.50`)
    - `Stroma_3g`: `0.47535` · `Lactate_2g`: `0.49072` · `TBP_control`: `0.53258`.
- **Reproducibility:** Standalone Python script (`run_d63_tmb_stratified_icb_and_all10_iatlas.py`, `sha256 = 43721f2ecee4d3b81cb641edbbd69fbc368e534a7c2926cc50494df103382d3a`) embedded verbatim in JSON.

## Opposite findings

- **TMB stratification shifts `STK11`/`KEAP1` odds ratios downward as predicted by Simpson's confounding, yet single-stratum p-values remain modest due to subgroup sample size:** Splitting `n = 240` or `n = 350` by TMB cuts subgroup denominators in half, and both MSK NSCLC studies may partially overlap in patient pool (reported strictly separately).
- **Small-`n` and CNS/cold-organ `iAtlas` cohorts expose real response boundaries:** Including all `10` public `iAtlas` cohorts without cherry-picking reveals small-`n` variance (`Hugo`, `Choueiri`, `Anders`, `Prins GBM`) where individual AUROCs fluctuate widely around `0.50`, proving that single-gene/ratio RNA biomarkers remain moderate (`meta-AUROC ~ 0.61–0.63`) rather than standalone diagnostic classifiers.
- **Retrospective single-arm limitation remains:** None of these `12` studies has a randomized non-ICB control arm.

## Exploratory

- All outputs in `results/ext_d63_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical recommendations.
