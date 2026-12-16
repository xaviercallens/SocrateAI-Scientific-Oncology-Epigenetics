# Loop 10 Pre-Registration: Full Clinical & Driver-Mutation Adjustment, Pooled Multi-Cohort Statistical Power in pMMR/MSS Colorectal Cancer, and Pan-Cancer Extension Across Lung (`LUAD`), Breast (`BRCA`), and Melanoma (`SKCM`) (2026-12-16)

*Written 2026-12-16 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Motivation (Direction 4 — Richer Clinical/Mutation Context, Pooled Power, & Pan-Cancer Generalization)
Loop 6 evaluated `CYT_8`, `WNT_9`, and `STROMA_6` inside individual pMMR/MSS colorectal cancer cohorts (`GSE39582`, `TCGA-COADREAD`, `Sidra-LUMC AC-ICAM`) adjusting only for AJCC Stage and `STROMA_6`. Two major limitations remained:
1. **Single-cohort statistical power & missing clinical/genomic context (Part A)**: `CYT_8` showed a consistent modest protective direction in **all 3 cohorts** (`HR = 0.877`, `0.847`, `0.800` after `Stage + STROMA_6`), yet each individual cohort (`90–157` events) lacked power to clear simultaneous permutation and matched-panel bars, and Loop 6 did not adjust for **age, sex, tumor sidedness, adjuvant chemotherapy, or somatic driver mutations (`KRAS`, `BRAF`, `TP53`)**. Here we pool all 3 independent pMMR/MSS CRC cohorts (`n ~ 1,135`, `~365` events) via inverse-variance fixed- and DerSimonian-Laird random-effects meta-analysis plus exact stratified multi-cohort Rao Score dual-nulls (`2,000` permutations and `2,000` shared cross-cohort expression-matched panels) under **FULL clinical + driver-mutation adjustment**.
2. **Pan-cancer generalization beyond CRC (Part B)**: Do the surviving AureliaDB/OncoGraph immune (`CYT_8`, `LICENSE_4`) and CAF/stromal (`STROMA_6`) programs generalize across **Lung Adenocarcinoma (`TCGA-LUAD`)**, **Breast Carcinoma (`TCGA-BRCA`)**, and **Cutaneous Melanoma (`TCGA-SKCM`)** (`> 1,950` primary tumors, `> 520` OS events and `> 620` PFS events) after full clinical, subtype, and somatic driver-mutation (`KRAS`, `EGFR`, `BRAF`, `TP53`, `PAM50`) adjustment?

### Fixed Gene Programs (Zero Post-Hoc Selection)
- **`CYT_8`**: `CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG` (Loops 2, 4, 5, 6, 7, 8, 9)
- **`LICENSE_4`**: `CD4, CD40, CD40LG, HLA-DRA` (Loops 4, 8, 9)
- **`STROMA_6`**: `POSTN, FAP, COL1A1, COL3A1, FN1, VIM` (Loops 3, 6, 7, 8, 9)

## Six Independent Human Cohorts Across 4 Organ Sites (`> 3,100` Patients, Pinned by SHA-256)
### Part A — pMMR/MSS Colorectal Cancer (`3` Cohorts, `2` Platforms, Exact Loop 6 Population Filters)
1. **`GSE39582` (France CIT Microarray `GPL570`, Marisa *et al.* 2013)**: `GSE39582_series_matrix.txt.gz` (`5b88fa71...`), `GPL570.annot.gz` (`843b5a7d...`). Exact Loop 6 Stage I–IV pMMR filter (`n = 431`, `157` RFS events; `OS` descriptive). Full covariates: `Stage` + `Age (z)` + `Sex` + `Proximal sidedness` + `Adjuvant Chemo` + `KRAS_mut` + `BRAF_mut` + `TP53_mut` (with binary missingness indicators where clinical/mutation assay is `NA`, preserving full sample size; strict complete-case mutation sensitivity reported alongside).
2. **`TCGA-COADREAD` (US PanCan Atlas Bulk RNA-seq)**: `coadread_tcga_pan_can_atlas_2018.tar.gz` (`c91015fa...`). Exact Loop 6 Stage I–IV MSS filter (`n = 438`, `118` PFS events; `OS` descriptive; `20,531` RNA rows, `0` bad rows, `19/19` targets). Full covariates: `Stage` + `Age (z)` + `Sex` + `Rectal site (READ)` + non-silent somatic `KRAS_mut`, `BRAF_mut`, `TP53_mut` from `data_mutations.txt` + `maf_missing` indicator.
3. **`Sidra-LUMC AC-ICAM` (Netherlands/Qatar Bulk RNA-seq, Roelands *et al.* 2023)**: `coad_silu_2022.tar.gz` (`a397c3ed...`). Exact Loop 6 Stage I–IV non-CMS1 & `TMB < 10` filter (`n = 266`, `90` PFS events; `OS` descriptive; `18,355` RNA rows, `0` bad rows, `19/19` targets). Full covariates: `Stage` + `Age (z)` + `Sex` + `Proximal sidedness` + `Adjuvant Chemo` + non-silent somatic `KRAS_mut`, `BRAF_mut`, `TP53_mut` from `data_mutations.txt` + `maf_missing` indicator.

