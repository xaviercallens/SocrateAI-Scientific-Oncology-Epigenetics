# Loop D186 Facts — Merged `#142` CellGemma K562 Leave-One-Out Audit (`N = 244` Unique Knockdowns) and Matching-Tissue Myeloid Transfer Test on Fresh Unique BeatAML (`aml_ohsu_2018`, `n = 225` Patients) (`ext/D186`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d186_cellgemma_loo_audit_and_fresh_beataml_transfer_summary.psv` holds `2841` data rows with lowercase boolean `is_control` (`true`/`false`): `41` primary rows (`is_control == false`) and `2800` expression- and variance-matched null control rows (`is_control == true`, `B = 200` draws across all `2` universes and all `6` targets; `0` duplicate key violations per `24-1`); filter `is_control == false` before aggregating primary metrics. Multiplicity (`multiplicity` / BH-FDR multiple-testing correction): applied across the `m = 9` Part A paired K562 contrasts (`q_9`), the `m = 2` Part B matched-null universe tests (`q_2`), and the `m = 6` per-target matched-null tests (`q_6`); `0/2` primary Part B empirical p-values sit on the `1/201 = 0.00498` floor. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-10 (carried forward by REV-2026-12-07-11 / `11-1`; addressing `10-1` to `10-4` and `11-2`; off-main feedback memos `REV-2026-12-07-05`..`-11` were read from their feedback branches and are intentionally omitted from `## Files opened` because they are not on `origin/main @ 9518dbd`) — changed: **`10-1`**: put the `B = 200` expression- and variance-matched non-K562 random gene-set null directly in the headline, stated explicitly what structure it removes and what it cannot refute, and printed the exact paired Wilcoxon `p` right beside the matched-null empirical `p`; **`10-2`**: evaluated TWO K562 panel universe sizes (`K562_Top32` and `K562_Top64`) and reported BOTH and whether the conclusion flips in the VERY FIRST headline sentence; **`10-4` & `11-1`**: answered `REV-2026-12-07-10` and `REV-2026-12-07-11` here item by item; **`11-2`**: cited merged `#142` CellGemma JSON files directly from `origin/main @ 9518dbd` in `## Files opened` and reported `CellGemma (3 decodes) − LOO observed mean` FIRST in Part A; not changed: **`10-3`** (requires extending `07-3`'s Lean-4 literal transcription audit to check JSON values against PSV; `D186` is an empirical Python multi-cohort package with zero `.lean` files, so the Lean transcription half does not apply, while `F7` independently verifies exact disk PSV-to-JSON recomputation parity `< 1e-8` across all observed and `B = 200` null rows).

## Rule commit seen

