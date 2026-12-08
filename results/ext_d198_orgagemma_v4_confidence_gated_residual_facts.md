> **Feedback read:** REV-2026-12-08-03 (and REV-2026-12-08-04 carry-forward `04-1`; answering `03-1`, `03-2`, `03-3`, `03-4`, `04-1`, plus `01-1`, `01-3`, `10-1`, `10-2`; off-main feedback branches are omitted from `## Files opened`) — **`03-1`**: this data package contains strictly pure numbers, provenance SHA-256 receipts (`builder_script_sha256`), and a compact read-only `107`-line `verifier_script` (zero network calls, zero file writes, zero 1,000+ line pipeline script embedded in JSON); **`03-2`**: states in the very first sentence of `## Search record` the exact `%` share of every gain over `H0` already achieved by the strongest matched null (`Null_2_FreqMatchedNonDriverEpistasis`: `48.0%` for `v4_Raw` and `40.4%` for `v4_Gated_Support_Mod`); **`03-3`**: classifies any external `MSK-CHORD` gain that does not carry over to external clinical `brca_mbcproject_2022` in the very first sentence as a single-external-cohort **lead (not a cross-cohort result)**, explicitly naming `brca_mbcproject_2022` (`ANYTIME_PRD n = 166`, `ABST_MedR n = 242`) as the second fresh external cohort that tests it; **`03-4` & `04-1`**: answered `REV-2026-12-08-03` directly in this opening line; **`01-1`**: leads with external cohorts FIRST and discloses in sentence 1 that the 5-archetype `D187` vascular prior `log(A)` was chosen by the analyst after viewing `MSK-MET` tables; **`01-3`**: records live cBioPortal `/studies/<id>` `allSampleCount` totals (`25775`, `25040`, `379`) beside every filtered patient count; **`10-1` & `10-2`**: leads with strongest matched null `Null_2` FIRST with exact paired Wilcoxon `p` beside empirical `p`, and evaluates two subtype thresholds (`min_n = 50` vs `min_n = 20`), two shrinkage grids (`moderate` vs `conservative`), and two clinical breast observables (`ANYTIME_PRD` vs `ABST_MedR`).
> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-08. **PSV Filter:** `ext_d198_orgagemma_v4_confidence_gated_residual_summary.psv` holds `1698` data rows with lowercase `is_control` (`true`/`false`): `98` primary rows (`is_control == false`) and `1600` matched-null control rows (`is_control == true`, `B = 200` draws per null scope; `0` duplicate keys, `0/200` degenerate draws); filter `is_control == false` before aggregating primary metrics. Multiplicity (`multiplicity` / Benjamini-Hochberg FDR multiple-testing correction): applied across the `m = 8` headline external tests (`q_8`); `3/3` empirical null p-values sit on the `1/201 = 0.00498` floor, which cannot rank ties below that floor and is reported beside exact paired Wilcoxon `p`. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.

# Loop D198 Facts — `OrgaGemma v4` Confidence-Gated Residual and Matched-Null Share Audit on External `MSK-CHORD 2024`-Only (`n = 2358`) and `brca_mbcproject_2022` (`ext/D198`)

## Rule commit seen

