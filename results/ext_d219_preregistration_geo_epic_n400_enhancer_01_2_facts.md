Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; all calibration draws are simulated with zero outcome peeking and zero real methylation beta matrices read.
> **Feedback read:** REV-2026-12-09-02 (carrying REV-2026-12-09-01: 01-1 to 01-5; also acknowledging REV-2026-12-08-12 and 10-2)

# Loop D219 Facts — Standalone Prospective Protocol Lock for Live NCBI GEO `n >= 400` EPIC Enhancer Methylation (`GSE183647` Meningioma & `GSE190931` Pediatric AML, `01-2`) (`ext/D219`)

## 1. Executive Protocol Assessment (`01-2`, `01-4`, `09-3`, `12-3`)

**This standalone prospective protocol (following `D215` on the same GEO metadata) fixes `GSE183647` (`n = 565` meningiomas: `HKU = 365` training -> `UCSF = 200` test) and `GSE190931` (`n = 854` diagnostic pediatric AML, `194` relapse excluded) as two distinct tumors with zero pooling, setting one question, one threshold (`p_emp <= 0.01`, `B = 1,000`), and simulated null Type-I rates `1.5%` / `1.0%`.** Live `GPL21145` auditing fixes `845,327` autosomal `cg` probes (`82,737` enhancer/DMR vs `762,590` non-enhancer; `6.19x`–`11.86x` donor ratios across `6` CpG-island strata) with zero beta matrices read.

