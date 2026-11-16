# Pre-registration — the prostate trial as a positive control of the harness

**Registered before the script below was run on the real data.**
`sim/prostate_positive_control.py` is committed with this file and was
exercised only with `--selftest` (synthetic data with a known interaction).
**As of this commit the real run has not been launched.**

**Registered:** 2026-11-16

---

## 1. What a positive control is here, and what it is not

Note V found no personalisation on five trials. A harness that never finds
anything is uninformative unless it can be shown to find something where
something is known to be. The Byar & Green oestrogen trial in prostate cancer
is the natural candidate: the literature reports treatment-by-covariate
interactions in it, with age, bone metastases and serum acid phosphatase
(Byar & Green 1980; Royston & Sauerbrei 2004, as cited in arXiv:2502.03119).

**Those interactions were found in this same dataset.** A pass therefore
shows that our pipeline recovers what others described in these data. It is
not an independent confirmation of any biology, and says nothing about
treatment.

## 2. Declared contamination

Already seen on these 502 patients (note V): the average treatment effect
0.82 (0.66–1.01); the 13-hypothesis loop on one split (development metric
1.53 → 2.68; locked control z = −1.20 and −1.02); and, in an exploratory
check written after the results, twenty overlapping splits of the reference
model (control crossed in 8 of 20). **Any test of the fitted reference model
on these data is therefore contaminated**, and is kept out of the verdict
(P1 below).

Not seen: any coefficient, any analysis by covariate, the three variables
named by the literature, the full-sample statistic, any permutation
distribution for this dataset.

## 3. Three components

**P3 — sensitivity of the harness (uncontaminated).** Treatment labels are
permuted, which destroys any real heterogeneity; a known signal is then
injected: among "treated" patients above the median of one continuous
covariate drawn at random, follow-up time is multiplied by e^0.3, e^0.6 or
e^1.0 (1.35, 1.82, 2.72). Detection = the cross-fitted reference metric
exceeds the 95th percentile of 300 unspiked permutations. 100 replicates per
size. *If detection is below 50 % at the largest size, the harness is too
insensitive for any positive control to mean anything, and the verdict is
"uninformative" whatever P2 shows.*

**P2 — a score fixed from the literature, no fitting (primary test).**
score = z(bone metastases) + z(log acid phosphatase) − z(age), equal
weights, then standardised; missing values replaced by the median. One Cox
model with treatment, score and their product on all 502 patients. Pass:
interaction z ≤ −1.96 (more protection at higher score). The three single
interactions are printed descriptively with their expected signs.

*The three variables are sourced. Their directions — more benefit with bone
metastases and with high acid phosphatase, less with age — are stated from
memory and have not been checked against the original papers. If a direction
is wrong, P2 fails, and that failure will be reported as such; the directions
will not be revised after the run.*

**P1 — the fitted reference model on the full sample (contaminated,
reported, excluded from the verdict).** Cross-fitted metric against 1 000
treatment permutations.

## 4. Verdict

| P3 at the largest spike | P2 | Verdict |
|---|---|---|
| < 50 % detected | any | **uninformative** |
| ≥ 50 % | z ≤ −1.96 | **positive control passed** |
| ≥ 50 % | z > −1.96 | **positive control failed** — note V's negative results lose weight |

A failure is the more consequential outcome: it would mean note V's "not
found" cannot be distinguished from "could not have been found".

## 5. Limits accepted in advance

Outcome is death from any cause; the literature attributes the heterogeneity
partly to opposite effects on cancer and cardiovascular deaths, which this
dataset version does not separate. The spike multiplies censored times too.
Dose groups are pooled (1.0 and 5.0 mg vs placebo and 0.2 mg), as in the
literature cited. One dataset, one harness.
