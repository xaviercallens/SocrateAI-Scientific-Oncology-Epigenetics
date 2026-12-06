# Loop D150 Facts — Cross-Cohort Platform Scale-Shift Diagnosis (`23-1`) and 200 Expression-Matched Random 5-Gene Sets Null Audit across All Six Merged Axes (`23-2`) (`ext/D150`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3`):** `ext_d150_crosscohort_scale_shift_and_200_random_null_summary.psv` carries a lowercase boolean column `is_control` (`true`/`false`); filter `is_control == false` for the `6` curated pathway axes (`part_a_scale_shift_ws_cptac` and `part_b_curated_vs_200null`, `30` rows total) and `is_control == true` for the `200` expression-matched random 5-gene null sets plus the `F0` shuffled-target control (`401` rows total) — never mix `is_control == true` rows into primary curated-axis aggregates.
> **CRITICAL `23-1` PLATFORM-SCALE DISCLOSURE:** **`R²` under `features_only_within_sample_z` is NOT comparable across platforms** (Illumina HT-12 v3 microarray log2 intensity in `METABRIC_BRCA` vs log2 RSEM uq in `CPTAC_PAAD` and log2 RPKM in `CPTAC_LUAD`). Accordingly, this package reports **ZERO** mean `ΔR²` over `features_only_within_sample_z` cross-platform cells; all `features_only_within_sample_z` contrasts are scored strictly via rank-invariant **Spearman ρ (`Δρ`)**, while `R²` is decomposed algebraically once to diagnose the negative-`R²` artifact.
> **Feedback read:** `REV-2026-12-06-01` (off-main `origin/feedback/REV-2026-12-06-01`, plus merged `REV-2026-12-05-10`, `REV-2026-12-05-09`, `REV-2026-12-05-08`, `REV-2026-12-05-07` at `1714e35`) — changed: **`FEEDBACK-REV-2026-12-06-01.md`, `23-1`** ("The negative-`R²` cells are one pipeline effect, not five biological ones. Diagnose it once."): ran all six merged 5-gene axes (`D136`, `D140`, `D144`, `D145`, `D148`, `D149`) through the identical `METABRIC -> {METABRIC_heldout_297, CPTAC_PAAD_zeroshot_140, CPTAC_LUAD_zeroshot_110}` pipeline, verified exact algebraic MSE decomposition (`MSE == bias² + scale² + corr_err`, max error `< 1e-13`) on all `96` `features_only_within_sample_z` CPTAC cells, demonstrated that cross-platform mean/scale shift accounts for a median `52.33%` of MSE across all `96` cells (`83.63%` on `RidgeCV`, `95.97%` on `CPTAC-PAAD CD8A RidgeCV`), removed the catastrophic negative-`R²` cliff via 2-parameter few-shot affine target recalibration (`k = 10` and `k = 20` disjoint CPTAC samples), stated at the top that `R²` under `features_only_within_sample_z` is not comparable across platforms, and reported zero mean `ΔR²` over those cells (scoring them strictly via Spearman `Δρ`); **`FEEDBACK-REV-2026-12-06-01.md`, `23-2`** ("A curated five-gene axis needs a random five-gene null. ... Add `200` random five-gene sets (expression-matched) through the identical pipeline and report the curated axis's rank among them."): fetched `493` complete protein-coding pool genes across all `3` cohorts, drew `200` deterministic (`seed=20261206`) quintile-expression-matched random 5-gene sets, ran all `200` sets + all `6` curated axes through the identical `RidgeCV` + `ExtraTreesRegressor` pipeline, and reported exact rank (`1..201`), empirical `p = (1 + #{null >= obs}) / 201`, and BH-FDR `q_BH` across the `6` axes; **`FEEDBACK-REV-2026-12-06-01.md`, `23-4`** ("Name the latest feedback file you read first."): `REV-2026-12-06-01` is named first above; **`FEEDBACK-REV-2026-12-05-09.md`, `21-1`** ("A difference of two negative `R²` is not a gain, and one cell must not carry a mean."): `per_cohort_z` 12-cell summaries report mean, median, positive-`R²` subset mean, and leave-largest-`|ΔR²|`-out mean, and lead with the median; **`FEEDBACK-REV-2026-12-05-09.md`, `21-3`** ("If a PSV mixes controls with real units in one column, say so in the first lines of `facts.md`."): lowercase boolean `is_control` column and explicit filter in lines 1–3; **`FEEDBACK-REV-2026-12-05-08.md`, `20-1` & `20-2`** ("A count you did not commit is a writer report, and must say so."; "When you cite a review round, cite the file and the instruction number, not your memory of it."): zero uncommitted critic/sub-agent catch counts anywhere, and every prior rule is quoted verbatim with exact filename and ID; **`FEEDBACK-REV-2026-12-05-07.md`, `19-3`** ("Put the headline's mean beside its win count whenever the two disagree."): every win count is printed alongside both median and mean delta; not changed: **`23-3`** (CCLE/spatial prediction-interval arm selection — no prediction-interval arms are added or scored here), **`19-1` & `21-2`** (Lean 4 proof-pattern / paper attribution — no `.lean` file in this package), **`19-2` & `21-4`** (interval coverage/over-cover and Winkler `W/Marg` — no interval arms are added here), **`19-4`** (MS-proteomics missing-entity title disclosure — this package audits RNA cross-cohort transfer and random-gene null calibration, not CCLE MS proteomics), **`22-1` to `22-3`** (PR `#142` GPU T4 track — non-applicable to this CPU public-API cross-cohort package).

