Drafted 2026-11-28 by a language model, not reviewed by a human.

# Analysis request template

Slot: `intake_analysis_request`. Use this when the data are already accessible under an agreement and the work is a question put to them. The rule and the refuting row are frozen before the data are opened. Nothing here is an instruction to any person.

## 0. Header
| field | entry |
|---|---|
| request id | `AR-<short>` |
| requester and date | |
| target slot(s) | slot id(s) and the matching `req_<slot>` |
| status | draft, frozen, run, concluded |

## 1. Question
One sentence. State whether it is descriptive, predictive (layers 4 and 5), causal (layers 2, 3 and 6) or mechanistic (layers 1 and 2).

## 2. Data
| item | entry |
|---|---|
| dataset and registry row | id in `COHORTS.psv` |
| access route and agreement | stated as documented; where the computation runs (see `GOVERNANCE.md` section 5) |
| variables used | exposure, outcome, covariates, time scale |
| inclusion and exclusion | |
| leakage check | variables that encode the outcome or its work-up are excluded; time of prediction fixed |
| data not used for tuning | the hold-out or external set, named and sealed |

## 3. Method
- Model family and why (mechanistic, multistate, penalised Cox, gradient boosting, deep survival, Bayesian hierarchical, conformal, target-trial emulation, Mendelian randomisation, other).
- Software and versions; the script path in `sim/`.
- Preflight: simulated null and power at the available size, threshold and optimiser (`p0-preflight`).
- Uncertainty method (interval, posterior, conformal coverage target).

## 4. Frozen rule and refuting outcome
| item | entry |
|---|---|
| decision rule | written as a numeric test on a named quantity |
| threshold | |
| what counts as a pass | |
| refuting row | the specific result that drops the hypothesis, written now |
| what happens at a pass | at most a status move allowed by `POLICY.md`; any status above PRIOR is an owner gate |
| what happens at a fail | the failure is recorded in the ledger and the slot notes; no re-fitting to rescue the hypothesis |
Date and hash of this section when frozen: `<fill>`.

## 5. Output
| output | file | slot field |
|---|---|---|
| tables and figures | `results/` | `evidence` |
| script | `sim/` | cited by the ledger row |
| model card (layers 5 and 6) | `layers/L5_risk_estimation/` | `validation_card` |

## 6. Population-level and individual-level statements
State that outputs are population-level unless the slot is VALIDATED_EXTERNAL on the target population with calibration, discrimination, subgroup performance and a harm and overdiagnosis analysis (policy rule 4). No individual figure is released from this request.

## Registration (round 2)
After the request is complete, add one row to `ANALYSES.psv`. Status moves draft, frozen, run, concluded. The checker refuses frozen, run or concluded without `holdout_sealed yes`, `governance_checked yes` and a `frozen_rule_ref`. Input tables use the field names of `data_dictionary.psv`.
