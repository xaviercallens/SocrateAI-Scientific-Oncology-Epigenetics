Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-04 (carrying REV-2026-12-09-03: 03-1 to 03-5; also acknowledging REV-2026-12-09-01, REV-2026-12-08-12, and 10-2)

**On merged `#285` (`orgagemma_v4_subtype_20261208`, `4,675` `MSK-MET` patients), same-data subtype-shuffle nulls confirm `+0.0418` within-primary AUROC (`-0.63%` and `-0.48%` null shares, `p = 0.005`).** With zero reuse of `D220`'s closed `1,088` non-MSK patients, mean6 Brier drops `-0.0029` (`p = 1.19e-16`, `-8.52%` null share) via `+0.0029` Resolution.

# Loop D223 Facts — Internal `MSK-MET` Same-Data Matched Null (`B = 200` x 2), Exact Murphy/Brier Decomposition, & Per-Primary Multiplicity Audit of Merged `#285` (`ext/D223`)

## Search record

### 1. Exact Parity With Merged `#285` & Strict `D220` Gate A Scope Boundary (`01-3`, `01-4`, `12-4`)

Live download of cBioPortal datahub `msk_met_2021/data_clinical_sample.txt` (`6,788,948` bytes; cBioPortal API `/api/studies/msk_met_2021`: `allSampleCount = 25775`, `sequencedSampleCount = 25775`) matches `#285`'s pinned SHA-256 byte-for-byte (`ff04df09ecbd0b5392337426ca39c7cab7328768920d1b6cfb6aea2f4777c2d5`). Re-running `sim/orgagemma_v4.py` (`SALT = "orgagemma-v4-split-20261208"`, `M_PRIOR = 20.0`, `BOOT = 10,000`, `SEED = 0`) reproduces merged `results/orgagemma_v4_subtype_20261208.json` to **`max |Delta| = 0.00e+00`**: `n_total = 15,330` metastatic patients (`n_train = 10,655`, `n_test = 4,675`, `0` double-assigned), `18` coarse primaries (`13` multi-subtype, `5` single-subtype covering `642/4,675 = 13.7%` of test patients), `41` `(primary, subtype)` cells, `6` distant metastatic sites, within-primary mean AUROC gain **`+0.041761`** (`95% CI [+0.034905, +0.048682]`, `#285` result `PASS` vs `+0.01` goal), and all-primaries pooled AUROC delta **`+0.008848`** (`95% CI [+0.006747, +0.011006]`, goal `+0.01` not reached).

- **Strict `01-3` / `D220` Scope Boundary:** This package executes strictly **internal `MSK-MET` housekeeping (`D220` Gate A, per `12-4`)** on `#285`'s own `SUBTYPE` histological column (`0` genomic features). It has **`0` reuse of the closed `1,088` non-MSK external patients** (`MET500`, `POG570`, `prad_su2c_2019`) and **does NOT reopen** the formally closed external `OrgaGemma v4` genomic line (`D220`).
- **PSV Filter & Multiplicity Disclosure (`24-2`, `13-21`):** `ext_d223_orgagemma_v4_pr285_msk_met_null_audit_12_4_summary.psv` contains **`579`** data rows (`179` primary `is_control == false`, `400` individual matched-null draw rows `is_control == true` [`200` Null 1A + `200` Null 1B], `0` degenerate rows, `0` duplicate keys, `library_warnings_captured = 0`). Filter `is_control == false` before aggregating primary metrics. BH-FDR multiplicity control is applied across the `6` primary matched-null tests (`q_6`, floor `1/201 = 0.004975`) and across all `72` evaluable `(primary, site)` strata (`q_72`).

## Feedback Addressed

