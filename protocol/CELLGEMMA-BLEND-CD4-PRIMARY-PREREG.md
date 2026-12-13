# Pre-registration: CellGemma as a prior blended with the observed mean, on primary human CD4+ T cell knockdowns

Written 2026-12-10 by a language model (Claude), before any data of this study was read for the test and before any model call. Not human-checked.
**Status: drafted for owner review, not registered, not run.** Registered when the owner merges the pull request. Nothing in the planned run has been seen: only the structure of one sample file (feature types, guide counts per cell) was read, to size the plan.

## Owner's words this rests on
- Direction: after the cross-package synthesis, « Va sur 2 et 3 » (the second idea was a test on data outside the training of the model); target chosen 2026-12-10: « lymphocytes T CD4+ primaires et après jeu de cellules souches » (stem cell set later, separate pre-registration).
- Defaults confirmed 2026-12-10: « Oui les valeurs me conviennent » to: condition **Rest**; guide assignment rule below; reference = all other cells in the same condition; size and weight as for the K562 blend (150 knockdowns, w = 0.1, threshold +0.0035).
- Earlier and unchanged: weight 0.1 and 150 knockdowns (`protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`); lenient start, small gains count (`owner-lenient-start`).

## Question
Does adding a small weight of CellGemma's predicted knockdown signature to the mean observed signature of a fixed bank of other knockdowns raise the Pearson correlation with the observed signature, **in primary human CD4+ T cells, a dataset that is not named among CellGemma's fine-tuning datasets**?
Earlier results this replicates (not a planning value for this test): K562 gain +0.0067 [+0.0039, +0.0095], Jurkat first run +0.0086 [+0.0056, +0.0118].

## Data (fixed now)
- **Source:** GEO `GSE314342` (Zhu et al., genome-scale CRISPRi Perturb-seq, primary human CD4+ T cells, 4 donors; deposited 2025-12-18). **Only the 94 lanes of the Rest condition** (`..._D?_Rest_sample_filtered_feature_bc_matrix.h5`, 54.6 GB, from `filelist.txt` of the series): donors D1 23, D2 23, D3 24, D4 24 lanes. Stimulated lanes are not used.
- **Cell assignment:** a cell is assigned to a target if its top guide has at least **3 UMI** and at least three times the UMI of its second guide. Target = guide name without the final `-1` or `-2`. Guides named `CTRL-*` are not targets. Other cells are unassigned.
- **Reference:** the pooled counts of **all assigned cells** of the 94 lanes. (The library has almost no non-targeting cells: 5 in the sample lane. The reference therefore contains the effect of all other knockdowns, each about 1/12,000 of it. A few strong global regulators could shift it; this is the same for every knockdown and is said as a limit.)
- **Pseudobulk per target:** the sum of raw counts of its assigned cells over the 94 lanes (donors pooled). Pseudobulk and reference are written as one bulk file in the layout the existing code reads (`X`, `target`, `nt` = the reference row, `n_cells`, `ad`, `genes`, `h5ad_sha256`); the 18,130 genes of the probe set are kept.
- **Eligible targets:** at least **100 assigned cells**, target gene present in the model's vocabulary, the target gene detected in the reference (at least 0.1 per 10,000 counts), and its own expression lower than in the reference by at least 30 % in the knockdown pseudobulk (a minimal efficacy filter on the targeted gene only; no other gene is used). Excluded: `KLF1`, `TAL1`, `GATA1`, `OR1A1` as in the K562 blend, and `CTRL`.
- **Order and split:** eligible targets ordered by `hash_order(pool, "cd4-blend-v1")`; the first **150** are the evaluation set; the next **180** are the **bank**. If fewer than 330 are eligible, the bank takes all that remain after the 150, and the run is **NOT EVALUABLE** if the bank has under 100 or the evaluation set under 100 complete knockdowns. No rule is relaxed.
- **Not read before the model run:** the content of the bulk file (observed signatures) is built by a script and **not opened** by me before the single analysis; only counts of eligible targets are looked at.

## Predictions (same settings as the K562 blend)
CellGemma 16-bit, temperature 0.7, 700 new tokens, first 250 distinct genes, lease, cap 12,900 MiB, floor 1,000 MiB, a breach stops the run with no resume. **One control pseudobulk (pseudobulk 0: a fixed random 1,000-cell subset of the reference cells, seed fixed in the script), decodes 0, 1, 2**, knockdown-major: **450 rows**. Model signature of a knockdown = the 3-decode mean predicted change. Seed base 20261215. New scripts: `sim/cd4_perturbseq_bulk.py` (lanes → bulk file) and `sim/t4_cellgemma_cd4.py` (plan, run, analyse; reuses the blend analysis), each with a self-test, **fixed by sha256 in `AMENDMENTS.md` before any model call**, with the sha256 of the bulk file.

## Analysis (one, after the last row)
- **Reference mean `ref`:** mean observed delta of the **180 bank knockdowns** (fixed before the run).
- **Blend:** `blend = 0.1 * model + 0.9 * ref`. **w = 0.1 only.**
- **Per-knockdown statistic:** `d_g = r(blend, observed_g) - r(ref, observed_g)`, Pearson r over the scored genes (the genes shared by the decoder and the file, as in `observed_deltas`, "anchored").
- **Verdict (one):** **PASS** if the mean of `d_g` over the evaluation knockdowns is at least **+0.0035** and the lower end of its 95 % bootstrap interval (10,000 draws over knockdowns, seed 0) is above 0. Otherwise FAIL. **NOT EVALUABLE** under 100 complete evaluation knockdowns.
- **Secondary, not corrected:** share of knockdowns with `d_g > 0`; r(model) alone minus r(ref); the other weights of the planning grid as descriptive; the K562 and Jurkat gains next to this one; per-donor-pool robustness is not available (donors are pooled).
- **Null reference:** the model signature of a randomly chosen other knockdown replaces `model` (B = 200, seed 0); reported as the share of the gain a prediction with no information about the knockdown already gives; matched-null share flag at 50 %. Not part of the verdict.

## Power
Preflight of the K562 blend (`sim/cellgemma_blend_preflight.py`): at n = 150 and SD of `d_g` 0.0155, power 0.81 for a true gain of +0.0036, false pass rate 0.026. **The SD in these data is unknown** (pseudobulks of about 700 cells are noisier than the K562 bulk with thousands of cells); if it is larger, the test is less powered than stated. The realised SD is reported with the result.

## Limits said in advance
- **Not unseen by the model, only unseen by us.** The deposit is dated 2025-12-18, before the model release; the model card names ten fine-tuning datasets, none of which is this one, and gives no data cutoff. A pass means the blend helps in a cell type of this kind, **not** that the model generalises to unseen perturbations, and it may still have seen these cells.
- The cell type differs from the cell lines of the earlier runs. A different result is not by itself a failure of the model: it may reflect noisier reference signatures.
- The reference includes all other knockdowns; no non-targeting reference is available. Donors are pooled; guide assignment errors dilute the signal.
- The efficacy filter selects knockdowns with a visible effect on their own gene, and so possibly stronger knockdowns than average.
- A pass would be one more positive replication of a small gain (K562, Jurkat, here), with a plausible training overlap in the first two; the interpretation of a pass stays "a prior that helps a little".

## Cost and timing
Download 54.6 GB of 94 files; bulk-file build on CPU; 450 decodes at about 125 s per row (about 16 hours) on the T4 VM after the context run ends (expected about 04:00 UTC 2026-12-11). The memory floor and the stop rows are set in the launcher as for the earlier runs.

## Next step
The stem cell set (separate pre-registration, after this one) is not part of this document.
