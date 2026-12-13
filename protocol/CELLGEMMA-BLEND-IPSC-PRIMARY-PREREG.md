# Pre-registration (DRAFT): CellGemma as a prior blended with the observed mean, on human iPSC knockdowns (targeted CRISPRi screen)

Written 2026-12-11 by a language model (Claude), before any expression value of this study was read and before any model call. Not human-checked.
**Status: drafted for owner review, not registered, not run.** Registered when the owner merges the pull request. Only metadata was read (cells and non-targeting cells per target), to size the plan.

## Owner's words this rests on
- « cible du test hors entraînement (lymphocytes T CD4+ primaires et après jeu de cellules souches » (2026-12-10): stem cell set after CD4+, separate pre-registration.
- 2026-12-11: « Oui maintenant » (write it now, as a draft); « un gain même faible est valide ... ne sois pas trop sévère, première étape ... la mise en place de la boucle complète est plus importante ».
- Unchanged: weight 0.1, threshold +0.0035, 95 % bootstrap lower end above 0, as in `CELLGEMMA-BLEND-PRIOR-PREREG.md` and `CELLGEMMA-BLEND-CD4-PRIMARY-PREREG.md`.

## Question
Does adding a weight 0.1 of CellGemma's predicted knockdown signature to the mean observed signature of a fixed bank of other knockdowns raise the Pearson correlation with the observed signature in **human iPSCs** (day 3 after infection)?
Earlier results (not planning values): K562 +0.0067, Jurkat first run +0.0086, Jurkat context run blend secondary +0.0084; CD4+ result to be added by amendment when known (this document does not depend on it).

## Data (fixed now)
- **Source:** Figshare `10.6084/m9.figshare.27989294` (Cell Genomics 6(2) 101076, published 2025-12-01; MIT licence): `TargetedScreen_RNA-UMI-Counts.csv.gz` (md5 `f0d613b1ea8147425501baddba034158`, verified), `TargetedScreen_Cell-Metadata.tsv.gz`. **Targeted screen only**: 444 targets, 1,161,864 cells, 34 lines pooled, all Day 3 (the genome-wide arms have a median 22 to 41 cells per target and are not used).
- **Cell assignment:** the authors' `Guide_Call` (`SYMBOL_GUIDESEQ`); `unassigned` cells are dropped; target = the part before the last `_`.
- **Reference:** the **mean counts per cell of all non-targeting cells** (8,241 cells, authors' `NonTarget_*` calls). Real controls exist in this screen.
- **Pseudobulk per target:** mean raw counts per cell over its assigned cells (lines pooled).
- **Control cell given to the model:** 80 control cells, each the sum of 3 non-targeting cells of one batch (batches in rotation, seed 20261216, chosen before any count is read), decoder genes, scaled to 12,142, log1p. **Pseudobulk 0 only.**
- **Decoder:** `vcc` (the model's hESC decoder), fixed now. If the decoder lacks more than 20 % of the shared genes the run stops and an amendment is needed before any model call.
- **Eligible targets:** at least 100 assigned cells; target in the knowledge graph; the target gene detected in the reference (at least 0.1 per 10,000) and its own expression at most 0.7 times the reference in the knockdown pseudobulk (own gene only). Excluded: `KLF1`, `TAL1`, `GATA1`, `OR1A1`, `NON-TARGETING`.
- **Order and split:** `hash_order(pool, "ipsc-blend-v1")`. **Evaluation set = min(150, floor(0.6 x eligible))**; the **bank** = the next min(180, remaining). **NOT EVALUABLE** if the evaluation set has under 100 or the bank under 100 complete knockdowns. No other rule is relaxed. (Up to 444 targets exist, so the full 150 + 180 is not guaranteed; this rule is fixed before the count of eligible targets is known.)
- **Not read before the model run:** the bulk file is built by script and not opened by me until the single analysis; only counts of eligible targets are looked at.

## Predictions
Same settings as the CD4+ run: 16-bit, temperature 0.7, 700 new tokens, first 250 distinct genes, lease, cap 12,900 MiB, floor 1,000 MiB, a breach stops the run with no resume; **pseudobulk 0 x decodes 0, 1, 2**: 3 rows per knockdown, at most 450 rows (about 125 s per row).

## Analysis (one, after the last row)
Identical to the CD4+ pre-registration: `blend = 0.1 * model + 0.9 * ref`, `ref` = mean observed delta of the bank; `d_g = r(blend, obs_g) - r(ref, obs_g)`; **PASS** if the mean `d_g` is at least +0.0035 and the lower end of the 95 % bootstrap interval (10,000 draws, seed 0) is above 0; otherwise FAIL; NOT EVALUABLE as above. Secondaries (descriptive, not corrected): share of `d_g > 0`, r(model) minus r(ref), other weights, matched null (B = 200, seed 0; flag at 50 %).
A small gain whose interval excludes zero is a valid step at this stage (owner, 2026-12-11); a registered FAIL stays recorded as FAIL.

## Power
Not computed for this dataset: the SD of `d_g` is unknown. K562 planning value (SD 0.0155, n = 150) gave power 0.81 for +0.0036. The realised SD is reported with the result.

## Limits said in advance
- **Not unseen by the model, only unseen by us.** Deposit 2025-10 (article 2025-12-01), before the model release; the model card gives no data cutoff. The model's decoders include `vcc` (an hESC set), so a related cell type may have been seen.
- Day 3 only; 34 lines pooled, so line-level variation is averaged out. The targeted library (444 genes) was chosen by the authors for strong trans effects, so knockdowns here may be stronger than typical.
- Guide calls are the authors'; their assignment errors are not re-checked.
- Builder cost: the RNA file is a dense CSV read once, about 0.4 s per gene row (36,518 rows, estimated 4 to 6 h on CPU).

## Steps after merge
1. Run `sim/ipsc_perturbseq_bulk.py --build` (self-test 8/8, sha256 recorded in AMENDMENTS); 2. derive and self-test the run script from `sim/t4_cellgemma_cd4.py` (sha256 in AMENDMENTS, with the bulk and controls shas and the `--plan` output); 3. one GPU run; 4. one analysis; 5. results PR.
**Storage:** data and results are to be kept in a store the owner names (not yet identified); until then they stay on the local disk and, for the run, the private checkpoint bucket.
