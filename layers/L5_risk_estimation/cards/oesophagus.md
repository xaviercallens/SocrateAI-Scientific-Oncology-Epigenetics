Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Oesophagus: risk-model card specification, layer 5

Slot: l5_risk_oesophagus. A specification. No personal risk is produced before VALIDATED_EXTERNAL. Written for EAC with BE as intermediate state; ESCC would need its own card once exposure data are retrieved.

## 1. Candidate inputs

| Group | Inputs | Basis |
|---|---|---|
| Reflux | symptom frequency (weekly or more) | OR 3.56 for BE, PMID:40040340 |
| Lifestyle | smoking, alcohol, BMI | PMID:40040340 |
| Demographic | age, sex | PMID:40040340 |
| Precursor state | BE present or absent, segment length, dysplasia grade | PMID:31421077 |
| Medicines | acid suppression, associated with fewer progressions to HGD or EAC (OR 0.47) | PMID:33575855 |
| Genetic | family history, polygenic scores | not retrieved [X] |
| Molecular | cell-sampling biomarkers (TFF3 and others) | PMID:30075763 (design only) |

## 2. Published models, as retrieved

No named oesophageal cancer risk model with validation was retrieved in this run. What was retrieved are risk-factor effect sizes and progression rates that would parameterise one:

| Component | Estimate | Source |
|---|---|---|
| BE odds ratios by factor | reflux 3.56, smoking 1.41, alcohol 1.37, male 1.36, obesity 1.23 | PMID:40040340 |
| EAC odds ratio for smoking | 2.15 (1.85-2.43) | PMID:40040340 |
| Progression in BE-IND | HGD or EAC 1.5 per 100 person-years; EAC 0.6 per 100 person-years | PMID:31421077 |
| PPI use and progression | OR 0.47 (0.32-0.71) | PMID:33575855 |

Named published models (for example for BE detection from questionnaire data) are recalled, unretrieved and are not listed. The slot status is DESIGNED, not PRIOR.

## 3. Proposed model class

- Three-state multistate model (no BE, BE, EAC) with competing death, exposures on the first transition, dysplasia grade on the second; fits the layer-1 three-state extension in the layer-2 card.
- Penalised logistic or Cox for BE presence as an enrichment step for testing; challengers gradient boosting.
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

Probability of BE in a stratum; absolute EAC risk over 5 and 10 years, with intervals; the share of EAC cases expected outside the BE reservoir (the abstract says over 90 % have no prior BE).

## 5. Data needed

Population cohort with reflux history, lifestyle and endoscopy with histology, plus long follow-up for EAC; BEST3 results; ESCC cohorts in high-incidence areas.

## 6. Issues to resolve in design

- BE is only found by testing, so BE prevalence is biased by who is tested.
- Acid suppression is given for reflux, which is itself a risk factor (confounding by indication).
- The two histologies must not be pooled.

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 40040340 | 10.1002/cnr2.70168 | risk factors meta-analysis; abstract only | L |
| 31421077 | 10.1016/j.gie.2019.07.037 | BE-IND progression; abstract only | L |
| 33575855 | 10.1007/s00432-021-03544-3 | PPI meta-analysis; abstract only | L |
| 30075763 | 10.1186/s12885-018-4664-3 | BEST3 protocol; abstract only | L |