Rule commit seen: `9518dbde445a652194df72b73873277ceb64e3cd`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/t4_confirm_k562_20261207_result.json`
- `results/t4_replicate_k562_cell0_20261207_result.json`
- `results/orgacell_cellgemma_bridge_loop2_20261207_result.json`

## Search record

### 1. Executive Headline (`10-2` Universe Sensitivity FIRST, `10-1` Matched-Structure Null + Exact Wilcoxon `p`, `11-2` CellGemma vs LOO FIRST)

- **HEADLINE (`10-2` Two-Universe Sensitivity + `10-1` Structure-Matched Null & Exact Wilcoxon `p` FIRST):** On 100% fresh unique myeloid BeatAML (`aml_ohsu_2018`, `0` prior mentions on `origin/main @ 9518dbd` and is unique to this package in this round per `05-4`, `n = 225` complete 1:1 unique patients with RNA-seq + exome + clinical labs across `N = 6` myeloid targets, exact two-sided Wilcoxon floor `2/2^6 = 0.03125 < 0.05`), testing BOTH externally CellGemma-ranked K562 knockdown panel universes in leak-free 5-fold patient CV against **`B = 200` expression- and variance-matched non-K562 random gene sets** (`948` complete non-K562 protein-coding background genes): (1) **`K562_Top32`** achieves mean OOF `R² = +0.23108` (`median = +0.26930`, `SD = 0.15630`) vs matched-null mean `+0.22380 ± 0.03258` (`mean ΔR² = +0.00728`, `median ΔR² = +0.00128`, wins `3/6`, **exact paired Wilcoxon `p = 1.00000`**, matched-null upper-tail **`p = 0.40796 (82/201)`**, `q_2 = 0.81592` — exceeds and does not beat the matched null at 0.05); (2) **`K562_Top64`** achieves mean OOF `R² = +0.25250` (`median = +0.30628`, `SD = 0.15434`) vs matched-null mean `+0.28316 ± 0.02610` (`mean ΔR² = -0.03066`, `median ΔR² = -0.02782`, wins `0/6`, **exact paired Wilcoxon `p = 0.03125`**, matched-null upper-tail **`p = 0.85572 (172/201)`**, `q_2 = 0.85572` — trails and does not beat the matched null at 0.05); thus **the qualitative 0.05 conclusion does NOT flip between the two panel sizes**. This matched-structure null removes gene-set cardinality (`k = 32` or `64`), baseline BeatAML `log2(CPM + 1)` expression level (`panel 5.734` vs `null 5.674` at `k=32`), and expression variance (`panel SD 0.573` vs `null SD 0.586`); it **cannot refute** general proliferative/essential-gene co-expression shared across housekeeping genes independent of CellGemma's K562 recall rank (probed separately below via `K562_Top` vs `K562_Bottom`).
- **PART A HEADLINE (`11-2` Merged `#142` CellGemma K562 Pooled Audit — `CellGemma − LOO Observed Mean` FIRST):** Reading `results/t4_confirm_k562_20261207_result.json` (`n = 180`) and `results/t4_replicate_k562_cell0_20261207_result.json` (`n = 64`) directly from `origin/main @ 9518dbd` (`0` knockdown-gene overlap → **`Pooled_244` = `244` unique K562 knockdowns**): against the strongest no-model baseline (**`LOO Observed Mean`**), **`CellGemma (3 decodes) − LOO Observed Mean`** is negative in EVERY stratum — `Confirm_180`: **`-0.00468`** (`95% CI [-0.00960, +0.00027]`, median `-0.00953`, SD `0.03334`, wins `68/180`, Wilcoxon `p = 1.341e-02`, exact `nct` `MDE_80 = 0.00700` in `LL-15` `[0.5/k, 5.5/k] = [0.00124, 0.01367]`); `Cell0_64`: **`-0.00776`** (`95% CI [-0.01465, -0.00073]`, median `-0.00895`, SD `0.02855`, wins `22/64`, Wilcoxon `p = 2.142e-02`, exact `nct` `MDE_80 = 0.01015` in `[0.00178, 0.01963]`); **`Pooled_244`**: **`-0.00549`** (`95% CI [-0.00949, -0.00148]`, median `-0.00907`, SD `0.03212`, wins `90/244` [`36.9%`], paired Wilcoxon **`p = 1.068e-03`**, `q_9 = 1.602e-03`, exact `nct` `MDE_80 = 0.00578` inside `LL-15` `[0.5/k, 5.5/k] = [0.00103, 0.01131]` at `k = sqrt(n)/sd = 486.31`). Second, **`CellGemma (3 decodes) − mean_shift`** is positive across `Pooled_244`: **`+0.01027`** (`95% CI [+0.00745, +0.01314]`, median `+0.00565`, SD `0.02274`, wins `158/244`, Wilcoxon `p = 9.213e-10`, `q_9 = 2.764e-09`). In the merged liver-metastasis Visium bridge (`results/orgacell_cellgemma_bridge_loop2_20261207_result.json`, `n = 6` cells, sign-test floor `0.01562`), `CellGemma − random median` mean = `-0.0117` (`2/6` top-2 ranks) and `CellGemma − observed Replogle` mean = `-0.0076`.

