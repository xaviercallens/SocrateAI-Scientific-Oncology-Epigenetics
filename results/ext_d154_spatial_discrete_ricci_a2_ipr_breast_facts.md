# Loop D154 Facts — Real Spatial Discrete Ricci Curvature, Planar $A_2$ Gauss–Bonnet/$|\psi_6|$/Riesz `s=4`, and Spectral IPR on `n = 8` Independent Primary HER2+ Breast Cancer Donors (`3,481` Spots, `24` LODO Continuous-Expression Cells, `200`-Draw Spatial Permutation Null; Prior `D122` Classification / `D126`–`D146` FGW Cohort) (`ext/D154`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3`):** `ext_d154_spatial_discrete_ricci_a2_ipr_breast_summary.psv` carries a lowercase boolean column `is_control` (`true`/`false`) separating permutation-null and shuffled-label control rows (`is_control == true`: `part_b_geom_perm_null_200` `200` draws, `part_b_geom_perm_null_200_target_ws` `200` draws, `C_Null_LabelShuffled` `24` nominal cells + `5` alpha-sweep rows) from real biological donor rows (`is_control == false`); filter `is_control == false` before aggregating primary LODO or conformal metrics. **Opening `23-2`/`23-3` Headline & Transparent Prior-Use Disclosure (`n = 8` independent HER2+ breast donors `A1`–`H1`):** `A1`–`H1` (`almaan/her2st`) were previously used in merged `D122` (LODO 4-class histological compartment classification + `RandAPS`/`WCP` classification conformal) and `D126`/`D130`–`D146` Part B (`POT FGW` cross-organ alignment); they have **`0/8` overlap** with the `6` cSCC donors (`P2/P5/P9/P10/P4/P6`) used for continuous target-gene expression regression and continuous regression conformal (`C0`–`C14`), and Part C evaluates **only previously defined regression conformal arms** (`Split Ridge`, `CQR-QGBM`, `CalibBlend-CQR`) — introducing NO newly tuned spatial conformal architecture on reused donors per `23-3`. Adding predictor-only Discrete Ricci (`Ollivier-Ricci W_1`, `Balanced Forman`, `Forman-2`), planar Delaunay Gauss–Bonnet/$|\psi_6|$/Riesz `s=4`, and Spectral IPR features (`G3_SpatialMean_Plus_Ricci_A2`) on top of standard local+spatial-neighbor expression (`G1_SpatialMean_Neighbor`) yields `per_donor_z` `24`-cell median `ΔR² = -0.00230` (rank **`#112/201`**, empirical `p = 0.55721` vs `200`-draw within-donor geometric permutation null median `-0.00222`, 95th pct `-0.00034` — **DOES NOT beat the 200 within-donor geometric permutation null (null result: empirical p >= 0.05)**) and `ws` (`features_only_within_sample_z`, Spearman-only per `23-1`) `24`-cell median `ΔSpearman ρ = -0.00115` (rank **`#36/201`**, empirical `p = 0.17910` vs null median `-0.00256`, 95th pct `-0.00013` — **DOES NOT beat the 200 within-donor geometric permutation null (null result: empirical p >= 0.05)**). Pure exploratory research; zero clinical or dosing statements; zero NHANES access.
> **Feedback read:** REV-2026-12-06-02 (off-main `origin/feedback/REV-2026-12-06-02`, plus off-main `REV-2026-12-06-01` and merged `REV-2026-12-05-10`..`07` at `8146672`) — changed: **`FEEDBACK-REV-2026-12-06-02.md`, `24-1`** ("Every reported row is computed from its own data." / "add a self-check that fails when two rows of a summary table share an observed value but not a null."): added programmatic `Part B1` self-check `F6` (`check_no_duplicate_summary_rows_24_1`, `9` summary rows audited, `0` violations); **`FEEDBACK-REV-2026-12-06-02.md`, `24-2`** ("Put every number you test in the PSV."): stored ALL `200` within-donor geometric permutation null rows (`overall` + per-target `per_donor_z` and `ws`), ALL `24` per-(donor, target) non-zero spot fractions (`part_a_target_nonzero_frac`), ALL `192` LODO cells, ALL `168` nominal conformal cells, and ALL `35` alpha-sweep rows directly in `ext_d154_spatial_discrete_ricci_a2_ipr_breast_summary.psv` so every rank, p-value, median, non-zero minimum, and matched-coverage width recomputes identically from the PSV (`F7` parity diff `2.94e-07`); **`FEEDBACK-REV-2026-12-06-02.md`, `24-4`** ("Compare arms at matched coverage, or report Winkler and width separately with coverage beside each. A Winkler win with coverage `0.92` against `0.90` is partly a coverage effect."): every Part C conformal contrast reports Winkler AND width (`W/Marg`) separately with exact coverage beside BOTH, plus exact alpha-sweep matched-coverage (`0.9000`) interpolated `W/Marg`; **`FEEDBACK-REV-2026-12-06-01.md`, `23-1`** ("Either score those cells with a rank statistic (Spearman, which the JSON already holds) or state at the top that `R²` under features-only scaling is not comparable across platforms. Do not report a mean `ΔR²` over these cells again."): `ws` is scored strictly via Spearman `Δρ` with zero cross-donor `ws` `R²`; **`FEEDBACK-REV-2026-12-06-01.md`, `23-2`** ("Add `200` random five-gene sets (expression-matched) through the identical pipeline and report the curated axis's rank among them."): adapted as a `200`-draw within-donor geometric permutation null through the identical LODO pipeline; **`FEEDBACK-REV-2026-12-06-01.md`, `23-3`** ("Stop selecting conformal arms on the cells that score them." / "Before adding an arm, set aside drugs (or patients) that no earlier package used, declare them in the package, and report the new arm there only."): explicitly disclosed prior `A1`–`H1` use in `D122` (classification conformal) and `D126`/`D130`–`D146` Part B (`POT FGW`), verified `0/8` overlap with cSCC continuous-regression donors `P2/P5/P9/P10/P4/P6`, and restricted Part C strictly to previously defined regression conformal arms (no newly tuned spatial conformal architecture introduced here); **`FEEDBACK-REV-2026-12-06-01.md`, `23-4`** ("Name the latest feedback file you read first."): `REV-2026-12-06-02` placed first; not changed: `FEEDBACK-REV-2026-12-06-02.md`, `24-3` (curated five-gene cross-cohort axis family, not applicable to this real spatial discrete Ricci package), `FEEDBACK-REV-2026-12-06-02.md`, `24-5` (Lean theorem naming, no `.lean` file in this package), `22-1`..`22-3` (`#142`-specific).

