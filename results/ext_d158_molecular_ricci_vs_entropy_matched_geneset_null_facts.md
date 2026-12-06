# Loop D158 Facts — Molecular Co-Expression Discrete Ricci Curvature vs Network Entropy Under a Clustering-Preserving Expression-Matched Random 40-Gene Null (`B = 500` Draws × `5` Live Human Cohorts = `2,500` Null Graphs) + Clustering-Residualized Curvature + Incremental Held-Out OOS Prediction (`METABRIC` & `CCLE`) + Formal Closure of Flat 5-Gene Curated Axes (`ext/D158`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3`):** `ext_d158_molecular_ricci_vs_entropy_matched_geneset_null_summary.psv` carries a lowercase boolean column `is_control` (`true`/`false`) separating the `2500` expression-matched random 40-gene null graphs (`is_control == true`: `5` cohorts × `500` draws) plus the `2` GTEx cultured cell-line profiles (`GTEx_2_Cultured_Lines`) from real cohort observed rows and OOS CV rows (`is_control == false`); filter `is_control == false` before aggregating primary biological metrics. **Formal `24-3` / `25-2` Written Closure:** The flat 5-gene cross-cohort curated-axis family (`D136`–`D152`, `0/7` axes beating expression-matched random 5-gene sets in `D150`–`D152`) is **FORMALLY CLOSED**; no further 5-gene curated transfer axes will be authored. **Opening `26-1` / `26-2` Headline:** Replacing `D155`'s triangle-destroying Maslov–Sneppen rewiring with a **clustering-preserving expression-matched random 40-gene null** (`B = 500` draws per cohort from `406` complete protein-coding genes matched across `10` cohort expression deciles, each building its own top-`156` `|Spearman|` graph — a null the observed graph CAN genuinely lose to), the canonical 40-gene oncology graph clears `q_BH < 0.05` (`m = 35` Part A tests) in **`1/5`** cohorts on `Ollivier-Ricci W_1` (`1/5` floor-limited at `p <= 1/501`), **`4/5`** on `Balanced Forman`, **`3/5`** on `Forman-2`, **`1/5`** on `Clustering C`, and **`1/5`** on `von Neumann Entropy S_vN`. Crucially, after OLS residualizing curvature on clustering (`C`) across the `500` null draws, clustering-residualized `ORC_resid_on_C` clears `q_BH < 0.05` in **`1/5`** cohorts and `BF_resid_on_C` in **`3/5`** cohorts — directly separating triangle/clustering enrichment from higher-order curvature geometry! On **Part B (Incremental Held-Out OOS Prediction, `26-1`, `23-1`)** across `4` disjoint targets (`METABRIC` 5-fold patient CV + `CCLE` 5-fold out-of-lineage CV, scored strictly via Spearman `Δρ` and `per_cohort_z`), adding leak-free per-sample curvature on top of `40`-gene expression + entropy (`M3 - M1`) yields median OOF `Δρ = +0.00052` (`0/4` positive at `q_BH < 0.05`), and adding entropy on top of `40`-gene expression + curvature (`M3 - M2`) yields median OOF `Δρ = +0.00039` (`0/4` positive at `q_BH < 0.05`). Pure exploratory computational research; zero clinical, diagnostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-06-04 — changed: **`26-1`** (replaced `D155`'s triangle-destroying Maslov–Sneppen null with `B = 500` clustering-preserving decile-expression-matched random 40-gene co-expression graphs per cohort across all `5` cohorts, added OLS clustering-residualized curvature `ORC_resid_on_C` and `BF_resid_on_C`, and tested curvature vs entropy as incremental held-out OOS prediction on `METABRIC` 5-fold patient CV and `CCLE` out-of-lineage CV); **`26-2`** (enforced `p <= 1/501` floor notation whenever rank is `#1/501` and graded `p = rank/501` otherwise across all `35` Part A tests); **`24-3`/`25-2`** (formally closed the flat 5-gene curated-axis family in Executive Summary and Methods); **`24-1`/`24-2`** (added programmatic anti-duplicate check `F6` and stored all `2,500` null draws + every reported OOS metric in PSV with exact recomputation parity `F7`); **`23-1`** (scored all OOS models strictly via Spearman `ρ` and `per_cohort_z`, zero cross-platform `ws` `R²`); not changed: **`26-3`** (fresh-drug overlap ledger for CCLE pharmacogenomic conformal, not a drug-panel conformal package), **`26-4`** (spatial Ricci `D154` closure, addressed directly in sibling package `ext/D159`), **`26-5`** (Lean 4 multi-module reproducibility, no `.lean` file in this molecular multi-omics package).

