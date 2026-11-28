Drafted 2026-11-28 by a language model, not reviewed by a human.

# L4 analysis pipelines for new data

Slot `l4_analysis_pipelines`. Status: DESIGNED. No dataset has run through these yet, so none of the steps is validated on this repository's data. Method sources are listed in section 10 (tier L, abstract only). Method families for later layers are in `program/LAYERS-GOAL.md`.

## 0. Pre-specification (before any outcome is read)
Write and freeze, in the intake protocol: the question and intended use, the population, the outcome and time zero, the primary metric, the handling of missing data, the split rule, the multiple-testing family, and the acceptance rule. Record the freeze date. Repository convention: a rule frozen after reading results is not a test (rule P0 in `skills/p0-preflight`). Cheap fits and a simulated null come first.

## 1. Intake and QC
| step | check | output |
|---|---|---|
| Schema | variables, units, coding, dates, against the intake template | data dictionary |
| Identifiers | no personal identifiers enter the repository; aggregates and synthetic fixtures only (policy rule 7) | confirmation line |
| Sample-level QC | assay-specific: call rate, detection p-values, depth, conversion rate, fragment-size profile, contamination | per-sample pass or fail with reason |
| Feature-level QC | missingness, variance, probe or region filters, known cross-reactive or polymorphic features | filtered feature list |
| Outlier and duplicate checks | sample swaps (sex check, genotype concordance), duplicates, relatedness | flagged list, never silently dropped |
| Missingness | mechanism assessed (complete cases only if justified); multiple imputation or model-based handling declared in advance | imputation log |

## 2. Batch and site effects
- Record batch, plate, lot, site, operator, scanner, date as covariates from the start.
- Design check first: is batch correlated with outcome or with case status? If yes, correction cannot rescue the design; the finding is stated as confounded (a main point of the batch-effect literature [L, PMID:20838408, abstract only]).
- Diagnostics: principal components coloured by batch and outcome, variance partition, negative and positive control samples across batches.
- Correction (empirical Bayes location-scale, mixed models, reference-based normalisation) is fitted inside training folds only, so that test data never inform it. Report results with and without correction.
- Leave-one-site-out evaluation as the default external proxy.

## 3. Biomarker discovery without leakage
- Split by independent unit (person, not sample; site for external proxy) before any feature selection, normalisation, imputation or hyper-parameter tuning.
- All data-dependent steps live inside the resampling loop (nested cross-validation or a locked training set and a locked test set read once).
- Candidate controls: label permutation null for the whole pipeline; a negative-control outcome; a shuffled-batch control.
- Leakage checklist: same person in train and test; features derived from the outcome (treatment started after suspicion, tests ordered because of symptoms); time leakage (information after time zero); duplicated or near-duplicated samples; preprocessing fitted on all data.
- Report the full set of features tried, not only the winners.
- Method families admissible when declared in advance: penalised regression, gradient boosting, survival forests, deep models with a stated failure mode, conformal prediction for set-valued uncertainty.

## 4. Multiple testing
- Declare the family before testing. Control family-wise error for confirmatory claims; control false discovery rate for discovery lists and label them as discovery.
- For many correlated features, use permutation-based thresholds or effective number of tests.
- Replication in a held-out set is required before a discovery list is called anything but a hypothesis.
- Report the number of tests actually run, including those dropped.

## 5. Diagnostic accuracy
- Reference standard stated and its own error acknowledged; verification bias (only test-positives get the reference) handled or named.
- Sensitivity and specificity with intervals, by stage, age and risk stratum; ROC and AUC as a ranking summary only, never alone.
- Predictive values recomputed at the target prevalence (`README.md` section 4; `sim/layers_l4_ppv_table.py`).
- Case-control sampling inflates apparent performance; a prospective or consecutive-sample estimate is a separate result.
- Fixed operating point chosen on training data, then frozen.

## 6. Prognostic and time-to-event analysis
- Define time zero, event, competing events and censoring. Use competing-risk methods (cause-specific hazards, Fine-Gray) when death from other causes is material.
- Kaplan-Meier with numbers at risk; Cox model with check of proportional hazards; time-varying effects or restricted mean survival time when it fails.
- Landmark analysis for markers measured after time zero; avoid immortal-time bias.
- Machine-learning survival models (penalised Cox, random survival forests, boosting, neural survival models) compared with a baseline clinical model on the same split.
- Optimism correction by bootstrap or cross-validation for apparent metrics.

## 7. Calibration, discrimination and reporting
| item | method | note |
|---|---|---|
| Discrimination | C-index or time-dependent AUC | insensitive to calibration |
| Calibration in the large | observed over expected | reported by subgroup |
| Calibration curve | smoothed observed versus predicted, with intervals | recalibrate on development data only |
| Uncertainty | bootstrap intervals; conformal sets if declared | coverage checked |
| Reporting | TRIPOD checklist [L, PMID:25569120, abstract only] | include model equation or code |

Layer 5 and 6 outputs stay specifications until validated externally (policy rule 4).

## 8. Decision-curve analysis
Net benefit across threshold probabilities, against treat-all and treat-none, for the declared intended use [L, PMID:17099194, abstract only]. Threshold range is declared in advance and tied to the harm ratio of a false positive to a missed case (see `PANEL_DESIGN.md`). Decision curves on the development data are optimistic; report on held-out data. Net benefit is a population-level summary, not a statement for a person.

## 8b. Screening-specific estimation (added in repair round 1)
Detection tests evaluated on stage shift or survival from diagnosis carry lead-time and length bias. Pipelines for screening claims therefore declare, before the run: the endpoint (disease-specific or all-cause mortality from randomisation), the excess-incidence method for overdiagnosis, the interval-cancer rate, and a sojourn-time estimate from a multistate model where screening-round data exist (multistate methods are listed in `../ML_METHODS.md`). Methods named here are recalled, unretrieved, tier X unless a PMID is given in `../ML_METHODS.md`.

## 9. Reproducibility
- One script per analysis with `--selftest` on synthetic data, fixed seeds, stated library versions, run as `python3 -P script`.
- Inputs hashed; outputs written under `results/layers_*`; a log line with date, seed, input hash.
- Synthetic fixtures with a planted effect and a null version, to show the pipeline recovers one and not the other.
- Pre-registered threshold and optimiser (lesson from the E47 preflight, see `layers/STATUS.md` and `program/` notes).
- External replication goes through `layers/intake/`, with a human reviewer recorded in the ledger for VALIDATED_EXTERNAL.
- Long runs: checkpoint and detached launch (repository convention).

## 10. Sources
| source | tier | reading |
|---|---|---|
| PMID:20838408 Leek 2010 Nat Rev Genet (DOI:10.1038/nrg2825): batch effects, correlation with outcome leads to wrong conclusions | L | abstract only |
| PMID:17099194 Vickers and Elkin 2006 Med Decis Making (DOI:10.1177/0272989X06295361): net benefit across threshold probabilities | L | abstract only |
| PMID:25569120 Collins 2015 BMJ TRIPOD (DOI:10.1136/bmj.g7594): 22-item reporting checklist | L | abstract only |
| Competing risks, landmark, conformal and nested cross-validation methods named above | X | recalled, unretrieved |

## 11. Ontology fields and feature dictionary (round 2)
Every pipeline output is written in the fields of `README.md` section 2 and uses `feature_id` keys from `FEATURE_DICTIONARY.md`, so that a result can be read by an L5 model card without redefinition. The slot depends on `l4_ontology` for this reason. Multi-cancer evaluation follows `MCED.md` section 5.
