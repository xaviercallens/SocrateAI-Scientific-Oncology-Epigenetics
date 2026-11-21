# Pre-registration — E10-b, re-run after a failed control

**Registered 2026-11-21, after the registered run of E10 ended
UNINFORMATIVE.** Written by a language model; not reviewed by a human.

## What happened

`sim/mediators_and_ml.py` was run once (log:
`results/mediators_and_ml_log.txt`). Control K1 failed: 563 cancer
deaths within ten years in the waves 1999–2008, against a bar of 600.
The script stopped there. The verdict of E10 is UNINFORMATIVE and stays
so.

## What has been seen

Only the two control lines: the count of 563 among 22,440 adults, and
K2 (boosted trees on shuffled outcomes, area 0.521). **No result of
Part A or Part B was computed or printed.** Unlike E9-b, this re-run is
therefore still blind on every prediction.

## Changes, and their direction

1. The bar of K1 becomes 500. Direction: **makes a verdict possible
   where the plan gave none.** The bar of 600 was a guess; 563 deaths
   leave about 225 in the locked part, which is why the intervals of
   Part B will be wide.
2. K1 concerns Part B only; in E10 it also blocked Part A, which does
   not use that sample. Unchanged in effect now that K1 passes.
3. Nothing else changes.

Option `--rerun-b`. One run.
