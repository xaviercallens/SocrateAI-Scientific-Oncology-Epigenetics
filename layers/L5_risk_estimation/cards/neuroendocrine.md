Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: neuroendocrine neoplasms (gastroenteropancreatic focus)

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_neuroendocrine. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Healthcare use, imaging and endoscopy | detection channel | [L] PMID:33719003 |
| Age, sex, region | incidence varies by region and site | [L] PMID:33719003 |
| Germline syndromes (MEN1 and others) | recalled, unretrieved | [X] |
| Biomarkers (chromogranin A, NETest) | diagnostic and monitoring, not incidence predictors | [L] PMID:36895178, 31841822 |

## Existing published models
No neuroendocrine tumour risk model was retrieved in this run. None is presented as validated for this repository.

## Proposed model class
Registry-based absolute-risk by site with an explicit detection term; hereditary syndrome carrier models are separate (family-based).
Declared failure modes: Rarity; detection intensity dominates trends; grade and site coding heterogeneity.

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
Cohorts with syndromes, imaging use and registry-linked grade-specific incidence.

## Sources retrieved in this run
PMID:33719003, 31841822, 36895178. All abstract-only reading. 