## Formal Closure of Flat 5-Gene Curated Axes (`24-3` / `25-2`) & Live Multi-Omics Cohort Provenance (`15-3`)

- **Formal Closure Statement (`24-3` / `25-2`):** The flat 5-gene cross-cohort curated-axis transfer family (`D136`–`D152`), in which `0/7` curated axes outperformed 200 expression-matched random 5-gene sets (`D150`–`D152`), is **FORMALLY CLOSED**. This package tests graph-geometric curvature vs network entropy on `D155`'s canonical `40`-gene oncology interactome under a clustering-preserving expression-matched random 40-gene null (`26-1`).
- **Live Cohort Provenance (`15-3`, `User-Agent: Python-urllib/3.11`, `PYTHONHASHSEED = 0`, `seed = 202612158`):**
  - `METABRIC_BRCA` (`brca_metabric` / `brca_metabric_mrna`): **`1980`** complete samples out of `2509` (`log2_applied=False`; paginated `PATIENT` clinical fetch (`pageSize=10000`) returned `51528` rows across `6` pages (`truncated=False`)).
  - `CPTAC_LUAD` (`luad_cptac_2020` / `luad_cptac_2020_mrna`): **`110`** complete samples out of `110` (`log2_applied=False`).
  - `CPTAC_PAAD` (`paad_cptac_2021` / `paad_cptac_2021_mrna`): **`140`** complete samples out of `140` (`log2_applied=False`).
  - `CCLE` (`ccle_broad_2019` / `ccle_broad_2019_rna_seq_mrna`): **`1156`** complete samples out of `1739` (`log2_applied=True`).
  - `GTEx_52_Native_Organs` (`gtex_v8` median `log2(TPM+1)`): strictly **`52` native organs** separated from **`2` cultured cell lines** (`is_control = true` in PSV).
- **Expression-Matched Background Transcriptome Pool (`26-1`):** `406` complete, positive-variance protein-coding genes disjoint from `GENES_40` and `DISJOINT_TARGET_6G` across all `5` live cohorts. Within each cohort, `B = 500` unique random 40-gene sets were sampled stratified across `10` expression deciles matched to `GENES_40` (max cohort `|obs_mean - null_median_mean|` = `0.39904`), and EACH draw built its own top-`156` `|Spearman|` co-expression graph.

## Part A — Clustering-Preserving Expression-Matched Random 40-Gene Null (`B = 500` × `5` Cohorts = `2,500` Null Graphs in PSV, `26-1`, `26-2`)

Every observed and random 40-gene graph has strictly `40` nodes and `156` edges (`20%` density) built from its OWN cohort `|Spearman|` co-expression matrix, so natural biological triangles and clustering are preserved in the null! Multiplicity across all `35` tests (`5` cohorts × `7` metrics: `5` raw + `2` clustering-residualized) is adjusted via BH-FDR (`q_BH`). Per `26-2`, any `#1/501` rank is explicitly reported as `p <= 1/501 (floor-limited by B = 500)`.

