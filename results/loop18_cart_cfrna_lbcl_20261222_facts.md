# Loop 18 Facts — Pre-Treatment Plasma cfRNA TME Signatures in CAR-T LBCL (`GSE325315`)

- **Date**: `2026-12-22` | **Seed**: `20261222` | **Runtime**: `209.56 s`
- **Article**: C. Loy*, G. Agun*, K. Maurer, A. Bosch-Vilaseca, D. Potapova, C. A. Jacobson, J. Ritz, I. De Vlaminck (*Cell Reports Medicine*, 2026-12-15, `doi:10.1016/j.xcrm.2026.103176`, `PMID:43051164`; preprint `PMC13015665`).
- **Dataset**: `GSE325315` (`n = 91` pre-treatment plasma cfRNA profiles: `64 R` vs `27 NR` across `Cohort 1` `n=28` [`17R/11NR`], `Cohort 2` `n=28` [`22R/6NR`], `Cohort 3` `n=35` [`25R/10NR`]).
- **Gene mapping**: `42283/60708` GENCODE rows mapped to `42283` unique approved HGNC symbols (`100%` coverage across all 12 locked panels; Venet expressed pool `n = 13968`).
- **Overall verdict**: **`MIXED (4/10 CONFIRMED)`**

## Pre-Registered Hypothesis Scorecard (`H1–H10`)

| ID | Hypothesis | Key Numeric Result | Verdict |
|---|---|---|---|
| **H1** | `LN_20` elevated in `R > NR` (dual null) | `Δ_adj = +0.1970`, `p_perm = 0.0010`, `p_panel = 0.0005`, `AUROC = 0.730` (Tirosh `AUROC = 0.788`, `p_perm = 0.0005`) | **CONFIRMED** |
| **H2** | AureliaDB `TLS_CXCL13_6` & `LICENSE_4` transfer (`R > NR`) | `TLS_CXCL13_6`: `Δ = +0.4583` (`p_perm=0.0015`, `p_panel=0.0005`, `AUC=0.714`); `LICENSE_4`: `Δ = +0.0567` (`p_perm=0.2934`, `p_panel=0.1059`, `AUC=0.523`) | **NOT_CONFIRMED** |
| **H3** | Specificity `LN_20 > TEX_20` & `TEX_20` null | `ΔAUROC = +0.227` (`95% CI [+0.062, +0.385]`, `p_boot = 0.0050`); `TEX_20` `Δ = -0.0246` (`p_perm=0.5617`, `p_panel=0.2909`, `AUC=0.503`) | **CONFIRMED** |
| **H4** | Resistance `STAB1` & `MYELOID_SUPP_8` (`NR > R`, Bonf `0.025`) | `STAB1`: `Δ(NR-R) = +0.6073` (`p_perm=0.0025`, `AUC=0.704`); `MYELOID_SUPP_8`: `Δ(NR-R) = +0.0964` (`p_perm=0.3004`, `p_panel=0.5942`, `AUC=0.517`) | **NOT_CONFIRMED** |
| **H5** | Discovery `C1+C2` -> Validation `C3` DE `log2FC` replication | `n_FDR<0.10 = 0` (of `11724` tested via OLS on `log2(CPM+1)`), `r = None`, `p_perm = 1.0000` (top-500 nominal diagnostic `r = 0.728`, `rho = 0.668`, `p_perm = 0.0080`) | **NOT_CONFIRMED** |
| **H6** | Technical cfRNA confounding audit (`LN_20` adjusted) | Multivar logit `LN_20` (TMM): `beta = +1.605`, `p_wald_2s = 0.0003` (CPM sens `beta = +1.277`, `p = 0.0016`); `Plain_Tech mean LOCO = 0.635`; `LN_20 L2 vs Tech` mean-LOCO `Δ = +0.031` (`p_boot = 0.3503`) | **NOT_CONFIRMED** |
| **H7** | Strict zero-refit LOCO (`LN_20` L2 primary vs MC-CV) | `LN_20 L2 LOCO mean = 0.666` (`C1=0.551`, `C2=0.742`, `C3=0.704`, `p_boot vs Tech = 0.3503`); `LN_20 L1 LOCO = 0.723` (`p_boot vs Tech = 0.1336`); `Unweighted CPM = 0.719` | **NOT_CONFIRMED** |
| **H8** | Strict nested LOCO unbiased top-50 transcriptome | `top50 L2 LOCO mean = 0.636` (`C1=0.503`, `C2=0.636`, `C3=0.768`, mean-LOCO `Δ vs Tech = +0.001`, `p_boot = 0.5035`); `top50 L1 LOCO = 0.556` | **NOT_CONFIRMED** |
| **H9** | Per-cohort `LN_20` replication (`3/3`) & heterogeneity `I^2` | `3/3` positive sign, `3/3` `AUROC > 0.55`, DL `p_1s = 0.0008`, `I^2 = 0.0%` | **CONFIRMED** |
| **H10** | Normalization invariance (`log2(CPM+1)` & within-cohort z) | Checked `['H1']`: `LN_20` CPM `p_perm=0.0020/p_panel=0.0005`, Cohort-z `p_perm=0.0020/p_panel=0.0005` | **CONFIRMED** |

