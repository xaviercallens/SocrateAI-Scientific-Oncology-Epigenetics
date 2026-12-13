# CellGemma replication: PASS again; 3 decodes on one cell beat the mean shift on 64 fresh knockdowns

Written 2026-12-07 by a language model (Claude). Not human-checked.

- Rules: `protocol/REPLICATE-T4-CELLGEMMA-CELL0.md` (`67a90af`, committed before any call).
- Code: `sim/t4_cellgemma_replicate.py` (`21856df`, self-test 9/9), frozen in `cellgemma_runs/replicate_21856df`.
- Result: `t4_replicate_k562_cell0_20261207_result.json`, a copy of `out/replicate_result.json`.

MODEL PREDICTION against Replogle 2022 K562 essential bulk. These knockdowns were probably in CellGemma's
training. A PASS shows recall of the screen better than a mean shift, not generalisation. None of the 64 was in
the two earlier runs.

## Strongest comparators first
Mean paired difference in Pearson delta over 64 knockdowns, model = average of 3 decodes on cell 0.
95 % bootstrap with 10,000 draws, seed 0.

| comparator | comparator mean r | model minus comparator | 95 % CI | share model better |
|---|---|---|---|---|
| leave-one-out observed mean (no model) | 0.199 | **−0.008** | [−0.015, −0.001] | 0.34 |
| wrong knockdown | 0.170 | +0.021 | [+0.016, +0.027] | 0.78 |
| **mean shift, cell 0 (the verdict)** | 0.182 | **+0.0089** | **[+0.0036, +0.0141]** | 0.64 |

Model mean r = 0.191.

1. **Verdict: PASS.** The CI lower bound (+0.0036) is above 0, on 64 complete knockdowns (rule: at least 40).
   This replicates the confirmatory run (+0.0108) on fresh knockdowns, with a similar size (+0.0089). The
   preflight's power at the observed effect was 0.995.
2. **The model is below the leave-one-out observed mean.** The difference is −0.008, and this time its CI
   excludes 0. The average of the other knockdowns' measured effects is still the better predictor. It uses
   the screen's own data; the mean shift does not.

## Gain over the mean shift by number of decodes (reported, not a gate)
| decodes averaged | gain | 95 % CI | share positive |
|---|---|---|---|
| 1 | +0.0009 | [−0.006, +0.007] | 0.58 |
| 2 | +0.0067 | [+0.001, +0.012] | 0.59 |
| 3 | +0.0089 | [+0.004, +0.014] | 0.64 |

The gain grows with the number of decodes and is still rising at 3. This confirms LL-17: one decode does not
beat the mean shift, and the average of several does.

## Operation
- 192 of 192 rows, from 05:58 to 11:51 UTC, at about 110 s per row.
- No out-of-memory row and no breach. Lowest free memory 2,973 MiB (floor 1,000 MiB, owner « oui marge »
  quoted in `run.log`).
- Spot VM: no preemption. The `@reboot` resume line was removed after the run. The GPU lease is free.
- HiveMind (llama-server) was not running and was left stopped.
- Disclosure: the rules state the GPU grant runs "until 2026-12-09 06:45 UTC". The owner's message came at
  about 05:56 UTC, so the grant ends about 05:56 UTC. The writer's timestamp was wrong; the rules file is
  not edited. The verdict does not depend on it.
