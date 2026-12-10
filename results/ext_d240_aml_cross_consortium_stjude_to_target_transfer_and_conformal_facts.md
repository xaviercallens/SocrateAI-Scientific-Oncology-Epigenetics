Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-02 (02-1, carrying REV-2026-12-10-01: 01-1; REV-2026-12-09-12: 12-1; REV-2026-12-09-11: 11-1..11-5) — changed: on zero-overlap `aml_stjude_2024` (`n=887`) x `aml_target_gdc` (`n=384` WES+TPM, `n=1951` AGE+TPM), `Target_ZScore_Aligned` vs `Plain_Log1p_TrainZ_Baseline` lifts AGE `R^2` (`+0.2339` / `+0.2991`, `p_boot=0.0002`) and lowers `TARGET->StJude` Brier (`-0.0198`) while tying driver AUROC (`10,000`-draw paired bootstrap, zero residual permutations); `Curated_30` vs `B=200` random panels yields `0.7208` vs `0.6464` (`66.3%` flagged) and AGE `0.1753` vs `0.0610` (`34.8%` share); not changed: zero OrgaSim-Topo geometry (10-3), zero GeoMx (05-3), zero 3rd EPIC methylation cohort (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module (65 modules on origin/main after D225), zero touch of D234's 3 cohorts or D235's 4,675 held-out patients (11-2), zero mechanistic citation of the running #316 blend test (06-4), and 0/48 CCLE drugs (23-3).

Across AML cohorts (`n=887`/`n=1951`), `Target_ZScore_Aligned` beats `Plain_Log1p_TrainZ_Baseline` on AGE `R^2` (`+0.2339`, `+0.2991`, `p_boot=0.0002`) and `TARGET->StJude` Brier (`-0.0198`), while driver AUROC ties. `Curated_30` beats random panels (`0.7208` vs `0.6464`, share `66.3%`), and random panels keep `34.8%` of `StJude->TARGET` AGE gain.

# Loop D240 Facts -- Exploratory Cross-Consortium AML Transfer (`aml_stjude_2024` CPM <-> `aml_target_gdc` TPM), 10,000-Draw Paired Bootstrap (`10-1`/`11-3`), Matched `cov = 0.900` Conformal (`24-4`), and Random 30-Gene Panels (`10-4`, `ext/D240`)

## Rule commit seen: `45edd94dce85da07b06a0a296df59922ceab9835`
- Parent commit on `origin/main` (`45edd94`, `65` Lean modules after `D225`; zero new Lean modules added here). Unmerged feedback rounds `REV-2026-12-10-02`, `REV-2026-12-10-01`, `REV-2026-12-09-12`, and `REV-2026-12-09-11` were read from `origin/feedback/REV-*` and are cited in prose only.

## Files opened
- `INSTRUCTIONS.md`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d236_aml_stjude_2024_panel_vs_random_and_multiomic_conformal.json`
- `results/ext_d237_ccle_2025_chromosomal_instability_baseline_null_random_panels.json`
- `results/review-feedback/FEEDBACK-REV-2026-12-06-02.md`

## Search record

### 1. Live Cross-Consortium Cohort Provenance, API Scope & Zero Overlap (`15-3`, `10-3`, `11-2`)
- **Non-`OrgaSim-Topo` & Fresh Target Disclosure:** `aml_target_gdc` has `0` prior mentions on `origin/main`. Zero Ricci curvature, Hodge, Sheaf, FGW-OT, GeoMx, EPIC methylation, or D234/D235 cohorts/patients are touched. `0/48` CCLE drug overlap (`23-3`). Exploratory research only (`0` clinical/diagnostic/prognostic/dosing claims).
- **Live cBioPortal API Pagination (`User-Agent: Python-urllib/3.11`, `truncated_false_verified = 1`):**
  - `aml_stjude_2024`: `allSampleCount=887` = `887` unique `SJ*` patients; `clinicalDataType=PATIENT` (`pageSize=10000`, `pageNumber=0`): `8835` rows (`1` page); `clinicalDataType=SAMPLE` (`pageSize=10000`, `pageNumber=0..1`): `18800` rows (`2` pages). `aml_stjude_2024_mrna_seq_cpm` stores `log2(CPM)`, converted cleanly via `log1p(2**val)` to `log1p(CPM)`. `DIAGNOSIS_AGE` covers `n=869` (`mean=9.1391`, `sd=6.0198` yrs).
  - `aml_target_gdc`: `2490` patients on `/patients` endpoint, `2766` samples across `2274` unique `TARGET-*` patients (`2613` TPM samples, `584` WES samples). Deterministic primary deduplication (`09A > 03A > 04A > 40A > ...`) yields `n=384` unique patients with same-sample TPM + WES, and `n=1951` unique patients with TPM + uncensored `-DAYS_TO_BIRTH / 365.25` (`mean=9.7655`, `sd=6.3472` yrs; raw `AGE` column is lower-censored at `18.0` so excluded). `clinicalDataType=PATIENT` (`pageSize=10000`): `25863` rows (`3` pages); `clinicalDataType=SAMPLE` (`pageSize=10000`): `14981` rows (`2` pages).
  - **Zero Patient Overlap Verified:** exact=`0`, normalized=`0`, substring=`0`.
  - **Top 4 Shared Driver Mutations (`>= 25` positives in BOTH cohorts):** `NRAS` (`188` / `105`), `WT1` (`116` / `43`), `KIT` (`88` / `49`), `FLT3` (`79` / `51`). (Also >=25 in both: `KRAS` `78`/`44`, `NPM1` `67`/`41`.)
  - **PSV Integrity (`21-3`, `24-1`, `24-2`):** `ext_d240_aml_cross_consortium_stjude_to_target_transfer_and_conformal_summary.psv` holds `1182` rows (`382` primary `is_control == false`, `800` control draws `is_control == true`, `0` duplicates, `0` NaN/nulls, `library_warnings_captured=0`).

### 2. Part A (`10-1` + `11-3`): Cross-Consortium Domain Alignment vs `Plain_Log1p_TrainZ_Baseline` (`10,000`-Draw Paired Bootstrap)
- **Driver Mutation Prediction (Top-4 Mean AUROC & Mean Brier; BH-FDR multiplicity correction `q_bh4` across 4 comparisons):**

| Direction | Arm | Mean AUROC | Mean Brier | Delta AUROC vs Plain (95% Boot CI, `p_boot`, `q_bh4`) | Delta Brier vs Plain (95% Boot CI, `p_boot`, `q_bh4`) |
|---|---|---|---|---|---|
| `StJude_to_TARGET` | `Plain_Log1p_TrainZ_Baseline` | `0.7165` | `0.1266` | 0.0000 (plain null) | 0.0000 (plain null) |
| `StJude_to_TARGET` | `Target_ZScore_Aligned` | `0.7208` | `0.1262` | +0.0043 ([-0.0047, +0.0134], p=0.3386, q=0.4514) | -0.0004 ([-0.0053, +0.0043], p=0.8751, q=0.8751) |
| `StJude_to_TARGET` | `WithinSample_RankQuantile_Aligned` | `0.6833` | `0.1347` | -0.0332 ([-0.0688, +0.0024], p=0.0684, q=0.1368) | +0.0081 ([+0.0017, +0.0142], p=0.0116, q=0.0155) |
| `TARGET_to_StJude` | `Plain_Log1p_TrainZ_Baseline` | `0.7551` | `0.1262` | 0.0000 (plain null) | 0.0000 (plain null) |
| `TARGET_to_StJude` | `Target_ZScore_Aligned` | `0.7541` | `0.1064` | -0.0010 ([-0.0094, +0.0071], p=0.8037, q=0.8037) | -0.0198 ([-0.0253, -0.0142], p=0.0002, q=0.0004) |
| `TARGET_to_StJude` | `WithinSample_RankQuantile_Aligned` | `0.7097` | `0.1357` | -0.0454 ([-0.0625, -0.0290], p=0.0002, q=0.0008) | +0.0096 ([+0.0064, +0.0129], p=0.0002, q=0.0004) |

- **Continuous `AGE` Conformal Transfer (`ALPHA_GRID` 16 alphas `[0.01..0.48]`, exact `cov = 0.900`, `bracket_ok = 1` across 8/8 curves, BH-FDR `q_bh4` across 4 comparisons):**

| Direction | Arm | Ext `R^2` | `nom_010` (`cov`, `w`, `wink`, `W/Marg`) | `cov=0.900` (`matched_w`, `matched_wink`, `W/Marg`, `dWink_vs_C0`) | Boot vs Plain (`Delta_R2` & `Delta_nom010_Wink`, 95% CI, `p_boot`, `q_bh4`) |
|---|---|---|---|---|---|
| `StJude_to_TARGET` | `C0_NoModel_Marginal` | `-0.0097` | `0.8785, 17.2000, 21.1450, 1.0000` | `17.6119, 22.0779, 1.0000, +0.0000` | C0 marginal reference |
| `StJude_to_TARGET` | `Plain_Log1p_TrainZ_Baseline` | `-0.0586` | `0.7627, 16.9313, 27.0209, 0.9844` | `21.4375, 32.1687, 1.2172, +10.0909` | plain baseline null |
| `StJude_to_TARGET` | `Target_ZScore_Aligned` | `+0.1753` | `0.8867, 16.9313, 21.5825, 0.9844` | `17.3879, 22.4744, 0.9873, +0.3965` | dR2=+0.2339 ([+0.1850, +0.2853], p=0.0002, q=0.0002); dW=-5.4384 ([-6.5715, -4.2887], p=0.0002, q=0.0002) |
| `StJude_to_TARGET` | `WithinSample_RankQuantile_Aligned` | `+0.1416` | `0.8960, 17.9221, 21.2287, 1.0420` | `18.0342, 21.4185, 1.0240, -0.6594` | dR2=+0.2002 ([+0.1568, +0.2466], p=0.0002, q=0.0002); dW=-5.7922 ([-6.8163, -4.7624], p=0.0002, q=0.0002) |
| `TARGET_to_StJude` | `C0_NoModel_Marginal` | `-0.0108` | `0.9137, 18.1273, 19.1261, 1.0000` | `17.6233, 18.8027, 1.0000, +0.0000` | C0 marginal reference |
| `TARGET_to_StJude` | `Plain_Log1p_TrainZ_Baseline` | `-0.1154` | `0.8400, 18.0183, 26.2535, 0.9940` | `20.7226, 29.1890, 1.1759, +10.3863` | plain baseline null |
| `TARGET_to_StJude` | `Target_ZScore_Aligned` | `+0.1837` | `0.9206, 18.0183, 20.6825, 0.9940` | `17.3605, 20.2920, 0.9851, +1.4893` | dR2=+0.2991 ([+0.2196, +0.3817], p=0.0002, q=0.0002); dW=-5.5710 ([-7.0105, -4.1832], p=0.0002, q=0.0002) |
| `TARGET_to_StJude` | `WithinSample_RankQuantile_Aligned` | `-0.0338` | `0.8504, 17.4093, 24.2497, 0.9604` | `19.2132, 26.4317, 1.0902, +7.6290` | dR2=+0.0816 ([+0.0424, +0.1229], p=0.0002, q=0.0002); dW=-2.0038 ([-2.8501, -1.1499], p=0.0002, q=0.0002) |

### 3. Part B (`10-4` `LL-16`): `Curated_30` vs `B = 200` Expression-Matched Random 30-Gene Panels
- **Stratification:** `814` complete shared protein-coding genes (`mean > 0.1`, `sd > 0.1` in both cohorts) across `5` mean-expression quintiles (`min_stratum_donor_ratio = 9.3333`; `curated_mean_expr = 3.5657` vs `random_mean_expr = 3.4220`; `curated_mean_sd = 1.2519` vs `random_mean_sd = 0.6454`). Floor = `1/201 = 0.004975` (unrankable exploratory ties, `06-3`); BH-FDR `q_bh` across `4` Part B tests.

| External Task (`Target_ZScore_Aligned`) | `n_tr` / `n_te` | `Curated_30` Obs | `B=200` Random Mean (SD) | Rank `/201` | `p_emp` (`q_bh`) | `matched_null_share_pct` (`11-4` / `#335`) |
|---|---|---|---|---|---|---|
| `Top4_Mut_Mean_AUROC_StJude_to_TARGET` | `887/384` | `0.7208` | `0.6464` (`0.0290`) | `1/201` | `0.004975` (`0.009950`) | `66.3%` (`#335` >=50% flagged) |
| `Top4_Mut_Mean_AUROC_TARGET_to_StJude` | `384/887` | `0.7541` | `0.6754` (`0.0183`) | `1/201` | `0.004975` (`0.009950`) | `69.0%` (`#335` >=50% flagged) |
| `AGE_Ext_R2_StJude_to_TARGET` | `869/1951` | `0.1753` | `0.0610` (`0.0968`) | `10/201` | `0.049751` (`0.049751`) | `34.8%` (`< 35%`) |
| `AGE_Ext_R2_TARGET_to_StJude` | `1951/869` | `0.1837` | `0.0358` (`0.0621`) | `3/201` | `0.014925` (`0.019900`) | `19.5%` (`< 35%`) |

## Opposite findings

1. **Driver Mutation AUROC Is Statistically Tied Between `Target_ZScore_Aligned` and `Plain_Log1p_TrainZ_Baseline` (`2/2` Directions Straddle Zero):** Once `aml_stjude_2024_mrna_seq_cpm` (`log2(CPM)`) is converted cleanly to `log1p(CPM)`, `Target_ZScore_Aligned - Plain_Log1p_TrainZ_Baseline` gives `Delta_AUROC = +0.0043` (95% CI `[-0.0047, +0.0134]`, `p_boot = 0.3386`) on `StJude->TARGET` and `-0.0010` (95% CI `[-0.0094, +0.0071]`, `p_boot = 0.8037`) on `TARGET->StJude` (`StJude->TARGET` Brier also ties at `-0.0004`, `p_boot = 0.8751`).
2. **`WithinSample_RankQuantile_Aligned` Degrades Cross-Consortium Transfer Relative to `Plain_Log1p_TrainZ_Baseline`:** Ranking purely within the 30-gene vector discards global abundance shifts across correlated AML markers, lowering driver AUROC (`-0.0332`, `p_boot=0.0684` and `-0.0454`, `p_boot=0.0002`), raising Brier error (`+0.0081` and `+0.0096`), and leaving `TARGET->StJude` `AGE` `R^2` negative (`-0.0338`, `matched_w_over_marg = 1.0902`).
3. **`AGE` Conformal Intervals Remain Near-Marginal (`W/Marg >= 0.985`) and Lose to `C0_NoModel_Marginal` on `matched_winkler`:** Even after `Target_ZScore_Aligned` rescues `AGE` `R^2` and restores nominal coverage (`0.8867` vs Plain `0.7627`, and `0.9206` vs `0.8400`), its `matched_w_over_marg` stays near `1.0` (`0.9873` and `0.9851`, `near_marginal_uninformative`) and its `matched_winkler` trails `C0` in both directions (`delta_winkler_vs_c0 = +0.3965` and `+1.4893`).
4. **Random 30-Gene Panels Trigger `#335` (`>= 50%`) on Both Driver Mutation Tasks and Retain `34.8%` on `AGE StJude->TARGET`:** On driver AUROC, matched random panels retain `66.3%` (`StJude->TARGET`) and `69.0%` (`TARGET->StJude`), both flagged under `#335`. On `AGE StJude->TARGET`, random panels retain `34.8%` of the gain (`rank_201=10/201`, `p_emp=0.049751`), whereas `AGE TARGET->StJude` retains `19.5%` (`rank_201=3/201`, `p_emp=0.014925`). Also note `curated_mean_sd` (`1.2519`) exceeds `random_mean_sd` (`0.6454`).

## Exploratory

All outputs in `ext_d240_aml_cross_consortium_stjude_to_target_transfer_and_conformal.json`, `ext_d240_aml_cross_consortium_stjude_to_target_transfer_and_conformal_summary.psv`, and `ext_d240_aml_cross_consortium_stjude_to_target_transfer_and_conformal_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on `aml_stjude_2024` and `aml_target_gdc` (`cpu_only`, runtime `260.52s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES; `0/48` CCLE drug overlap (`23-3`); zero GeoMx (`05-3`); zero 3rd EPIC methylation cohort (`06-1`); zero Lean `#66` (`65` modules on `origin/main` after `D225`); zero `OrgaSim-Topo` geometry (`10-3`); zero touch of D234/D235 cohorts/patients (`11-2`); and zero mechanistic citation of the running `#316` blend test (`06-4`). Verifier receipts: live `VERIFIER: PASS (live_aml_stjude_2024_x_aml_target_gdc; stj=887; tgt_wes=384; tgt_age=1951; psv=1182; prim_checked=382; ctrl_series=4; max_diff=3.33e-16)`; offline `VERIFIER: PASS (offline_verified; stj=887; tgt_wes=384; tgt_age=1951; psv=1182; prim_checked=382; ctrl_series=4; max_diff=3.33e-16)`.

## Corrections after review

Round `REV-2026-12-10-03`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal `aml_target_gdc`: `2490` patients on `/patients` and `2766` samples. `aml_stjude_2024`: `887`.
- **Honest reading.** The gain of `Target_ZScore_Aligned` comes from standardising each cohort with its own feature statistics. That is a batch alignment, and it uses the target cohort's unlabelled features; the package should say so. It improves age `R^2` across consortia, but driver AUROC ties. The curated panel's share over random panels is `66 %`, which is flagged.
- **Not re-run:** the alignment, the fits and the bootstrap.