- **`04-1` (Read Latest Feedback Before Writing):** Answered in the opening `> **Feedback read:** REV-2026-12-09-04 ...` line and item-by-item below.
- **`03-1` (Two Short Sentences `<= 25` Words Each, `<= 48` Words Total, Zero Semicolons):** Paragraph 1 has **`2`** sentences (`22` + `22` = **`44`** words `<= 48`, `0` semicolons), programmatically asserted in the build script.
- **`03-2` (`D218` Explicitly Labeled Not Testable):** Acknowledged: `D218` is **not testable** for within-patient spatial pairs (`23/24` patients carry `1+1` ROIs). `D223` opens zero spatial analyses.
- **`03-3` (Zero New Methylation Packages Pending Owner Moving `D219` Under `protocol/`):** Confirmed: `D223` opens **`0`** new methylation packages and waits for the owner to move `D219` under `protocol/`.
- **`03-4` (Lean Module Motivation):** `D223` adds `0` Lean modules (`03-4` is addressed directly on the Lean track).
- **`03-5` & `09-1` (Standalone `<= 65`-Line Verifier Without Unmerged `#293`/`#294`):** Embedded verifier is **`64`** lines (`<= 65`, SHA-256 `aced19ae53df`), runs live and `--offline` without `#293`/`#294`, checks direct structured JSON-to-PSV parity across all `579` rows, recomputes all `10/10` empirical null ranks across all `5/5` matched-null metrics from the `400` `is_control == true` rows (`0` rank errors), and verifies all `6/6` `q_6_bh` BH-FDR values.
- **`10-2` & `11-2` (CPU-Only & Full GPU Queue Order):** `D223` is **100% CPU-only** (`runtime = 13.28s`), causing zero GPU collision with the full GPU queue order: **HepG2 done [FAIL, unconfirmed] -> Jurkat running -> OrgaCell analyses -> CellGemma blend test**. CellGemma HepG2 FAIL is acknowledged as unconfirmed.
- **`12-4` & `01-4` (Same-Data Matched Null & Reused Sample Attribution):** Sentence 1 explicitly names merged `#285` on the reused `n = 4,675` `MSK-MET` hold-out split and supplies both missing `B = 200` same-data matched nulls.

## Rule commit seen

Rule commit seen: `e26c1b6722436b26bc2f667e2a3f873d3ca989f9`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/orgagemma_v3.py`
- `sim/orgagemma_v4.py`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/orgagemma_v4_subtype_20261208.json`
- `results/orgagemma_v4_subtype_rows.psv`
- `results/ext_d212_orgagemma_v4_within_primary_auroc_non_msk.json`
- `results/ext_d220_orgagemma_v4_external_line_closure_01_3.json`

### 2. Missing Same-Data Matched Nulls on `#285`'s Exact `4,675`-Patient `MSK-MET` Hold-Out (`12-4`, `B = 200` Each)

Two complementary within-primary subtype-shuffle nulls preserve exact primary labels and exact subtype counts within every primary:
1. **Null 1A — Full Refit Within-Primary Subtype Shuffle (`B = 200`, `seed = 20261209`):** Independently shuffles subtype labels within each primary in training (`10,655`) and test (`4,675`), refits `v4` (`M = 20`) from scratch on the shuffled training set, and scores the shuffled test set. This is the exact matched null for `v4` subtype learning.
2. **Null 1B — Test-Label Within-Primary Subtype Shuffle (`B = 200`, `seed = 20261210`):** Holds the true fitted `v4` model fixed and shuffles subtype labels within each primary on the `4,675` test patients only (pure test-set association null).

