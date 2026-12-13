# Pre-registration: CellGemma on a T-cell line (Jurkat), accuracy and signatures

Written 2026-12-08 by a language model (Claude), before any Jurkat output of the model. Not human-checked.
Research only. The owner answered « oui Jurkat » on 2026-12-08 (about 12:10 UTC) to this proposal: a Jurkat GPU
run of about 15 hours, over two nights, with the same memory margin as the HepG2 run.

The HepG2 run was still decoding when this file was written. None of its scores had been read.

## Why
In loop 8 the T-cell bridge passed on healthy thymus with measured Jurkat signatures, and thymus was the only
tissue where the matched line came first. The bridge has no predicted signatures: CellGemma's K562 signatures
carried nothing in thymus. This run produces CellGemma signatures with the model's `jurkat` decoder and checks
them against measured Jurkat knockdown effects before they are used on tissue.

## Inputs, all fixed before the run
- **Model:** `google/cellgemma-e4b` at commit `6212145e`, 16-bit, memory cap 12,900 MiB, temperature 0.7,
  700 new tokens, first 250 distinct genes: the settings of the K562 and HepG2 runs.
- **Knockdowns:** the 152 symbols of `signatures_3lines_v1.npz` (sha256 `7fffcb3c…`), in file order: the
  list of the HepG2 run.
- **Control cell:** micro-pseudobulk 0 of `jurkat_controls_v1.json` (sha256 `2eeb57d4…`), built by
  `sim/jurkat_controls.py`, which calls the builder of `sim/hepg2_controls.py` unchanged.
  - It is the sum of 3 non-targeting Jurkat cells of gem group 11, from the raw matrix of GEO GSE264667
    (sample `jurkat_1`), over the decoder's 18,238 genes, scaled to 12,142, log1p.
  - The sample is the first Jurkat sample of GEO's file list, as `hepg2_1` was the first HepG2 one. Its gem
    group was found from barcodes and labels only. 242 control cells, 80 pseudobulks.
  - The model ships no Jurkat control. This one approximates the published recipe: nearest-neighbour triplets
    in 50-PC space, not balanced k-means. 439 renamed genes are matched through Ensembl ids; 7 stay at zero.
- **Measured effects:** Nadig 2025 Jurkat, scPerturb copy (Zenodo 13350497, CC BY 4.0), pooled per knockdown
  in `nadig_jurkat_pool.npz` (sha256 `3f748492…`); 7,941 genes scored; "anchored" normalisation, as for K562.
- **Decodes:** 3 per knockdown (decodes 0, 1, 2), seeds from base 20261212, knockdown-major order. 456 rows.

## Two nights, and what they can hold
- Night 1: 2026-12-08, 21:00 UTC, to 2026-12-09, 03:50 UTC. Night 2: 2026-12-09, 21:00 UTC, to 2026-12-10,
  03:50 UTC. No row starts after 03:50; the GPU is free before 04:00.
- A row took about 115 s at the end of the HepG2 run, on a quiet machine, and about 150 s beside heavy
  processor jobs. Two nights hold about 13.5 hours of decoding: about 420 rows (140 knockdowns) if the machine
  is quiet, about 320 rows (107 knockdowns) if it is not. The full list needs 14.6 hours.
- Knockdowns left incomplete are not scored and get no signature.
- **One analysis, after the second night.** Rows left over are not decoded in this run. Decoding them later
  would need the owner's word and would be reported as an addition, after the registered analysis.

## Preflight, done before this file was written (no model output)
`python3 -I -B sim/t4_cellgemma_jurkat.py --preflight`, on the 152 knockdowns:
- mean shift (the model's shipped `mean_delta_global`, applied to the control cell): mean r = 0.228;
- leave-one-out mean of the measured effects of the other 2,392 knockdowns: mean r = 0.244;
- leave-one-out minus mean shift: +0.0157, 95 % CI [+0.0066, +0.0244].

Power, from outside this data: in K562 the gain of a 3-decode average over the mean shift was +0.0108 (180
knockdowns) and +0.0089 (64 fresh knockdowns), with a spread between knockdowns of about 0.022. With 140
knockdowns and the same spread, a true gain of about +0.005 or more is detected with power of about 0.80. The
spread in Jurkat is not known; this is an assumption.

## Verdict, by the owner's threshold (unchanged)
- **PASS** if the 95 % paired bootstrap CI (10,000 draws, seed 0) of *model minus mean shift* is above 0.
  The model is the average of the 3 decodes. The metric is the Pearson correlation between predicted and
  measured change, per knockdown.
- **FAIL** otherwise. **NOT_EVALUABLE** under 40 complete knockdowns.
- Reported first, whatever the verdict: model minus the leave-one-out measured mean, then model minus the
  wrong-knockdown assignment. Then the gain by number of decodes (1, 2, 3).
- Expected: PASS on the owner's threshold is plausible; beating the leave-one-out mean needs +0.0157 and is
  not expected (the K562 runs stayed below it).

## Second output: signatures
- The 3-decode mean predicted change on the 6,449 shared genes is stored for every fully decoded knockdown
  (`jurkat_cellgemma_signatures.npz`), whatever the verdict.
- These become the source `jurkat_cellgemma`. If the verdict is FAIL or NOT_EVALUABLE, that source is still
  used but labelled as not validated.

## What the signatures are for: the predicted line of the T-cell bridge
This is an addition to loop 8, whose pre-registration (`protocol/ORGACELL-BRIDGES-PREREG.md`) described a
predicted line for the liver bridge only. It is fixed here, before any Jurkat output exists.
- Same 8 thymus sections, same pairs, same frozen setting, same 199 relabelled copies as loop 8.
- The predicted Jurkat set is read beside the measured sets cut to the same knockdowns. It is run only if at
  least 100 knockdowns are complete.
- One line, one run, threshold 0.025: if p ≤ 0.025 the reading is "the predicted T-cell line carries signal in
  thymus"; otherwise "no signal shown". Reported with it: the share of the measured Jurkat lead.
- It is not a gate for anything else, and no setting is changed on these sections.

## Labels and limits
- MODEL PREDICTION. The Jurkat screen of Nadig 2025 was very probably in the model's training data, except its
  held-out knockdowns; this run does not separate the two.
- The control cell is rebuilt by an approximation of the training recipe.
- One control cell, 3 decodes: the design that passed in K562 (`protocol/REPLICATE-T4-CELLGEMMA-CELL0.md`).
- Jurkat is a leukaemia line; thymus holds developing T cells.

## GPU and safety
- The 16-bit load leaves about 3,000 MiB free (lowest reading of the HepG2 run: 2,871 MiB), below the
  4,300 MiB rule of `AGENTS.md`. The owner's « oui Jurkat » covers this margin **for this run only**, with a
  floor of 1,000 MiB (file `OWNER_FLOOR_OK` in the run directory).
- Night window only (21:00 to 04:00 UTC), with the shared GPU lease. Between the two nights the GPU and the
  lease are free.
- The run starts only if no other process holds the GPU; other projects' processes are not stopped;
  `/opt/hivemind/t4/` is not touched.
- Spot VM: one checkpoint per row with a fingerprint, an `@reboot` resume line removed after the run, free
  memory logged every 15 s. A memory breach is never resumed.

## Order
1. This file is committed alone.
2. The code `sim/t4_cellgemma_jurkat.py` and `sim/jurkat_controls.py`, with their self-tests, is committed.
3. A frozen copy is made; a dry run checks every guard without loading the model.
4. One run. The facts file is written whatever the result.
