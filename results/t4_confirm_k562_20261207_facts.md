# CellGemma confirmatory run: PASS on the owner's threshold, from averaging three decodes

Written 2026-12-07 by a language model (Claude). Not human-checked.

- Rules: `protocol/CONFIRM-T4-CELLGEMMA-K562.md` (`7c83884`, committed before any call).
- Code: `sim/t4_cellgemma_confirm.py` (`941e6b7`, frozen in `cellgemma_runs/confirm_941e6b7`).
- Owner threshold: `protocol/OWNER-THRESHOLD-OBSERVED-DATA.md`.
- Result: `t4_confirm_k562_20261207_result.json`, a copy of `out/confirm_result.json`.

MODEL PREDICTION against Replogle 2022 K562 essential bulk. These knockdowns were probably in
CellGemma's training, so a PASS shows recall of the screen better than a mean shift, not
generalisation.

## Strongest comparators first (review 18-1, 22-3)
Mean paired difference in Pearson delta over 180 fresh knockdowns, three cells. 95 % bootstrap with
10,000 draws, seed 0.

| comparator | comparator mean r | model (3 cells) minus comparator | 95 % CI | share model better |
|---|---|---|---|---|
| leave-one-out observed mean (no model) | 0.215 | **−0.005** | [−0.010, +0.0003] | 0.38 |
| wrong knockdown | 0.189 | +0.021 | [+0.017, +0.025] | 0.77 |
| **mean shift, same 3 cells (the verdict)** | 0.200 | **+0.0108** | **[+0.0074, +0.0142]** | 0.65 |

Model mean r = 0.210.

1. **Verdict: PASS.** The CI lower bound (+0.0074) is above 0, on 180 complete knockdowns (rule:
   at least 40).
2. **It is still not better than the average of the other knockdowns' observed effects.**
   - The difference is −0.005, and the CI touches 0.
   - Better on only 38 % of knockdowns.
   - This baseline uses the screen's own measurements; the mean shift does not.
3. **One decode on one cell does not beat the mean shift.** Cell 0 alone is −0.0006
   [−0.004, +0.003], 47 % positive. This repeats the first observed-data run (−0.004).

## Where the gain comes from (separating arm, first 40 knockdowns)
- Three decodes on cell 0: gain over its mean shift **+0.0112** [+0.0047, +0.0186].
- Three cells, one decode each: **+0.0111** [+0.0046, +0.0181].
- Difference: **−0.0001** [−0.0026, +0.0024].

**The gain comes from averaging three sampled answers, not from different control cells.** At
temperature 0.7 a single answer is noisy; the mean of three is closer to the observed effect. This
answers the question left open on 2026-12-06. It was reported, not a gate. In practice it means
CellGemma should be used as an average of several decodes; it does not show that the model reads
the cell's context.

## Operation
- 620 of 620 rows, from 2026-12-06 06:44 to 2026-12-07 02:16 UTC, at about 113 s per row.
- No out-of-memory row, no breach. Lowest free memory 2,973 MiB (floor 1,000 MiB, owner « oui
  marge » for this run, quoted in `run.log`).
- Spot VM: no preemption. The `@reboot` resume line was removed from the crontab after the run.
- Host evidence written before the first call: `cellgemma_runs/confirm_941e6b7/host_evidence.log`.
- HiveMind (llama-server) was not running and was left stopped.
