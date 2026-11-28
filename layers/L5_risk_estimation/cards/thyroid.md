Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: thyroid (differentiated thyroid cancer incidence)

Status target: DESIGNED. This is a specification, not a model. Tiers: [L] cited and retrieved (abstract only), [X] unverified. Depends on l5_validation_framework, l5_population_baseline, l2_thyroid.

## Target and population
Outcome: incident differentiated thyroid cancer, reported in three strata so that detection is visible: cancers of 1 cm or less, larger localised cancers, and advanced-stage cancers. Death from other causes is a competing event. A model that predicts "any thyroid cancer" mostly predicts being imaged.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Age, sex | incidence pattern; women higher in the repository self-report fit | [C] C-049 (log in results/organs_stem_cells_b_log.txt) |
| Radiation dose to the thyroid in childhood (therapeutic or diagnostic) | linear dose response below 0.1 Gy; elevated more than 45 years later | [L] PMID:27128740, 28323979 |
| Obesity | listed as a risk factor | [L] PMID:27418023, 40903496 |
| Environmental exposures | listed, specific agents not established | [L] PMID:40903496 |
| Family history, germline | not retrieved | [X] recalled, unretrieved |
| Healthcare use (neck ultrasound, imaging of the neck) | detection channel; must be a model term or a stratum | [L] PMID:40903496 |
| Nodule ultrasound and cytology features | belong to a diagnostic model, not to incidence | [L] PMID:29509871, 41214809 |

## Existing published models
No thyroid cancer incidence risk model was retrieved in this run. The search for risk prediction in thyroid nodules returned image-based diagnostic and metastasis models (for example PMID:41214809, an ultrasound video deep-learning model for calcified nodules, external AUROC 0.916 on 232 videos, retrospective; and PMID:40750786, title only). These classify nodules or spread in patients already under investigation. They are not population risk models and are not presented as validated for this repository.

## Proposed model class
Two linked tasks. (1) Population absolute-risk model by stratum: baseline registry incidence by age, sex, size and stage, multiplied by relative-risk terms (radiation dose, obesity), with an explicit detection-intensity term estimated from time series. (2) Separate diagnostic model for nodule malignancy (layers/L4 card), not merged. Methods: Poisson or Cox regression with penalisation; Bayesian partial pooling across regions; mechanistic hybrid with l2_thyroid including a non-progressing class once data exist. Declared failure modes: overdiagnosis makes incidence a poor target; low mortality makes survival endpoints underpowered; radiation exposure data are rarely recorded in routine cohorts.

## Validation requirements (frozen before any fit is read)
- Discrimination (C-index or time-dependent AUC at a stated horizon) with confidence intervals; calibration (slope, intercept, calibration plot by decile, observed to expected ratio) on a population with known incidence; decision-curve analysis with a stated harm term for each downstream action.
- Subgroups: age band, sex, ancestry or skin type where relevant, socioeconomic group; performance and calibration shown per subgroup, with a fairness statement.
- Internal validation by bootstrap or cross-validation with all selection steps inside the loop; temporal split; external validation in an independent cohort not used in the fit (policy rule 3 for VALIDATED_EXTERNAL, with an independent human reviewer in the ledger).
- Competing risks (death from other causes) handled explicitly; reporting follows TRIPOD+AI; risk of bias assessed with PROBAST.
- Detection bias: outcomes defined with and without screening-detected cases; sensitivity analysis on lead time and overdiagnosis.

## Outputs with uncertainty (specification only)
Population-level absolute risk by stratum over a stated horizon, with a calibrated interval (bootstrap or conformal), and a "model not applicable" flag when inputs fall outside the training support. No individual-level output is released.

## Release rule
No personal risk is produced before VALIDATED_EXTERNAL on the target population, with calibration, discrimination, subgroup performance and a harm and overdiagnosis analysis (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario generator only. Individual questions belong to a physician.

## Data needed
Cohort with childhood radiation records, BMI history, imaging-use data, and registry-linked thyroid cancer by size and stage; autopsy or surveillance data to calibrate the reservoir of indolent cancers.