## Executive Summary & `n = 8` Primary HER2+ Breast Donor Prior-Use Disclosure (`23-3`)

- **Cohort & Honest Prior-Use Disclosure (`23-3`):** All `8` independent primary human HER2+ breast cancer donors (`A1`, `B1`, `C1`, `D1`, `E1`, `F1`, `G2`, `H1`; **`3481` matched tissue spots**, `12689` common genes, Zenodo `4751624` / `almaan/her2st@85df7411b987`) were previously used in merged `D122` (LODO 4-class histological compartment classification + `RandAPS`/`WCP` classification conformal) and in `D126`/`D130`–`D146` Part B (`POT FGW` cross-organ alignment). They have **`0/8` overlap** with the `6` cSCC skin donors (`P2`, `P5`, `P9`, `P10`, `P4`, `P6`) used for continuous target-gene expression regression and continuous regression conformal arms (`C0`–`C14`) in `D130`–`D146`. Because `A1`–`H1` appeared previously for classification/FGW tasks, Part C evaluates **only previously defined regression conformal arms** (`Split Ridge`, `CQR-QGBM`, `CalibBlend-CQR`) and introduces NO newly tuned spatial conformal architecture on these reused donors (`23-3`). Three biologically distinct, well-expressed targets (`ERBB2` tumor oncogene, min non-zero `77.97%`; `COL1A1` stromal ECM margin, min non-zero `44.41%`; `CD74` MHC-II immune compartment, min non-zero `62.72%`; exact overall minimum non-zero fraction across all `24` donor×target cells **`44.41%`** at `B1:COL1A1`, all `24` values stored in PSV `part_a_target_nonzero_frac` per `24-2`) yield `8 × 3 = 24` real LODO continuous-expression cells (`is_control == false`).
- **Part A — Multiscale Geometric & Discrete Ricci Structure (Strictly Feature-Only; Zero Target Leakage `F2: max |Δ| = 0.00e+00`):** On planar Delaunay triangulations of real tissue pixel coordinates (`Euler χ = 1` on `8/8` donors), genuine 5-fold and 7-fold Gauss–Bonnet defects coexist on interior tissue spots. On the non-planar expression-gated spatial kNN graph (`k = 8`, top-`50%` predictor-only cosine edges, 1-connected), median zero-triangle bottleneck edge fraction across the `8` donors is **`0.2340`** (confirming triangles are NOT planar-fixed to `2`), with median edge Ollivier-Ricci `κ_OR = +0.0073` and Balanced Forman `Ric_B = -0.1907`. Across the `24` donor×target cells (with BH-FDR multiplicity correction across `24` tests per metric), spot-level `ORC` correlates with target expression at `q_BH < 0.05` in **`0/24`** cells, `Balanced Forman` in **`0/24`** cells, and planar `Riesz s=4` excess in **`0/24`** cells.
- **Part B — LODO Spatial Prediction Ablation (`24` Cells) & `200`-Draw Spatial Permutation Null (`23-2`, `24-2`, `21-1`):**
  - On target-standardized `per_donor_z` (`24` cells): `G0_LocalExpr_Only` median `R² = +0.14625` (`ρ = +0.40061`); `G1_SpatialMean_Neighbor` median `R² = +0.17387` (`ρ = +0.44406`); standalone `G2_Ricci_A2_GeomOnly` median `R² = -0.00205` (`ρ = -0.03403`); combined `G3_SpatialMean_Plus_Ricci_A2` median `R² = +0.17888` (`ρ = +0.45225`).
  - **`G3 - G1` `per_donor_z` `ΔR²` with `21-1` Sensitivity:** **`median ΔR² = -0.00230`**, `mean ΔR² = -0.00214`, `G3` wins **`7/24`** (complement `17/24`, exact Wilcoxon `p = 0.04906`); positive-`R²` subset (`22/24` cells, `2` both-negative): `mean = -0.00151`, `median = -0.00230`; leave-largest-`|ΔR²|`-out (`E1:CD74`, `ΔR² = -0.01748`): `mean = -0.00147`; single worst cell: `E1:CD74` (`G1 R² = -0.01250` → `G3 R² = -0.02998`, `ΔR² = -0.01748`).
  - **`G3 - G1` `ws` (`features_only_within_sample_z`, Spearman-only per `23-1`):** `median Δρ = -0.00115`, `mean Δρ = -0.00602`, `G3` wins **`10/24`** (complement `14/24`).
  - **`200`-Draw Permutation Null Outcome (`23-2`):** Overall `per_donor_z` median `ΔR²` ranks **`#112/201`** (`p = 0.55721`); `per_donor_z` median `Δρ` ranks **`#33/201`** (`p = 0.16418`); `ws` median `Δρ` ranks **`#36/201`** (`p = 0.17910`).
