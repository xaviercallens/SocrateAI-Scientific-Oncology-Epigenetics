Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: prostate

Status reading: the manifest holds PRIOR for l5_risk_prostate. Basis: two retrieved prediction-model sources recorded in `layers/L5_risk_estimation/BASELINES.md` (PMID:40202133, an external validation of Stockholm3 and four calculators for biopsy outcome; PMID:33337340, a single-centre validation of two calculator apps), abstract only, tier L, plus the polygenic meta-analysis below. Neither is an incidence model for unscreened men, so the PRIOR is thin; **owner may lower l5_risk_prostate to DESIGNED.** This is a specification. No probability for a person is produced, and none before VALIDATED_EXTERNAL on the target population (policy rule 4).

## 1. Target and population
Outcome: incident clinically significant prostate cancer (grade group 2 or above, to be defined in the protocol) rather than any detected cancer, because detection is driven by PSA testing; secondary outcome: any prostate cancer and prostate-cancer death. Horizon: 5 and 10 years, competing death. Population: men in registry-linked cohorts with recorded PSA testing history.

## 2. Candidate inputs
| Group | Candidates | Tier |
|---|---|---|
| Demographic | age, ancestry | ancestry effects large in self-reported data (non-Hispanic Black x 1.87; association in self-reported cross-sectional survey data, confounded by care and screening; tier C covers the arithmetic of the fit, not the epidemiology) [C] C-040; ancestry-specific polygenic performance [L] PMID:35801699 |
| Family history | prostate cancer in a male relative | rate x 1.79 (association in self-reported survey data; tier C covers the arithmetic only) [C] C-040 |
| Genetic | polygenic score; inherited repair-gene variants (BRCA2 and others) | [L] PMID:35801699; variants recalled [X] |
| Biomarkers | PSA level and velocity, free to total PSA, kallikrein panels, Prostate Health Index | PSA screening trials in [L] PMID:22417251; the panels recalled [X] |
| Imaging | prostate MRI findings | [L] PMID:29552975 (diagnostic pathway) |
| Screening and biopsy history | dates, results | essential to separate detection from incidence; the repository detection factor M = 5.23 shows the size of this problem [C] C-040 |
| Lifestyle and clinical | body weight, diet, 5-alpha-reductase inhibitor exposure | recalled [X] |

## 3. Published models, as retrieved (not validated for this repository)
| Model | Status as retrieved | Source |
|---|---|---|
| Multi-ancestry polygenic risk score | meta-analysis within diverse populations: strong risk stratification in European, African ancestry and Hispanic men; odds ratio of the top decile falls with age; no discrimination between aggressive and non-aggressive; the authors call for a clinical study | [L] PMID:35801699, abstract only |
| PCPT v2, ERSPC-4, PBCG calculators and Stockholm3 | named in an external validation in a multiethnic biopsy cohort (outcome grade group 2 or above); the full model definitions were not retrieved | [L] PMID:40202133, abstract only, see `BASELINES.md` |
| ERSPC- and PCPT-derived calculator apps | single-centre transport validation, biopsy and prostatectomy outcomes | [L] PMID:33337340, abstract only |

## 4. Proposed model class
1. Baseline: absolute-risk model by age with registry incidence adjusted for calendar-year PSA use; competing death.
2. Mechanistic backbone: the layer-2 engine with a detection-era term (C-040 prototype); failure mode: the term mixes screening and survival and rests on 19 early diagnoses.
3. Grade-specific stream: clinically significant versus indolent disease modelled separately, since a polygenic score does not separate them (PMID:35801699).
4. Challengers: penalised Cox, gradient boosting on PSA trajectories and MRI features; conformal intervals.

## 5. Validation requirements
| Requirement | Rule |
|---|---|
| Calibration | by decile and ancestry; recalibration for local PSA practice |
| Discrimination | AUC or C-index for clinically significant disease against age and PSA baseline |
| Subgroups | ancestry, age band, family history, screening history |
| External | independent cohort in a different screening regime; temporal split; human reviewer other than the author in the ledger |
| Decision curve | net benefit with biopsy complications, overdiagnosis and treatment harms at equal weight (modelled harms per 1000 screened: about 1 sepsis admission, 3 men with pads, 25 with erectile dysfunction [L] PMID:30185521) |
| Reporting | TRIPOD+AI |

## 6. Outputs with uncertainty
Stratum-level absolute risk of clinically significant disease with prediction intervals; calibration and subgroup tables; tier X until a ledger row exists.

## 7. Data needed
Cohorts with PSA series, MRI, biopsy grade, family history, genetic data and incident and fatal disease; non-European ancestry cohorts; screening-era variation.

## 8. Explicit statement
No personal risk is produced before VALIDATED_EXTERNAL. The polygenic score above is prior art, not validated here, and the repository fit describes self-reported diagnoses in one survey.

## 9. Sources retrieved in this run
PMID:35801699, 22417251, 29552975, 30185521. Abstract-only reading. Few published prostate risk models were retrieved: this is a gap, listed in the updates file.
