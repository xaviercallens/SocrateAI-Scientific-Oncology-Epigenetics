Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: endometrium

> Repair note r1: the manifest status of l5_risk_endometrium is PRIOR with 4 PMID or DOI entries, of which 2 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Two or fewer independent entries: the PRIOR rests on thin independent support; owner may lower it.

No personal risk is produced before VALIDATED_EXTERNAL on the target population (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario only.

## Target and population
Incident endometrial carcinoma in women with a uterus; postmenopausal focus (published models use women aged 45-85). Competing events: hysterectomy for other reasons (removes the organ at risk), death.

## Candidate inputs
| Group | Candidates | Tier and source |
|---|---|---|
| Anthropometric | BMI (RR 1.59 per 5 kg/m2 in women), waist-to-hip ratio | [L] PMID:18280327, PMID:30387875 |
| Reproductive and hormonal | parity, menopausal hormone use, age at menarche and menopause | graded in the umbrella review of 53 factors, 171 meta-analyses; only three graded strong [L, PMID:30387875, abstract] |
| Medical | diabetes and others | in the same umbrella review; item-level grades not read |
| Genetic | polygenic risk scores; Lynch syndrome | genetic factors added modest discrimination [L, PMID:36688725]; Lynch recalled, unretrieved [X] |
| Molecular class (for prognostic, not incidence, use) | POLE, MMR, p53, NSMP | [L] PMID:28061006 |

## Existing published models (validation status as retrieved)
| Model | Development | External validation | Source |
|---|---|---|---|
| E2C2 epidemiologic and genetic-augmented endometrial risk models | 19 case-control studies, postmenopausal White women 45-85; relative risks combined with age-specific incidence | NHS, NHS II, PLCO: AUC 0.64-0.69 (epidemiologic); genetic factors modest (PLCO 0.64 to 0.66); E/O 1.09 and 1.04 in NHS II and PLCO, 0.55 in NHS | [L] PMID:36688725, abstract only; White women only, not validated for this repository |
| ENDORISK (Bayesian network, machine learning) | prognosis after diagnosis: lymph node metastasis, 5-year disease-specific survival | one retrospective Czech cohort (n=425): AUC 0.84 and 0.86 | [L] PMID:35992828, abstract only; prognostic, not an incidence model |

## Proposed model class
1. Absolute-risk model in the E2C2 form: relative risks times age-specific incidence, with the hysterectomy competing event handled explicitly (competing-risk hazards).
2. Penalised Cox or gradient-boosted survival with calibration by recalibration to local registries; failure mode shown by the NHS miscalibration (E/O 0.55).
3. Bayesian hierarchical partial pooling across cohorts and ancestry groups to address the White-only development population.
4. Prognostic arm kept separate: molecular class and ENDORISK-like inputs.

## Validation requirements
| Requirement | Specification |
|---|---|
| Calibration | calibration slope and intercept, expected-to-observed ratio overall and by age band; the endometrial consortium model showed E/O 0.55 in one external cohort and 1.04-1.09 in two others, so calibration must be reported per cohort [L, PMID:36688725] |
| Discrimination | AUC or C-index with CI; report against the age-only baseline from l5_population_baseline |
| Subgroup and fairness | by ancestry, age, socioeconomic group, and by histotype or molecular class |
| External validation | independent cohort not used in the fit; temporal and geographic splits |
| Decision-curve | net benefit over plausible thresholds, with harms of false positives written into the threshold |
| Reporting | TRIPOD+AI checklist; the validation card of l5_validation_framework

## Outputs with uncertainty
Population-level absolute-risk tables by BMI, age and reproductive strata with intervals. No person-level figure.

## Data needed
Multi-ancestry cohorts with BMI trajectories, hormone use, hysterectomy dates and molecular class; recalibration data for each registry.

## Sources retrieved in this run
PMID:36688725, 35992828, 18280327, 30387875, 28061006. Abstract-only.
