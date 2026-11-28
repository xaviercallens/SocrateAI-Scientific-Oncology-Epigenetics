# S3g: responders and non-responders, aspirin colorectal consistency read (plan and rule, frozen before the script is run)

Written 2026-11-28 by a language model, not reviewed by a human. Owner: "fais 1 et 3 en parallèle" (angle 2 of `docs/ASPIRINE-NON-CONCLUANT.md`). Script `sim/s3g_mixture.py` (self-test first). No clinical claim.

## Idea
X-009 point 3: benefit depends on tissue state (PIK3CA, 15-PGDH, BRAF, PD-L1), so a cohort ratio averages responders and non-responders. Model: a fraction f of the colorectal incidence hazard comes from a responsive subtype whose clone growth g is multiplied by exp(-c) while on aspirin; the rest does not respond. Cohort ratio in a window: R = (1 - f) + f R_resp(c, window), with R_resp from the accepted colorectal engines of `sim/s3c_colon.py` (variants a and b, base not refitted, promotion slot only: it is the only slot that passed in C-085).

## What it can and cannot do
**f is not identified by the data** (one calibration number, 0.80 overall): it is a sensitivity axis, not a fit. f is taken from {0.25, 0.50, 0.75, 1.00} (f below 0.20 cannot reach 0.80). Biology gives only a rough range (PIK3CA-mutant tumours about a fifth, 15-PGDH-high about a half: not used to choose f, listed as context). Same limit as C-085: all three published numbers are seen, so this is a consistency read, not a test.

## Rule (frozen)
1. **Self-tests:** f = 1 equals the C-085 promotion numbers of `sim/s3c_colon.py` (same engine); c = 0 gives ratio 1 for any f; zero treatment years gives 1; R is monotone in f at fixed c; the calibration solves exactly for R = 0.80 overall.
2. **Calibration:** for each f and variant, c such that R(WHS design, years 0-17.5) = 0.80 (WHS design as in `sim/s3c_colon.py`).
3. **Reads (seen numbers):** WHS after 10 years 0.58 (0.42-0.80) and ASPREE-XT 0-8.6 years 1.01 (0.84-1.21). A value of f passes if both predictions are inside their CIs.
4. **Sensitivity:** calibration at 0.67 and 0.97; WHS 10 y of aspirin; minimum age 40 and 50 (as in C-085).
5. **Rivals:** constant 0.80 (f = 1 with an effect that does not wane) and no effect 1.0.
6. **Reading rule:** if every passing f also passes the constant rival, the verdict is NOT SEPARATED; a mixture that passes with a late ratio nearer 0.58 than the f = 1 value is reported as "mixture explains the late dip, not identified"; if no f passes, reported. The mixture adds one unidentified number, so passing is weaker evidence than for f = 1; no claim of support for a responder subtype.

## Declared limits
Responder fraction constant by age and sex; the responsive subtype is assumed to have the same base hazard shape as the whole; no interaction with screening; seen numbers only; the Poisson-independent clone engine of C-085 inherited.