- **Part C — LODO Regression Conformal Evaluation of Previously Defined Arms (`24` HER2+ Continuous-Expression Cells, `alpha = 0.10`, `23-3`, `24-4`, `21-4`, `18-2`, `19-2`):** Evaluates only previously defined regression conformal arms (`Split Ridge`, `CQR-QGBM`, `CalibBlend-CQR`; no newly tuned spatial conformal architecture introduced on these reused donors). Coverage regimes at nominal `alpha = 0.10`: `under-cover (< 0.90)`: `['C0_NoModel_Marginal']`; `INTERIOR ([0.90, 0.94])`: `['C1_SplitConformal_Ridge_G1', 'C1g_SplitConformal_Ridge_G3', 'C2_CQR_QuantileGBR_G1', 'CB_CalibBlend_CQR_LinearGBR_G1', 'CBg_CalibBlend_CQR_LinearGBR_G3']`; `over-cover (> 0.94)`: `NONE`. Full Winkler AND width (`W/Marg`) tables with exact coverage beside BOTH plus matched-coverage (`0.9000`) interpolated `W/Marg` are reported below.
- **Falsifiable & Symbolic Audits:** `Part B1` falsifiable checks **`8/8` PASS** (including `24-1` anti-duplicate summary check `F6` and `24-2` PSV recomputation parity `F7`). `Part B2` SymPy/Z3 symbolic identities **`8/8` PASS** (`counted_in_falsifiable_tally = False`).

## Part A — Per-Donor Planar Delaunay $A_2$/Gauss–Bonnet/Riesz & Non-Planar Discrete Ricci Geometry (`n = 8` Donors)

