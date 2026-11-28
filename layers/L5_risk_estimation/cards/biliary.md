Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: biliary tract cancer (gallbladder and cholangiocarcinoma)

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_biliary. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Age, sex, region | incidence differs strongly by endemic area | [L] PMID:33516341 |
| Body mass index | excess weight associated with gallbladder cancer | [L] PMID:30445141 |
| Chronic biliary disease (stones, inflammation, cholangitis), liver fluke exposure | recalled, unretrieved | [X] |
| Biomarkers: CA19-9, cfDNA | diagnostic only, not predictive of incidence | [L] PMID:42522832, 34070951 |

## Existing published models
No biliary cancer risk model was retrieved in this run. The cfDNA diagnostic studies above are not risk models. None is presented as validated for this repository.

## Proposed model class
Separate models for gallbladder and cholangiocarcinoma subsites; Poisson or Cox with penalisation in high-risk strata (chronic biliary disease cohorts); Bayesian pooling across regions; diagnostic cfDNA model kept in layer 4.
Declared failure modes: Low event counts in general populations; heterogeneity of subsites; endemic exposures vary by geography; cfDNA studies suffer spectrum bias.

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
Registry-linked cohorts in endemic and non-endemic regions with exposure and imaging history.

## Sources retrieved in this run
PMID:33516341, 38902180, 42522832, 34070951, 30445141. All abstract-only reading. 