### 2. Part A — Merged `#142` CellGemma K562 Paired Contrasts (`11-2`, `18-1` Strongest Comparator First, `LL-15` `MDE_80`)

| Scope (`n`) | Contrast (`Strongest Comparator First`) | Mean `Δr` | Median `Δr` | `SD(Δr)` | `95%` Boot CI (`10k`, seed `0`) | Wins | Paired Wilcoxon `p` (`q_9`) | `MDE_80` (`LL-15` `[0.5/k, 5.5/k]`) |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | :--- | :--- |
| `Confirm_180` (`180`) | `CellGemma_3decodes_minus_LOO_ObservedMean` | **`-0.00468`** | `-0.00953` | `0.03334` | `[-0.00960, +0.00027]` | `68/180` (`37.8%`) | `1.341e-02` (`q=1.509e-02`) | `0.00700` (`[0.00124, 0.01367]`) |
| `Confirm_180` (`180`) | `CellGemma_3decodes_minus_MeanShift` | **`+0.01077`** | `+0.00511` | `0.02326` | `[+0.00739, +0.01423]` | `117/180` (`65.0%`) | `7.641e-08` (`q=1.375e-07`) | `0.00488` (`[0.00087, 0.00954]`) |
| `Confirm_180` (`180`) | `CellGemma_3decodes_minus_WrongKnockdown` | **`+0.02085`** | `+0.01168` | `0.02657` | `[+0.01697, +0.02485]` | `139/180` (`77.2%`) | `1.241e-18` (`q=5.586e-18`) | `0.00558` (`[0.00099, 0.01089]`) |
| `Cell0_64` (`64`) | `CellGemma_3decodes_minus_LOO_ObservedMean` | **`-0.00776`** | `-0.00895` | `0.02855` | `[-0.01465, -0.00073]` | `22/64` (`34.4%`) | `2.142e-02` (`q=2.142e-02`) | `0.01015` (`[0.00178, 0.01963]`) |
| `Cell0_64` (`64`) | `CellGemma_3decodes_minus_MeanShift` | **`+0.00888`** | `+0.00861` | `0.02130` | `[+0.00361, +0.01408]` | `41/64` (`64.1%`) | `2.450e-03` (`q=3.150e-03`) | `0.00758` (`[0.00133, 0.01465]`) |
| `Cell0_64` (`64`) | `CellGemma_3decodes_minus_WrongKnockdown` | **`+0.02124`** | `+0.01555` | `0.02295` | `[+0.01564, +0.02697]` | `50/64` (`78.1%`) | `9.216e-09` (`q=2.074e-08`) | `0.00816` (`[0.00143, 0.01578]`) |
| `Pooled_244` (`244`) | `CellGemma_3decodes_minus_LOO_ObservedMean` | **`-0.00549`** | `-0.00907` | `0.03212` | `[-0.00949, -0.00148]` | `90/244` (`36.9%`) | `1.068e-03` (`q=1.602e-03`) | `0.00578` (`[0.00103, 0.01131]`) |
| `Pooled_244` (`244`) | `CellGemma_3decodes_minus_MeanShift` | **`+0.01027`** | `+0.00565` | `0.02274` | `[+0.00745, +0.01314]` | `158/244` (`64.8%`) | `9.213e-10` (`q=2.764e-09`) | `0.00409` (`[0.00073, 0.00801]`) |
| `Pooled_244` (`244`) | `CellGemma_3decodes_minus_WrongKnockdown` | **`+0.02096`** | `+0.01293` | `0.02562` | `[+0.01777, +0.02415]` | `189/244` (`77.5%`) | `6.182e-26` (`q=5.564e-25`) | `0.00461` (`[0.00082, 0.00902]`) |

