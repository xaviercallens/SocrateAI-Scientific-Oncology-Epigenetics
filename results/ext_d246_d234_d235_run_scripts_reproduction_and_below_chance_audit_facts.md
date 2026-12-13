Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked). Exploratory receipt using simulated synthetic worlds (`D234`), already-used training data (`D235`, `n=10,655`), and merged `origin/main` JSON audits (`D242`-`D245`); zero new cohorts evaluated and zero held-out outcomes read (`04-2`, `06-2`).
> **Feedback read:** REV-2026-12-10-06 (06-1..06-3, answering 05-1..05-3 and carrying 04-2, 03-1..03-3) — changed: (05-1/05-2/06-2) committed full standalone `run_d234_phase2.py` (`16/16` selftest, `sha256=81a08ebf4c79...`) and `run_d235_holdout.py` (`11/11` selftest, `sha256=99c145303dc4...`) under `sim/` on owner-gated branch `origin/feat/d234-d235-registered-run-scripts` (`c34eff1`, rebased cleanly onto `origin/main` `68e19eb`) and reproduced all #360 targets bit-for-bit on simulated/already-used data BEFORE any new cohort package (`new_cohorts_evaluated=0`, `human_outcomes_evaluated=0`, `holdout_outcomes_evaluated=0`); (06-1) audited every classification arm across merged `D242`-`D245` and recomputed primary gains over `0.50` whenever Half-B or inner-CV baseline fell below `0.50` (`D242` BCLC RNA gain over `0.50` = `+0.2066` vs `+0.2933` baseline below chance; MVI RNA = `+0.1638` vs `+0.1754` baseline below chance) plus multiclass accuracy below majority-class chance on `D245` WGS-to-WES (`0.3564` vs `38/101=0.3762`); not changed: zero new cohorts ahead of script review (`06-2`), zero held-out outcome reads (`04-2`), zero GeoMx, zero EPIC methylation, zero Lean `#66` (`65` modules on `origin/main`), zero CCLE 48-drug overlap, and zero mechanistic citation of running `#316` blend test.

Committed D234/D235 sim/ scripts (c34eff1) pass #360 reproduction on simulated/train data with 0 held-out reads (D235 0.57684/H00 0.53485, Brier 0.17575, D234 Type-I 0.030/0.020, power 0.740/0.915). Under 06-1, D242 RNA gains over 0.50 are +0.1638 MVI and +0.2066 BCLC (baseline below chance).

# Loop D246 Facts -- Exploratory D234/D235 Registered Run-Scripts Reproduction Receipt (`05-1`/`05-2`/`06-2`) and Wave-64 Below-Chance Baseline Audit (`06-1`, `ext/D246`)

## Rule commit seen
Rule commit seen: `68e19eb96127d2efa7d21e45a588ed744e44c51c` (`origin/main`, 2026-12-10, after merges `#360` and `#362`-`#365`).
- Owner-gated scripts branch (ready to open/merge PR): `origin/feat/d234-d235-registered-run-scripts` at `c34eff1f912de655b8d4fc54d2779bcc715c9b48` (`2` added files ONLY under `sim/`: `run_d234_phase2.py` and `run_d235_holdout.py`).
- GitHub PR compare URL for the owner: `https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...feat/d234-d235-registered-run-scripts`

