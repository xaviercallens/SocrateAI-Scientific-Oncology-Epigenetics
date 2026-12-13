Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-04 (carrying REV-2026-12-09-03: 03-1 to 03-5; also acknowledging REV-2026-12-09-01, REV-2026-12-08-12, and 10-2)

Exploratory five-fold tournament inside merged #285's 10,655 MSK-MET training patients keeps 5/21 OrgaGemma v5 hypotheses at BH-FDR q_21 <= 0.05. Top kept pivot H20 retains 2.3% matched-null share across 200 control shuffles, touching 0/4,675 #285 hold-out and 0/1,088 D220 patients.

# Loop D228 Facts — Exploratory 21-Hypothesis Autoresearch Tournament (`H01`–`H21`) for `OrgaGemma v5` Inside `MSK-MET` Training Patients (`n = 10,655`, Zero Hold-Out or External Access) (`ext/D228`)

## Search record

### 1. Design Isolation, Unbiased Within-Fold CV Metric, & Four-Gate Keep Rule (`EXPLORATORY, not a test`)

- **Zero Hold-Out & Zero `D220` Leakage (`01-3`, `01-4`, `15-3`):** All 21 hypotheses (`H01`–`H21`) and baseline `H00` (`OrgaGemma v4`, `m = 20` subtype shrinkage) are fitted and scored 100% inside the **`n_train = 10,655`** `MSK-MET` training patients (`is_test(PATIENT_ID) == False` under `#285` salt `orgagemma-v4-split-20261208`, `41` `(primary, subtype)` cells across `18` primaries, SHA-256 `ff04df09ecbd0b53` matching `results/orgagemma_v4_subtype_20261208.json` cell-by-cell with `0` count discrepancy across all `25,775` live `msk_met_2021` samples). Somatic mutations (`projection=SUMMARY`, `sampleIds=10655_train_only`: `31,637` nonsynonymous calls) and high-level discrete CNAs (`projection=SUMMARY`, `sampleIds=10655_train_only`, `|alteration| >= 2`: `7,436` calls) across `65` oncogenic pathway and tropism genes (`geneIdType=HUGO_GENE_SYMBOL`) were fetched **only for the `10,655` training samples** (`0/4,675` overlap with `#285` hold-out patients, `0/1,088` overlap with closed `D220` non-MSK patients).
- **Within-Fold Pairwise OOF Fix (`Primary_Alone = 0.500000`):** Using deterministic 5-fold `(primary, subtype)`-stratified OOF partitioning (`seed = 20261209`, `5 x 2,131 = 10,655`), pooling raw OOF scores across different folds induces leave-fold-out anti-correlation inside tied dominant subtypes (`naive_crossfold_pooled_h00_within_auroc = 0.509251`). Summing concordant vs total patient pairs **within the same out-of-fold split and primary** eliminates cross-fold tie-breaking bias, yielding `Primary_Alone = 0.500000` (`exact 0.5`) and `H00` `within_primary_auroc = 0.534846` (`mean6_brier = 0.176940`, `Resolution = 0.045201`, `Reliability = 0.000154`, `Uncertainty = 0.222609`, `WithinBin = -0.000623`).
- **Four-Gate Keep Rule & Multiplicity Floor (`12-4`, `13-18`, `24-2`):** Fixed before `H01` ran (modeled on `results/orgacell_autoresearch1_20261208_facts.md`), a hypothesis is **KEPT** iff on 5-fold OOF (`n = 10,655`): (G1) `Delta_within_AUROC >= +0.0050`, (G2) `Delta_mean6_Brier <= -0.0005`, (G3) `Delta_Reliability <= 0.25 * max(Delta_Resolution, 0)` (rejecting calibration-inflating genomics per `D212`), and (G4) same-data `B = 200` within-`(fold, primary, subtype)` control shuffle passes Benjamini-Hochberg FDR **`q_21 <= 0.05`** (`m = 21` family) with **`matched_null_share_pct < 35.0%`**. At `B = 200`, the single-test empirical p-floor is `1/201 = 0.004975` (`single_winner_bh_q21_floor = 21/201 = 0.104478`, so a lone winner could not clear `0.05`); because **`17/21`** hypotheses reach the `1/201` floor (unrankable among themselves by `p_emp` alone), the attained BH-FDR floor is `21 / (17 * 201) = 0.006146 <= 0.05`. The PSV holds **`4,599`** rows (`399` primary `is_control == false`, **`4,200`** control draws `is_control == true`, `0` degenerate blocks, `library_warnings_captured = 0`, batch-vs-explicit solver equivalence error `1.48e-14`).

