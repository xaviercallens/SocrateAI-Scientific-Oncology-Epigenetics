# Loop D47 Facts — Live TCGA Ferroptosis Shield (`KEAP1/NFE2L2`) & `9p21 CDKN2A-MTAP` Co-Deletion (`ext/D47`)

> **Status:** `not human-checked` — pure descriptive retrieval across `8` real human TCGA cohorts with zero model fitting on retrieved data. Strictly research-only observational genomics; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`) PanCanAtlas 2018 studies: `luad`, `lusc`, `kirc`, `gbm`, `paad`, `skcm`, `blca`
- `results/ext_d46_autoresearch_wave3_disruptive.json` (Wave-3 screening candidates `X01`, `X02`, `X12`, `X13`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Frontier D1 — Ferroptosis `KEAP1/NFE2L2` → `SLC7A11/NQO1/GCLC` Shield (`LUAD` + `LUSC`) & `KIRC` Lipid Axis:**
  - `Lung_LUAD` (`n = 510`, `KEAP1/NFE2L2` mut `n = 107`): 3-gene shield median `12.41152` vs `9.5428` (`delta = 2.86872`, `AUROC = 0.90353`, `p = 9.713e-38`; `SLC7A11 AUROC = 0.85831`, `NQO1 AUROC = 0.8933`, vs `TBP` control `0.5043`).
  - `Lung_LUSC` (`n = 484`, `KEAP1/NFE2L2` mut `n = 117`): 3-gene shield median `12.81682` vs `9.85954` (`delta = 2.95728`, `AUROC = 0.89555`, `p = 4.9673e-38`, vs `TBP` control `0.46259`).
  - `KIRC` (`n = 510`) vs `LUAD` (`n = 510`): `ACSL4 AUROC = 0.45226` (`p = 0.0083103`), `GPX4 AUROC = 0.51839` (`p = 0.30933`).
- **Frontier D2 — `9p21 CDKN2A-MTAP` Homozygous Co-Deletion & Immune Coldness across `5` organs (`n = 1602`):**
  - `GBM` (`n = 148`): `MTAP` homdel prevalence `0.3851`, co-deletion given `CDKN2A` homdel `0.7273`, `MTAP` mRNA collapse `AUROC = 0.92173`, immune-cold `AUROC = 0.50376` (`p = 0.94032`).
  - `Pancreas` (`n = 176`): prevalence `0.2102`, co-del `0.7551`, `MTAP` collapse `AUROC = 0.91853`, immune-cold `AUROC = 0.57282` (`p = 0.1745`).
  - `Melanoma` (`n = 367`): prevalence `0.1962`, co-del `0.6161`, `MTAP` collapse `AUROC = 0.92891`, immune-cold `AUROC = 0.54068` (`p = 0.28465`).
  - `Bladder` (`n = 404`): prevalence `0.2624`, co-del `0.8217`, `MTAP` collapse `AUROC = 0.96989`, immune-cold `AUROC = 0.54774` (`p = 0.14428`).
  - `Lung` (`n = 507`): prevalence `0.1223`, co-del `0.7209`, `MTAP` collapse `AUROC = 0.9569`, immune-cold `AUROC = 0.5153` (`p = 0.69653`).
- **Reproducibility:** Complete standalone Python script (`run_d47_real_tcga_ferroptosis_9p21_mtap.py`, `sha256 = 281c02b8a7ea0c27a5e2fdaa3ec1d257101f8082ecbed357339656bea5dcc95d`) embedded verbatim in JSON.

## Opposite findings

- **Focal `9p21 CDKN2A/MTAP` homozygous deletion alone does NOT produce statistically significant bulk immune coldness across any of the `5` organs:** Although `MTAP` co-deletion (`0.616` to `0.822` given `CDKN2A` homdel) and `MTAP` mRNA collapse (`AUROC = 0.9185` to `0.9699`) are universal across all `5` organs, the 3-gene immune-coldness `AUROC` (`CXCL9/CD8A/IFNG`) is weak and non-significant (`0.5038` to `0.5728`, all `p >= 0.14`), consistent with immune coldness requiring broader `9p21.3` Type-I IFN-cluster arm deletion rather than focal `MTAP` loss alone.
- **No bulk `ACSL4`/`GPX4` mRNA elevation in `KIRC` vs `LUAD`:** `KIRC` vs `LUAD` `ACSL4` `AUROC = 0.4523` and `GPX4` `AUROC = 0.5184`, showing that renal ferroptosis sensitivity is not captured by raw bulk `ACSL4`/`GPX4` transcript abundance alone.
- **Bulk mRNA does not measure intracellular lipid peroxidation or MTA concentration:** Transcriptional elevation of `SLC7A11/NQO1/GCLC` or collapse of `MTAP` mRNA is a genomic/transcriptomic biomarker observation, not a pharmacological assay or therapeutic recommendation.

## Exploratory

- All outputs in `results/ext_d47_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.