| Cohort | Metric (`tail`) | Observed | Null Median | Null IQR `[Q25, Q75]` | Null `R²(C)` | Rank (`/501`) | Empirical `p` (`26-2`) | `q_BH` (`m=35`) | Outcome |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | :--- | ---: | :--- |
| `METABRIC_BRCA` | `orc_mean` (`upper`) | `+0.18302` | `+0.14209` | `[+0.12749, +0.15704]` | `0.706` | `#26/501` | `0.051896` | `0.09082` | NULL (`q>=0.05`) |
| `METABRIC_BRCA` | `bfrc_mean` (`upper`) | `+0.03781` | `-0.19308` | `[-0.24627, -0.13694]` | `0.950` | `#2/501` | `0.003992` | `0.01552` | PASS (`q<0.05`) |
| `METABRIC_BRCA` | `frc2_mean` (`upper`) | `-1.05769` | `-3.96474` | `[-4.61538, -3.13942]` | NA | `#8/501` | `0.015968` | `0.04491` | PASS (`q<0.05`) |
| `METABRIC_BRCA` | `clustering_c` (`upper`) | `+0.56151` | `+0.46695` | `[+0.43956, +0.49944]` | NA | `#18/501` | `0.035928` | `0.07397` | NULL (`q>=0.05`) |
| `METABRIC_BRCA` | `s_vn_entropy` (`lower`) | `+0.91900` | `+0.92111` | `[+0.91252, +0.92904]` | NA | `#213/501` | `0.425150` | `0.48677` | NULL (`q>=0.05`) |
| `METABRIC_BRCA` | `orc_resid_on_c` (`upper`) | `+0.00301` | `+0.00058` | `[-0.00864, +0.00836]` | `0.000` | `#211/501` | `0.421158` | `0.48677` | NULL (`q>=0.05`) |
| `METABRIC_BRCA` | `bf_resid_on_c` (`upper`) | `+0.06615` | `+0.00074` | `[-0.01312, +0.01277]` | `0.000` | `#1/501` | `<=0.001996 (floor)` | `0.00998` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `orc_mean` (`upper`) | `+0.17063` | `+0.08760` | `[+0.07901, +0.09821]` | `0.517` | `#1/501` | `<=0.001996 (floor)` | `0.00998` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `bfrc_mean` (`upper`) | `+0.01267` | `-0.32433` | `[-0.36676, -0.27990]` | `0.907` | `#1/501` | `<=0.001996 (floor)` | `0.00998` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `frc2_mean` (`upper`) | `-0.83333` | `-5.13462` | `[-5.69231, -4.64103]` | NA | `#1/501` | `<=0.001996 (floor)` | `0.00998` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `clustering_c` (`upper`) | `+0.56955` | `+0.39002` | `[+0.36618, +0.41367]` | NA | `#1/501` | `<=0.001996 (floor)` | `0.00998` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `s_vn_entropy` (`lower`) | `+0.92658` | `+0.95138` | `[+0.94663, +0.95567]` | NA | `#2/501` | `0.003992` | `0.01552` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `orc_resid_on_c` (`upper`) | `+0.03085` | `+0.00047` | `[-0.00751, +0.00667]` | `0.000` | `#1/501` | `<=0.001996 (floor)` | `0.00998` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `bf_resid_on_c` (`upper`) | `+0.03196` | `-0.00018` | `[-0.01369, +0.01405]` | `0.000` | `#31/501` | `0.061876` | `0.10313` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `orc_mean` (`upper`) | `+0.12517` | `+0.11251` | `[+0.10000, +0.12737]` | `0.671` | `#142/501` | `0.283433` | `0.36741` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `bfrc_mean` (`upper`) | `-0.04887` | `-0.21871` | `[-0.26060, -0.16243]` | `0.926` | `#9/501` | `0.017964` | `0.04491` | PASS (`q<0.05`) |
| `CPTAC_PAAD` | `frc2_mean` (`upper`) | `-1.73077` | `-3.81410` | `[-4.46314, -3.10096]` | NA | `#11/501` | `0.021956` | `0.05123` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `clustering_c` (`upper`) | `+0.51522` | `+0.45487` | `[+0.42888, +0.48689]` | NA | `#39/501` | `0.077844` | `0.12150` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `s_vn_entropy` (`lower`) | `+0.95501` | `+0.93897` | `[+0.93183, +0.94554]` | NA | `#486/501` | `0.970060` | `0.97006` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `orc_resid_on_c` (`upper`) | `-0.01326` | `-0.00012` | `[-0.00827, +0.00827]` | `0.000` | `#434/501` | `0.866267` | `0.89175` | NULL (`q>=0.05`) |
| `CPTAC_PAAD` | `bf_resid_on_c` (`upper`) | `+0.06841` | `+0.00089` | `[-0.01275, +0.01449]` | `0.000` | `#1/501` | `<=0.001996 (floor)` | `0.00998` | PASS (`q<0.05`) |
| `CCLE` | `orc_mean` (`upper`) | `+0.19076` | `+0.12958` | `[+0.10904, +0.14782]` | `0.829` | `#20/501` | `0.039920` | `0.07762` | NULL (`q>=0.05`) |
| `CCLE` | `bfrc_mean` (`upper`) | `+0.08206` | `-0.20686` | `[-0.27702, -0.13823]` | `0.966` | `#5/501` | `0.009980` | `0.03175` | PASS (`q<0.05`) |
| `CCLE` | `frc2_mean` (`upper`) | `+0.03205` | `-4.04808` | `[-4.87179, -3.10737]` | NA | `#9/501` | `0.017964` | `0.04491` | PASS (`q<0.05`) |
| `CCLE` | `clustering_c` (`upper`) | `+0.59921` | `+0.46783` | `[+0.42685, +0.50500]` | NA | `#12/501` | `0.023952` | `0.05240` | NULL (`q>=0.05`) |
| `CCLE` | `s_vn_entropy` (`lower`) | `+0.92184` | `+0.92499` | `[+0.91401, +0.93559]` | NA | `#210/501` | `0.419162` | `0.48677` | NULL (`q>=0.05`) |
| `CCLE` | `orc_resid_on_c` (`upper`) | `+0.00202` | `-0.00011` | `[-0.00819, +0.00786]` | `0.000` | `#216/501` | `0.431138` | `0.48677` | NULL (`q>=0.05`) |
| `CCLE` | `bf_resid_on_c` (`upper`) | `+0.05940` | `-0.00083` | `[-0.01229, +0.01299]` | `0.000` | `#3/501` | `0.005988` | `0.02096` | PASS (`q<0.05`) |
| `GTEx_52_Native_Organs` | `orc_mean` (`upper`) | `+0.27551` | `+0.24416` | `[+0.22052, +0.27056]` | `0.796` | `#102/501` | `0.203593` | `0.27407` | NULL (`q>=0.05`) |
| `GTEx_52_Native_Organs` | `bfrc_mean` (`upper`) | `+0.33053` | `+0.17712` | `[+0.11578, +0.24794]` | `0.971` | `#40/501` | `0.079840` | `0.12150` | NULL (`q>=0.05`) |
| `GTEx_52_Native_Organs` | `frc2_mean` (`upper`) | `+3.88462` | `+1.97436` | `[+0.88942, +3.12500]` | NA | `#79/501` | `0.157685` | `0.22076` | NULL (`q>=0.05`) |
| `GTEx_52_Native_Organs` | `clustering_c` (`upper`) | `+0.72289` | `+0.66596` | `[+0.63460, +0.69801]` | NA | `#62/501` | `0.123752` | `0.18047` | NULL (`q>=0.05`) |
| `GTEx_52_Native_Organs` | `s_vn_entropy` (`lower`) | `+0.89376` | `+0.87735` | `[+0.86514, +0.88931]` | NA | `#417/501` | `0.832335` | `0.88278` | NULL (`q>=0.05`) |
| `GTEx_52_Native_Organs` | `orc_resid_on_c` (`upper`) | `-0.00866` | `+0.00062` | `[-0.01081, +0.01174]` | `0.000` | `#349/501` | `0.696607` | `0.76191` | NULL (`q>=0.05`) |
| `GTEx_52_Native_Organs` | `bf_resid_on_c` (`upper`) | `+0.03082` | `-0.00059` | `[-0.01050, +0.01010]` | `0.000` | `#25/501` | `0.049900` | `0.09082` | NULL (`q>=0.05`) |