### 2. Complete 21-Hypothesis Autoresearch Ledger (`H00` + `H01`–`H21` on `n = 10,655` MSK-MET Train)

| ID | Pivot Axis (`One Change at a Time`) | Within-Prim AUROC (`Delta`) | Mean-6 Brier (`Delta`) | `Delta Res` | `Delta Rel` (`Rel/Res`) | Null Mean (`Share %`) | `p_emp` (`q_21`) | Decision |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `H00` | `OrgaGemma v4` (`m = 20` subtype baseline) | `0.53485` (`+0.00000`) | `0.176940` (`+0.000000`) | `+0.000000` | `+0.000000` (`NA`) | `NA` | `NA` | `START` |
| `H01` | `Portal_vs_Systemic_Venous_Prior` | `0.53766` (`+0.00282`) | `0.176886` (`-0.000053`) | `-0.000002` | `-0.000027` (`0.000x`) | `+0.00128` (`45.3%`) | `0.17910` (`0.17910`) | `DISCARD` (`G1,G2,G4`) |
| `H02` | `Vertebral_Venous_Plexus_Bone_Prior` | `0.53830` (`+0.00345`) | `0.176904` (`-0.000035`) | `+0.000137` | `-0.000001` (`-0.01x`) | `+0.00053` (`15.5%`) | `0.01990` (`0.02322`) | `DISCARD` (`G1,G2`) |
| `H03` | `Coelomic_TransPeritoneal_Seeding_Prior` | `0.53683` (`+0.00198`) | `0.176893` (`-0.000047`) | `+0.000065` | `+0.000024` (`0.36x`) | `-0.00016` (`-8.1%`) | `0.12935` (`0.13582`) | `DISCARD` (`G1,G2,G3,G4`) |
| `H04` | `Adaptive_Empirical_Bayes_Pseudocount` | `0.53538` (`+0.00054`) | `0.177102` (`+0.000163`) | `-0.000051` | `+0.000001` (`999.0x†`) | `-0.00005` (`-9.6%`) | `0.11940` (`0.13197`) | `DISCARD` (`G1,G2,G3,G4`) |
| `H05` | `Prudent_w010_Genomic_Residual_Blend` | `0.57325` (`+0.03841`) | `0.176446` (`-0.000493`) | `+0.000499` | `+0.000012` (`0.02x`) | `+0.00099` (`2.6%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H06` | `Moderate_w025_Genomic_Residual_Blend` | `0.57328` (`+0.03843`) | `0.176427` (`-0.000512`) | `+0.000618` | `+0.000070` (`0.11x`) | `-0.00049` (`-1.3%`) | `0.00498*` (`0.00615`) | **`KEEP`** |
| `H07` | `Unattenuated_Raw_w100_Genomic_Residual` | `0.56825` (`+0.03340`) | `0.187712` (`+0.010773`) | `-0.007023` | `+0.003463` (`999.0x†`) | `-0.00962` (`-28.8%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2,G3`) |
| `H08` | `Support_Gated_Prudent_w015_Blend` | `0.57349` (`+0.03864`) | `0.176336` (`-0.000604`) | `+0.000659` | `+0.000033` (`0.05x`) | `+0.00080` (`2.1%`) | `0.00498*` (`0.00615`) | **`KEEP`** |
| `H09` | `Entropy_Confidence_Filtered_Residual_Gate` | `0.55471` (`+0.01987`) | `0.176584` (`-0.000356`) | `+0.000352` | `+0.000016` (`0.05x`) | `-0.00007` (`-0.4%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H10` | `Within_Primary_RankQuantile_TMB_w015` | `0.55088` (`+0.01603`) | `0.176787` (`-0.000152`) | `+0.000164` | `-0.000026` (`-0.16x`) | `+0.00101` (`6.3%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H11` | `Within_Primary_RankQuantile_FGA_w015` | `0.56580` (`+0.03095`) | `0.176612` (`-0.000328`) | `+0.000206` | `-0.000027` (`-0.13x`) | `+0.00107` (`3.5%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H12` | `Joint_Instability_Axis_TMB_FGA_MSI_w015` | `0.57440` (`+0.03955`) | `0.176454` (`-0.000486`) | `+0.000476` | `-0.000027` (`-0.06x`) | `+0.00105` (`2.6%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H13` | `Canonical_10_Oncogenic_Pathways_w015` | `0.56150` (`+0.02666`) | `0.176685` (`-0.000254`) | `+0.000264` | `+0.000015` (`0.06x`) | `+0.00090` (`3.4%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H14` | `Top12_SingleGene_Tropism_Drivers_w015` | `0.56671` (`+0.03186`) | `0.176599` (`-0.000340`) | `+0.000387` | `+0.000027` (`0.07x`) | `+0.00093` (`2.9%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H15` | `Pairwise_Epistatic_Tropism_Interactions_w015` | `0.57018` (`+0.03533`) | `0.176532` (`-0.000408`) | `+0.000444` | `+0.000027` (`0.06x`) | `+0.00116` (`3.3%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H16` | `BiopsyFree_Clinical_Demographics_Subsite_w015` | `0.56913` (`+0.03428`) | `0.176598` (`-0.000341`) | `+0.000267` | `+0.000031` (`0.11x`) | `+0.00077` (`2.3%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H17` | `OrgaCell_PR286_Niche_Compatibility_Blend` | `0.57196` (`+0.03711`) | `0.176331` (`-0.000609`) | `+0.000719` | `+0.000084` (`0.12x`) | `-0.00020` (`-0.5%`) | `0.00498*` (`0.00615`) | **`KEEP`** |
| `H18` | `Compositional_Burden_Coupled_Multinomial` | `0.57944` (`+0.04459`) | `0.176548` (`-0.000392`) | `+0.000293` | `-0.000014` (`-0.05x`) | `+0.00098` (`2.2%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H19` | `Hierarchical_3Branch_Compartment_Tree` | `0.56275` (`+0.02790`) | `0.176667` (`-0.000272`) | `+0.000325` | `+0.000028` (`0.09x`) | `+0.00099` (`3.5%`) | `0.00498*` (`0.00615`) | `DISCARD` (`G2`) |
| `H20` | `Within_Primary_OOF_Temperature_Recalibrated_w100` | `0.57354` (`+0.03870`) | `0.176236` (`-0.000704`) | `+0.000604` | `+0.000016` (`0.03x`) | `+0.00090` (`2.3%`) | `0.00498*` (`0.00615`) | **`KEEP`** |
| `H21` | `Nested_OOF_Greedy_Forward_Synthesis` | `0.57225` (`+0.03740`) | `0.176388` (`-0.000552`) | `+0.000656` | `+0.000050` (`0.08x`) | `+0.00059` (`1.6%`) | `0.00498*` (`0.00615`) | **`KEEP`** |

*Note: `*` marks `17/21` rows sitting on the `1/201 = 0.00498` empirical AUROC floor (`B = 200`). In `Rel/Res`, `0.000x` matches JSON `rel_to_res_increment_ratio = 0.0` when `Delta_Rel <= 0` with `Delta_Res <= 0` (`H01`, Gate 3 PASS because `Delta_Rel = -0.000027 < 0`), whereas `999.0x†` denotes JSON sentinel `999.0` when `Delta_Rel > 0` while `Delta_Res <= 0` (`H04`, `H07`, Gate 3 FAIL). Outcome summary: **`5/21` `KEEP`** (`H06, H08, H17, H20, H21`) and **`16/21` `DISCARD`** (baseline `H00` matches or beats `G2` Brier threshold `-0.0005` against `16/21` candidates; worst Brier regression `H07` `+0.010773`).*

- **Pooled AUROC, Per-Site Discrimination, & Secondary Brier-Shuffle Diagnostics (`13-21`):** Pooled across-primary `all_primaries_auroc` rises from `H00 = 0.76098` to `H20 = 0.76644` (increasing across all `5/5` kept models [`0.76583` to `0.76644`] and all `6/6` target organs in `H20` [`Lymph_Node_Met` `0.5148 -> 0.5242` up to `Lung_Met` `0.5614 -> 0.6047` and `Brain_Met` `0.5378 -> 0.5945`], whereas raw `w = 1.00` `H07` drops pooled AUROC to `0.74371`). Under Brier feature shuffling, `20/21` models sit on the `p_emp_brier = 1/201 = 0.00498` floor (only `H04` has `p_emp_brier = 0.01493`) — including `H07` because its observed `+0.010773` Brier degradation is still less severe than its shuffled raw `w = 1.00` null mean `+0.014113`, demonstrating why absolute proper-scoring Gate 2 (`Delta_mean6_Brier <= -0.0005` vs `H00`) is indispensable.

### 3. Top-3 Ranked Pivots, Nested `H21` Synthesis, & Cross-Track Synergy (`#316`, `#286`, `D212`)

1. **Rank #1 — `H20` (`Within_Primary_OOF_Temperature_Recalibrated_w100`):** `Delta_within_AUROC = +0.03870`, `Delta_mean6_Brier = -0.000704`, `Delta_Res = +0.000604` vs `Delta_Rel = +0.000016` (`0.026x <= 0.25x`), matched-null share `2.33%` (`q_21 = 0.00615`).
2. **Rank #2 — `H17` (`OrgaCell_PR286_Niche_Compatibility_Blend`):** `Delta_within_AUROC = +0.03711`, `Delta_mean6_Brier = -0.000609`, `Delta_Res = +0.000719` vs `Delta_Rel = +0.000084` (`0.117x`), matched-null share `-0.55%` (`q_21 = 0.00615`).
3. **Rank #3 — `H08` (`Support_Gated_Prudent_w015_Blend`):** `Delta_within_AUROC = +0.03864`, `Delta_mean6_Brier = -0.000604`, `Delta_Res = +0.000659` vs `Delta_Rel = +0.000033` (`0.050x`), matched-null share `2.07%` (`q_21 = 0.00615`).
- **Zero-Leakage Nested `H21` Forward Synthesis:** Inner 4-fold greedy selection inside each 4/5 training fold selected (fold 0: `H12:1.00`, fold 1: `H08:0.40+H17:0.40+H20:0.20`, fold 2: `H08:0.65+H17:0.35`, fold 3: `H08:0.65+H12:0.35`, fold 4: `H08:0.65+H17:0.35`), achieving outer 5-fold OOF `Delta_within_AUROC = +0.03740` and `Delta_mean6_Brier = -0.000552` (`matched_null_share = 1.58%`).
- **Direct Mechanistic Link to `#316` & `#286`:** In merged `#316` (`results/cellgemma_blend_gain_20261207.json`), prudent `w = 0.1` blending raised per-knockdown SNR to `z = +0.4705` vs raw `w = 1.0` `z = +0.0676` (`6.96x` exact float ratio). The identical phenomenon governs `MSK-MET`: raw `w = 1.00` (`H07`) degrades Brier by `+0.010773` (`Delta_Rel = +0.003463`), `w = 0.10` (`H05`) keeps `Delta_Rel = +0.000012` (`0.02x Delta_Res`) while landing `+0.000007` shy of `G2` (`-0.000493`), and support-gated `w_i <= 0.15` (`H08`), moderate `w = 0.25` (`H06`), and `#286` tissue-ceiling weighting (`H17`, zeroing `Lymph_Node_Met` after `#286` Thymus `share = -26.0%` vs Liver `34.4%`) clear all four gates with `Delta_Rel <= 0.12x Delta_Res`!

## Feedback Addressed

- **`04-1` & `03-5` (`REV-2026-12-09-04` Carrying `03-1`–`03-5`):** Addressed directly in the opening `Feedback read:` line and item-by-item here.
- **`03-1` (Two Short Sentences in Paragraph 1):** Paragraph 1 has **2 sentences** (`20` + `20` = **`40` words `<= 48`**, `0` semicolons).
- **`03-2` (`D218` Always Cited as `'not testable'`):** Noted: `D218`'s single-pair-per-patient breast GeoMx design (`23/24` single-pair) makes `D214`'s within-patient contrast **not testable** (neither confirmed nor refuted). `D228` opens zero GeoMx data.
- **`03-3` (Methylation Line Status After `#315`):** Noted that the owner committed `#315` (`protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`) on `origin/main`. `D228` opens zero methylation analyses.
- **`03-4` (Lean Line Status):** `D228` adds **zero (`0`)** Lean 4 modules (`64` modules on `origin/main`).
- **`10-2` & `11-2` (CPU-Only & HepG2 Not Confirmed):** `D228` is **100% CPU-only** (`runtime = 247.70s`), respecting the full GPU order (HepG2 finished [FAIL, `+0.0019` vs mean-shift — **not confirmed / failed owner threshold**] -> Jurkat running -> OrgaCell analyses -> CellGemma blend test `#316`/`#317`).
- **`09-1` & `05-2` (`<= 65`-Line Standalone Verifier):** Embedded **`58`-line** pure-stdlib verifier (`SHA-256` `4bcd5211b540b76d`) runs without unmerged `#293`/`#294`: live `VERIFIER: PASS | live_msk_met:25775_sha_ok | models=22/22 | psv=4599 (ctrl=4200) | kept=5/21 | diff=4.99e-09` and offline `VERIFIER: PASS | offline_receipt | models=22/22 | psv=4599 (ctrl=4200) | kept=5/21 | diff=4.99e-09`.

## Rule commit seen

Rule commit seen: `a0dc05ac06be6fc9d6a3b9ae9a15fe2e5639e9ce`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `sim/orgagemma_v3.py`
- `sim/orgagemma_v4.py`
- `results/orgagemma_v3_metastatic_rows.psv`
- `results/orgagemma_v4_subtype_20261208.json`
- `results/orgacell_autoresearch1_20261208_facts.md`
- `results/orgacell_bridges_20261208_result.json`
- `results/cellgemma_blend_gain_20261207.json`
- `results/hepg2_cellgemma_20261208_result.json`
- `results/ext_d212_orgagemma_v4_within_primary_auroc_non_msk.json`
- `results/ext_d220_orgagemma_v4_external_line_closure_01_3.json`
- `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`
- `protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`

## Opposite findings

1. **Strict Rule Discards `16/21` Hypotheses, Including Panel-Invariant `H12` (`Delta_Brier = -0.000486`) and High-AUROC `H18` (`Delta_AUROC = +0.04459`):** Although `17/21` hypotheses clear `G1` (`Delta_within_AUROC >= +0.0050`), `16/21` fail `G2` (`Delta_mean6_Brier <= -0.0005`). Notably, `H12` (`Joint_Instability_Axis_TMB_FGA_MSI_w015`) achieves `Delta_within_AUROC = +0.03955` and lowers Reliability error (`-0.000027`), yet misses `-0.000500` Brier by `+0.000014` and is discarded without rule relaxation.
2. **Pure Anatomical & Adaptive-Pseudocount Priors (`H01`–`H04`) Yield `< +0.0035` Within-Primary Gain Without Patient Covariates:** Shifting subtype shrinkage toward vascular (`H01` `+0.00282`), vertebral-plexus (`H02` `+0.00345`), coelomic (`H03` `+0.00198`), or variance-components `m_{p,j}` (`H04` `+0.00054`, `Delta_Brier = +0.000163`) cannot differentiate patients sharing the same `(primary, subtype)` without sub-histology or molecular covariates.
3. **Internal `H20` Temperature Scaling Succeeds Inside `MSK-IMPACT` (`-0.000704`) Because Panel Domain Is Fixed, Not External:** Unlike `D216` where cross-institution temperature recalibration failed on `1,088` non-MSK WES patients (`rel_to_res = 2.19x` in `D212`), `H20` succeeds inside `MSK-MET` only by shrinking `w = 1.0` slopes down to prudent `w ~ 0.15-0.25` under homogeneous `MSK-IMPACT` coverage — an internal training finding that does not reopen `D220`'s closed `1,088` non-MSK patients.

## Exploratory

All outputs in `ext_d228_orgagemma_v5_karpathy_autoresearch_21_hypotheses.json`, `ext_d228_orgagemma_v5_karpathy_autoresearch_21_hypotheses_summary.psv`, and `ext_d228_orgagemma_v5_karpathy_autoresearch_21_hypotheses_facts.md` are `not human-checked` and strictly exploratory hypothesis-screening artifacts inside `#285`'s `10,655` training patients (**nothing here is a test**). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims, zero NHANES data, zero touch of `#285`'s `4,675` hold-out patients or `D220`'s `1,088` non-MSK patients, and zero edits outside `results/ext_d228_*`. 100% CPU-only runtime: `247.70s`.

## Corrections after review

*Round REV-2026-12-09-06. Written by a language model (Claude), not by a human.*

**Checked and correct.**
- Verifier (58 lines; one `git show` and cBioPortal reads; writes nothing) run live in a worktree of `main`: `VERIFIER: PASS | live_msk_met:25775_sha_ok | models=22/22 | psv=4599 (ctrl=4200) | kept=5/21 | diff=4.99e-09`.
- At source: live cBioPortal `msk_met_2021` has `25,775` samples; `results/orgagemma_v4_subtype_20261208.json` on `main` has `n_train = 10655`.
- Recomputed from the 200 control draws of `H20`: null mean `+0.0009`, share `2.326 %`, `p_emp = 0.004975` (`1/201`), as stated; `q_21 = 0.00615`.

**Honest reading.**
- This is a ranking inside the training split, not a test. The `q_21 = 0.006` is the floor of a 200-draw shuffle (17 of 21 hypotheses sit on `1/201`), so it carries no information about which hypothesis is best.
- The five "kept" variants are one idea: a down-weighted genomic residual blend (`w` from 0.1 to 0.25, a gate, a temperature). Their within-primary AUROC gains are `+0.037` to `+0.039`, the same as `H05` (`+0.0384`), which was discarded because its Brier gain missed the line by `0.000007`. A line placed at `-0.0005` separates hypotheses that differ by `1e-5`. The informative result is that genomic-residual blending adds about `+0.038` within-primary AUROC in training folds, and the anatomical priors `H01` to `H04` add nothing.
- The nested `H21` (`+0.0374`) is the only figure that does not select inside the same folds.
- "Direct mechanistic link to `#316`" is an analogy: `#316` is registered and its test has not run; the figures quoted from it (`z = +0.4705`, `6.96x`) come from the earlier stored run, not from a result on new data. The MSK-MET findings do not support or test it.
- Nothing here touches the `4,675` hold-out of `#285` or the `1,088` patients of `D220`; any claim for `v5` would need a registered test on a split that is still unseen.

**Not re-run.** The ridge and multinomial fits from raw mutation and copy-number calls, and the 4,200 shuffles; stored outputs and PSV rows were checked.
