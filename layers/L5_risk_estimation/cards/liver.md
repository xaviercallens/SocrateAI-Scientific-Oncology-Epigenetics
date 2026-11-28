Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Liver (HCC): risk-model card specification, layer 5

> Repair note r1: the manifest status of l5_risk_liver is PRIOR with 3 PMID or DOI entries, of which 2 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Two or fewer independent entries: the PRIOR rests on thin independent support; owner may lower it.

Slot: l5_risk_liver. A specification. No personal risk is produced before VALIDATED_EXTERNAL.

## 1. Candidate inputs

| Group | Inputs | Basis |
|---|---|---|
| Liver disease state | cirrhosis or fibrosis stage, platelet count, liver enzymes, liver stiffness | PMID:39834076, PMID:27729738 |
| Infection | HBV (DNA level, HBsAg level, genotype and core-promoter mutations in some scores), HCV, treatment and virological response | PMID:39834076, PMID:27729738 |
| Demographic | age, sex | PMID:31884726 |
| Metabolic and lifestyle | diabetes, obesity, NAFLD, smoking, alcohol, coffee | PMID:39834076 |
| Medicines | statins, aspirin, metformin, GLP-1 receptor agonists (protective associations), proton-pump inhibitors (adverse association) | PMID:39834076; confounding by indication likely [X] |
| Genetic | polygenic scores, family history | not retrieved [X] |

## 2. Published models, as retrieved (none validated for this repository)

| Model | Population | Reported performance | Status as retrieved |
|---|---|---|---|
| PAGE-B and modified PAGE-B | treated chronic hepatitis B, Caucasian and Asian | good predictability in all independent cohorts; negative predictive value 99 to 100 % for 5-year HCC in independent cohorts | external validation in independent cohorts per systematic review (PMID:31884726) |
| REACH-B, CU-HCC, GAG-HCC, LSM-HCC, REACH-Bm | mostly untreated Asian patients | derivation c-statistic 0.76 to 0.95; independent Asian cohorts 0.70 to 0.86, acceptable | externally validated in several cohorts; 12 scores for untreated and 7 for treated patients exist (PMID:31884726) |
| IPM, NGM-HCC, mREACH-B | chronic hepatitis B | scores with negative predictive value of 95 % or more, mostly derived in treatment-naive Asian patients | review of derivation and internal validation (PMID:27729738) |

The review of PMID:31884726 states that statistical associations may not be directly transferable to clinical practice. Models exist for hepatitis B patients. Models for cirrhosis of other etiologies and for NAFLD-related risk were not retrieved in this run.

## 3. Proposed model class

- Cause-specific or Fine-Gray competing-risk models with etiology-specific baseline hazards (liver death and transplant compete with HCC).
- Time-varying covariates (viral load, fibrosis score, treatment) through a landmark or joint model.
- Penalised Cox as baseline; gradient boosting or deep survival as challengers on the same split.
- Mechanistic prior from layer 1 with a fibrosis-stage state variable (see layer-2 liver card, section 6).
- Conformal intervals on absolute risk.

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

Absolute risk over 5 and 10 years at stratum level, with intervals; a low-risk stratum definition with its negative predictive value, reported with its confidence interval and its event count.

## 5. Data needed

Cohorts of cirrhosis, chronic hepatitis B and C, and metabolic liver disease with repeated measures and incident HCC; non-Asian and Asian cohorts; treated and untreated groups; at least two independent sources.

## 6. Issues to resolve in design

- Treatment changes risk over time, so a score built on untreated patients does not carry over to treated ones.
- Surveillance intensity affects detection of HCC and thus the labels.
- A negative-predictive-value claim depends on event counts; low-risk groups have few events.

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 31884726 | 10.1111/liv.14334 | review of HCC risk scores in hepatitis B; abstract only | L |
| 27729738 | 10.3748/wjg.v22.i37.8314 | review of prediction models in hepatitis B; abstract only | L |
| 39834076 | 10.1080/07853890.2025.2455539 | umbrella review; abstract only | L |