Rule commit seen: `1714e351f5ed8e9c1e56b57890c645bd612fdcad`

## Executive Headline (Brutally Honest Null & Diagnosis Findings)

1. **Part A (`23-1` Exact Platform Scale-Shift Diagnosis across All 6 Curated Axes):** Across all `96` `features_only_within_sample_z` CPTAC zero-shot cells (`6 axes × 2 models × 2 endpoints × 2 CPTAC cohorts × 2 feature sets`), the exact MSE identity `MSE == bias² + scale² + corr_err` holds to max error `1.07e-14`. Raw zero-shot `R²` spans `[-23.4287, 0.0373]` (on `RidgeCV` alone: `[-23.4287, 0.0186]`), even though rank correlation remains positive (`median Spearman ρ = +0.1708` across all 96 cells, `RidgeCV median ρ = +0.2973`, and `CPTAC-PAAD CD8A RidgeCV median ρ = +0.7230`). Cross-platform mean-shift bias + scale mismatch `(bias² + scale²) / MSE` accounts for a median **`52.33%`** of MSE across all `96` cells (**`83.63%`** on `RidgeCV`, peaking at **`98.14%`**). Why does this happen even on `F2_context_only`? Because `features_only_within_sample_z` z-scores each sample across the `15`-gene panel (`5 axis + 6 Prolif + 2 Immune + 2 Stromal`); different platform baselines (`METABRIC` Illumina log2 intensity vs `CPTAC-PAAD` log2 RSEM uq vs `CPTAC-LUAD` log2 RPKM) shift the within-sample standardized context columns (`PTPRC`, `CD68`, `COL1A1`, `FAP`) by a median **`0.912 SD`** (max **`2.365 SD`**). Fitting **only 2 scalar affine target-recalibration parameters `(a, b)`** on `k = 10` or `k = 20` labeled CPTAC samples (evaluated strictly on the disjoint remaining `n - k` samples over `20` seeds) eliminates the catastrophic negative-`R²` cliff: across the `47` catastrophic cells (`raw R² < -1.0`), median `R²` jumps from **`-3.8322`** to **`-0.0521`** (`k = 20`), and on the `12` high-correlation `CPTAC-PAAD CD8A RidgeCV` cells (`median ρ = +0.7230`), median `R²` recovers from **`-9.5322`** to **`+0.4330`** (`k = 10`) and **`+0.4725`** (`k = 20`), whereas across all `96` cells (half of which are weak-correlation `CDH1` / tree-saturated cells with `r² ≈ 0`, where 2-parameter OLS on `k = 20` pays a `~0.10` estimation-variance penalty), median `R²` moves from **`-0.9609`** to **`-0.2600`** (`k = 10`) and **`-0.1102`** (`k = 20`). This establishes algebraically and empirically that the catastrophic negative `R² ∈ [-23, -3]` cells across `D136`, `D140`, `D144`, `D145`, `D148`, and `D149` are ONE cross-platform feature-scale/intercept artifact, not six separate biological signals.
2. **Part B (`23-2` 200 Expression-Matched Random 5-Gene Sets Null Audit across All 6 Curated Axes):** Under **`per_cohort_z` (all `12` cells = 3 cohorts × 2 targets × 2 models)**, the `200` expression-matched random 5-gene sets (`is_control == true`) achieve `median ΔR²` distribution `median = +0.02164`, IQR `[+0.00693, +0.04198]`, 95th percentile `+0.07348`, max `+0.15399`. Across the `6` curated pathway axes (`is_control == false`), **`0/6` pass BH-FDR `q < 0.05`** (`0/6` have nominal empirical `p < 0.05`; permutation floor `1/201 = 0.004975`): highest-ranked is **`D149_DNA_MMR_NER`** (`median ΔR² = +0.03642`, `mean = +0.02886`, `wins = 8/12`, rank **`63/201`**, `p = 0.31343`, `q_BH = 0.82587`), while lowest-ranked is **`D140_Iron_Heme_Ferritin`** (`median ΔR² = +0.00135`, `mean = -0.00784`, `wins = 6/12`, rank **`166/201`**, `p = 0.82587`, `q_BH = 0.82587`). Under rank-invariant **`features_only_within_sample_z` `ΔSpearman ρ` (all `12` cells)**, the `200` random sets have `median = +0.13240` (95th percentile `+0.25210`), and **`0/6` curated axes pass BH-FDR `q < 0.05`** (`0/6` nominal `p < 0.05`; best `D149_DNA_MMR_NER` at `median Δρ = +0.13229`, rank `101/201`, `p = 0.50249`, `q_BH = 0.94527`). On **external CPTAC-only (`8` cells)**, **`0/6`** pass BH-FDR `q < 0.05` on `per_cohort_z` `median ΔR²` and **`0/6`** pass BH-FDR `q < 0.05` on `features_only_within_sample_z` `median Δρ`. **Bottom line:** Most or all curated axes fall inside the bulk of the 200 expression-matched random 5-gene null — a small positive median `ΔR²` in `[+0.003, +0.052]` is routinely matched by five arbitrary expressed genes and is NOT pathway-specific evidence unless it beats the random-gene null after multiple-testing adjustment.