## Files opened
- `protocol/AMENDMENTS.md`
- `protocol/ORGASIM-TOPO-PHASE2-PREREG.md`
- `protocol/ORGAGEMMA-V5-HOLDOUT-PREREG.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `results/ext_d242_hcc_clca_2024_multiomic_mvi_bclc_baseline_null_and_random_panels_results.json`
- `results/ext_d243_coad_silu_2022_triomic_cms_recurrence_and_matched_random_panels_results.json`
- `results/ext_d244_mbn_mdacc_2013_multicenter_inductive_vs_transductive_bcell_transfer_results.json`
- `results/ext_d245_mbl_dkfz_2017_multicenter_wgs_sv_subgroup_and_conformal_age_results.json`

## Search record
- **Zero new external cohorts fetched (`06-2`):** Strictly obeys `06-2` ("This comes before any new cohort package"). No new cBioPortal, GEO, Zenodo, or BioStudies cohort was downloaded or evaluated (`new_cohorts_evaluated = 0`, `restricted_cohort_reads = 0`).
- **Already-used training/synthetic verification ONLY (`04-2`, `05-2`):**
  - `run_d234_phase2.py --reproduce-only`: pure-NumPy synthetic worlds (`SEED = 20261209234`, `B = 200`, `n in {300, 600, 1000}`, `human_outcomes_evaluated = 0`). Zero queries to `bll_target_gdc`, `coadread_dfci_2016`, or `ccrcc_sjuh_2023`.
  - `run_d235_holdout.py --reproduce-only`: strictly the already-used `n_train = 10,655` MSK-MET training rows (`sample_sha256 = ff04df09ecbd0b53...`, `n_holdout_pids_skipped_before_outcome_read = 7764`, `overlap_with_holdout_ids = 0`, `overlap_with_d220_ids = 0`, `holdout_outcomes_evaluated = 0`).
- **Retrospective `06-1` audit:** Read strictly from merged `origin/main` JSON artifacts (`D242`, `D243`, `D244`, `D245`) with zero refits.

## Part A -- D234 & D235 Registered Run-Scripts Reproduction Receipt (`05-1`, `05-2`, `06-2`, `#360`)

### A1. Committed Scripts Inventory (`origin/feat/d234-d235-registered-run-scripts` at `c34eff1`)
| Script (under `sim/` on branch `origin/feat/d234-d235-registered-run-scripts`) | Lines | SHA-256 (for `protocol/AMENDMENTS.md`) | Offline `--selftest` | `--reproduce-only` Gate | Hold-Out Outcomes Read |
| :--- | ---: | :--- | :--- | :--- | ---: |
| `run_d234_phase2.py` (`sim/` dir) | `2706` | `81a08ebf4c796a89c3dee1ab902b0372937d99aa834aa0c873b7697b0c013191` | `16/16 pass` | `REPRO_GATE: PASS` | `0` |
| `run_d235_holdout.py` (`sim/` dir) | `1636` | `99c145303dc454b3c778fa401c7b6783907b77cb90a69ba79a067976592c6f92` | `11/11 pass` | `REPRO_GATE: PASS` | `0` |

### A2. `D234` Simulated-Worlds Reproduction vs `#360` Tolerances (`SEED = 20261209234`, `B = 200`, `18/18` cells exact)
| Registered `#360` Check | Observed | Registered Tolerance | Gate |
| :--- | ---: | :--- | :--- |
| `R0_Null_Baseline_Only` (`n=600` Type-I) | `0.0300` | `<= 0.05` | `PASS` |
| `R0_Null_Baseline_Only` (`n=1,000` Type-I) | `0.0200` | `<= 0.05` | `PASS` |
| `R1_Planted_Weighted_Bridge` (`n=600` power) | `0.7400` | `0.74 +/- 0.10` | `PASS` |
| `R1_Planted_Weighted_Bridge` (`n=1,000` power) | `0.9150` | `0.92 +/- 0.10` | `PASS` |

- Secondary synthetic worlds reproduced bit-for-bit (`0.0` drift vs `D234` JSON): `R0_Isotropic_Stalk` Type-I `0.000` (`n=600`) / `0.000` (`n=1,000`); `R2_Planted_Heterophilic_Od_Sheaf` power `0.970` / `1.000`; `R0_Conformal_Null` Type-I `0.035` / `0.040`; `R3_Planted_Topo_Conformal` power `1.000` / `1.000`; `F5` exact curvature checks `max_abs_error = 1.11e-16`.
- CLI safety: `--run-registered` fails closed (`rc=2`) without both `--confirm-owner-authorized-holdout` and `--repro-passed` AND aborts before any cohort fetch if inline `--reproduce-only` breaches any tolerance.

