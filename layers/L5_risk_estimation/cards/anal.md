Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: anal cancer

Status target: DESIGNED. This is a specification, not a model. Depends on l5_validation_framework, l5_population_baseline and l2_anal. Tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed abstract only unless stated), [X] unverified or recalled, unretrieved.

## Target and population
Outcome: incident cancer of this entity by stage or subtype where registries allow, with competing death from other causes. Population-level absolute risk by stratum over a stated horizon; no individual output.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| HIV status and immune status | incidence higher in people with HIV | [L] PMID:35704479, 38297406 |
| Sexual behaviour group, transplant status, vulvar or cervical HSIL or cancer history | risk-group thresholds | [L] PMID:38297406 |
| HPV16 and other high-risk HPV status | strong association | [L] PMID:38666757, 38297406 |
| Anal cytology and HRA result | progression risk by HSIL grade | [L] PMID:35704479 |
| Age | screening ages derived from incidence by age | [L] PMID:38297406 |

## Existing published models
No individual anal cancer risk prediction model was retrieved. The IANS guideline derives group-level risk thresholds from incidence estimates and is a guideline, not a validated risk model for this repository [L, PMID:38297406].

## Proposed model class
Risk-group absolute-risk tables from registry plus cohort incidence; multistate model (HPV, HSIL, cancer) with treatment as an intervention node; time-to-event models for HSIL progression.
Declared failure modes: Small number of cancers even in high-risk groups; short follow-up; HSIL treatment changes the outcome being predicted (treatment-induced censoring).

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
Multicentre HIV and MSM cohorts with HRA outcomes and registry cancer linkage.

## Sources retrieved in this run
PMID:38297406, 35704479, 39936264, 38666757. All abstract-only reading. 