## Cohorts, Live API Provenance & Expression-Matching Balance

- **Live cBioPortal cohorts (`User-Agent: Python-urllib/3.11`, `PYTHONHASHSEED = 0`, `seed = 20261206`):** `METABRIC_BRCA` (`brca_metabric_mrna`, Illumina HT-12 v3 log2 intensity, `n_complete = 1980`, split `1386` fit / `297` cal / `297` held-out eval; paginated clinical fetch `clinicalDataType = PATIENT`, `pageSize = 10000`, `6` pages, `51528` rows, `truncated = False`); `CPTAC_PAAD` (`paad_cptac_2021_mrna`, log2 RSEM uq, `n_complete = 140`); `CPTAC_LUAD` (`luad_cptac_2020_mrna`, log2 RPKM, `n_complete = 110`).
- **Random 5-gene pool & stratified quintile expression matching (`23-2`):** `600` protein-coding candidates from cBioPortal `/genes` (disjoint from all `30` curated axis genes, `PROLIF_GENES`, `EMT_GENES`, `RIBO_GENES`, `IMMUNE_COV_GENES`, `STROMAL_COV_GENES`, and `ENDPOINTS`) yielded **`493` complete genes** present with zero missing values across all `1980` METABRIC + `140` CPTAC-PAAD + `110` CPTAC-LUAD samples. Stratified 5-quintile sampling (`1` pool gene per curated-expression quintile per random set, `200` unique 5-gene sets, `seed = 20261206`) matches the `30` curated axis genes' METABRIC expression closely: curated `mean = 8.5584` (`sd = 1.9556`) vs `200` random sets (`1000` gene draws) `mean = 8.4420` (`sd = 1.8358`), two-sample KS `p = 0.8923`, Mann-Whitney `p = 0.9065`.