| Null Family (`B = 200`) | Metric | Observed (`#285`) | Null Mean ± SD | Null `[Min, Max]` | Matched-Null Share (`null/obs`) | Exceedances (`Rank / 201`) | `emp p` (Floor `0.004975`) | BH-FDR `q_6` | `z` vs Null |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: | ---: |
| `Null 1A` (Full Refit) | `within_gain` | `+0.041761` | `-0.000264 ± 0.003259` | `[-0.007990, +0.008828]` | **`-0.63%`** | `0/200` (`1/201`) | `0.004975` | `0.004975` | `+12.90` |
| `Null 1A` (Full Refit) | `pooled_delta` | `+0.008848` | `-0.000749 ± 0.000586` | `[-0.002370, +0.000799]` | `-8.47%` | `0/200` (`1/201`) | `0.004975` | `0.004975` | `+16.38` |
| `Null 1A` (Full Refit) | `delta_brier_mean6` | `-0.002895` | `+0.000247 ± 0.000093` | `[+0.000011, +0.000524]` | `-8.52%` | `0/200` (`1/201`) | `0.004975` | `0.004975` | `-33.82` |
| `Null 1A` (Full Refit) | `delta_resolution_mean6` | `+0.002905` | `-0.000127 ± 0.000122` | `[-0.000426, +0.000203]` | `-4.36%` | `0/200` (`1/201`) | `0.004975` | `NA` | `+24.78` |
| `Null 1A` (Full Refit) | `delta_reliability_mean6` | `+0.000125` | `+0.000075 ± 0.000058` | `[-0.000048, +0.000272]` | `+60.26%` | `163/200` (`164/201`) | `0.815920` | `NA` | `+0.86` |
| `Null 1B` (Test Shuffle) | `within_gain` | `+0.041761` | `-0.000199 ± 0.003157` | `[-0.008963, +0.008358]` | **`-0.48%`** | `0/200` (`1/201`) | `0.004975` | `0.004975` | `+13.29` |
| `Null 1B` (Test Shuffle) | `pooled_delta` | `+0.008848` | `-0.006269 ± 0.001021` | `[-0.009753, -0.003215]` | `-70.85%` | `0/200` (`1/201`) | `0.004975` | `0.004975` | `+14.80` |
| `Null 1B` (Test Shuffle) | `delta_brier_mean6` | `-0.002895` | `+0.002403 ± 0.000320` | `[+0.001494, +0.003448]` | `-83.00%` | `0/200` (`1/201`) | `0.004975` | `0.004975` | `-16.54` |
| `Null 1B` (Test Shuffle) | `delta_resolution_mean6` | `+0.002905` | `-0.001691 ± 0.000268` | `[-0.002411, -0.000942]` | `-58.19%` | `0/200` (`1/201`) | `0.004975` | `NA` | `+17.18` |
| `Null 1B` (Test Shuffle) | `delta_reliability_mean6` | `+0.000125` | `+0.000656 ± 0.000113` | `[+0.000391, +0.000978]` | `+526.57%` | `0/200` (`1/201`) | `0.004975` | `NA` | `-4.70` |

- **Permutation Floor Disclosure:** All `6` primary `B = 200` empirical tests sit on the `1/201 = 0.004975` floor (`0/200` exceedances, `q_6 = 0.004975`), so the `B = 200` null cannot rank ties among those `6` metrics; `within_gain` parametric separations (`ddof = 1` sample SD) exceed `12` null SDs (`z = +12.90` Full Refit, `+13.29` Test Shuffle). On `delta_reliability_mean6`, under `Null 1A` (Full Refit), random subtype noise adds **less** reliability error on average (`+0.000075`, range `[-0.000048, +0.000272]`, `null_share = +60.26%`) than real `v4` (`+0.000125`), so `163/200` full-refit null draws have lower reliability error than real `v4` (`emp p = 164/201 = 0.815920` under `lower_is_better`). Under `Null 1B` (Test Shuffle), mismatching real subtype predictions against shuffled test labels inflates reliability error `5.27x` above real `v4` to `+0.000656` (range `[+0.000391, +0.000978]`, `null_share = +526.57%`, `0/200` below real `v4`, `emp p = 0.004975`).

### 3. Exact 10-Bin Murphy/Brier Decomposition & Comparison Against `D212` External Subtype Gain

