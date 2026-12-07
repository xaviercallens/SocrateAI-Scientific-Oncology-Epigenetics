# Loop D164 Facts — Incremental Held-Out OOS Test of Exact 2D Discrete Möbius Signed Barcodes vs 1D Persistence & Entropy (`28-5` Headline) + Clustering-Preserving Matched 40-Gene Null (`B = 200` × `5` = `1,000` Nulls) + Dual-Scale UV (`CCLE`) ↔ IR (`METABRIC`/`CPTAC`/`GTEx`) `POT 0.9.7` Unbalanced FGW vs Balanced FGW Transfer (`ext/D164`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3` & `24-2`):** `ext_d164_multiscale_uv_ir_ufgw_and_2d_mobius_summary.psv` carries a lowercase boolean column `is_control` (`true`/`false`) separating the `1000` Part A2 expression-matched random 40-gene null draws (`5` cohorts × `200` draws), the `2` GTEx cultured cell-line controls, and the `200` Part B pooled permutation null draws (`is_control == true`, total `1202` control rows) from real observed and OOS CV rows (`is_control == false`); filter `is_control == false` before aggregating primary metrics. **Cross-Platform Scoring (`23-1`):** Zero cross-platform `features_only_within_sample_z` `mean ΔR²` is reported anywhere; all held-out OOS and UV→IR cross-cohort transfer cells are scored strictly via rank-invariant **Spearman `ρ`** (with within-cohort `per_cohort_z` `R²` in Part A1 only). **Opening `28-5` Headline (Incremental Held-Out OOS Prediction FIRST, Strongest Non-Null Comparator Named First per `18-1`/`19-3`):** Across the `4` disjoint held-out targets (`METABRIC_NPI` & `METABRIC_LuminalMetab_6g` 5-fold patient CV; `CCLE_FGA` & `CCLE_LuminalMetab_6g` 5-fold out-of-lineage `GroupKFold`, `0` lineage overlap), exact `(5 × 5)` 2D discrete Möbius inversion reconstructs the 2D rank invariant with `max_err = 0.0e+00`, and the strongest non-null comparator overall is **`M1_Expr40_Plus_1DPers_Ent`** (mean OOF `ρ = +0.52656` across the `4` targets). Adding 2D Möbius signed-barcode summaries on top of 40-gene expression + 1D persistence + graph entropy (`M3 - M1`) yields mean OOF `Δρ = -0.00032` (median `-0.00015`, `2/4` positive targets, **`0/4` positive at `q_BH < 0.05`** after multiplicity (BH-FDR multiple-testing correction) across `m = 20` contrasts); head-to-head `2D Möbius` vs `1D Persistence + Entropy` (`M2 - M1`) yields mean OOF `Δρ = -0.00290` (median `-0.00244`, `1/4` wins) — an honest **null** for incremental single-sample 2D Möbius lift over linear 40-gene expression. **Part B Dual-Scale UV (`CCLE`) ↔ IR (`4` Human Tissue Cohorts × `2` Disjoint Programs = `8` Transfer Cells):** Strongest non-null comparator is **`Feature_Ridge`** (mean sample Spearman `ρ = +0.4372`, median `+0.5672`); `Unbalanced_FGW` achieves mean `ρ = +0.3531` (median `+0.3091`, pooled permutation rank `#10/201`, p = 0.049751 (graded, rank #10/201)) vs `Balanced_FGW` mean `ρ = +0.3337` (median `+0.4026`), with `Unbalanced_FGW - Balanced_FGW` mean `Δρ = +0.0194` (median `+0.0281`, `4/8` cell wins). Pure exploratory computational research; zero clinical, diagnostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-06-06 — changed: **`28-5`** (placed the incremental held-out OOS prediction test `M3_Expr40_Plus_1DPers_Ent_2DMobius` vs `M1_Expr40_Plus_1DPers_Ent` first in the headline and Part A1 across all `4` disjoint targets, reporting honest null incremental OOF `Δρ` before any descriptive null-enrichment table); **`24-1`/`24-2`/`26-2`/`23-1`/`18-1`/`19-3`** (enforced `0` anti-duplicate summary violations, stored all `1,000` Part A2 expression-matched null draws + all `200` Part B pooled permutation null draws + every cited metric directly inside `*_summary.psv` with exact disk recomputation parity, reported every `#1/201` rank strictly as `p <= 1/201` noting `B = 200` sets the empirical floor, scored cross-cohort transfer strictly via Spearman `ρ` without cross-platform within-sample `R²`, named the strongest non-null comparator first, and reported mean beside median and win count); not changed: **`28-1`** (CCLE pharmacogenomic conformal arm family — not a drug-panel conformal package; no fourth conformal arm added), **`28-2`** (CCLE drug-synonym table — no drug panel evaluated in this package), **`28-3`** (reused 8 HER2+ spatial donors — zero spatial Visium data in this package), **`28-4`** (full 49-module Lean 4 `v4.34.1` compile — answered directly in sibling Lean package `ext/D165`, no `.lean` module in this multi-omics package).

