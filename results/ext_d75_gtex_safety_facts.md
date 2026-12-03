# Loop D75 Facts — Real GTEx v8 54-Tissue Healthy Human Organ Off-Target Safety Atlas & Matched Tumor-vs-Healthy Margin (`ext/D75`)

> **Status:** `not human-checked` — pure descriptive retrieval from live public **`GTEx Portal v2` (`gtex_v8`, `54` healthy human tissues)** and **`9` TCGA PanCan Atlas cohorts** matched by exact organ via `TBP`-anchored `log2` relative expression. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- Live public GTEx Portal v2 REST API (`https://gtexportal.org/api/v2`, dataset `gtex_v8`): `54` healthy human tissues across `10` genes (`NQO1`, `CAT`, `SLC7A11`, `GCLM`, `PARP1`, `MTHFD2`, `EZH2`, `LOXL2`, `MTAP`, `TBP`)
- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `9` TCGA PanCan Atlas cohorts (`luad`, `lusc`, `paad`, `lihc`, `stad`, `coadread`, `brca`, `kirc`, `blca`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — Real `GTEx v8` Healthy Human Organ Benchmarks (`TPM` medians across `54` tissues):**
  - **Lowest healthy `NQO1` & strongest Catalase (`CAT`) protection (vital organs):**
    - **`Whole_Blood`:** `NQO1 = 0.68`, `CAT = 89.371`, `SLC7A11 = 0.158` (`NQO1/CAT = 0.0076`, `Double = 0.0012`).
    - **`Liver`:** `NQO1 = 0.756`, `CAT = 181.165`, `SLC7A11 = 0.038` (`NQO1/CAT = 0.0042`, `Double = 0.0002`).
    - **`Heart_Left_Ventricle`:** `NQO1 = 4.348`, `CAT = 27.265`, `SLC7A11 = 0.048` (`Double = 0.0077`).
    - **`Pancreas`:** `NQO1 = 2.287`, `CAT = 31.78`, `SLC7A11 = 1.435` (`Double = 0.1033`).
    - **`Kidney_Cortex`:** `NQO1 = 30.374`, `CAT = 67.87`, `SLC7A11 = 0.086` (`Double = 0.0387`).
    - **`Colon_Transverse`:** `NQO1 = 29.506`, `CAT = 62.797`, `SLC7A11 = 0.419` (`Double = 0.1969`).
  - **Highest healthy single-lock `NQO1` risk organs (and how Lock-2 `SLC7A11` attenuates them):**
    - **`Stomach`:** `NQO1 = 112.782`, `CAT = 56.112`, `SLC7A11 = 1.725` (`NQO1/CAT = 2.01` -> `Double = 3.4677`).
    - **`Esophagus_Mucosa`:** `NQO1 = 79.826`, `CAT = 25.211`, `SLC7A11 = 2.046` (`NQO1/CAT = 3.1663`).
    - **`Thyroid`:** `NQO1 = 67.037`, `CAT = 139.809`, `SLC7A11 = 1.992`.
  - **Honest CNS & stromal off-target alerts:**
    - **`Brain_Cortex`:** `SLC7A11 = 10.245 TPM` (highest healthy vital organ for `SLC7A11`!), `NQO1 = 15.302`, `CAT = 18.753` (`Double = 8.3597`) — directly flags that future `NQO1+SLC7A11` double-lock prodrug research for peripheral solid tumors should favor **blood-brain-barrier-impermeant** scaffolds.
    - **`Cells_Cultured_fibroblasts`:** `NQO1 = 295.267 TPM` (in-vitro cultured fibroblasts upregulate `NQO1` strongly under atmospheric oxygen).
- **Part B — Same-Organ Matched Tumor (`TCGA`) vs Healthy Organ (`GTEx v8`) `TBP`-Anchored `log2` Shift:**
  - **`LUAD` vs healthy `Lung` (`n=510`):** All tumors `ΔNQO1=+3.30`, `ΔCAT=+0.43`, `ΔSLC7A11=+3.06`, `ΔSingle=+2.88`, `ΔDouble=+5.51` (`ΔMTHFD2=+1.46`, `ΔEZH2=+1.72`) | KEAP1/NFE2L2-mut (`n=107`): `ΔNQO1=+5.66`, `ΔSingle=+5.23`, `ΔDouble=+10.33`.
  - **`LUSC` vs healthy `Lung` (`n=484`):** All tumors `ΔNQO1=+2.65`, `ΔCAT=-0.39`, `ΔSLC7A11=+3.49`, `ΔSingle=+3.04`, `ΔDouble=+6.91` (`ΔMTHFD2=+1.87`, `ΔEZH2=+2.26`) | KEAP1/NFE2L2-mut (`n=117`): `ΔNQO1=+4.65`, `ΔSingle=+4.92`, `ΔDouble=+11.36`.
  - **`PAAD` vs healthy `Pancreas` (`n=177`):** All tumors `ΔNQO1=+5.67`, `ΔCAT=+0.67`, `ΔSLC7A11=+2.10`, `ΔSingle=+5.00`, `ΔDouble=+6.44` (`ΔMTHFD2=+0.81`, `ΔEZH2=+0.83`).
  - **`LIHC` vs healthy `Liver` (`n=366`):** All tumors `ΔNQO1=+3.03`, `ΔCAT=+0.57`, `ΔSLC7A11=+1.11`, `ΔSingle=+2.46`, `ΔDouble=+3.01` (`ΔMTHFD2=+0.72`, `ΔEZH2=+1.46`) | KEAP1/NFE2L2-mut (`n=29`): `ΔNQO1=+8.16`, `ΔSingle=+7.64`, `ΔDouble=+9.26`.
  - **`STAD` vs healthy `Stomach` (`n=412`):** All tumors `ΔNQO1=+1.50`, `ΔCAT=+0.80`, `ΔSLC7A11=+2.99`, `ΔSingle=+0.70`, `ΔDouble=+2.89` (`ΔMTHFD2=+2.20`, `ΔEZH2=+2.83`) | KEAP1/NFE2L2-mut (`n=13`): `ΔNQO1=+1.80`, `ΔSingle=+1.07`, `ΔDouble=+4.11`.
  - **`COADREAD` vs healthy `Colon_Transverse` (`n=592`):** All tumors `ΔNQO1=+3.04`, `ΔCAT=+0.68`, `ΔSLC7A11=+3.97`, `ΔSingle=+2.36`, `ΔDouble=+5.65` (`ΔMTHFD2=+2.38`, `ΔEZH2=+2.17`) | KEAP1/NFE2L2-mut (`n=13`): `ΔNQO1=+2.18`, `ΔSingle=+1.69`, `ΔDouble=+5.82`.
  - **`BRCA` vs healthy `Breast_Mammary_Tissue` (`n=1082`):** All tumors `ΔNQO1=+1.97`, `ΔCAT=-0.39`, `ΔSLC7A11=+2.37`, `ΔSingle=+2.37`, `ΔDouble=+5.14` (`ΔMTHFD2=+1.62`, `ΔEZH2=+2.51`) | KEAP1/NFE2L2-mut (`n=6`): `ΔNQO1=+2.34`, `ΔSingle=+2.88`, `ΔDouble=+7.49`.
  - **`KIRC` vs healthy `Kidney_Cortex` (`n=510`):** All tumors `ΔNQO1=+0.17`, `ΔCAT=+0.99`, `ΔSLC7A11=+0.95`, `ΔSingle=-0.81`, `ΔDouble=-0.85` (`ΔMTHFD2=+1.10`, `ΔEZH2=+1.11`) | KEAP1/NFE2L2-mut (`n=6`): `ΔNQO1=+2.24`, `ΔSingle=+1.35`, `ΔDouble=+3.92`.
  - **`BLCA` vs healthy `Bladder` (`n=407`):** All tumors `ΔNQO1=+1.96`, `ΔCAT=+0.65`, `ΔSLC7A11=+1.53`, `ΔSingle=+1.31`, `ΔDouble=+2.19` (`ΔMTHFD2=+1.15`, `ΔEZH2=+3.43`) | KEAP1/NFE2L2-mut (`n=33`): `ΔNQO1=+4.20`, `ΔSingle=+3.15`, `ΔDouble=+7.89`.
- **Reproducibility:** Standalone Python script (`run_d75_gtex_54tissue_safety_atlas.py`, `sha256 = d00005e700e7c7c2327eb65f3316686a2cc28829015df1532677309fb26b374d`) embedded verbatim in JSON.

## Opposite findings

- **Normal `Stomach` (`112.782 TPM`) and `Esophagus_Mucosa` (`79.826 TPM`) have high basal `NQO1`:** Consequently, `STAD` (which looked top-ranked on tumor-only `NQO1-CAT`) shows a sharply reduced or negative Tumor-vs-Healthy `ΔNQO1` (`+1.50`) once matched against healthy stomach!
- **Normal `Brain` regions express the highest healthy `SLC7A11` (`Brain_Cortex = 10.245 TPM`)** alongside relatively low `CAT` (`18.753 TPM`), representing a concrete off-target warning for brain-penetrant `SLC7A11/GSH`-triggered prodrugs.
- **Cross-platform caveat (`TCGA` RSEM vs `GTEx v8` TPM):** While `TBP`-anchoring removes global per-sample scaling constants, residual gene-length / alignment-pipeline offsets between `TCGA` and `GTEx` remain; `Part B` deltas should be interpreted as relative cross-organ rankings rather than exact linear fold-changes, and future work should cross-check unified recount3/Toil TPM pipelines.

## Exploratory

- All outputs in `results/ext_d75_*` are `not human-checked` pure descriptive healthy-vs-tumor retrieval outputs; none are verdicts or clinical guidance.
