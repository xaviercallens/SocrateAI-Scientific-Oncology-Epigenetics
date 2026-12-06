# Owner decision: pass threshold for future observed-data runs

Recorded 2026-12-06 by a language model (Claude) from the owner's message. Not human-checked.

## The owner's words
Asked « Seuil de réussite : voulez-vous fixer un seuil pour la prochaine mesure sur données
réelles ? Je recommande "battre le décalage moyen avec un intervalle au-dessus de 0" », the owner
answered: « Oui battre le décalage moyen avec un intervalle au-dessus de 0 ».

## Operational rule (CellGemma, observed perturbation data)
- Statistic: per knockdown, Pearson delta of the model arm minus Pearson delta of the mean
  shift, both against the same observed truth, same genes, same control cell(s).
- Interval: paired bootstrap over knockdowns, 95 %, 10,000 draws, seed 0 (as in
  `sim/t4_cellgemma_obs.py`, `boot_ci`).
- **PASS if the lower bound of that interval is above 0. Otherwise FAIL.** No other gate is
  needed for PASS; the wrong-knockdown rival and the leave-one-out observed mean are still
  reported first (review 18-1, 22-3).
- The model arm and the mean-shift arm use the same control cells: if the model is averaged
  over k cells or k decodes, the mean shift is computed on the same k cells.
- Each future run's pre-registration names its single primary model arm before any call.

## Scope
- **Future runs only.** The two runs of 2026-12-05/06 (`obs_60cedad`, `obscells_9c10921`) were
  pre-registered as "reported, not gates" and stay so. Retrospectively, neither would pass:
  −0.004 [−0.007, −0.0003] and +0.004 [−0.004, +0.011]. This is not a verdict on them.
- **OrgaGemma:** the owner set this threshold for CellGemma. Using the same form ("beat the
  strongest no-model baseline with an interval above 0") for OrgaGemma is the writer's
  reading, to be confirmed by the owner.
