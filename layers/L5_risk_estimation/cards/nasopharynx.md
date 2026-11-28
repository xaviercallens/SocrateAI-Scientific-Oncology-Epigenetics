Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: nasopharyngeal carcinoma

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_nasopharynx. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| EBV serology and plasma DNA | used in screening | [L] PMID:31178151, 37646678 |
| Family history, genetic susceptibility loci | susceptibility loci identified | [L] PMID:38430391 |
| Tobacco, diet (salted food), inhalants, oral hygiene | associations | [L] PMID:38430391 |
| Region and ethnicity | strong distribution | [L] PMID:31178151, 38430391 |

## Existing published models
No validated NPC risk-prediction model was retrieved as a named model; the screening biomarker P85-Ab is a test, evaluated in a prospective screening programme [L, PMID:37646678]. Not presented as validated for this repository.

## Proposed model class
Two-stage risk stratification: serological or EBV-DNA score as first stage, genetic and environmental terms as second; calibrated absolute risk by region; decision-curve analysis with harm of nasopharyngoscopy.
Declared failure modes: Low PPV, endemic-region specificity, non-transport to low-incidence regions, EBV strain variation.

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
Prospective cohorts in endemic and non-endemic regions with serology, DNA, exposures and registry linkage.

## Sources retrieved in this run
PMID:31178151, 38430391, 37646678. All abstract-only reading. 
