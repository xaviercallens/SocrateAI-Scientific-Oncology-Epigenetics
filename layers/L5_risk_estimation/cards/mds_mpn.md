Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: myelodysplastic syndromes and myeloproliferative neoplasms

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_mds_mpn. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Age | clonal haematopoiesis prevalence rises with age; recalled, unretrieved | [X] |
| Prior cytotoxic therapy or radiation | t-MDS risk | [L] PMID:39426937 |
| Clone size and driver (DNMT3A, TET2, ASXL1, JAK2, SF3B1) | mutation spectrum | [L] PMID:38269572, 39426937 |
| Germline variants | t-MDS biology | [L] PMID:39426937 |
| Blood count abnormalities | diagnostic thresholds | [L] PMID:38269572 |

## Existing published models
Prognostic scores exist (triple A for essential thrombocythemia, GIPSS for myelofibrosis) but they predict survival in patients, not incidence [L, PMID:38269572, 36680511]. A clonal haematopoiesis-based incidence model is recalled, unretrieved [X]. None is presented as validated for this repository.

## Proposed model class
Multistate model (healthy, clonal haematopoiesis, MDS or MPN, transformation) with clone-fitness terms; competing risks; mechanistic hybrid using l1 clonal core.
Declared failure modes: Sequencing depth limits detectable clone size; cohort ascertainment; few events in healthy cohorts.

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
Large biobank cohorts with deep blood sequencing and linkage to haematology registries.

## Sources retrieved in this run
PMID:39426937, 38269572, 36680511. All abstract-only reading. 
