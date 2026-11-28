Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: cervix

No personal risk is produced before VALIDATED_EXTERNAL on the target population (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario only.

## Target and population
Incident invasive cervical carcinoma, and as intermediate endpoint CIN2+ and CIN3+, by screening and vaccination history. The probability is conditional on HPV status and screening history; a model without these is dominated by them.

## Candidate inputs
| Group | Candidates | Tier and source |
|---|---|---|
| Infection | hrHPV type and persistence; HPV test result and interval | hrHPV is the main causal agent [L, PMID:35709810]; type 16/18 persistence is recalled, unretrieved [X] |
| Vaccination | HPV vaccination and age at vaccination | adjusted IRR 0.12 before age 17, 0.47 at 17-30 [L, PMID:32997908, abstract only] |
| Screening | prior cytology, colposcopy, CIN history, attendance | detection and default data [L, PMID:28125861] |
| Other | smoking, immune suppression, parity, hormonal contraception | recalled, unretrieved [X]; obesity listed [L, PMID:37139871] |

## Existing published models
No individual-level risk model retrieved in this run. The WHO Cervical Cancer Elimination Modelling Consortium models are population transmission-dynamic projections, not personal risk models [L, PMID:32007141]. Not presented as validated.

## Proposed model class
1. Multistate model: HPV-negative, HPV-positive transient, persistent, CIN2/3, invasive, with screening transitions (state-transition microsimulation, Bayesian calibration to registry and programme data).
2. A hybrid mechanistic-ML layer (l1_ml_hybrid_scaffold) for the persistence step, where individual covariates enter.
3. Conformal intervals on the CIN3+ probability within test-result strata.
Failure modes: non-random vaccination (healthy-vaccinee effect); screening-removal of precursors makes observed incidence an intervention outcome; changing HPV type mix after vaccination.

## Validation requirements
| Requirement | Specification |
|---|---|
| Calibration | calibration slope and intercept, expected-to-observed ratio overall and by age band; the endometrial consortium model showed E/O 0.55 in one external cohort and 1.04-1.09 in two others, so calibration must be reported per cohort [L, PMID:36688725] |
| Discrimination | AUC or C-index with CI; report against the age-only baseline from l5_population_baseline |
| Subgroup and fairness | by ancestry, age, socioeconomic group, and by histotype or molecular class |
| External validation | independent cohort not used in the fit; temporal and geographic splits |
| Decision-curve | net benefit over plausible thresholds, with harms of false positives written into the threshold |
| Reporting | TRIPOD+AI checklist; the validation card of l5_validation_framework

## Outputs with uncertainty
Population-level scenario tables of CIN3+ and cancer probability by test-result and vaccination stratum with intervals. No person-level figure.

## Data needed
Programme cohorts with linked HPV test results, cytology, histology and registry cancers; vaccination registers; follow-up beyond 10 years after a negative test (only 4-7 years pooled in PMID:35709810).

## Sources retrieved in this run
PMID:32997908, 32007141, 35709810, 28125861, 37139871. Abstract-only.
