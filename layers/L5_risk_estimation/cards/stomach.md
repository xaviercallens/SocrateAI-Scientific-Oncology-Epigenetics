Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Stomach: risk-model card specification, layer 5

Slot: l5_risk_stomach. A specification. No personal risk is produced before VALIDATED_EXTERNAL.

## 1. Candidate inputs

| Group | Inputs | Basis |
|---|---|---|
| Infection | H. pylori status, eradication history | PMID:32205420 |
| Precursor state | atrophic gastritis, intestinal metaplasia, dysplasia, extent and histology | PMID:40072510 |
| Demographic and ancestry | age, sex, region of birth, migrant generation (US incidence varies 2- to 13-fold by group) | PMID:40072510 |
| Family history and germline | not retrieved; recalled, unretrieved [X] | none |
| Lifestyle and diet | smoking, alcohol, salt intake: recalled, unretrieved [X] | none |
| Biomarkers | serum pepsinogens, H. pylori serology: recalled, unretrieved [X] | none |
| Tumour molecular type | EBV, microsatellite instability (relevant to prognosis models, not incidence) | PMID:25079317 |

## 2. Published models, as retrieved

No gastric-cancer incidence (primary-risk) model was retrieved by name in this run. A listing in docs/MODELE-DUAL.md line 179 points to a consensus paper on risk-based starting age for gastric screening; it was not retrieved (tier X). The retrieved models answer other questions:

| Model | Question | Reported performance | Status |
|---|---|---|---|
| Multimodal Risk Stratification Assessment (clinical, radiomic, pathomic) | recurrence after surgery for locally advanced cancer, 1,580 patients | AUC 0.903 training, 0.902 internal, 0.884 to 0.889 external | internal, external, prospective and public-data validation per abstract (PMID:40944934); prognosis, not incidence |
| BEST-J score | bleeding after endoscopic submucosal dissection, 8,291 derivation and 2,029 external patients | external c-statistic 0.70 (0.64-0.76); calibration slope 1.01 | external validation (PMID:32499390); a harm model usable in layer 6 |

These are not evidence that a gastric incidence model works. They show that external validation with calibration is feasible in this field.

## 3. Proposed model class

- Multistate model: infected or not, atrophy, metaplasia, dysplasia, cancer, with competing death; transition rates carry the exposures (this is the natural place for the layer-1 r, g and rho).
- Penalised Cox on baseline covariates as a transparent comparator; gradient boosting or deep survival on routine and endoscopic data as challengers; image-based features from endoscopy through a deep model with calibration checks.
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

Absolute risk over 5 and 10 years at stratum level; transition-probability matrices for the premalignant states with credible intervals; stratified by region and migrant group.

## 5. Data needed

Population cohorts with H. pylori status and serial endoscopy with histology plus incident cancer, from a high-incidence country and a low-incidence country with migrant groups; at least two independent sources.

## 6. Issues to resolve in design

- Screening in some countries changes detection, so labels depend on the screening regime.
- Eradication changes the risk trajectory; the model has to carry treatment as a time-varying covariate.
- Cardia and non-cardia cancers need separate models [X].

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 40944934 | 10.1002/advs.202508190 | recurrence multimodal model; abstract only | L |
| 32499390 | 10.1136/gutjnl-2019-319926 | BEST-J; abstract only | L |
| 40072510 | 10.14309/ajg.0000000000003350 | ACG guideline; abstract only | L |
| 32205420 | 10.1136/gutjnl-2020-320839 | H. pylori meta-analysis; abstract only | L |
| 25079317 | 10.1038/nature13480 | TCGA; abstract only | L |
