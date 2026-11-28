# Validation framework for layer 5

Drafted 2026-11-28 by a language model, not reviewed by a human.

Rule: no risk output is released without a passed validation card (manifest slot `l5_validation_framework`). The gate below implements policy rule 4. Sources are listed with tiers at the end; all were retrieved 2026-11-28 and read as abstracts only.

## 1. Reporting and bias appraisal
- Every model is reported against TRIPOD+AI (S1) and appraised with PROBAST+AI (S2): participants, predictors, outcome, analysis, for risk of bias and applicability.
- Report development and validation separately; state the intended use and the population.
- Share code and synthetic fixtures; never row-level personal data (policy rule 7).

## 2. Sample size
- Plan the validation set before looking: precision of the calibration slope, of the observed-to-expected ratio and of the C statistic, using the simulation-based approach for time-to-event outcomes in S3.
- Precision must hold in the risk range that matters for the stated question, not only overall.

## 3. Calibration (the first thing checked)
- Report calibration-in-the-large (intercept or O/E), calibration slope, and a flexible calibration curve with intervals (S4 argues calibration is neglected and that flexible curves are needed).
- Slope below 1 signals over-confident predictions; intercept shifts signal a wrong baseline for the population. Both are visible in the synthetic sketch `sim/layers_l5_calibration_sketch.py` (over-confident model: slope far below 1; drifted baseline: intercept far from 0).
- Time-to-event: use pseudo-observations or inverse-probability-of-censoring weights; state the horizon.
- Brier score and scaled Brier as an overall measure; never alone.

## 4. Discrimination
- C statistic or time-dependent AUC with intervals. It ranks; it does not say the numbers are right. A model with good discrimination and bad calibration fails the gate.

## 5. Clinical or public-health usefulness
- Decision-curve analysis (S5): net benefit across a stated range of thresholds, against treat-all and treat-none, with the threshold range justified by harms (see section 8). Accuracy measures alone do not address consequences (S5 abstract).
- For population scenarios, replace thresholds by programme-level counts: extra detections, false alarms, overdiagnosis.

## 6. Subgroup and fairness checks
Per age band, sex, genetic ancestry or recorded ethnicity, deprivation, country or site, screening exposure:
- n and events, slope, O/E, C statistic, net benefit.
- Report gaps; no pooling of strata that differ. For polygenic components, per-ancestry performance is mandatory (S6).
- Missing subgroup data is stated as a limitation and blocks a claim of fairness for that group.

## 7. Internal, temporal and external validation
| level | design | what it shows |
|---|---|---|
| internal | bootstrap optimism correction or nested cross-validation | overfitting in development data |
| temporal | train before date D, test after, rule frozen first | stability across period, screening changes |
| external, geographic or site | independent cohort, not used in any fit | transportability |
| external, target population | cohort of the population named in the card | the only level that counts for the gate |
External validation means different people, ideally different sites and period, with no tuning on them. Any re-tuning turns it into development data.

## 8. Harm and overdiagnosis analysis (required by rule 4)
- Detection-oriented models can find disease that would not have caused harm; S7 (an independent review of breast screening) separates mortality benefit from overdiagnosis and says its estimates carry substantial uncertainty. Each card cites such a source for its cancer, retrieves it, and states its tier.
- State who bears false alarms and false reassurance, and the resource burden.
- Population-level numbers only.

## 9. Drift and monitoring
- Before any use: define monitors on input distribution, outcome rate (observed to expected) and calibration slope by period, with alarm thresholds written in the card.
- On alarm: freeze outputs, recalibrate or refit, and revalidate. A refit is a new version with a new validation card.
- Conformal sets (sketch) are monitored by empirical coverage per period.

## 10. What is reported (minimum)
Population, outcome, horizon, n, events, missing data handling; predictors and their timing; method row of `METHODS.md`; all metrics of sections 3 to 6 with intervals; calibration plot; decision curve; subgroup table; temporal and external results; harm analysis; code path; ledger ids; reviewer.

## 11. Release gate table (policy rule 4)
| row | requirement | evidence |
|---|---|---|
| G1 | TRIPOD+AI checklist complete; PROBAST+AI low risk of bias and acceptable applicability | validation card |
| G2 | Rule frozen (metrics, thresholds, subgroups) before validation data were read | commit date |
| G3 | External cohort from the target population, independent of every fit | cohort description |
| G4 | Calibration slope and O/E inside a pre-stated band, with intervals, at the stated horizon | tier C ledger row |
| G5 | Discrimination reported with intervals; no gate on discrimination alone | tier C ledger row |
| G6 | Net benefit above treat-all and treat-none over the stated threshold range | tier C ledger row |
| G7 | Subgroup table complete; gaps named; no group claimed fair without data | validation card |
| G8 | Harm and overdiagnosis analysis with cited sources | validation card |
| G9 | Temporal validation and drift monitor defined | validation card |
| G10 | Human reviewer other than the author recorded in the ledger | ledger `human` column |
| G11 | Owner approval for release (`program/LAYERS-GOAL.md` owner gates) | owner decision |
Failure of any row leaves the model a specification. Slot status above PRIOR needs a `validation_card` path (validator).

## Sources and tiers
| id | reference | tier | supports |
|---|---|---|---|
| S1 | PMID:38626948, Collins and colleagues, BMJ 2024, DOI:10.1136/bmj-2023-078378 | L | TRIPOD+AI reporting guidance for regression and ML models |
| S2 | PMID:40127903, Moons and colleagues, BMJ 2025, DOI:10.1136/bmj-2024-082505 | L | PROBAST+AI quality, bias and applicability tool |
| S3 | PMID:34915593, Riley and colleagues, Stat Med 2022, DOI:10.1002/sim.9275 | L | validation sample size for time-to-event outcomes |
| S4 | PMID:31842878, Van Calster and colleagues, BMC Med 2019, DOI:10.1186/s12916-019-1466-7 | L | calibration is under-assessed; need to assess it |
| S5 | PMID:17099194, Vickers and Elkin, Med Decis Making 2006, DOI:10.1177/0272989X06295361 | L | decision curve analysis |
| S6 | PMID:28366442, Martin and colleagues, Am J Hum Genet 2017, DOI:10.1016/j.ajhg.2017.03.004 | L | uneven transfer of genetic risk prediction across populations |
| S7 | PMID:23117178, Independent UK Panel on Breast Cancer Screening, Lancet 2012, DOI:10.1016/S0140-6736(12)61611-0 | L | benefit and overdiagnosis in screening, with stated uncertainty |

Date and journal facts come from the retrieved PubMed records. Anything beyond the abstracts (numerical thresholds for the bands in G4, for example) is left to each card and frozen there; no band is proposed here.

## Round 2: extensions to the gate
- G7 is read group by group for ancestry, sex and country income band: slope, O/E, C statistic and net benefit with intervals, per group. A group without enough events is listed as unvalidated, and no fairness claim is made for it (`CROSSCUT.md` section 3).
- Competing death: for models with an absolute-risk output, cumulative incidence is computed with competing causes, and the sum over causes is checked against the registry all-cause figure (`CROSSCUT.md` section 1).
- Updating: a model that updates over time is validated at each landmark and horizon, and each refit is a new version with a new validation card.
- Baseline: the published comparison model is reported alongside the candidate on the same data (`BASELINES.md` section 3).
