# Two negative results, and a check nobody had run

[![License: CC BY 4.0](https://img.shields.io/badge/paper-CC--BY--4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE-CODE.txt)

Two independent bodies of work, both pre-registered, both reporting what they
found rather than what they set out to find. No clinical recommendation follows
from either.

| | What it asks | Answer |
|---|---|---|
| **[I. Persistent homology in oncogenomics](#i-persistent-homology-in-oncogenomics)** | Does topology beat a topology-free baseline? | No, and the gate stays uncleared |
| **[II. Surrogate endpoint determinacy](#ii-surrogate-endpoint-determinacy)** | Do published surrogacy conclusions follow from their own intervals? | 72 % do not |

> ### ⚠️ Read this before anything else
> **No human read any of the 119 abstracts in study II.** Screening and
> extraction were performed entirely by language model agents, double-passed
> and blinded, with **no value verified by a human**. What that establishes and
> what it does not is set out in [`protocol/AI-INVOLVEMENT.md`](protocol/AI-INVOLVEMENT.md).
> If a venue requires human-verified extraction, study II does not meet that
> bar as it stands.

---

## I. Persistent homology in oncogenomics

**A pre-registered negative result.** No biological data. Every empirical
result comes from simulation.

📄 [English](paper/en/tda_oncogenomics_v3_en.pdf) · [français](paper/fr/tda_hma_positioning_v3.pdf) — main study
📄 [English](paper/followup/en/tda_followup_en.pdf) · [français](paper/followup/fr/tda_followup_fr.pdf) — follow-up

We set a gate: before touching real data, show one effect regime where a
persistent-homology descriptor beats a baseline using no topology. **It is not
cleared.**

| Effect class, realistic counts | Topology | Topology-free baseline |
|---|---|---|
| Module strength (70 % reactivated) | 0.07–0.27 | **0.88** |
| Loop (18 % disrupted, 120 studies) | 0.74 | 0.72 |

Version 2 had reported a decisive topological advantage on loop effects — 4 %
disruption against 18 %. That advantage was an artefact of the Gaussian
generative model and does not survive a realistic count layer. A follow-up
claimed a specificity advantage instead (index 0.93 vs 0.00); a direct AUC test
collapsed it into a three-way tie at 1.000.

**The diagnostic chain.** Realistic counts first produced 43 % false positives
under the null. Three hypotheses, two refuted: batch confounding (refuted,
0.48 vs 0.43), per-arm normalisation (refuted, all three variants invalid),
and — confirmed — a generative model whose two arms differed by construction.
That flaw is undetectable without an explicit calibration check and mimics a
method failure closely enough to drive opposite conclusions.

**What survives.** A Lean 4 formal layer proving input stability of the
Vietoris–Rips filtration with no `sorry` and no added axiom, including a proof
that no Lipschitz constant exists for the √ conversion; and the finding that β₁
is not a dysregulation index — a random network beats a structured one in all
108 configurations swept.

---

## II. Surrogate endpoint determinacy

📄 [English](paper/direction-d1/en/tda_d1_en.pdf) · [français](paper/direction-d1/fr/tda_d1_fr.pdf)

### How it started, and what was withdrawn on the way

A review recommended validating surrogate endpoints as the one direction
needing no patient access. Deepened, it became a proposal to build a harmonised
cross-cancer surrogacy atlas. **A prior-art check closed it**: the grading
framework exists, its authors state it generalises to any indication, the
extraction pipeline exists in prototype under the same senior author, and
class-stratified analyses exist piecemeal. The atlas was withdrawn rather than
claimed.

A candidate finding replaced it — two measures reported side by side in one
meta-analysis ranking three nested strata in opposite order — and **was then
retracted**: simulating the real design, a complete reversal arises from
sampling noise alone in 12.5–13.3 % of draws.

### What survived, and what it cost to establish

**Rule:** take the 95 % interval the authors publish themselves; ask whether it
lies inside one category band (weak < 0.50 ≤ moderate < 0.70 ≤ strong).

| Pooled across both pre-registered queries, n = 40 articles | count | share |
|---|---|---|
| Category **determined** by the paper's own published interval | 11 | 28 % |
| Category **indeterminate** | **29** | **72 %** |
| Interval compatible with *both* weak **and** strong | 16 | 40 % |

**A second figure depends on no convention at all: 38–48 % of the screened
corpus prints a trial-level surrogacy estimate with no confidence interval of
any kind.** Those articles are unassessable by anyone, their own readers
included.

### Why — and the decidable region is the one nobody disputes

The obvious explanation was sample size. **It is wrong**: median n is fifteen
trials whether the category is determined or not (permutation p = 0.80). What
drives it is interval *width* (p < 0.0001) and boundary proximity (p = 0.036):

| Position of the estimate | indeterminate |
|---|---|
| R² < 0.35 — clearly weak | 3/6 (50 %) |
| 0.35–0.55 — weak/moderate boundary | **4/4 (100 %)** |
| 0.55–0.85 — moderate/strong boundary | **12/14 (86 %)** |
| R² > 0.85 — clearly strong | 1/4 (25 %) |

**Required sample sizes**, simulated with *no measurement error* and therefore
lower bounds: a true R² of 0.55 needs **> 500 trials** under every threshold
convention in the corpus; 0.75 needs 120–500; 0.90 needs 10–30. Corpus median:
fifteen. The shortfall is structural — the number of randomised trials in an
indication is bounded by clinical practice.

**The constructive reading:** when the sample cannot determine the category,
publish the interval and withhold the label.

### Robustness

| Varied | Range |
|---|---|
| Threshold convention (0.65 / 0.70 / 0.80) | 25–32 % determinate |
| Reading of the one ambiguous criterion | 27 % vs 29 % |
| Removing our own r→R² conversions | 28 % |
| **Query formulation** (54 articles the first query missed) | **25 % vs 29 %** |
| Removing four implausibly narrow intervals | 20 % *(we keep them)* |

Every borderline call was settled by checking which direction it cuts and
taking the one that works **against** the hypothesis. Four intervals in the
corpus are 15–50× narrower than the sampling floor allows; they count as
*determinate* and are kept, because removing them would flatter the result.

### The ordering is checkable, not asserted

| | committed |
|---|---|
| Protocol, no results | 18:34 |
| Analysis script, data does not yet exist | 18:37 |
| First data | 18:44 |
| Query-sensitivity protocol, before that query was run | 20:52 |

The script prints the pre-registered verdict itself.

---

## III. Watch note — epigenetics, oncology and personalisation

📄 [English](paper/epigenetics/en/tda_epi_en.pdf) · [français](paper/epigenetics/fr/tda_epi_fr.pdf)

A four-page, non-systematic watch note (16 November 2026) from PubMed abstracts
and congress reports; no full text read, no figure checked by a human. Its one
analytical point: epigenetic drugs and methylation-based tests are both judged
almost entirely on intermediate endpoints, and 2026 tested two of them —
tazemetostat withdrawn after its confirmatory trial, and the first randomised
methylation screening trial missing its primary endpoint. It proposes applying
study II's instrument to this class's endpoints.

---

## IV. Research note — personalised medicine through machine learning

📄 [English](paper/ml-personalisation/en/tda_ml_en.pdf) · [français](paper/ml-personalisation/fr/tda_ml_fr.pdf)

Twelve publications (PubMed abstracts only, non-systematic search) placed on a
three-rung ladder: classifying a tumour, predicting who benefits from a
treatment, randomising the model itself. Three checks, reproducible with
`python3 sim/ml_personalisation_checks.py`:

- feature selection outside cross-validation yields AUC 0.98–1.00 on pure noise (truth 0.50);
- the published treatment × biomarker interactions recompute from the subgroup
  hazard ratios (0.039 and 0.023 against the published .04 and .02), but "no
  benefit in biomarker-negative patients" is not determined by the authors' own
  intervals (0.61–1.84; 0.63–1.09);
- an interaction needs about four times the events of a main effect.

The search found no randomised trial showing that a model-chosen treatment
improves survival — "not found", not "does not exist". No therapeutic
recommendation; not reviewed by a physician.

## V. Research note — personalising on small samples

📄 [English](paper/small-samples/en/tda_small_en.pdf) · [français](paper/small-samples/fr/tda_small_fr.pdf)

Three pieces of work, each pre-registered before its data were touched.

- **Non-benefit determinacy** (`protocol/PREREG-nonbenefit.md`,
  `python3 sim/nonbenefit_study.py`): 24 records, 3 eligible, minimum 8 —
  verdict **insufficient**. As the protocol required, note IV's wording was
  reduced to the two cases it examined.
- **Small-sample simulations** (`python3 sim/small_n_checks.py`): at n = 60 a
  leak-free cross-validated AUC spans 0.39–0.78 across samples; best-of-eight
  models on pure noise averages 0.59. Tabular foundation models were **not
  run** (not installable here).
- **An autoresearch-style loop on 13 hypotheses**
  (`protocol/PREREG-autoresearch.md`, `python3 sim/autoresearch_loop.py --null 50`,
  needs `pip install scikit-survival lifelines SurvSet`): an adaptation of the
  structure of karpathy/autoresearch, not a run of it, with a locked control
  sample and null loops added. On the colon trial the loop raises its metric
  from 1.37 to 1.98; the locked control gives z = −0.41; null loops average
  1.42 and exceed 1.96 in 38 % of runs. Verdict: **personalisation not found
  on this dataset**. `sim/autoresearch_posthoc.py` is exploratory and was
  written after the results.

## VI. Positive control on the prostate trial — verdict: uninformative

Protocol `protocol/PREREG-prostate-positive-control.md`, code frozen before
the run, log in `results/prostate_positive_control_log.txt`.

| Component | Result |
|---|---|
| P3 — harness sensitivity to an injected signal | time × 2.72 in half the treated patients detected in **36 %** of replicates (× 1.82: 10 %; × 1.35: 8 %) |
| P2 — score fixed from the literature, no fitting | interaction z = **−3.67**; treatment effect 0.61 (0.46–0.82) at high score, 1.06 (0.78–1.43) at low score; the three single interactions have the expected signs |
| P1 — fitted reference model (contaminated, outside the verdict) | metric +2.89, permutation p = 0.008 |

The pre-registered rule required at least 50 % detection in P3; at 36 % the
verdict is **uninformative whatever P2 shows**. Read plainly: the data-driven
harness of note V is too insensitive for its "not found" results to carry
weight, while a three-variable score written down from prior knowledge
recovers the heterogeneity described in this dataset. Those interactions were
originally found in these same data, so this confirms no biology.

🇫🇷 Mode d'emploi complet : [INSTRUCTIONS.md](INSTRUCTIONS.md).

🧭 Where the programme goes next (AI-drafted 2026-11-17, not human-reviewed):
[MANIFESTO.md](MANIFESTO.md) · [goal](program/GOAL.md) · [loop](program/LOOP.md) ·
[claim ledger](program/CLAIMS.psv) · [references](program/REFERENCES.md).
**Model choice (G1) closed with a negative note, provisional, no human reading
yet:** for all three candidate families of epigenetic switch, the bistability
is already treated analytically in the literature
([abstracts](results/g1_prior_art_screen.md),
[full texts](results/g1b_fulltext_reading.md),
[semantic screen](results/g1c_semantic_screen.md)). A narrower model was then screened and retained, provisionally: the mean field
of a three-state CpG methylation model with DNMT and TET collaboration
([model](program/MODEL.md), [screen](results/g1d_narrow_candidates.md)). For it,
one exact rational bistability witness is kernel-checked in Lean
([file](lean/MethylationSwitch.lean), [gate log](results/lean_gate_methylation_log.txt),
[exact check](results/witness_check_log.txt)): two stable steady states and a
saddle at one parameter point. It is a statement about our reduction of a
published model, not about a cell. Two trajectories of that model are enclosed
rigorously (half-width below 1e-22) and the Rust port of CVODE is measured
against them: its true error reaches 7.8 times its tolerance test, never ten
([enclosure](results/enclosure_log.txt), [solver error](results/solver_error_log.txt));
the first enclosure run was uninformative and a control was redesigned
([first run](results/enclosure_log_run1.txt)). For the symmetric sub-family of
that model, the bistability region is proved exactly in Lean: two stable
states and a saddle if and only if `k1 < b` and `4·k1·k2·b < a·(b − k1)²`
([file](lean/MethylationRegion.lean), [scan](results/region_check_log.txt)).
That sub-family is a slice of measure zero of the parameter space, and its
symmetry is a mathematical convenience. For the **full** model, with no
symmetry, a necessary condition is proved: more than one steady state requires
both recruitment steps of the same kind of site, `a·b > 0` or `c·d > 0`
([file](lean/MethylationNecessity.lean), [gate log](results/lean_gate_necessity_log.txt));
the claim came from an exploratory scan ([log](results/necessity_scan_log.txt))
and was then proved. Along one path, the witness constants with the four methylation rates multiplied by a factor θ, the number of steady states is computed exactly: three only for θ between about 0.957 and 1.037, one low-methylation state below, one high-methylation state above ([log](results/threshold_log.txt)); in Lean, at most one steady state for every θ ≤ 2/3 ([file](lean/MethylationThreshold.lean), [gate log](results/lean_gate_threshold_log.txt)). The witness is therefore bistable only within about 4 % of its writer rates. Data anchor: on 7,270
public methylation arrays, 89.8 % of samples are called bimodal against a
pre-registered bar of 90 %: verdict PARTIAL
([log](results/methylation_bimodality_log.txt)). Experimental anchor: in a public time course of cancer cells after a demethylating drug, a third of the demethylated sites have recovered less than half of their loss at day 68, but they are still rising: the pre-registered plateau prediction is refuted, and a second dataset (clones) is uninformative because two controls failed ([log](results/demethylation_memory_log.txt), [exploratory description](results/demethylation_memory_explore_log.txt)). A registered attempt to say which sites stay demethylated was uninformative (the set is 96 % one probe chemistry); an exploratory continuation on that chemistry finds a set that lags again in two other cultures and in clones from another laboratory, enriched in CpG-island promoters — a hypothesis to confirm on unseen data, not a result ([registered log](results/which_sites_stay_log.txt), [exploratory log](results/which_sites_stay_explore_log.txt)). That hypothesis was then tested, registered in advance, on a dataset not yet seen (another laboratory, another drug, 63 cell lines): in the same cell line the same sites lag again (confirmed); in six other colorectal lines they do not (refuted). The lag is specific to the sites **and** to the cell line ([log](results/confirm_other_lines_log.txt)). Against ENCODE histone maps of untreated cells, the sites that return lie in H3K36me3 (23 % against 0.1 % of the lagging sites) and probes in that mark recover more in two lines; the decisive cross-over test (a line's own map predicts better than another line's) holds in one line and fails in the other, so the chromatin reading is supported but not separated from the alternatives ([log](results/chromatin_lag_log.txt)). The model was then extended with that mark as an **input** to the de novo rate ([model H](program/MODEL-H.md); an input, not a feedback loop — loop models are published and cited, [screen](results/g3_5_histone_input_screen.md)): at the witness constants the unmethylated state disappears once the mark adds about 9.3 % to that rate ([log](results/histone_input_log.txt), corrected after a first run, [first log](results/histone_input_log_run1.txt)), and in Lean the steady state is unique and methylated for every σ ≥ 500 ([file](lean/MethylationHistone.lean), [gate log](results/lean_gate_histone_log.txt)). Its one testable consequence on data not used to build it — the mark's advantage needs its reader enzyme — holds in three cultures of the time-course laboratory: inside H3K36me3 the recovery at day 68 is 0.98 in wild type and 0.51 in the DNMT3B-deficient line; the advantage shrinks but does not vanish ([log](results/histone_reader_ko_log.txt)). This reproduces the source paper through a histone map; one culture per line. A graded reading was then registered: among probes outside every called peak, those with mark within 2,500 bases recover 0.82 of their loss at day 42 against 0.23, and 0.19 against 0.14 without DNMT3B; the contrast is found again, weaker, in another laboratory and in a second cell line ([log](results/mark_dose_log.txt)). Simplest reading: peak calls undercount the marked region. Not causal. Is it the mark, or simply that the gene is transcribed? At equal expression of the gene the mark still goes with recovery (0.68 against 0.81 unadjusted) and that advantage is absent without DNMT3B, but expression at equal mark carries more (0.75): our prediction that the mark would dominate is refuted, and the two are not separated ([log](results/transcription_or_mark_log.txt)). Removing the mark (a public SETD2 knockout in kidney cancer cells, one pulse of decitabine) did not settle it: the registered run stopped at a control ([log](results/setd2_knockout_log.txt)); a weaker re-run, registered after that failure, finds little recovery in either line, a small advantage of the mark that goes with SETD2, no advantage of transcription, and a knockout that recovers more overall — against model H ([log](results/setd2_knockout_b_log.txt)). 🇫🇷 For Aurélia Callens, AI-drafted:
[primer](docs/INITIATION-Aurelia.md) · [biological dossier to verify](docs/ETUDE-BIOLOGIQUE-G1.md) ·
[eight-module course in biology and genetics built on the project](cours/README.md).

> **Published record:** the four books and a snapshot of this repository are on Zenodo. Version 3 (23 November 2026; snapshot of commit `b55ae01`; review status corrected): DOI [10.5281/zenodo.24491213](https://doi.org/10.5281/zenodo.24491213); version 2 (snapshot of commit `08708fc`, which includes tests E37 to E46): DOI [10.5281/zenodo.24478271](https://doi.org/10.5281/zenodo.24478271); version 1 (22 November 2026): DOI [10.5281/zenodo.24307467](https://doi.org/10.5281/zenodo.24307467); all versions: [10.5281/zenodo.24307466](https://doi.org/10.5281/zenodo.24307466). Not peer-reviewed. Review status: the first author declares that he has read the documents and taken part in their elaboration, and reports that Dr Maurin did too; these are declarations by the authors, not independent review, and no line-by-line check of scripts, proofs or logs is recorded ([what is and is not declared](docs/CONTRIBUTION-HUMAINE.md)). The text of versions 1 and 2 of the published record says otherwise on this point and is superseded by version 3 and by this note.

> **Release v1.5.0 (27 November 2026; Zenodo version 5, DOI [10.5281/zenodo.24582376](https://doi.org/10.5281/zenodo.24582376), snapshot of commit `d1c6734`):** adds G-T7 round 3 (ten clone mechanisms in all, none survives; `logage` is descriptive only), the logage power preflight (power 0.70, not registrable on pooled NHANES), a synthesis [docs/GT7-SYNTHESIS.md](docs/GT7-SYNTHESIS.md) and improvement proposals [docs/AMELIORATIONS-VUE-GLOBALE.md](docs/AMELIORATIONS-VUE-GLOBALE.md). Prepared by a language model; no independent review; no clinical claim.
>
> **Release v1.4.0 (26 November 2026; Zenodo version 4, DOI [10.5281/zenodo.24572519](https://doi.org/10.5281/zenodo.24572519), snapshot of commit `7ea5d0e`; all versions [10.5281/zenodo.24307466](https://doi.org/10.5281/zenodo.24307466)):** adds E47 (measured clone growth cannot replace the fitted one), the treatment track G-T1 to G-T7 (what the models cannot say about treatments; seven clone mechanisms, none survives the held-out targets), checkpointing for long runs, and an index of every ledger claim with its log, command, interpretation and leads for adaptation: [docs/REPRODUCTION-INDEX.md](docs/REPRODUCTION-INDEX.md). Prepared by a language model; no independent review; no clinical claim.

## VII. Exposure, income, epigenetic clocks and cancer — forty-six pre-registered tests run, two more registered on public data

Question from the owner (2026-11-21), after a discussion with the two co-authors: are cancers, in children
too, becoming more frequent because of endocrine disruptors, through epigenetics; and does it depend on
work or income? **Answer: public data found do not show it. The hypothesis is neither proven nor excluded.**
Written by a language model; no clinical statement. On 22 November 2026 Dr Maurin commented orally on the memos
of 21 November ([record](docs/RELECTURE-Dr-Maurin-2026-11-22.md), a summary he has not yet read): one sentence of ours was corrected and
the reading of the disruptor tests weakened. The scripts, logs and books have not been reviewed by a person.

| | Test | Result |
|---|---|---|
| E1 | TCDD, PFOS or TBT and DNA methylation in human cells in culture (GSE75133) | The published change is not distinguishable from noise by relabelling (p = 0.42). Low power ([log](results/exposure_methylation_log.txt)) |
| E2 | Adult exposures by work and income (NHANES 2005–2014) | Lead is higher in manual workers (control, 0.647). The five disruptors are not. Bisphenol A and a phthalate are higher at low income, PFOS and PFOA at high income ([log](results/exposure_work_income_log.txt)) |
| E3 | Pesticides; organic food as a proxy | High incomes buy organic twice as often (47.9 % against 24.8 %), but buyers carry no fewer pesticides or disruptors ([log](results/pesticides_organic_log.txt)) |
| E4 | Autoresearch-style loop, 13 hypotheses, income and cancer death (876 cancer deaths) | Income gradient confirmed (hazard ratio 0.909 per unit). Tobacco found and replicated; one day of diet recall is not. Most of the gradient is unexplained ([log](results/autoresearch_income_diet_log.txt)) |
| E5 | Income, epigenetic clocks, cancer death (NHANES 1999–2002 methylation biomarkers, 17 years) | GrimAge2 acceleration goes with lower income and with later cancer death (1.482 per standard deviation), on both income sides ([log](results/epigenetic_clocks_log.txt)) |
| E6 | Which component of the clock | **Corrects E5**: with the methylation estimate of lifetime smoking in the model the clock predicts nothing more (1.068 [0.847, 1.345]); no other component links income to cancer death ([log](results/grimage_components_log.txt)) |
| E7 | The clock as an indicator of future cancer death, against eleven ordinary blood tests; tobacco as its accelerator | Tobacco speeds every clock, with dose; the clock slows after quitting and keeps a trace 20 years on. For prediction, neither the clock nor the blood tests add to age, sex and declared tobacco (concordance 0.676, +0.001 to +0.002). Not a screening test ([log](results/clock_vs_blood_log.txt)) |
| E8 | Corpulence and the clock; a clock not built on tobacco and cancer death | In never smokers the clock runs faster at each step of body-mass index (−3.3 to −0.4 years) and keeps a trace of the weight of ten years earlier. No step from corpulence, or from a tobacco-free clock, to cancer death is shown (hazard ratios 1.13 to 1.26, all intervals through 1) ([log](results/corpulence_clock_log.txt)) |
| E9 | Pooled analysis of eight survey waves (37,763 adults, 1,230 cancer deaths), diet with two days of recall | Registered run UNINFORMATIVE (a control); declared re-run: current smoking 2.88, former 1.47; at fixed tobacco obesity 1.23, low income 1.43, red cell distribution width 1.23, albumin 0.80, CRP 1.17; no diet nutrient survives the correction. For ranking people, only tobacco adds to age and sex. **No marker here detects a cancer** ([log](results/pooled_risk_factors_b_log.txt)) |
| E10 | What lies between tobacco or obesity and cancer death (blood measurements); boosted trees and a neural network against a formula | Registered run UNINFORMATIVE (a control, before any result); declared re-run, still blind: blood cadmium accounts for 42 % of the smoking coefficient (a carcinogen, and also a marker of the amount smoked); for obesity, inflammation (CRP 43 %) and not blood sugar, with wide intervals. Elaborate models do no better than a formula, and 34 variables no better than age, sex and tobacco ([log](results/mediators_and_ml_b_log.txt)) |
| E11 | Ten measured chemicals and later cancer death; 29 epigenetic biomarkers together; tuned boosted trees, neural network, curves, ensemble | No chemical passes the correction for ten tests (one phthalate metabolite suggestive, 1.21). The whole epigenetic set adds nothing to tobacco (+0.001). No tuned elaborate model beats a tuned formula, and 34 variables do not beat age, sex and tobacco ([log](results/disruptors_epigenome_models_log.txt)) |
| E12 | Replication of the phthalate result in waves never used for it (200 cancer deaths) | Not found again: 1.04 [0.91, 1.20] ([log](results/phthalate_replication_log.txt)) |
| E13 | The approach reversed: a multistage biological model written first (five fitted numbers), fitted on 1999–2004, back-tested on 2005–2014 | Holds in time: age exponent k = 5.72 (classical range), observed/expected deaths 0.91, concordance 0.853 against 0.848 for a free model with age, sex and tobacco. A free model on the same inputs does exactly as well. Heredity is measurable only as prostate cancer in male relatives: odds ratio 1.96 for one's own prostate cancer ([log](results/mechanistic_backtest_log.txt)) |
| E14 | The decline over the years, and the biological model continued (years smoked counted as added biological time; metabolic promotion) | No fall over calendar time is seen at equal age and exposures (−1.1 % a year, interval through 0, opposite sign). The over-prediction of E13 goes with time since examination: 0.60 of expected deaths in the first two years, people examined being free of cancer and well. Each year smoked counts as 0.25 year of age (0.15–0.35); ranking 0.857 against 0.851, the same as a free model on the same inputs ([log](results/mechanistic_model_v2_log.txt)) |
| E15 | The entry effect modelled: cancer deaths missing just after the examination, the deficit fading with time; and a version that discards the first five years | With numbers learnt on 1999–2004, the model is calibrated on 2005–2014: observed/expected 0.95 (0.86–1.03); 0.95 (0.85–1.06) when the first five years are discarded. Years smoked: 0.25 year of age per year (0.15–0.35), unchanged. The shape was chosen after seeing E14 ([log](results/entry_effect_model_log.txt)) |
| E16 | Four ideas from biology and medicine added to the model by a fixed rule: tobacco also acting late, intensity of smoking, a different age curve by sex, an unobserved inherited susceptibility | One is kept: intensity (the more cigarettes a day, the more time added; likelihood ratio 5.4). The other three are not shown. The evolved model stays calibrated (0.96, 0.87–1.05) and predicts no better than before. A living description of the model, in French: [`docs/MODELE-BIOLOGIQUE.md`](docs/MODELE-BIOLOGIQUE.md) ([log](results/mechanistic_model_v4_log.txt)) |
| E17 | The model written at the level of the cell (initiated cell, growing clone, malignant cell), after a reading of recent work on "virtual cell" models; which cell property does smoking move | Mostly the growth of the clone (a quarter faster while smoking), clearly ahead of initiation and conversion. Calibrated on 2005–2014 (0.95, 0.86–1.03), also in former smokers by time since stopping; predicts no better than the event-count model, so both are kept. Nothing was measured in cells. One line of the log had a unit defect, corrected in a post-hoc check ([log](results/cell_level_model_log.txt), [check](results/cell_level_unit_check_log.txt)) |
| E18 | The same cell model, asked where each factor acts (first alteration, growth of the clone, or malignant conversion): inflammation, cadmium and waist in everyone; nine disruptors and pesticides, three epigenetic measures and family history of prostate cancer where measured | The data do not tell the three sites apart for any factor. Waist circumference is kept (weak support, against expectation); the model stays calibrated (0.94, 0.85–1.02) and predicts no better. No disruptor, no epigenetic measure and no hereditary effect is shown at the corrected bar ([log](results/cell_factors_model_log.txt)) |
| E19 | Weight at 25 and greatest weight, turned into a duration of obesity in the cell model; and the cell model on one organ, prostate cancer as told by the men, with heredity | Neither the duration of obesity nor the weight at 25 is kept, and the waist result of E18 does not hold on this sample. For the prostate, the model learnt on 1999–2006 expects too few cancers in 2007–2014 (ratio 1.32, 1.19–1.46). Smoking is not associated with prostate cancer (negative control passed). Prostate cancer in a male relative is clearly supported, without the data telling on which cell property. One line of the log had a defect, corrected in a post-hoc check ([log](results/cell_weight_prostate_log.txt), [check](results/cell_prostate_b1_check_log.txt)) |
| E20 | The change in screening taken into the prostate model (one number for "diagnosed after 1990"); and other leads on death from cancer: alcohol, hepatitis B and C, papillomavirus, country of birth, ethnic group as recorded | With the screening term, the prostate model learnt on 1999–2006 gives the right count for 2007–2014 (1.05, 0.94–1.15, against 1.32 without); heredity holds; the recorded ethnic groups differ markedly, which reflects care and screening as much as biology. For death from cancer, alcohol and hepatitis C point in the expected direction without passing the corrected bar; hepatitis B and papillomavirus antibodies are not shown; people born outside the United States die less of cancer at equal age and smoking ([log](results/cell_leads_model_log.txt)) |
| E21 | A defect found in an earlier script (the survey files store zero as a tiny number, so people who never smoked regularly had been excluded) is corrected, and tests E14 to E20 are run again | 736 people regained; none of the 56 verdicts changes; numbers move in the second or third digit (years smoked count as 0.24 year of age each instead of 0.25; the cell model's back-test ratio is 0.94, 0.85–1.02). Corrected logs in [`results/zero_fix/`](results/zero_fix/comparison_log.txt) |
| E22 | The growth of clones, which the cell model only infers, measured directly: two public tables of blood clones followed for years in the same people (about 800 and 740 clones) | The typical clone grows by 7 % a year in one cohort (6–8 %; doubling in ten years) and 4 % in the other (3–5 %); the model had inferred 9 %. Same size, the model a little high. Clones differ by mutated gene (4 to 10 % a year), which the model's single rate ignores; a quarter of clones shrink. These are blood clones, not clones of an organ: a check of size, not a proof ([log](results/clone_growth_measured_log.txt)) |
| E23 | New leads drawn from the earlier work. Energy and size in the cell model: height (a taller body has more cells), resting pulse, the enzyme of lactic fermentation (LDH), calories of one day. Topology: the "voids" (second Betti number) of the complex of genes mutated together in 10,336 tumours | LDH goes with more deaths from cancer (×1.13 per standard deviation), and a hidden tumour may itself raise it; leaving out the first five years gives ×1.10, an interval that overlaps the first, so the data do not say which way the arrow points. Height: not shown here (the interval is wide and contains the published value). Pulse and calories: not shown. Tumours have three times more voids than chance (53 against 18) — combinations they avoid — but simply counting the groups of four genes sees the departure better: the topological number again fails the gate set in Part I ([size and energy log](results/cell_size_energy_log.txt), [topology log](results/comutation_topology_log.txt); leads in French: [`docs/PISTES-ENERGIE-TOPOLOGIE-GEOMETRIE.md`](docs/PISTES-ENERGIE-TOPOLOGIE-GEOMETRIE.md)) |
| E24 | The cell model organ by organ, with the stem-cell numbers of Tomasetti and Vogelstein (unofficial transcription) and one more stage | **Uninformative**: a safeguard failed (prostate clonal growth 0.129 per year for an expected 0.18 to 0.27; the safeguard was written for another parametrisation) and four of ten fits ran to a bound. Read-outs only: detection factor above 1 in 8 of 10 organs; rank correlation between lifetime stem-cell divisions and risk +0.55 over eight organs, p = 0.085 ([log](results/organs_stem_cells_log.txt)) |
| E24-b | The same, done again with the conversion rate fitted for each organ (not a blind test) | All four reproduction safeguards pass (prostate 0.219 per year). Seven organs kept, three set aside by rule. **Organs differ in clonal growth** (0.048 to 0.198 per year; likelihood ratio 196.85 for a bar of 12.59) and a detection factor from 1990 is found in 6 of 7. The link with stem-cell divisions is **not established** (correlation +0.55, p = 0.085; slope +0.26 [−0.10, +0.62], eight organs). Both stem-cell constraints rejected. One more stage: **no verdict** (the search failed for melanoma); no organ gained more than 2.22 |
| E25 | What can the cell model be coupled with? Six couplings "from below" taken from the literature, tried in a loop with a locked control: immune surveillance falling with the thymus, lymphocyte count, neutrophil-to-lymphocyte ratio, clones slowing after 70, telomere length, a methylation counter of cell divisions | **None is kept.** Every likelihood ratio is under 1 on development; the thymic rate (0.044 per year) is rejected. One blood count does not improve the model ([log](results/coupling_loop_log.txt); literature map in [`docs/COUPLAGES-MODELES-ASCENDANTS.md`](docs/COUPLAGES-MODELES-ASCENDANTS.md)) |
| E26 | A dual model: a statistical model built from the top beside the cell model built from below, same people, same information; a dual model that learns only what the cell model misses; self-adjustment wave by wave | The two constructions agree out of sample (observed/expected 0.937 and 0.929; concordance 0.794 and 0.796). The dual model does not beat them, the statistical layer finds nothing missing, and there was no drift for the self-adjustment to correct ([log](results/dual_model_log.txt); review in [`docs/MODELE-DUAL.md`](docs/MODELE-DUAL.md)) |
| E28 | Loop on the dual model, rank 2: do blood clones in one person slow each other down as a well-mixed pool predicts? | **Uninformative** by the test's own power gate (0.41 for a floor of 0.80); the real slope was not computed ([log](results/clone_competition_log.txt)) |
| E29 | Rank 3: do CpG sites found in both states across cell lines recover less after a demethylating pulse? | **Uninformative**: on this design the registered gate finds a planted effect in 0 of 20 simulated worlds; no real outcome read. Second test in a row without answer, so the loop stops: E30 and E31 are registered and not run ([log](results/switchable_loci_log.txt)) |
| E32 | Rank 6, by the owner's decision: the loop on a randomised trial whose answer is published (I-SPY2, 987 patients) | The published answer is recovered (a proliferation score adds to arm and receptors, likelihood ratio 19.07); the same score adds nothing once MammaPrint class is known (4.70 for a bar of 5.73), as predicted; two steps without power. Without signal, "keep if better out of fold" would keep something in 17 % of loops; with fixed bars, 1.7 % ([log](results/known_answer_trial_log.txt)) |
| E27 | Loop, rank 1: does each factor of the statistical model go with death from cancer only, or with other deaths too? (1999–2004 only) | Inflammation, red cell distribution width and the tobacco dose read from cadmium go **as much with other deaths** (shared). The tobacco score is **stronger for cancer** (+0.368 against +0.241), against the prediction, and not robustly (shared again when the first five years are left out). Income and albumin: not readable. A label is not a cause ([log](results/specificity_log.txt)) |
| E30, E31 | Rank 4 (niche size), rank 5 (avoided gene combinations) | Registered, **not run**: the loop stopped after two tests in a row without answer |
| E33 | From the physician's remarks: does the amount smoked act through a threshold at 15 cigarettes a day? | **Uninformative**: a threshold and a graded effect describe the data about as well ([log](results/smoking_threshold_log.txt)) |
| E34 | From the physician's remarks: a dose shape of disruptors that does not follow the dose; mixtures | **Uninformative**: four chemicals readable of nine, none passing; the mixture could not be tested. These data cannot answer ([log](results/disruptor_dose_shape_log.txt)) |
| E35 | From the physician's remarks: gamma-GT and later death from cancer | **Not kept** under the registered bar: absent in 1999–2004 (+0.064), clear in 2005–2014 (+0.190, likelihood ratio 16.44), +0.126 [+0.063, +0.189] over all waves; stronger still for other deaths. A sign of general state, not a cancer marker ([log](results/gamma_gt_log.txt)) |
| E36 | From the physician's remarks: organic buyers at equal intake of fruit and vegetables (a proxy) | Buyers eat more of the proxy and the proxy goes with more pesticide metabolite (both **confirmed**); holding it equal cuts their excess from +25 % to +14 % but does not show them lower (**refuted**) ([log](results/organic_equal_intake_log.txt)) |
| E37 | After the owner's clarification that the markers named were examples: 32 routine blood markers (14 new) against death from cancer | No new marker kept; the liver group adds nothing; the one marker that passes (red cell distribution width, already known) is shared with other deaths (all three **refuted**) ([log](results/biomarker_panel_log.txt)) |
| E38 | Third model R, stage 1: do the cancer excesses in transplant recipients and in people with HIV (published tables) agree with the population stage of R, and with the null lymphocyte result of E37? | The transplant table predicts the HIV table up to one common factor (**confirmed**, p 0.009), but the strict one-factor form is **refuted**, and virus-driven cancers are not shown to scale differently. A linear link between lymphocytes and cancer death is **refuted**; a tail link (effect about 0.03 per SD, too small for E37 to see) **survives**. Nothing is fitted to this programme's deaths. |
| E39 | Third model R, stage 2: does the shape of the T-cell arrangement in breast tumours (a topological ring score, Betti number 1) tell anything about death from breast cancer (METABRIC images, Basel replication)? And do generic or breast-specific tissue markers carry the information? | Topology: **uninformative**, as declared before the run (its positive control failed: a planted ring was found in only 67 % of images), so the outcome was never read for it. Markers: the breast-specific ones (ER, HER2, PAM50, IntClust) add information (**confirmed**); the generic ones (immune fraction, CD8 density, Ki-67) add nothing beyond them (**refuted**). |
| E40 | Third model R, stage 3: does the immune phenotype of the tumour (desert, excluded, inflamed) order the response to an immunotherapy (IMvigor210)? | The four published answers are recovered. The order is seen (20 %, 25 %, 31 % responders) but the trend is not shown (odds ratio 1.32, p 0.17): **refuted** at the registered size. Generic markers (mutational burden, neoantigens) hold ([log](results/immunotherapy_phenotype_log.txt)) |
| E41 | Third model R, therapy stage, in a randomised trial (I-SPY2, pembrolizumab against paclitaxel) | **Not registered**: the power study before registration (rule P0) gave 0.495; owner's decision not to spend the data ([proposals](docs/PROPOSITIONS-MODELES.md)) |
| E42 | Lymphopenia and later death from cancer (NHANES); does the excess sit in the low tail, as R's surviving link predicts? | The published answer (Warny 2020, 1.67) is **recovered**: 1.59 [1.21, 2.10]. The excess sits in the **low tail** (**confirmed**); the straight line is flat (-0.026 per SD), as R's tail link predicted. Lymphopenia goes as much with other deaths (read-out): a sign of general ill health as much as of cancer ([log](results/lymphopenia_tail_log.txt)) |
| E43 | Do PFAS, cadmium, lead, CRP or hepatitis C lower immune cells (NHANES; no death read)? | **No** for cell numbers: none lowers the lymphocyte count (all six **refuted**); CRP goes with more lymphopenia; changes in methylation shares vanish once converted to cell counts. Immune function is not tested ([log](results/factors_immune_markers_log.txt)) |
| E45 | Do depressive symptoms (PHQ-9) go with fewer lymphocytes or a higher neutrophil-to-lymphocyte ratio (NHANES, no death read)? | **Yes, but small**: per SD of score, lymphocytes 0.015 SD lower and the ratio 0.031 SD higher (all four lines **confirmed**; a 0.05 SD weakening excluded); lymphopenia OR 1.20 as a read-out. Cell numbers only, no cancer reading ([log](results/depression_lymphocytes_log.txt)) |
| E44 | Do serum PFAS lower vaccine antibody (immune FUNCTION; NHANES, ages 12-49)? | **Partly**: rubella antibody is 8.8 % lower per doubling of the summed PFAS (**confirmed**; the published -13 % in teenagers is recovered); hepatitis B antibody is not lower (**refuted**, OR 1.05). Cross-sectional, no cancer reading ([log](results/pfas_antibody_log.txt)) |
| E46 | Does a genetically higher lymphocyte count lower the risk of immune-controlled cancers (melanoma, lymphoma) more than weakly controlled ones (Mendelian randomisation, free GWAS Catalog data)? | **No (refuted)**: the contrast is +0.056 (SE 0.055), not negative, and an effect as large as the published anchor (0.84) is excluded; colorectal and breast risk are slightly lower per SD as read-outs. Lifelong genetic differences, not a test of the low tail of E42 ([log](results/mr_lymphocytes_cancer_log.txt)) |
| E50 | Does the arrangement of T cells in breast tumours (largest H1 persistence, rings around an empty centre) go with death from breast cancer beyond cell densities? A redesign of E39 chosen by a power study, two cohorts pooled | **No (refuted)** for an effect of 1.25 per SD or more on the score: hazard ratio 0.987 [0.870, 1.119], likelihood ratio 0.04 (bar 3.84); both cohorts alone agree in sign; all safeguards passed. Power 0.87 to 0.89 at 1.25 per SD, 0.66 to 0.70 at 1.19 to 1.21: smaller effects are not excluded. Associations in tissue ([log](results/topology_redesign_log.txt)) |
| E47 | Can the measured growth of blood clones (0.069 per year) replace the fitted growth in the cell model of cancer deaths (NHANES 1999-2014, 1,035 deaths)? | **No (refuted)**: fixing it costs a likelihood ratio of 18.64 (bar 3.84); the data prefer 0.091 and reject values below 0.081. Model C2 only; blood-clone growth need not apply to solid-tumour precursors ([log](results/measured_growth_log.txt)) |

**Reusable cell model.** The engine of E17–E18 is available as a standalone module, with examples and tests, for other work: [`cellmodel/`](cellmodel/README.md). Since 22 November 2026 it also handles several rare events before the clone, the clone itself (chance of dying out, size, number of visible clones at an age), exposures that change or fade, and a registry of parameter sets in which every number carries its source. It was extended from published work of other groups (the R package `msce`; Brouwer, Meza and Eisenberg; Dewanji, Venzon and Moolgavkar; Watson, Blundell and colleagues), and the same engine describes other subjects than cancer; none of those was tested here.

Unweighted: these describe the people examined, not a population. Deaths, not diagnoses. Nothing about
children. Pre-registrations: `protocol/PREREG-E1` to `PREREG-E43` and `PREREG-E24b`; deviations and post-hoc checks, with
their direction, in [`protocol/AMENDMENTS.md`](protocol/AMENDMENTS.md); ledger rows C-021 to C-067. A synthesis in French: [`docs/SYNTHESE-E1-E9.md`](docs/SYNTHESE-E1-E9.md). A second student book, in French and English, on what a personal risk model would need before being of use — a research proposal, not a health guide: [`paper/book2/`](paper/book2/README.md).
Memos 21 to 48 to Dr Maurin (in French) in [`docs/MEMO-Dr-Maurin.md`](docs/MEMO-Dr-Maurin.md);
course module 8 in [`cours/08-exposition-revenu-horloges.md`](cours/08-exposition-revenu-horloges.md).

## VIII. The method in one page, and the seven layers (December 2026)

*Section written on 2026-12-13 by a language model (Claude); not human-checked. Research only: no clinical advice and no treatment claim.*

**The loop.** One sentence: the rule is written before the result is looked at.

1. **Rule first.** The question, the numerical threshold and the way to conclude are committed before the computation.
2. **Frozen script.** The script is pinned by its sha256 hash.
3. **One run, one analysis.** No re-run because a result displeases.
4. **Three comparators.** Matched chance (a random object that resembles the real one), the wrong object (the prediction made for another gene), a baseline without the model (an observed mean, the text alone).
5. **Publish failures** like successes, with numbers and limits.
6. **Write what follows**, or what the result closes.

**One worked example** (a failure, kept as a bench slot): CellGemma blended with the observed mean on human iPSC knockdowns, three control contexts. Rule: gain of at least +0.0035 with the 95 % interval above 0 ([rule](protocol/CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md)). Script `sim/t4_cellgemma_ipsc_ctx3.py`, sha256 `e7330f9f…`. One run of 240 rows, one analysis. Result: −0.0358 [−0.0488, −0.0219], **FAIL**; the prediction for another knockdown gives −0.0462; the validation guard picks a zero weight ([facts](results/cellgemma_ipsc_ctx3_20261212_facts.md)).

**The seven layers** (each has a check that can make it fail): C0 data · C1 frozen bench · C2 neural knowledge · C3 structure (knowledge graph, topology, graph geometry, latent space) · C4 dynamics (equations and solver) · C5 formal (Lean) · C6 verdict.

| Document | Français | English |
|---|---|---|
| Journal of the laboratory (the reference for the loop and the layers) | [`docs/JOURNAL-SOCRATE-2026-12.md`](docs/JOURNAL-SOCRATE-2026-12.md) | — |
| Manifesto (eleven principles, with sources) | [`docs/MANIFESTE-2026-12-FR-EN.md`](docs/MANIFESTE-2026-12-FR-EN.md) | same file, second part |
| Framework: method in one page, seven layers, state of each | [`docs/FRAMEWORK-SOCRATE-2026-12.md`](docs/FRAMEWORK-SOCRATE-2026-12.md) | [`docs/FRAMEWORK-SOCRATE-2026-12-EN.md`](docs/FRAMEWORK-SOCRATE-2026-12-EN.md) |
| Looking back, and roadmap | [`docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12.md`](docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12.md) | [`docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12-EN.md`](docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12-EN.md) |
| Global roadmap and proposed collection protocol | [`docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md`](docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md) | [`docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12-EN.md`](docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12-EN.md) |
| **NBI architecture, vision & 5-repo roadmap (2026-12-26)** | [`docs/NBI-ARCHITECTURE-2026-12.md`](docs/NBI-ARCHITECTURE-2026-12.md) | [`docs/NBI-ARCHITECTURE-2026-12-EN.md`](docs/NBI-ARCHITECTURE-2026-12-EN.md) |
| **`JEPA-Gene` (Plan A · `C2-DNA`) plan & `NBI-DNA-1` prereg** | [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md) | [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md) |
| Agent tool models (Plane C): `JEPA-BioLM` & `JEPA-LeanLM` | [`docs/JEPA-BIOLM-INTEGRATION-2026-12.md`](docs/JEPA-BIOLM-INTEGRATION-2026-12.md) (FR brief) | [`docs/JEPA-LEANLM-INTEGRATION-2026-12.md`](docs/JEPA-LEANLM-INTEGRATION-2026-12.md) (FR brief) |
| Frozen-bench registry (49 slots, 46 SHA-256 pinned) | [`protocol/NBI-BENCH-REGISTRY.psv`](protocol/NBI-BENCH-REGISTRY.psv) | same file (machine-readable) |

**State on 2026-12-13, with sources.** Registered results of 12 and 13 December: CellGemma on iPSC with three contexts, FAIL ([facts](results/cellgemma_ipsc_ctx3_20261212_facts.md)); latent probe, registered PASS at the last layer (rho +0.046) but below the text baseline (0.094) ([facts](results/cellgemma_latent_probe_20261213_facts.md)); length guard and decoders, no change ([facts](results/guard_replay_20261213_facts.md)); co-mutation geometry on a third cancer type (breast), FAIL, difference 0.000 ([facts](results/d234_p1_third_cancer_20261213_facts.md)); replay of two 2026 papers on their public data ([first](results/mait_enterococcus_replay_20261212_facts.md), [first, second test](results/mait_nb_replay_20261213_facts.md), [second](results/nrts_replay_20261213_facts.md)). Lean: 289 `theorem` declarations in 19 files under `lean/` (counted with `git grep -c -E '^\s*theorem ' -- '*.lean'`; the three versions of `TopoStability` carry the same 21 statements). Results database: [`aureliadb/`](aureliadb/README.md), 326 experiments.

🇫🇷 **En français.** La méthode tient en une phrase : on écrit la règle avant de regarder le résultat. Règle écrite avant, script figé par son empreinte, un run, une analyse, trois rivaux (hasard apparié, mauvais objet, base sans modèle), échec publié comme la réussite. Lire d'abord [`docs/JOURNAL-SOCRATE-2026-12.md`](docs/JOURNAL-SOCRATE-2026-12.md), puis [`docs/FRAMEWORK-SOCRATE-2026-12.md`](docs/FRAMEWORK-SOCRATE-2026-12.md) (section 1 : la méthode en une page). Recherche uniquement : aucun conseil de santé.

---

## IX. Neuro-Bio-Informatics (NBI) — global architecture, vision and roadmap (updated 2026-12-26)

*Section added 2026-12-17 and updated 2026-12-26 by a language model (Antigravity / Gemini); not human-checked. `Feedback read: REV-2026-12-14-07`. Architecture and roadmap only — no new biological result, no new GPU training run, and no clinical, diagnostic, prognostic, or therapeutic claim. Full bilingual specification: [français](docs/NBI-ARCHITECTURE-2026-12.md) · [English](docs/NBI-ARCHITECTURE-2026-12-EN.md).*

**Vision.** Build an open, verifiable, falsifiable research chain from DNA/epigenetic sequence (`JEPA-Gene`) and cellular perturbation (`CellGemma`) to spatial tissue (`OrgaCell`), organ (`OrgaGemma`), public cohort, and formal proof, where every neural model (biological or engineering) is subordinated to an independent oracle, a model-free baseline, and a cumulative store of successes, nulls, and refutations (`AureliaDB`, **360** experiments on `main`).

The **NBI** architecture organizes **seven** core components into **three strictly separated planes** over layers `C0`–`C6`, guarded by **fail-closed firewall rules (`F1`–`F7` + `F3b`)** verified by [`sim/nbi_architecture.py`](sim/nbi_architecture.py) (`26/26` checks):

```mermaid
flowchart LR
    subgraph A["Plane A — Biological & Empirical (C2-DNA, C2–C4)"]
        JG["JEPA-Gene (C2-DNA)<br/>DNA / CpG grounding"] -->|"guard F3b"| CG["CellGemma<br/>perturbation & latent"] -->|"guard F3"| OC["OrgaCell<br/>spatial & topology"] --> OG["OrgaGemma<br/>organ / metastasis"]
    end
    subgraph B["Plane B — Symbolic & Verdict (C3, C5, C6)"]
        ONG["OncoGraph<br/>R1–R3 anti-leak (569c/1577e)"] <--> LEAN["Lean 4 (C5)<br/>23 files · 376 thms"]
        ONG --> ADB["AureliaDB (C6)<br/>360 experiments"]
        LEAN --> ADB
    end
    subgraph C["Plane C — Agent Tools (non-biological)"]
        BIO["JEPA-BioLM<br/>Python code"]
        LLM["JEPA-LeanLM<br/>Lean 4 tactics (CPU)"]
    end
    C1["C1 Frozen Bench<br/>NBI-BENCH-REGISTRY.psv (49 slots)"] --> A
    A -->|"3 rivals + F4"| ONG
    A -->|"3 rivals"| ADB
    BIO -->|"pytest + F1 (helpers only)"| C1
    LLM -->|"lake env lean + F2"| LEAN
    C1 -.->|"train-only post-d3e0aeb (F6)"| BIO
    LEAN -.->|"statements only, train-only (F6)"| LLM
```

> **Firewall summary.** `JEPA-Gene` (Plan A · `C2-DNA`, biological DNA/epigenetic sequence model) is strictly separated from `JEPA-BioLM` (Plan C · `agent_tool`, Python bioinformatics code model): `JEPA-BioLM` cannot predict biology or feed `JEPA-Gene`/`CellGemma` (`F1`), raw `JEPA-Gene` cannot flow downstream without Guard `F3b` beating plain `GC/CpG/k-mer` on held-out chromosomes (weight `0` allowed), `JEPA-LeanLM` never certifies Tier A without external `lake env lean` + `#print axioms` + human statement review (`F2`), raw `CellGemma` requires Guard `F3`, held-out splits never enter training (`F6`), synthetic `cpu_fallback` scores never enter `AureliaDB` (`F7`), and clinical outputs are strictly forbidden (`F5`).

| Component | Plane / Layer | Role | Audited state on 2026-12-26 |
|---|---|---|---|
| **JEPA-Gene** | A · `C2-DNA` | Biological DNA/epigenetic sequence model grounded in Apache-2.0 `JEPA-DNA` (`arXiv:2602.17162v4`) | Phase `G0` done: CPU scaffold ([`sim/jepa_gene_scaffold.py`](sim/jepa_gene_scaffold.py), `12/12`), Guard `F3b`, pre-reg [`NBI-DNA-1`](protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md) (`< 500 MiB` FP16 on `chr20–22` vs `GC/CpG/k-mer` & ungrounded backbone; clinical variants excluded), and `15` uncompiled Lean invariants ([`lean/JepaGeneInvariants.lean`](lean/JepaGeneInvariants.lean), Tier X). Phase `G1` pending T4/CPU run. |
| **CellGemma** | A · `C2` (`C3` latent) | Knockdown prior & latent space (`google/cellgemma-e4b`, 16-bit T4, not trained here) | PASS on likely-seen lines (`K562` `+0.0067`, `Jurkat` `+0.0086`, G4 5-vs-3 `+0.0012`); **FAIL** on primary `CD4+` (`−0.0069`), `iPSC` (`−0.0093`, 3-ctx `−0.0358`, guard `= 0`); latent probe `+0.046` below text `0.094`. |
| **OrgaCell** | A · `C3`–`C4` | Spatial bridge & discrete topology (`orgacell/`, `A2`, Ricci, `O(d)` sheaf, Hodge) | Measured signatures pass (`HepG2` liver `p = 0.015`); CellGemma-predicted signatures show **no signal** (thymus `p = 0.975`, liver `p = 0.25`); `D234` breast **FAIL** (`0.000`, `p = 1.0`). |
| **OrgaGemma** | A · `C2`–`C3` | Organ / metastatic-site tropism (`orgagemma/`, MSK-MET holdout `n = 4,675`) | `v3` **FAIL** (`+0.003`); `v4` **PASS** (`+0.042`); `v5` **PASS** (`+0.029`, median `26.7%` random-panel share in `D235`). |
| **OncoGraph** | B · `C3` | Ontology evidence graph (`ontology/`, `lean/OncoDSL/`, `R1`–`R3`, strict rollup) | `569` concepts, `99` cohorts, `76` claims, `65` external results, `1,577` edges, `0` leak errors (**Loops 1–20** merged on `main`, **Loop 21** open in `PR #539`; **AureliaDB** `360` experiments / `2,575` edges). |
| **JEPA-BioLM** | C · `agent_tool` | Bioinformatics Python code model (`HiveMind`, `Qwen2.5-Coder-7B` 4-bit LoRA) | Start `85.48`; B1 `78.30` (**FAIL**, unpromoted); B2 `85.73` (`5` seeds, **FAIL / `NOT_MET`** vs `>= 89`, unpromoted); `HiveMind` `DPO v4` (`2026-12-23`) `3/3` Bio seeds `MET`; **B3** 36-algorithm bank (`212` DPO pairs) staged; Axe 1 (`VICReg` + `diversity_loss` + `SGDM` + `LeJEPA`) prepared for `JEPA-X²`. |
| **JEPA-LeanLM** | C · `agent_tool` | Lean 4 tactic proposer & trap ranker (`HiveMind`, `1.54B`/`7.6B`, CPU `0 MiB` VRAM) | Trap v3 AUROC `0.638` (`tactic_reverse` `0.493`, chance); MiniF2F `pass@1` `12.5%` (`6/48`); bridge shipped ([`sim/jepa_leanlm_bridge.py`](sim/jepa_leanlm_bridge.py)), 168-task split published & `41`-task `test_ext` CPU benchmark pre-registered ([`JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md`](protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md)). |

**Integrated substrates & control suites (updated 2026-12-26, see §§10–11 of NBI spec):**
- **Lean 4 base** (`lean/`, Plane B · `C5`): `23` files (`376` thms, `0 sorry`). Across `21` `results/lean_gate_*.txt` logs, **`10/19`** original files have SHA-256-matched `ESTABLISHED` producer+examiner logs; `VerdictArithmetic.lean` awaits `v7` re-gate; **`4` December 2026 modules** (`BioAlgorithms.lean` `33`, `AlcoholCancerModel.lean` `19`, `ExposomeCancerModel.lean` `20`, `JepaGeneInvariants.lean` `15` thms) are **uncompiled on this CPU VM** (Tier X until external `lake env lean` + `#print axioms`).
- **CVODE solver & exact checkers** (`numerics/`, `sim/{witness_check,enclosure,solver_error}.py`, Plane A · `C4`): external `rusty-sundials @ 122b6e8` checkout absent locally; recorded `switch_dynamics_20261212b_log.txt` passes `4/4` Lean-backed runtime checks at `rtol = 1e-10`; live `witness_check.py` `5/5` (`1` pos + `4` neg); live `solver_error.py` max error/tol `7.824` (`< 10`, Tier C prose lemma); recorded `enclosure_log.txt` `6/6` (`3` pos + `3` neg, `1,822 s`, Tier C).
- **Domain layers** (`layers/`, `L1`–`L6` + `intake`, Plane B · distinct from epistemic `C0`–`C6` and planes `A`/`B`/`C`): `261` slots (`126` `DESIGNED`, `132` `PRIOR`, `3` `FITTED`, **`0` validated**); L1 `GATE.md` **`0/19` `TESTED-PASS`** (`6` `TESTED-FAIL`, `1` `TESTED-INCONCLUSIVE`, `12` `UNTESTED`). Live controls pass (`validate`, `extra_lint` `14/14`, `layers_schema_check` `17` valid + `101` invalid / `664/672` mutants killed, `layers_intake_validate` `ACCEPTED`, `layers_citation_audit` `802/802` PMIDs with `1` retracted `PMID:35912147` already flagged & excluded).
- **Updated Founding & Vision Papers, Books & Zenodo (`v2.8.0`, 2026-12-26)**: Founding Papers ([EN](paper/foundation/en/foundation_en.pdf) · [FR](paper/foundation/fr/foundation_fr.pdf)) and Vision Papers ([EN](paper/vision/en/vision_en.pdf) · [FR](paper/vision/fr/vision_fr.pdf)) updated through **Loops 1–21**, **`JEPA-Gene` (`C2-DNA`)**, and **`JEPA-DNA` (`arXiv:2602.17162v4`) / `HiveMind` (`JEPA-X²` & `LeJEPA`)** convergence (alongside Student Books 1 & 2 EN/FR). **Zenodo Version 7 DOI**: [`10.5281/zenodo.25652482`](https://doi.org/10.5281/zenodo.25652482) ([record](https://zenodo.org/records/25652482); Concept DOI: [`10.5281/zenodo.24307466`](https://doi.org/10.5281/zenodo.24307466); supersedes Version 6 `10.5281/zenodo.25517575`).

**Five-repository ecosystem & roadmap (`NBI-0` → `NBI-4`, incl. `NBI-2b`):** extends the three-repo loop (`Oncology-Epigenetics`, `OrganonBiosymbolicum`, `Genetic`) with `HiveMind` and `AgoraSwarmHermes` (shared T4 queue `>= 4,300 MiB` free VRAM; CPU-only `JEPA-LeanLM` inference with Cloud Run `min-instances = 0`; `JEPA-Gene` `< 500 MiB` FP16 + `JEPA-X²` `VICReg`/`LeJEPA` evolution request declared via `AgoraSwarmHermes` PR). See [`docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md`](docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md) §§7–8 ([EN](docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12-EN.md)) and [`docs/NBI-ARCHITECTURE-2026-12-EN.md`](docs/NBI-ARCHITECTURE-2026-12-EN.md) §§8 & 11.

---

## ⚠️ Open items

1. **A human has not checked a single extracted value.** The worksheet is
   built and ready: [`data/VERIFICATION-SHEET.md`](data/VERIFICATION-SHEET.md)
   — 40 rows, about a minute each, the four most suspect first. It carries no
   machine reading of any abstract, by design: the verifier opens the source.
   This ranks **ahead** of everything below.
2. **The Lean proofs are not compiled.** Nothing in `lean/` is certified until
   each of the 12 `#print axioms` returns exactly
   `[propext, Classical.choice, Quot.sound]`.
   **Update 2026-11-17, pre-registered gate (`protocol/PREREG-G0.2-lean-gate.md`):
   not established.** Under Lean v4.34.1 / Mathlib v4.34.1 the file does not
   compile: 6 errors in 4 theorems, and 5 of the 11 printed theorems then
   depend on `sorryAx`. The file declares 21 theorems and prints axioms for
   11, not 12. Until a repaired file passes the gate, the sentence in
   section I ("no `sorry` and no added axiom") is unsupported. Log:
   `results/lean_gate_log.txt`.
   **Repair, same day, pre-registered (`protocol/PREREG-G0.2b-lean-repair.md`):
   established for `lean/TopoStability_v2.lean`.** Four proof bodies were
   rewritten; all 21 statements and every definition are mechanically
   identical to the original. All 21 theorems are clean under two pins
   (Lean v4.34.1 and v4.34.0-rc2). The repair was written by the same AI
   agent that ran the gate, and no human has read the proofs. Log:
   `results/lean_gate_v2_log.txt`.
   **Pinned imports (`protocol/PREREG-G0.2c-lean-imports.md`): established for
   `lean/TopoStability_v3.lean`**, which is v2 with nine module imports in
   place of `import Mathlib`. Log: `results/lean_gate_v3_log.txt`.
   A second file, `lean/ToySwitch.lean`, is the positive control of the
   proof pipeline: six kernel-checked theorems on a one-variable switch, a
   known elementary result used in the course (`results/lean_gate_toy_log.txt`).
   **Update 2026-12-13 (written by a language model, Claude; not human-checked):**
   the original `lean/TopoStability.lean` was repaired for Mathlib v4.34.1: six
   proof errors, statements unchanged (commit `5a365ab`, PR #448). A module on
   discrete Ricci curvature and Hodge energy was added,
   `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean` (12 theorems, commit
   `0f356a1`). For these two files the compilation is reported by the commit
   messages only: no gate log was added under `results/`. `lean/` now holds 289
   `theorem` declarations in 19 files; no human has read the proofs.
3. **Dr Maurin has not signed off** the non-therapeutic scope callout — which
   now covers a much larger body of work than when it was drafted.
4. **One database.** Embase, Scopus and Web of Science were unreachable.
   Refutation thresholds for a replication are fixed in advance in the note.
5. **Component A** — reliability of the published grading framework — needs
   reviewers external to this programme. Nothing done since lifts that.

Releases are marked **pre-release** for exactly these reasons.

## Layout

```
paper/direction-d1/   surrogacy determinacy study, both editions
paper/en/ paper/fr/   main oncogenomics study
paper/followup/       follow-up study
paper/addendum/ review/ superseded/
protocol/             pre-registrations, amendments, AI declaration, NBI-BENCH-REGISTRY.psv
data/                 extraction rows, query sets
sim/                  simulation, analysis, and NBI bridge scripts (nbi_architecture.py, jepa_leanlm_bridge.py), fixed seeds
results/              raw output of every run
lean/                 properties of formulas (DualModel, NetworkModel, OncoDSL, ...); gate logs in results/lean_gate_*
numerics/             the switch dynamics integrated with CVODE, checked at run time against Lean statements
ontology/             the knowledge graph (OncoGraph): claims, cohorts, populations, replication links
aureliadb/            the results database (356 experiments on main: positive, null and refuted stored the same way)
orgacell/             spatial/topological organ simulator primitives (OrgaSim-Topo: A2, Ricci, O(d) sheaf, Hodge)
orgagemma/            metastatic-tropism pipeline (confidence-gated epistatic residual)
callens_maurin/       the package: cell model M (kal), network model R (res), statistical model S and dual layer D (xav), level adjustment (lia)
cellmodel/            the engines and the parameter registry (tissues.json)
docs/                 the models explained (MODELE-DUAL.md, MODELE-RESEAU.md), NBI architecture & roadmap, and the memos
```

The four models fit as one chain: M → R → D → level adjustment, with S beside them as a check.
R (the organ as a network of cells, with immune control) changes nothing for the immunocompetent
reference; its components, each with its test and status, are in `callens_maurin/immunity.json`. Proposed improvements, and old tests worth reusing across the models (none run yet): [`docs/PROPOSITIONS-MODELES.md`](docs/PROPOSITIONS-MODELES.md). Do stress, inflammation, viruses and disruptors act on cancer by weakening immunity? Literature and our earlier tests read through model R: [`docs/IMMUNITE-FACTEURS.md`](docs/IMMUNITE-FACTEURS.md) (in French).

## Reproducing

```bash
pip install numpy scipy matplotlib ripser persim
python3 -I -B sim/nbi_architecture.py --audit --with-all        # NBI contract, 44-row SHA-256 registry, F1-F7 firewall, Lean gate SHA-256 audit, CVODE solver & layers audit, OncoGraph, 16 fast controls, OrgaCell, BioLM & LeanLM bridges (add --with-mutation for 672-mutant schema selftest)
python3 -I -B sim/jepa_leanlm_bridge.py --inventory             # Lean 4 theorem inventory & deduplication check (CPU, stdlib only)
python3 -I sim/determinacy_study.py          # headline result
python3 -I sim/determinacy_study.py data/determinacy_rows_pooled.psv
python3 -I sim/required_n.py                 # refutes the sample-size story
python3 -I sim/boundary_proximity.py         # what actually drives it
python3 -I sim/ci_width_floor.py             # the impossible intervals
python3 -I sim/estimand_precision.py         # why the reversal was retracted
python3 cellmodel/example.py                 # the cell model on its own
(cd cellmodel && python3 example_extensions.py)   # more stages, the clone itself, the registry
python3 -P sim/clone_growth_measured.py --selftest   # E22, on simulated clones
python3 -P sim/comutation_topology.py --selftest     # E23, Betti numbers of known shapes
ELENCHUS_ZERO_FIX=1 python3 -P sim/coupling_loop.py --selftest   # E25, about 50 minutes, six processes
ELENCHUS_ZERO_FIX=1 python3 -P sim/dual_model.py --selftest      # E26, about 5 minutes
```

Study I's full set takes roughly 5 h on 2 cores. Seeds fixed throughout. The
scripts for refuted hypotheses are included deliberately: they are part of the
result.

## Licence and citation

Manuscripts and figures [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/);
code and Lean sources [MIT](LICENSE-CODE.txt). See [`CITATION.cff`](CITATION.cff).
