Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: testicular germ cell tumour

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_testicular_germ_cell. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Cryptorchidism history | listed risk factor | [L] PMID:39899286 |
| Family history of testicular cancer | listed risk factor | [L] PMID:39899286 |
| Klinefelter syndrome, gonadal dysgenesis, infertility | listed risk factors | [L] PMID:39899286 |
| Cannabis use (frequency, duration) | OR 1.62 current use | [L] PMID:41188200 |
| Age | incidence concentrated in young adults | [L] PMID:39899286 |

## Existing published models
No testicular cancer risk model was retrieved in this run. None is presented as validated for this repository.

## Proposed model class
Relative-risk model on registry baseline with a birth-cohort term; rare-event penalised regression; absolute-risk output by age band. Germline polygenic scores: recalled, unretrieved [X].
Declared failure modes: Low absolute risk (events rare per 100,000); exposure data (cannabis) self-reported; family history misclassification.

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
Cohorts or registry linkages with cryptorchidism, family history, genotype and incident GCT.

## Sources retrieved in this run
PMID:39899286, 41188200, 39576421. All abstract-only reading. 
