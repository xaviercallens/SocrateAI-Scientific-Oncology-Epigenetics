Drafted 2026-11-28 by a language model, not reviewed by a human.

# L4 multi-cancer early detection (MCED): cross-cancer PPV and tissue-of-origin design

Slot `l4_mced_classifier`. Status: DESIGNED. The general cfDNA slot (`l4_liquid_biopsy_cfdna`) covers assay classes; this file covers the multi-cancer case, where one test returns a cancer signal and a predicted tissue of origin (TOO). No claim here is a performance claim for any product, and nothing is for a person.

## 1. Two outputs, two evaluations
| output | question | metric | needs |
|---|---|---|---|
| signal (cancer yes or no) | is any cancer present | sensitivity by cancer and stage, specificity, cross-cancer PPV | prospective sample in the screening population, follow-up to resolve non-cases |
| TOO (which organ) | where to look | TOO accuracy among confirmed cancers, site-specific PPV, work-up burden | confirmed cases with a reference standard for the primary site |

They are separate entries with separate intended uses (ontology rule: one use per entry). The signal alone does not locate; a wrong TOO sends the work-up to the wrong organ.

## 2. Cross-cancer PPV
With K cancer classes, prevalence p_i of class i in the tested population and sensitivity Se_i (at that class's stage mix), one specificity Sp over all non-cases:

- signal PPV = sum(p_i Se_i) / ( sum(p_i Se_i) + (1 - Sp)(1 - sum p_i) )
- signals per true cancer = 1 / signal PPV
- site-specific PPV for predicted site k = (true cancers of class k assigned to k) / (all signals assigned to k), which needs the TOO confusion matrix, including how false-positive signals are assigned.

Points:
- Specificity is shared, so the false-positive term does not grow with K, while the true-positive numerator grows. The cross-cancer PPV is therefore higher than the PPV for any single class would be at the same specificity, but the specificity that matters is the one over all non-cancer people and all conditions that can mimic a signal (clonal haematopoiesis, benign disease, inflammation), measured in the screening population.
- Class prevalences are not the incidences of cancer. Prevalence of detectable cancer in the tested population depends on dwell time, age and risk mix. An incidence figure used as prevalence is a stated assumption.
- Sensitivity is stage-dependent. A case-control sample with many late-stage cases overstates sensitivity at screening stage mix. Retrieved anchor: stage I 16.8%, stage IV 90.1% in a case-control validation set [L, PMID:34176681, abstract only]. Use the stage mix of the screened population, not of the validation set.
- Site PPV differs by class: rare classes receive most of their predicted-site signals from false positives. The table below shows this on invented inputs.

## 3. Worked synthetic table
Computed by `python3 -P sim/layers_l4_ppv_table.py --mced` (self-test: `--selftest`). Five invented classes, specificity 0.995, TOO accuracy 0.85, wrong TOO spread uniformly over the other classes, false positives spread uniformly over sites. Tier [X, arithmetic only, inputs synthetic]: not an audited result, no ledger row. PPV is not benefit: overdiagnosis, lead time, stage shift and the correlation of false positives with clonal haematopoiesis or inflammation are not modelled in this sketch, and the sketch is not used to rank any test.

| class | prevalence | sensitivity | true signals per 100000 | predicted-site count | site PPV |
|---|---|---|---|---|---|
| class 1 | 0.0020 | 0.60 | 120 | 207 | 0.494 |
| class 2 | 0.0015 | 0.45 | 68 | 164 | 0.350 |
| class 3 | 0.0010 | 0.30 | 30 | 134 | 0.191 |
| class 4 | 0.0006 | 0.55 | 33 | 136 | 0.206 |
| class 5 | 0.0004 | 0.20 | 8 | 116 | 0.059 |

False-positive signals per 100000: 497. Cross-cancer signal PPV 0.342; 2.92 signals per true cancer.

| specificity | signal PPV | lowest site PPV | highest site PPV |
|---|---|---|---|
| 0.99 | 0.206 | 0.032 | 0.333 |
| 0.995 | 0.342 | 0.059 | 0.494 |
| 0.999 | 0.722 | 0.188 | 0.803 |

Reading (for PPV only): moving specificity from 0.99 to 0.999 matters more than most gains in sensitivity. For benefit, sensitivity at early stage and whether the detected cancer would have been lethal matter more, and neither is in the table. Site PPV for the rarest class stays low even at high specificity. Uniform confusion is a simplification; real TOO errors cluster in anatomically or biologically related organs, so the true site-specific PPV needs a measured confusion matrix.

## 4. Retrieved anchors (all abstracts only, retrieved in this run)
| source | design | what the abstract gives | tier |
|---|---|---|---|
| PMID:34176681, Klein 2021, DOI:10.1016/j.annonc.2021.05.806 | case-controlled validation set, 4077 participants | specificity 99.5%, overall sensitivity 51.5%, stage-dependent sensitivity, TOO accuracy 88.7% in true positives; non-cancer status confirmed at one year | L |
| PMID:39948555, Nguyen 2025, BMC Med, DOI:10.1186/s12916-025-03929-y | prospective, asymptomatic adults 40 and over, 9057 enrolled, 12 months follow-up | 43 of 9024 eligible positive, 17 confirmed cancers; PPV 39.53%, TOO accuracy 52.94%, NPV 99.92%, sensitivity 70.83%, specificity 99.71% | L |
| PMID:34298717, Nadauld 2021, Cancers, DOI:10.3390/cancers13143501 | design paper of a prospective interventional study (not results) | planned about 6200 participants 50 and over; primary objective is the number and type of diagnostic tests needed to resolve a signal; PPV of 49% (39-58%) is a microsimulation expectation | L |

Observations from the abstracts, no more: the prospective study reports a lower TOO accuracy than the case-control validation set, and its confirmed-cancer count (17) is small, so intervals are wide (PPV 26.37 to 54.42 percent). The abstracts report no mortality or stage-shift outcome; the clinical utility rung stays empty. The two accuracy figures come from different assays, populations and definitions, so they are not pooled and not compared as if they were one test.

## 5. Design of the study that would fill the slot
1. Cohort: stored plasma from a prospective screening-age population, with registry-linked follow-up of at least 12 months, ideally longer to capture cancers that become detectable later (a signal in someone later diagnosed is a true positive with lead time, not a false positive).
2. Outcome definition: a reference-standard work-up rule for resolving a signal, fixed before reading results; non-cases resolved by follow-up.
3. Per-class data: stage, histology, primary site, with a minimum number of cases per class stated before the analysis; classes below it are pooled and labelled.
4. TOO evaluation: confusion matrix with intervals, among confirmed cancers only; the assignment of false-positive signals is reported separately.
5. Burden: work-ups triggered per 100000 tested, by modality, and downstream harm (`PANEL_DESIGN.md`).
6. Confounders to model: age, clonal haematopoiesis, benign conditions, batch and lot, model version. Batch and site follow `ANALYSES.md` section 2.
7. Utility: stage shift and detection rate are surrogates; overdiagnosis and lead-time bias are named; mortality needs a randomised or emulated design.
8. Uncertainty: conformal or set-valued TOO outputs (top-2 sets) can be evaluated by set coverage; declared in advance.

## 6. Link to other layers
- Inputs for L5: `f_cfdna_meth_score`, `f_cfdna_frag_score`, `f_too_label` in `FEATURE_DICTIONARY.md`.
- Pathway use (a signal followed by imaging or endoscopy at the predicted site) is an L6 design question; `l6_screening_programmes` depends on this slot.
- Prior probabilities per cancer come from `l5_population_baseline`.

## 7. Open data requests
- Prospective, registry-linked cohorts with stored plasma and at least 12 months of follow-up.
- Per-cancer, per-stage sensitivity at screening stage mix.
- A measured TOO confusion matrix with intervals.
- Specificity in people with benign disease, clonal haematopoiesis and inflammatory conditions.