### Part B — Pan-Cancer Extension (`3` Independent TCGA PanCan Atlas Cohorts, `20,518` Zero-NA Genes, `0` Bad Rows, `19/19` Targets)
4. **`TCGA-LUAD` (Lung Adenocarcinoma)**: `luad_tcga_pan_can_atlas_2018.tar.gz` (`ec093d03dafae6f0832543f7e765cff1e4d7d9fc4f9241e16403e67530924f80`). `510` unique patients with RNA-seq (`508` Stage, `491` Age, `510` Sex, `506` MAF: `KRAS=154`, `EGFR=66`, `TP53=263`; `185` OS / `206` PFS events). Full covariates: `Stage + Age (z) + Sex + KRAS_mut + EGFR_mut + TP53_mut` (+ `maf_missing`).
5. **`TCGA-BRCA` (Breast Carcinoma)**: `brca_tcga_pan_can_atlas_2018.tar.gz` (`c8c34d25ebe853745592747f2b9c4906fdca7c06445fb6cc33a6d9514ab20a38`). `1,082` unique patients with RNA-seq (`1,077` Stage, `1,082` Age, `981` PAM50 subtype, `1,007` MAF: `TP53=347`; `151` OS / `145` PFS events). Full covariates: `Stage + Age (z) + PAM50 (Basal, Her2, LumB, Normal, NA vs LumA) + TP53_mut` (+ `maf_missing`). *(Descriptive PAM50 Basal/TNBC, HER2+, LumA, LumB subtype breakdown reported!)*
6. **`TCGA-SKCM` (Cutaneous Melanoma)**: `skcm_tcga_pan_can_atlas_2018.tar.gz` (`e89443365d236275411001650ef3868892cf6f19aaa4525d8fbf4b30a8758531`). `443` RNA samples deduplicated cleanly to `441` unique patients (`2` duplicate patients `TCGA-ER-A19T`, `TCGA-ER-A2NF` caught by `IM-07`, keeping primary `-01` or first sample; `404` Stage, `433` Age, `441` Sex, `437` MAF: `BRAF=232`, `TP53=72`; `212` OS / `303` PFS events). Full covariates: `Stage + Age (z) + Sex + BRAF_mut + TP53_mut` (+ `maf_missing`).

## What Was Looked At Before This Lock (`IM-07`)
Only tarball SHA-256 digests, file headers, row/column dimensions, `0`-NA gene universe counts (`20,518`), duplicate patient IDs (`SKCM` 2 dups), target presence (`19/19`), and non-NA covariate/event counts. **Zero survival hazard ratios, pooled meta-analysis estimates, or pan-cancer Cox models were computed or inspected before this commit.**

## Pre-Registered Hypotheses (`C1`–`C4`) & Exact Stratified Dual-Null Decision Rules
All tests use `seed = 20261216`, `B_perm = B_panel = 2,000` (`p_floor = 0.000500`), exact Breslow multivariable Cox PH regression, inverse-variance Fixed-Effect (`HR_FE`) + DerSimonian-Laird Random-Effects (`HR_RE`, $Q$, $I^2$) meta-analysis, and exact stratified multi-cohort Rao Score test (`Z_pooled = sum(U_k) / sqrt(sum(V_k))`) against `2,000` within-cohort within-stage permutations (`p_perm`) AND `2,000` **shared cross-cohort expression-matched random panels** (`p_panel`, drawn identically across pooled cohorts from their shared gene universe, `200` nearest non-target genes per target):