### 3. Part B — BeatAML (`aml_ohsu_2018`) Matching-Tissue Myeloid Evaluation (`18-1` Strongest Comparator First, `02-1` Reverse Ablation First)

#### Table B (K562_Top32) — Models Ordered Strongest-First (`N = 6` Myeloid Targets, `n = 225` Unique Patients, 5-Fold CV)

| Model / Comparator (`Strongest First`) | Mean OOF `R²` | Median OOF `R²` | `SD(R²)` | Min `R²` | Max `R²` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `K562_Top32_plus_Demo` | **`+0.23825`** | `+0.28919` | `0.15881` | `-0.00615` | `+0.37495` |
| `K562_Top32` | **`+0.23108`** | `+0.26930` | `0.15630` | `-0.01948` | `+0.37750` |
| `MatchedNull_B200_Mean` | **`+0.22380`** | `+0.25703` | `0.13006` | `-0.00236` | `+0.34856` |
| `K562_Bottom32` | **`+0.17385`** | `+0.20020` | `0.09850` | `-0.00782` | `+0.25468` |
| `Demographics_Only` | **`-0.01031`** | `-0.01125` | `0.01351` | `-0.02755` | `+0.01226` |
| `NoModel_TrainMean` | **`-0.01234`** | `-0.01405` | `0.00580` | `-0.01815` | `-0.00501` |

- **Within-K562 CellGemma Rank Test (`K562_Top32` minus `K562_Bottom32`):** mean `ΔR² = +0.05723` (median `+0.04762`, SD `0.09088`, wins `3/6`, exact paired Wilcoxon `p = 0.43750`). **Reverse ablation FIRST (`02-1`, `K562_Top32_plus_Demo − Demographics_Only`):** mean `ΔR² = +0.24856` (median `+0.29591`, SD `0.16512`, wins `5/6`, exact Wilcoxon `p = 0.06250`). **Forward ablation (`K562_Top32_plus_Demo − K562_Top32`):** mean `ΔR² = +0.00717` (median `+0.00091`, SD `0.02138`, wins `3/6`, exact Wilcoxon `p = 0.68750`).

| Myeloid Target (`K562_Top32`) | `K562_Top32` `R²` | Matched Null Mean (`±SD`) | `ΔR²` vs Matched Null | `K562_Bottom32` `R²` | `Demo_Only` `R²` | Matched-Null Upper `p` (`q_6`) |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `log1p_WBC` | `+0.37750` | `+0.29652 ± 0.07132` | `+0.08098` | `+0.25468` | `-0.01573` | p = 0.14428 (29/201) (`q_6=0.72388`) |
| `PB_BLAST_PERCENTAGE` | `+0.32270` | `+0.31850 ± 0.06350` | `+0.00420` | `+0.21580` | `-0.01740` | p = 0.46766 (94/201) (`q_6=0.72388`) |
| `BM_BLAST_PERCENTAGE` | `+0.36519` | `+0.34856 ± 0.06106` | `+0.01663` | `+0.18460` | `-0.00668` | p = 0.40299 (81/201) (`q_6=0.72388`) |
| `FLT3_mut` | `+0.12467` | `+0.16406 ± 0.05420` | `-0.03939` | `+0.14343` | `-0.02755` | p = 0.78109 (157/201) (`q_6=0.78607`) |
| `NPM1_mut` | `+0.21590` | `+0.21754 ± 0.06828` | `-0.00164` | `+0.25240` | `-0.00676` | p = 0.48259 (97/201) (`q_6=0.72388`) |
| `DNMT3A_mut` | `-0.01948` | `-0.00236 ± 0.02428` | `-0.01712` | `-0.00782` | `+0.01226` | p = 0.78607 (158/201) (`q_6=0.78607`) |

#### Table B (K562_Top64) — Models Ordered Strongest-First (`N = 6` Myeloid Targets, `n = 225` Unique Patients, 5-Fold CV)

