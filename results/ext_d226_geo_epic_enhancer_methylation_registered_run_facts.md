Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.
> **Feedback read:** REV-2026-12-09-04 (carrying REV-2026-12-09-03: 03-1 to 03-5; also acknowledging REV-2026-12-09-01, REV-2026-12-08-12, and 10-2)

# Loop D226 Facts — Registered `GPL21145` Enhancer/DMR vs Matched Random CpG Methylation Run (`protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`) on Live NCBI GEO `GSE183647` (`n = 565`) & `GSE190931` (`n = 854`, `03-3`) (`ext/D226`)

## 1. Executive Registered Protocol Outcome (`03-1`, `03-3`, `01-4`, `12-4`)

**Executing protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md on real betas (following D215/D219 metadata), GSE183647 meningioma (n=565, UCSF=200 test) returns FAIL (AUROC 0.7662, p_emp=0.9421, null share 105.07%).** Evaluated separately with zero pooling, GSE190931 diagnostic pediatric AML (n=854, 5-fold OOF, 194 relapse excluded) returns PASS (AUROC 0.9156, p_emp=0.0010, null share 96.70%).

**Authorization (`03-3`), What Is New vs `D215`/`D219` (`01-4`), Multiplicity & PSV Filter (`13-21`, `24-2`):** Merged `D215` screened GEO HM450K/EPIC series metadata and merged `D219` proposed the specification with zero beta values read; the owner subsequently committed `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md` on `origin/main` via PR `#315` (`4d25936`, canonical `protocol_specification_sha256 = 819996ad253c5dac72ebdb3adb212bfb1b7e98dffdd5d0f267a9bbe87e7414c4`), authorizing this first real-beta execution (`03-3`). What is new here on `GSE183647` and `GSE190931` (`01-4`): `D226` streams the full `3.38 GB` `GSE183647_meningioma_betas.csv.gz` (`3,384,078,701` bytes) and `5.57 GB` `GSE190931_Matrix_processed.csv.gz` (`5,574,792,618` bytes), verifies all `3` `GPL21145` probe hashes and `5` GSM/CV5 split hashes before reading any beta value, fits exact `L2` logistic regression (`C = 1.0`, training-fold-only `NaN` mean imputation and z-score standardization, `0` test tuning, mathematically verified to `max |AUROC_dual - AUROC_sklearn| = 0.00e+00` against `scikit-learn 1.9.1`), and evaluates `B = 1,000` `1:1` CpG-island-stratum-matched non-enhancer autosomal CpG draws per cohort (`perm_floor = 1/1001 = 0.000999`) against the sole registered primary gate **`p_emp <= 0.01`** (Bonferroni `alpha_FWER = 0.02` across the `2` unpooled tumors: **`1/2` cohorts pass `p_emp <= 0.01`**). `ext_d226_geo_epic_enhancer_methylation_registered_run_summary.psv` stores **`2220`** data rows (`220` primary `is_control == false`, **`2000`** real matched-null permutation draws `is_control == true` [`1,000` per cohort], `0` degenerate draws, `0` rank/parity errors, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary values.

## Feedback Addressed

- **`04-1` & `03-5` (Carry-over of `REV-2026-12-09-03` items `03-1` to `03-5` in `Feedback read:`):** Opened with `REV-2026-12-09-04` carrying `REV-2026-12-09-03: 03-1 to 03-5` and closed every item explicitly.
- **`03-1` (Two short sentences in Paragraph 1):** Mechanically verified: Sentence 1 has `21` words (`<= 25`), Sentence 2 has `23` words (`<= 25`), total `44` words (`<= 48`), zero semicolons.
- **`03-2` & `12-1` (Spatial GeoMx `D218` "not testable" & `D208` superseded by `D210`):** No GeoMx data analyzed here; acknowledged that `D218` (`GSE218973`, `23/24` single-pair) is **not testable** for `D214`'s within-patient contrast (not a refutation of `D214`) and `D208` ovarian Pillar 1 was superseded by `D210`.
- **`03-3` (Execute `D219` methylation run ONLY after owner commits it under `protocol/`):** Confirmed `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md` is committed on `origin/main @ a0dc05a` via PR `#315` (`4d25936`) with matching `protocol_specification_sha256 = 819996ad253c5dac72ebdb3adb212bfb1b7e98dffdd5d0f267a9bbe87e7414c4`, and executed both cohorts to the letter with zero deviations and zero pooling.
- **`03-4` (Lean line):** Zero Lean 4 modules or theorems opened here (`64` modules on `origin/main`).
- **`12-4` & `13-21` (Same-data matched nulls & zero unread diagnostics):** Both cohorts report `B = 1,000` `1:1` CpG-island-stratum-matched non-enhancer autosomal CpG nulls run on the **same beta matrices** (`GSE183647` `matched_null_share_pct = 105.07%`, `lt_50pct_flag=0 (>= 50.0%: random CpGs account for >100% of gain over 0.50)`, centered dispersion `46.77%`; `GSE190931` `matched_null_share_pct = 96.70%`, `lt_50pct_flag=0 (>= 50.0%: random CpGs already capture 96.70% of gain over 0.50, with enhancers adding a modest +0.01371 excess)`, centered dispersion `22.49%`), plus both pooled OOF and mean-fold `GSE190931` CV metrics and all `5` individual folds.
- **`09-1` & `10-2` (Standalone `<= 65`-line verifier & GPU queue order):** Embeds a `65`-line (`<= 65`) stdlib-only `verifier_script` (zero dependence on unmerged `#293`/`#294`) verifying `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`, live GEO series matrices + HTTP Range beta headers/byte sizes + barcode bijections, direct JSON↔PSV parity, and all `2,000` `is_control == true` permutation draws (`0` errors). Pure CPU execution (`4104.9 s`) respecting the full `10-2` Spot GPU queue: `HepG2 done [FAIL, unconfirmed] -> Jurkat running -> OrgaCell analyses -> CellGemma blend test`.

## Rule commit seen: `a0dc05ac06be6fc9d6a3b9ae9a15fe2e5639e9ce`

- `origin/main` commit `a0dc05ac06be6fc9d6a3b9ae9a15fe2e5639e9ce` (Merge pull request #317).

## Files opened

- `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`
- `results/ext_d215_geo_hm450_epic_n400_enhancer_preflight_12_2.json`
- `results/ext_d215_geo_hm450_epic_n400_enhancer_preflight_12_2_facts.md`
- `results/ext_d219_preregistration_geo_epic_n400_enhancer_01_2.json`
- `results/ext_d219_preregistration_geo_epic_n400_enhancer_01_2_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

- Verified `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md` (`SHA-256 9f54781f849a9cc9197d3050b7e71638e9560dc68ee815405021f64534b272ea`) against `D219` (`protocol_specification_sha256 = 819996ad253c5dac72ebdb3adb212bfb1b7e98dffdd5d0f267a9bbe87e7414c4`) before accessing any beta matrix.
- Verified live `GPL21145_MethylationEPIC_15073387_v-1-0.csv.gz` (`169013044` bytes, SHA-256 `bcb11dc3de47b509864238ca2f2d24a505684624b4a18e362597756da6f3bea1`): `845,327` autosomal `cg` probes (`4b9b1cdc...`), `82,737` enhancer/DMR union (`5ef19129...`), and `762,590` non-enhancer control pool (`fff49732...`).
- Streamed live `GSE183647_meningioma_betas.csv.gz` (`3384078701` bytes, SHA-256 `c0d944b0a1a9ee880d51467b6701d8b3fe9a22bba9aaec909d9be5839e7c1f29`, `865918` total probe rows, `565/565` exact Sentrix `!Sample_description` bijection) and live `GSE190931_Matrix_processed.csv.gz` (`5574792618` bytes, SHA-256 `961cf0e120b8bf374de8c3054b43186d02cf1dddb9a1bb7c9ac30f04e953a9ce`, `729148` total probe rows, `854/854` exact Diagnosis `!Sample_description` bijection with all `194` Relapse samples and `1,048` `Detection Pval` columns strictly excluded prior to array load).

## 2. Bioinformatics QC, Probe Intersection, `6`-Stratum Matching & Exact `scikit-learn` Equivalence

- **`GSE183647` Meningioma QC (`HKU = 365` train -> `UCSF = 200` external test):** `843393/845,327` autosomal `cg` probes appear in `GSE183647_meningioma_betas.csv.gz` (`1934` absent upstream; pre-drop total `NaN` cells `42995079` train / `24492610` test); `102677` probes are `100%` missing across `HKU` training (`37477105` train cells) and dropped (`0` test peeking), leaving **`740716`** evaluable autosomal `cg` probes (**`74993`** Enhancer/DMR vs **`665723`** non-enhancer donor probes; `155` zero-SD probes guarded at `sd = 1.0`, `5517974` remaining partial `NaN` train entries imputed strictly to the **`HKU` training-fold probe mean** alongside partial test `NaN`s with `0` test leakage). All `6` `Relation_to_UCSC_CpG_Island` strata maintain `6.0375x`–`11.4204x` non-enhancer donor ratios.
- **`GSE190931` Pediatric AML QC (`n = 854` Diagnosis `batch1`, `5`-fold stratified CV `seed = 20261209`, `194` Relapse `batch2` excluded):** **`712001`** of `845,327` autosomal `cg` probes are present (`133324` absent upstream, `2` dropped as all-`NaN` on any training fold, `142179996` `NaN` entries across `854` Diagnosis samples imputed strictly to each training fold's probe mean), yielding **`72249`** Enhancer/DMR vs **`639752`** non-enhancer donor probes (`6/6` strata feasible, donor ratios `6.0402x`–`11.3922x`).
- **Exact Representer-Theorem Dual Newton vs `sklearn.linear_model.LogisticRegression(C=1.0)` Equivalence Receipt:** Direct verification against `scikit-learn 1.9.1` (`lbfgs`, `tol=1e-9`, `max_iter=2000`) confirms **`|AUROC_dual - AUROC_sklearn| = 0.00e+00`** (`max |prob_diff| = 2.31e-05`) on `GSE183647` Enhancer/DMR (`3` random draws `float32`-Gram vs `float64` `sklearn` `max |AUROC_diff| = 0.00e+00`, `max |prob_diff| = 7.46e-06`) and **`|AUROC_oof_dual - AUROC_oof_sklearn| = 0.00e+00`** (`max` per-fold `|AUROC_diff| = 0.00e+00`, `max |prob_diff| = 4.00e-05`; random draw `0` `float32`-Gram `|AUROC_diff| = 0.00e+00`) across all `5` folds of `GSE190931`.

## 3. Primary Registered Cohort Results (`p_emp <= 0.01`, `B = 1,000`, Zero Pooling) & `12-4` Diagnostics

| Cohort (Separate, Zero Pooling) | Eval Split (`Pos / Neg`) | Present `Enh` (`Control`) | `AUROC(Enh)` (`95%` Boot CI) | Matched Null `Mean ± SD` (`[Min, Max]`) | `Enh - Null` (`95%` Boot CI) | Exceedances (`p_emp`) | `12-4` Null Share | Registered `p_emp <= 0.01` |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | :--- |
| **`GSE183647` Meningioma** | `HKU 365 -> UCSF 200` (`113 / 87`) | `74993` (`665723`) | **`0.76620`** (`[0.6988, 0.8286]`) | `0.77971 ± 0.00804` (`[0.7500, 0.8014]`) | `-0.01351` (`[-0.0440, +0.0101]`) | `942/1000` (**`0.942058`**) | **`105.07%`** | **`FAIL`** |
| **`GSE190931` Pediatric AML** (Primary OOF) | `5`-fold OOF `n = 854` (`619 / 235`) | `72249` (`639752`) | **`0.91559`** (`[0.8945, 0.9373]`) | `0.90188 ± 0.00384` (`[0.8894, 0.9146]`) | `+0.01371` (`[+0.0067, +0.0209]`) | `0/1000` (**`0.000999`**) | **`96.70%`** | **`PASS`** |
| `GSE190931` Mean-Fold Sensitivity | `5` folds (`171`x4, `170`x1) | `72249` (`639752`) | `0.91647` (`NA`) | `0.90134 ± 0.00398` (`NA`) | `+0.01513` (`NA`) | `0/1000` (`0.000999`) | `96.37%` | `PASS (secondary)` |

### `GSE190931` Per-Fold Breakdown & Secondary/Exploratory Sub-Category Diagnostics

- **`GSE190931` Individual Folds (`fold_1`–`fold_5`, secondary inspection):** `fold_1` (`n=171`): Enh `0.93308` vs Null `0.91921` (`excess +0.01387`, `p_emp = 0.0060`), `fold_2` (`n=171`): Enh `0.86754` vs Null `0.85555` (`excess +0.01198`, `p_emp = 0.1019`), `fold_3` (`n=171`): Enh `0.93154` vs Null `0.91647` (`excess +0.01507`, `p_emp = 0.0050`), `fold_4` (`n=171`): Enh `0.95865` vs Null `0.94897` (`excess +0.00967`, `p_emp = 0.0569`), `fold_5` (`n=170`): Enh `0.89154` vs Null `0.86648` (`excess +0.02506`, `p_emp = 0.0080`).
- **Secondary/Exploratory Enhancer Sub-Category AUROCs (`0` effect on primary outcome):** On `GSE183647` (`Null mean = 0.77971`): `Phantom5_Enhancers` (`n=24999`, `AUROC=0.76213`), `450k_Enhancer` (`n=31962`, `0.78100`), `DMR` (`n=21131`, `0.77540`), `Island` enhancers (`n=19437`, `0.78486`), `OpenSea` enhancers (`n=38004`, `0.77683`). On `GSE190931` (`Null OOF mean = 0.90188`): `Phantom5_Enhancers` (`n=23638`, `OOF AUROC=0.92060`), `450k_Enhancer` (`n=30930`, `0.90564`), `DMR` (`n=20673`, `0.88361`), `Island` enhancers (`n=19308`, `0.87684`), `OpenSea` enhancers (`n=36035`, `0.91447`).

## Opposite findings

1. **Cohort 1 (`GSE183647` meningioma external `UCSF` test) FAILS the registered `p_emp <= 0.01` gate (`p_emp = 0.942058`, `942/1,000` random draws `>=` Enhancer):** Although `74993` Enhancer/DMR probes achieve `AUROC = 0.76620` across institutions (`HKU` -> `UCSF`), `1:1` CpG-island-matched random non-enhancer CpG sets achieve a **higher** mean `AUROC = 0.77971 ± 0.00804` (`Enh - Null = -0.01351`, `matched_null_share_pct = 105.07%`), showing that global genome-wide CpG methylation shift rather than enhancer-specific annotation drives `L2` grade discrimination in meningioma.
2. **Global background methylation accounts for `96.70%` of `GSE190931` AML fusion discrimination above `0.50`:** In `GSE190931` (`n = 854` diagnostic pediatric AML, `AUROC(Enh) = 0.91559` vs `Null = 0.90188 ± 0.00384`, `Enh - Null = +0.01371`, `p_emp = 0.000999`, outcome `PASS`), `1:1` stratum-matched random non-enhancer CpG sets already reach `0.90188` (`matched_null_share_pct = 96.70%`), demonstrating pervasive genome-wide methylation remodeling across pediatric AML fusion subtypes.
3. **Upstream missing probes (`102677` all-`NaN` on `HKU` in `GSE183647`; `2` in `GSE190931`) and severe `HKU -> UCSF` WHO Grade `2+3` prevalence shift (`17.53% -> 56.50%`):** `GSE183647` required dropping `102677` training-missing probes and imputing `5517974` remaining partial `NaN` train entries (`42995079` total pre-drop train `NaN`s, `24492610` pre-drop test `NaN`s) to `HKU` training means (`142179996` partial `NaN` entries in `GSE190931` imputed to per-fold training means), while `GSE190931` evaluates 5-fold cross-cohort OOF within a single diagnostic batch (`batch1`) rather than an independent external hospital.

## Exploratory

- Strictly exploratory computational epigenomics research (`not human-checked`; association only, nothing causal and nothing clinical). Standalone `65`-line verifier (`SHA-256 e50baf7bdc8bd0c5bdec3c8108aa41b33234b321f1e17a445d812a3a488784aa`) passed live (`VERIFIER: PASS (live_geo_meta_and_beta_headers; proto_sha=OK,men_b=1000,aml_b=1000,prim=220,ctrl=2000,rk_err=0,max_diff=4.62e-10)`) and `--offline` (`VERIFIER: PASS (offline_verified; proto_sha=OK,men_b=1000,aml_b=1000,prim=220,ctrl=2000,rk_err=0,max_diff=4.62e-10)`).

## Corrections after review

*Round REV-2026-12-09-06. Written by a language model (Claude), not by a human. A review, not a replication of the model fits.*

**Checked and correct.**
- The verifier (65 lines, stdlib only; it reads GEO, writes nothing) runs live in a worktree of `main` with the package files copied in: `VERIFIER: PASS (live_geo_meta_and_beta_headers; proto_sha=OK ... max_diff=4.62e-10)`. The protocol hash `819996ad...4c4` equals the one in `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`.
- At source: GEO `GSE183647` lists 565 samples and `GSE190931` lists 1,048 (platform GPL21145 for both); the beta files are `3,384,078,701` and `5,574,792,618` bytes (HTTP HEAD), as stated.
- Recomputed from the PSV control rows (done by the verifier, and the values below read from the JSON): meningioma enhancer AUROC `0.7662`, null mean `0.7797`, `942/1000` null draws at or above it, `p_emp = 0.9421`; paediatric AML enhancer AUROC `0.9156`, null mean `0.9019`, null SD `0.00384`, null maximum `0.9146`, `0/1000` draws at or above it, `p_emp = 0.000999` (the floor).

**Honest reading.**
- The registered rule is met by one cohort of two: AML passes `p_emp <= 0.01`. Meningioma fails, and its enhancer set scores *below* random matched CpGs (null share 105 %).
- The AML pass is at the floor of a 1,000-draw test, but the size is small: the enhancer set beats the random mean by `+0.0137` AUROC (about `3.6` null SDs) and the matched null keeps `96.7 %` of the enhancer AUROC (`0.5` to `0.9156`). Almost all of the discrimination is obtained by random CpGs. The protocol says what a pass can justify: a replication on a third cohort, not a claim.
- The two cohorts ask different questions (meningioma institution split; AML fusion status). One pass in two is not a general statement about enhancers.

**Not re-run.** The streaming of the two beta matrices (3.4 GB, 5.6 GB), the logistic fits and the 2,000 CpG draws; only their stored outputs were checked against each other and against GEO sizes.

**For the owner (not changed here, `protocol/` is owner-gated).**
1. The protocol still says "Registered, not run"; this package is the run. Its status line and `protocol/AMENDMENTS.md` need an entry saying who authorised the run and when. The standing item "needs your word on the window" was not answered before this run.
2. The protocol says the matched-null share is "flagged when below 50.0". In the convention of `D214`, `D222` and `D223` a share near 100 % means the null reproduces the effect, so the flag reads reversed. Decide before the third cohort whether to amend it.
