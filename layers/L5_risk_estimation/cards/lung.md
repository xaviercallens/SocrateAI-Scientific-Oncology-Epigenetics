Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: lung

Status reading: the manifest holds PRIOR for l5_risk_lung; this card's own reading is DESIGNED (specification with retrieved context, weaker than PRIOR). The PRIOR is not supported by this card at the repository's two-independent-source bar (see the repair note and the source tiers below). **Needs owner decision to lower l5_risk_lung to DESIGNED.** Until then read it as DESIGNED. This is a specification. No probability for a person is produced by this repository, and none is produced before VALIDATED_EXTERNAL on the target population (policy rule 4).

> Repair note r1: the manifest status of l5_risk_lung is PRIOR with 4 PMID or DOI entries, of which 3 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Whether any of the independent entries describes a prediction model is stated in section 5 of this card; where it does not, read the status as prior art on risk factors only.

## 1. Target and population
Outcome: incident lung cancer (by histology where possible) over 5 and 6 to 10 years, with death from other causes as a competing event. Population: adults with a smoking history in registry-linked cohorts; a separate stream for never smokers. First outputs: population strata.

## 2. Candidate inputs
| Group | Candidates | Tier |
|---|---|---|
| Demographic | age, sex, ethnic group, education | PLCOm2012 uses such terms; details recalled [X]; model validated on PLCO data, PMID:23425165 [L] |
| Smoking | pack-years, duration, intensity, years since quitting | [L] PMID:33687470 (eligibility), PMID:38319658 (cessation HR 0.58 for lung) |
| Clinical | prior lung disease, personal cancer history, body mass index, family history of lung cancer | recalled [X] |
| Exposure | air pollution, radon, occupational agents, second-hand smoke | pollution relates to mutational burden in never smokers [L] PMID:40604281; radon and occupation recalled [X] |
| Imaging | nodule features, emphysema score, AI-derived nodule risk | recalled, unretrieved [X] |
| Biomarkers | cfDNA fragmentome score | [L] PMID:38829053 (case-control validation, no incidence cohort) |
| Genetic | polygenic score for lung cancer | recalled, unretrieved [X] |

## 3. Published models, as retrieved (not validated for this repository)
| Model | Status as retrieved | Source |
|---|---|---|
| PLCOm2012 | developed and validated in 80,375 ever-smokers of the PLCO trial; AUC 0.803 development, 0.797 validation; better sensitivity than NLST criteria at equal specificity; application to the NLST showed no change in screening effect by risk | [L] PMID:23425165, abstract only |
| 25 lung risk models | AUC 0.57-0.879; 11 epidemiological only; 8 articles on the two-stage clonal expansion model; PLCOm2012 and the Hoggart model performed best; few validations studied thresholds | [L] PMID:26712102, abstract only |
| Brock, LCRAT, Bach, Liverpool Lung Project and others by name | recalled, unretrieved | [X] |

The two-stage clonal expansion model is listed among published lung approaches in PMID:26712102, so the layer-2 engine has precedent here.

## 4. Proposed model class
1. Baseline: absolute-risk model (cause-specific hazards, competing death) with registry rates by age and sex.
2. Mechanistic backbone: two-stage clonal expansion with tobacco acting on r and g and a decay after quitting. Failure mode recorded in this repository: a single pool of clones removed after the exposure ends does not reproduce published excess-decay curves (C-071).
3. Challengers: penalised Cox, gradient-boosted survival, deep survival on CT features; conformal intervals.
4. Separate never-smoker model with pollution and genetic inputs.

## 5. Validation requirements
| Requirement | Rule |
|---|---|
| Calibration | slope and expected over observed ratio by decile, per smoking stratum |
| Discrimination | AUC with interval against the pack-year and age baseline |
| Subgroups | sex, ethnic group, never smokers, histology |
| External | an independent cohort (for example a screening trial against a population cohort) and a temporal split; human reviewer other than the author in the ledger |
| Decision curve | net benefit of imaging eligibility, with false positives and overdiagnosis at equal weight (96.4% of positive NLST screens were false positives [L] PMID:21714641) |
| Reporting | TRIPOD+AI |

## 6. Outputs with uncertainty
Stratum-level absolute risk at 5 and 10 years with prediction intervals; calibration and subgroup tables. Tier X until a ledger row exists.

## 7. Data needed
Cohort with smoking history, exposures, imaging, biomarkers and incident lung cancer by histology; never-smoker cohorts with exposure measures; an independent external cohort.

## 8. Explicit statement
No personal risk is produced before VALIDATED_EXTERNAL. The models above are prior art, not validated here.

## 9. Sources retrieved in this run
PMID:23425165, 26712102, 33687470, 38319658, 40604281, 38829053, 21714641. Abstract-only reading.
