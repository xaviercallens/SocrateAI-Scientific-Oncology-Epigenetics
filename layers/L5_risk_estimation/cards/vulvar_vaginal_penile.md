Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: vulvar, vaginal and penile cancer

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_vulvar_vaginal_penile. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| HPV infection status | principal cause for HPV-dependent cancers | [L] PMID:38666757, 40834239 |
| Lichen sclerosus (vulva) | HPV-independent pathway | [L] PMID:40834239 |
| Circumcision status, phimosis, hygiene (penis) | listed risk factors | [L] PMID:33574340 |
| Smoking, immunosuppression | listed risk factors (penis) | [L] PMID:33574340 |
| Age | two age channels | [L] PMID:40834239 |

## Existing published models
No risk model for vulvar, vaginal or penile cancer was retrieved. None is presented as validated for this repository.

## Proposed model class
Two-channel absolute-risk table (HPV-dependent, inflammatory) on registry baselines; precursor-based multistate model once cohorts exist.
Declared failure modes: Very low incidence; stigma and underascertainment of exposures; differences by region.

## Validation requirements (frozen before any fit is read)
- Discrimination (C-index or time-dependent AUC at a stated horizon) with confidence intervals; calibration (slope, intercept, plot by decile, observed to expected ratio); decision-curve analysis with a stated harm term for each downstream action.
- Subgroups: age band, sex, ancestry, socioeconomic group, region; performance and calibration per subgroup with a fairness statement.
- Internal validation by bootstrap or cross-validation with all selection steps inside the loop; temporal split; external validation in an independent cohort not used in the fit (layers/POLICY.md rule 3), with an independent human reviewer recorded in the ledger.
- Competing risks handled explicitly; reporting follows TRIPOD+AI; risk of bias assessed with PROBAST; detection and overdiagnosis sensitivity analysis.

## Outputs with uncertainty (specification only)
Population-level absolute risk by stratum with a calibrated interval (bootstrap or conformal) and a flag when inputs fall outside the training support.

## Release rule
No personal risk is produced before VALIDATED_EXTERNAL on the target population, with calibration, discrimination, subgroup performance and a harm and overdiagnosis analysis (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario generator only. Individual questions belong to a physician.

## Data needed
Registries with HPV tumour status; cohorts of precursor lesions.

## Sources retrieved in this run
PMID:40834239, 33574340, 38666757. All abstract-only reading. 
