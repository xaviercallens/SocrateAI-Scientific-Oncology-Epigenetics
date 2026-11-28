Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: sarcoma, including Kaposi sarcoma

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_sarcoma. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| HIV status, CD4 count history, ART use (KS) | immune suppression modulates KSHV-driven KS | [L] PMID:35504064, 30705286 |
| Transplant and immunosuppressive therapy (KS) | iatrogenic KS | [L] PMID:30705286 |
| KSHV serostatus, region of residence | endemic KS in sub-Saharan Africa | [L] PMID:30705286, 35504064 |
| Age, sex | classic KS in older men; sex ratio differs in registry data | [L] PMID:35504064 |
| Germline syndromes, prior radiation (other sarcomas) | not retrieved | [X] recalled, unretrieved |

## Existing published models
No published risk-prediction model for sarcoma or KS was retrieved in this run. None is presented as validated for this repository.

## Proposed model class
Competing-risk Poisson or Cox models for KS by immune strata (time-varying CD4 and ART); separate rare-event models per sarcoma entity with Bayesian partial pooling; mechanistic link to l2 as a time-varying immune term.
Declared failure modes: Very low incidence for most sarcomas (events too few to calibrate); registry capture of histology; KS incidence driven by HIV epidemic dynamics that shift over time.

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
Cohort linkage of HIV care records to cancer registry; pooled registry data by histology entity; genomic data where consented.

## Sources retrieved in this run
PMID:33179614, 30705286, 35504064, 31466590. All abstract-only reading. 