## Part B — Incremental Out-of-Sample Prediction on Held-Out Units: Sample-Specific Curvature vs Entropy (`26-1`, `23-1`)

Strictly leak-free nested `RidgeCV` (`METABRIC` 5-fold patient CV; `CCLE` 5-fold out-of-lineage `GroupKFold` on `LINEAGE`). Inside EVERY fold, gene standardization (`mu_tr`, `sd_tr`) and the `156`-edge co-expression backbone `G_tr` are fitted strictly on `X_train` (`0` test-fold leakage, verified in `F5`); per-sample edge weights `w_e(s) = clip(|z_u z_v|, 1e-3, 25) + 0.05` generate entropy features (`H_net`, `S_vN`) and curvature features (`wBFRC`, `wFRC2`, `wORC_proxy`). Scored strictly via Spearman `ρ` and `per_cohort_z` `R²` (zero cross-platform `ws` `R²` per `23-1`). BH-FDR adjusts all `20` Part B contrasts (`4` targets × `5` contrasts).

### B1. Out-of-Fold Model Performance (`4` Disjoint Targets, `0/6` Gene Overlap with `GENES_40`)

| Cohort & Target (`n`, CV Scheme) | `M0_Expr40` OOF `ρ` (`R²`) | `M1_Expr40_Plus_Ent` OOF `ρ` (`R²`) | `M2_Expr40_Plus_Curv` OOF `ρ` (`R²`) | `M3_Expr40_Plus_Ent_Curv` OOF `ρ` (`R²`) |
| :--- | :--- | :--- | :--- | :--- |
| `METABRIC_NPI` (`n=1980`, 5-fold patient) | `+0.43896` (`+0.18774`) | `+0.44005` (`+0.18824`) | `+0.44008` (`+0.18802`) | `+0.43963` (`+0.18725`) |
| `METABRIC_LuminalMetab_6g` (`n=1980`, 5-fold patient) | `+0.70962` (`+0.52251`) | `+0.71420` (`+0.52684`) | `+0.71313` (`+0.52698`) | `+0.71502` (`+0.52799`) |
| `CCLE_FGA` (`n=941`, 5-fold out-of-lineage) | `+0.46110` (`+0.22944`) | `+0.46683` (`+0.23441`) | `+0.46600` (`+0.23747`) | `+0.46704` (`+0.23874`) |
| `CCLE_LuminalMetab_6g` (`n=1151`, 5-fold out-of-lineage) | `+0.47923` (`+0.08049`) | `+0.47733` (`+0.07817`) | `+0.47868` (`+0.07437`) | `+0.47842` (`+0.07530`) |