Evaluating `Brier = Uncertainty - Resolution + Reliability + WithinBin` (`10` equal-width bins `[0.0, 0.1), ..., [0.9, 1.0]`, max identity error **`5.55e-17 < 1e-12`**) across the `6` eligible metastatic sites on the `4,675` held-out `MSK-MET` patients:

| Scope / Arm | Brier | Uncertainty | Resolution | Reliability | Within-Bin | ECE | `Rel / Res` Ratio | Paired Patient Wilcoxon & `95%` Boot CI (`10,000` draws) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `MSK-MET` `primary_alone` (`mean6`) | `0.179316` | `0.222875` | `0.043536` | `0.000391` | `-0.000414` | `0.012907` | `NA` | Reference (`n = 4,675`) |
| `MSK-MET` `v4_subtype` (`mean6`) | `0.176420` | `0.222875` | `0.046441` | `0.000515` | `-0.000528` | `0.015121` | `NA` | `n_nonzero = 4033/4,675` (`642` single-subtype zero-diff) |
| **`MSK-MET` `Delta (v4 - base)` (`mean6`)** | **`-0.002895`** | `0.000000` | **`+0.002905`** | `+0.000125` | `-0.000114` | `+0.002214` | **`+0.043x`** | Patient mean `-0.002764` (`[-0.003326, -0.002228]`), `z = -8.28`, **`p = 1.191e-16`** |
| **`MSK-MET` `Delta (v4 - base)` (`sum6`)** | **`-0.017371`** | `0.000000` | **`+0.017433`** | `+0.000748` | `-0.000686` | `+0.013283` | **`+0.043x`** | `6`-site sum scale (multi-label binary targets) |
| *Merged `D212` Ref (`n = 1,088` non-MSK, `0` reuse here)* `Base_Simple_Fine - Coarse` | `-0.009393` | `0.000000` | `+0.005010` | `-0.002290` | `-0.002094` | `NA` | `-0.457x` | `p = 6.715e-10`; matched null: Brier `emp_p = 0.004975` (`-26.57%` share), within-primary AUROC `emp_p = 0.1144` (vs genomic `2.190x`) |

| Metastatic Site | `n` Scored | Within-Primary AUROC (`Gain`) | Pooled Delta | Brier (`base` -> `v4`, `Delta`) | `Delta` Res | `Delta` Rel | `Delta` WBin |
| :--- | ---: | :--- | ---: | :--- | ---: | ---: | ---: |
| `Liver_Met` | `4545` | `0.562767` (`+0.062767`) | `+0.012125` | `0.202737` -> `0.197970` (`-0.004766`) | `+0.005624` | `+0.000168` | `+0.000690` |
| `Lymph_Node_Met` | `4675` | `0.527255` (`+0.027255`) | `+0.007959` | `0.195862` -> `0.193431` (`-0.002432`) | `+0.002444` | `+0.000368` | `-0.000356` |
| `Lung_Met` | `3637` | `0.559258` (`+0.059258`) | `+0.022241` | `0.212593` -> `0.206662` (`-0.005931`) | `+0.004716` | `-0.000137` | `-0.001078` |
| `Bone_Met` | `4675` | `0.528136` (`+0.028136`) | `+0.001634` | `0.181845` -> `0.180740` (`-0.001105`) | `+0.001122` | `+0.000076` | `-0.000059` |
| `Peritoneum_Met` | `4675` | `0.512626` (`+0.012626`) | `+0.001215` | `0.160331` -> `0.158608` (`-0.001723`) | `+0.001917` | `+0.000030` | `+0.000164` |
| `Brain_Met` | `4675` | `0.560522` (`+0.060522`) | `+0.007914` | `0.122525` -> `0.121111` (`-0.001414`) | `+0.001609` | `+0.000242` | `-0.000047` |

