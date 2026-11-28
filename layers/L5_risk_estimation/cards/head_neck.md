Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: head and neck (squamous cell carcinoma incidence)

Status reading: the manifest holds PRIOR for l5_risk_head_neck; this card's own reading is DESIGNED (specification with retrieved context, weaker than PRIOR). The PRIOR is not supported by this card at the repository's two-independent-source bar (see the repair note and the source tiers below). **Needs owner decision to lower l5_risk_head_neck to DESIGNED.** Until then read it as DESIGNED. This is a specification, not a model. Tiers: [L] cited and retrieved (abstract only), [X] unverified. Depends on l5_validation_framework, l5_population_baseline, l2_head_neck.

> Repair note r1: the manifest status of l5_risk_head_neck is PRIOR with 8 PMID or DOI entries, of which 3 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Whether any of the independent entries describes a prediction model is stated in section 5 of this card; where it does not, read the status as prior art on risk factors only.

## Target and population
Outcome: incident HNSCC by subsite (oral cavity, oropharynx, larynx, hypopharynx) with HPV status recorded for oropharyngeal cases; separate models for HPV-negative and HPV-positive disease. Competing event: death from other causes.

## Candidate inputs
| Input | Basis | Tier and source |
|---|---|---|
| Age, sex | strong sex gradient in the repository proxy (men/women 4.47) | [C] C-049 |
| Smoking (status, pack-years, years since quitting) | former versus current smokers RR 0.40; RR 0.47 per 10 years since quitting | [L] PMID:39122405 |
| Alcohol | leading risk factor | [L] PMID:42141200, 33243986 |
| HPV exposure (oral HPV, HPV-16 serology) | causal for a growing share of oropharyngeal cancer | [L] PMID:34312276, 38760499 |
| Oral hygiene indicators | modest inverse associations; PAF 8.9% for oral cavity cancer | [L] PMID:27234641 |
| Genetic and HLA factors | HLA frequency differences in HPV-driven HNSCC (small study) | [L] PMID:38192630 |
| Socioeconomic position | HPV-associated cancer incidence follows socioeconomic position | [L] PMID:38760499 |

## Existing published models
| Model or review | What was retrieved | Validation status as retrieved |
|---|---|---|
| IARC-ARCAGE case-control model, externally tested in UK Biobank | sociodemographic, smoking and alcohol predictors; development AUC 0.75 (95% CI 0.74 to 0.77), calibration slope 0.75; external AUC 0.62 (0.61 to 0.64) in 384,616 participants with 1,177 cases | [L] PMID:38850089 (abstract only); the authors call external performance acceptable; discrimination fell substantially; derived from a case-control study |
| Scoping review of HNC risk models | nine papers; all at high risk of bias (PROBAST), mainly in the analysis domain; insufficient methods reporting | [L] PMID:37721548 (abstract only) |
| Cox risk model for oral cancer incidence from the Kerala screening trial | used to show that screening efficiency rises with predicted risk | [L] PMID:33449824 (abstract only); derived and used within one trial, no external validation described |
No model is named as validated for this repository.

## Proposed model class
Subsite-specific absolute-risk models: registry baseline hazard times relative-risk terms (penalised Cox with competing risks), exposures entered as cumulative dose and time since cessation. HPV-positive oropharyngeal model uses birth cohort and HPV exposure indicators and is validated separately. Mechanistic link with l2_head_neck after FITTED. Declared failure modes: smoking and alcohol interact and are mis-measured; the HPV-positive subtype changes by birth cohort, so a pooled model drifts; case-control derivation biases calibration; the external AUC drop already seen warns of transportability limits.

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
Cohort with smoking and alcohol histories, oral hygiene, HPV serology or oral HPV, and registry-linked HNSCC by subsite and HPV status; enough events per subsite for separate calibration.
