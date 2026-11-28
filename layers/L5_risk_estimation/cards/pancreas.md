Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Pancreas: risk-model card specification, layer 5

> Repair note r1: the manifest status of l5_risk_pancreas is PRIOR with 7 PMID or DOI entries, of which 5 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Read the status as prior art on risk factors and models only where section text says a prediction model was retrieved.

Slot: l5_risk_pancreas. This is a specification. No model is fitted and no personal risk is produced before VALIDATED_EXTERNAL.

## 1. Candidate inputs

| Group | Inputs | Basis |
|---|---|---|
| Established | age, sex, current and former smoking with years since quitting, excess weight, diabetes (especially new-onset after 50), chronic pancreatitis, gallstone disease | PMID:30347287, PMID:12888824, PMID:26684857, PMID:40722803 |
| Family and genetic | family history, germline carrier status for high-risk genes, polygenic score | consensus eligibility in PMID:31672839; polygenic scores not retrieved [X] |
| Routine clinical data | diagnoses and visit patterns from health records, 87 features in one model | PMID:38007948 |
| Biomarkers | CA19-9 and panels as late-stage covariates, not as risk factors | PMID:36969742 |
| Imaging | pancreatic steatosis, cysts, prediagnostic CT radiomics | PMID:40722803 |

## 2. Published models, as retrieved (none validated for this repository)

| Model | Design | Reported performance | Validation status in the source |
|---|---|---|---|
| Prism (neural net PrismNN and logistic PrismLR) | US federated EHR, 55 organisations, 35,387 cases, 1,500,081 controls, age 40 or more, risk 6-18 months before diagnosis | AUC 0.826 (0.824-0.828) and 0.800 (0.798-0.802); internal-external AUC 0.740 by location, 0.828 by race, 0.789 by time; at SIR 5.10, sensitivity 35.9 %, specificity 95.3 % | internal-external validation by location, race and time (PMID:38007948); no prospective deployment in the abstract |
| Boston EHR model (L2-regularised logistic regression, neural net) | two hospitals, 594 training cases, validated on 408 cases and 160,185 controls | AUC 0.71 (0.67-0.76) training and 0.68 (0.65-0.71) validation at 365 days; hand-selected baseline AUC 0.55; flags 2,692 of 156,485, containing 25 cases | external validation on a second hospital database (PMID:33278770) |
| Systematic review of 30 ML studies on EHR | 169,149 cases | C-index 0.57 to 1.0; missing data under-reported; few used explainable AI or exclusion windows | appraisal with a risk-of-bias tool (PMID:38752654) |
| Oncoformer (transformer on EHR plus chest X-ray, pan-cancer) | 3.67 million people in China, external check in UK Biobank | future cancer up to 1 year ahead AUROC 0.869 (all cancers pooled; not pancreas-specific) | external cohorts per abstract (PMID:42508404); only the abstract was read |

Reading: discrimination at 6 to 12 months before diagnosis is moderate; screening-grade sensitivity at high specificity is low (35.9 % at 95.3 %). None of these numbers transfers to another population without a local validation.

## 3. Proposed model class (from the layer-5 methods stack, slot l5_methods_stack)

- Primary: competing-risk survival model (cause-specific hazards or Fine-Gray) with penalised Cox as the transparent baseline.
- Secondary: gradient boosting or deep survival on routine data, compared on the same split.
- Mechanistic link: a layer-1 two-stage clonal prior for age dependence, with exposure effects entering r and g (hybrid scaffold, slot l1_ml_hybrid_scaffold). Whether this beats the statistical baseline is an open question; earlier tests in this programme found that a formula without biology ranked people as well as the biological model (docs/MODELE-BIOLOGIQUE.md).
- Uncertainty: conformal intervals around absolute risk over a stated horizon.

## Validation requirements (all must pass before any status above PRIOR)

| Requirement | Specification |
|---|---|
| Calibration | calibration slope and intercept, calibration-in-the-large, flexible calibration curve, by decile and by subgroup |
| Discrimination | time-dependent AUC and C-index with confidence intervals, reported with the number of events |
| Subgroups | by sex, age band, ancestry or ethnicity group, deprivation, and by data source; fairness gaps reported, not averaged away |
| External validation | an independent cohort not used in fitting, in a different setting or country, rule frozen before reading |
| Temporal validation | later calendar window than training |
| Decision curve | net benefit over a stated range of thresholds, against treat-none and treat-all, with harms of the downstream test and of overdiagnosis stated |
| Reporting | TRIPOD+AI checklist, with the layers/L5_risk_estimation validation card path in the slot |
| Competing risks | death from other causes handled explicitly |

No personal risk is produced before VALIDATED_EXTERNAL on the target population, with a human reviewer other than the author recorded in the ledger (layers/POLICY.md, rule 4). Before that, every output is a population-level scenario or a specification.

## 4. Outputs with uncertainty (specified, not produced)

Absolute risk over a 5-year and a 10-year horizon at population-stratum level, with an interval, plus the competing-risk-adjusted version. Stratum-level scenarios only until validated.

## 5. Data needed

Cohort with exposures, family history, germline status, diabetes onset date, health-record history, banked blood, and incident PDAC with histology; at least two independent sources; event counts sufficient for the number of predictors (the Boston model used 594 cases, Prism 35,387).

## 6. Issues to resolve in design

- The prediction window and the exclusion window before diagnosis (early symptoms leak into features such as new diabetes or pain).
- Detection bias: people with more health contact have more diagnoses recorded.
- Who the model is for: the Prism abstract notes that about 10 % of PDAC cases fall under current inherited-predisposition screening eligibility.

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 38007948 | 10.1016/j.ebiom.2023.104888 | Prism; abstract only | L |
| 33278770 | 10.1016/j.ejca.2020.10.019 | Boston EHR model; abstract only | L |
| 38752654 | 10.14309/ajg.0000000000002870 | ML systematic review; abstract only | L |
| 42508404 | 10.1016/j.cell.2026.07.009 | Oncoformer, pan-cancer; abstract only | L |
| 30347287 | 10.1016/j.ejca.2018.09.007 | smoking; abstract only | L |
| 12888824 | 10.1038/sj.bjc.6601140 | obesity; abstract only | L |
| 26684857 | 10.1097/MPA.0000000000000502 | gallstones; abstract only | L |
| 36969742 | 10.1158/2767-9764.CRC-22-0190 | biomarkers; abstract only | L |
| 31672839 | 10.1136/gutjnl-2019-319352 | CAPS; abstract only | L |
| 40722803 | 10.3390/biomedicines13071733 | early detection review; abstract only | L |