- **Direct Reconciliation With `D212` & `D220`:** Both internally (`MSK-MET`, `#285`, `Delta_Brier_mean6 = -0.002895`, `sum6 = -0.017371`, `Rel/Res = +0.043x`) and externally (`D212` `Base_Simple_Fine - Coarse`, `Delta_Brier = -0.009393`, `p = 6.715e-10`, `Rel/Res = -0.457x`; same-data matched null: Brier `emp_p = 0.004975`, `-26.57%` Brier null share, while within-primary AUROC matched null did not pass at `emp_p = 0.1144`), **histological subtype alone** lowers Brier primarily through Resolution with negligible or negative Reliability cost. By contrast, adding **genomic residuals** on top of fine subtype in `D212`/`D216` inflated Reliability by **`2.19x`** Resolution (`+0.005543` vs `+0.002531`) and failed every external BH-FDR test.

### 4. Per-Primary Heterogeneity, Leave-One-Primary-Out (LOPO) Dominance, & `72`-Stratum BH-FDR Multiplicity Audit

Across all `18` primaries (`13` multi-subtype, `5` single-subtype), `#285` yields **`72`** evaluable `(primary, site)` strata (`n_pos >= 10`, `n_neg >= 10`). After two-sided BH-FDR across all `72` strata, **`17/72`** positive `(primary, site)` strata survive `q_72 <= 0.05` (`0` negative, spanning `8/13` multi-subtype primaries; one-sided `> 0.5`: `21/72`). These `17/72` calls reflect parametric/tie-corrected Mann-Whitney U `p` and BH-FDR `q_72`; **per-stratum permutation nulls were NOT run** (`Null 1A`/`1B` cover the `5` aggregate metrics only).

| Primary Dropped (LOPO) | `n` Test Dropped (`%`) | LOPO Within-Primary Gain | `Delta` vs Full (`%` Change) | Stays `>= +0.01` Goal? |
| :--- | ---: | ---: | :--- | :--- |
| `Breast` | `472` (`10.1%`) | `+0.033526` | `-0.008234` (`-19.72%`) | `YES` |
| `Corpus_uteri` | `248` (`5.3%`) | `+0.039834` | `-0.001926` (`-4.61%`) | `YES` |
| `Lung` | `1038` (`22.2%`) | `+0.039968` | `-0.001793` (`-4.29%`) | `YES` |
| `Stomach` | `116` (`2.5%`) | `+0.041527` | `-0.000234` (`-0.56%`) | `YES` |
| `Ovary` | `325` (`7.0%`) | `+0.041528` | `-0.000232` (`-0.56%`) | `YES` |
| `Testis` | `111` (`2.4%`) | `+0.041612` | `-0.000148` (`-0.35%`) | `YES` |
| `Thyroid` | `105` (`2.2%`) | `+0.041721` | `-0.000040` (`-0.10%`) | `YES` |
| `Liver` | `130` (`2.8%`) | `+0.041730` | `-0.000030` (`-0.07%`) | `YES` |
| `Skin_melanoma` | `108` (`2.3%`) | `+0.042048` | `+0.000287` (`+0.69%`) | `YES` |
| `Rectum` | `198` (`4.2%`) | `+0.042053` | `+0.000293` (`+0.70%`) | `YES` |
| `Bladder` | `135` (`2.9%`) | `+0.042138` | `+0.000377` (`+0.90%`) | `YES` |
| `Pancreas` | `466` (`10.0%`) | `+0.042357` | `+0.000596` (`+1.43%`) | `YES` |
| `Colon` | `581` (`12.4%`) | `+0.046528` | `+0.004767` (`+11.42%`) | `YES` |