| Model / Comparator (`Strongest First`) | Mean OOF `R²` | Median OOF `R²` | `SD(R²)` | Min `R²` | Max `R²` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `MatchedNull_B200_Mean` | **`+0.28316`** | `+0.33741` | `0.15730` | `+0.00477` | `+0.44829` |
| `K562_Top64_plus_Demo` | **`+0.25986`** | `+0.31522` | `0.14351` | `+0.00496` | `+0.39250` |
| `K562_Top64` | **`+0.25250`** | `+0.30628` | `0.15434` | `-0.02906` | `+0.39520` |
| `K562_Bottom64` | **`+0.22277`** | `+0.25690` | `0.12418` | `+0.01252` | `+0.34465` |
| `Demographics_Only` | **`-0.01031`** | `-0.01125` | `0.01351` | `-0.02755` | `+0.01226` |
| `NoModel_TrainMean` | **`-0.01234`** | `-0.01405` | `0.00580` | `-0.01815` | `-0.00501` |

- **Within-K562 CellGemma Rank Test (`K562_Top64` minus `K562_Bottom64`):** mean `ΔR² = +0.02973` (median `+0.03668`, SD `0.04805`, wins `4/6`, exact paired Wilcoxon `p = 0.21875`). **Reverse ablation FIRST (`02-1`, `K562_Top64_plus_Demo − Demographics_Only`):** mean `ΔR² = +0.27017` (median `+0.32647`, SD `0.15074`, wins `5/6`, exact Wilcoxon `p = 0.06250`). **Forward ablation (`K562_Top64_plus_Demo − K562_Top64`):** mean `ΔR² = +0.00736` (median `+0.00165`, SD `0.01588`, wins `3/6`, exact Wilcoxon `p = 0.56250`).

| Myeloid Target (`K562_Top64`) | `K562_Top64` `R²` | Matched Null Mean (`±SD`) | `ΔR²` vs Matched Null | `K562_Bottom64` `R²` | `Demo_Only` `R²` | Matched-Null Upper `p` (`q_6`) |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `log1p_WBC` | `+0.33575` | `+0.34805 ± 0.06045` | `-0.01230` | `+0.34465` | `-0.01573` | p = 0.57214 (115/201) (`q_6=0.89055`) |
| `PB_BLAST_PERCENTAGE` | `+0.34380` | `+0.36561 ± 0.04790` | `-0.02181` | `+0.26281` | `-0.01740` | p = 0.69652 (140/201) (`q_6=0.89055`) |
| `BM_BLAST_PERCENTAGE` | `+0.39520` | `+0.44829 ± 0.05472` | `-0.05308` | `+0.32068` | `-0.00668` | p = 0.81592 (164/201) (`q_6=0.89055`) |
| `FLT3_mut` | `+0.19248` | `+0.20546 ± 0.04535` | `-0.01298` | `+0.14495` | `-0.02755` | p = 0.65174 (131/201) (`q_6=0.89055`) |
| `NPM1_mut` | `+0.27681` | `+0.32677 ± 0.06733` | `-0.04996` | `+0.25099` | `-0.00676` | p = 0.80100 (161/201) (`q_6=0.89055`) |
| `DNMT3A_mut` | `-0.02906` | `+0.00477 ± 0.03203` | `-0.03382` | `+0.01252` | `+0.01226` | p = 0.89055 (179/201) (`q_6=0.89055`) |

