Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: mesothelioma

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_mesothelioma. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Cumulative asbestos exposure (occupational history, fibre type) | principal cause | [L] PMID:40775245 |
| Time since first exposure | long delay between exposure and cancer | [L] PMID:40775245 (rising incidence follows use) |
| Germline BAP1 and other predisposition | genetic tests relevant | [L] PMID:40775245 |
| Age, sex | not retrieved | [X] |
| Soluble mesothelin | diagnostic marker; not a validated predictor | [L] PMID:37253383, 34478240 |

## Existing published models
No individual mesothelioma risk model was retrieved. Exposure-based job-exposure matrices exist (recalled, unretrieved [X]). None is presented as validated for this repository.

## Proposed model class
Exposure-response model (cumulative dose with lag kernel) on registry baseline; cohort-based Cox model with time-since-exposure; mechanistic hybrid with l2 lag parameter.
Declared failure modes: Exposure reconstruction error dominates; very small numbers in non-exposed groups; changing asbestos bans alter incidence over time.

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
Occupational and environmental cohorts with exposure histories and registry linkage.

## Sources retrieved in this run
PMID:40775245, 37253383, 34478240. All abstract-only reading. 
