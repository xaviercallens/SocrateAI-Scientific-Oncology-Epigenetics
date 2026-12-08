Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-08
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-08-12 (also acknowledging REV-2026-12-08-11, REV-2026-12-08-10, and REV-2026-12-08-09)

**Zero of `3` zero-leakage recalibration arms beat `Base_Simple_Fine` or `v4_Gated_Support_Mod` on multiclass Brier after BH-FDR (`0/3` Wilcoxon and `0/3` matched-null at `q_3 <= 0.05`), with the same-data `B = 200` genomic-shuffle null retaining `184.8%` of `v4_Gated_Shrink25`'s Brier reduction (`28.6%` of its within-primary AUROC gain over `0.50`) across `n = 1,088` non-MSK patients (`3` institutions).** Even fixed attenuation `v4_Gated_Shrink25`'s `-0.00325` pooled Murphy Reliability drop (`Brier = 0.64937` vs `Base_Simple_Fine` `0.64965`) has `58.9%` matched-null share (`emp_p = 0.124`, remaining null against shuffled genomics), while source-only `T_MSK = 1.0020` leaves Reliability flat (`-0.00012`) and `v4_Gated_LOIO_Calib` worsens Brier to `0.65286`.

# Loop D216 Facts — Cross-Institution Reliability Recalibration Audit of OrgaGemma v4 Across 3 Non-MSK Cohorts (`n = 1,088`) (`ext/D216`)

## Search record

### 1. Study Design, Exact `D212` Parity, & Same-Data Matched-Null Disclosure (`12-4`)

Building directly on merged `D212` (`origin/main @ 8e9751a`, Track B shared covariates, `0` imputed features, `0` MSK patient overlap), we evaluate `3` pre-specified zero-leakage recalibration arms plus `2` shrinkage sensitivities on the exact same `n = 1,088` institution-external non-MSK patients (`MET500` `n = 360`, `POG570` `n = 344`, `prad_su2c_2019` `n = 384`; independent statistical unit = `1` unique metastatic biopsy per patient, `n_eff = n = 1,088`) using source `MSK-MET` (`n = 8,031`, `50` fine subtypes) models held fixed. Exact `D212` baseline parity is reproduced to `< 1e-10`: pooled `Base_Simple_Fine` Brier `0.649652` (`Res = 0.110336`, `Rel = 0.046219`) vs uncalibrated `v4_Gated_Support_Mod` Brier `0.651312` (`+0.001660`, `Delta_Res = +0.002531`, `Delta_Rel = +0.005543`, `2.19x` Resolution gain) and `v4_Raw` Brier `0.655412`, with exact Murphy identity error `< 1e-12` on every model and cohort.