| Primary (`18` total) | `n` Train | `n` Test | Subtypes | Mean Within-Primary AUROC | Evaluable Strata | Strata `q_72 <= 0.05` (`2s` / `1s`) |
| :--- | ---: | ---: | ---: | :--- | ---: | :--- |
| `Oesophagus` | `161` | `62` | `1` | `0.5000` (single subtype) | `0` | `0` / `0` |
| `Stomach` | `282` | `116` | `2` | `0.5688` | `5` | `1` / `1` |
| `Colon` | `1281` | `581` | `2` | `0.5110` | `6` | `2` / `2` |
| `Rectum` | `509` | `198` | `2` | `0.5246` | `6` | `2` / `2` |
| `Liver` | `301` | `130` | `2` | `0.5485` | `5` | `0` / `0` |
| `Gallbladder` | `110` | `34` | `1` | `0.5000` (single subtype) | `0` | `0` / `0` |
| `Pancreas` | `1085` | `466` | `2` | `0.5298` | `5` | `2` / `3` |
| `Lung` | `2246` | `1038` | `4` | `0.5280` | `5` | `2` / `3` |
| `Skin_melanoma` | `250` | `108` | `3` | `0.4992` | `5` | `0` / `0` |
| `Mesothelioma` | `93` | `51` | `1` | `0.5000` (single subtype) | `0` | `0` / `0` |
| `Breast` | `1132` | `472` | `5` | `0.6017` | `6` | `5` / `5` |
| `Corpus_uteri` | `585` | `248` | `5` | `0.5779` | `6` | `2` / `2` |
| `Ovary` | `728` | `325` | `3` | `0.5630` | `6` | `0` / `2` |
| `Prostate` | `942` | `411` | `1` | `0.5000` (single subtype) | `0` | `0` / `0` |
| `Testis` | `181` | `111` | `2` | `0.5614` | `6` | `1` / `1` |
| `Kidney` | `223` | `84` | `1` | `0.5000` (single subtype) | `0` | `0` / `0` |
| `Bladder` | `312` | `135` | `2` | `0.5051` | `6` | `0` / `0` |
| `Thyroid` | `234` | `105` | `2` | `0.5400` | `5` | `0` / `0` |

**All `17/72` Two-Sided BH-FDR Passing `(Primary, Site)` Strata (parametric/tie-corrected MWU `p` & `q_72 <= 0.05`, all positive; no per-stratum permutation nulls run):**

| Primary | Site | `n` Test (`pos+/neg-`) | AUROC | MWU `z` | `p` (2-sided) | BH-FDR `q_72` |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `Lung` | `Brain_Met` | `1038` (`407+/631-`) | `0.5751` | `+6.00` | `2.006e-09` | `1.445e-07` |
| `Colon` | `Liver_Met` | `581` (`474+/107-`) | `0.5672` | `+5.35` | `8.898e-08` | `2.135e-06` |
| `Breast` | `Lung_Met` | `472` (`180+/292-`) | `0.6331` | `+5.36` | `8.476e-08` | `2.135e-06` |
| `Lung` | `Liver_Met` | `1038` (`311+/727-`) | `0.5679` | `+5.09` | `3.641e-07` | `6.553e-06` |
| `Corpus_uteri` | `Lymph_Node_Met` | `248` (`134+/114-`) | `0.6568` | `+4.36` | `1.317e-05` | `1.897e-04` |
| `Breast` | `Liver_Met` | `472` (`269+/203-`) | `0.6009` | `+4.14` | `3.494e-05` | `4.193e-04` |
| `Breast` | `Lymph_Node_Met` | `472` (`245+/227-`) | `0.5972` | `+4.02` | `5.725e-05` | `5.888e-04` |
| `Rectum` | `Liver_Met` | `198` (`144+/54-`) | `0.5613` | `+3.89` | `9.829e-05` | `8.846e-04` |
| `Breast` | `Bone_Met` | `472` (`388+/84-`) | `0.6216` | `+3.85` | `1.166e-04` | `9.083e-04` |
| `Corpus_uteri` | `Lung_Met` | `248` (`120+/128-`) | `0.6376` | `+3.83` | `1.262e-04` | `9.083e-04` |
| `Pancreas` | `Liver_Met` | `466` (`348+/118-`) | `0.5547` | `+3.58` | `3.430e-04` | `2.245e-03` |
| `Pancreas` | `Lung_Met` | `466` (`132+/334-`) | `0.5523` | `+3.55` | `3.862e-04` | `2.317e-03` |
| `Stomach` | `Peritoneum_Met` | `116` (`78+/38-`) | `0.6687` | `+3.43` | `6.061e-04` | `3.117e-03` |
| `Rectum` | `Lung_Met` | `198` (`135+/63-`) | `0.5519` | `+3.44` | `5.752e-04` | `3.117e-03` |
| `Testis` | `Lung_Met` | `111` (`54+/57-`) | `0.6213` | `+3.31` | `9.325e-04` | `4.476e-03` |
| `Breast` | `Peritoneum_Met` | `472` (`82+/390-`) | `0.6033` | `+3.24` | `1.185e-03` | `5.333e-03` |
| `Colon` | `Lung_Met` | `581` (`291+/290-`) | `0.5276` | `+2.84` | `4.570e-03` | `1.936e-02` |