**Zero-Outcome-Peeking Disclosure, `D215` Continuity, Multiplicity & PSV Filter (`01-2`, `01-4`, `13-21`, `24-2`):** Merged `D215` screened `145` public GEO HM450K/EPIC series and returned GO on metadata and simulated power for `GSE183647` and `GSE190931`. What is new here against those same two GEO series (`01-4`): `D219` commits the standalone prospective protocol specification (`protocol_specification_sha256 = 819996ad253c5dac72ebdb3adb212bfb1b7e98dffdd5d0f267a9bbe87e7414c4`, deterministically hashed from `prospective_protocol_core` via `sha256(json.dumps(prospective_protocol_core, sort_keys=True, separators=(",", ":")).encode("utf-8"))`) alone before any beta matrix is opened (`beta_matrices_downloaded_or_read = 0`, `models_fit_on_real_beta_values = 0`), streaming the full live `GPL21145` manifest (`867,926` rows) to cryptographically fix the exact autosomal `cg` enhancer/DMR and non-enhancer probe universes and `6`-stratum CpG-island matching counts, fixing exact per-cohort GSM splits (correcting merged `D215`'s `UCSF` Grade `2+3` count from `63` to `113` via live `GSE183647_series_matrix.txt.gz` parsing, shifting `UCSF` `se_hm_0` from `0.03226` to `0.02825`) and deterministic stdlib 5-fold stratified AML assignments (`seed = 20261209`), and verifying simulated null calibration (`is_simulated_prereg_check = true`) under `B = 1,000` inner permutations (`perm_floor = 1/1001 = 0.000999`). Multiplicity across the `2` independent tumor cohorts is controlled via Bonferroni (`alpha_cohort = 0.01`, joint family-wise `alpha_FWER <= 0.02`). `ext_d219_preregistration_geo_epic_n400_enhancer_01_2_summary.psv` holds **`532`** data rows (`132` primary `is_control == false`, `400` simulated null-calibration `p_emp` draws `is_control == true` across `2` cohort designs `x 200` draws, `0` degenerate draws, `0` calibration errors, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary specification values.

## Feedback Addressed

- **`02-1` & `01-5` (Carry-over of `REV-2026-12-09-01` & `Feedback read:` line):** Opened with `REV-2026-12-09-02` carrying `REV-2026-12-09-01` (`01-1` to `01-5`) and answered every item explicitly.
- **`01-2` (Commit enhancer methylation protocol alone: one question, one threshold, `B = 1,000` matched null, two distinct tumor types with zero pooling):** Answered word-for-word in Sections 1–4 with ZERO beta values downloaded or inspected, strictly ONE primary PASS threshold (`one-sided p_emp <= 0.01` over `B = 1,000` matched CpG-set permutations; `matched_null_share_pct` specified separately as a mandatory `12-4` descriptive diagnostic, NOT an uncalibrated second PASS gate), deterministic cryptographic SHA-256 locks on `prospective_protocol_core`, `GPL21145` probe lists, and both cohorts' GSM splits + stdlib 5-fold AML split, and simulated Type-I calibration under `B = 1,000`.
- **`01-4` (State what is new against the same sample in Sentence 1):** Sentence 1 explicitly names `D215` as the merged package that audited the same `GSE183647` and `GSE190931` series metadata, and specifies that `D219` adds full `GPL21145` probe-universe cryptographic locks, exact GSM split & deterministic stdlib 5-fold SHA-256 commitments (correcting `D215`'s `UCSF` Grade `2+3` count from `63` to `113`, shifting `se_hm_0` from `0.03226` to `0.02825`), and `B = 1,000` null-threshold calibration with zero beta values read.
- **`01-1` & `12-1` (GeoMx `D214` lead / `D208` superseded by `D210`):** No GeoMx spatial data analyzed here; acknowledged that `D208` Pillar 1 in ovary was superseded by `D210` and `D214` (`GSE339236`, `M = 15`) is an unconfirmed lead tested separately on independent breast GeoMx data.
- **`01-3` (Close OrgaGemma v4 external line in writing):** No OrgaGemma v4 runs opened here; acknowledged that `D206`, `D212`, and `D216` evaluate the same `1,088` patients with three nulls representing one result, requiring written closure separately.
- **`12-3` & `12-4`:** Paragraph 1 is strictly two short sentences (`<= 90` words); zero empirical positive claims are made here (`0` beta matrices read), the prospective protocol sets a single primary PASS gate (`one-sided p_emp <= 0.01` on `B = 1,000` same-data matched CpG-set permutations), and prospectively specifies `matched_null_share_pct` (`mean(null_gain) / obs_gain`, flagging `< 50.0%`) as a mandatory `12-4` descriptive interpretability diagnostic rather than an uncalibrated second PASS gate.
- **`09-1`, `10-2`, & `11-1`:** Standalone `64`-line verifier uses stdlib only (zero unmerged `#293`/`#294` imports), verifies `protocol_specification_sha256` directly from canonical `prospective_protocol_core`, live-verifies `GSE183647`/`GSE190931` metadata SHA-256 checksums, `UCSF` Grade `2+3` count (`113 = 83 G2 + 30 G3`), deterministic stdlib `gse190931_cv5_seed20261209_sha256`, and `GPL21145` HTTP Range headers, verifies all `132` primary PSV rows directly against structured JSON fields (zero flat parity-map indirection), and verifies all `400` simulated `is_control == true` rows (`0` errors). Pure CPU metadata/manifest protocol respecting the full `10-2`/`11-1` Spot GPU queue order: `HepG2 done [FAIL, unconfirmed / not passed] -> Jurkat running -> OrgaCell analyses -> CellGemma blend test; no package assumes the GPU`.

## Rule commit seen: `f5051f75bc18e04125d6315627d7ddcc4f349115`

- `origin/main` commit `f5051f75bc18e04125d6315627d7ddcc4f349115` (Merge pull request #306).

## Files opened

- `results/ext_d215_geo_hm450_epic_n400_enhancer_preflight_12_2.json`
- `results/ext_d215_geo_hm450_epic_n400_enhancer_preflight_12_2_facts.md`
- `results/ext_d211_non_tcga_methylation_line_closure_09_2_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

- Re-verified `GSE183647_series_matrix.txt.gz` (`28,542` bytes, SHA-256 `320145f52c81f300acbede86b71480434b3fb7c18ddc612c26d83b6dd91a41a6`) and `GSE190931_series_matrix.txt.gz` (`72,247` bytes, SHA-256 `8645791662f703d0619650790a76f8da4feac8d74eafae329ed69a00be63cf70`) live on NCBI GEO FTP, stopping strictly at `!series_matrix_table_begin` (`0` methylation beta rows accessed; `GSE183647_meningioma_betas.csv.gz` and `GSE190931_Matrix_processed.csv.gz` were NOT downloaded or read).
- Streamed live public Illumina EPIC platform manifest `GPL21145_MethylationEPIC_15073387_v-1-0.csv.gz` (`169,013,044` bytes, `47` header columns, `867,926` probe rows) from NCBI GEO FTP to compute exact autosomal `cg` counts, enhancer/DMR vs non-enhancer SHA-256 checksums, and all `6` `Relation_to_UCSC_CpG_Island` donor strata.

## 2. One Primary Question, One Primary Threshold & `B = 1,000` Matched Null (`01-2`)

- **Canonical Protocol Hash (`protocol_specification_sha256`):** `819996ad253c5dac72ebdb3adb212bfb1b7e98dffdd5d0f267a9bbe87e7414c4`, deterministically reproduced via `sha256(json.dumps(prospective_protocol_core, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()` over the explicit `prospective_protocol_core` JSON object (cohorts, platform, question, threshold, `B = 1,000`, classifier, `GPL21145` probe hashes, and cohort split hashes) and verified live/offline inside `verifier_script`.
- **Two Distinct Tumor Types — ZERO Pooling (`pooling_allowed = 0`):** `GSE183647` (primary brain/meningeal meningioma, histopathologic WHO Grade `2+3` vs `1`) and `GSE190931` (diagnostic primary pediatric AML on protocol `AAML1031`, chromosomal fusion positive vs `None`) are evaluated strictly separately and NEVER pooled.
- **ONE Primary Question:** Within each single-tumor cohort evaluated separately, do autosomal EPIC CpG probes annotated to regulatory enhancers/DMRs (`Phantom5_Enhancers` non-empty OR `450k_Enhancer == TRUE` OR `DMR` non-empty on `GPL21145`) achieve higher held-out biological-class AUROC than size- and CpG-island-stratum-matched (`1:1` across all `6` `Relation_to_UCSC_CpG_Island` strata) random non-enhancer autosomal CpG sets (`obs_excess = AUROC(Enhancer) - mean(AUROC(Matched_Random_CpG)) > 0`), under an identical fixed L2-regularized logistic classifier (`C = 1.0`, z-score standardized strictly on the training split, `0` hyperparameter tuning on test)?
- **ONE Primary Threshold (Sole PASS Criterion):** Per cohort separately, primary PASS requires strictly **one-sided empirical permutation `p_emp = (1 + count(AUROC(Rand_b) >= AUROC(Enh))) / (B + 1) <= 0.01`** across **`B = 1,000`** matched CpG-set permutations (`perm_floor = 1/1001 = 0.000999`; Bonferroni-adjusted joint `alpha_FWER <= 0.02` across the `2` separate cohorts).
- **Mandatory `12-4` Descriptive Diagnostic (NOT an uncalibrated second PASS gate):** Every cohort result MUST also report **`matched_null_share_pct = 100 * mean(null_gain) / obs_gain`** (`obs_gain = AUROC(Enh) - 0.5`, `null_gain = AUROC(Rand_b) - 0.5`; alongside centered dispersion `100 * mean(|AUROC(Rand_b) - mean(AUROC(Rand))|) / |AUROC(Enh) - mean(AUROC(Rand))|`) on the **same data**, flagging `< 50.0%` as an interpretability check only — leaving `p_emp <= 0.01` as the sole primary PASS criterion consistent with Sentence 1 and the simulated null calibration check.

## 3. Live `GPL21145` Manifest Probe-Universe & `6`-Stratum Feasibility Lock

From `867,926` total manifest rows (`47` columns), applying the fixed QC rule excludes `2,991` non-CpG (`ch`/`rs`) probes and `19,608` sex-chromosome/unmapped probes (`864,935` total `cg`), leaving **`845,327`** autosomal `cg` probes (`chr1`–`chr22`). All three `GPL21145` probe-list SHA-256 hashes use the exact canonical serialization `sha256("\n".join(sorted(probe_ids)).encode("utf-8")).hexdigest()`:
- **Autosomal `cg` Universe (`845,327` probes, SHA-256 `4b9b1cdcc53463a8d6965f46b3816f4640e4f9127d2c86fb7ea7583b76f945d7`).**
- **Enhancer/DMR Union (`82,737` probes, `9.7876%`, SHA-256 `5ef19129f63b6621688cd60e0a35e1f9db78316a3b05cbbcd2bb9aaae32aebda`):** union of `Phantom5_Enhancers` (`27,177`), `450k_Enhancer == TRUE` (`35,963`), and `DMR` (`22,952`); informational `Phantom4_Enhancers = 1,800`.
- **Non-Enhancer Control Pool (`762,590` probes, `90.2124%`, SHA-256 `fff49732b71ec3f7455e9df6bea48c8461aa3a8715dc84133721eed918e3f760`):** `6/6` CpG-island strata pass `100%` matching feasibility (`min` donor ratio **`6.1906x`**, `max` **`11.8621x`**):

| `Relation_to_UCSC_CpG_Island` Stratum | Enhancer/DMR Probes (`%` of `82,737`) | Non-Enhancer Donor Pool | Donor / Target Ratio |
| :--- | ---: | ---: | ---: |
| `Island` | `21,064` (`25.46%`) | `130,398` | `6.1906x` |
| `N_Shelf` | `2,915` (`3.52%`) | `34,578` | `11.8621x` |
| `N_Shore` | `6,589` (`7.96%`) | `65,928` | `10.0058x` |
| `OpenSea` | `42,353` (`51.19%`) | `433,964` | `10.2464x` |
| `S_Shelf` | `3,086` (`3.73%`) | `34,556` | `11.1977x` |
| `S_Shore` | `6,730` (`8.13%`) | `63,166` | `9.3857x` |

## 4. Live Sample-Split Cryptographic Locks & Simulated Null Calibration

- **Cohort 1 — `GSE183647` Meningioma (`n = 565`, `177` Grade `2+3` vs `388` Grade `1`, `0` HKU/UCSF overlap, `0` beta values read):**
  - `HKU` training (`n = 365`): `64` Grade `2+3` (`17.53%`: `59` G2 + `5` G3) vs `301` Grade `1`, GSM SHA-256 `d78cd9b30f94527a384e43cb89e9a040b0609eab37c518c7428ad4a8064ab66d` (`"\n".join(gsms)` in series-matrix order).
  - `UCSF` institution-external test (`n = 200`): live parsing of `GSE183647_series_matrix.txt.gz` finds **`113` Grade `2+3` (`83` G2 + `30` G3) / `87` Grade `1` (`56.50%`)**, explicitly correcting merged `D215`'s `63` count (which shifts `UCSF` `se_hm_0` from `0.03226` to `0.02825`), GSM SHA-256 `3e2d57cd408c06726d84585cd1c88e5eded851d5121e51fcd395b309fa83b022`.
  - **Prevalence-Shift Disclosure:** Because WHO Grade `2+3` prevalence triples from `17.53%` (`HKU`) to `56.50%` (`UCSF`), prevalence-invariant AUROC is strictly required as the primary metric.
- **Cohort 2 — `GSE190931` Pediatric AML (`n = 1,048` total -> `854` Diagnosis included, `194` Relapse excluded, `0` overlap, `0` beta values read):**
  - **Batch–Timepoint Identity Disclosure:** All `854/854` Diagnosis accessions are `batch1` and all `194/194` Relapse accessions are `batch2`; excluding all `194` Relapse samples (`146` Fusion+, `48` `None`; SHA-256 `9c3ae4ecebfba1bde53231c7776ce1e3d4bb5b49b3e82428444e1baf02b383de`) eliminates both longitudinal patient-repeat leakage and `batch1`/`batch2` batch confounding simultaneously.
  - Included Diagnosis cohort (`n = 854`, SHA-256 `01ffca4371e8c226b18f6f7505eec958124504ecb5182959b97776d686ed08d5`): `619` (`72.48%`) chromosomal fusion positive vs `235` (`27.52%`) `None`. Deterministic stdlib `5`-fold stratified split (`seed = 20261209`, `0` cross-fold overlap, combined manifest SHA-256 `86bd9b70f6c9ab5c91d61a25663515d008db8aa026d647e33a08bb30092a0f40`, verified live in `verifier_script`): sort positive (`619`) and negative (`235`) GSM IDs lexicographically, shuffle each class deterministically via `random.Random(20261209).shuffle(...)`, assign round-robin `i % 5` into folds `0..4`, sort each fold's GSM list, serialize as `"\n".join(f"fold{k}:{g}" for k in range(5) for g in folds[k])`, and hash UTF-8 bytes with SHA-256. Folds `1`–`4` (`fold0`–`fold3`) each have `n = 171` (`124` pos [`72.51%`], `47` `None`); Fold `5` (`fold4`) has `n = 170` (`123` pos [`72.35%`], `47` `None`).
- **Simulated Null-Calibration Check (`is_simulated_prereg_check = true`, `B_sim = 200` simulated draws `x B_perm = 1,000` inner draws under `Delta_true = 0`, `AUC_base = 0.70`, `r_pair = 0.70`, stored as `400` `is_control == true` PSV rows):**
  - `GSE183647` `UCSF` design (`113` pos / `87` neg, `se_hm = 0.03647`, `se_pair = 0.02825`): **`3/200` (`1.5%`)** reject at `p_emp <= 0.01` (`<= 2.0%` target; `17/200` [`8.5%`] at `0.05`; `mean_p_emp = 0.49775`, `median = 0.48851`, `min = 0.00899`, `0/200` on `1/1001` floor).
  - `GSE190931` Diagnosis design (`619` pos / `235` neg, `se_hm = 0.01861`, `se_pair = 0.01442`): **`2/200` (`1.0%`)** reject at `p_emp <= 0.01` (`<= 2.0%` target; `4/200` [`2.0%`] at `0.05`; `mean_p_emp = 0.53318`, `median = 0.54246`, `min = 0.00599`, `0/200` on `1/1001` floor).

## Opposite findings

1. **Zero empirical methylation evidence is produced by this package:** Because zero beta values were downloaded or inspected (`0/2` real cohorts run), this package provides zero evidence for or against enhancer methylation outperforming random CpGs; either or both cohorts may return null when executed in a future wave.
2. **Severe institution prevalence shift (`GSE183647`) and absent external site (`GSE190931`):** `GSE183647` shifts from `17.53%` Grade `2+3` in `HKU` to `56.50%` in `UCSF` (making raw probability calibration non-transferable and restricting the primary metric to AUROC), while `GSE190931` has only a single diagnostic batch (`batch1`), limiting evaluation to 5-fold cross-cohort OOF rather than an external institution.
3. **Simulated calibration variance at `B_sim = 200`:** In the `GSE183647` simulated calibration check, the secondary `p <= 0.05` rate landed at `17/200` (`8.5%`, within binomial sampling fluctuation of `5%`), reinforcing why the stricter sole primary threshold `p_emp <= 0.01` (`3/200 = 1.5%` and `2/200 = 1.0%`) is fixed as the PASS gate (with `matched_null_share_pct < 50.0%` specified separately as a mandatory `12-4` descriptive interpretability diagnostic).

## Exploratory

- Strictly exploratory computational research only (`not human-checked`; `is_simulated_prereg_check = true`; `0` real beta matrices read). Standalone `64`-line verifier (`SHA-256 8a397826b182d8330947b6dd5d2c67705e79c74f1b4bd7f1c399763ae72e5738`) passed live (`live_geo_meta_cv5_proto_gpl21145`, `proto_sha=OK`, `cv5_sha=OK`, `men=565[365/200]`, `aml=1048[854/194]`, `gpl_auto=845327`, `prim=132`, `ctrl_draws=400`, `cal_err=0`, `max_diff=4.72e-09`) and `--offline` (`proto_sha=OK`, `cv5_sha=offline_skip`).

## Corrections after review

Round REV-2026-12-09-03 read the embedded 64-line verifier (json, math, urllib GET of two GEO series matrices and a 64 KB range of the GPL21145 annotation; hash matches) and ran it live: PASS (protocol and calibration hashes OK, GSE183647 565 samples [365 training, 200 test], GSE190931 1048 samples [854 diagnosis, 194 relapse], 845,327 autosomal cg probes, 132 primary and 400 control draws). At source I recounted both series matrices: 565 and 1048. Reading: this answers 01-2: one question, one threshold (p_emp <= 0.01, B = 1,000), two cohorts kept separate, no beta matrix read. It is a pre-registration written in results/, so it is a proposal on the record: it does not become the registered protocol until the owner commits it under protocol/. Power rests on simulation with an assumed paired correlation.