### 4. Live Provenance (`15-3`, `26-3`) & Verification Checks (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **Live BeatAML (`aml_ohsu_2018`) Provenance (`User-Agent: Python-urllib/3.11`, `seed = 20261207`):** `0` prior mentions across `563` `origin/main` `ext_d*` files (and is unique to this package in this round per `05-4`). `samples`: `672/672` (`truncated = False`, `562` unique patients). Clinical fetches: `clinicalDataType=PATIENT` returned `11662` rows across `2` page(s); `clinicalDataType=SAMPLE` returned `37500` rows across `4` page(s). Molecular profiles: `aml_ohsu_2018_mrna_seq_cpm` (`451` RNA-seq samples) and `aml_ohsu_2018_mutations` (`622` sequenced samples), intersecting to `373` unique 1:1 patients and **`225` complete 1:1 patients** across all `6` myeloid targets + age/sex (`0` patient overlap across `5` CV folds). `240/244` merged K562 knockdown genes and `948` non-K562 protein-coding background genes are 100% complete with non-zero variance in `aml_ohsu_2018_mrna_seq_cpm`.

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | Part A disjointness & exact LL-15 nct MDE_80: Confirm_180 (180) and Cell0_64 (64) share 0 genes (overlap=0, pooled=244); 9/9 MDE_80 strictly in [0.5/k, 5.5/k] with power=0.80 (all_ll15_ok=True) | `PASS` |
| `F2` | Falsifiable (`counted`) | Part B freshness & completeness: 0 prior aml_ohsu_2018 mentions on origin/main (observed=0), untruncated samples=672, bg_genes=948 >= 800 | `PASS` |
| `F3` | Falsifiable (`counted`) | Patient-level 5-fold CV disjointness: 0 patient overlap across train/test folds (observed=0) | `PASS` |
| `F4` | Falsifiable (`counted`) | Real +1000-sigma test-fold X_te & Y_te perturbation sentinel: max_train_param_diff == 0.0 (observed=0.00e+00, pred_shift=37989.1423) | `PASS` |
| `F5` | Falsifiable (`counted`) | Exact sklearn.linear_model.RidgeCV parity on fold 0: max|pred_diff| < 1e-12 (observed=2.06e-13, alpha_diff=0.00e+00) | `PASS` |
| `F6` | Falsifiable (`counted`) | PSV schema & uniqueness: 0 duplicate keys (observed=0), lowercase is_control, 2800 control rows covering B=200 draws x 2 universes | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent disk PSV-to-JSON recomputation parity: max|delta| < 1e-8 and 0 rank mismatches (observed=4.56e-09, rank_mismatches=0) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero library warnings captured (observed=0) and matched-null expression/SD calibration within 0.25 log2-CPM across both universes | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Paired contrast mean linearity mean(M - C) == mean(M) - mean(C) | `PASS` |
| `S2` | SymPy (`counted_in_falsifiable_tally=False`) | R^2 exact invariance under positive affine target rescaling | `PASS` |
| `S3` | SymPy (`counted_in_falsifiable_tally=False`) | Ridge spectral shrinkage identity 1 - s^2/(s^2+a) == a/(s^2+a) | `PASS` |
| `S4` | SymPy (`counted_in_falsifiable_tally=False`) | Exact two-sided Wilcoxon floor at N=6 equals 2/2^6 = 1/32 < 0.05 | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical permutation p-value bounds 1/(B+1) <= (hits+1)/(B+1) <= 1 | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR monotonicity: adjusted q >= raw p for all 1 <= r <= m | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Disjoint union cardinality 180 + 64 - 0 == 244 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | Paired MDE_80 strictly decreases as sample size n increases | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Test-fold perturbation leakage sentinel (`F4`, `+1000-sigma` on BOTH `X_te` and `Y_te`): `max_train_param_diff = 0.00e+00`, `max_test_pred_shift = 37989.1423`. `sklearn.linear_model.RidgeCV` parity (`F5`): `max |pred_diff| = 2.06e-13`, `max |alpha_diff| = 0.00e+00`. Independent disk PSV-to-JSON recomputation (`F7`): `max |delta| = 4.56e-09`, `rank_mismatches = 0`. Embedded script SHA-256: `41c33aba10e0d84b92c4f1d5c25119f93326d43f71cf1dbcce30788d0b6ad614`.

## Opposite findings

