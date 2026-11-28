Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: breast

Status reading: the manifest holds PRIOR for l5_risk_breast; this card's own reading is DESIGNED (specification with retrieved context, weaker than PRIOR). The PRIOR is not supported by this card at the repository's two-independent-source bar (see the repair note and the source tiers below). **Needs owner decision to lower l5_risk_breast to DESIGNED.** Until then read it as DESIGNED. This is a specification. No probability for a person is produced, and none before VALIDATED_EXTERNAL on the target population (policy rule 4).

> Repair note r1: the manifest status of l5_risk_breast is PRIOR with 4 PMID or DOI entries, of which 3 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Whether any of the independent entries describes a prediction model is stated in section 5 of this card; where it does not, read the status as prior art on risk factors only.

## 1. Target and population
Outcome: incident invasive breast cancer, split by ER status where data allow, at 5 years and 10 years, with competing death. Population: women in registry-linked cohorts, with a separate stratum for BRCA1 and BRCA2 carriers. First outputs: population strata.

## 2. Candidate inputs
| Group | Candidates | Tier |
|---|---|---|
| Demographic | age, ethnic group | BOADICEA adaptation shows predicted risks differ by ethnic group in the UK [L] PMID:40676226 |
| Reproductive and hormonal | age at menarche, parity, age at first birth, menopause, hormone therapy | in the model families below [L] PMID:38834293; individual effect sizes recalled [X] |
| Lifestyle and anthropometric | alcohol, body mass index, physical activity | [L] PMID:24205296 (mediation decomposition), PMID:38834293 (inputs in the model) |
| Family history and genetics | first-degree relatives, BRCA1 and BRCA2 pathogenic variants, other genes, PRS313 | [L] PMID:30554720, PMID:38834293 |
| Imaging | mammographic density, prior screening | recalled [X] |
| Biomarkers | none established for incidence in the retrieved material | gap |

## 3. Published models, as retrieved (not validated for this repository)
| Model | Status as retrieved | Source |
|---|---|---|
| BOADICEA (in CanRisk) | prospective validation in 2,979 BRCA1 and BRCA2 carriers (209 incident cases): well calibrated (E/O 1.07, 0.92-1.24), C-index 0.70 (0.67-0.74), AUC 0.79 (0.76-0.82) for 5-year risk with all factors; validated in carriers only | [L] PMID:38834293, abstract only |
| BOADICEA ethnicity-specific update | derived for five UK ethnic groups; average predicted absolute risks smaller in non-White groups; the authors state that prospective validation is still required | [L] PMID:40676226 |
| PRS313 | validated in 10 prospective studies and UK Biobank (3,215 incident cancers): OR 1.61 per SD, AUC 0.630, calibrated; European ancestry; incorporated in BOADICEA and CanRisk | [L] PMID:30554720, PMID:40974665 |
| Gail, Tyrer-Cuzick (IBIS), BCSC and comparisons between them | recalled, unretrieved (the comparison search returned nothing) | [X] |

## 4. Proposed model class
1. Baseline: absolute-risk framework with age-specific registry incidence, competing mortality, and relative-risk terms for inputs (as in the model families above).
2. Subtype stream: separate ER-positive and ER-negative cause-specific hazards, since risk factors and prevention response differ (PMID:25497694).
3. Genetic layer: PRS as a multiplicative term, with ancestry-specific calibration.
4. Challengers: penalised Cox, gradient boosting with mammographic density and image features; conformal prediction. Mechanistic layer-2 engine is not usable yet (no breast fit; see the L2 card).

## 5. Validation requirements
| Requirement | Rule |
|---|---|
| Calibration | expected over observed by decile and by ancestry group; slope |
| Discrimination | AUC and C-index with intervals, against age and family history baseline |
| Subgroups | ER status, menopausal status, ancestry, BRCA status, density |
| External | independent prospective cohort and temporal split; human reviewer other than the author in the ledger |
| Decision curve | net benefit over risk thresholds including overdiagnosis and false-positive harms (7.0% 10-year false-positive biopsy risk at annual screening from 40 [L] PMID:26501537) |
| Reporting | TRIPOD+AI |

## 6. Outputs with uncertainty
Stratum-level absolute risk with prediction interval; calibration and subgroup tables; tier X until a ledger row exists.

## 7. Data needed
Prospective cohorts with reproductive, hormonal, lifestyle, density, genetic data and incident cancers by ER status; non-European ancestry cohorts; screening history.

## 8. Explicit statement
No personal risk is produced before VALIDATED_EXTERNAL. BOADICEA, PRS313 and the models above are prior art, not validated here, and the BOADICEA validation retrieved concerns BRCA carriers only.

## 9. Sources retrieved in this run
PMID:38834293, 40676226, 30554720, 40974665, 24205296, 25497694, 26501537. Abstract-only reading.
