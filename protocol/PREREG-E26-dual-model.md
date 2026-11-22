# Pre-registration — E26, a dual model: a statistical model built from the top beside the cell model built from below, and self-adjustment

**Registered 2026-11-22, before the statistical model was fitted and
before any out-of-sample figure below was computed.** Loop iteration
51. Written by a language model; not reviewed by a human. E24 and E25
are still computing and are independent of this test.

Request from the owner: add to the biological model (bottom-up) a
statistical model (top-down) taken from the work of others, so as to
have a dual model that adjusts itself; review the literature, select
the best statistical models, and prepare what would be needed to
enter what is known of a person, to predict ahead, and to time a
diagnosis.

## 0. What has been seen

- **Literature (tier L)**, read on 22 November 2026: flexible
  parametric survival models, which give absolute risks (Crowther and
  Lambert 2014); the systematic review of guidance on updating
  prediction models — recalibration of the intercept or baseline and
  of the slope, revision, extension (Binuya et al. 2022, doi
  10.1186/s12874-022-01801-8); updating by Bayes' rule (Paolucci et
  al. 2023); cancer prediction algorithms in primary care with a blood
  count (Hippisley-Cox et al. 2025, doi 10.1038/s41467-025-57990-5);
  starting ages of screening set by "equal management of equal risk"
  (He et al. 2024; Wang et al. 2024; Alagoz et al. 2026); hybrid
  mechanistic and data-driven models (Nicolò et al. 2020; Eriksson et
  al. 2026); bias assessment of prediction studies (PROBAST, Wolff et
  al. 2019).
- **Our data.** Known from earlier tests: the cell model fitted on
  1999–2004 gives observed/expected 0.937 [0.853, 1.018] on 2005–2014
  (E21) and a concordance of 0.853 against 0.848 for a free tobacco
  model (E13); boosted trees and neural networks do no better than a
  formula (E10-b, E11). **The statistical model below was never
  fitted; no figure by wave after 2004 was looked at for it.**

## 1. The three models (same people, same information)

Death from cancer, NHANES 1999–2014, the sample and the fixed cell
model of E23 Part A. Follow-up is cut into one-year intervals since
the examination. Information allowed to every model: age, sex, former
and current smoking, the tobacco dose, years smoked, the inflammation
composite, time since the examination.

- **M (from below)**: the cell model of E17, frozen; expected deaths
  per interval from its cumulative rate, entry effect included.
- **S (from the top)**: a Poisson model on the intervals (a flexible
  parametric survival model): logarithm of the rate = intercept +
  restricted cubic spline of attained age (knots 45, 60, 70, 80) + sex
  + former + current + dose + years smoked + inflammation + two
  indicators of time since examination (under 1 year; 1 to 5 years).
- **D (dual)**: the same Poisson model with **the expectation of M as
  offset**: the statistical layer learns only what the cell model
  misses. With all its coefficients at zero, D is M.

All three are fitted on the people examined in 1999–2004 and frozen.

## 2. Predictions

Out of sample: the people examined in 2005–2014.

- **V1** — D has a higher out-of-sample log-likelihood than both M and
  S, by more than 2 each. **Predicted REFUTED** (lesson of E10 and
  E11: nothing has beaten a simple formula here).
- **V2** — the two constructions agree: the concordances of M and S
  differ by less than 0.005. Predicted CONFIRMED.
- **V3** — the statistical layer sees something the cell model misses:
  on 1999–2004, D against M with a free level, likelihood ratio above
  18.31 (10 degrees of freedom). Predicted CONFIRMED. Read-out: the
  largest corrections.
- **V4 — self-adjustment.** For each wave from 2007–2008 on, every
  model is multiplied by a factor learnt only from what was knowable
  when that wave began: the deaths observed (O) and expected (E) among
  the people of the earlier waves from 2005 on, follow-up cut at the
  start of the wave (examinations dated at the middle of their two
  years). Factor: exp(ln(O/E) × O/(O + 50)) — a shrunk recalibration
  of the level. CONFIRMED if, pooled over 2007–2014, observed/expected
  is closer to 1 after adjustment than before **for all three
  models**. Predicted CONFIRMED (a modest gain).
- **V5** — after self-adjustment the three models are calibrated:
  each pooled observed/expected lies within 0.90 to 1.10. Predicted
  CONFIRMED.

Read-outs without verdict: observed/expected by wave for each model,
frozen and adjusted, with the factors; out-of-sample log-likelihood
and concordance of each model; calibration by tenth of predicted risk
for D; for four invented profiles, the ten-year risk by age under M
and under S, and the age at which each profile reaches the ten-year
risk of a reference profile (the "equal management of equal risk"
rule of the literature) — **death from any cancer, not a screening
recommendation**.

## 3. Limits stated beforehand

Death from all cancers mixed is not a target of screening; the timing
read-out shows the mechanics only. One examination per person: no
repeated measurements, so no dynamic prediction in the sense of the
literature. The self-adjustment uses the calendar only approximately
(waves of two years). The cell model was fitted on 1999–2004 with
follow-up to 2019, as in E13 to E23: it has seen years that the
self-adjustment treats as future; this favours M frozen, not the
adjustment. Unweighted. A dual model that predicts as well is not a
mechanism shown, and none of this is validated for a patient: no
clinical statement.

## 4. Safeguards

- `--selftest` on simulated people with a drift of the level in the
  later waves and an effect the frozen cell model lacks: the Poisson
  fit recovers planted coefficients; D finds the missing effect and
  beats M; the self-adjustment moves observed/expected towards 1; a
  world without drift is not degraded beyond noise; every printed line
  comes from a function exercised in the self-test.
- **K1** the base model reproduces E21 (g 0.088; observed/expected
  0.937). **K2** the intervals add up: for M, the sum of expected
  deaths over intervals equals the person-level cumulative rate
  (relative difference under 1e-6), and observed/expected of M on
  2005–2014 is 0.937.
- One run. The log is not edited. Tier C; literature tier L.