1. **CellGemma Trails the No-Model Leave-One-Out Observed Mean Across All Three K562 Scopes (`11-2`):** Although `CellGemma (3 decodes)` beats `mean_shift` (`+0.01027`, Wilcoxon `p = 9.213e-10`), pooling the two disjoint merged `#142` K562 runs (`N = 244`) places `CellGemma − LOO Observed Mean` strictly below zero (`-0.00549`, `95% CI [-0.00949, -0.00148]`, wins `90/244`, Wilcoxon `p = 1.068e-03`). Thus, on bulk K562 knockdown deltas, CellGemma's 3-decode recall trails the constant screen-mean baseline.
2. **What the BeatAML Matching-Tissue Test Does and Does Not Establish (`10-1`, `10-2`):** Across BeatAML's `6` myeloid targets (`n = 225` complete 1:1 patients), `K562_Top32` vs matched null gives `mean ΔR² = +0.00728` (`Wilcoxon p = 1.00000`, `p = 0.40796 (82/201)`, `q_2 = 0.81592`) and `K562_Top64` gives `mean ΔR² = -0.03066` (`Wilcoxon p = 0.03125`, `p = 0.85572 (172/201)`, `q_2 = 0.85572`). Furthermore, comparing CellGemma's top-ranked vs bottom-ranked K562 knockdown genes yields `mean ΔR² = +0.05723` (`Wilcoxon p = 0.43750`, wins `3/6`) at `k = 32` and `+0.02973` (`Wilcoxon p = 0.21875`, wins `4/6`) at `k = 64`. Even if an essential K562 gene set carries predictive expression signal for AML phenotypes, the matched-expression/variance null cannot distinguish CellGemma-specific perturbation biology from generic myeloid-proliferation or essential-gene co-expression, and this test uses bulk BeatAML RNA expression of the knockdown target genes rather than new CellGemma GPU inference on BeatAML single cells.
3. **Cohort Completeness & Discrete Test Floors (`07-4`):** Requiring 100% simultaneous completeness across RNA-seq, exome sequencing, `WBC`, `PB_BLAST_PERCENTAGE`, `BM_BLAST_PERCENTAGE`, age, and sex retains `225` of `562` BeatAML patients (`373` with RNA+exome). With `N = 6` myeloid targets, the exact two-sided Wilcoxon floor is `2/2^6 = 0.03125` (informative below `0.05` only if all `6/6` targets agree in sign), whereas any stratum with `N <= 5` targets has floor `>= 0.0625` and cannot reach `0.05`.

## Exploratory

- **Scope & Research-Only Notice:** `D186` is a `not human-checked`, strictly exploratory computational audit combining merged `#142` K562 CellGemma runs from `origin/main @ 9518dbd` (`N = 244` unique knockdowns) with a fresh matching-tissue BeatAML (`aml_ohsu_2018`, `n = 225` unique patients) 5-fold CV benchmark against `B = 200` expression- and variance-matched non-K562 random gene sets. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `91.25s`.

## Corrections after review

Round REV-2026-12-07-12 recomputed from the merged result files on main: CellGemma minus the leave-one-out observed mean is -0.00468 (180 knockdowns, 68 wins), -0.00776 (64, 22 wins), pooled 244: -0.00549, SD 0.03212, 90 wins, Wilcoxon p = 1.07e-03; minus the mean shift pooled +0.01027, 158 wins, p = 9.2e-10 (all match). Part B nulls from the PSV: Top32 null mean 0.2238 (SD 0.03258), Top64 0.28316 (SD 0.0261). Cohort size at cBioPortal: aml_ohsu_2018 has 672 samples; the 225 patients are the writer's complete-data subset (not recomputed). Reading: the K562 panels do no better than expression-matched random gene sets in AML (Top32 p = 0.408, Top64 trails, 0/6 wins), and the model stays below the leave-one-out mean in every stratum. The Wilcoxon p = 0.03125 for Top64 is in the wrong direction (the panel is worse).