### B2. Incremental Paired OOF `Δρ` Contrasts (Curvature vs Entropy, `1,000` Paired Bootstraps, BH-FDR `m = 20`)

| Target | Contrast | OOF `Δρ` | 95% Boot CI | Fold Wins (`comp`, Worst Fold) | Boot `p` | `q_BH` (`m=20`) | Outcome |
| :--- | :--- | ---: | :--- | :--- | ---: | ---: | :--- |
| `METABRIC_NPI` | `Curv_over_ExprPlusEnt_M3_minus_M1` | `-0.00042` | `[-0.00350, +0.00264]` | `3/5` (comp `2`, worst `-0.00406`) | `0.71928` | `0.96792` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `Ent_over_ExprPlusCurv_M3_minus_M2` | `-0.00045` | `[-0.00168, +0.00099]` | `4/5` (comp `1`, worst `-0.00276`) | `0.51948` | `0.96792` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `Curv_vs_Ent_HeadToHead_M2_minus_M1` | `+0.00003` | `[-0.00377, +0.00384]` | `3/5` (comp `2`, worst `-0.00572`) | `0.97303` | `0.97303` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `Curv_over_Expr_M2_minus_M0` | `+0.00112` | `[-0.00386, +0.00604]` | `2/5` (comp `3`, worst `-0.00512`) | `0.67333` | `0.96792` | NULL (`q>=0.05`) |
| `METABRIC_NPI` | `Ent_over_Expr_M1_minus_M0` | `+0.00109` | `[-0.00286, +0.00505]` | `4/5` (comp `1`, worst `-0.00688`) | `0.57542` | `0.96792` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Curv_over_ExprPlusEnt_M3_minus_M1` | `+0.00082` | `[-0.00279, +0.00478]` | `3/5` (comp `2`, worst `-0.00872`) | `0.65135` | `0.96792` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Ent_over_ExprPlusCurv_M3_minus_M2` | `+0.00189` | `[-0.00029, +0.00399]` | `4/5` (comp `1`, worst `-0.00050`) | `0.08991` | `0.89910` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Curv_vs_Ent_HeadToHead_M2_minus_M1` | `-0.00107` | `[-0.00489, +0.00338]` | `3/5` (comp `2`, worst `-0.01249`) | `0.57742` | `0.96792` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Curv_over_Expr_M2_minus_M0` | `+0.00352` | `[-0.00086, +0.00805]` | `3/5` (comp `2`, worst `-0.00450`) | `0.13986` | `0.93240` | NULL (`q>=0.05`) |
| `METABRIC_LuminalMetab_6g` | `Ent_over_Expr_M1_minus_M0` | `+0.00458` | `[+0.00151, +0.00735]` | `4/5` (comp `1`, worst `-0.00019`) | `0.00599` | `0.11988` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `Curv_over_ExprPlusEnt_M3_minus_M1` | `+0.00021` | `[-0.00726, +0.00742]` | `3/5` (comp `2`, worst `-0.01024`) | `0.95305` | `0.97303` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `Ent_over_ExprPlusCurv_M3_minus_M2` | `+0.00105` | `[-0.00628, +0.00883]` | `3/5` (comp `2`, worst `-0.01280`) | `0.82318` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `Curv_vs_Ent_HeadToHead_M2_minus_M1` | `-0.00083` | `[-0.01159, +0.01017]` | `2/5` (comp `3`, worst `-0.01186`) | `0.87113` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `Curv_over_Expr_M2_minus_M0` | `+0.00490` | `[-0.00793, +0.01837]` | `4/5` (comp `1`, worst `-0.02020`) | `0.48152` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_FGA` | `Ent_over_Expr_M1_minus_M0` | `+0.00573` | `[-0.00674, +0.01918]` | `4/5` (comp `1`, worst `-0.03185`) | `0.39760` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Curv_over_ExprPlusEnt_M3_minus_M1` | `+0.00110` | `[-0.00699, +0.00889]` | `4/5` (comp `1`, worst `-0.01244`) | `0.77323` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Ent_over_ExprPlusCurv_M3_minus_M2` | `-0.00026` | `[-0.00579, +0.00486]` | `2/5` (comp `3`, worst `-0.01860`) | `0.86314` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Curv_vs_Ent_HeadToHead_M2_minus_M1` | `+0.00135` | `[-0.00695, +0.01028]` | `3/5` (comp `2`, worst `-0.01196`) | `0.74525` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Curv_over_Expr_M2_minus_M0` | `-0.00055` | `[-0.00877, +0.00754]` | `3/5` (comp `2`, worst `-0.02593`) | `0.86713` | `0.96792` | NULL (`q>=0.05`) |
| `CCLE_LuminalMetab_6g` | `Ent_over_Expr_M1_minus_M0` | `-0.00191` | `[-0.00544, +0.00169]` | `2/5` (comp `3`, worst `-0.01397`) | `0.26174` | `0.96792` | NULL (`q>=0.05`) |

## Part B1 Falsifiable Checks (`8/8` PASS) & Part B2 Symbolic Identities (`8/8` SymPy/Z3, `counted_in_falsifiable_tally = False`)

- `F1` (`all_40_genes_100pct_present_and_disjoint_target_6g_zero_overlap`): **PASS** — `genes40=40, overlap_target6g=0, overlap_pool=0, pool_size=406`
- `F2` (`decile_expression_matching_and_fixed_156_edges_all_5_cohorts`): **PASS** — `max_expr_match_diff_sd=0.1624 (raw=0.3990), edges=[156]*5`
- `F3` (`gtex_strict_52_native_vs_2_cultured_separation`): **PASS** — `native=52, cultured=2`
- `F4` (`cbioportal_clinical_pagination_non_truncated_15_3`): **PASS** — `metabric_rows=51528, pages=6, ccle_rows=40978`
- `F5` (`ccle_out_of_lineage_cv_strict_zero_lineage_overlap`): **PASS** — `lineage_overlaps=0, n_oos_targets=4`
- `F6` (`anti_duplicate_summary_rows_check_24_1`): **PASS** — `checked=51, violations=0`
- `F7` (`psv_recomputation_parity_all_35_ranks_from_2500_nulls_24_2`): **PASS** — `rank_mismatches=0, disk_null_rows=2500`
- `F8` (`zero_library_warnings_and_2500_null_rows_stored`): **PASS** — `warnings=0, null_rows=2500`
- **Part B2 SymPy/Z3 Symbolic Identities (`8/8` PASS, `counted_in_falsifiable_tally = False`):** `S1:Global_Transitivity_CompleteGraph_Equals_1(SymPy)=PASS`, `S2:OLS_Clustering_Residual_Orthogonal_To_Constant_And_C(SymPy)=PASS`, `S3:Forman2_Minus_Forman1_Equals_3Triangles(SymPy)=PASS`, `S4:Empirical_P_Floor_B500_Strictly_Tighter_Than_B200(SymPy)=PASS`, `S5:BalancedForman_Tree_NonPositive_All_Deg_Ge_2(Z3)=PASS`, `S6:BalancedForman_Monotone_In_Triangles(Z3)=PASS`, `S7:OllivierRicci_Bounded_Minus2_To_1(Z3)=PASS`, `S8:Sample_Edge_Weight_Strictly_Positive_Bounded(Z3)=PASS`

## Opposite findings & limitations

- **Clustering explains a large fraction of raw curvature variance (`26-1`):** Across the `500` clustering-preserving random 40-gene co-expression graphs, null `R²(C)` is high for `bfrc_mean` and `orc_mean`, and once OLS-residualized on global transitivity `C`, `ORC_resid_on_C` clears `q_BH < 0.05` in **`1/5`** cohorts and `BF_resid_on_C` in **`3/5`** cohorts (honestly showing which cohorts retain non-triangle curvature signal vs pure clustering).
- **Modest or null incremental OOS prediction lift over raw 40-gene expression (`26-1`):** Across the `4` disjoint held-out targets (`METABRIC` patient CV + `CCLE` out-of-lineage CV), `M3 - M1` (adding sample curvature on top of `40`-gene expression + entropy) achieves median OOF `Δρ = +0.00052` (`0/4` positive at `q_BH < 0.05`), confirming that single-sample global graph-summary scalars provide little or no incremental predictive power beyond the 40 underlying gene expressions themselves in linear Ridge models.
- **Empirical `p`-floor (`26-2`) & pool scope:** Even at `B = 500`, any metric ranking `#1/501` is floor-limited at `p <= 0.001996`; graded separation between competing `#1/501` metrics requires larger `B` or direct held-out prediction (Part B). Furthermore, the background pool (`406` complete protein-coding genes present across all `5` platforms) is a deterministic subset of the full ~19,000-gene human protein-coding transcriptome.

