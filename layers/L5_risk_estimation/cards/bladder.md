Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: bladder

No personal risk is produced before VALIDATED_EXTERNAL on the target population (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario only.

## Target and population
Incident urothelial carcinoma of the bladder, separated into non-muscle-invasive and muscle-invasive disease; adults, higher-exposure groups included (smokers, certain occupations). A second model type, recurrence and progression after a first tumour, is outside this card.

## Candidate inputs
| Group | Candidates | Tier and source |
|---|---|---|
| Smoking | pack-years, duration since cessation | OR 3.32 (2.28-4.82) in highest pack-year quartile; PAF 51% [L, PMID:15554606, abstract only] |
| Occupation | mineral and cutting oils, asbestos, benzidine, construction and metal work | [L] PMID:15554606, PMID:20424618 |
| Diet and other | heavy coffee | OR 1.77 in men, confounding possible [L, PMID:15554606] |
| Anthropometric | BMI | [L] PMID:37139871 |
| Biomarkers | urinary methylation panels (SALL3, PENK, ZNF154, VIM, POU4F2) | diagnostic accuracy only, not prediction of future cancer [L, PMID:38897871] |
| Genetic | polygenic scores, germline | recalled, unretrieved [X] |

## Existing published models
No bladder-cancer incidence risk model was retrieved in this run. Models recalled from memory (smoking and occupation scores) are unretrieved, tier X, and not presented as validated.

## Proposed model class
1. Baseline age- and sex-specific registry hazard (l5_population_baseline).
2. Cumulative-exposure model: hazard as function of pack-years and occupational exposure with latency kernel (biologically motivated, parameters from l2_bladder), with cause-specific competing mortality, since smokers have high competing risk.
3. Penalised Cox and gradient boosting for comparison; Bayesian hierarchical for sparse occupational strata.
4. Prediagnostic urine marker trajectories as a later extension.
Failure modes: self-reported exposure misclassification (stated limitation of PMID:15554606); smoking confounding of coffee; competing mortality.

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
Population-level absolute-risk tables by smoking and occupation stratum with intervals. No person-level figure.

## Data needed
Prospective cohorts with detailed smoking histories, job-exposure matrices, and prediagnostic urine or blood with registry-linked bladder outcomes by invasiveness.

## Sources retrieved in this run
PMID:15554606, 20424618, 37139871, 38897871. Abstract-only.