## Part A1 (Headline `28-5`) — Incremental Held-Out OOS Prediction: Exact 2D Möbius Signed Barcodes vs 1D Persistence & Entropy

Strictly leak-free nested `RidgeCV` (`METABRIC` 5-fold patient CV; `CCLE` 5-fold out-of-lineage `GroupKFold` on `LINEAGE`, `0` lineage overlap verified in `F5`). Inside EVERY fold, gene standardization, the top-`156` `|Spearman|` backbone `G_tr`, and the `(5 × 5)` descending bi-filtration quantile thresholds `(τ_a, τ_b)` are fitted strictly on `X_train`. Exact 2D discrete Möbius inversion `μ(a, b) = r(a, b) - r(a-1, b) - r(a, b-1) + r(a-1, b-1)` achieves `max |∑_{i<=a,j<=b} μ(i,j) - r(a,b)| = 0.0e+00` across all samples and folds (pairing directly with Lean 4 Module #50 in `ext/D165`). Multiplicity (BH-FDR multiple-testing correction) adjusts all `20` Part A1 paired-bootstrap contrasts (`4` targets × `5` contrasts, `1,000` paired resamples).

### A1.1 Out-of-Fold Model Performance (`4` Disjoint Targets, `0/6` Gene Overlap with `GENES_40`)

| Cohort & Target (`n`, CV Scheme) | `M0_Expr40` OOF `ρ` (`R²`) | `M1_Expr40_Plus_1DPers_Ent` OOF `ρ` (`R²`) | `M2_Expr40_Plus_2DMobius` OOF `ρ` (`R²`) | `M3_Expr40_Plus_1DPers_Ent_2DMobius` OOF `ρ` (`R²`) |
| :--- | :--- | :--- | :--- | :--- |
| `METABRIC_NPI` (`n=1980`, 5-fold patient) | `+0.43321` (`+0.18407`) | `+0.43435` (`+0.18491`) | `+0.43596` (`+0.18578`) | `+0.43436` (`+0.18476`) |
| `METABRIC_LuminalMetab_6g` (`n=1980`, 5-fold patient) | `+0.70955` (`+0.52747`) | `+0.72843` (`+0.55741`) | `+0.72533` (`+0.55461`) | `+0.73240` (`+0.56551`) |
| `CCLE_FGA` (`n=941`, 5-fold out-of-lineage) | `+0.46110` (`+0.22944`) | `+0.46940` (`+0.23834`) | `+0.46109` (`+0.23214`) | `+0.46911` (`+0.23798`) |
| `CCLE_LuminalMetab_6g` (`n=1151`, 5-fold out-of-lineage) | `+0.47923` (`+0.08049`) | `+0.47407` (`+0.07359`) | `+0.47229` (`+0.06294`) | `+0.46909` (`+0.06181`) |

### A1.2 Incremental Paired OOF `Δρ` Contrasts (`1,000` Paired Bootstraps, BH-FDR `m = 20`)

| Target | Contrast | OOF `Δρ` | 95% Boot CI | Fold Wins (`mean_fold_Δρ`, Worst Fold) | Boot `p` | `q_BH` (`m=20`) | Outcome |
| :--- | :--- | ---: | :--- | :--- | ---: | ---: | :--- |
| `METABRIC_NPI` | `Mobius2D_over_Expr1DEnt_M3_minus_M1` | `+0.00000` | `[-0.00189, +0.00201]` | `3/5` (`-0.00004`, worst `-0.00190`) | `0.99900` | `0.99900` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `OneDEnt_over_Expr2DMobius_M3_minus_M2` | `-0.00160` | `[-0.00498, +0.00197]` | `2/5` (`-0.00210`, worst `-0.00957`) | `0.38961` | `0.55659` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `Mobius2D_vs_1DEnt_HeadToHead_M2_minus_M1` | `+0.00160` | `[-0.00278, +0.00568]` | `3/5` (`+0.00206`, worst `-0.00347`) | `0.46553` | `0.62071` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `Mobius2D_over_Expr_M2_minus_M0` | `+0.00275` | `[-0.00136, +0.00691]` | `5/5` (`+0.00314`, worst `+0.00248`) | `0.22577` | `0.39960` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `OneDEnt_over_Expr_M1_minus_M0` | `+0.00115` | `[-0.00406, +0.00649]` | `2/5` (`+0.00107`, worst `-0.00492`) | `0.70529` | `0.82976` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Mobius2D_over_Expr1DEnt_M3_minus_M1` | `+0.00397` | `[+0.00026, +0.00757]` | `4/5` (`+0.00450`, worst `-0.00162`) | `0.04396` | `0.17582` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `OneDEnt_over_Expr2DMobius_M3_minus_M2` | `+0.00707` | `[+0.00200, +0.01197]` | `5/5` (`+0.00726`, worst `+0.00012`) | `0.01199` | `0.07992` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Mobius2D_vs_1DEnt_HeadToHead_M2_minus_M1` | `-0.00310` | `[-0.00960, +0.00360]` | `2/5` (`-0.00276`, worst `-0.01789`) | `0.38362` | `0.55659` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Mobius2D_over_Expr_M2_minus_M0` | `+0.01578` | `[+0.00814, +0.02380]` | `5/5` (`+0.01685`, worst `+0.01092`) | `0.00200` | `0.01998` | PASS (`q<0.05`) |
| `METABRIC_LuminalMetab_6g` | `OneDEnt_over_Expr_M1_minus_M0` | `+0.01888` | `[+0.00988, +0.02730]` | `5/5` (`+0.01961`, worst `+0.00311`) | `0.00200` | `0.01998` | PASS (`q<0.05`) |
| `CCLE_FGA` | `Mobius2D_over_Expr1DEnt_M3_minus_M1` | `-0.00029` | `[-0.00728, +0.00692]` | `2/5` (`+0.00221`, worst `-0.00633`) | `0.91109` | `0.99900` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `OneDEnt_over_Expr2DMobius_M3_minus_M2` | `+0.00802` | `[-0.00465, +0.02105]` | `3/5` (`+0.01402`, worst `-0.03884`) | `0.23976` | `0.39960` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `Mobius2D_vs_1DEnt_HeadToHead_M2_minus_M1` | `-0.00831` | `[-0.02162, +0.00504]` | `2/5` (`-0.01182`, worst `-0.04156`) | `0.23976` | `0.39960` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `Mobius2D_over_Expr_M2_minus_M0` | `-0.00001` | `[-0.00740, +0.00778]` | `2/5` (`-0.00061`, worst `-0.01401`) | `0.97502` | `0.99900` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `OneDEnt_over_Expr_M1_minus_M0` | `+0.00830` | `[-0.00551, +0.02286]` | `4/5` (`+0.01121`, worst `-0.03390`) | `0.23776` | `0.39960` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Mobius2D_over_Expr1DEnt_M3_minus_M1` | `-0.00498` | `[-0.01142, +0.00114]` | `2/5` (`-0.00593`, worst `-0.01920`) | `0.11389` | `0.28472` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `OneDEnt_over_Expr2DMobius_M3_minus_M2` | `-0.00320` | `[-0.00704, +0.00064]` | `1/5` (`-0.00371`, worst `-0.01858`) | `0.07792` | `0.22263` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Mobius2D_vs_1DEnt_HeadToHead_M2_minus_M1` | `-0.00177` | `[-0.00860, +0.00488]` | `2/5` (`-0.00221`, worst `-0.01664`) | `0.58741` | `0.73427` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Mobius2D_over_Expr_M2_minus_M0` | `-0.00694` | `[-0.01350, +0.00013]` | `0/5` (`-0.00921`, worst `-0.02288`) | `0.05395` | `0.17982` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `OneDEnt_over_Expr_M1_minus_M0` | `-0.00517` | `[-0.00991, -0.00074]` | `1/5` (`-0.00700`, worst `-0.02404`) | `0.02997` | `0.14985` | NULL (`q>=0.05`) |

## Part A2 (Secondary) — Clustering-Preserving Expression-Matched Random 40-Gene Null for Cohort 2D Möbius Total Variation (`B = 200` × `5` = `1,000` Null Draws in PSV, `26-1`, `26-2`)

Across all `5` live human cohorts (`406` complete positive-variance protein-coding pool genes strictly disjoint from `GENES_40`, `DISJOINT_LUMINAL_6G`, and `DISJOINT_PROLIF_6G`), `B = 200` decile-expression-matched random 40-gene sets per cohort (`1,000` total null draws stored verbatim in PSV with `is_control = true`) are evaluated on the exact same `(5 × 5)` `(edge |Spearman| τ_a × gene mean expression τ_b)` bi-filtration grid (exact 2D Möbius reconstruction error `max_err = 0.0e+00`). Multiplicity (BH-FDR multiple-testing correction) adjusts all `15` Part A2 tests (`5` cohorts × `3` metrics). Per `26-2`, every `#1/201` rank is written `p <= 1/201` (`B = 200` sets the empirical floor). Overall, `mobius_tv_total` clears `q_BH < 0.05` in **`4/5`** cohorts (`3/5` floor-limited at `p <= 1/201`).

| Cohort | Metric (`tail`) | Observed | Null Median | Null IQR `[Q25, Q75]` | Rank (`/201`) | Empirical `p` (`26-2`) | `q_BH` (`m=15`) | Outcome |
| :--- | :--- | ---: | ---: | :--- | ---: | :--- | ---: | :--- |
| `METABRIC_BRCA` | `mobius_tv_h0` (`upper`) | `+3.0000` | `+19.0000` | `[+15.0000, +23.0000]` | `#201/201` | `1.000000` | `1.00000` | NULL (`q>=0.05`) |
| `METABRIC_BRCA` | `mobius_tv_h1` (`upper`) | `+413.0000` | `+333.5000` | `[+314.0000, +350.0000]` | `#1/201` | `<=0.004975` (floor, `B=200`) | `0.01244` | PASS (`q<0.05`) |
| `METABRIC_BRCA` | `mobius_tv_total` (`upper`) | `+416.0000` | `+350.0000` | `[+334.7500, +370.0000]` | `#1/201` | `<=0.004975` (floor, `B=200`) | `0.01244` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `mobius_tv_h0` (`upper`) | `+17.0000` | `+17.0000` | `[+13.0000, +21.5000]` | `#120/201` | `0.597015` | `0.81411` | NULL (`q>=0.05`) |
| `CPTAC_LUAD` | `mobius_tv_h1` (`upper`) | `+334.0000` | `+273.0000` | `[+257.0000, +290.0000]` | `#1/201` | `<=0.004975` (floor, `B=200`) | `0.01244` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `mobius_tv_total` (`upper`) | `+351.0000` | `+293.0000` | `[+274.0000, +308.2500]` | `#1/201` | `<=0.004975` (floor, `B=200`) | `0.01244` | PASS (`q<0.05`) |
| `CPTAC_PAAD` | `mobius_tv_h0` (`upper`) | `+5.0000` | `+11.0000` | `[+9.0000, +15.0000]` | `#192/201` | `0.955224` | `1.00000` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `mobius_tv_h1` (`upper`) | `+327.0000` | `+296.0000` | `[+282.7500, +316.2500]` | `#36/201` | `0.179104` | `0.29851` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `mobius_tv_total` (`upper`) | `+332.0000` | `+310.5000` | `[+295.0000, +331.0000]` | `#48/201` | `0.238806` | `0.35821` | NULL (`q>=0.05`) |
| `CCLE` | `mobius_tv_h0` (`upper`) | `+5.0000` | `+19.0000` | `[+13.0000, +23.0000]` | `#201/201` | `1.000000` | `1.00000` | NULL (`q>=0.05`) |
| `CCLE` | `mobius_tv_h1` (`upper`) | `+398.0000` | `+303.0000` | `[+278.0000, +327.2500]` | `#3/201` | `0.014925` | `0.02799` | PASS (`q<0.05`) |
| `CCLE` | `mobius_tv_total` (`upper`) | `+403.0000` | `+322.0000` | `[+300.7500, +344.0000]` | `#3/201` | `0.014925` | `0.02799` | PASS (`q<0.05`) |
| `GTEx_52_Native_Organs` | `mobius_tv_h0` (`upper`) | `+11.0000` | `+31.0000` | `[+27.0000, +35.0000]` | `#201/201` | `1.000000` | `1.00000` | NULL (`q>=0.05`) |
| `GTEx_52_Native_Organs` | `mobius_tv_h1` (`upper`) | `+343.0000` | `+198.0000` | `[+175.0000, +232.2500]` | `#1/201` | `<=0.004975` (floor, `B=200`) | `0.01244` | PASS (`q<0.05`) |
| `GTEx_52_Native_Organs` | `mobius_tv_total` (`upper`) | `+354.0000` | `+231.5000` | `[+209.7500, +260.2500]` | `#1/201` | `<=0.004975` (floor, `B=200`) | `0.01244` | PASS (`q<0.05`) |

## Part B — Dual-Scale UV (`CCLE`) ↔ IR (`METABRIC` / `CPTAC-LUAD` / `CPTAC-PAAD` / `GTEx 52 Native`) `POT 0.9.7` Unbalanced FGW vs Balanced FGW Transfer

Deterministic `k = 40` prototype cell/organ states (`KMeans`, strictly fit on `40`-gene cohort-standardized features only, zero target leakage) link UV (`CCLE`, `n = 1156`) to each IR human tissue cohort (`METABRIC_BRCA` `n = 1980`, `CPTAC_LUAD` `n = 110`, `CPTAC_PAAD` `n = 140`, `GTEx_52_Native_Organs` `n = 52`, strictly separating the `2` GTEx cultured lines). Four cross-scale transfer methods predict two strictly disjoint 6-gene programs (`LuminalMetab_6g` & `Prolif_6g`, `0/6` overlap each with `GENES_40`) across `8` UV→IR cells, scored strictly via **Spearman `ρ`** (`23-1`). **`18-1`/`19-3` Comparator Order (Strongest Non-Null Comparator First):** 
**`Feature_Ridge`** (mean `ρ = +0.4372`, median `+0.5672`, pooled null rank `#1/201`, p <= 1/201 (0.004975; B=200 sets the empirical floor)); **`Feature_Cosine_kNN`** (mean `ρ = +0.3598`, median `+0.4283`, pooled null rank `#2/201`, p = 0.009950 (graded, rank #2/201)); **`Unbalanced_FGW`** (mean `ρ = +0.3531`, median `+0.3091`, pooled null rank `#10/201`, p = 0.049751 (graded, rank #10/201)); **`Balanced_FGW`** (mean `ρ = +0.3337`, median `+0.4026`, pooled null rank `#1/201`, p <= 1/201 (0.004975; B=200 sets the empirical floor)).
Head-to-head `Unbalanced_FGW` vs `Balanced_FGW`: `Unbalanced_FGW` beats `Balanced_FGW` in **`4/8`** transfer cells (mean `Δρ = +0.0194`, median `Δρ = +0.0281`, worst cell `CPTAC_PAAD:Prolif_6g` `-0.3219`), with UFGW transported mass across the `4` IR cohorts spanning `[0.9685, 0.9843]` (vs Balanced FGW `1.0000`). Multiplicity (BH-FDR multiple-testing correction) adjusts all `32` cell × method empirical permutation tests (`B = 200` matched source-label permutations; ALL `200` pooled null draws stored in PSV with `is_control = true`).

| IR Cohort (`n`) | Disjoint Target | `Feature_Ridge` `ρ` (`q_BH`) | `Feature_Cosine_kNN` `ρ` (`q_BH`) | `Balanced_FGW` `ρ` (`q_BH`) | `Unbalanced_FGW` `ρ` (`q_BH`) | `UFGW - FGW` `Δρ` | UFGW Mass |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | ---: |
| `METABRIC_BRCA` (`n=1980`) | `LuminalMetab_6g` | `+0.2316` (`0.2598`) | `+0.0889` (`0.4617`) | `+0.2202` (`0.0995`) | `+0.2788` (`0.1779`) | `+0.0586` | `0.9818` |
| `CPTAC_LUAD` (`n=110`) | `LuminalMetab_6g` | `-0.2266` (`0.8955`) | `-0.1051` (`0.7960`) | `-0.0594` (`0.7960`) | `+0.1327` (`0.4993`) | `+0.1921` | `0.9816` |
| `CPTAC_PAAD` (`n=140`) | `LuminalMetab_6g` | `-0.1179` (`0.7960`) | `-0.1135` (`0.7960`) | `-0.0501` (`0.7960`) | `+0.1526` (`0.4993`) | `+0.2028` | `0.9843` |
| `GTEx_52_Native_Organs` (`n=52`) | `LuminalMetab_6g` | `-0.1404` (`0.7960`) | `-0.3138` (`0.7960`) | `-0.1558` (`0.7960`) | `-0.3601` (`0.7960`) | `-0.2044` | `0.9685` |
| `METABRIC_BRCA` (`n=1980`) | `Prolif_6g` | `+0.9029` (`0.0133`) | `+0.7761` (`0.0133`) | `+0.7049` (`0.0133`) | `+0.7027` (`0.0455`) | `-0.0023` | `0.9818` |
| `CPTAC_LUAD` (`n=110`) | `Prolif_6g` | `+0.9667` (`0.0133`) | `+0.8591` (`0.0133`) | `+0.7635` (`0.0133`) | `+0.7578` (`0.0245`) | `-0.0057` | `0.9816` |
| `CPTAC_PAAD` (`n=140`) | `Prolif_6g` | `+0.9336` (`0.0133`) | `+0.7676` (`0.0133`) | `+0.6613` (`0.0133`) | `+0.3394` (`0.2123`) | `-0.3219` | `0.9843` |
| `GTEx_52_Native_Organs` (`n=52`) | `Prolif_6g` | `+0.9473` (`0.0133`) | `+0.9195` (`0.0133`) | `+0.5850` (`0.0133`) | `+0.8211` (`0.0743`) | `+0.2361` | `0.9685` |

## Live Multi-Omics Cohort Provenance (`15-3`, `User-Agent: Python-urllib/3.11`)

- `METABRIC_BRCA` (`brca_metabric` / `brca_metabric_mrna`): **`1980`** complete samples out of `2509` (`log2_applied=False`; paginated `clinicalDataType=PATIENT`, `pageSize=10000` returned `51528` rows across `6` pages, `truncated=False`).
- `CPTAC_LUAD` (`luad_cptac_2020` / `luad_cptac_2020_mrna`): **`110`** complete samples out of `110` (`log2_applied=False`).
- `CPTAC_PAAD` (`paad_cptac_2021` / `paad_cptac_2021_mrna`): **`140`** complete samples out of `140` (`log2_applied=False`).
- `CCLE` (`ccle_broad_2019` / `ccle_broad_2019_rna_seq_mrna`): **`1156`** complete samples out of `1739` (`log2_applied=True`; paginated `clinicalDataType=SAMPLE`, `pageSize=10000` returned `40978` rows across `5` pages, `truncated=False`).
- `GTEx_52_Native_Organs` (`gtex_v8` median `log2(TPM+1)`): strictly **`52` native organs** separated from **`2` cultured cell lines** (`is_control = true` in PSV).

## Part B1 Falsifiable Checks (`8/8` PASS) & Part B2 Symbolic Identities (`8/8` SymPy/Z3, `counted_in_falsifiable_tally = False`)

- `F1` (`genes40_and_both_disjoint_6g_targets_zero_overlap`): **PASS** — `genes40=40, overlap_lum=0, overlap_prolif=0, pool_size=406`
- `F2` (`exact_2d_mobius_reconstruction_zero_error_all_samples_and_nulls`): **PASS** — `max_err_a1=0.0e+00, max_err_a2=0.0e+00`
- `F3` (`gtex_strict_52_native_vs_2_cultured_separation`): **PASS** — `native=52, cultured=2`
- `F4` (`cbioportal_clinical_pagination_non_truncated_15_3`): **PASS** — `metabric_rows=51528, pages=6, ccle_rows=40978`
- `F5` (`ccle_out_of_lineage_cv_strict_zero_lineage_overlap`): **PASS** — `lineage_overlaps=0, n_oos_targets=4`
- `F6` (`anti_duplicate_summary_rows_check_24_1`): **PASS** — `checked=63, violations=0`
- `F7` (`psv_recomputation_parity_1000_a2_and_200_b_nulls_24_2`): **PASS** — `rank_mismatches=0, a2_nulls=1000, b_nulls=200`
- `F8` (`ufgw_positive_mass_and_zero_library_warnings`): **PASS** — `warnings=0, ufgw_mass_range=[0.9685, 0.9843]`
- **Part B2 SymPy/Z3 Symbolic Identities (`8/8` PASS, `counted_in_falsifiable_tally = False`):** `S1:Mobius2D_Exact_DoubleSum_Reconstruction_3x3(SymPy)=PASS`, `S2:Mobius2D_Linearity_Exact(SymPy)=PASS`, `S3:Mobius2D_Constant_Field_Interior_Zero(SymPy)=PASS`, `S4:Empirical_Floor_B200_Equals_One_Over_201(SymPy)=PASS`, `S5:Graph_CycleRank_Beta1_NonNegative(Z3)=PASS`, `S6:Mobius2D_L1_Perturbation_FourEps_Bound(Z3)=PASS`, `S7:OT_Barycentric_Transfer_Preserves_Target_Envelope(Z3)=PASS`, `S8:UFGW_Transported_Mass_NonNegative(Z3)=PASS`

## Opposite findings

- **Honest incremental OOS null for 2D Möbius signed barcodes (`28-5`):** Adding the `(5 × 5)` 2D Möbius signed-barcode summaries on top of `40`-gene expression + `1D persistence` + `graph entropy` (`M3 - M1`) yields mean OOF `Δρ = -0.00032` (median `-0.00015`, `0/4` positive at `q_BH < 0.05`). Consistent with `ext/D158`, compact global graph-topology summary scalars provide negligible incremental linear predictive lift once all `40` underlying gene expression values are already in the feature matrix.
- **Linear feature comparator vs OT prototype transport (`18-1`):** In Part B UV→IR cross-cohort transfer, the strongest non-null comparator overall is `Feature_Ridge` (mean Spearman `ρ = +0.4372`), demonstrating that coarse `k = 40` prototype-level transport (`Unbalanced_FGW` mean `ρ = +0.3531`, `Balanced_FGW` mean `ρ = +0.3337`) sacrifices within-prototype resolution relative to direct continuous gene-space regression when both domains share identical aligned gene coordinates.
- **Empirical `p`-floor (`26-2`):** With `B = 200` draws, any observed statistic beating all `200` null draws sits on the empirical floor `p <= 1/201` (`0.004975`), which cannot rank ties at `#1/201` without larger `B`.

## Rule commit seen

- `Rule commit seen: baaf84cfc5e895401dff332e6d45a41a5964f1b4`

## Files opened

- `results/ext_d158_molecular_ricci_vs_entropy_matched_geneset_null.json`
- `results/ext_d158_molecular_ricci_vs_entropy_matched_geneset_null_facts.md`
- `results/ext_d155_molecular_ricci_vs_entropy_200_null.json`
- `results/ext_d150_crosscohort_scale_shift_and_200_random_null.json`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`

## Search record

- Queried live public cBioPortal REST API (`brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`, `ccle_broad_2019`, including paginated `PATIENT` clinical fetch `pageSize=10000` and `SAMPLE` clinical attributes `NPI`, `FRACTION_GENOME_ALTERED`, `LINEAGE`) and GTEx Portal API v2 (`gtex_v8` median TPM across `52` native organs + `2` cultured lines) with `User-Agent: Python-urllib/3.11`, `PYTHONHASHSEED = 0`, `seed = 202612164`. All files under `Files opened` exist on `origin/main` @ `baaf84c`.

## Exploratory

- All outputs in `results/ext_d164_*` are `not human-checked` research-only exploratory outputs (`psv_row_count = 1289`, `library_warnings_captured = 0`, `script_sha256 = d663042459f3cd21e45b0ebcd9167008f1234edf9ce83f637980c2150b4aa958`).

## Corrections after review (REV-2026-12-06-08)

Reviewer: a language model (Claude), not a human. Gate: `FORM OK`; writer self-check `0` blocking, `0` warnings. The package opens with `Feedback read: REV-2026-12-06-06` and acts on the instructions it names.

- **Recomputed from the PSV (exact):** the `Möbius` total variation on `METABRIC` is `3` against a null median of `19` (`200` draws, minimum `3`, rank `#201/201` in the upper tail, `p = 1.0`); the pooled transfer ranks are `Feature_Ridge` `#1/201`, `Feature_Cosine_kNN` `#2/201`, `Balanced_FGW` `#1/201` and `Unbalanced_FGW` `#10/201`, from the four null columns. Not re-run: the out-of-fold models, the `1,000` paired bootstraps and the transport. The live cohort sizes were confirmed at source in earlier rounds.
- **`28-5` is answered and the incremental test is a null.** The `Möbius` features add `+0.00000` to `METABRIC_NPI` (95% interval `[-0.00189, +0.00201]`); the largest gains are on the `LuminalMetab` targets and come with the entropy and persistence features already in the baseline. Read A2 and Part B as descriptive.
- **In Part B the transported methods do not beat the plain ones:** `Feature_Ridge` is first (`+0.4372`); `Unbalanced_FGW` reaches rank `#10/201` (`p = 0.049751`, a borderline value among `32` tests) and beats `Balanced_FGW` in `4/8` cells only.