## Rule commit seen

- `Rule commit seen: 0b9058163272ee9a060d48a5626347ea266db8c0`

## Files opened

- `results/review-feedback/FEEDBACK-REV-2026-12-06-04.md`
- `results/ext_d155_molecular_ricci_vs_entropy_200_null.json`
- `results/ext_d155_molecular_ricci_vs_entropy_200_null_facts.md`
- `results/ext_d150_crosscohort_scale_shift_and_200_random_null.json`
- `results/ext_d150_crosscohort_scale_shift_and_200_random_null_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`

## Search record

- Queried live public cBioPortal REST API (`brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`, `ccle_broad_2019`, including paginated `PATIENT` clinical fetch `pageSize=10000` and `SAMPLE` clinical attributes `NPI`, `FRACTION_GENOME_ALTERED`, `LINEAGE`) and GTEx Portal API v2 (`gtex_v8` median TPM across `52` native organs + `2` cultured lines) with `User-Agent: Python-urllib/3.11`, `PYTHONHASHSEED = 0`, `seed = 202612158`. No off-main files listed under `Files opened`.

## Exploratory

- All outputs in `results/ext_d158_*` are `not human-checked` research-only exploratory outputs (`psv_row_count = 2573`, `library_warnings_captured = 0`, `script_sha256 = 6543ac2b00b7efca10a17256485fc5f716d273ae02abd88a02193fbfd31739cd`).

