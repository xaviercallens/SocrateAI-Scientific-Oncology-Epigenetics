# Pre-registration: CellGemma replication, 3 decodes on one cell against the mean shift

Written 2026-12-07 by a language model (Claude), before any call of this run. Not human-checked.

## The owner's words
On 2026-12-07 the owner wrote « refait le succes 3 tirage sur une cellule et compare a la moyenne ».
The writer reads « la moyenne » as the mean shift, which is the owner's threshold
(`protocol/OWNER-THRESHOLD-OBSERVED-DATA.md`). The harder comparator, the leave-one-out observed mean, is
reported first but does not decide the verdict.

The owner then wrote « oui marge et je donne la GPU T4 pendant 2 jours ». This sets the free-memory floor
at 1,000 MiB for this run only, and allows running outside the night window until 2026-12-09 06:45 UTC.

## Data and knockdowns
- Target data: Replogle 2022 K562 essential bulk, the same file as before; observed anchored deltas.
- **64 fresh knockdowns.** None of them is among:
  - the 150 of the observed-data run;
  - the 180 of the confirmatory run (`protocol/CONFIRM-T4-CELLGEMMA-K562.md`);
  - the excluded genes.
- The 64 are the first 64 of `hash_order(pool, "replicate-k562-cell0-v1")`.
- These knockdowns were probably in CellGemma's training. A PASS shows recall of the screen, not
  generalisation.

## Rows
- 192 rows, knockdown-major: for each knockdown, control cell 0 with decodes (repeats) 0, 1 and 2, each
  with its own seed (base 20261209).
- Model, prompt, decoder, settings and the 250-gene truncation are the same as in the confirmatory run.

## Verdict (decided by this rule only)
- **Model** = the predicted delta from the 3 residuals on cell 0, averaged as
  `predicted_delta(cells[[0,0,0]], md, residuals)`.
- **Mean shift** = `predicted_delta(cells[[0,0,0]], md)`.
- **PASS** if the lower bound of the 95 % paired bootstrap CI (10,000 draws, seed 0) of the per-knockdown
  Pearson-delta difference, model minus mean shift, is above 0.
- **FAIL** otherwise. **NOT_EVALUABLE** if fewer than 40 knockdowns have all 3 decodes.

Preflight: `sim/cellgemma_replicate_preflight.py` (`298024b`).
- It bootstraps the 40 confirm-run knockdowns that had 3 cell-0 decodes.
- With n = 64: false pass 0.015; power 0.995 at the observed gain (+0.011), 0.54 at half of it.

## Reported, in this order (none decides the verdict)
1. Model minus the leave-one-out observed mean.
2. Model minus the wrong knockdown.
3. Model minus mean shift (the verdict), with the share of knockdowns where the model is better.
4. A single decode (repeat 0) minus its mean shift.
5. The mean of 2 decodes minus the mean shift, to see how the gain grows with the number of decodes.

## Operation
- Frozen `git archive` copy of the code commit, with a sha check.
- `gpu_lease` held for the whole run.
- Rows are checkpointed with fingerprints; an `@reboot` line resumes the run on the Spot VM and is removed after.
- Free-memory floor 1,000 MiB; memory cap 12,900 MiB.
- Progress is read every hour.
- Stop new rows at 2026-12-08 04:00 UTC; hard stop at 04:20 UTC.
- A single analysis is run at the end. The result is reported whatever it is.
