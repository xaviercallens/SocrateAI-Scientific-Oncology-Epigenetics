# Observed-data run: CellGemma against Replogle 2022 K562 essential bulk (150 knockdowns)

Written 2026-12-06 by a language model (Claude). Not human-checked.
Rules: `protocol/OBS-T4-CELLGEMMA-K562-ESSENTIAL.md` (sha `63bc17c8…`), committed before
any model call. Result: `t4_obs_k562_essential_20261206_result.json` (a copy of
`cellgemma_runs/obs_60cedad/out/obs_result.json`). MODEL PREDICTION. **Comparisons are
reported, not gates. The owner set no pass threshold, so there is no PASS or FAIL.**
These knockdowns were probably in CellGemma's training (the model card's held-out list
is not published).

## Result, strongest comparators first (review instructions 22-3 and 18-1)
Mean paired difference in Pearson delta, model minus comparator, 150 knockdowns, 95 %
bootstrap (10,000 draws, seed 0):

| comparator | comparator mean r | model minus comparator | 95 % CI | share model better |
|---|---|---|---|---|
| wrong knockdown (model's answer for j scored against truth of i) | 0.185 | **+0.018** | [+0.014, +0.022] | — |
| observed mean, leave one out | 0.223 | **−0.019** | [−0.024, −0.015] | — |
| mean shift | 0.207 | **−0.004** | [−0.007, −0.0003] | 0.43 |
| prompt echo (genes of the prompt's sentence, all down) | 0.206 | −0.003 | [−0.006, +0.001] | 0.45 |
| model, full text instead of first 250 genes | 0.201 | +0.002 | [−0.0004, +0.005] | 0.63 |

Model mean r = 0.203 (median 0.188).

1. **The answer is knockdown-specific:** it scores better against its own knockdown than
   against another one (+0.018).
2. **It is not better than simple baselines.** It is below the average of the other
   knockdowns' observed effects (−0.019), slightly below the mean shift (−0.004, CI
   excludes 0, better on 43 % of knockdowns), and level with the prompt echo.
3. So the specific part of the answer is real but small: smaller than what a baseline
   with no model already gets from the shared response of essential-gene knockdowns.

## Operation
- 150 of 150 rows, 700 tokens each, `genes_kept` 250 in every row, no memory breach;
  lowest free memory 2,973 MiB (floor 1,000 MiB, confirmed by the owner « oui marge »).
- 19:52 to 01:22 UTC. Rows took about 114 s until about 22:00 UTC, then about 150 s.
  That coincides with another session's CPU jobs (`i7check`, 4 processes); the PLE
  table runs on the CPU, so CPU contention is the likely cause, not checked further.
  The GPU showed throttle flag 0x4 at 77 °C at 00:23 UTC.
- HiveMind (llama-server) was not running at start and was left stopped.

## Exploratory (declared in `t4_night_plan_20261205.md` before any result; no test)
`t4_obs_exploratory_20261206.json`, from `sim/t4_obs_exploratory.py`.
- Model minus mean shift by knockdown class (descriptive, groups are small): cytosolic
  ribosome n 4, mean +0.001; mitochondrial ribosome n 9, −0.004; proteasome n 3, +0.004;
  RNA polymerase n 2, +0.005; complex I n 1, −0.020; other n 131, −0.004.
- Spearman of that difference with the knockdown's observed effect size: 0.001; with its
  number of cells: 0.003. No relation seen.
- Copying: each prompt sentence names a median 20 in-vocabulary genes (1 to 21). Of the
  model's 250 named genes, a median 0 are from that sentence (other than the knocked-down
  gene), at most 16 (6.4 %). An independent parse that also counts the knocked-down gene
  gives median 0.4 %, max 6.8 %. The model does not copy the sentence, yet the sentence
  alone (prompt echo) scores as well as the model.