## Part A — Exact Algebraic Diagnosis of `features_only_within_sample_z` Negative `R²` (`23-1`)

For every CPTAC zero-shot cell (`y` standardized per cohort, `ddof=0` population variance), `MSE(yhat, y) = (mean(yhat) - mean(y))^2 + (sd(yhat) - r * sd(y))^2 + (1 - r^2) * Var(y)`, which implies `R² = r² - (bias² + scale²) / Var(y)`. Under `features_only_within_sample_z`, `R²` collapses into `[-19, -3]` solely because `(bias² + scale²)` swamps `Var(y)` when METABRIC's linear intercept and weights are applied to shifted CPTAC within-sample z-features — NOT because rank ordering failed.

| Curated Axis | CPTAC `ws` Min Raw `R²` | CPTAC `ws` Med Raw `R²` | CPTAC `ws` Med `Spearman ρ` | Med `(bias²+scale²)/MSE` | `RidgeCV` Med `(bias²+scale²)/MSE` | Med Recal `R²` (`k=10`) | Med Recal `R²` (`k=20`) | Max Identity Err |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `D136_NAD_Salvage` | `-8.8558` | `-0.7280` | `+0.1967` | `39.29%` | `53.19%` | `-0.2803` | `-0.0845` | `4.44e-15` |
| `D140_Iron_Heme_Ferritin` | `-10.4758` | `-0.5263` | `+0.1775` | `33.95%` | `41.53%` | `-0.2494` | `-0.1194` | `8.88e-16` |
| `D144_Pentose_Phosphate` | `-23.4287` | `-0.5460` | `+0.1340` | `30.34%` | `45.22%` | `-0.2746` | `-0.1225` | `1.07e-14` |
| `D145_One_Carbon_Folate` | `-9.8625` | `-0.9437` | `+0.1255` | `50.39%` | `78.44%` | `-0.2701` | `-0.1154` | `1.78e-15` |
| `D148_Cholesterol_Mevalonate` | `-9.2019` | `-0.8523` | `+0.1623` | `47.67%` | `64.63%` | `-0.2170` | `-0.0755` | `3.55e-15` |
| `D149_DNA_MMR_NER` | `-21.2310` | `-1.5899` | `+0.1653` | `62.96%` | `93.29%` | `-0.2826` | `-0.1061` | `7.11e-15` |

**Contrast with `per_cohort_z` on the exact same 96 CPTAC cells:** under `per_cohort_z`, raw CPTAC zero-shot `R²` ranges `[-0.0372, +0.5903]` (median `+0.2963`, median `Spearman ρ = +0.4735`), and `(bias² + scale²) / MSE` drops to a median of **`1.20%`** (vs **`52.33%`** under `features_only_within_sample_z`).

### Worst 6 Negative-`R²` Cells (`features_only_within_sample_z`, CPTAC Zero-Shot)

| Axis | Cohort | Endpoint | Model | Feature Set | Raw `R²` | `Spearman ρ` | `bias²/MSE` | `scale²/MSE` | `(bias²+scale²)/MSE` | Recal `R²` (`k=20`) |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `D144_Pentose_Phosphate` | `CPTAC_PAAD_zeroshot_140` | `CD8A` | `RidgeCV` | `F4_5genes_plus_context` | `-23.4287` | `+0.6833` | `97.9%` | `0.0%` | `97.9%` | `+0.3970` |
| `D149_DNA_MMR_NER` | `CPTAC_PAAD_zeroshot_140` | `CD8A` | `RidgeCV` | `F2_context_only` | `-21.2310` | `+0.7574` | `98.1%` | `0.1%` | `98.1%` | `+0.5273` |
| `D149_DNA_MMR_NER` | `CPTAC_LUAD_zeroshot_110` | `CD8A` | `RidgeCV` | `F2_context_only` | `-15.2488` | `+0.3865` | `89.8%` | `5.2%` | `95.0%` | `-0.0037` |
| `D149_DNA_MMR_NER` | `CPTAC_LUAD_zeroshot_110` | `CDH1` | `RidgeCV` | `F4_5genes_plus_context` | `-12.6376` | `+0.2291` | `92.5%` | `0.8%` | `93.3%` | `-0.0623` |
| `D149_DNA_MMR_NER` | `CPTAC_PAAD_zeroshot_140` | `CD8A` | `RidgeCV` | `F4_5genes_plus_context` | `-12.4062` | `+0.6590` | `94.7%` | `1.5%` | `96.2%` | `+0.4315` |
| `D140_Iron_Heme_Ferritin` | `CPTAC_PAAD_zeroshot_140` | `CD8A` | `RidgeCV` | `F2_context_only` | `-10.4758` | `+0.7899` | `96.6%` | `0.0%` | `96.6%` | `+0.5601` |

