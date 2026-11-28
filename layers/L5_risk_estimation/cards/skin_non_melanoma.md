Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: non-melanoma skin cancer (basal cell and squamous cell carcinoma)

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_skin_non_melanoma. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Skin and hair colour | strong protective gradient | [L] PMID:37642678 |
| Sunlamp use, childhood sunburn | exposure and gene-environment interaction | [L] PMID:37642678 |
| DNA repair genotype (FANCA and others) | associations in UK Biobank | [L] PMID:37642678 |
| Immunosuppression, transplant | higher incidence | [L] PMID:36856616 |
| Previous keratinocyte carcinomas (at least two in 5 years) | enrolment criterion defining high-risk group in trials | [L] PMID:26488693, 36856616 |

## Existing published models
No published keratinocyte carcinoma risk model was retrieved. The UK Biobank gene-environment analysis is an association study, not a validated model, and is not presented as such for this repository [L, PMID:37642678].

## Proposed model class
Recurrent-event (count) models for multiple tumours per person with frailty; gradient-boosted or penalised Cox with SNP and exposure terms; calibration by skin type.
Declared failure modes: Registry undercount; outcome definition (first versus all tumours); self-reported sun exposure.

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
Biobank or health-system cohorts with histology-verified counts, UV exposure estimates and genotype.

## Sources retrieved in this run
PMID:37642678, 26488693, 36856616. All abstract-only reading. 
