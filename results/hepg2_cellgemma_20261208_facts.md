# CellGemma on HepG2 knockdowns (Nadig 2025): FAIL by the owner's threshold; below the leave-one-out mean, as expected

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only, no clinical use.
MODEL PREDICTION against measured HepG2 knockdown effects; the HepG2 screen was very probably in the model's training
data; the control cell is rebuilt from raw counts (approximation).

- Rules: `protocol/HEPG2-T4-CELLGEMMA-SIGNATURES.md` (sha256 `0430c518…`), run code `sim/t4_cellgemma_hepg2.py`
  (sha256 `742c70b6…`), both merged with PR #286.
- Run: `cellgemma_runs/hepg2_0617e66` on the T4 VM, 2026-12-07 19:56 UTC to 2026-12-08 18:21 UTC, 456 rows (152
  knockdowns, 3 decodes each on control cell 0), `bfloat16`, temperature 0.7, 700 new tokens, seed base 20261210.
  It was interrupted by two Spot preemptions (12:30 and 12:42 UTC) and resumed from its per-row checkpoints (393 rows on
  disk; the rows are skipped by fingerprint, same frozen code, model, seeds and prompts). No memory-floor breach.
- Result: `results/hepg2_cellgemma_20261208_result.json` (sha256 of the signatures file `07196566…`, 152 knockdowns,
  6,449 genes); run log `results/hepg2_cellgemma_20261208_log.txt`. Analysis run once, by the launcher, 18:23 UTC.

## Verdict (pre-registered): FAIL
PASS needed the 95 % paired bootstrap interval (10,000 draws, seed 0) of *model minus mean shift* above 0.
**Model minus mean shift: +0.0019, interval [−0.0011, +0.0050]**; share of knockdowns above 0: 41 %. The interval
contains 0: FAIL. 152 of 152 knockdowns are complete (above the 40 needed).

Reported first, as the rules ask:
- Model minus the leave-one-out measured mean: **−0.0128, [−0.0178, −0.0078]**; 33 % of knockdowns above 0. Mean Pearson
  r: model 0.3318, mean shift 0.3299, leave-one-out mean 0.3446. The rules expected this (the K562 runs stayed below it
  too: −0.0078 on 64 knockdowns, −0.0055 pooled over 244).
- Model minus the wrong-knockdown assignment: +0.0148, [+0.0113, +0.0184]; 70 % above 0. The model's own knockdown
  carries some information beyond another knockdown's prediction.
- Gain by number of decodes (model with 1, 2, 3 decodes minus mean shift): 1 decode −0.0033 [−0.0064, −0.0003];
  2 decodes +0.0005 [−0.0025, +0.0035]; 3 decodes +0.0019 [−0.0011, +0.0050]. Averaging decodes helps, and not enough.

## Recomputed at source (review, round REV-2026-12-08-11)
From the per-knockdown Pearson r stored in the result file, the three paired differences, their means and the
bootstrap intervals (10,000 draws, seed 0) were recomputed and agree with the file to five decimals; mean r of the model
0.3318.

## What follows, by the rules
- The 3-decode mean signatures are stored whatever the verdict (`hepg2_cellgemma_signatures.npz`, 152 knockdowns, on the
  VM data disk and in the private backup bucket). The source `hepg2_cellgemma` of the tissue-matched test is still
  run, **labelled as not validated** because the verdict is FAIL.
- GPU order (owner, 2026-12-08): the Jurkat nights of `#254` now run; then the OrgaCell analyses that wait for them
  (loop 4 call with the frozen code, loop 7 part B, liver bridge part B); then the CellGemma blend test.

## Limits
- Probably in the training data: a pass would not have shown generalisation, and this FAIL does not show that the model
  has no information about HepG2 knockdowns (the wrong-knockdown contrast is positive).
- One control cell, three decodes; the control cell is an approximation of the training recipe.
- Pearson r over a signature measures pattern, not size or direction of effect.
- Two interruptions and a manual resume (owner's word of 2026-12-08 14:20 UTC to stop HiveMind): rows before and after
  use the same frozen inputs, but wall-clock times per row differ (115 to 186 s).
- Same sign as K562: the model is below the observed leave-one-out mean in two cell lines, which is the situation the
  blend test (`protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`, draft) asks about.