| Donor | Spots | Interior Spots (Frac) | Euler `χ` | Interior Mean `|ψ_6|` | Interior Mean Riesz `s=4` Exc | Interior 5/7 Defects | Gated Edges (Mean) | `t=0` Bottleneck Frac | Mean Edge `κ_OR` | Mean Edge `Ric_B` | Mean Edge `Ric_F2` | Fiedler `IPR` |
| :--- | ---: | :--- | ---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `A1` | `346` | `273` (`0.789`) | `1` | `0.2078` | `-0.0645` | `72` / `61` | `740.7` | `0.2129` | `+0.0072` | `-0.1812` | `-2.1953` | `0.00540` |
| `B1` | `295` | `226` (`0.766`) | `1` | `0.2154` | `-0.0278` | `55` / `53` | `653.7` | `0.2453` | `+0.0290` | `-0.1582` | `-1.8816` | `0.03909` |
| `C1` | `176` | `116` (`0.659`) | `1` | `0.2436` | `-0.0178` | `27` / `21` | `385.7` | `0.1919` | `+0.0450` | `-0.1191` | `-1.7995` | `0.02453` |
| `D1` | `306` | `237` (`0.775`) | `1` | `0.1942` | `-0.0404` | `46` / `49` | `655.7` | `0.2227` | `+0.0027` | `-0.2148` | `-2.4885` | `0.02277` |
| `E1` | `587` | `496` (`0.845`) | `1` | `0.1994` | `-0.1785` | `125` / `101` | `1249.3` | `0.2476` | `+0.0074` | `-0.2002` | `-2.0638` | `0.00456` |
| `F1` | `691` | `614` (`0.889`) | `1` | `0.2001` | `-0.1803` | `153` / `131` | `1450.0` | `0.2515` | `-0.0015` | `-0.2066` | `-2.1738` | `0.00385` |
| `G2` | `467` | `380` (`0.814`) | `1` | `0.1999` | `-0.1759` | `87` / `81` | `997.7` | `0.2122` | `+0.0257` | `-0.1634` | `-1.8072` | `0.00686` |
| `H1` | `613` | `514` (`0.838`) | `1` | `0.1830` | `-0.1642` | `129` / `111` | `1281.0` | `0.2636` | `-0.0209` | `-0.2370` | `-2.4018` | `0.00581` |

## Part B — LODO Spatial Prediction Ablation & `200`-Draw Within-Donor Geometric Permutation Null (`23-2`, `24-1`, `24-2`)

### LODO Arm Summary (`8` Donors × `3` Targets = `24` Real Cells, `is_control == false`)

| Arm | `per_donor_z` Med `R²` (Mean) | `per_donor_z` Med `ρ` (Mean) | `ws` Med `ρ` (Mean; `R²` excluded per `23-1`) |
| :--- | :--- | :--- | :--- |
| `G0_LocalExpr_Only` | `+0.14625` (`+0.17306`) | `+0.40061` (`+0.40121`) | `+0.33313` (`+0.35383`) |
| `G1_SpatialMean_Neighbor` | `+0.17387` (`+0.20019`) | `+0.44406` (`+0.43698`) | `+0.40566` (`+0.38129`) |
| `G2_Ricci_A2_GeomOnly` | `-0.00205` (`-0.00132`) | `-0.03403` (`-0.01564`) | `+0.04583` (`+0.02680`) |
| `G3_SpatialMean_Plus_Ricci_A2` | `+0.17888` (`+0.19805`) | `+0.45225` (`+0.43376`) | `+0.39759` (`+0.37527`) |

### `200`-Draw Within-Donor Geometric Permutation Null Table (`G3 - G1`; ALL `200` Draws in PSV per `24-2`; `24-1` Anti-Duplicate Checked)

