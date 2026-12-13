Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked). Random-panel audit runs strictly inside #285's 10,655 MSK-MET training patients; prospective n=4,675 hold-out protocol is NOT RUN (0/4,675 hold-out patients queried or evaluated).
> **Feedback read:** REV-2026-12-09-10 (10-1..10-5) — changed: audited D228's Curated_65_H20 strictly inside n_train=10,655 against plain All_IMPACT468_H20 (469 genes) and zero-gene Instability_Only_H20 (10-1), ran B=200 alteration-frequency-matched random 65-gene panels across 5 IMPACT468 quintiles flagging share >= 50.0% per #335 (10-4), rejected Curated_65_H20 over Instability_Only_H20 (REJECTED_DOMINATED_IN_TRAIN), and specified Instability_Only_H20 with unbiased within-(fold, primary) n=4,675 power preflight (0/4,675 hold-out samples touched); not changed: zero GeoMx spatial-curvature cohort added (05-3/06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4/06-4; 65 modules on origin/main after D225), and zero mechanistic citation of the unrun #316 blend test (06-4)

Inside 10,655 MSK-MET training patients, zero-gene Instability_Only_H20 outperforms Curated_65_H20 (+0.04200 vs +0.03870 AUROC, -0.001185 vs -0.000704 Brier) while Curated_65_H20 beats All_IMPACT468_H20 (+0.02358 AUROC). RandomMatched65_H20 retains 72.8% of AUROC gain (#335 flagged), so Part 2 selects Instability_Only_H20 (not Curated_65_H20) for untouched n=4,675.

# Loop D235 Facts — `OrgaGemma v5` `IMPACT468` Full-Panel Baseline (`10-1`), `LL-16` Matched Random `65`-Gene Panel Audit (`10-4`), & Untouched `n = 4,675` Prospective Protocol (`ext/D235`)

## Rule commit seen: `f188cb07fba13641f8293075f5fe76c0cf240fb4`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `sim/orgagemma_v3.py`
- `sim/orgagemma_v4.py`
- `results/orgagemma_v3_metastatic_rows.psv`
- `results/orgagemma_v4_subtype_20261208.json`
- `results/ext_d220_orgagemma_v4_external_line_closure_01_3.json`
- `results/ext_d226_geo_epic_enhancer_methylation_registered_run.json`
- `results/ext_d228_orgagemma_v5_karpathy_autoresearch_21_hypotheses.json`

## Search record

### 1. Exact `#285` Split Isolation, `D228` Parity, & Zero Hold-Out / `D220` Touch
- **Exact `n_train = 10,655` Isolation (`0` Discrepancy vs `#285` & `D228`):** Verified `sample_sha256 = ff04df09ecbd0b53` across all `25,775` `msk_met_2021` samples (`41` `(primary, subtype)` cells, `10,655` train, `4,675` untouched hold-out, `0` cell-count discrepancies vs `results/orgagemma_v4_subtype_20261208.json`). Somatic mutations (`31,637` on `Curated_65`; `80,633` across `IMPACT468`) and high-level CNAs `|val| >= 2` (`7,436` on `Curated_65`; `30,532` across `IMPACT468`) were queried **only for the `10,655` training sample IDs** (`overlap_with_pr285_test = 0`, `overlap_with_d220_closed_1088 = 0`).
- **Exact `D228` & Sufficient-Statistics Solver Equivalence (`< 1e-13`):** Both `H00` (`within_primary_auroc = 0.534846`, `mean6_brier = 0.176940`) and `Curated_65_H20` (`within_primary_auroc = 0.573542`, `mean6_brier = 0.176236`) match merged `D228` with `max_abs_diff = 0.00e+00`, and fast sufficient-statistics ridge matches explicit solving with `max_abs_diff = 0.00e+00`.
- **`IMPACT468` `5`-Quintile Alteration-Frequency Matching (`LL-16`, `10-4`):** Live `/api/gene-panels/IMPACT468` holds `469` genes (`64/65` of `Curated_65` are on `IMPACT468`; `ACVR2A` is absent from `IMPACT468` with `0/10,655` alterations in training). Stratifying all `469` `IMPACT468` genes into `5` alteration-frequency quintiles inside `n_train = 10,655` yields non-curated donor pool sizes `[94, 89, 85, 78, 59]` vs `Curated_65` bin targets `[1, 5, 8, 16, 35]` (donor/target ratios `1.69x` to `94.00x`, total disjoint donor pool `405` genes). PSV stores `1,748` rows (`148` primary `is_control == false`, `1,600` `is_control == true` draws across `8` series x `B = 200`, `0` duplicate keys, `library_warnings_captured = 0`).

### 2. Part 1 — `Curated_65_H20` vs `All_IMPACT468_H20`, `Instability_Only_H20`, & `B = 200` Matched Random `65`-Gene Panels (`n = 10,655`, `5`-Fold OOF)

| Model Arm (`5`-Fold OOF, `n = 10,655`) | Genes (`Instability`) | Within-Prim AUROC (`Delta`) | Mean-6 Brier (`Delta`) | `Rel/Res` Ratio | Matched Random Share (`AUROC` / `Brier`, `#335`) | `p_emp` (`AUROC` / `Brier`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `H00` (`OrgaGemma v4` Subtype Baseline) | `0` (`No`) | `0.53485` (`+0.00000`) | `0.176940` (`+0.000000`) | `NA` | `NA` | `NA` |
| `Curated_65_H20` (`D228` Top Kept Pivot) | `65` (`Yes`) | `0.57354` (`+0.03870`) | `0.176236` (`-0.000704`) | `0.026x` | `72.8%` (FLAG_GE50) / `20.9%` (OK_LT50) | `0.00498*` / `0.00498*` |
| `All_IMPACT468_H20` (Plain Full Panel, `lam=6/10`) | `469` (`Yes`) | `0.55843` (`+0.02358`) | `0.176917` (`-0.000022`) | `-0.284x` | `NA` | `NA` |
| `All_IMPACT468_ScaledLam_H20` (`lam=43.3/72.2`) | `469` (`Yes`) | `0.56433` (`+0.02948`) | `0.176746` (`-0.000193`) | `0.119x` | `NA` | `NA` |
| `Instability_Only_H20` (`TMB/FGA/MSI` Only) | `0` (`Yes`) | `0.57684` (`+0.04200`) | `0.175755` (`-0.001185`) | `0.032x` | `NA` | `NA` |
| `RandomMatched65_H20` (`B=200` Mean +/- SD) | `65` (`Yes`) | `0.56300` (`+0.02815` +/- `0.00237`) | `0.176792` (`-0.000147` +/- `0.000081`) | `NA` | `ctrl` | `NA` |
| `Curated_65_GenesOnly_H20` (Ablation) | `65` (`No`) | `0.56211` (`+0.02727`) | `0.176601` (`-0.000338`) | `-0.003x` | `32.5%` (OK_LT50) / `-39.9%` (OK_LT50) | `0.00498*` / `0.00498*` |
| `All_IMPACT468_GenesOnly_H20` (Ablation) | `469` (`No`) | `0.55403` (`+0.01919`) | `0.176981` (`+0.000041`) | `-5.759x` | `NA` | `NA` |
| `RandomMatched65_GenesOnly_H20` (`B=200`) | `65` (`No`) | `0.54371` (`+0.00887` +/- `0.00291`) | `0.177074` (`+0.000135` +/- `0.000059`) | `NA` | `ctrl` | `NA` |

- **Exploratory Floor & `#335` Flag Disclosure (`06-3`):** At `B = 200`, empirical p-values sitting on the `1/201 = 0.00498` floor (`*`) are unrankable exploratory bounds (`4/4` comparisons in the table sit on `1/201`). This training-only audit reports uncorrected one-sided empirical p-values across an exploratory family of `4` comparisons (`2` arms x `2` metrics), whereas the prospective `n = 4,675` hold-out uses a single primary test (`0` multiplicity). Under `#335`, `matched_null_share_pct >= 50.0%` is **FLAGGED**: `RandomMatched65_H20` (`with instability`) captures `72.8%` (`>= 50.0%`, FLAGGED) of `Curated_65_H20`'s AUROC gain over `H00` and `20.9%` (`< 50.0%`) of its Brier reduction, whereas stripping instability (`Curated_65_GenesOnly_H20`) drops random-panel AUROC share to `32.5%` (`< 50.0%`) while random `65`-gene panels degrade Brier (`+0.000135` vs `Curated_65_GenesOnly` `-0.000338`).

### 3. Part 2 — Prospective Single-Model Hold-Out Specification & Unbiased `n = 4,675` Power Preflight (`NOT RUN` on `4,675`)
- **Selected Single Candidate (`Instability_Only_H20`, `0` Genes) & Rejection of `Curated_65_H20` (`holdout_protocol_sha256 = 9c0f3715fb442990`):** While `Curated_65_H20` outperforms plain `All_IMPACT468_H20` (`+0.01511` AUROC, `-0.000681` Brier), zero-gene `Instability_Only_H20` strictly dominates `Curated_65_H20` inside `n_train = 10,655` (`+0.00330` AUROC, `-0.000481` Brier; adding `65` curated genes degrades training OOF AUROC by `-0.00330` and worsens Brier by `+0.000481` -> **`curated_65_vs_instability_only_status = REJECTED_DOMINATED_IN_TRAIN`**). Therefore, Part 2 designates **`Instability_Only_H20`** (`4` within-primary rank-quantile instability features `Q_TMB/Q_FGA/Q_MSI/MSI_Instable`, `0` curated genes, `lam_pan = 6.0`, `lam_prim = 10.0`, inner `1/4` temperature grid `[0.05..1.25]`) as the sole prospective `OrgaGemma v5` candidate awaiting owner promotion into `protocol/` before touching `n = 4,675`.
- **Single Primary Hold-Out Test & Joint PASS Criteria (`n = 4,675`, `0` Hold-Out Peeking):** Against `H00` (`#285` subtype baseline) using `10,000`-draw paired patient bootstrap (`seed = 20261209`): (1) `Delta_within_AUROC > 0` with `95% CI_lo > 0`; (2) `Delta_mean6_Brier < 0` with `95% CI_hi < 0`; (3) `Delta_Reliability <= 0.25 * max(Delta_Resolution, 0)` (calibration-inflation guard). Secondary diagnostic on the same hold-out bootstrap: compare `Curated_65_H20` minus `Instability_Only_H20` to test whether the `65` genes remain null/negative out-of-sample.
- **Unbiased Within-`(fold, primary)` Power & MDE Preflight for `Instability_Only_H20` (`B_pow = 200` stratified `n = 4,675` OOF draws from `n_train = 10,655`):** Evaluated strictly within `(fold, primary)` matching Part 1 (`0` cross-fold pooling bias): expected `Delta_within_AUROC = +0.04287` (`SE = 0.00517`, `MDE_80 = +0.01449`, analytical power `1.0000`, empirical subsample power `1.000`); expected `Delta_mean6_Brier = -0.001197` (`SE = 0.000254`, `MDE_80 = -0.000712`, analytical power `0.9970`, empirical subsample power `1.000`); `rel_to_res <= 0.25` pass rate `0.995`; **joint power = `0.995` -> `REGISTRABLE`**. Across those same `200` `n = 4,675` draws, `Curated_65_H20 - Instability_Only_H20` averages `-0.00230` (`SE = 0.00455`) AUROC and `+0.000455` (`SE = 0.000259`) Brier (`frac > 0 = 0.335`).

## Opposite findings

1. **Zero-Gene `Instability_Only_H20` Strictly Dominates `Curated_65_H20` Inside Training (`+0.04200` vs `+0.03870` AUROC, `-0.001185` vs `-0.000704` Brier):** Adding `65` binary gene indicators (`lam_pan = 6.0`) on top of `[Q_TMB, Q_FGA, Q_MSI, msi_inst]` degrades out-of-fold discrimination (`-0.00330` AUROC) and increases Brier error (`+0.000481`), causing `Curated_65_H20` to be **rejected** (`REJECTED_DOMINATED_IN_TRAIN`) in favor of `Instability_Only_H20` and explaining why `RandomMatched65_H20` retains `72.8%` (`>= 50.0%` FLAGGED under `#335`) of `Curated_65_H20`'s AUROC gain.
2. **Full `IMPACT468` (`469` Genes) Performs Worse Than Both `Curated_65_H20` and Matched Random `65`-Gene Panels (`-0.000022` Brier):** Including all `469` `IMPACT468` genes at `lam = (6, 10)` destroys nearly all Brier gain (`-0.000022` vs `-0.000704`), and even proportional ridge scaling (`lam = 43.3 / 72.2`) still trails `Curated_65_H20` (`+0.02948` AUROC, `-0.000193` Brier), confirming severe high-dimensional overfitting without curation.
3. **`ACVR2A` Is Absent From `IMPACT468` (`0/10,655` Alterations) and `Curated_65` Is Heavily Enriched in High-Frequency Genes:** `64/65` of `D228`'s curated panel belong to `IMPACT468` (`ACVR2A` is missing and all-zero), and `35/65` curated genes fall in the top alteration-frequency quintile (`> 2.78%`). Even when stripped of `TMB/FGA/MSI` (`Curated_65_GenesOnly_H20`), curated genes retain `+0.02727` AUROC (`32.5%` random share) and `-0.000338` Brier (`0` random-panel improvement: `+0.000135`).

## Exploratory

All outputs in `ext_d235_orgagemma_v5_prereg_and_random_panel_null_audit.json`, `ext_d235_orgagemma_v5_prereg_and_random_panel_null_audit_summary.psv`, and `ext_d235_orgagemma_v5_prereg_and_random_panel_null_audit_facts.md` are `not human-checked` exploratory research artifacts strictly inside `#285`'s `10,655` training patients (`cpu_only`, `gpu_pr_ready == false`, `n_holdout_evaluated = 0`, runtime `314.36s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims, zero NHANES data, zero touch of `#285`'s `4,675` hold-out or `D220`'s `1,088` patients, zero Lean #66 modules, zero new GeoMx packages, and zero edits outside `ext_d235_orgagemma_v5_prereg_and_random_panel_null_audit_*`. Verifier receipts: live `VERIFIER: PASS (live_msk_met_and_impact468; n_train=10655; psv=1748; prim=148; ctrl_series=8; diff=2.24e-07)`; offline `VERIFIER: PASS (offline_verified; n_train=10655; psv=1748; prim=148; ctrl_series=8; diff=2.24e-07)`.

## Corrections after review

Round `REV-2026-12-09-11`, written by a language model (Claude), not human-checked.

- **Error in the first paragraph.** "Curated_65_H20 beats All_IMPACT468_H20 (+0.02358 AUROC)" is wrong. `+0.02358` is the gain of `All_IMPACT468_H20` over the baseline. The gain of `Curated_65_H20` over `All_IMPACT468_H20` is `+0.01511` (`0.03870 - 0.02358`), as the JSON (`curated65_vs_all_impact468_delta_auroc`) and section 4 say.
- **Recomputed, correct.** Matched-null share: `0.02815 / 0.03870 = 72.7 %`, flagged under the corrected rule. Matched random 65-gene panels reproduce most of the curated panel's gain, and the zero-gene instability arm (TMB, FGA, MSI) does better than the curated panel. This is an honest result: the genes add nothing over the instability measures inside the training set.
- **Not yet registered.** The hold-out protocol for the `4,675` untouched patients needs the owner's registration under `protocol/` before any of them is read.
- **Not re-run:** the fits and the 200 random panels. They use `#285` training data, which were not downloaded again.