### A3. `D235` Training-Split Reproduction vs `#360` Tolerances (`n_train = 10,655`, `0` hold-out outcomes read)
| Registered `#360` Check | Observed | Registered Tolerance | Abs Diff | Gate |
| :--- | ---: | :--- | ---: | :--- |
| `Instability_Only_H20` within-primary AUROC | `0.576843` | `0.57684 +/- 0.003` | `3.42e-06` | `PASS` |
| `Instability_Only_H20` mean-6 Brier | `0.175755` | `0.17575 +/- 0.0003` | `4.85e-06` | `PASS` |
| `H00` anatomical-prior baseline AUROC | `0.534846` | `0.53485 +/- 0.003` | `3.53e-06` | `PASS` |

- Isolation receipt: `n_cells = 41`, `pr285_cell_count_discrepancies = 0`, `n_holdout_pids_skipped_before_outcome_read = 7,764`, `overlap_with_holdout_ids = 0`, `overlap_with_d220_ids = 0`.
- CLI safety: `--run-holdout` fails closed (`rc=2`) without `--confirm-owner-authorized-holdout` AND aborts before loading hold-out rows if inline `--reproduce-only` breaches any tolerance.

## Part B -- Retrospective `06-1` Audit of Below-Chance Baselines Across Merged `D242`-`D245` (`origin/main`)

Rule `06-1` requires that whenever a baseline arm scores below `0.50` AUROC on Half B or in inner CV, each model's **primary** gain is reported over the `0.50` chance null control reference, while the contrast against that below-chance arm is demoted to secondary with the explicit wording `"baseline below chance"`. Note on multiplicity: this retrospective audit recomputes exact uncorrected arithmetic differences (`model - 0.50` vs `model - baseline`) without refitting models; original BH-FDR multiplicity adjustments and matched random control gene panels remain untouched in merged `D242`-`D245`. Across `D242`-`D245`:
- **`D242` (`hcc_clca_2024`):** `3` tasks have a below-chance `Plain_Clinical` arm (`MVI_Matched_MultiOmic` Half-B `0.4885`, `BCLC_Matched_MultiOmic` Half-B `0.4132` & inner-CV `0.2523`, `MVI_Full_WES` inner-CV `0.4894`). Removing the below-chance artifact trims `Plain_RNA_TopK` BCLC gain from `+0.2933` to **`+0.2066`** (`-0.0868` inflation removed) and MVI gain from `+0.1754` to **`+0.1638`** (`-0.0115` inflation removed).
- **`D243` (`coad_silu_2022`):** `Plain_Clinical` is above `0.50` on all tasks (`0.6765`, `0.6950`, `0.5227`); only `Plain_RNA_TopK` itself drops below `0.50` on M0 recurrence (`0.4880` tri-omic, `0.4408` full RNA), confirming `Fused_TriOmic` (`0.5145`) is `+0.0145` above `0.50` and still trails `Plain_Clinical` (`0.6765`).
- **`D244` (`mbn_mdacc_2013`):** `0` arms below `0.50` AUROC (`C0_ClassPrior = 0.5000`; all molecular arms `>= 0.7629`).
- **`D245` (`mbl_dkfz_2017`):** `0` arms below `0.50` macro-AUROC (`Plain_Clinical` macro-AUROC is `0.5897` on WGS-to-WES, `0.6289` on ICGC-to-External, `0.6706` within-cohort). However, on 4-class `accuracy` under `WGS_to_WES_Subgroup`, `Plain_Clinical_Baseline_Inductive` scores `0.3564` (and transductive `0.3267`), which falls below the WES majority-class chance accuracy (`38/101 = 0.3762`, Group 3), inflating accuracy contrasts over clinical by `+0.0198`.

