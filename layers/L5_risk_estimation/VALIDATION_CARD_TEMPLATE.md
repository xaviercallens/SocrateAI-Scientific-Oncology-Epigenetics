# Validation card template (layer 5)

Drafted 2026-11-28 by a language model, not reviewed by a human.

A manifest slot of layer 5 above PRIOR must carry `validation_card` pointing to a filled copy of this file. The validator checks that the path exists; the gate below is checked by a human reviewer.

```
# Validation card: <cancer> model <version>
Drafted <date> by a language model, not reviewed by a human.
model_card:                   path
rule_frozen_at:               commit and date, before the validation data were read
reviewer:                     human other than the author (ledger `human` column)

## Validation data
cohort, independence from the development data (people, sites, period), n, events, follow-up, outcome ascertainment, ancestry and sex mix.
Sample-size check: precision of calibration slope, observed-to-expected ratio, C statistic (VALIDATION.md).

## Results (each with tier C and a ledger id)
| metric | overall | CI | threshold in gate | pass |
calibration slope; calibration-in-the-large or O/E; calibration plot path; Brier (and scaled Brier);
C statistic or time-dependent AUC; net benefit over the stated threshold range against treat-all and treat-none.

## Subgroups
| group | n | events | slope | O/E | C | note |
age bands, sex, ancestry or ethnicity as recorded, deprivation, screening exposure, site or country.

## Temporal and drift
validation by period; drift monitor chosen (VALIDATION.md) with alarm thresholds.

## Harm and overdiagnosis analysis
population-level: expected extra detections, false alarms, overdiagnosis range from a cited source, resource burden; who bears it.

## Reporting
TRIPOD+AI checklist attached; PROBAST+AI judgement per domain (participants, predictors, outcome, analysis) for bias and applicability.

## Verdict
PASS or FAIL for each gate row; overall; what the result allows (never an individual figure unless the owner gate is passed).
```
