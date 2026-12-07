# Follow-up: three control cells for 40 knockdowns of the observed-data run

Committed alone, 2026-12-05 about 20:20 UTC, **before any result of the
observed-data run (`OBS-T4-CELLGEMMA-K562-ESSENTIAL.md`) has been looked at** and
before any call of this follow-up. Written by a language model (Claude) on the
owner's instruction « prevoit du travail apres la fin prevue pour aller plus
loin ». Not human-checked. Research only.

## Why
The version-3 run and the observed-data run use one draw on one control cell
(cell 0). The model card averages over several control cells. This follow-up
measures how much that changes the score, on real data.

## Plan, fixed before any call
- Knockdowns: the first 40 of the observed-data list (NDUFA6 ... in its order).
- Two more draws each: control cell 1 (all 40 first), then control cell 2.
  16-bit, temperature 0.7, 700 new tokens, first 250 distinct genes,
  seed `row_seed(row_id, 0, base=20261207)`, the same prompt text with the
  cell's own expression. Longest prompt 4,905 tokens, as already run.
- Starts after the observed-data run has finished (its "launcher finished"
  line), same GPU operation (lease, cap 12,900 MiB, floor 1,000 MiB, a breach
  stops with no resume). No new row after 03:30 UTC, hard stop 03:50 UTC.
- Whatever completes is analysed: only knockdowns with all three cells (0 from
  the first run, 1 and 2 from this one) are scored.

## Scoring, fixed before any call (reported, not gates)
- `model`: the three residuals averaged as `score_pearson_delta.evaluate` does
  (prediction averaged over the three control cells), Pearson delta over all
  shared genes.
- Compared, as mean paired differences with a 95 % bootstrap (10,000 draws,
  seed 0), with: the same model on cell 0 only; the mean shift on the same three
  cells; the mean shift on cell 0 only; the wrong-knockdown rival (three-cell
  model of knockdown j against the truth of i).
- Also reported: the mean agreement (Pearson) between the three cells' predicted
  deltas for the same knockdown.
- No pass/fail threshold; thresholds are the owner's. The same caveat holds:
  these knockdowns were probably in CellGemma's training.
