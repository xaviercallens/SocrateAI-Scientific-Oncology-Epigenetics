# Pre-registration: CellGemma confirmatory run on fresh K562 essential knockdowns

Written 2026-12-06 about 06:45 UTC by a language model (Claude), before any model call of this run.
Not human-checked.

## Owner's words this run rests on
- Threshold: « Oui battre le décalage moyen avec un intervalle au-dessus de 0 »
  (`protocol/OWNER-THRESHOLD-OBSERVED-DATA.md`).
- GPU outside the night window: « utilise te GPU T4 il doit etre dispo pour le traaille sur
  CellGemma et OrgaGemma et OrgaCell propose une amelioration pour aller plus loin avec les
  capacites de calcul et les donnees » (2026-12-06 about 06:30 UTC).
- Memory floor: the run needs the floor at 1,000 MiB (cap 12,900 MiB leaves about 2,973 MiB free;
  AGENTS.md asks for 4,300). **The run does not start until the owner confirms the floor for this
  run in words.** Those words will be quoted in the facts file.

## Design (fixed now)
- Population: Replogle 2022 K562 essential bulk targets that are in the knowledge graph, excluding
  KLF1, TAL1, GATA1 and OR1A1, **and excluding the 150 knockdowns of `obs_60cedad`**. They are
  ordered by `hash_order(pool, "confirm-k562-essential-v1")`, and the first 180 are taken.
- Primary rows, **knockdown-major**: for knockdown 1, control cells 0, 1 and 2 (one decode each),
  then knockdown 2, and so on. That makes 540 rows. Same settings as the observed-data runs:
  - 16-bit;
  - temperature 0.7;
  - 700 new tokens;
  - first 250 distinct genes;
  - lease, cap 12,900 MiB, floor 1,000 MiB;
  - a breach stops the run with no resume.
- Then the separating rows: for the first 40 knockdowns, two more decodes on cell 0 (new seeds).
  That is 80 rows.
- Stop: no new row after 2026-12-07 03:30 UTC; hard stop 03:50 UTC. Expected about 20 GPU hours
  at 113 s per row. If the CPU is contended, rows can take about 150 s and the run will stop early.

## Verdict (owner's threshold)
- Primary arm `model_3cells`: the three single-decode residuals (cells 0, 1, 2), averaged as
  `score_pearson_delta.evaluate` does. It is compared with `mean_shift_3cells` on the same three
  cells, using Pearson delta against the anchored observed delta, all shared genes.
- **PASS if the 95 % paired bootstrap interval (10,000 draws, seed 0) of model_3cells minus
  mean_shift_3cells, over all knockdowns with all three primary rows, has its lower bound above 0.
  FAIL otherwise. NOT_EVALUABLE if fewer than 40 knockdowns are complete.**
- Preflight (`sim/cellgemma_next_preflight.py`, from the 26 knockdowns of the earlier run):
  - false pass 0.02 to 0.03;
  - power 0.80 at a true +0.004 with 180 knockdowns;
  - power 0.80 at +0.008 with 40 knockdowns.

## Reported, not gates (strongest comparator first)
- The wrong-knockdown rival (three-cell model of knockdown j against the truth of i).
- The leave-one-out observed mean.
- Model on cell 0 only, against the mean shift on cell 0 only.
- **Cells or averaging:** on the first 40 knockdowns, `model_3seeds_cell0` (three decodes on cell 0
  with the cell-0 mean shift) against `model_3cells`. Each is reported as its gain over its own
  mean shift, and the two gains are compared.
- The number of knockdowns positive, beside the mean.

## Caveat
These knockdowns were probably in CellGemma's training (the held-out list is not published). A
PASS would show recall of the screen better than a mean shift, not generalisation.
