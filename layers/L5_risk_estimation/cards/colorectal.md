Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: colorectal

Status reading: the manifest holds PRIOR for l5_risk_colorectal; this card's own reading is DESIGNED (specification with retrieved context, weaker than PRIOR). The PRIOR is not supported by this card at the repository's two-independent-source bar (see the repair note and the source tiers below). **Needs owner decision to lower l5_risk_colorectal to DESIGNED.** Until then read it as DESIGNED. This is a specification. No model exists in this repository that outputs a probability for a person, and none is produced before VALIDATED_EXTERNAL on the target population (policy rule 4).

> Repair note r1: the manifest status of l5_risk_colorectal is PRIOR with 3 PMID or DOI entries, of which 3 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Whether any of the independent entries describes a prediction model is stated in section 5 of this card; where it does not, read the status as prior art on risk factors only.

## 1. Target and population
Outcome: incident colorectal cancer (invasive), possibly split by colon and rectum, over a stated horizon (for example 5 and 10 years), competing death handled explicitly. Population: asymptomatic adults in a defined registry-linked cohort. Output level in the first versions: population strata, not persons.

## 2. Candidate inputs
| Group | Candidates | Tier of the link to risk |
|---|---|---|
| Demographic | age, sex | [L] age and sex alone are enough for the simplest published models (PMID:26464100) |
| Anthropometric and lifestyle | body mass index, smoking, alcohol, diet, inactivity | [L] listed as attributable factors, PMID:29160902; smoking cessation HR 0.80 for colorectal, PMID:38319658 |
| Family and clinical | family history of colorectal cancer, prior adenoma, inflammatory bowel disease, known hereditary syndrome | family history is one of two three-variable models that validated acceptably, PMID:26464100 [L]; the rest recalled [X] |
| Genetic | common-variant polygenic score; high-penetrance variants | [L] PMID:31292139: AUROC 0.56-0.57 for SNPs alone, 0.61-0.63 with other factors; addition of SNPs raises AUROC by 0.01 to 0.06 |
| Biomarkers | FIT haemoglobin value, blood or stool markers | recalled, unretrieved as predictors [X] |
| Screening history | colonoscopy and polypectomy dates | needed to separate biology from detection; in this repository the age 50-54 jump shows why (C-084) |

## 3. Published models, as retrieved (not validated for this repository)
| Model family | Validation status as retrieved | Source |
|---|---|---|
| 52 risk models for CRC in asymptomatic people | half acceptable to good discrimination (AUROC above 0.7) in derivation where reported; calibration reported for 21 of them; in external validation 10 models had AUROC 0.71-0.78, including two with three variables (age, sex, BMI; age, sex, family history) | [L] PMID:26464100, abstract only |
| 29 models with common genetic variants | external or split-sample AUROC 0.56-0.70 depending on variables and age; calibration reported for 4; need validation and calibration studies | [L] PMID:31292139, abstract only |
| 12 CpG-methylation prognostic models | prognosis, not incidence: AUC 0.53-0.62 externally, poor calibration | [L] PMID:37952858 (out of scope for incidence, listed for the epigenetic route) |

Named individual models (for example QCancer, Colorectal Cancer Risk Assessment Tool) are recalled, unretrieved; not described here [X].

## 4. Proposed model class (from the l5_methods_stack)
1. Baseline: discrete-time or Cox model with age as the time scale, competing risk for death, population baseline from registry incidence (l5_population_baseline).
2. Mechanistic prior: the layer-2 two-stage clonal engine (C-085) as the age-dependence, with factor multipliers on r or g estimated from cohorts. Failure mode: it does not model screening or adenoma removal; its consistency with trial data is not separated from simple constant effects (C-085, C-088, C-089).
3. Challenger: penalised Cox and gradient-boosted survival, with a declared complexity budget; conformal intervals for uncertainty.
4. Causal inputs where possible: Mendelian randomisation estimates as priors for exposure effects (C-066 gives a null contrast between immune-control groups, a negative result).

## 5. Validation requirements (before any release)
| Requirement | Rule |
|---|---|
| Calibration | calibration slope and expected over observed ratio by risk decile, with intervals; recalibration stated |
| Discrimination | C-index or AUROC with interval, time-dependent for the horizon; compared with the age-sex-family-history baseline |
| Subgroups | by sex, age band, colon versus rectum, ethnic group, screening status |
| External | independent cohort and a temporal split; a human reviewer other than the author recorded in the ledger |
| Decision curve | net benefit over thresholds, with harms of colonoscopy at equal weight |
| Reporting | TRIPOD+AI checklist |

## 6. Outputs, with uncertainty
Stratum-level absolute risk with prediction interval; calibration plot; subgroup table. Tier of any figure: X until a ledger row exists.

## 7. Data needed
Cohort with baseline exposures, family history, screening history and incident colorectal cancer by subsite; registry incidence by age and sex; at least one external cohort in a different screening regime. See next data request in the updates file.

## 8. Explicit statement
No personal risk is produced before VALIDATED_EXTERNAL. Published models named above are cited as prior art and are not presented as validated for this repository.

## 9. Sources retrieved in this run
PMID:26464100, 31292139, 37952858, 29160902, 38319658. Abstract-only reading.
