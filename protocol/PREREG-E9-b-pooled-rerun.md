# Pre-registration — E9-b, the pooled analysis re-run after a failed control

**Registered 2026-11-21, after the registered run of E9 ended
UNINFORMATIVE.** Written by a language model; not reviewed by a human.

## What happened

`sim/pooled_risk_factors.py` was run once (log:
`results/pooled_risk_factors_log.txt`). Control K1 failed: the 2013–2014
wave has 57 cancer deaths, below the bar of 80 per wave (1,230 in all,
above the bar of 1,200). The bar was badly chosen: that wave has only
five to six years of follow-up. The verdict of E9 is UNINFORMATIVE and
stays so.

## What has been seen, and makes this re-run weaker

**The table of Part 1 was printed before the script stopped.** All its
pooled hazard ratios have been seen, so predictions R1 to R7 can be read
off it and are **not blind** in this re-run. Not printed, and still
unseen: R8 (the fresh 2003–2004 wave alone), the whole of Part 2 (P1 to
P3), and the table without the first two years.

Also seen: the "white cells" row is numerically broken (67.4, interval
0.6 to 7,554, I² 100 %). A few very high counts dominate the standard
deviation.

## Changes, and their direction

1. K1 becomes: at least 1,200 cancer deaths in all and at least **50**
   per wave. Direction: **makes a verdict possible where the plan gave
   none.**
2. White cells are entered as the **logarithm** of the count. Its
   result has not been seen. Direction unknown; it is one of the ten
   blood tests counted by R6, which already has three hits without it.
3. Nothing else changes: same factors, same pooling, same Bonferroni
   level, same split and seed for Part 2, same verdict table.

The option `--rerun-b` of the script applies changes 1 and 2. One run.
Whatever comes out is tier C with this file's caveat: Part 1 confirms
nothing that was not already seen; Part 2 and R8 are the registered
part.