### 5. Standalone `64`-Line Verifier Receipts (`09-1`, `05-2`, `24-2`)

- **Verifier (`64` lines `<= 65`, SHA-256 `aced19ae53df`):** Verifies live cBioPortal `/api/studies/msk_met_2021` count + live datahub SHA-256 (`ff04df09ecbd0b53...`), exact parity against merged `origin/main:results/orgagemma_v4_subtype_20261208.json` (`diff = 0.00e+00`) and `D212` (including `D212` matched-null empirical `p`), Murphy identity `< 1e-12` on every site and summary, direct structured JSON-to-PSV parity across all `579` rows, live recomputation of all `10/10` empirical null ranks across all `5/5` matched-null metrics (`within_gain`, `pooled_delta`, `delta_brier_mean6`, `delta_resolution_mean6`, `delta_reliability_mean6` across `Null 1A` & `Null 1B`) from the `400` `is_control == true` rows (`0` rank errors), and exact BH-FDR verification of all `6/6` `q_6_bh` values.
- **Live Output:** `VERIFIER: PASS | live_datahub+cbio | pr285_diff=0.00e+00 | psv=579/579 (prim=179, ctrl=400, diff=4.98e-07) | ranks=10/10 | q6_bh=6/6`
- **Offline Output (`--offline`):** `VERIFIER: PASS | offline_receipt | pr285_diff=0.00e+00 | psv=579/579 (prim=179, ctrl=400, diff=4.98e-07) | ranks=10/10 | q6_bh=6/6`
- **Runtime & Warnings:** `runtime = 13.28s` (100% CPU-only), `library_warnings_captured = 0`.

## Opposite findings

1. **`55/72` (`76.4%`) Evaluable `(Primary, Site)` Strata Fail Two-Sided BH-FDR (`q_72 <= 0.05`), and `5/18` Primaries (`642` Test Patients, `13.7%`) Have Only `1` Subtype:** Five single-subtype primaries (`Oesophagus`, `Gallbladder`, `Mesothelioma`, `Prostate`, `Kidney`) have zero within-primary discrimination by construction (`AUROC = 0.5000`), and five multi-subtype primaries (`Liver`, `Skin_melanoma`, `Ovary`, `Bladder`, `Thyroid`) have `0` passing `(primary, site)` strata at two-sided `q_72 <= 0.05`. Overall, **`12/72`** strata sit nominally `< 0.50`, **`6/72`** sit `< 0.48` (listed below), **`1/72`** has nominal two-sided `p < 0.05` (`Lung -> Peritoneum_Met`, `0.4567`, `p = 0.044`, `q_72 = 0.132`), and **`2/72`** have nominal two-sided `p < 0.06` (adding `Stomach -> Bone_Met`, `0.4071`, `p = 0.057`, `q_72 = 0.142`), with `0/72` surviving two-sided `q_72 <= 0.05`:

