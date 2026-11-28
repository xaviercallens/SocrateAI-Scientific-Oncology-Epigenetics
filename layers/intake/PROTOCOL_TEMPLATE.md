Drafted 2026-11-28 by a language model, not reviewed by a human.

# Protocol template: a new data collection, assay or trial

Slot: `intake_protocol_template`. Fill every field or write `unknown`. A protocol is a design document for review by humans and an ethics body; it is not an instruction to any person and it never authorises collection by itself. No identifiers, no row-level data in this repository.

## 0. Header
| field | entry |
|---|---|
| protocol id | `P-<short>` (draft; an E-number comes only from registration) |
| target slot(s) | slot id(s) from `layers/STATUS.md`, and the data request id (`req_<slot>`) |
| layer | 1, 2, 3, 4, 5 or 6 |
| kind | cohort extension, new assay on stored samples, prospective cohort, randomised trial, registry linkage, pragmatic study |
| author and date | |
| status | draft, under review, registered, frozen |

## 1. Question and estimand
- Scientific question in one sentence.
- Estimand: population, exposure or intervention, comparator, outcome, summary measure, intercurrent events and how they are handled.
- Which slot parameter does this reduce uncertainty on, and what does the slot acceptance rule need (copy it).

## 2. Design
| item | entry |
|---|---|
| design | randomised, cohort, case-cohort, nested case-control, target-trial emulation, diagnostic accuracy, other |
| eligibility | |
| exposure or intervention definition | stated as a trial arm or measured exposure; no advice |
| outcome definition and ascertainment | registry linkage, adjudication, blinding |
| follow-up | length, visit schedule, loss to follow-up plan |
| biospecimens and assays | type, timing, pre-analytic handling, assay version, batch design, blinding of lab |
| confounding and bias plan | measured confounders, negative controls, time-related biases, immortal time, lead-time and length bias for screening designs |

## 3. Sample size from a preflight
Rule P0 of the repository applies: the test is simulated under the null before data are opened.
| item | entry |
|---|---|
| simulation script | path in `sim/` |
| null model | simulated null, stated |
| threshold and optimiser | frozen here |
| effect size of interest and its source (with tier) | |
| power at the planned size | |
| type I error at the planned threshold | |
| sensitivity to the main nuisance assumption | |
Sample size is stated before collection. A protocol with no preflight stays at DESIGNED and is not registered.

## 4. Analysis plan (frozen before data are opened)
- Primary analysis, model family, covariates, handling of missing data.
- The decision rule, the threshold and the refuting outcome (what result would drop the hypothesis).
- Subgroups pre-specified, multiplicity control.
- Method family and declared failure mode (see `layers/L5_risk_estimation`): survival model, causal estimator, conformal wrapper, or other.
- Calibration, discrimination and subgroup performance for any prediction task (layers 5 and 6).

## 5. Harms and benefits
- Participant harms: procedure, incidental findings, false-positive work-up, overdiagnosis for screening designs, psychological burden.
- Plan for incidental findings and who is responsible for returning results (decided by the ethics body, not here).
- Stopping rules and data monitoring.

## 6. Ethics, consent and governance
Complete the checklist in `GOVERNANCE.md` section 7: consent scope, ethics approval, de-identification, storage location, data-use agreement, federated option, synthetic fixture for the pipeline.

## 7. Outputs and how they enter the layers
| output | file | slot update |
|---|---|---|
| aggregate result tables | `results/` | evidence list of the slot |
| pipeline script | `sim/` | cited in the ledger row |
| ledger row (tier C) | `program/CLAIMS.psv`, written by the main session | needed for FITTED |
| next data request | slot field `next_data_request` | |

## 8. Review record
| reviewer | role | date | decision |
|---|---|---|---|
| | author | | |
| | independent human reviewer (needed for VALIDATED_EXTERNAL) | | |

## Registration (round 2)
After the draft is complete, add one row to `PROTOCOLS.psv` (columns in its header). Status moves draft, under_review, registered, frozen. The checker `sim/layers_intake_validate.py` refuses registered or frozen without `governance_checked yes` and a `frozen_rule_ref`. A row is a design record, not an authorisation to collect. Field names for the tables the protocol will produce come from `data_dictionary.psv`.
