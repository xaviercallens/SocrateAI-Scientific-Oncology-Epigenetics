# Follow-up: three control cells instead of one (Replogle 2022 K562 essential)

Written 2026-12-06 by a language model (Claude). Not human-checked.
Rules: `protocol/OBS-T4-CELLGEMMA-K562-CELLS.md` (sha `fb66fd39…`), committed before any
result of the first observed-data run was looked at. Result:
`t4_obs_k562_cells_20261206_result.json` (copy of
`cellgemma_runs/obscells_9c10921/out/obs_cells_result.json`). MODEL PREDICTION.
**Reported, not gates; no threshold was set.** Probably in CellGemma's training.

## Result, strongest comparators first (22-3)
26 knockdowns with all three cells; mean paired difference, 95 % bootstrap (10,000, seed 0):

| comparison | comparator mean r | model (3 cells) minus comparator | 95 % CI | share model better |
|---|---|---|---|---|
| wrong knockdown (3-cell) | 0.240 | **+0.018** | [+0.009, +0.027] | 0.77 |
| mean shift, 3 cells | 0.254 | **+0.004** | [−0.004, +0.011] | 0.54 |
| mean shift, cell 0 only | 0.254 | +0.004 | [−0.003, +0.012] | 0.58 |
| same model, cell 0 only | 0.240 | **+0.018** | [+0.013, +0.023] | 1.00 (26 of 26) |

Model (3 cells) mean r = 0.258. Agreement between the three cells' predicted deltas for
the same knockdown: mean r 0.81 [0.80, 0.82].

1. Still knockdown-specific (+0.018 against the wrong knockdown).
2. Averaged over three cells, the model is **level with the mean shift** (+0.004, CI
   includes 0). On the same 26 knockdowns, cell 0 alone was below it (0.240 against
   0.254), as in the first run.
3. **This design cannot say why the average helps.** The three-cell arm averages three
   sampled answers (temperature 0.7); cell 0 alone is one answer. The +0.018 may come
   from different cells or simply from averaging three samples. The mean shift barely
   changes between one and three cells (0.2539 against 0.2543), which fits noise
   reduction. Do not read this as "more cells help".

## Coverage: 26 of 40 planned, by the pre-registered stop
- Rows ran cell 1 for all 40 knockdowns first, then cell 2. No new row after 03:30 UTC
  (rule): 66 of 80 rows, so the first 26 knockdowns in hash order are complete; the other
  14 have two cells and are not scored, as the rules say ("only knockdowns with all three
  cells ... are scored"). No selection by result.
- Why short: rows took about 150 s instead of the planned 113 s until late in the run
  (the last rows took 113 s), likely CPU contention from another session's jobs.
- 01:23 to 03:31 UTC; 66 rows, 700 tokens each, no memory breach, lowest free 2,973 MiB.
- Host evidence (review 17-2) was written at 20:17:58 UTC, before the first call:
  `cellgemma_runs/obscells_9c10921/host_evidence.log`.
- At 00:24 UTC I tried to stop this run's starter (to reconsider the order). The command
  ended my own shell instead and the starter kept running; it launched the frozen plan
  unchanged at 01:23. Nothing in the plan was edited.