## Corrections after review (REV-2026-12-06-06)

Reviewer: a language model (Claude), not a human. Gate: `FORM OK`; writer self-check `0` blocking, `0` warnings. The package opens with `Feedback read: REV-2026-12-06-04` and acts on the instructions it names.

- **Recomputed from the PSV (exact):** `METABRIC_BRCA` `orc_mean` observed `+0.18302`, null median `+0.14209`, rank `#26/501` (`p = 0.051896`); `bfrc_mean` rank `#2/501`; `frc2_mean` `#8/501`; `clustering_c` `#18/501`; `s_vn_entropy` `#213/501`; `CPTAC_LUAD` `orc_mean` rank `#1/501` (`p <= 0.001996`). `500` draws per cohort and `2,500` in total are in the PSV. The live cohort sizes (`1980`, `110`, `140`) were confirmed at source last round. Not re-run: the null generation and the out-of-fold models.
- **`26-1` and `26-2` are answered, and the answer is mostly a null.** Once the null keeps the clustering, `orc_mean` on `METABRIC` no longer beats it (`q_BH = 0.09082`) and entropy is nowhere near (`#213/501`). Read the `PASS` rows as differences from random gene sets, not as curvature beating entropy; the incremental out-of-fold contrasts of Part B are the test of that and move the held-out `ρ` by hundredths at most.
- **The closure of the flat 5-gene axis family** is a statement by the writer; the owner's decision on that family is not implied.