- **Same-Data Matched-Null Status (`12-4`):** (i) Merged PR `#285`'s `MSK-MET` internal hold-out within-primary AUROC gain (`+0.0418`) had **no matched null run on the MSK-MET data**; merged `D212` supplied the non-MSK within-primary null (`34.1%` null share for `v4_Gated_Support_Mod`, `0/7` primary `q_7 <= 0.05`). (ii) Merged `D212`'s positive histological subtype Brier gain (`Base_Simple_Fine - Coarse_Primary_Only = -0.00939`) **had a `B = 200` subtype-permuted null run on the same `n = 1,088` non-MSK data** (`p = 0.00498`). (iii) **Every `D216` recalibration contrast (`db_gated`, `db_base`, `drel_gated`, `wp_auc`) has its own `B = 200` within-`(cohort, fine_subtype)` genomic-shuffle matched null run on the exact same `n = 1,088` non-MSK data** (holding `Base_Simple_Fine` identical and refitting LOIO `(T_c, w_c)` inside each null draw!).
- **Secondary Within-Primary AUROC Baseline & `m = 3` Scope Clarification (`12-4`):** For pooled secondary within-primary AUROC (`v4_Gated_Shrink25` `0.57685` vs shuffled-genomic null `0.52199`), **(i)** the `28.6%` null share (`(0.52199 - 0.50) / (0.57685 - 0.50)`) is measured relative to `0.50000` (`Coarse_Primary_Only`), whereas relative to `Base_Simple_Fine` (`0.52265`) shuffled genomics already matches `Base_Simple_Fine` (`-1.2%`), and **(ii)** the recalibration AUROC delta `+0.00988` (`v4_Gated_Shrink25` vs `v4_Gated_Support_Mod` `0.56698`) has **no separate matched-null p-value** (`v4_Gated_Shrink25` inherits `D212`'s `4/201` rank, moving from `q_7 = 0.06965` in `D212` to `q_3 = 0.02985` here only because the `m = 3` family is narrower and correlated; across all `4` scopes × `3` arms, `0/12` pass at `min q_12 = 0.06633`).
- **PSV Filter & Multiplicity Summary (`21-3`, `24-2`, `13-21`):** `ext_d216_orgagemma_v4_cross_institution_recalibration_summary.psv` holds `12190` data rows (`990` primary `is_control == false`, `11200` matched-null draws `is_control == true` across `14` scope-arm pairs × `4` metrics [`db_gated`, `db_base`, `drel_gated`, `wp_auc`] × `B = 200` = `56` control blocks; `0` degenerate draws, `0` duplicate keys, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. BH-FDR multiplicity control is applied across the primary `m = 3` recalibration family on pooled non-MSK (`q_3`) against BOTH `v4_Gated_Support_Mod` and `Base_Simple_Fine`, plus `m = 12` across all `4` scopes × `3` primary arms: on pooled Brier and Reliability, `0/3` pass `q_3 <= 0.05` (Wilcoxon or matched-null); across per-cohort `m = 12` Wilcoxon contrasts vs `v4_Gated_Support_Mod`, `0/12` show significant Brier improvement while `1/12` (`pog570_bcgsc_2020 v4_Gated_TempMSK__vs_gated`) reaches **`q_12 = 0.006976 <= 0.05`** significant Brier *degradation* (`Delta_Brier = +0.000096`), and vs `Base_Simple_Fine` `0/12` pass (`min q_12 = 0.105890`). Across all `56` (`14 × 4`) empirical permutation p-values, `0/56` sit on the `1/201 = 0.00498` floor.

## Feedback Addressed

- **`12-1` (Mark `D208` Pillar 1 as Superseded):** Honored. Whenever `D208`'s spatial GeoMx curvature finding is referenced, it is superseded by merged `D210`, which showed it does not hold at the patient level (`M = 34` patients, Kish `n_eff_kish = 26.18` of `567` ROIs, `0/4` patient-level tests passing BH-FDR).
- **`12-2` (`D211` Closes Public-cBioPortal Methylation Line Only):** Honored. `D211` closed only the public-cBioPortal regulatory-region methylation line (`0/13` raw probes, `0/13` single-tumor `n >= 400`); GEO and controlled-access cohorts were not searched, and reopening requires a named `n >= 400` cohort with a preflight first (`07-4`). `D216` opens zero methylation panels.
- **`12-3` / `09-3` (Two-Sentence First Paragraph):** Directly fixed. The opening paragraph immediately after the header is strictly two short crisp sentences carrying the BH-FDR outcome, Brier and Reliability matched-null shares (`%`), primary sample size (`n = 1,088` across `3` non-MSK institutions), and exact Murphy Reliability-vs-Resolution mechanism.
- **`12-4` (One Null Per Positive Result on Same Data):** Directly enforced. Same-data matched-null status is explicitly stated for `#285` (no MSK null), `D212` `Base_Simple_Fine` (`B = 200` null on same non-MSK data), and every `D216` recalibration arm across all `4` metrics (`db_gated`, `db_base`, `drel_gated`, `wp_auc`), alongside the explicit `0.50` vs `Base_Simple_Fine` AUROC null-share baseline disclosure.
- **`12-5` (Answer Round `REV-2026-12-08-12`):** Answered directly in the `> **Feedback read:** REV-2026-12-08-12` header and item-by-item above.
- **`11-2`, `10-2`, `09-1`, & `09-5`:** Acknowledged that CellGemma HepG2 ended in FAIL (not confirmed); `D216` is **100% CPU-only** (`runtime = 74.78s`, zero GPU queue collision), embeds a standalone **`65`-line (`<= 65`)** read-only verifier running without unmerged helper PRs `#293`/`#294` that directly verifies structured JSON↔PSV parity and all `56` control blocks (`11,200` `is_control=true` rows), and adds zero Lean 4 modules (`09-5` addressed in Lean track).

## Rule commit seen

Rule commit seen: `8e9751a859946090e200193f79c0f55c6601b320`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/check_ledger.py`
- `sim/orgagemma_v4.py`
- `results/ext_d212_orgagemma_v4_within_primary_auroc_non_msk.json`
- `results/ext_d212_orgagemma_v4_within_primary_auroc_non_msk_facts.md`
- `results/ext_d206_orgagemma_v4_institution_external_audit_07_1.json`
- `results/ext_d210_spatial_geomx_patient_clustered_effective_n_09_4.json`
- `results/ext_d211_non_tcga_methylation_line_closure_09_2.json`
- `results/orgagemma_v4_subtype_20261208.json`

### 2. Zero-Leakage Recalibration Parameters (`MSK-MET` Source OOF & Strict `LOIO`)

- **Arm 1 — `v4_Gated_TempMSK` (Source-Only `MSK-MET` 5-Fold OOF Temperature Scaling):** Fitting scalar `T_MSK > 0` strictly on `MSK-MET` (`n = 8,031`) 5-fold OOF predictions minimizing multiclass Brier yields **`T_MSK = 1.001991`** (OOF Brier `0.628395` -> `0.628395`), because `v4_Gated_Support_Mod` was already calibrated internally on `MSK-MET` OOF (`tau_s = 50.0, tau_d = 0.1, lam0 = 0.75`).
- **Arm 2 — `v4_Gated_Shrink25` (Primary Fixed Residual Attenuation `w = 0.25` + Sensitivity Grid `{0.0, 0.25, 0.50, 0.75, 1.0}`):** Zero target fitting; `softmax(log_b + w * Delta_gen)` directly shrinks the gated genomic log-odds residual toward `Base_Simple_Fine` (`w = 0.0`).
- **Arm 3 — `v4_Gated_LOIO_Calib` (Strict Leave-One-Institution-Out `(T_c, w_c)`):** Fit strictly on the other `2` non-MSK cohorts (`0` leakage from held-out institution `c`):

| Held-Out Cohort `c` | Training Cohorts (`n_train`) | Fitted `T_c` | Fitted `w_c` | Training-2 Brier | Held-Out `c` Brier (`LOIO` vs `Base_Simple_Fine`) |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `met500_mich_2017` | `pog570_bcgsc_2020, prad_su2c_2019` (`728`) | `0.898412` | `0.194770` | `0.623638` | `0.700073` vs `0.699156` (`+0.000917`) |
| `pog570_bcgsc_2020` | `met500_mich_2017, prad_su2c_2019` (`744`) | `1.015684` | `0.776756` | `0.675092` | `0.597439` vs `0.590791` (`+0.006648`) |
| `prad_su2c_2019` | `met500_mich_2017, pog570_bcgsc_2020` (`704`) | `0.884383` | `0.000225` | `0.644541` | `0.658247` vs `0.655971` (`+0.002275`) |

### 3. Pooled (`n = 1,088`) & Per-Cohort Exact Murphy/Brier Decomposition Across All 9 Stored Models (`13-21`)

| Scope (`n`) | Model | Brier | Uncertainty | Resolution | Reliability | Within-Bin | ECE (`sum6`) | Within-Prim AUROC | Macro AUROC |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `pooled_3inst_non_msk` (`1088`) | `Coarse_Primary_Only` | `0.659045` | `0.716082` | `0.105326` | `0.048509` | `-0.000220` | `0.397770` | `0.50000` | `0.75170` |
| `pooled_3inst_non_msk` (`1088`) | `Base_Simple_Fine` | `0.649652` | `0.716082` | `0.110336` | `0.046219` | `-0.002313` | `0.384928` | `0.52265` | `0.76161` |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Support_Mod` | `0.651312` | `0.716082` | `0.112867` | `0.051762` | `-0.003665` | `0.410062` | `0.56698` | `0.76604` |
| `pooled_3inst_non_msk` (`1088`) | `v4_Raw` | `0.655412` | `0.716082` | `0.106018` | `0.046769` | `-0.001421` | `0.378255` | `0.58159` | `0.76108` |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_TempMSK` | `0.651337` | `0.716082` | `0.112718` | `0.051645` | `-0.003672` | `0.410193` | `0.56704` | `0.76603` |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Shrink25` | `0.649365` | `0.716082` | `0.112629` | `0.048512` | `-0.002599` | `0.386309` | `0.57685` | `0.76669` |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Shrink50` | `0.649547` | `0.716082` | `0.113322` | `0.049937` | `-0.003150` | `0.397971` | `0.57103` | `0.76685` |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_Shrink75` | `0.650198` | `0.716082` | `0.112020` | `0.051063` | `-0.004927` | `0.407634` | `0.57143` | `0.76653` |
| `pooled_3inst_non_msk` (`1088`) | `v4_Gated_LOIO_Calib` | `0.652860` | `0.716082` | `0.113391` | `0.054131` | `-0.003961` | `0.413930` | `0.57766` | `0.76568` |
| `met500_mich_2017` (`360`) | `Coarse_Primary_Only` | `0.704180` | `0.732593` | `0.098501` | `0.059349` | `+0.010740` | `0.438546` | `0.50000` | `0.72944` |
| `met500_mich_2017` (`360`) | `Base_Simple_Fine` | `0.699156` | `0.732593` | `0.101409` | `0.064994` | `+0.002979` | `0.419787` | `0.56036` | `0.73580` |
| `met500_mich_2017` (`360`) | `v4_Gated_Support_Mod` | `0.699052` | `0.732593` | `0.103120` | `0.068670` | `+0.000909` | `0.480271` | `0.60845` | `0.73844` |
| `met500_mich_2017` (`360`) | `v4_Raw` | `0.700710` | `0.732593` | `0.101239` | `0.064874` | `+0.004482` | `0.460699` | `0.60205` | `0.73128` |
| `met500_mich_2017` (`360`) | `v4_Gated_TempMSK` | `0.699040` | `0.732593` | `0.103120` | `0.068668` | `+0.000900` | `0.480122` | `0.60924` | `0.73843` |
| `met500_mich_2017` (`360`) | `v4_Gated_Shrink25` | `0.698553` | `0.732593` | `0.099676` | `0.063896` | `+0.001741` | `0.449462` | `0.61915` | `0.73629` |
| `met500_mich_2017` (`360`) | `v4_Gated_Shrink50` | `0.698338` | `0.732593` | `0.099510` | `0.063676` | `+0.001579` | `0.452854` | `0.60773` | `0.73710` |
| `met500_mich_2017` (`360`) | `v4_Gated_Shrink75` | `0.698507` | `0.732593` | `0.102229` | `0.067887` | `+0.000257` | `0.470591` | `0.60730` | `0.73752` |
| `met500_mich_2017` (`360`) | `v4_Gated_LOIO_Calib` | `0.700073` | `0.732593` | `0.097948` | `0.065028` | `+0.000401` | `0.465294` | `0.61635` | `0.73690` |
| `pog570_bcgsc_2020` (`344`) | `Coarse_Primary_Only` | `0.614667` | `0.590556` | `0.070975` | `0.098383` | `-0.003297` | `0.583440` | `0.50000` | `0.70689` |
| `pog570_bcgsc_2020` (`344`) | `Base_Simple_Fine` | `0.590791` | `0.590556` | `0.082041` | `0.086445` | `-0.004168` | `0.532792` | `0.55365` | `0.73052` |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Support_Mod` | `0.599494` | `0.590556` | `0.084031` | `0.098916` | `-0.005947` | `0.549983` | `0.53278` | `0.72417` |
| `pog570_bcgsc_2020` (`344`) | `v4_Raw` | `0.609657` | `0.590556` | `0.079236` | `0.103514` | `-0.005178` | `0.564438` | `0.54476` | `0.71756` |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_TempMSK` | `0.599589` | `0.590556` | `0.083928` | `0.098672` | `-0.005710` | `0.550493` | `0.53285` | `0.72419` |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Shrink25` | `0.591945` | `0.590556` | `0.082496` | `0.089430` | `-0.005546` | `0.540638` | `0.56653` | `0.73394` |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Shrink50` | `0.593783` | `0.590556` | `0.083522` | `0.091787` | `-0.005038` | `0.553493` | `0.55812` | `0.73108` |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_Shrink75` | `0.596302` | `0.590556` | `0.081899` | `0.092480` | `-0.004834` | `0.544661` | `0.55878` | `0.72869` |
| `pog570_bcgsc_2020` (`344`) | `v4_Gated_LOIO_Calib` | `0.597439` | `0.590556` | `0.083202` | `0.094628` | `-0.004542` | `0.561867` | `0.55927` | `0.72793` |
| `prad_su2c_2019` (`384`) | `Coarse_Primary_Only` | `0.656487` | `0.639974` | `0.000000` | `0.016513` | `+0.000000` | `0.266171` | `0.50000` | `0.50000` |
| `prad_su2c_2019` (`384`) | `Base_Simple_Fine` | `0.655971` | `0.639974` | `0.000000` | `0.015997` | `+0.000000` | `0.262429` | `0.50000` | `0.50000` |
| `prad_su2c_2019` (`384`) | `v4_Gated_Support_Mod` | `0.652976` | `0.639974` | `0.018084` | `0.031813` | `-0.000726` | `0.342643` | `0.56201` | `0.60104` |
| `prad_su2c_2019` (`384`) | `v4_Raw` | `0.653935` | `0.639974` | `0.018962` | `0.033228` | `-0.000305` | `0.346413` | `0.56800` | `0.62515` |
| `prad_su2c_2019` (`384`) | `v4_Gated_TempMSK` | `0.652973` | `0.639974` | `0.018084` | `0.031807` | `-0.000724` | `0.342774` | `0.56198` | `0.60102` |
| `prad_su2c_2019` (`384`) | `v4_Gated_Shrink25` | `0.654690` | `0.639974` | `0.023074` | `0.038105` | `-0.000314` | `0.359651` | `0.56244` | `0.60086` |
| `prad_su2c_2019` (`384`) | `v4_Gated_Shrink50` | `0.653761` | `0.639974` | `0.021713` | `0.036051` | `-0.000551` | `0.354379` | `0.56232` | `0.60129` |
| `prad_su2c_2019` (`384`) | `v4_Gated_Shrink75` | `0.653188` | `0.639974` | `0.017962` | `0.031889` | `-0.000712` | `0.332021` | `0.56188` | `0.60094` |
| `prad_su2c_2019` (`384`) | `v4_Gated_LOIO_Calib` | `0.658247` | `0.639974` | `0.022821` | `0.041094` | `-0.000000` | `0.336523` | `0.56475` | `0.60480` |

### 4. Paired Contrasts vs `v4_Gated_Support_Mod` AND vs `Base_Simple_Fine` (Pooled `n = 1,088`, `m = 3` Primary BH-FDR)

| Arm | Reference | `Delta` Brier (`95%` Boot CI) | `Delta` Reliability (`95%` Boot CI) | `Delta` Resolution | `Delta` Within-AUROC | Paired Wilc `p` | `q_3` (Primary BH-FDR) |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `v4_Gated_TempMSK` | `v4_Gated_Support_Mod` | `+0.000025` (`[-0.00001, +0.00006]`) | `-0.000117` (`[-0.00045, +0.00028]`) | `-0.000150` | `+0.00007` | `0.025660` | `0.076980` |
| `v4_Gated_TempMSK` | `Base_Simple_Fine` | `+0.001685` (`[-0.00179, +0.00489]`) | `+0.005426` (`[-0.00025, +0.01489]`) | `+0.002381` | `+0.04439` | `0.826602` | `0.826602` |
| `v4_Gated_Shrink25` | `v4_Gated_Support_Mod` | `-0.001947` (`[-0.00436, +0.00067]`) | `-0.003250` (`[-0.00799, +0.00222]`) | `-0.000238` | `+0.00988` | `0.516931` | `0.594006` |
| `v4_Gated_Shrink25` | `Base_Simple_Fine` | `-0.000287` (`[-0.00113, +0.00050]`) | `+0.002292` (`[-0.00226, +0.01138]`) | `+0.002293` | `+0.05420` | `0.197080` | `0.295620` |
| `v4_Gated_Shrink50` | `v4_Gated_Support_Mod` | `-0.001765` (`[-0.00336, -0.00003]`) | `-0.001825` (`[-0.00730, +0.00204]`) | `+0.000455` | `+0.00406` | `0.287856` | `NA (sens)` |
| `v4_Gated_Shrink50` | `Base_Simple_Fine` | `-0.000105` (`[-0.00182, +0.00145]`) | `+0.003718` (`[-0.00177, +0.01238]`) | `+0.002986` | `+0.04838` | `0.453024` | `NA (sens)` |
| `v4_Gated_Shrink75` | `v4_Gated_Support_Mod` | `-0.001114` (`[-0.00193, -0.00024]`) | `-0.000699` (`[-0.00352, +0.00357]`) | `-0.000847` | `+0.00446` | `0.143484` | `NA (sens)` |
| `v4_Gated_Shrink75` | `Base_Simple_Fine` | `+0.000546` (`[-0.00206, +0.00293]`) | `+0.004844` (`[-0.00029, +0.01532]`) | `+0.001684` | `+0.04878` | `0.810508` | `NA (sens)` |
| `v4_Gated_LOIO_Calib` | `v4_Gated_Support_Mod` | `+0.001549` (`[-0.00112, +0.00462]`) | `+0.002369` (`[-0.00473, +0.00898]`) | `+0.000523` | `+0.01069` | `0.594006` | `0.594006` |
| `v4_Gated_LOIO_Calib` | `Base_Simple_Fine` | `+0.003209` (`[+0.00079, +0.00556]`) | `+0.007911` (`[+0.00215, +0.01673]`) | `+0.003055` | `+0.05501` | `0.069747` | `0.209242` |

### 4b. Per-Cohort & Pooled `m = 12` Paired Wilcoxon `p` and BH-FDR `q_12` (`4` Scopes × `3` Primary Arms, `13-21`)

Across all `12` contrasts vs `v4_Gated_Support_Mod`, `0/12` achieve significant Brier improvement at `q_12 <= 0.05`, whereas **`pog570_bcgsc_2020 v4_Gated_TempMSK__vs_gated` reaches `q_12 = 0.006976 <= 0.05`** (`1/12` significant Brier *degradation*, `Delta_Brier = +0.000096`, `p = 0.000581`) and `pog570_bcgsc_2020 v4_Gated_Shrink25__vs_gated` reaches `p = 0.008936`, `q_12 = 0.053615` (`Delta_Brier = -0.007549`). Across all `12` contrasts vs `Base_Simple_Fine`, **`0/12`** pass (`min q_12 = 0.105890`).

| Scope | Arm | `vs_gated`: `Delta` Brier | `vs_gated` Wilc `p` | `vs_gated` `q_12` | `vs_base`: `Delta` Brier | `vs_base` Wilc `p` | `vs_base` `q_12` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `pooled_3inst_non_msk` | `v4_Gated_TempMSK` | `+0.000025` | `0.025660` | `0.102640` | `+0.001685` | `0.826602` | `0.826602` |
| `pooled_3inst_non_msk` | `v4_Gated_Shrink25` | `-0.001947` | `0.516931` | `0.775396` | `-0.000287` | `0.197080` | `0.312626` |
| `pooled_3inst_non_msk` | `v4_Gated_LOIO_Calib` | `+0.001549` | `0.594006` | `0.792009` | `+0.003209` | `0.069747` | `0.209242` |
| `met500_mich_2017` | `v4_Gated_TempMSK` | `-0.000011` | `0.918170` | `0.918170` | `-0.000116` | `0.258635` | `0.344847` |
| `met500_mich_2017` | `v4_Gated_Shrink25` | `-0.000498` | `0.753211` | `0.903854` | `-0.000603` | `0.183325` | `0.312626` |
| `met500_mich_2017` | `v4_Gated_LOIO_Calib` | `+0.001021` | `0.449882` | `0.771226` | `+0.000917` | `0.785404` | `0.826602` |
| `pog570_bcgsc_2020` | `v4_Gated_TempMSK` | `+0.000096` | `0.000581` | `0.006976` (**degrad**) | `+0.008798` | `0.041431` | `0.165724` |
| `pog570_bcgsc_2020` | `v4_Gated_Shrink25` | `-0.007549` | `0.008936` | `0.053615` | `+0.001154` | `0.208417` | `0.312626` |
| `pog570_bcgsc_2020` | `v4_Gated_LOIO_Calib` | `-0.002054` | `0.132599` | `0.385674` | `+0.006648` | `0.017648` | `0.105890` |
| `prad_su2c_2019` | `v4_Gated_TempMSK` | `-0.000004` | `0.896182` | `0.918170` | `-0.002998` | `0.125110` | `0.300263` |
| `prad_su2c_2019` | `v4_Gated_Shrink25` | `+0.001714` | `0.160698` | `0.385674` | `-0.001281` | `0.010395` | `0.105890` |
| `prad_su2c_2019` | `v4_Gated_LOIO_Calib` | `+0.005270` | `0.310132` | `0.620263` | `+0.002275` | `0.694100` | `0.826602` |

### 5. `B = 200` Matched Genomic-Shuffle Nulls Across All 4 Metrics (`12-4`, `13-21`, `24-2`, `11,200` `is_control = true` Rows)

| Scope | Arm | `Delta` Brier vs `v4_Gated` (Obs vs Null `± SD`, Null Share, `emp p`, `q_3`) | `Delta` Brier vs `Base_Fine` (Obs vs Null `± SD`, `emp p`, `q_3`) | `Delta` Reliability vs `v4_Gated` (Obs vs Null `± SD`, Null Share, `emp p`, `q_3`) | Within-AUROC (Obs vs Null `± SD`, Null Share vs `0.50` / vs `Base`, `emp p`, `q_3`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `pooled_3inst_non_msk` | `v4_Gated_TempMSK` | `+0.000025` vs `+0.000021 ± 0.000003` (`NA`, `p=0.88060` [`177/201`], `q_3=0.955224`) | `+0.001685` vs `+0.003906 ± 0.001525` (`p=0.08955` [`18/201`], `q_3=0.134328`) | `-0.000117` vs `+0.000038 ± 0.000145` (`-32.6%`, `p=0.10448` [`21/201`], `q_3=0.186567`) | `0.56704` vs `0.51691 ± 0.02796` (`25.2%` / `-12.9%`, `p=0.04478` [`9/201`], `q_3=0.044776`) |
| `pooled_3inst_non_msk` | `v4_Gated_Shrink25` | `-0.001947` vs `-0.003597 ± 0.001147` (`184.8%`, `p=0.91542` [`184/201`], `q_3=0.955224`) | `-0.000287` vs `+0.000288 ± 0.000383` (`p=0.07463` [`15/201`], `q_3=0.134328`) | `-0.003250` vs `-0.001913 ± 0.001122` (`58.9%`, `p=0.12438` [`25/201`], `q_3=0.186567`) | `0.57685` vs `0.52199 ± 0.02609` (`28.6%` / `-1.2%`, `p=0.01990` [`4/201`], `q_3=0.029851`) |
| `pooled_3inst_non_msk` | `v4_Gated_Shrink50` | `-0.001765` vs `-0.002853 ± 0.000764` (`161.7%`, `p=0.91045` [`183/201`], `q_3=NA`) | `-0.000105` vs `+0.001032 ± 0.000766` (`p=0.07463` [`15/201`], `q_3=NA`) | `-0.001825` vs `-0.000993 ± 0.001012` (`54.4%`, `p=0.18408` [`37/201`], `q_3=NA`) | `0.57103` vs `0.51820 ± 0.02722` (`25.6%` / `-9.2%`, `p=0.03483` [`7/201`], `q_3=NA`) |
| `pooled_3inst_non_msk` | `v4_Gated_Shrink75` | `-0.001114` vs `-0.001653 ± 0.000382` (`148.3%`, `p=0.90547` [`182/201`], `q_3=NA`) | `+0.000546` vs `+0.002232 ± 0.001148` (`p=0.08458` [`17/201`], `q_3=NA`) | `-0.000699` vs `-0.000056 ± 0.000811` (`8.1%`, `p=0.22388` [`45/201`], `q_3=NA`) | `0.57143` vs `0.51795 ± 0.02727` (`25.1%` / `-9.6%`, `p=0.03483` [`7/201`], `q_3=NA`) |
| `pooled_3inst_non_msk` | `v4_Gated_LOIO_Calib` | `+0.001549` vs `-0.001613 ± 0.001967` (`NA`, `p=0.95522` [`192/201`], `q_3=0.955224`) | `+0.003209` vs `+0.002273 ± 0.000796` (`p=0.88060` [`177/201`], `q_3=0.880597`) | `+0.002369` vs `-0.000770 ± 0.002175` (`NA`, `p=0.92537` [`186/201`], `q_3=0.925373`) | `0.57766` vs `0.52764 ± 0.01467` (`35.6%` / `9.1%`, `p=0.01493` [`3/201`], `q_3=0.029851`) |
| `met500_mich_2017` | `v4_Gated_TempMSK` | `-0.000011` vs `-0.000014 ± 0.000005` (`125.6%`, `p=0.75124` [`151/201`], `q_3=NA`) | `-0.000116` vs `+0.001074 ± 0.002124` (`p=0.28856` [`58/201`], `q_3=NA`) | `-0.000002` vs `-0.000004 ± 0.000005` (`207.8%`, `p=0.67662` [`136/201`], `q_3=NA`) | `0.60924` vs `0.54546 ± 0.03473` (`41.6%` / `-30.5%`, `p=0.03483` [`7/201`], `q_3=NA`) |
| `met500_mich_2017` | `v4_Gated_Shrink25` | `-0.000498` vs `-0.001392 ± 0.001601` (`279.3%`, `p=0.72637` [`146/201`], `q_3=NA`) | `-0.000603` vs `-0.000304 ± 0.000530` (`p=0.28358` [`57/201`], `q_3=NA`) | `-0.004775` vs `-0.003338 ± 0.002880` (`69.9%`, `p=0.29851` [`60/201`], `q_3=NA`) | `0.61915` vs `0.55767 ± 0.02814` (`48.4%` / `-4.6%`, `p=0.03483` [`7/201`], `q_3=NA`) |
| `met500_mich_2017` | `v4_Gated_LOIO_Calib` | `+0.001021` vs `+0.000289 ± 0.002063` (`NA`, `p=0.67164` [`135/201`], `q_3=NA`) | `+0.000917` vs `+0.001377 ± 0.000249` (`p=0.04975` [`10/201`], `q_3=NA`) | `-0.003642` vs `-0.006505 ± 0.004153` (`178.6%`, `p=0.77612` [`156/201`], `q_3=NA`) | `0.61635` vs `0.56018 ± 0.01358` (`51.7%` / `-0.3%`, `p=0.00995` [`2/201`], `q_3=NA`) |
| `pog570_bcgsc_2020` | `v4_Gated_TempMSK` | `+0.000096` vs `+0.000096 ± 0.000006` (`NA`, `p=0.48756` [`98/201`], `q_3=NA`) | `+0.008798` vs `+0.009705 ± 0.002722` (`p=0.35821` [`72/201`], `q_3=NA`) | `-0.000244` vs `+0.000048 ± 0.000552` (`-19.6%`, `p=0.19900` [`40/201`], `q_3=NA`) | `0.53285` vs `0.53039 ± 0.06449` (`92.5%` / `NA`, `p=0.49751` [`100/201`], `q_3=NA`) |
| `pog570_bcgsc_2020` | `v4_Gated_Shrink25` | `-0.007549` vs `-0.008311 ± 0.002043` (`110.1%`, `p=0.65672` [`132/201`], `q_3=NA`) | `+0.001154` vs `+0.001298 ± 0.000687` (`p=0.42289` [`85/201`], `q_3=NA`) | `-0.009486` vs `-0.006358 ± 0.002993` (`67.0%`, `p=0.15920` [`32/201`], `q_3=NA`) | `0.56653` vs `0.54794 ± 0.05416` (`72.1%` / `-44.2%`, `p=0.33831` [`68/201`], `q_3=NA`) |
| `pog570_bcgsc_2020` | `v4_Gated_LOIO_Calib` | `-0.002054` vs `-0.006380 ± 0.002992` (`310.6%`, `p=0.92537` [`186/201`], `q_3=NA`) | `+0.006648` vs `+0.003229 ± 0.002542` (`p=0.90547` [`182/201`], `q_3=NA`) | `-0.004288` vs `-0.005882 ± 0.003783` (`137.1%`, `p=0.64677` [`130/201`], `q_3=NA`) | `0.55927` vs `0.54585 ± 0.04879` (`77.4%` / `-138.5%`, `p=0.28358` [`57/201`], `q_3=NA`) |
| `prad_su2c_2019` | `v4_Gated_TempMSK` | `-0.000004` vs `-0.000013 ± 0.000006` (`377.9%`, `p=0.95025` [`191/201`], `q_3=NA`) | `-0.002998` vs `+0.001366 ± 0.002763` (`p=0.06468` [`13/201`], `q_3=NA`) | `-0.000006` vs `-0.000012 ± 0.000005` (`211.2%`, `p=0.89055` [`179/201`], `q_3=NA`) | `0.56198` vs `0.49729 ± 0.03515` (`-4.4%` / `-4.4%`, `p=0.04975` [`10/201`], `q_3=NA`) |
| `prad_su2c_2019` | `v4_Gated_Shrink25` | `+0.001714` vs `-0.001442 ± 0.002074` (`NA`, `p=0.92537` [`186/201`], `q_3=NA`) | `-0.001281` vs `-0.000063 ± 0.000698` (`p=0.04975` [`10/201`], `q_3=NA`) | `+0.006292` vs `-0.000867 ± 0.003122` (`NA`, `p=0.98507` [`198/201`], `q_3=NA`) | `0.56244` vs `0.49738 ± 0.03501` (`-4.2%` / `-4.2%`, `p=0.04975` [`10/201`], `q_3=NA`) |
| `prad_su2c_2019` | `v4_Gated_LOIO_Calib` | `+0.005270` vs `+0.000876 ± 0.002671` (`NA`, `p=0.94527` [`190/201`], `q_3=NA`) | `+0.002275` vs `+0.002255 ± 0.000266` (`p=0.20896` [`42/201`], `q_3=NA`) | `+0.009281` vs `-0.008859 ± 0.008855` (`NA`, `p=1.00000` [`201/201`], `q_3=NA`) | `0.56475` vs `0.50184 ± 0.02170` (`2.8%` / `2.8%`, `p=0.03980` [`8/201`], `q_3=NA`) |

### 6. Reproducibility & Standalone `65`-Line Verifier (`09-1`, `07-3`, `05-2`)

- **Standalone Verifier (`65` lines `<= 65`, SHA-256 `00f1ac5d0678`):** Runs completely standalone without unmerged helper PRs `#293`/`#294`, directly checking every PSV primary row against structured JSON fields (`source_msk_oof_calibration`, `loio_calibration_fits`, `cohorts`), recomputing all `56` (`14 × 4`) control blocks (`11,200` `is_control == true` rows including `drel_gated`) with `0` rank errors, and verifying exact Murphy identity (`< 1e-12`), `D212` parity, and live cBioPortal study totals (`5/5`).
- **Live `05-2` Verifier Output:** `VERIFIER: PASS | rows=12190 (prim=990, ctrl=11200, blocks=56) | pairs=1164 | max_diff=5.00e-09 | live_cbioportal:5/5`
- **Offline Verifier Output (`--offline`):** `VERIFIER: PASS | rows=12190 (prim=990, ctrl=11200, blocks=56) | pairs=1164 | max_diff=5.00e-09 | offline_receipt:5/5`
- **Runtime & Warnings:** `runtime = 74.78s` (100% CPU-only), `library_warnings_captured = 0`.

## Opposite findings

1. **Fixed Attenuation `v4_Gated_Shrink25`'s Brier & Reliability Drops vs `v4_Gated_Support_Mod` Remain Null Against Shuffled Genomic Noise (`184.8%` Brier & `58.9%` Reliability Null Shares):** Although `v4_Gated_Shrink25` lowers pooled Brier by `-0.001947` and Reliability error by `-0.003250` vs `v4_Gated_Support_Mod`, the matched `B = 200` genomic-shuffle null on the exact same `n = 1,088` patients produces an even larger mean Brier drop (`-0.003597 ± 0.001147`, `emp p = 0.91542`) and reproduces `58.9%` of the Reliability drop (`-0.001913 ± 0.001122`, `hits = 24/200`, `emp p = 0.12438`). Thus attenuating `w = 1.0 -> 0.25` acts primarily as generic convex variance reduction of noisy genomic residuals rather than recovering out-of-institution genomic calibration, and leaves `v4_Gated_Shrink25` statistically null against zero-genomics `Base_Simple_Fine` (pooled `Delta_Brier = -0.000287`, paired Wilcoxon `p = 0.197080`, `q_3 = 0.295620`, `95% CI [-0.00113, +0.00050]`, matched-null `emp p = 0.07463`, `q_3 = 0.134328`).
2. **Source-Only OOF Temperature Scaling (`v4_Gated_TempMSK`) Cannot Detect Cross-Institution Drift and Significantly Degrades `POG570` Brier (`q_12 = 0.006976`):** Because `v4_Gated_Support_Mod` is already well-calibrated on `MSK-MET` 5-fold OOF (`T_MSK = 1.001991`), source-only temperature scaling leaves pooled non-MSK Brier slightly worse (`+0.000025` vs `v4_Gated`, `+0.001685` vs `Base_Simple_Fine`, `Rel = 0.051645`) and produces the sole `m = 12` BH-FDR-significant Brier shift — a degradation on `pog570_bcgsc_2020` (`Delta_Brier = +0.000096`, `p = 0.000581`, `q_12 = 0.006976`).
3. **Strict Leave-One-Institution-Out Fitting (`v4_Gated_LOIO_Calib`) Actively Degrades Out-of-Institution Brier (`+0.001549` vs `v4_Gated`, `+0.003209` vs `Base_Simple_Fine`):** Across only `3` heterogeneous non-MSK cohorts, fitting `(T_c, w_c)` on `2` cohorts overfits institution-specific shift: holding out `prad_su2c_2019` fits `T = 0.8844, w = 0.0002` on `MET500 + POG570` and worsens `prad_su2c_2019` Brier by `+0.005270`, while holding out `POG570` fits `T = 1.0157, w = 0.7768` and fails to eliminate `POG570`'s Reliability inflation (`0.09463` vs `Base_Simple_Fine` `0.08644`).

## Exploratory

All outputs in `ext_d216_orgagemma_v4_cross_institution_recalibration.json`, `ext_d216_orgagemma_v4_cross_institution_recalibration_summary.psv`, and `ext_d216_orgagemma_v4_cross_institution_recalibration_facts.md` are `not human-checked` and strictly exploratory computational research artifacts. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES data; zero modifications to `main`, `lean/`, `program/`, `sim/`, or `layers/`. 100% CPU-only runtime: `74.78s`.

## Corrections after review

Round REV-2026-12-09-01 read the embedded 65-line verifier (json, math, urllib GET only; hash matches) and ran it live: PASS (12190 rows, 56 control blocks, 11200 control rows, 5/5 live study totals, PSV to JSON difference 5e-09). The pooled Brier of Base_Simple_Fine (0.64965) and of v4_Gated_Support_Mod (0.65131) match the Track B figures of merged D206. Reading: a null, stated as such: 0 of 3 recalibration arms beat the zero-genomics baseline after BH-FDR, and the same-data genomic-shuffle null retains 184.8% of the best arm's Brier reduction. It answers 12-4 by naming where a null was and was not run (none on the MSK hold-out of #285). Every arm is evaluated on the same 1,088 patients that D206 and D212 used, so the three packages are not independent evidence.