## Critical Forensic Findings & Surprising Negatives

1. **Sequencing depth (`log10_total_counts`) strongly separates `NR > R` (`AUROC(NR>R) = 0.697`, `Δ_adj(R−NR) = -0.1923`, `p_perm_2s = 0.0035`)**: In the `H6` multivariable logit (`LN_20` model, `EPV = 3.38`), `log10_total_counts` remains strongly negative (`beta = -1.744`, `p_wald_2s = 0.0024`) and `platelet_score` shifts positive (`beta = +0.966`, `p_wald_2s = 0.0706`). Consequently, the 5-feature **Plain Technical Baseline** achieves strict LOCO mean `AUROC = 0.635` (`C1=0.567`, `C2=0.598`, `C3=0.740`) and 101x MC-CV median `0.625`, matching the authors' reported `all transcripts` (`0.6125`) and `FMAC` (`0.65`) benchmarks without TME biology. Nevertheless, `LN_20` (`beta = +1.605`, `p = 0.0003`), `LTB` (`beta = +2.076`, `p = 0.0002`), `TLS_CXCL13_6` (`beta = +1.166`, `p = 0.0013`), and `STAB1` (`beta = -0.995`, `p = 0.0049`) all survive full multivariable adjustment.
2. **Single-gene `LTB` matches or numerically exceeds 20-gene `LN_20`**: Single-gene `LTB` alone achieves `AUROC = 0.789` (`C1=0.813`, `C2=0.750`, `C3=0.804`; `p_perm = 0.0005`) vs unweighted `LN_20` `AUROC = 0.730` (paired bootstrap `LN_20 − LTB = -0.060`, `95% CI [-0.151, +0.034]`, `p_boot_1s = 0.8951`). By contrast, `LN_20` clearly outperforms single-gene `MS4A1` (`AUROC = 0.606`, `LN_20 − MS4A1 = +0.123`, `p_boot_1s = 0.0110`).
3. **`MHCI_APM_6` (`HLA-A/B/C, B2M, TAP1/2`) shows a sharp sign inversion (`NR >> R`)**: A surviving Loops 11–17 solid-tumor panel flips direction in plasma cfRNA (`Δ_adj(R−NR) = -0.5214`, `AUROC(R>NR) = 0.262`, i.e. `AUROC(NR>R) = 0.738`, `MW p_2s = 0.00035`, `p_panel_1s = 0.9995`, consistent across 3/3 cohorts: `C1=0.433`, `C2=0.235`, `C3=0.184`), consistent with elevated systemic/myeloid inflammatory cfRNA shedding in non-responders.
4. **Normalization sensitivity (`FMAC_20` and `LN_20` Cohort 1) & global TMM background shift**: On primary TMM, random expression-matched panels show a slight negative `R − NR` drift (`null_panel_median_dir` from `-0.1637` to `-0.0301`), reflecting compositional scaling against higher total cfRNA input in `NR`. `FMAC_20` flips from null on TMM (`p_perm = 0.2669`, `AUROC = 0.545`) to dual-null significant on plain `log2(CPM+1)` (`p_perm = 0.0215`, `p_panel = 0.0215`, `AUROC = 0.633`) and within-cohort z (`p_perm = 0.0110`, `AUROC = 0.641`), and `FMAC_20_L2` (`mean LOCO = 0.707`) exceeds `LN_20_L2` (`0.666`). Meanwhile, unweighted `LN_20` drops in Cohort 1 from `0.775` (TMM) to `0.545` on unadjusted `log2(CPM+1)`.

## Strict LOCO vs 101x Mixed-Cohort MC-CV Benchmark (`H7` & `H8`)