- **`C1` (Pooled Full-Clinical/Mutation-Adjusted `CYT_8` RFS/PFS Protection in pMMR/MSS CRC, `3` cohorts)**:
  - Model per cohort: `Surv(RFS/PFS) ~ z(CYT_8) + Full_Clinical_Mut_Covs + z(STROMA_6)`.
  - Overall `CONFIRMED` if pooled `HR_FE <= 0.90` AND `HR_RE <= 0.92` AND stratified `p_perm < 0.05` AND `2,000` shared matched-panel `p_panel < 0.05` AND all `3/3` cohorts have `HR < 1.0`; `REFUTED` if `HR_FE >= 1.0`; else `NOT CONFIRMED`.
  - *(Descriptive comparisons: pooled `OS`, Stage-only vs Stage+Stroma vs Full-Clinical+Mut vs strict complete-case mutation sensitivity.)*
- **`C2` (Pooled Full-Clinical/Mutation-Adjusted `LICENSE_4` & `STROMA_6` RFS/PFS in pMMR/MSS CRC, `3` cohorts)**:
  - **`C2a` (`LICENSE_4` protective adj Full_Clinical_Mut + `STROMA_6`)**: `CONFIRMED` if pooled `HR_FE <= 0.90` AND `HR_RE <= 0.92` AND `p_perm < 0.05` AND `p_panel < 0.05` AND `3/3` `HR < 1.0`; `REFUTED` if `HR_FE >= 1.0`; else `NOT CONFIRMED`.
  - **`C2b` (`STROMA_6` adverse adj Full_Clinical_Mut + `CYT_8`)**: `CONFIRMED` if pooled `HR_FE >= 1.10` AND `HR_RE >= 1.08` AND `p_perm < 0.05` AND `p_panel < 0.05` AND `3/3` `HR > 1.0`; `REFUTED` if `HR_FE <= 1.0`; else `NOT CONFIRMED`.
- **`C3` (Pan-Cancer Extension — Full-Clinical/Mutation/Stroma-Adjusted `CYT_8` & `LICENSE_4` Overall Survival across `LUAD`, `BRCA`, `SKCM`)**:
  - Per cancer passes if `HR <= 0.90` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - **`C3a` (`CYT_8` Pan-Cancer `OS`)**: `CONFIRMED` if pooled `HR_FE <= 0.90` AND stratified `p_perm < 0.05` AND shared `p_panel < 0.05` AND `>= 2/3` individual cancer types pass AND all `3/3` have `HR < 1.0`; `REFUTED` if pooled `HR_FE >= 1.0`; else `NOT CONFIRMED`.
  - **`C3b` (`LICENSE_4` Pan-Cancer `OS`)**: Same rule on `z(LICENSE_4)` adj Full_Clinical_Mut + `STROMA_6`.
  - *(Pan-cancer `PFS` and `TCGA-BRCA` PAM50-subtype analyses reported descriptively.)*
- **`C4` (Pan-Cancer `STROMA_6` Adverse Overall Survival across `LUAD`, `BRCA`, `SKCM` adj Full_Clinical_Mut + `CYT_8`)**:
  - Per cancer passes if `HR >= 1.10` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - Overall `CONFIRMED` if pooled `HR_FE >= 1.10` AND `p_perm < 0.05` AND `p_panel < 0.05` AND `>= 2/3` cancer types pass; `REFUTED` if pooled `HR_FE <= 1.0`; else `NOT CONFIRMED`.

## Reading written in advance
`C1` and `C2` directly test whether pooling across 3 independent countries (`~365` events) and adjusting for age, sex, sidedness, adjuvant chemotherapy, and `KRAS`/`BRAF`/`TP53` mutations resolves Loop 6's power bottleneck for `CYT_8`, `LICENSE_4`, and `STROMA_6` in pMMR/MSS CRC. `C3` and `C4` test whether those exact same immune and stromal programs generalize beyond CRC to lung, breast, and melanoma (`> 1,950` patients) or remain organ-specific. Research only; zero clinical claims.

## Command
`uv run --project aureliadb python -I -B sim/clinical_pooled_crc_pancancer.py --geo-dir GEO_DIR --crc-dir CRC_DIR --pancan-dir PANCAN_DIR --out results/clinical_pooled_crc_pancancer_20261216_result.json`