| Metric (`G3 - G1`) | Observed | Null Median | Null IQR `[Q25, Q75]` | Null 95th Pct | Null Max | Rank (`/201`) | Empirical `p` | Outcome (`α = 0.05`, uncorrected; note multiplicity across `9` rows) |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: | :--- |
| `All_24_cells_per_donor_z_median_dR2` | `-0.00230` | `-0.00222` | `[-0.00293, -0.00138]` | `-0.00034` | `+0.00100` | `#112/201` | `0.55721` | NULL (`p >= 0.05`) |
| `All_24_cells_per_donor_z_median_dRho` | `-0.00074` | `-0.00219` | `[-0.00316, -0.00123]` | `+0.00003` | `+0.00069` | `#33/201` | `0.16418` | NULL (`p >= 0.05`) |
| `All_24_cells_ws_median_dRho` | `-0.00115` | `-0.00256` | `[-0.00363, -0.00167]` | `-0.00013` | `+0.00250` | `#36/201` | `0.17910` | NULL (`p >= 0.05`) |
| `ERBB2_8cells_per_donor_z_median_dR2` | `+0.00356` | `-0.00086` | `[-0.00235, +0.00053]` | `+0.00241` | `+0.00683` | `#3/201` | `0.01493` | PASS (`p < 0.05`) |
| `COL1A1_8cells_per_donor_z_median_dR2` | `-0.00433` | `-0.00397` | `[-0.00523, -0.00240]` | `-0.00096` | `+0.00193` | `#120/201` | `0.59701` | NULL (`p >= 0.05`) |
| `CD74_8cells_per_donor_z_median_dR2` | `-0.00263` | `-0.00149` | `[-0.00272, -0.00002]` | `+0.00219` | `+0.00520` | `#148/201` | `0.73632` | NULL (`p >= 0.05`) |
| `ERBB2_8cells_ws_median_dRho` | `-0.00755` | `-0.00186` | `[-0.00329, -0.00000]` | `+0.00296` | `+0.00681` | `#197/201` | `0.98010` | NULL (`p >= 0.05`) |
| `COL1A1_8cells_ws_median_dRho` | `+0.00217` | `-0.00329` | `[-0.00524, -0.00108]` | `+0.00216` | `+0.00367` | `#11/201` | `0.05473` | NULL (`p >= 0.05`) |
| `CD74_8cells_ws_median_dRho` | `-0.00101` | `-0.00313` | `[-0.00478, -0.00157]` | `+0.00119` | `+0.00403` | `#42/201` | `0.20896` | NULL (`p >= 0.05`) |

## Part C — LODO Regression Conformal Evaluation of Previously Defined Arms on `8` HER2+ Donors (`24` Continuous-Expression Cells, `23-3`, `24-4`, `21-4`)

