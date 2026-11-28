Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: ovary

No personal risk is produced before VALIDATED_EXTERNAL on the target population (layers/POLICY.md rule 4). Until then this card is a specification and population-level scenario only.

## Target and population
Incident epithelial ovarian, tubal and peritoneal carcinoma, by histotype; women from age 40; competing risks: death, bilateral oophorectomy, hysterectomy with or without salpingectomy (these remove the organ at risk, so they act as censoring or competing events).

## Candidate inputs
| Group | Candidates | Tier and source |
|---|---|---|
| Reproductive and hormonal | parity, oral contraceptive use, tubal ligation, age at menarche | [L] PMID:19605513 (OR and AF by race; menarche only in white women), PMID:38548868 |
| Anthropometric | BMI | [L] PMID:37139871, PMID:30445141 |
| Exposure | asbestos | [L] PMID:38981677 (ecological AF 5.5%) |
| Family history, germline | breast or ovarian family history; BRCA and other germline variants; polygenic score | family history [L] PMID:19605513 (stronger in African American women); germline and polygenic recalled, unretrieved [X] |
| Surgical | prior salpingectomy | risk reduction about 80% in a systematic review [L, PMID:37672283] |
| Biomarkers | serial CA125 trajectory; ultrasound findings | [L] PMID:37183782 (screening performance) |

## Existing published models
None retrieved as incidence risk models in this run. The Risk of Ovarian Cancer Algorithm is a longitudinal CA125 screening rule, not a lifetime risk model [L, PMID:29490504]. BOADICEA and other multifactorial models are recalled, unretrieved [X]; none are presented as validated here.

## Proposed model class (from l5_methods_stack)
1. Baseline: age-specific registry hazard by histotype (l5_population_baseline).
2. Relative-risk model with competing risks (cause-specific Cox or Fine-Gray), penalised, inputs above, histotype-specific.
3. Multistate extension with a tubal-lesion state when STIC data exist (requires intake data).
4. Biomarker-trajectory joint model on UKCTOCS-type serial samples; failure mode: stage shift without mortality gain [L, PMID:33991479].
5. Conformal intervals for individual-level uncertainty.
Failure modes: low incidence (about 1.0% cumulative incidence over 16 years in UKCTOCS [L, PMID:33991479]) gives few events; histotype mixing; surgical removal as a hidden competing event.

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
Population-level scenario tables: absolute risk by stratum with prediction intervals and calibration plots. No number is returned for a named person.

## Data needed
Cohorts with reproductive history, surgery dates, germline results, serial samples and linked histotype-coded registry outcomes; UKCTOCS bioresource access request via layers/intake.

## Sources retrieved in this run
PMID:19605513, 38548868, 37139871, 30445141, 38981677, 37672283, 37183782, 29490504, 33991479. Abstract-only.
