# Model card template (layer 5)

Drafted 2026-11-28 by a language model, not reviewed by a human.

Copy to `cards/<cancer>.md`. Leave a field empty rather than guess. Every number carries a tier: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved, [X] unverified. Sources are listed with their tier and with "abstract only" where that is the case.

```
# Risk model card: <cancer>
Drafted <date> by a language model, not reviewed by a human.
Status: EMPTY | DESIGNED | PRIOR      (never above PRIOR without a validation card)

## 1. Question
target_population:            who, where, which ages, which sex, which ancestry mix
intended_use:                 research question only; population-level scenario or specification
not_for:                      any individual figure, any clinical or personal decision

## 2. Outcome
event:                        incident <cancer>, coding (ICD-O or ICD-10), source (registry, linkage)
horizon:                      years; time origin; handling of censoring
competing_events:             death from other causes, other cancers; how treated (cause-specific or subdistribution)

## 3. Predictors
| name | type | measured when | source | missingness | measurement error | in model? |
Excluded on purpose: post-baseline variables, variables downstream of diagnosis, proxies of screening intensity.

## 4. Data
cohorts or registries (intake request ids), years, n, events, ancestry and sex mix, linkage, consent basis.
No personal identifiers in this repository; aggregates and synthetic fixtures only.

## 5. Method
row of METHODS.md; baseline from `l5_population_baseline`; penalisation and tuning; seed and script path.
Mechanistic component (if any): link to the layer 2 card and the parameter it carries.

## 6. Sample size
events, candidate parameters, target precision of the calibration slope (see VALIDATION.md, section sample size).

## 7. Uncertainty
what the interval covers (parameter, model, outcome) and what it does not.

## 8. Validation plan (frozen before data are read)
internal: <bootstrap or nested CV>; temporal: <split date>; external: <named independent cohort>;
subgroups: <list>; metrics and thresholds: copy from VALIDATION.md gate table; decision-curve range of thresholds and the clinical or public-health question behind it.

## 9. Harms analysis
false reassurance, false alarm, overdiagnosis, inequity across groups, misuse. Population-level numbers only.

## 10. Sources
| id | what it supports | tier | read in full or abstract only |

## 11. Open data requests
list pointing to layers/intake.
```
