# Pre-registration — E15, the entry effect modelled, and the back-test redone

**Registered 2026-11-21, before any quantity below was computed.** Loop
iteration 40. Written by a language model; not reviewed by a human.

Request from the owner: continue.

## 0. What has been seen, said first

E14, same people: the E13 model's observed/expected ratio by time since
examination is 0.60 (0–2 years), 0.82 (2–5), 1.11 (5–10), 1.04 (more
than 10), **all eight waves together, so the back-test waves are in
it**. The registered two-year step failed (ratio on 2005–2014: 0.871).
No calendar decline was seen; the metabolic term was not shown; years
smoked entered with θ = 0.249 (0.149–0.349). **The shape chosen below
is therefore chosen knowing that the effect fades over about five
years.** What is still tested: its numbers are fitted on 1999–2004
only, and read on 2005–2014.

## 1. The model (fixed here)

Age a in decades, τ years since examination, D years smoked:

    rate = c_s · (a + θ·D)^(k−1) · (1 + Cd/Cd0)^m · exp(p·I) · g(τ)
    g(τ) = 1 − b · exp(−τ / s)

Reading of g: the people kept have no known cancer on the day of the
examination; a cancer that kills soon after was mostly already there
and known, so those deaths are missing at first; b is the share missing
on day one, s the time in years over which the deficit fades. The
calendar term and the metabolic term of E14 are dropped (not shown).
Eight fitted numbers (c for each sex, k, m, p, θ, b, s), maximum
likelihood on waves 1999–2004, same sample as E14.

A second model, the **landmark** version: no g; follow-up counted only
from five years after the examination, among those still alive then,
in the fit and in the back-test alike.

## 2. Predictions (back-test on 2005–2014)

- C1: b > 0 with lower bound above 0 (interval from the curvature of
  the likelihood).
- C2: observed/expected of the model with g is between 0.90 and 1.10
  and its bootstrap interval contains 1.
- C3: by time since examination on 2005–2014 (0–2, 2–5, more than 5
  years), each cell with at least 20 expected deaths has a ratio
  between 0.7 and 1.4.
- C4: landmark version: observed/expected interval contains 1. Needs at
  least 150 cancer deaths after the landmark in 2005–2014; otherwise
  UNINFORMATIVE.
- C5: θ > 0 with lower bound above 0 in the model with g (the E14
  result holds).
- C6: k between 4 and 8 in both versions.
- The model does not know whether C2 and C4 will pass.

Reported without prediction (tier X): s; concordance on 2005–2014.

## 3. Controls

- K1: self-test: on synthetic data from the model with delayed entry,
  the fit recovers k within 0.5, θ within 0.15, b within 0.15, and s
  within a factor 2.
- K2: the model without g and without the landmark reproduces the E14
  line M3-without-calendar to within rounding is not available (E14 had
  no such line); instead: the sample counts equal those of E14 (11,126
  and 19,413 adults; 551 and 457 cancer deaths). If not, UNINFORMATIVE.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| K2 fails | UNINFORMATIVE |
| C2 and C3 confirmed | with an entry effect learnt on the early waves, the biological model is calibrated on the later ones |
| C2 or C3 refuted | the entry effect does not account for the over-prediction; something else differs between the periods |

One run of `sim/entry_effect_model.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

That the model is true; that s is the duration of a cancer (it mixes
selection at entry with anything else that changes with follow-up,
including calendar time, which these data separate poorly); anything
about causes or about a person. Death from cancer, all types; United
States; unweighted. The back-test waves have been read twice already
(E13, E14). Nothing here is advice.

Kill criterion: four hours.
