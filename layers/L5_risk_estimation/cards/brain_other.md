Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: brain tumours beyond glioma (meningioma, medulloblastoma, ependymoma, CNS lymphoma)

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_brain_other. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Body mass index and weight history | RR 1.11 overweight, 1.38 obesity for meningioma | [L] PMID:40359201 |
| Height (men) | RR 1.30 | [L] PMID:40359201 |
| Sex, age | recalled, unretrieved | [X] |
| Prior head radiation, hereditary syndromes | recalled, unretrieved | [X] |

## Existing published models
No risk model for meningioma or other non-glioma brain tumours was retrieved. None is presented as validated for this repository.

## Proposed model class
Meningioma: relative-risk model on registry baseline with BMI and imaging-use terms. Embryonal and lymphoma entities: no population risk model proposed (too rare); only family-based syndrome carriers.
Declared failure modes: Detection bias from imaging; rarity of non-meningioma entities.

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
Cohorts with BMI trajectories and registry-linked meningioma by grade.

## Sources retrieved in this run
PMID:30445141, 40359201, 38078513. All abstract-only reading. 
