# Loop 14 Results — Alcohol, ALDH2, CXCL12-CXCR4, CYT_8 Immunity & Survival in HNSCC (`GSE65858` + `GSE117973`, n = 347)

*Generated deterministically by `sim/loop14_alcohol_hnscc_replay.py` against pre-registration `protocol/PREREG-LOOP14-ALCOHOL-HNSCC-ALDH2-IMMUNE-2026-12-21.md` (commit `8defad7`). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

Overall verdict is **MIXED** (**4/10 CONFIRMED**) across two independent non-TCGA German HNSCC cohorts (`GSE65858` n = `270`, `GSE117973` n = `77`; `GPL10558`, `16951` common mapped genes), replaying Wu T *et al.* (*J Biol Chem* Oct 2026, `PMID:42906687`, `DOI:10.1016/j.jbc.2026.113664`) and testing direct alcohol dose-response beyond smoking, HPV, age, sex, subsite, stage, and tumor purity.

## 1. Pre-Registered Hypotheses Summary (H1–H10)

| ID | Hypothesis | Key Metric(s) | Permutation / Panel / Model p | Verdict |
|---|---|---|---|---|
| **H1** | Wu 2026: `ALDH2 -> CYT_8` (`GSE65858`, n=270, adjusted) | Spearman `r=0.3535` (`CD8A r=0.3551`); partial `r=0.3080`, `beta=0.2966` | `p_perm=0.0005`, `p_panel=0.0115` | **CONFIRMED** |
| **H2** | Wu 2026: `ALDH2 -> CYT_8` external replication (`GSE117973`, n=77, purity+subsite-adjusted) | Spearman `r=0.4548` (`CD8A r=0.3989`); partial `r=0.3084`, `beta=0.2614` | `p_perm_1s=0.0050`, `p_panel_1s=0.0310` | **CONFIRMED** |
| **H3** | Wu 2026: `ALDH2 -> CXCL12` mechanism (meta-analysis n=347) | `r_1=0.0964`, `r_2=0.0390`; DL pooled `r=0.0848` (`I2=0.0%`) | `p_meta=0.1255` (`CXCL12_CXCR4_2 p_meta=0.000427`) | **NOT_CONFIRMED** |
| **H4** | Alcohol dose -> `CYT_8` suppression (beyond smoking & HPV) | `GSE65858`: unadj `r=-0.0974`, adj `beta=-0.0336`, partial `r=-0.0334`; `GSE117973`: adj `r=0.1863` | `p_perm_1s=0.2844`, `p_panel_1s=0.3348` | **NOT_CONFIRMED** |
| **H5** | Alcohol dose -> `ETOH_DETOX_6` / `ALDH2` (beyond smoking & HPV) | `GSE65858`: `ETOH_DETOX_6` adj `r=-0.1623`, `ALDH2` adj `r=-0.1353`; `GSE117973`: `ETOH_DETOX_6` adj `r=0.0581` | `p_perm=0.0060`, `p_panel=0.0155` | **CONFIRMED** |
| **H6** | Alcohol dose -> `FA_REPAIR_8` / `ONECARBON_EPI_8` (Bonferroni alpha=0.025) | `GSE65858`: `FA_REPAIR_8` adj `r=0.0112`, `ONECARBON_EPI_8` adj `r=0.1027` | `FA p_perm=0.8536 / p_panel=0.8681`; `OC p_perm=0.1034 / p_panel=0.1539` | **NOT_CONFIRMED** |
| **H7** | Alcohol dose -> OS / PFS survival (Cox adj. smoking, HPV, age, sex, stage) | `GSE65858` OS `HR=1.142` (`[0.917, 1.422]`); PFS `HR=1.218` (`[1.008, 1.473]`) | `p_OS=0.2348`, `p_PFS=0.04155` (Bonferroni alpha=0.025) | **NOT_CONFIRMED** |
| **H8** | Wu 2026: `ALDH2` prognostic on PFS/OS (adj. alcohol, smoking, HPV, age, sex, stage) | `GSE65858` PFS `HR=0.884` (`OS HR=0.815`); `GSE117973` PFS `HR=1.009` (`CYT_8` PFS `HR=0.938`) | `p_PFS_1=0.1643`, `p_PFS_2=0.9673` (`CYT_8 p_PFS=0.517`) | **NOT_CONFIRMED** |
| **H9** | Frozen cross-cohort transfer (`GSE65858 -> GSE117973`, zero refit) | Fixed `-(ALDH2+CYT_8)` `AUROC=0.3354` (`[0.2139, 0.4571]`); Frozen L2 `AUROC=0.3772` (`[0.2537, 0.5122]`) | `null_mean=0.4626`, `p_panel=0.9195` | **NOT_CONFIRMED** |
| **H10** | Positive & anti-confounding controls (P1 `CDKN2A/HPV`; P2 `alcohol-smoking`) | P1 `CDKN2A` AUROC `GSE65858=0.8911`, `GSE117973=0.9412`; P2 `r(alc,smk)=0.2991` | `p_perm_P2=0.0005` | **CONFIRMED** |

## 2. Exploratory Subgroup & Comparator Readouts (Explicitly Non-Confirmatory)

- **Larynx (LSCC) subgroup in `GSE65858` (n = `48`, PFS events = `19`, OS events = `13`)**: `ALDH2` PFS `HR = 0.589` (`95% CI [0.386, 0.900]`, `p = 0.01446`); OS `HR = 0.660` (`p = 0.1147`). Underpowered exploratory check only.
- **`ALDH2 -> CXCR4` (adjusted)**: `GSE65858` partial `r = 0.2352` (`p_perm = 0.0005`); `GSE117973` partial `r = 0.2921` (`p_perm = 0.0150`).
- **`WNT_9` (AureliaDB CRC comparator) vs alcohol dose in `GSE65858` (adjusted)**: partial `r = -0.0040` (`p_perm = 0.9485`).
- **Multivariable OS covariates in `GSE65858` (`H7`)**: smoking `HR = 0.970` (`p = 0.9185`), HPV16 active `HR = 0.350` (`p = 0.01474`), high stage `HR = 2.552` (`p = 0.005698`).

## 3. Data Provenance (NCBI GEO Official FTP)

| File | Bytes | SHA-256 |
|---|---:|---|
| `GPL10558.annot.gz` | `7290886` | `c914fdbe1130906ce3b9c97f5a75280591c89c617c168fb687c641f683e76b45` |
| `GSE65858_series_matrix.txt.gz` | `21329581` | `ff787eb1c3adc43aca01094d3bd9a83d120387f19a23c2b2afef3f3f715c9261` |
| `GSE117973_series_matrix.txt.gz` | `19380967` | `8a15efd5e48b25da9c33b3a19ad454edd69492cedd5e0e4473f47e8b30e0e105` |