### B1. `06-1` Recomputed AUROC Contrasts (Tasks With Below-Chance `Plain_Clinical` Baseline)
| Exp | Task | Model Arm | Model AUROC | Clinical Baseline (CV) | Primary Gain vs `0.50` | Secondary vs Clinical | Inflation Removed |
| :--- | :--- | :--- | ---: | :--- | ---: | :--- | ---: |
| `D242` | `MVI_Matched_MultiOmic` | `Plain_Mut_TopK` | `0.4765` | `0.4885` (CV `0.5520`) | **`-0.0235`** | `-0.0120` (baseline below chance) | `+0.0115` |
| `D242` | `MVI_Matched_MultiOmic` | `Plain_RNA_TopK` | `0.6638` | `0.4885` (CV `0.5520`) | **`+0.1638`** | `+0.1754` (baseline below chance) | `+0.0115` |
| `D242` | `MVI_Matched_MultiOmic` | `Fused_RNA_Mut` | `0.6467` | `0.4885` (CV `0.5520`) | **`+0.1467`** | `+0.1583` (baseline below chance) | `+0.0115` |
| `D242` | `MVI_Matched_MultiOmic` | `Fused_Clin_RNA_Mut` | `0.6430` | `0.4885` (CV `0.5520`) | **`+0.1430`** | `+0.1546` (baseline below chance) | `+0.0115` |
| `D242` | `MVI_Full_WES` | `Plain_Mut_TopK` | `0.5258` | `0.5245` (CV `0.4894`) | **`+0.0258`** | `+0.0012` (baseline below chance) | `-0.0245` |
| `D242` | `MVI_Full_WES` | `Fused_Clin_Mut` | `0.5396` | `0.5245` (CV `0.4894`) | **`+0.0396`** | `+0.0150` (baseline below chance) | `-0.0245` |
| `D242` | `BCLC_Matched_MultiOmic` | `Plain_Mut_TopK` | `0.5231` | `0.4132` (CV `0.2523`) | **`+0.0231`** | `+0.1098` (baseline below chance) | `+0.0868` |
| `D242` | `BCLC_Matched_MultiOmic` | `Plain_RNA_TopK` | `0.7066` | `0.4132` (CV `0.2523`) | **`+0.2066`** | `+0.2933` (baseline below chance) | `+0.0868` |
| `D242` | `BCLC_Matched_MultiOmic` | `Fused_RNA_Mut` | `0.6895` | `0.4132` (CV `0.2523`) | **`+0.1895`** | `+0.2762` (baseline below chance) | `+0.0868` |
| `D242` | `BCLC_Matched_MultiOmic` | `Fused_Clin_RNA_Mut` | `0.6909` | `0.4132` (CV `0.2523`) | **`+0.1909`** | `+0.2776` (baseline below chance) | `+0.0868` |

### B2. `D245` `WGS_to_WES_Subgroup` Multiclass Accuracy Below Majority-Class Chance (`38/101 = 0.3762`)
| Exp | Task | Model Arm | Model Acc | Majority Chance | Clinical Acc | Primary Gain vs Majority | Secondary vs Clinical |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `D245` | `WGS_to_WES_Subgroup` | `Mutations_Only_Inductive` | `0.4257` | `0.3762` (`38/101`) | `0.3564` | **`+0.0495`** | `+0.0693` (baseline below chance) |
| `D245` | `WGS_to_WES_Subgroup` | `Mutations_Only_Transductive` | `0.4653` | `0.3762` (`38/101`) | `0.3564` | **`+0.0891`** | `+0.1089` (baseline below chance) |
| `D245` | `WGS_to_WES_Subgroup` | `Clinical_Plus_Mutations_Inductive` | `0.4356` | `0.3762` (`38/101`) | `0.3564` | **`+0.0594`** | `+0.0792` (baseline below chance) |
| `D245` | `WGS_to_WES_Subgroup` | `Clinical_Plus_Mutations_Transductive` | `0.4851` | `0.3762` (`38/101`) | `0.3564` | **`+0.1089`** | `+0.1287` (baseline below chance) |