Rule commit seen: `6ac035c2a1d3b173628ad56e5cbb24735b6c59a0`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d187_orgagemma_v3_anat_prior_and_seed_soil.json`
- `results/ext_d190_orgagemma_v3_entropy_null_and_external_anatprior.json`
- `results/ext_d194_orgagemma_v4_epistatic_vascular_external.json`

## Search record

### 1. External Headline Results FIRST (`03-2`, `03-3`, `01-1`, `10-1`, `10-2`) — Zero External Refit

- **Headline External Finding (`03-2` Null Share + `03-3` Single-Cohort Lead + `01-1` Analyst Prior Disclosure):** On external disjoint `MSK-CHORD 2024`-only (`n = 2358` unique metastatic patients, `0` patient overlap with `MSK-MET`, zero external refit; noting that the 5-archetype vascular drainage prior `log(A)` used inside `Base_Simple`, `v4_Raw`, and `v4_Gated` was chosen by the analyst in `D187` after viewing `MSK-MET` tables, making `MSK-MET` in-sample for the analyst), `v4_Gated_Support_Mod` (the top `MSK-MET` 5-fold CV confidence-gated residual model) gains `-0.01068` Brier vs `H0_v3Genomic_Ridge` (`0.64415` vs `0.65483`), of which **`40.4%`** (`-0.00432`) is generic extra freedom already achieved by the strongest matched null **`Null_2_FreqMatchedNonDriverEpistasis`** (`mean Brier = 0.65051 ± 0.00070`), leaving **`-0.00636`** specific gain (p <= 1/201 (0.00498, floor at B=200); exact paired patient Wilcoxon vs `Null_2` mean prediction `p = 0.01184`), while ungated `v4_Raw` gains `-0.01098` vs `H0` of which **`48.0%`** (`-0.00528`) is already achieved by `Null_2` (leaving `-0.00571` specific gain, Wilcoxon `p = 0.05519`); because this modest external improvement is tested against a second fresh external clinical cohort (`brca_mbcproject_2022`, `ANYTIME_PRD n = 166` and `ABST_MedR n = 242`, where `confidence gating modestly trims v4_Raw noise toward Base_Simple, but neither v4_Raw nor gated models significantly beat Base_Simple or H0`), the `MSK-CHORD` excess gain over `Null_2` is strictly a **single-external-cohort lead (not a cross-cohort result)**!
- **What the Strongest Matched Nulls Remove vs Cannot Refute (`10-1`):** **`Null_2_FreqMatchedNonDriverEpistasis`** (`B = 200` draws replacing `DRIVERS_15` with 15 frequency-matched non-driver IMPACT341 genes inside `FineSubtype x Gene_15`, holding `Coarse + Fine + log(A) + FGA + TMB + FineSubtype x (FGA + TMB)` fixed, evaluated on BOTH `v4_Raw` and `v4_Gated_Support_Mod`) removes generic `FineSubtype x Gene` interaction degrees-of-freedom overfitting, coarse/fine marginal calibration, vascular prior `log(A)` shift, and continuous `FGA`/`TMB` epistasis, while it cannot refute pan-cancer prevalence differences between the 15 named drivers and the remaining 30 IMPACT341 genes. **`Null_1_WithinSubtypeGenomicShuffle`** (`B = 200` draws shuffling `DRIVERS_15 + FGA + TMB` across patients within each fine subtype in `MSK-CHORD`) removes subtype base-rate and vascular prior calibration while preserving subtype-level mutational marginals, isolating strictly within-subtype genomic specificity (`v4_Gated_Support_Mod` vs `Null_1`: mean `0.68281 ± 0.00264`, p <= 1/201 (0.00498, floor at B=200), exact paired Wilcoxon `p = 1.525e-13`).
- **Does Confidence Gating (`Base_Simple + g(x) * Delta_logit`) Beat Ungated `v4_Raw` and `Base_Simple`?** On `MSK-CHORD` (`n = 2358`), `Base_Simple` (`Coarse + Fine + log(A)`, zero driver genes) achieves Brier `0.66456` (`Delta vs H0 = +0.00973`, Macro-AUROC `0.7445`). Adding the ungated epistatic residual (`v4_Raw`) changes Brier by `-0.02071` (`0.64385`, paired Wilcoxon vs `Base_Simple` `p = 2.628e-09`). Applying the zero-label confidence gate (`v4_Gated_Support_Mod`, mean external gate `g = 0.782 ± 0.134`) changes Brier vs `v4_Raw` by `+0.00030` (paired 95% bootstrap CI `[-0.00113, +0.00180]`, exact paired Wilcoxon `p = 0.8397`) and vs `Base_Simple` by `-0.02041` (Wilcoxon `p = 7.507e-14`): **v4_Gated_Support_Mod statistically ties ungated v4_Raw on external MSK-CHORD**.

#### Table 1 — External `MSK-CHORD 2024`-Only (`n = 2,358`, Zero External Refit, `min_n = 20` All Evaluated Subtypes)

| Model | Mean Gate `g` (`± SD`) | Ext Brier | `Delta Brier vs H0` (`95% CI`) | Exact Wilc `p` vs `H0` | Ext LogLoss | Ext Macro-AUROC | Ext Weighted TV |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: |
| `H0_v3Genomic_Ridge` | NA | `0.65483` | baseline | NA | `1.34650` | `0.7767` | `0.0992` |
| `Base_Simple` | NA | `0.66456` | `+0.00973` (`[+0.00631, +0.01298]`) | `3.155e-09` | `1.34353` | `0.7445` | `0.1015` |
| `v4_Raw` | NA | `0.64385` | `-0.01098` (`[-0.01624, -0.00608]`) | `1.566e-05` | `1.28864` | `0.7872` | `0.0921` |
| `v4_Gated_Support_Mod` | `0.782 ± 0.134` | `0.64415` | `-0.01068` (`[-0.01483, -0.00678]`) | `4.732e-08` | `1.28815` | `0.7876` | `0.0955` |
| `v4_Gated_Support_Cons` | `0.738 ± 0.155` | `0.64506` | `-0.00977` (`[-0.01361, -0.00599]`) | `1.283e-08` | `1.28995` | `0.7875` | `0.0975` |
| `v4_Gated_Margin_Mod` | `0.674 ± 0.075` | `0.64444` | `-0.01039` (`[-0.01394, -0.00679]`) | `9.403e-10` | `1.28952` | `0.7871` | `0.0959` |
| `v4_Gated_Margin_Cons` | `0.352 ± 0.001` | `0.65124` | `-0.00359` (`[-0.00590, -0.00095]`) | `0.004363` | `1.30600` | `0.7808` | `0.1001` |

#### Table 2 — Hard Structure-Matched Null Controls & Exact `03-2` Null-Share Decomposition (`MSK-CHORD`, `B = 200`, Strongest Null FIRST)

| Null Control (Strongest FIRST) | Target Model | Obs Brier | Null Mean Brier (`± SD`) | `Delta_total` vs `H0` | `Delta_null` vs `H0` | **Null Share (`%`)** | `Delta_excess` | Empirical `p` (`B=200`) | Exact Wilc `p` vs Null Mean |
| :--- | :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- | ---: |
| `Null_2_FreqMatchedNonDriverEpistasis` | `v4_Gated_Support_Mod` | `0.64415` | `0.65051 ± 0.00070` | `-0.01068` | `-0.00432` | **`40.4%`** | `-0.00636` | p <= 1/201 (0.00498, floor at B=200) | `0.01184` |
| `Null_2_FreqMatchedNonDriverEpistasis` | `v4_Raw` | `0.64385` | `0.64955 ± 0.00074` | `-0.01098` | `-0.00528` | **`48.1%`** | `-0.00571` | p <= 1/201 (0.00498, floor at B=200) | `0.05519` |
| `Null_1_WithinSubtypeGenomicShuffle` | `v4_Gated_Support_Mod` | `0.64415` | `0.68281 ± 0.00264` | `-0.01068` | `+0.02798` | **`-262.0%`** | `-0.03866` | p <= 1/201 (0.00498, floor at B=200) | `1.525e-13` |
| `Null_1_WithinSubtypeGenomicShuffle` | `v4_Raw` | `0.64385` | `0.69071 ± 0.00315` | `-0.01098` | `+0.03587` | **`-326.6%`** | `-0.04686` | p <= 1/201 (0.00498, floor at B=200) | `5.951e-10` |

#### Table 3 — Subtype Support Threshold Sensitivity (`10-2`: `min_n = 50` vs `min_n = 20` on `MSK-CHORD`)

| Subtype Threshold | `n` Patients (`k` Subtypes) | `H0` Brier | `Base_Simple` Brier | `v4_Raw` Brier | Best Gated (`v4_Gated_Support_Mod`) Brier | `Delta(Gated - Raw)` | Exact Wilc `p` (Gated vs Raw) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `min_n_50` | `2286` (`8`) | `0.66206` | `0.67201` | `0.65007` | `0.65073` | `+0.00067` | `0.925` |
| `min_n_20` | `2358` (`10`) | `0.65483` | `0.66456` | `0.64385` | `0.64415` | `+0.00030` | `0.8397` |

#### Table 4 — External Clinical Breast Benchmark (`brca_mbcproject_2022`, Zero External Refit — `ANYTIME_PRD` vs `ABST_MedR`)

| Clinical Observable (`n`) | Model | Mean Gate `g` | Soft-Simplex Brier | `Delta vs H0` (Exact Wilc `p`) | `Delta vs Base_Simple` (Exact Wilc `p`) | `Delta vs v4_Raw` (Exact Wilc `p`) | Multi-Label Macro-AUROC | Cohort TV |
| :--- | :--- | ---: | ---: | :--- | :--- | :--- | ---: | ---: |
| `ANYTIME_PRD` (`n=166`) | `H0_v3Genomic_Ridge` | NA | `0.27738` | baseline | `+0.00079` (`p=0.423`) | `+0.00270` (`p=0.748`) | `0.5252` | `0.1246` |
| `ANYTIME_PRD` (`n=166`) | `Base_Simple` | NA | `0.27659` | `-0.00079` (`p=0.423`) | baseline | `+0.00191` (`p=0.622`) | `0.5297` | `0.1133` |
| `ANYTIME_PRD` (`n=166`) | `v4_Raw` | NA | `0.27468` | `-0.00270` (`p=0.748`) | `-0.00191` (`p=0.622`) | baseline | `0.5944` | `0.1250` |
| `ANYTIME_PRD` (`n=166`) | `v4_Gated_Support_Mod` | `0.765` | `0.27340` | `-0.00398` (`p=0.281`) | `-0.00319` (`p=0.97`) | `-0.00128` (`p=0.0474`) | `0.5933` | `0.1212` |
| `ANYTIME_PRD` (`n=166`) | `v4_Gated_Support_Cons` | `0.616` | `0.27327` | `-0.00411` (`p=0.185`) | `-0.00332` (`p=0.846`) | `-0.00140` (`p=0.0918`) | `0.5904` | `0.1198` |
| `ANYTIME_PRD` (`n=166`) | `v4_Gated_Margin_Mod` | `0.580` | `0.27340` | `-0.00398` (`p=0.095`) | `-0.00319` (`p=0.704`) | `-0.00128` (`p=0.0992`) | `0.5925` | `0.1193` |
| `ANYTIME_PRD` (`n=166`) | `v4_Gated_Margin_Cons` | `0.350` | `0.27404` | `-0.00334` (`p=0.0192`) | `-0.00255` (`p=0.438`) | `-0.00064` (`p=0.249`) | `0.5877` | `0.1170` |
| `ABST_MedR` (`n=242`) | `H0_v3Genomic_Ridge` | NA | `0.38033` | baseline | `+0.00022` (`p=0.469`) | `+0.00327` (`p=0.799`) | `0.5797` | `0.1690` |
| `ABST_MedR` (`n=242`) | `Base_Simple` | NA | `0.38011` | `-0.00022` (`p=0.469`) | baseline | `+0.00305` (`p=0.996`) | `0.5567` | `0.1660` |
| `ABST_MedR` (`n=242`) | `v4_Raw` | NA | `0.37707` | `-0.00327` (`p=0.799`) | `-0.00305` (`p=0.996`) | baseline | `0.5847` | `0.1653` |
| `ABST_MedR` (`n=242`) | `v4_Gated_Support_Mod` | `0.766` | `0.37566` | `-0.00468` (`p=0.404`) | `-0.00446` (`p=0.68`) | `-0.00141` (`p=0.25`) | `0.5871` | `0.1655` |
| `ABST_MedR` (`n=242`) | `v4_Gated_Support_Cons` | `0.619` | `0.37585` | `-0.00448` (`p=0.353`) | `-0.00427` (`p=0.599`) | `-0.00122` (`p=0.426`) | `0.5868` | `0.1668` |
| `ABST_MedR` (`n=242`) | `v4_Gated_Margin_Mod` | `0.578` | `0.37608` | `-0.00425` (`p=0.182`) | `-0.00403` (`p=0.407`) | `-0.00098` (`p=0.296`) | `0.5883` | `0.1651` |
| `ABST_MedR` (`n=242`) | `v4_Gated_Margin_Cons` | `0.350` | `0.37733` | `-0.00301` (`p=0.126`) | `-0.00279` (`p=0.245`) | `+0.00026` (`p=0.554`) | `0.5906` | `0.1656` |

### 2. Live cBioPortal Cohort Source Totals & Filter Chain (`01-3`)

| Cohort (`studyId`) | Live `/studies/<id>` `allSampleCount` | Disjoint / Deduplicated Patients | Final Evaluated Cohort (`n`) | Overlap with Other Cohorts |
| :--- | ---: | ---: | :--- | ---: |
| `msk_met_2021` (Train) | `25775` | `7646` met / `16132` clinical | `7646` biopsy (`40` subtypes) / `16132` clinical | `0` |
| `msk_chord_2024` (External 1) | `25040` | `11999` disjoint samples -> `2358` patients | `2358` (`0` refit) | `0` |
| `brca_mbcproject_2022` (External 2) | `379` | `301` unique patients | `166` `ANYTIME_PRD` / `242` `ABST_MedR` (`0` refit) | `0` |

### 3. Internal `MSK-MET` 5-Fold CV Gate Tuning Summary (In-Sample for Analyst per `01-1`)

- **Analyst In-Sample Disclosure (`01-1`):** All gate hyperparameters (`tau_s`, `tau_d`, `lam0`, `beta`, `mu`, `sd`) were tuned strictly inside `MSK-MET` 5-fold out-of-fold CV (`n = 7646` biopsy patients; `n = 16132` clinical `DMETS_DX_*` patients) with ZERO external label access; `MSK-MET` is in-sample for the analyst because the `D187` vascular drainage prior `log(A)` was chosen after viewing `MSK-MET` tables.
- **`v4_Gated_Support_Mod` (Biopsy 5-fold OOF Brier = `0.62625` vs `v4_Raw` `0.62890`, `Base_Simple` `0.64090`):** `tau_s=100.0, tau_d=0.25, lam0=0.75`
- **`v4_Gated_Support_Cons` (Biopsy 5-fold OOF Brier = `0.62634` vs `v4_Raw` `0.62890`, `Base_Simple` `0.64090`):** `tau_s=50.0, tau_d=0.5, lam0=0.5`
- **`v4_Gated_Margin_Mod` (Biopsy 5-fold OOF Brier = `0.62653` vs `v4_Raw` `0.62890`, `Base_Simple` `0.64090`):** `beta=[0.450673, 0.171011, 0.40253, 0.050211], g_cap=1.0, l2=0.001`
- **`v4_Gated_Margin_Cons` (Biopsy 5-fold OOF Brier = `0.63062` vs `v4_Raw` `0.62890`, `Base_Simple` `0.64090`):** `beta=[0.006879, 0.005507, 0.003618, -0.000472], g_cap=0.7, l2=0.25`

### 4. Multiplicity (BH-FDR) and Read-Only Verifier Receipts (`03-1`, `F7`)

| Test ID | Cohort | Raw `p` | `q_BH` (`m = 8`) | Note |
| :--- | :--- | ---: | ---: | :--- |
| `chord_best_gated_vs_h0_wilc` | `MSK-CHORD` | `4.7324e-08` | `3.7859e-07` | `v4_Gated_Support_Mod vs H0 paired Wilcoxon` |
| `chord_best_gated_vs_raw_wilc` | `MSK-CHORD` | `0.83967` | `0.95962` | `v4_Gated_Support_Mod vs v4_Raw paired Wilcoxon` |
| `chord_best_gated_vs_null2_emp` | `MSK-CHORD` | `0.004975` | `0.00995` | `v4_Gated_Support_Mod vs Null_2 empirical B=200` |
| `chord_best_gated_vs_null2_wilc` | `MSK-CHORD` | `0.011844` | `0.018951` | `v4_Gated_Support_Mod vs Null_2 mean paired Wilcoxon` |
| `chord_raw_vs_null2_emp` | `MSK-CHORD` | `0.004975` | `0.00995` | `v4_Raw vs Null_2 empirical B=200` |
| `chord_best_gated_vs_null1_emp` | `MSK-CHORD` | `0.004975` | `0.00995` | `v4_Gated_Support_Mod vs Null_1 empirical B=200` |
| `mbcp_anytime_best_gated_vs_base_wilc` | `brca_mbcproject_2022` | `0.96977` | `0.96977` | `ANYTIME_PRD v4_Gated_Support_Mod vs Base_Simple` |
| `mbcp_abst_best_gated_vs_base_wilc` | `brca_mbcproject_2022` | `0.68009` | `0.90679` | `ABST_MedR v4_Gated_Support_Mod vs Base_Simple` |

- **Reproducibility & `03-1` Verifier Receipt:** Standalone pipeline `orgagemma_v4_confidence_gated_pipeline.py` (`builder_script_sha256 = 589bad25987077be8d06c463b30a53d7477cd0343e55df142409022d41190b0e`) is kept out of the data package per `03-1`. JSON embeds strictly the `107`-line read-only `verifier_script` (`verifier_script_sha256 = abb4828fddceeab0c747f44bdc12717564bc1b26a58739acd04fb90d01ec67bf`) which verifies `F7` PSV-JSON parity (`rows = 1698`, `max_abs_diff = 5.05e-07`, `duplicate_keys = 0`, `bad_tokens = 0`), `03-2` null-share arithmetic, and BH-FDR recomputation (`VERIFIER: PASS`); runtime diagnostics: `library_warnings_captured = 0`.

## Opposite findings

- **Substantial Share of `MSK-CHORD` Gain Is Generic Extra Freedom (`03-2`):** Against `H0_v3Genomic_Ridge`, the frequency-matched non-driver epistasis null `Null_2` already achieves `48.0%` of `v4_Raw`'s Brier gain and `40.4%` of `v4_Gated_Support_Mod`'s Brier gain (`-0.00528` / `-0.00432`), showing that a large share of the raw improvement over `H0` comes from generic hierarchical/vascular/interaction flexibility rather than driver-specific biology; moreover, the exact paired patient Wilcoxon test of `v4_Raw` against the `Null_2` mean prediction is `p = 0.05519` (`v4_Gated_Support_Mod`: `p = 0.01184`).
- **External Clinical Breast Cancer (`brca_mbcproject_2022`) Does Not Confirm a Cross-Cohort Epistatic Gain (`03-3`):** confidence gating modestly trims v4_Raw noise toward Base_Simple, but neither v4_Raw nor gated models significantly beat Base_Simple or H0. On `ANYTIME_PRD` (`n = 166`) and `ABST_MedR` (`n = 242`), neither `v4_Raw` nor the gated models deliver a statistically significant paired improvement over `Base_Simple` or `H0`, keeping the `MSK-CHORD` excess gain strictly a single-cohort lead.
- **Confidence Gating Trade-Off Across Shrinkage Grids (`10-2`):** Conservative shrinkage (`v4_Gated_Support_Cons`, `v4_Gated_Margin_Cons`) pulls predictions closer to `Base_Simple` (`g_mean = 0.738` / `0.352`), slightly reducing variance on low-support clinical breast strata while trading away part of the `MSK-CHORD` Brier gain relative to moderate gating.

## Exploratory

- All outputs in `ext_d198_orgagemma_v4_confidence_gated_residual.{json,_facts.md,_summary.psv}` are `not human-checked` purely exploratory computational research artifacts. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access; zero modifications to `main`, `lean/`, or `program/`.

## Corrections after review

Round REV-2026-12-08-05 read the embedded 107-line verifier (json, math and pathlib only; hash matches) and ran it on the package files: PASS (1698 rows, 8 scopes, PSV to JSON difference 5e-07). Recomputed from the PSV: H0 Brier 0.654831; gated model total gain -0.010682, matched non-driver null gain -0.004319, so the null share is 40.43% (matches). Source totals at cBioPortal: msk_met_2021 25775, msk_chord_2024 25040, brca_mbcproject_2022 379 (match). Reading: this confirms the D194 pattern (about 40 to 48% of the interaction gain is generic extra freedom) and the 03-2 instruction is answered in substance. The verifier checks the package against itself, not against the source data.
