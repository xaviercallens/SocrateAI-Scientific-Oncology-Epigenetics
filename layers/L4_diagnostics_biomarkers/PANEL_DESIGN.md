Drafted 2026-11-28 by a language model, not reviewed by a human.

# L4 panel design: value of information, ordering, cost and harm

Slot `l4_biomarker_panel_design` (PRIOR, tier X, evidence `sim/biomarker_panel.py`). Specification and method only. No panel is proposed for any person.

## 1. Link to the repository script
`sim/biomarker_panel.py` is the E37 script: thirty-two routine blood measures, each added alone to a baseline statistical model, development set 1999-2004, locked control set 2005-2014, against later cancer death (NHANES, pre-registration `protocol/PREREG-E37-biomarker-panel.md`). Its header states that nothing there detects or screens a cancer. It is the repository's worked example of three things this file needs: adding one marker at a time to a baseline, a locked control read once, and a simulated null. It was not re-run for this unit. Its slot tier stays X as set in the manifest.

## 2. Question
Given a set of candidate tests with known characteristics, which subset, in which order, is worth running for a stated intended use, once cost and harm are counted?

## 3. Inputs (per test)
Se and Sp by stage; prevalence in the target population; unit cost; invasiveness and harm of the test; turnaround; harm and cost of a false positive (work-up); harm of a missed case; conditional dependence between tests (correlation of errors, estimated from paired data); the utility scale for outcomes.

## 4. Value of information
- Expected value of perfect information (EVPI): expected gain if the uncertain quantity were known, an upper bound on what any further test can add.
- Expected value of sample information (EVSI): expected gain from a specific new study. Used to rank open data requests in `layers/intake/` (milestone GL3).
- Decision-theoretic rule: run test T when expected net benefit of the strategy with T exceeds the strategy without it by more than T's cost and harm. Net benefit uses the threshold form of decision curves [L, PMID:17099194, abstract only].

## 5. Ordering and combination
| design | arithmetic | caveat |
|---|---|---|
| Single test | PPV and NPV by prevalence (`README.md` section 4) | spectrum dependence |
| Serial, both must be positive | Se = Se1 Se2 (given independence), 1-Sp = (1-Sp1)(1-Sp2) | PPV up, sensitivity down; independence is optimistic |
| Parallel, either positive | Se = 1-(1-Se1)(1-Se2), Sp = Sp1 Sp2 | sensitivity up, false positives up |
| Triage then confirm | cheap high-sensitivity first, specific confirmatory second | only the first test's positives pay for the second |
| Adaptive (sequential) | choose next test by expected information gain given previous results | needs a joint model of test results |

Worked synthetic example of serial design: tests A (Se 0.90, Sp 0.95) then B (Se 0.90, Sp 0.995) at prevalence 0.01 give PPV 0.154 for A alone and 0.970 for A then B, with serial sensitivity 0.81 (computed by `sim/layers_l4_ppv_table.py`, [X, arithmetic only, inputs synthetic, no ledger row]: Bayes arithmetic on invented inputs, not an audited result; the sketch tests arithmetic only. Independence of the two tests' errors is assumed, which real assays rarely satisfy: if half of the false positives of A are shared by B, the PPV after B is 0.246 at prevalence 0.01 instead of 0.970 (`sim/layers_l4_ppv_table.py`, shared-fraction table, [X, arithmetic only, inputs synthetic]); stage-weighted sensitivity and verification bias are not modelled. Prospective multicancer detection results are not used here).

## 5b. Cost and harm accounting
- Costs: test, sample collection, reading, follow-up work-up per positive, treatment of detected cases, productivity is out of scope unless the intake protocol adds it.
- Harms: procedure complications, anxiety and false-reassurance effects (measured where studies exist), overdiagnosis and overtreatment, radiation, incidental findings.
- Quantities per 100000 tested: true positives, false positives, missed cases, work-ups triggered, over-diagnosed cases. All population-level.
- Harm ratio: the relative harm of a false positive to a missed case sets the decision-curve threshold. It is a stated assumption, varied over a range, not estimated from one value.

## 6. Panel construction with machine learning
- Candidate features from `CATALOGUE.md` classes. Add markers by forward selection or penalised models inside resampling (leakage rules, `ANALYSES.md` section 3).
- Report incremental value over the baseline clinical model: change in C-index, net reclassification and, preferably, net benefit, each with intervals.
- Penalise cost directly (cost-aware regularisation) or report the cost-performance frontier.
- Check transport: leave-one-site-out and subgroup calibration before any claim.

## 7. Acceptance (slot `l4_biomarker_panel_design`, toward FITTED)
A toy panel reproduced by script with `--selftest`, then one real panel analysis through a registered test with threshold and optimiser frozen, simulated null, and a ledger row. FITTED needs a ledger row and is an owner gate; not claimed here.

## 8. Sources
| source | tier | reading |
|---|---|---|
| `sim/biomarker_panel.py`, `protocol/PREREG-E37-biomarker-panel.md` | repository | header read, script not re-run |
| PMID:17099194 Vickers and Elkin 2006 (DOI:10.1177/0272989X06295361) | L | abstract only |
| PMID:34176681 Klein 2021 (DOI:10.1016/j.annonc.2021.05.806), for specificity and stage-dependent sensitivity | L | abstract only |
| EVPI and EVSI definitions | X | recalled, unretrieved |

## 9. Multi-cancer panels (round 2)
For a multi-cancer test the cost side includes the work-ups triggered by each predicted site, and the value side is summed over classes with class prevalences. Cross-cancer arithmetic and the tissue-of-origin design are in `MCED.md`; the synthetic table is computed by `sim/layers_l4_ppv_table.py --mced`.