| Model (per-sample `log2(CPM+1)`, in-fold std) | `C1` | `C2` | `C3` | Mean LOCO | Pooled OOF | 101x MC-CV Median | Mean-LOCO `Δ vs Tech` (`p_boot_1s`) |
|---|---|---|---|---|---|---|---|
| `LN_20` L2-Ridge (H7 primary) | `0.551` | `0.742` | `0.704` | `0.666` | `0.677` | `0.694` | `+0.031` (`0.3503`) |
| `LN_20` L1-LASSO (authors' family) | `0.690` | `0.780` | `0.700` | `0.723` | `0.692` | `0.713` | `+0.088` (`0.1336`) |
| `LN_20` unweighted mean (0-param) | `0.545` | `0.864` | `0.748` | `0.719` | `0.701` | `—` | `+0.084` (`0.1481`) |
| `FMAC_20` L2-Ridge | `0.578` | `0.818` | `0.724` | `0.707` | `0.703` | `0.662` (L1) | `+0.071` (`0.1241`) |
| `TEX_20` L2-Ridge | `0.481` | `0.652` | `0.568` | `0.567` | `0.545` | `0.500` (L1) | `—` |
| `AureliaDB_4panel` L2 (`TLS/LIC/CYT/MYEL`) | `0.556` | `0.576` | `0.704` | `0.612` | `0.593` | `—` | `—` |
| `LN_20 + Tech` L2-Ridge | `0.588` | `0.735` | `0.688` | `0.670` | `0.683` | `—` | `—` |
| `Plain Technical Baseline` L2 (5 vars) | `0.567` | `0.598` | `0.740` | `0.635` | `0.568` | `0.625` | `ref` |
| `Nested Unbiased top-50` L2 (H8 primary) | `0.503` | `0.636` | `0.768` | `0.636` | `0.629` | `—` | `+0.001` (`0.5035`) |

## Additional Module & Plain-Baseline Diagnostics (Primary TMM Scale)

| Module / Baseline | Expected Dir | `Δ_adj(R − NR)` | `p_perm_1s` | `p_panel_1s` | Pooled `AUROC` (expected dir) |
|---|---|---|---|---|---|
| `LN_20` | `pos` | `+0.1970` | `0.0010` | `0.0005` | `0.730` |
| `FMAC_20` | `pos` | `+0.0425` | `0.2669` | `0.0275` | `0.545` |
| `TEX_20` | `pos` | `-0.0246` | `0.5617` | `0.2909` | `0.503` |
| `TLS_CXCL13_6` | `pos` | `+0.4583` | `0.0015` | `0.0005` | `0.714` |
| `LICENSE_4` | `pos` | `+0.0567` | `0.2934` | `0.1059` | `0.523` |
| `CYT_8` | `pos` | `+0.1214` | `0.2274` | `0.0140` | `0.578` |
| `ISG_IFN_12` | `pos` | `-0.1524` | `0.8636` | `0.7136` | `0.458` |
| `MHCI_APM_6` | `pos` | `-0.5214` | `1.0000` | `0.9995` | `0.262` |
| `MYELOID_SUPP_8` | `neg` | `-0.0964` | `0.3004` | `0.5942` | `0.517` |
| `PAPER_TOP_POS_6` | `pos` | `+0.8455` | `0.0005` | `0.0005` | `0.788` |
| Single gene `LTB` | `pos` | `+1.0266` | `0.0005` | `—` | `0.789` |
| Single gene `MS4A1` | `pos` | `+1.1498` | `0.0045` | `—` | `0.606` |
| Single gene `IGHD` | `pos` | `+1.2966` | `0.0025` | `—` | `0.696` |
| Single gene `OSBPL10` | `pos` | `+0.7798` | `0.0100` | `—` | `0.707` |
| Single gene `SPDYC` | `pos` | `+0.2466` | `0.2609` | `—` | `0.533` |
| Single gene `STAB1` | `neg` | `-0.6073` | `0.0025` | `—` | `0.704` |
| Single gene `CD8A` | `pos` | `+0.0178` | `0.4638` | `—` | `0.504` |

## Key Caveats & Limitations
- Single-institution DFCI cohort (`n = 91`; `27` non-responders total, `6–11 NR` per cohort), giving `EPV = 3.38` (< 10) in the 8-predictor `H6` multivariable logistic regression and limiting power for unshrunk OLS differential abundance (`H5`: `0` genes at BH-FDR `< 0.10` on `log2(CPM+1)` despite `top-500 r = 0.728, p_perm = 0.0080`) and high-dimensional unbiased prediction (`H8`).
- Patient-level clinical covariates (age, LDH, tumor burden / metabolic tumor volume, stage, bridging therapy, progression-free survival time) are **not** included in the public GEO series matrix (`GSE325315`), so `H6` adjusts for sequencing/hemolysis technical proxies and cohort batch only.
- LOCO paired bootstraps (`H6`, `H7`, `H8`) evaluate **mean per-cohort AUROC** across the 3 held-out cohorts rather than concatenated raw OOF probabilities, preventing cross-cohort prevalence-inversion bias from training-fold base-rate shifts.
- Non-clinical research audit only; no clinical, diagnostic, prognostic, or therapeutic claim is made.