## Part B — `23-2` 200 Expression-Matched Random 5-Gene Sets Null Audit (`6` Curated Axes vs `200` Random Sets)

**Multiplicity & Permutation Floor:** Empirical one-sided upper-tail `p = (1 + #{null >= obs}) / 201` (exact discrete floor `1/201 = 0.004975`); BH-FDR `q_BH` is computed across the `6` curated axes separately for each of the `4` declared summary endpoints below. **Per `23-1`**, `features_only_within_sample_z` is scored strictly by rank-invariant **`ΔSpearman ρ`** (zero mean `ΔR²` computed or reported over `features_only_within_sample_z` cells).

### Table B1 — `per_cohort_z` `ΔR²` (All `12` Cells & External CPTAC `8` Cells) vs `200` Random 5-Gene Sets

| Curated Axis | All-12 Med `ΔR²` (Mean; Wins) | Pos-`R²` / Excl-Max Mean (`21-1`) | All-12 Rank / 201 (`p`; `q_BH`) | CPTAC-8 Med `ΔR²` (Mean; Wins) | CPTAC-8 Rank / 201 (`p`; `q_BH`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `D136_NAD_Salvage` | **`+0.02829`** (`+0.01922`; `8/12`) | `+0.01922` (`12/12`) / `+0.01347` | **`88/201`** (`p=0.43781`; `q=0.82587`) | `+0.01178` (`+0.01433`; `4/8`) | `68/201` (`p=0.33831`; `q=0.59701`) |
| `D140_Iron_Heme_Ferritin` | **`+0.00135`** (`-0.00784`; `6/12`) | `-0.00758` (`11/12`) / `+0.00094` | **`166/201`** (`p=0.82587`; `q=0.82587`) | `-0.01261` (`-0.02228`; `2/8`) | `133/201` (`p=0.66169`; `q=0.66169`) |
| `D144_Pentose_Phosphate` | **`+0.02326`** (`+0.02606`; `12/12`) | `+0.02606` (`12/12`) / `+0.02323` | **`97/201`** (`p=0.48259`; `q=0.82587`) | `+0.02326` (`+0.02508`; `8/8`) | `47/201` (`p=0.23383`; `q=0.59701`) |
| `D145_One_Carbon_Folate` | **`+0.01453`** (`+0.00744`; `8/12`) | `+0.00744` (`12/12`) / `+0.01460` | **`123/201`** (`p=0.61194`; `q=0.82587`) | `-0.00197` (`-0.00274`; `4/8`) | `100/201` (`p=0.49751`; `q=0.59701`) |
| `D148_Cholesterol_Mevalonate` | **`+0.00650`** (`+0.03742`; `7/12`) | `+0.04308` (`11/12`) / `+0.02747` | **`151/201`** (`p=0.75124`; `q=0.82587`) | `-0.00181` (`+0.02059`; `3/8`) | `100/201` (`p=0.49751`; `q=0.59701`) |
| `D149_DNA_MMR_NER` | **`+0.03642`** (`+0.02886`; `8/12`) | `+0.02886` (`12/12`) / `+0.02284` | **`63/201`** (`p=0.31343`; `q=0.82587`) | `+0.00455` (`+0.00258`; `4/8`) | `82/201` (`p=0.40796`; `q=0.59701`) |

- **200-Random-Set Null Reference (`per_cohort_z`, `is_control == true`):** All-12 `median ΔR²`: median `+0.02164`, IQR `[+0.00693, +0.04198]`, q95 `+0.07348`, range `[-0.06357, +0.15399]`. CPTAC-8 `median ΔR²`: median `-0.00227`, IQR `[-0.02209, +0.01710]`, q95 `+0.05245`, range `[-0.20685, +0.10975]`.

### Table B2 — Rank-Invariant `features_only_within_sample_z` `ΔSpearman ρ` (`23-1`) vs `200` Random 5-Gene Sets

| Curated Axis | All-12 Med `Δρ` (Mean; Wins) | All-12 Rank / 201 (`p`; `q_BH`) | CPTAC-8 Med `Δρ` (Mean; Wins) | CPTAC-8 Rank / 201 (`p`; `q_BH`) | Ref `per_cohort_z` All-12 Med `Δρ` |
| :--- | :--- | :--- | :--- | :--- | ---: |
| `D136_NAD_Salvage` | **`+0.08707`** (`+0.10113`; `10/12`) | **`161/201`** (`p=0.80100`; `q=0.94527`) | `+0.08707` (`+0.10312`; `6/8`) | `82/201` (`p=0.40796`; `q=0.82587`) | `+0.03977` |
| `D140_Iron_Heme_Ferritin` | **`+0.04619`** (`+0.05283`; `9/12`) | **`190/201`** (`p=0.94527`; `q=0.94527`) | `+0.01837` (`+0.00181`; `5/8`) | `154/201` (`p=0.76617`; `q=0.82587`) | `+0.00288` |
| `D144_Pentose_Phosphate` | **`+0.05223`** (`+0.03008`; `9/12`) | **`186/201`** (`p=0.92537`; `q=0.94527`) | `+0.00442` (`-0.00582`; `5/8`) | `166/201` (`p=0.82587`; `q=0.82587`) | `+0.03557` |
| `D145_One_Carbon_Folate` | **`+0.07508`** (`+0.05340`; `9/12`) | **`172/201`** (`p=0.85572`; `q=0.94527`) | `+0.03002` (`+0.01499`; `5/8`) | `143/201` (`p=0.71144`; `q=0.82587`) | `+0.00560` |
| `D148_Cholesterol_Mevalonate` | **`+0.09887`** (`+0.08385`; `9/12`) | **`147/201`** (`p=0.73134`; `q=0.94527`) | `+0.12468` (`+0.08061`; `5/8`) | `51/201` (`p=0.25373`; `q=0.82587`) | `+0.01391` |
| `D149_DNA_MMR_NER` | **`+0.13229`** (`+0.10551`; `10/12`) | **`101/201`** (`p=0.50249`; `q=0.94527`) | `+0.07869` (`+0.03869`; `6/8`) | `94/201` (`p=0.46766`; `q=0.82587`) | `+0.06811` |

- **200-Random-Set Null Reference (`features_only_within_sample_z` `ΔSpearman ρ`, `is_control == true`):** All-12 `median Δρ`: median `+0.13240`, IQR `[+0.09516, +0.17728]`, q95 `+0.25210`, range `[+0.00535, +0.30703]`. CPTAC-8 `median Δρ`: median `+0.07355`, IQR `[+0.02140, +0.12451]`, q95 `+0.21524`, range `[-0.12157, +0.27847]`.

## Part B1 — Falsifiable Empirical Checks & Part B2 — Non-Falsifiable Algebraic/SMT Checks

- **Part B1 Falsifiable Empirical Checks:** `6/6` passed:
  - `[PASS]` `B1_1_exact_mse_decomposition_192_cptac_cells` — max |MSE - (bias² + scale² + corr_err)| = 1.07e-14 across 192 CPTAC cells (< 1e-10)
  - `[PASS]` `B1_2_few_shot_affine_recal_eliminates_catastrophic_r2` — Catastrophic ws cells (raw R² < -1, n=47): median R² lifted from -3.8322 to -0.0521; CPTAC-PAAD CD8A RidgeCV (n=12): -9.5322 -> +0.4725 (k=20)
  - `[PASS]` `B1_3_expression_matching_balance_200_sets` — curated mean=8.5584 vs 200-null mean=8.4420 (|diff|=0.1164, KS p=0.8923)
  - `[PASS]` `B1_4_shuffled_target_null_uninformative` — F0 shuffled target median R²=+0.00064, median |ρ|=0.05335
  - `[PASS]` `B1_5_predecessor_d148_d149_seed_reproduction` — D148 pc12_med=+0.01030 (orig +0.01102), ws_min=-7.3675; D149 ws_min=-18.9358 (orig -18.9358)
  - `[PASS]` `B1_6_exact_determinism_rerun` — D148 rerun max_abs_diff = 1.11e-16 across all 4 summary metrics (< 1e-12; 1-ULP float64 parallel-reduction bound)
- **Part B2 Non-Falsifiable Algebraic & SMT Checks (`counted_in_falsifiable_tally = False`):** `8/8` verified (SymPy + Z3; excluded from empirical falsifiable tally):
  - `[PASS]` `B2_1_sympy_mse_decomposition_exact` (`sympy`): `MSE(yhat, y) == (mu_h - mu_y)^2 + (s_h - r*s_y)^2 + (1 - r^2)*s_y^2`
  - `[PASS]` `B2_2_sympy_r2_ceiling_identity` (`sympy`): `R^2 == r^2 - (bias^2 + scale^2)/Var(y) <= r^2`
  - `[PASS]` `B2_3_sympy_affine_recal_achieves_r_squared` (`sympy`): `Optimal affine map (a*, b*) reduces MSE to (1 - r^2)*Var(y) so R^2_recal == r^2`
  - `[PASS]` `B2_4_z3_negative_r2_despite_high_r2` (`z3`): `For r^2 > 0.5, if bias^2 + scale^2 > r^2*Var(y) then R^2 < 0`
  - `[PASS]` `B2_5_z3_positive_affine_preserves_ranks` (`z3`): `For b > 0, x1 < x2 implies a + b*x1 < a + b*x2 (Spearman invariance)`
  - `[PASS]` `B2_6_z3_empirical_null_p_bounds` (`z3`): `For B = 200 and 0 <= k <= B, p = (1+k)/(B+1) in [1/201, 1]`
  - `[PASS]` `B2_7_z3_shift_fraction_in_unit_interval` (`z3`): `shift_mse_frac = (bias^2 + scale^2)/MSE in [0, 1]`
  - `[PASS]` `B2_8_z3_within_sample_z_zero_sum` (`z3`): `Within-sample z-score vector sums identically to zero`

## Opposite findings

- **Null result on curated pathway specificity (`23-2`):** Against `200` expression-matched random 5-gene sets, only `0/6` curated axes clear BH-FDR `q < 0.05` on `per_cohort_z` all-12 `median ΔR²`, `0/6` clear `q < 0.05` on external CPTAC-8 `median ΔR²`, `0/6` clear `q < 0.05` on rank-invariant `features_only_within_sample_z` all-12 `median Δρ`, and `0/6` clear `q < 0.05` on CPTAC-8 `median Δρ`. Several axes that showed positive `median ΔR²` in earlier single-axis packages do NOT outperform arbitrary quintile-matched expressed genes.
- **Worst negative-`R²` `ΔR²` gains masked rank degradation, and positive `ws` `Δρ` is matched by random genes:** On the worst negative-`R²` `CPTAC_PAAD` `CD8A` `RidgeCV` cells (e.g., `D149_DNA_MMR_NER`, where `F2 -> F4` moved raw `R²` from `-21.2310` to `-12.4062`, an apparent `+8.82` jump), `Spearman ρ` actually **dropped** from `+0.7574` to `+0.6590` (`Δρ = -0.0984`). Meanwhile, although aggregate `ws` CPTAC-8 `median Δρ` across the `6` curated axes lies in `[+0.00442, +0.12468]`, the `200` random 5-gene sets achieve `median Δρ = +0.07355` (`q95 = +0.21524`), placing all `6` curated axes inside the null bulk (`ranks 51/201 to 166/201`, `q_BH = 0.82587`).
- **Few-shot recalibration requires labeled target samples and cannot exceed `r²`:** The 2-parameter `(a, b)` affine recalibration uses `k = 10` or `k = 20` labeled CPTAC samples (few-shot target adaptation, NOT zero-shot transfer) and can only remove `(bias² + scale²)` up to the correlation ceiling `r²`; on weak-correlation `CDH1` / tree-saturated cells (`r² ≈ 0`), `k = 20` OLS recalibration remains near `0` (slightly negative due to 2-parameter estimation variance).

## Exploratory

- Pure exploratory computational methodology and empirical null-calibration audit on public cBioPortal expression cohorts (`brca_metabric`, `paad_cptac_2021`, `luad_cptac_2020`). Zero clinical, therapeutic, or safety claims; zero NHANES access; all outputs `not human-checked`.

## Files opened

- `results/ext_d136_crosscohort_nad_salvage_kynurenine.json`
- `results/ext_d140_crosscohort_iron_heme_ferritin.json`
- `results/ext_d144_crosscohort_pentose_phosphate_g6pd.json`
- `results/ext_d145_crosscohort_one_carbon_folate_shmt2.json`
- `results/ext_d148_crosscohort_cholesterol_mevalonate.json`
- `results/ext_d148_crosscohort_cholesterol_mevalonate_facts.md`
- `results/ext_d149_crosscohort_dna_mmr_ner.json`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-07.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-08.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-09.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-10.md`
- `sim/ext_pr_check.py`
- `sim/writer_selfcheck.py`

## Search record

- Live cBioPortal REST API (`https://www.cbioportal.org/api`, `User-Agent: Python-urllib/3.11`): `/genes?pageSize=1500&pageNumber=0&projection=SUMMARY`, `/genes/fetch?geneIdType=HUGO_GENE_SYMBOL`, `/studies/{brca_metabric,paad_cptac_2021,luad_cptac_2020}/samples`, `/studies/brca_metabric/clinical-data?clinicalDataType=PATIENT&pageSize=10000&pageNumber={0..5}`, and `/molecular-profiles/{brca_metabric_mrna,paad_cptac_2021_mrna,luad_cptac_2020_mrna}/molecular-data/fetch`.
- Reviewed `origin/main` (`1714e351f5ed8e9c1e56b57890c645bd612fdcad`) JSONs for `D136`, `D140`, `D144`, `D145`, `D148`, `D149` plus `REV-2026-12-06-01` from off-main `origin/feedback/REV-2026-12-06-01` (not listed under `Files opened` because it is not on `origin/main`).

## Corrections after review

*Added by the review session (a language model, Claude), round REV-2026-12-06-02. Not human-checked.*

- **`23-1` and `23-2` answered, and the null recomputes exactly.** From the PSV, each curated axis's rank among the `200` random sets is exact under both scalings: `per_cohort_z` median `ΔR²` ranks from `63/201` (`D149`, `p = 0.31343`) to `166/201` (`D140`); `features_only_within_sample_z` median `ΔSpearman ρ` ranks from `101/201` (`D149`) to `190/201` (`D140`). **None of the six curated axes beats random gene sets.** That is the headline, and the file states it.
- **Part A table matches the PSV** (median `(bias²+scale²)/MSE` and recalibrated `R²` for all six axes). The per-cell MSE identity cannot be re-derived from this package: the JSON keeps per-axis summaries and the six worst cells, not the `96` cells. Its claimed maximum error (`1.07e-14`) is the writer's.
- **Read this beside the diagnosis:** after recalibrating on `20` target samples, the median `R²` is still negative for every axis (`-0.076` to `-0.123`). Scale explains why the raw values were catastrophic; it does not make the transfer useful.
- **Not in the PSV:** null rows for the `8` CPTAC-only cells. The CPTAC-only ranks in the facts cannot be recomputed from the PSV (see instruction `24-2`).
- **Live values confirmed:** `CPTAC_PAAD` `140` and `CPTAC_LUAD` `110` non-null `CD8A` mRNA samples. The script (sha256 verified) only reads from `www.cbioportal.org`.