## Opposite findings
1. **Unnoticed owner-gated branch (`06-2`):** Although `feat/d234-d235-registered-run-scripts` was pushed before `REV-2026-12-10-06`, the automated review loop only tracks open GitHub PRs and `ext/` branches, so the scripts were not picked up until indexed here and flagged for PR opening (`https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...feat/d234-d235-registered-run-scripts`).
2. **Below-chance clinical baseline inflation (`06-1`):** In `D242`, using `Plain_Clinical` (`0.4132`, inner-CV `0.2523`) as the denominator overstated `Plain_RNA_TopK` BCLC gain by `+0.0868` (`+0.2933` vs `+0.2066` over `0.50`) and `MVI` gain by `+0.0115` (`+0.1754` vs `+0.1638` over `0.50`). In `D242` `MVI_Full_WES`, `Plain_Clinical` had inner-CV `0.4894 < 0.50` while Half-B was `0.5245`, so the gain over `0.50` (`+0.0258` `Plain_Mut`, `+0.0396` `Fused_Clin_Mut`) remains tiny and null.
3. **No held-out claims (`04-2`):** Reproducing `D234` synthetic worlds and `D235` `n_train = 10,655` confirms code-to-spec parity ONLY; it provides zero evidence about the locked `D234` cohorts or `D235` `4,675` held-out patients, which remain strictly unread until the main session runs the merged scripts.
4. **Exploratory & non-clinical scope:** All results here are exploratory software/statistical receipts with zero clinical, diagnostic, prognostic, or therapeutic claims.

## Reproduction & Verification
- Embedded stdlib verifier (`95` lines `<= 115`, `sha256=b3e63a8fe8186e660311339ac3cf3479225b666c5c8620e0a3137a799c0a2be4`): checks all `#360` tolerances, zero held-out reads, `100%` of PSV rows (`max_diff < 1e-12`), `06-1` arithmetic identities, and (without `--offline`) live git SHA-256 of both scripts on `origin/feat/d234-d235-registered-run-scripts`.

## Corrections after review

*Review round REV-2026-12-10-07, 2026-12-10, by a language model (Claude) in the main session. Not human-checked.*

- **Scripts re-run by the reviewer.** Scripts: `origin/feat/d234-d235-registered-run-scripts` at `c34eff1` (sha256 `81a08ebf…` and `99c14530…`, both confirmed). Run with `python3 -I -B`, after reading the code. Network calls are read-only GETs and POSTs to cBioPortal and the datahub; files are written only to temporary directories and `--out-json`.
  - **Self-tests:** `16/16` (D234) and `11/11` (D235).
  - **`--reproduce-only`:** `REPRO_GATE: PASS` for both.
    - **D235:** AUROC `0.5768434196639571`, Brier `0.17575484866708832`, `H00` `0.5348464663393707`. These are identical to the `D235` package. `n_train 10,655`; `7,764` held-out identifiers were skipped before any outcome column was read; overlap `0`.
    - **D234:** Type I `0.030` and `0.020`; power `0.740` and `0.915`. Runtime `837 s`.
  - The isolation boundary was read in the code: `v4.is_test(pid)` is checked before the row is parsed into fields (`load_msk_met_train_only`).
- **Values checked:**
  - `D245` WES majority class, live: Group 3 is `38` of `101`;
  - `D243` RNA arms below 0.5: `0.4880` and `0.4408`, as on `main`;
  - `D242` gains over chance: `+0.2066` and `+0.1638`.
- **Reviewer's erratum.** The reviewer's own `REV-2026-12-10-06` correction to `D245` was wrong, and this package is right:
  - In `D245`, `0.4635` and `0.3564` are **accuracies**. The clinical macro-AUROC is `0.6289` and `0.5897`, which is above chance.
  - The below-chance issue in `D245` concerns accuracy against the majority class (`0.3564 < 38/101`) on WGS to WES only.
  - The `D245` corrections section and `FEEDBACK-REV-2026-12-10-06` should be read with this erratum.
- **What this does not show.** Reproduction shows that the code matches the specification. It says nothing yet about the held-out patients or the three phase-2 cohorts.