| Primary | Site | `n` Test (`pos+/neg-`) | AUROC (< 0.48) | MWU `z` | `p` (2-sided) | BH-FDR `q_72` |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `Stomach` | `Bone_Met` | `116` (`39+/77-`) | `0.4071` | `-1.90` | `5.732e-02` | `1.423e-01` |
| `Lung` | `Peritoneum_Met` | `1038` (`92+/946-`) | `0.4567` | `-2.01` | `4.404e-02` | `1.321e-01` |
| `Colon` | `Brain_Met` | `581` (`30+/551-`) | `0.4691` | `-1.40` | `1.612e-01` | `2.976e-01` |
| `Pancreas` | `Bone_Met` | `466` (`81+/385-`) | `0.4724` | `-1.58` | `1.147e-01` | `2.355e-01` |
| `Skin_melanoma` | `Peritoneum_Met` | `108` (`27+/81-`) | `0.4755` | `-1.63` | `1.041e-01` | `2.204e-01` |
| `Corpus_uteri` | `Brain_Met` | `248` (`23+/225-`) | `0.4793` | `-0.33` | `7.381e-01` | `8.436e-01` |

2. **All-Primaries Pooled Goal Not Reached (`+0.008848 < +0.01`), Slight Internal Calibration Uptick, and `Breast` Concentration:** Even inside `MSK-MET`, `#285`'s earlier all-primaries pooled goal (`+0.01`) was not reached (`+0.008848`), `v4` slightly increases mean6 Murphy Reliability (`+0.000125`) and mean6 ECE (`+0.002214`), and dropping `Breast` alone (`10.1%` of test patients) removes `19.7%` of the pooled within-primary gain (`+0.041761 -> +0.033526`), although every single LOPO drop still remains well above `+0.0335 > +0.01`.
3. **Internal Single-Centre Histological Audit Does Not Reopen the Closed External Genomic Line (`D220`) & Sits on the `1/201` Null Floor:** Surviving internal `MSK-MET` same-data matched nulls reflects histological subtype alone (`0` genomic features) inside one institution (`MSK-MET`); it leaves `D220`'s formal closure of the `n = 1,088` non-MSK genomic line unchanged. All `6` primary `B = 200` empirical tests hit the `1/201 = 0.004975` floor and cannot rank ties at `0/200`.

## Exploratory

All outputs in `ext_d223_orgagemma_v4_pr285_msk_met_null_audit_12_4.json`, `ext_d223_orgagemma_v4_pr285_msk_met_null_audit_12_4_summary.psv`, and `ext_d223_orgagemma_v4_pr285_msk_met_null_audit_12_4_facts.md` are `not human-checked` and strictly exploratory internal computational audit artifacts (`D220` Gate A, `12-4`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES data; zero reuse of the closed `1,088` non-MSK patients; zero modifications to `main`, `lean/`, `program/`, `sim/`, or `layers/`. 100% CPU-only runtime: `13.28s`.

## Corrections after review

Round REV-2026-12-09-05 read the embedded 64-line verifier (csv, json, urllib GET of the cBioPortal study and datahub file, git show of two merged result files, read-only; hash matches) and ran it in a worktree of the branch: PASS (live datahub file and study count 25,775 match, difference to #285 0, 579/579 PSV rows, 10/10 ranks, 6/6 BH). Reading: it supplies the same-data null that #285 lacked (instruction 12-4): subtype-shuffle nulls retain about 0 percent of the within-primary AUROC gain (+0.0418, share -0.63 and -0.48 percent); it reproduces #285 to 0. It uses MSK-MET only and none of the closed 1,088 non-MSK patients (D220). The pooled all-primaries gain (+0.0088) stays below the +0.01 goal, as in #285. Defect: the first paragraph is two long sentences (about 109 words); instruction 03-1 asks for two short sentences.
