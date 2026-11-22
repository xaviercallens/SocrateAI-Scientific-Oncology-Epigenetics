# Pre-registration — E24-b, the cell model organ by organ, done again

**Registered 2026-11-22, after E24 was declared uninformative and
before any fit of E24-b on the full data, except what section 0
lists.** Loop iteration 52. Written by a language model; not reviewed
by a human. Requested by the owner ("refais l'organe par organe
proprement").

## 0. What has been seen (this is a second look at the same data)

- **The whole log of E24** (`results/organs_stem_cells_log.txt`): with
  the conversion rate ρ fixed at 4.38e-06, the fitted clonal growth of
  ten organs (from 0.003 to 0.800 per year, four fits on a bound), the
  detection factors (above 1 with a likelihood ratio above 3.84 in 8
  of 10), the rank correlation between lifetime stem-cell divisions
  and risk over eight organs (+0.55, p = 0.085), the slope (+0.26),
  both constraints rejected with "× divisions" better, an extra stage
  retained for prostate and breast. **E24-b is therefore not blind.**
  Its predictions below are informed by that log; what is new is the
  treatment of ρ, of bounds, of convergence and of the resampling.
- **One fit made today to write the safeguard correctly:** prostate,
  waves 1999–2006 (9,596 men, 292 cancers), along the grid of ρ. Best
  at ρ = 1e-07: g = 0.219 per year, detection factor 4.89 (E20: 0.221,
  8.63e-08, 5.28). At ρ = 4.38e-06 the same data give g = 0.128. This
  confirms why the safeguard of E24 failed: it compared two settings
  of ρ. It also shows that g moves a great deal with ρ (0.271 at
  1e-08, 0.164 at 1e-06, log-likelihoods within 4.6 units).
- Nothing else: no other organ was fitted with ρ free, and no part of
  B or C was run.

## 1. What changes from E24

Same people, same likelihood (cancers told by the person, followed
from age 20, detection factor from 1990 where registered), same
engine, same organs, same table of Tomasetti and Vogelstein in its
unofficial transcription.

1. **ρ is profiled for each organ** on a grid from 1e-09 to 1e-03 by
   half-decades, plus the value of E24. Each organ has its own
   (r, g, ρ). The printed g comes with the range of g over the values
   of ρ whose log-likelihood is within 1.92 of the best.
2. **Fits on a bound are set aside**, by rule and before any test: an
   organ whose g is within 2 % of a bound of the search (0.003 or
   0.800 per year), or whose ρ is at the upper edge of the grid, is
   printed with that mention and takes no part in the verdicts. (The
   lower edge of the grid is not a defect: for small ρ only the
   product r·ρ is seen.)
3. **Convergence.** The model with one more stage is started from the
   one-stage fit (a very frequent first event) and from three other
   points; if it still ends more than 0.5 below the smaller model for
   any organ kept, safeguard K4 fails and Part C gives no verdict.
4. **Organs are resampled, not people**, for the slope (2,000
   resamples of the organs; range when one organ is left out).
5. The stem-cell constraints bear on the product **r·ρ**, the
   quantity ages can see, not on r.
6. O2 of E24 is dropped (it was true by construction).

## 2. Predictions

**Part A — the ten organs of E24.**

- **O1** — organs differ in clonal growth even with ρ free for each:
  one g for the organs kept against one each, likelihood ratio above
  the chi-square bar at 0.05 (organs kept minus one). Each organ keeps
  its own ρ or a neighbour on the grid. Predicted CONFIRMED.
- **O3** — the detection factor is above 1 with a likelihood ratio
  above 3.84 in at least 60 % of the organs kept. Predicted CONFIRMED.
- Read-out: how many organs are set aside. Expected: cervix; possibly
  uterus and ovary.

**Part B — stem cells (the eight organs of E24 that have a row).**

- **K1** — Spearman correlation between lifetime stem-cell divisions
  and the model's risk to age 80, positive with an exact one-sided
  p under 0.05; UNINFORMATIVE if fewer than six organs are kept.
  Predicted REFUTED (too few organs).
- **K2** — slope of log risk on log divisions: CONFIRMED if the
  interval from resampling organs lies between 0 and 1; UNINFORMATIVE
  if it reaches 0; REFUTED if it lies above 1. Predicted
  UNINFORMATIVE.
- **K3** — (S) r·ρ = c × stem cells; (D) r·ρ = c × stem cells ×
  divisions per year. CONFIRMED if (D) is better than (S) by more than
  2 and is not rejected against the free fit. Predicted REFUTED (both
  rejected; (D) better).

**Part C — one more stage (organs kept in Part A).**

- **S1** — at least one organ retains the extra stage (gain above
  3.94). Predicted CONFIRMED (prostate and breast in E24). Read-out:
  which organs.

## 3. Limits stated beforehand

Not a blind test (section 0). Cancers told by the person, ages from
memory, whole years; survivors only, so cancers that kill fast are
missing and their curves bent. With ρ free, g is known only within a
range, and a difference between organs in g may be a difference in ρ
that the grid resolves poorly. The table is an unofficial
transcription of estimates debated since 2015; eight organs at most.
The risk to age 80 comes from the same fits as everything else. A
"detection factor" is any change from 1990 on at equal age: screening,
but also diagnosis habits or what people remember. The extra-stage
comparison is not nested. No clinical statement.

## 4. Safeguards

- `--selftest` on simulated people: planted g recovered with ρ
  profiled; two organs with the same g and different ρ are not said to
  differ; a planted "stem cells × divisions" world prefers that
  constraint; two planted events are retained and one is not, with the
  larger model never below the smaller; the flag, the resampling of
  organs and every verdict line are exercised.
- **K0** checksum of the table. **K1** age columns (at least 95 %).
  **K2** prostate on the waves 1999–2006 with ρ profiled: g between
  0.18 and 0.27 and a detection factor above 1 (seen: 0.219 and 4.89;
  this is now a reproduction check, in the same setting as E20).
  **K3** at ρ = 4.38e-06 the fits reproduce the g printed by E24 for
  the seven organs that were not on a bound. **K4** above.
- One run. The log is not edited. Tier C; the table tier L, not
  redistributed.