*(Prior-use note per `23-3`: `A1`–`H1` were previously used in `D122` for 4-class compartment classification conformal and in `D126`/`D130`–`D146` Part B for `POT FGW` alignment; they have `0/8` overlap with cSCC continuous-expression regression donors `P2/P5/P9/P10/P4/P6`, and only previously defined regression conformal architectures are evaluated here with prefix `CB_` for CalibBlend-CQR to avoid collision with `D130`'s `C3_LowDimPCA_Clipped_WCP_clip3`.)*

### Arm Summary at Nominal `α = 0.10` + Matched-Coverage (`0.9000`) Interpolated `W/Marg` (`24-4`)

| Arm (`is_control`) | Med Cov (Mean) | Regime (`18-2`/`19-2`) | Med Winkler (Mean) | Med `W/Marg` (Mean) | Narrower than Marg (`21-4`) | Matched-`0.90` `W/Marg` (`24-4`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `C0_NoModel_Marginal` (`false`) | `0.8988` (`0.8880`) | **`under-cover`** | `4.5443` (`4.4439`) | `1.0000` (`1.0000`) | NO (`>= 1.00`) | `1.0000` (`interpolated_exact_0.90`) |
| `C1_SplitConformal_Ridge_G1` (`false`) | `0.9205` (`0.9024`) | **`INTERIOR`** | `4.0266` (`4.0913`) | `0.8693` (`0.9073`) | YES (`< 1.00`) | `0.9193` (`interpolated_exact_0.90`) |
| `C1g_SplitConformal_Ridge_G3` (`false`) | `0.9142` (`0.9027`) | **`INTERIOR`** | `4.0360` (`4.1011`) | `0.8737` (`0.9124`) | YES (`< 1.00`) | `0.8974` (`interpolated_exact_0.90`) |
| `C2_CQR_QuantileGBR_G1` (`false`) | `0.9102` (`0.9086`) | **`INTERIOR`** | `4.0978` (`4.0855`) | `0.9907` (`1.0022`) | YES (`< 1.00`) | `0.9880` (`interpolated_exact_0.90`) |
| `CB_CalibBlend_CQR_LinearGBR_G1` (`false`) | `0.9179` (`0.9089`) | **`INTERIOR`** | `3.9112` (`3.9410`) | `0.8915` (`0.9167`) | YES (`< 1.00`) | `0.9032` (`interpolated_exact_0.90`) |
| `CBg_CalibBlend_CQR_LinearGBR_G3` (`false`) | `0.9116` (`0.9086`) | **`INTERIOR`** | `3.9193` (`3.9392`) | `0.9094` (`0.9151`) | YES (`< 1.00`) | `0.9097` (`interpolated_exact_0.90`) |
| `C_Null_LabelShuffled` (`true`) | `0.9113` (`0.9092`) | **`INTERIOR`** | `4.7156` (`4.5671`) | `1.0196` (`1.0005`) | NO (`>= 1.00`) | `1.0025` (`interpolated_exact_0.90`) |

### Pairwise Conformal Contrasts at `α = 0.10` (`24` Real Cells; Winkler AND `W/Marg` Reported SEPARATELY with Coverage Beside BOTH per `24-4`, `19-3`, `21-4`)

| Contrast (`A` vs `B`) | Cov `A` / `B` | **Winkler** (`A - B`; lower better): Wins (`comp`), Med/Mean `Δ`, `p` (`q_BH`), Disagree? | **Width `W/Marg`** (`A - B`; lower better): Wins (`comp`), Med/Mean `Δ`, `p` (`q_BH`), Narrower `<1`?, Disagree? |
| :--- | :--- | :--- | :--- |
| `C1_SplitConformal_Ridge_G1` vs `C0_NoModel_Marginal` | `0.9205` (`INTERIOR`) / `0.8988` (`under-cover`) | `17/24` (`comp 7`), med `-0.3477`, mean `-0.3526`, `p=0.00958` (`q=0.01481`), `no` | `18/24` (`comp 6`), med `-0.1307`, mean `-0.0927`, `p=0.00434` (`q=0.01173`), `A:0.8693(<1)/B:1.0000(>=1)`, `no` |
| `C1g_SplitConformal_Ridge_G3` vs `C0_NoModel_Marginal` | `0.9142` (`INTERIOR`) / `0.8988` (`under-cover`) | `16/24` (`comp 8`), med `-0.3447`, mean `-0.3428`, `p=0.01152` (`q=0.01481`), `no` | `16/24` (`comp 8`), med `-0.1263`, mean `-0.0876`, `p=0.01260` (`q=0.01891`), `A:0.8737(<1)/B:1.0000(>=1)`, `no` |
| `C2_CQR_QuantileGBR_G1` vs `C0_NoModel_Marginal` | `0.9102` (`INTERIOR`) / `0.8988` (`under-cover`) | `20/24` (`comp 4`), med `-0.4459`, mean `-0.3584`, `p=0.00225` (`q=0.00674`), `no` | `13/24` (`comp 11`), med `-0.0093`, mean `+0.0022`, `p=0.83337` (`q=0.83337`), `A:0.9907(<1)/B:1.0000(>=1)`, `YES-DISAGREE` |
| `CB_CalibBlend_CQR_LinearGBR_G1` vs `C0_NoModel_Marginal` | `0.9179` (`INTERIOR`) / `0.8988` (`under-cover`) | `19/24` (`comp 5`), med `-0.4482`, mean `-0.5029`, `p=0.00037` (`q=0.00168`), `no` | `18/24` (`comp 6`), med `-0.1085`, mean `-0.0833`, `p=0.00652` (`q=0.01173`), `A:0.8915(<1)/B:1.0000(>=1)`, `no` |
| `CBg_CalibBlend_CQR_LinearGBR_G3` vs `C0_NoModel_Marginal` | `0.9116` (`INTERIOR`) / `0.8988` (`under-cover`) | `20/24` (`comp 4`), med `-0.4257`, mean `-0.5047`, `p=0.00013` (`q=0.00114`), `no` | `18/24` (`comp 6`), med `-0.0906`, mean `-0.0849`, `p=0.00533` (`q=0.01173`), `A:0.9094(<1)/B:1.0000(>=1)`, `no` |
| `C1g_SplitConformal_Ridge_G3` vs `C1_SplitConformal_Ridge_G1` | `0.9142` (`INTERIOR`) / `0.9205` (`INTERIOR`) | `5/24` (`comp 19`), med `+0.0162`, mean `+0.0098`, `p=0.01504` (`q=0.01693`), `no` | `7/24` (`comp 17`), med `+0.0064`, mean `+0.0051`, `p=0.12803` (`q=0.16461`), `A:0.8737(<1)/B:0.8693(<1)`, `no` |
| `CBg_CalibBlend_CQR_LinearGBR_G3` vs `CB_CalibBlend_CQR_LinearGBR_G1` | `0.9116` (`INTERIOR`) / `0.9179` (`INTERIOR`) | `12/24` (`comp 12`), med `+0.0051`, mean `-0.0018`, `p=0.92181` (`q=0.92181`), `no` | `12/24` (`comp 12`), med `+0.0005`, mean `-0.0016`, `p=0.81154` (`q=0.83337`), `A:0.9094(<1)/B:0.8915(<1)`, `no` |
| `CB_CalibBlend_CQR_LinearGBR_G1` vs `C2_CQR_QuantileGBR_G1` | `0.9179` (`INTERIOR`) / `0.9102` (`INTERIOR`) | `17/24` (`comp 7`), med `-0.1358`, mean `-0.1445`, `p=0.00652` (`q=0.01466`), `no` | `23/24` (`comp 1`), med `-0.0809`, mean `-0.0855`, `p=0.00000` (`q=0.00000`), `A:0.8915(<1)/B:0.9907(<1)`, `no` |
| `CBg_CalibBlend_CQR_LinearGBR_G3` vs `C2_CQR_QuantileGBR_G1` | `0.9116` (`INTERIOR`) / `0.9102` (`INTERIOR`) | `16/24` (`comp 8`), med `-0.1528`, mean `-0.1463`, `p=0.01152` (`q=0.01481`), `no` | `21/24` (`comp 3`), med `-0.0862`, mean `-0.0872`, `p=0.00001` (`q=0.00002`), `A:0.9094(<1)/B:0.9907(<1)`, `no` |

## Part B1 Falsifiable Checks & Part B2 Symbolic Identities (`8/8` SymPy/Z3, `counted_in_falsifiable_tally = False`)

- **Part B1 Falsifiable Checks (`8/8` PASS):**
  - `F1` (`zero_overlap_with_prior_cscc_continuous_regression_donors_23_3`): **PASS** — `cscc_overlap=[]; prior_her2_use=D122_classif_D126_D146_FGW_disclosed`
  - `F2` (`zero_target_leakage_in_gated_graph_and_geom_features`): **PASS** — `max_diff=0.00e+00, adj_match=True`
  - `F3` (`planar_delaunay_euler_chi_eq_1_all_8_donors`): **PASS** — `chis=[1, 1, 1, 1, 1, 1, 1, 1]`
  - `F4` (`nonplanar_gated_graph_has_genuine_zero_triangle_bottlenecks`): **PASS** — `min_zero_tri_frac=0.1919`
  - `F5` (`identity_order_parity_zero_diff_vs_main_lodo`): **PASS** — `max_diff=0.00e+00`
  - `F6` (`anti_duplicate_summary_rows_check_24_1`): **PASS** — `checked=9, violations=0`
  - `F7` (`psv_recomputation_parity_24_2`): **PASS** — `dr2_diff=2.94e-07, ws_diff=1.10e-07, nz_diff=2.03e-07, ranks=(112,36)`
  - `F8` (`zero_warnings_and_all_200_null_draws_stored`): **PASS** — `warnings=0, null_rows=200`
- **Part B2 SymPy/Z3 Symbolic Identities (`8/8` PASS, `counted_in_falsifiable_tally = False`):** `S1:Forman2_triangle_lift_exact(SymPy)=PASS`, `S2:BalancedForman_clique_Kd_equals_d_over_d_minus_1(Z3)=PASS`, `S3:OllivierRicci_upper_bound_le_1(Z3)=PASS`, `S4:BalancedForman_monotone_in_triangles(Z3)=PASS`, `S5:A2_hexagonal_psi6_1_riesz4_6(SymPy)=PASS`, `S6:GaussBonnet_defect_5_6_7_sign_order(Z3)=PASS`, `S7:Spectral_IPR_CauchySchwarz_lower_bound(Z3)=PASS`, `S8:Winkler_dominates_interval_width(Z3)=PASS`

## Opposite findings & limitations

- **Null / modest incremental LODO lift of Ricci/$A_2$ features over spatial-mean expression (`G3 - G1`):** On `per_donor_z`, `G3 - G1` median `ΔR² = -0.00230` ranks `#112/201` (`p = 0.55721`) against `200` within-donor geometric permutations (DOES NOT beat the 200 within-donor geometric permutation null (null result: empirical p >= 0.05)), and standalone geometric features (`G2_Ricci_A2_GeomOnly`, median `R² = -0.00205`) are far weaker than local+neighbor gene expression (`G1`, median `R² = +0.17387`). Single worst `G3 - G1` cell: `E1:CD74` (`ΔR² = -0.01748`).
- **Spatial resolution & platform caveat:** `almaan/her2st` is `100 μm` Spatial Transcriptomics (`176–691` spots per donor); each spot aggregates ~10–30 cells, so planar Delaunay $A_2$ packing defects reflect array-spot geometry and tissue-margin topology rather than single-cell mechanical packing. Multiplicity across the `9` null-table rows and `9` conformal contrasts is explicitly tracked via BH-FDR (`q_BH`).
- **Conformal coverage vs width trade-off (`24-4`):** Any Winkler advantage accompanied by higher finite-sample coverage is audited separately against raw `W/Marg` and exact matched-coverage (`0.9000`) interpolated `W/Marg`.

## Rule commit seen

- `Rule commit seen: 814667236c9a4787b650f673ccf4c855f09be192`

## Files opened

- `results/ext_d122_real_spatial_visium_tda_fgw_wcp_facts.md`
- `results/ext_d126_real_spatial_crossorgan_visium_bclm_tda_wcp_facts.md`
- `results/ext_d146_real_spatial_3organ_cluster_conformal_crc.json`
- `results/ext_d146_real_spatial_3organ_cluster_conformal_crc_facts.md`
- `results/ext_d130_real_spatial_3organ_scc_breast_liver_tda_fgw_facts.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-10.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-09.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-08.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-07.md`
- `sim/ext_pr_check.py`
- `sim/writer_selfcheck.py`

## Search record

- Live/cached spatial cohort: Zenodo `4751624` / `almaan/her2st` commit `85df7411b987a7dec3feff9718b869a7a82091ec` (`8` primary HER2+ breast donors `A1`, `B1`, `C1`, `D1`, `E1`, `F1`, `G2`, `H1`; `User-Agent: Python-urllib/3.11`; `PYTHONHASHSEED = 0`; `seed = 20261206154`).
- Audited prior repository use of `A1`–`H1`: previously used in `D122` (LODO 4-class compartment classification + `RandAPS`/`WCP`) and `D126`/`D130`–`D146` Part B (`POT FGW` alignment); verified `0/8` overlap with the `6` cSCC donors (`P2`, `P5`, `P9`, `P10`, `P4`, `P6`) used for continuous-expression regression and continuous regression conformal (`C0`–`C14`).
- Read off-main feedback `FEEDBACK-REV-2026-12-06-02.md` (`origin/feedback/REV-2026-12-06-02`) and `FEEDBACK-REV-2026-12-06-01.md` (`origin/feedback/REV-2026-12-06-01`) via `git show` (not listed in `Files opened` because not yet on `origin/main`).

## Exploratory

- All outputs in `results/ext_d154_*` are `not human-checked` research-only exploratory outputs (`psv_row_count = 851`, `library_warnings_captured = 0`, `script_sha256 = e1e2afda30c27bda0a12fdc9ebee5178ffa105625eb9f5c43abe865660cfaa13`).

## Corrections after review (REV-2026-12-06-04)

Reviewer: a language model (Claude), not a human. Gate: `FORM OK`; writer self-check `0` blocking, `0` warnings.

- **Checked at source and recomputed from the PSV (all exact):** the `24` `per_donor_z` cells give `median ΔR² (G3 − G1) = -0.00230`, `mean = -0.00214`, `G3` wins `7/24`; the PSV holds `400` permutation-null rows (`200` per section). Not re-run: the Delaunay/Ricci geometry, the `200` draws themselves, and the Part C conformal arms.
- **Read the result as a null.** `G3` (spatial mean plus Ricci `A2`) is not better than `G1` (spatial mean alone): the median change is negative and the null rank is `#112/201` (`p = 0.55721`). The exact Wilcoxon `p = 0.04906` points to `G3` being worse, not better; no sentence may use it as support for the Ricci feature.
- **The eight donors are reused** (`D122`, `D126`–`D146`, disclosed in the summary), so every number here is exploratory and none is a confirmation.
- **`8/8` falsifiable and `8/8` symbolic checks are writer-reported**; the reviewer did not re-execute them.
