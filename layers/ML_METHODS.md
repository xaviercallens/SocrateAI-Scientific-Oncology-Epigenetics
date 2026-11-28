# ML methods catalogue for the layers (cross-cutting)

Drafted 2026-11-28 by a language model, not reviewed by a human. Method catalogue and test plan only; no result, no performance claim of our own. Serves slots `l1_ml_hybrid_scaffold`, `l5_methods_stack`, `l4_biomarker_panel_design` and the intake layer.

## How to read this file

- Sources were retrieved in this run with PubMed (PMID), Consensus (record with abstract) or alphaXiv (title and snippet). Tier L = cited and retrieved. Reading depth is stated per source: "abstract" (full abstract read), "snippet" (title and first lines only).
- Repair round 2: tier L requires a retrieved abstract. Title-level or snippet-level items (alphaXiv snippets) are tier X in the key list below, wherever the text says "L" for them in older prose. Consensus records marked "no PMID retrieved" are retrieved records with an abstract but without a verified identifier; they are tier L at record level only and need a PMID or DOI to be fully checked.
- Any number below is copied from a retrieved abstract or snippet. It describes that study, not this repository. No number here is a result of ours.
- "Recalled, unretrieved" = known to the model, not retrieved in this run. Tier X. Not evidence.
- The first experiment for each method runs on synthetic data with a known truth, as the repository does for its other tests (simulated null first, threshold and optimiser written down before the run, preflight rules in `program/`). Round 1 proposed them; round 2 wrote `sim/layers_ml_toys.py` for nine of them (see the status column of the failure-mode table below). A toy passing in its planted world shows that the failure mode can occur and that the test detects it. It is not evidence about real data.
- Policy rule 4 applies: nothing here produces a risk or advice for a person. Population-level specifications only.

## Retrieved sources (index)

| Key | Source | Tier and reading |
|---|---|---|
| S1 | de Rooij et al 2025, PLoS Comput Biol, PMID:39847592, DOI:10.1371/journal.pcbi.1012198 | L, abstract |
| S2 | Giampiccolo et al 2026, NPJ Syst Biol Appl, PMID:42204152, DOI:10.1038/s41540-026-00749-5 | L, abstract |
| S3 | Metzcar et al 2024, Front Immunol, review of mechanistic learning in mathematical oncology (Consensus record) | L, abstract; no PMID retrieved |
| S4 | NPE for epidemiological and phylodynamic models, 2026, Proc Biol Sci, PMID:42642063, DOI:10.1098/rspb.2026.1059 | L, abstract |
| S5 | Volkov et al 2026, BioData Min, PMID:42983847, DOI:10.1186/s13040-026-00595-5 (purNPE) | L, abstract |
| S6 | arXiv:2503.12315, SBI under model misspecification (alphaXiv) | X, snippet (title level only; not an abstract) |
| S7 | Akwiwu et al 2026, Med Decis Making, multistate methods with censoring after intervention (Consensus record) | L, abstract; no PMID retrieved |
| S8 | Cheung et al 2022, Br J Cancer, multistate models of cancer natural history (Consensus record) | L, abstract; no PMID retrieved |
| S9 | Soares et al 2026, arXiv, multi-cancer screening multistate identifiability (Consensus record) | L, abstract (preprint, not peer reviewed) |
| S10 | Wiegrebe et al 2024, Artif Intell Rev, deep learning for survival analysis review (Consensus record) | L, abstract |
| S11 | Burk et al 2026, Bioinformatics, neutral benchmark of survival models (Consensus record) | L, abstract |
| S12 | Wang et al 2026, Health Data Sci, survival methods compared for inpatient mortality (Consensus record) | L, abstract |
| S13 | TARGET statement, JAMA 2025, PMID:40899949; BMJ 2025, PMID:40903028 | L, abstract |
| S14 | Design and implementation of target trial emulation studies, JAMA Netw Open 2026, PMID:41712213 | L, abstract |
| S15 | Moccia et al 2024, Eur J Epidemiol, ML in causal inference (TMLE, AIPW, DML) (Consensus record) | L, abstract |
| S16 | Reliable ML in genomic medicine using conformal prediction, 2025, PMID:40066074 | L, abstract |
| S17 | Vazquez and Facelli 2022, conformal prediction in clinical sciences, PMID:35898853 | L, abstract (pre-2023, kept for the review of 14 clinical papers) |
| S18 | arXiv:2505.04568, conformal survival bands under right censoring; arXiv:2512.03738, weighted conformal survival under covariate shift (alphaXiv) | X, snippet (title level only; not an abstract) |
| S19 | CONCH, Nat Med 2024, PMID:38504017 | L, abstract |
| S20 | Wang et al 2024, Nature, CHIEF pathology foundation model (Consensus record) | L, abstract; authors' claims |
| S21 | Thiringer et al 2026, arXiv, scanner-induced shifts and pathology foundation models (Consensus record) | L, abstract (preprint) |
| S22 | Chai et al 2026, J Pathol Clin Res, stain and scanner variation (Consensus record) | L, abstract |
| S23 | OmniNA nucleotide foundation model, NAR 2026, PMID:41854075 | L, abstract |
| S24 | arXiv:2602.16696, simple models versus single-cell foundation models (alphaXiv) | X, snippet (title level only; not an abstract) |
| S25 | Ann Oncol 2021 CCGA third substudy, PMID:34176681 | L, abstract |
| S26 | Cancer Cell 2022 CCGA substudy 1, PMID:36400018 | L, abstract |
| S27 | SYMPLIFY, Lancet Oncol 2023, PMID:37352875 | L, abstract (truncated read, no figures used) |
| S28 | Cancer Cell 2025 review of cfDNA fragmentomics, PMID:41043439; Genome Res 2025 review of AI in cfDNA diagnostics, PMID:39843210 | L, abstract |
| S29 | eLife 2023 SPOT-MAS multimodal methylomics and fragmentomics, PMID:37819044; J Clin Oncol 2025 fragmentomics model for pancreatic cancer, PMID:40311105 | L, abstract opening only |
| S30 | Wade et al 2025, Health Technol Assess, MCED tests for population screening (Consensus record) | L, abstract |
| S31 | Rubinstein et al 2024, CA Cancer J Clin, multicancer detection tests (Consensus record) | L, abstract |
| S32 | Schrag et al 2023, Lancet, PATHFINDER (Consensus record) | L, abstract; industry-funded |
| S33 | Benchmarking foundation models on multimodal MIMIC-IV EHR, 2025, PMID:41406283 | L, abstract |
| S34 | Multimodal large language models in health care, J Med Internet Res 2024, PMID:39321458 | L, abstract opening only |
| S35 | Chelli et al 2024, J Med Internet Res, PMID:38776130 (reference hallucination) | L, abstract |
| S36 | Shankar et al 2026, J Biomed Inform, LLM data extraction for evidence synthesis, PMID:42501879 | L, abstract |
| S37 | arXiv:2610.29812 "Real PMIDs, Wrong Papers" harness design for biomedical claim-verification agents; arXiv:2605.08583 citation hallucination detection (alphaXiv) | X, snippet (title level only; not an abstract) |
| S38 | Machine Learning for Biological Design, 2024, PMID:38468097 | L, abstract |
| S39 | arXiv:2411.02064 amortized Bayesian experimental design for decisions; arXiv:2506.07259 ALINE (alphaXiv) | X, snippet (title level only; not an abstract) |
| S40 | Brauneck et al 2023, federated learning and privacy-enhancing technologies, PMID:36995759 | L, abstract |
| S41 | Mohammadi et al 2026, npj Digit Med, differential privacy for medical deep learning (Consensus record) | L, abstract |
| S42 | Karimi and Gholipour 2023, PMID:37868336; Vasiliuk et al 2023, PMID:37754955; Fu et al 2026, PMID:41344199 (OOD in medical imaging) | L, abstract |
| S43 | Laubenbacher et al 2024, Nat Comput Sci, PMID:38532133; Sadee et al 2025, Lancet Digit Health, PMID:40518342; Olawade et al 2026, Crit Rev Oncol Hematol, PMID:41621635 (digital twins) | L, abstract |
| X1 | Neural ordinary differential equations (Chen and co-authors, 2018) | X, recalled, unretrieved |
| X2 | Conformal prediction foundations (Vovk and co-authors) | X, recalled, unretrieved |
| X3 | Original target trial framework papers (Hernan and Robins) | X, recalled, unretrieved; S13 and S14 are the retrieved substitutes |

## 1. Mechanistic-ML hybrids, neural and universal ODEs

| Field | Entry |
|---|---|
| What it does | Keeps the mechanistic equations and lets a small network learn one unknown term (UDE), or a whole vector field (neural ODE), or wraps ML around a mechanistic model in sequence, in parallel or inside it (S3 gives four categories: sequential, parallel, extrinsic, intrinsic). |
| Serves | L1 `l1_ml_hybrid_scaffold` (pattern D in `layers/L1_general_biology/HYBRID_ML.md`); L2 cancer cards where a tissue term is unknown; L5 `l5_methods_stack`. |
| Data needed | Time series or age-incidence curves; for identifiability, external information on at least one rate. |
| Strengths | Learns unknown terms with less data than a network alone (S1 abstract); mechanistic part keeps signs and scale. |
| Documented failure modes | Parameter estimation is hard with sparse data and short sampling (S1). Standard ensembles of NODE or UDE models can be overconfident outside the training region because members behave alike (S2). Learned term can absorb what the mechanism should explain (design note in HYBRID_ML.md, not a retrieved source). |
| Sources | S1, S2, S3; neural ODE origin X1 (recalled, unretrieved). |
| First synthetic experiment | Simulate the clonal-expansion core with one hidden drift term. Fit (a) core only, (b) UDE with a bounded network and a plausibility penalty as in S1, (c) UDE without penalty. Rule frozen first: success means (b) recovers the planted term better than (c) on held-out ages AND a null world (no hidden term) returns a term within tolerance of zero. Report coverage under a deliberately wrong core (misfit case). Proposed file: a script not yet written (specified only; no file `layers_ml_ude_toy.py` exists). |

## 2. Simulation-based inference and amortised Bayesian inference

| Field | Entry |
|---|---|
| What it does | Learns the posterior of simulator parameters from simulations (neural posterior estimation, NPE); amortised means one trained network answers new datasets in milliseconds. |
| Serves | L1 `l1_ml_hybrid_scaffold` (pattern B); L2 per-tissue calibration; L5 parameter posteriors; L4 tumour-fraction style estimation. |
| Data needed | A simulator that runs fast and a prior; observed data only at the end. |
| Strengths | Works when the likelihood is intractable; NPE avoids handcrafted summaries (S4 abstract); a simulation-trained estimator can give calibrated uncertainty without labelled real cases in a cfDNA tumour-fraction proof of concept (S5 abstract, which itself says larger prospective cohorts are needed). |
| Documented failure modes | Misspecified simulator gives confident wrong answers; dedicated calibration and robust variants are an active topic (S6, snippet). The cfDNA example is proof of concept only (S5). |
| Sources | S4, S5, S6. |
| First synthetic experiment | Planted-parameter recovery on the two-stage clonal model: NPE versus rejection ABC at equal simulation budget. Metrics frozen first: rank-based coverage of the 90 percent region, posterior contraction, and a misspecified-simulator world (extra hidden term) to measure how much coverage is lost. Proposed: a script not yet written (specified only; no file `layers_ml_sbi_toy.py` exists); extends `sim/layers_l1_hybrid_sketch.py`. |

## 3. State-space and multistate models

| Field | Entry |
|---|---|
| What it does | Progressive states (healthy, precursor, cancer, stage) with transition hazards; hidden-state versions when onset is unobserved. |
| Serves | L5 `l5_methods_stack` (multistate and competing risks); L2 colorectal and other cards with precursors; L6 screening-interval scenarios (population level). |
| Data needed | Interval-censored screening or surveillance data, or registry incidence by stage. |
| Strengths | Estimates sojourn time and precursor-to-cancer risk from screening data (S8). |
| Documented failure modes | Treating a time-since-entry (semi-Markov) process as time-homogeneous Markov biases mean sojourn times (S8). With treatment of precursors on detection, only two of six compared methods gave unbiased estimates when hazards depend on time since state entry (S7). Finer stage splits (nine states) worsened convergence and identifiability in simulated MCED data; hierarchical models helped and informative priors introduced bias toward the prior (S9, preprint). |
| Sources | S7, S8, S9. |
| First synthetic experiment | Simulate a three-state process with Weibull sojourn times and censoring after intervention. Compare homogeneous Markov, phase-type and a Bayesian interval-censored method on bias of mean sojourn time and on profile-likelihood identifiability. Rule frozen first: a method is kept for L5 only if its bias is inside a stated band in the semi-Markov world. Proposed: a script not yet written (specified only; no file `layers_ml_multistate_toy.py` exists). |

## 4. Deep and random survival models

| Field | Entry |
|---|---|
| What it does | Time-to-event prediction by Cox, penalised Cox, random survival forests, boosting, DeepSurv, DeepHit and related deep models. |
| Serves | L5 `l5_methods_stack`; L4 prognostic panels (only after external cohorts exist). |
| Data needed | Cohort with follow-up and censoring; enough events per parameter. |
| Strengths | Handle high-dimensional or unstructured inputs such as images, text, omics (S10). |
| Documented failure modes | Many DL survival methods address only single-risk right-censored data and neglect complex settings (S10). In a neutral benchmark of 21 models on 34 low-dimensional datasets no method significantly outperformed Cox proportional hazards (S11). In one inpatient mortality comparison deep models were comparable, not clearly superior, to others (S12, single setting). |
| Sources | S10, S11, S12; original DeepSurv paper X (recalled, unretrieved). |
| First synthetic experiment | Simulate competing-risk data with a nonlinear interaction and a null world with only linear effects. Compare penalised Cox, random survival forest, boosting, one deep model on C-index, integrated Brier score and calibration slope. Rule frozen first: a flexible model enters L5 only if it beats penalised Cox on integrated Brier score in the interaction world without losing in the null world. Proposed: a script not yet written (specified only; no file `layers_ml_survival_toy.py` exists). |

## 5. Causal ML and target trial emulation

| Field | Entry |
|---|---|
| What it does | Specifies the trial one would run, then emulates it in observational data; ML nuisance models inside doubly robust estimators (TMLE, AIPW, double ML) with cross-fitting. |
| Serves | L3 treatment and traditional-intervention evidence cards; L6 exposure questions; the aspirin track; intake protocols. |
| Data needed | Longitudinal observational data with baseline confounders, time zero, eligibility and treatment strategies defined. |
| Strengths | Forces an explicit estimand and assumptions (TARGET reporting guidance, 21 items, S13); ML plus doubly robust estimators reduce plug-in bias (S15). |
| Documented failure modes | Identification depends on assumptions such as no unmeasured confounding; the TARGET guidance asks for sensitivity analyses because estimates depend on them (S13). Naive plug-in of ML predictions gives plug-in bias (S15). |
| Sources | S13, S14, S15; original framework X3 (recalled, unretrieved). |
| First synthetic experiment | Simulate confounded exposure with immortal-time structure and a known effect. Compare naive Cox, a target-trial design with clone-censor-weight, and TMLE. Add a planted unmeasured confounder and report how the estimate moves (sensitivity). Rule frozen first: the pipeline is accepted only if the null effect world returns an interval containing zero at the stated rate. Proposed: a script not yet written (specified only; no file `layers_ml_tte_toy.py` exists). |

## 6. Conformal prediction and calibration

| Field | Entry |
|---|---|
| What it does | Wraps any model to give prediction sets or intervals with a distribution-free coverage guarantee under exchangeability. |
| Serves | L5 `l5_methods_stack`; L4 classifiers; every layer-5 specification that will later carry uncertainty. |
| Data needed | A held-out calibration set from the target population. |
| Strengths | Model-agnostic; used in genomic medicine for drug response and subtype prediction in a perspective review (S16). Extensions exist for right-censored survival and covariate shift (S18, snippet). |
| Documented failure modes | A review of 14 clinical applications found studies done in isolation, without clinician input or method comparisons (S17). Marginal coverage can hide subgroup gaps (subgroup-conformal methods appear in the alphaXiv search, snippet only). Guarantee needs exchangeability, which shift breaks (the reason S18 weighted methods exist). |
| Sources | S16, S17, S18; foundations X2 (recalled, unretrieved). |
| First synthetic experiment | Two subgroups with different noise, then a covariate-shifted test set. Measure marginal and per-subgroup coverage for split conformal, group-conditional and weighted conformal. Rule frozen first: report the coverage gap; a method passes only if the worst subgroup is within a stated margin. Proposed: `sim/layers_ml_toys.py` toy `conformal`; relates to `sim/layers_l5_calibration_sketch.py`. |

## 7. Foundation models for pathology and omics, and their reliability

| Field | Entry |
|---|---|
| What it does | Pretrained encoders for whole-slide images, nucleotide sequences or single-cell data, used as features or fine-tuned. |
| Serves | L4 imaging and histology analyses; L2 tissue-state readouts; L1 epigenetic-state ontology (representations only). |
| Data needed | Slides or sequences with site and scanner metadata; labelled cohort for any downstream claim. |
| Strengths | Pathology models report strong benchmark results (S19 on 14 benchmarks; S20 reports validation on 32 independent slide sets, authors' claim). A nucleotide model reports competitive results on 23 benchmarks (S23). |
| Documented failure modes | Fourteen pathology foundation models were not invariant to scanner shifts; AUC could stay stable while embeddings and calibration changed (S21, preprint). Another study found some models more robust to stain and scanner variation, especially with a few stain-varied slides in training (S22). For single-cell models, a retrieved title states that simple models outperform them on downstream benchmarks (S24, snippet; claim not verified here). Omics foundation model failure literature beyond S24 was not retrieved, tier X. |
| Sources | S19 to S24. |
| First synthetic experiment | No real foundation model needed: simulate frozen embeddings with an added site-specific shift, train a downstream classifier on one site and test on others. Measure AUC, calibration slope and embedding-based site predictability. Rule frozen first: a model's representation is admitted to a layer only if calibration under shift stays inside a stated band, not just AUC. Proposed: `sim/layers_ml_toys.py` toy `fm_shift`. |

## 8. cfDNA methylation and fragmentomics classifiers for early detection

| Field | Entry |
|---|---|
| What it does | Classifies cancer signal and tissue of origin from cell-free DNA methylation, fragment size and end motifs. |
| Serves | L4 `l4_biomarker_panel_design`, L4 catalogue; L5 (as a specification input); L6 early-detection scenarios (population level only). |
| Data needed | Cases and controls from the intended-use population, staged, with follow-up of negatives. |
| Strengths | Methylation features gave the highest sensitivities at 98 percent specificity among ten classifiers in one study; tumour allele fraction predicted performance better than stage or type (S26). Fragmentomics reviews describe growing AI use (S28). |
| Documented failure modes | Sensitivity rises steeply with stage: in one validation set (abstract) specificity was 99.5 percent, overall sensitivity 51.5 percent, stage I 16.8 percent, stage IV 90.1 percent (S25). Systematic review: sensitivity varied with study design, population, reference standard and follow-up; most studies had high risk of bias, mainly limited follow-up of negatives; no completed randomised trial (S30). Case-control designs are exposed to spectrum bias (case mix not matching the screened population); the reviews above document design dependence but do not name a number for it. In a prospective cohort of 6621 analysable participants a signal was found in 92, of whom 35 had cancer and 57 did not (S32, industry-funded). Unknown benefit, harm and overdiagnosis are listed as open (S31). Symptomatic and screening populations differ (S27 studied symptomatic referrals). |
| Sources | S25 to S32. |
| First synthetic experiment | Extends `sim/layers_l4_ppv_table.py`. Simulate a population with a stage-dependent sensitivity curve and a 12-cancer prevalence vector; train on a case-control sample enriched for late stage, test on a screening-like sample. Measure PPV, sensitivity drop from training to deployment mix, and the number of false positives per true positive. Rule frozen first: report the spectrum-bias gap as test minus train sensitivity; no real data. Proposed: `sim/layers_ml_toys.py` toy `mced_spectrum`. |

## 9. Multimodal EHR models

| Field | Entry |
|---|---|
| What it does | Joint models of codes, notes, labs, images and time series. |
| Serves | L5 cohort models later; intake cohort templates (what fields a registry must carry). |
| Data needed | Linked longitudinal records under governance; not available in this repository. |
| Strengths | A benchmark of twelve models on MIMIC-IV found multiple modalities generally improved prediction without added bias (S33, abstract). |
| Documented failure modes | The same benchmark found domain fine-tuning helped unimodal but not multimodal models, and weak task generalisability in large vision-language models (S33). Overview of multimodal LLMs lists challenges (S34, opening only). |
| Sources | S33, S34. |
| First synthetic experiment | Synthetic registry with three modalities where one carries a site artefact. Compare early fusion, late fusion and single-modality baselines under a site change. Rule frozen first: fusion is kept only if it beats the best single modality out of site. Data-gated; low priority. Proposed: a script not yet written (specified only; no file `layers_ml_multimodal_toy.py` exists). |

## 10. LLM agents for literature synthesis, with verification

| Field | Entry |
|---|---|
| What it does | Searches, extracts and drafts evidence tables. This repository already uses agents for cards. |
| Serves | Every layer card; `layers/intake`; the repository's own verification step (retrieve before citing). |
| Data needed | Literature tools returning identifiers and abstracts; a verifier that checks each cited identifier. |
| Strengths | Extraction accuracy ranged 47 to 99.9 percent across 27 studies, better for categorical than numerical fields; hallucination 0.08 to 6 percent, omissions the dominant error (S36). |
| Documented failure modes | Fabricated references: hallucination rates of 39.6 percent (GPT-3.5), 28.6 percent (GPT-4) and 91.4 percent (Bard) for references in systematic-review replication (S35). Titles in the alphaXiv search describe valid identifiers attached to wrong papers and citation hallucination detection tools (S37, snippet only; findings not verified here). Both reviews conclude human verification stays necessary (S35, S36). |
| Sources | S35, S36, S37. |
| First synthetic experiment | Seed a set of claims with ten real and ten planted-false identifiers and wrong-paper pairings. Run the verification step (resolve identifier, compare title and claim to abstract) and report catch rate and false alarm rate. Rule frozen first: a card is accepted only if every identifier resolves and the claim matches the abstract in a second pass. Proposed: `sim/layers_ml_toys.py` toy `citation_audit`. |

## 11. Bayesian optimal experimental design and active learning

| Field | Entry |
|---|---|
| What it does | Chooses the next measurement, cohort or assay by expected information gain or value of information. |
| Serves | `layers/intake` data-request ranking (GL3); L4 panel design; L1 which perturbation to measure. |
| Data needed | A model with a prior and a utility; a candidate design list with costs. |
| Strengths | Surveys of adaptive design in biology: Bayesian optimisation, bandits, reinforcement learning, optimal design, active learning (S38). Amortised designs that jointly learn inference and acquisition exist (S39, snippet). |
| Documented failure modes | Designs optimal for parameter information may be suboptimal for downstream decisions (a goal-oriented design paper appears in the same search, snippet only). Expected information gain needs a likelihood or a simulator, so misspecification carries over from section 2. |
| Sources | S38, S39. |
| First synthetic experiment | Ranking of three candidate data requests for the clonal core (add a clone-growth measurement, add a second age range, add a perturbation). Compute expected posterior variance reduction on the planted parameter by simulation and compare with the true reduction after the data are generated. Rule frozen first: the ranking is trusted only if the predicted and realised order agree in at least a stated share of repeats. Proposed: a script not yet written (specified only; no file `layers_ml_boed_toy.py` exists). |

## 12. Federated learning and differential privacy

| Field | Entry |
|---|---|
| What it does | Trains across sites without pooling records; DP adds noise for a formal privacy budget. |
| Serves | `layers/intake` cohort protocols; L5 external validation across sites. |
| Data needed | Multiple sites with harmonised schemas. |
| Strengths | Scoping review on federated learning, DP and secure computation with legal questions under GDPR (S40). |
| Documented failure modes | DP at moderate budgets (epsilon about 10) kept clinically acceptable performance in the reviewed studies; strict privacy (epsilon about 1) often lost substantial accuracy, worse in small or heterogeneous datasets, and DP could widen subgroup gaps (S41). Reporting of privacy parameters is inconsistent (S41). |
| Sources | S40, S41. |
| First synthetic experiment | Simulate five sites with different case mixes. Compare pooled, federated averaging and federated with clipping and noise at several budgets on calibration and the worst-site error. Rule frozen first: worst-site calibration gap is the pass criterion, not mean AUC. Proposed: a script not yet written (specified only; no file `layers_ml_federated_toy.py` exists). Data-gated for real use. |

## 13. Uncertainty quantification and out-of-distribution detection

| Field | Entry |
|---|---|
| What it does | Flags inputs the model was not trained for and attaches uncertainty to outputs (ensembles, evidential models, feature-space methods). |
| Serves | L5 gate before any output; L4 classifiers; L1 hybrids (S2). |
| Data needed | Training distribution description; held-out shifted sets. |
| Strengths | Multi-task training improved calibration and a spectral feature method detected shifted images in segmentation (S42, 2023). |
| Documented failure modes | In 3D medical segmentation, none of the tested OOD methods reached acceptable performance in the designed challenges; best mean false-positive rate at 95 percent true positives was 0.59 for general methods and 0.31 for segmentation-specific ones (S42). Evidential methods can over-penalise ambiguous in-distribution cases (S42, D-EDL abstract). Ensembles can be overconfident out of distribution (S2). |
| Sources | S2, S42. |
| First synthetic experiment | Train on one region of a synthetic input space; test far, near and ambiguous regions. Compare ensemble spread, conformal sets and a distance-based score on false-positive rate at fixed detection. Rule frozen first: a score is used as an L5 gate only if it detects the planted far shift and keeps ambiguous in-distribution cases above a stated acceptance rate. Proposed: `sim/layers_ml_toys.py` toy `ood`. |

## 14. Digital twins

| Field | Entry |
|---|---|
| What it does | A continuously updated virtual model synchronised with data; reviews define components (patient, data connection, patient-in-silico, interface, synchronisation) (S43). |
| Serves | Long-term target for L2, L3, L5. Not buildable now; the repository has no patient-level data and policy rule 4 blocks person-level outputs. |
| Data needed | Longitudinal multimodal data plus validated mechanistic models. |
| Strengths | Combining AI and mechanistic modelling to offset the limits of each (S43). |
| Documented failure modes | Reviews list data integration, model validation, computational scalability and ethical governance as unresolved (S43, oncology review abstract). |
| Sources | S43. |
| First synthetic experiment | Population-level only: a synthetic cohort of "twins" of the clonal model with data assimilation. Test whether state estimates converge to the planted state and whether the twin degrades when the mechanism is wrong. Rule frozen first: report divergence under a wrong mechanism. Proposed: a script not yet written (specified only; no file `layers_ml_twin_toy.py` exists). |

## Order of trial and layer map

Order logic: cheap wrappers and baselines first, simulation-only methods that exercise the existing clonal core next, data-gated methods last. Nothing moves a slot above PRIOR without the ladder in `layers/POLICY.md`.

| Order | Method | Layers and slots | Gate |
|---|---|---|---|
| 1 | Conformal prediction and calibration (section 6) | L5 `l5_methods_stack`, L4 | synthetic only; wraps anything |
| 2 | Multistate and competing-risk baseline (3) | L5, L2 colorectal, L6 scenarios | synthetic, then registry aggregates |
| 3 | Penalised Cox and benchmark of flexible survival models (4) | L5 | flexible model must beat the baseline on frozen rule |
| 4 | Simulation-based inference on the clonal core (2) | L1 `l1_ml_hybrid_scaffold`, L2 | extends the L1 sketch script |
| 5 | Universal ODE with plausibility penalty (1) | L1 `l1_ml_hybrid_scaffold` | only after 4; null world required |
| 6 | Bayesian experimental design for data requests (11) | intake, L4 `l4_biomarker_panel_design`, L1 | after 4, needs a posterior |
| 7 | MCED and fragmentomics spectrum-bias simulation (8) | L4, L6 scenarios | extends the PPV table; no real data |
| 8 | UQ and OOD gates (13) | L5 gate, L4, L1 | after 1 |
| 9 | LLM agents with an identifier verification step (10) | all cards | continuous; verification rule already binding |
| 10 | Target trial emulation and TMLE (5) | L3, L6, aspirin track | needs a cohort through intake |
| 11 | Federated learning and DP (12) | intake, L5 | needs two or more sites |
| 12 | Pathology and omics foundation models (7) | L4, L2 | needs images or omics and site metadata |
| 13 | Multimodal EHR models (9) | L5 | needs governed linked records |
| 14 | Digital twins (14) | L2, L3, L5 | last; blocked by rule 4 until external validation |

## Open points

- Not retrieved: any source on omics foundation model failure beyond one title-level item (S24); original neural ODE, DeepSurv and conformal papers (X1, X2); a numeric estimate of spectrum bias for MCED tests.
- Preprints (S9, S21, arXiv items) are not peer reviewed and are marked as such.
- Items read as snippet only (S6, S18, S24, S37, S39) support the existence of the method line, not any finding.

---

# Round 2 additions

Drafted 2026-11-28 by a language model, not reviewed by a human. Scope of this round: the named gaps (graph and knowledge-graph methods, transformer EHR survival models, spatial and single-cell foundation models, generative models, reinforcement learning and bandits, transfer and multi-task learning, AI evidence-synthesis audit), a per-layer map, a failure-mode test for every family, executable toys, and a dispatch table for the autonomous loop. Round 1 text above is unchanged except one sentence in "How to read this file".

## Round 2 retrieved sources (index)

Same conventions as above. Reading depth: "abstract" means the full abstract was read in this run. Numbers are copied from abstracts and describe those studies only. Records marked "no PMID retrieved" came from Consensus.

| Key | Source | Tier and reading |
|---|---|---|
| S44 | Huang et al 2024, Nat Med, TxGNN graph foundation model for zero-shot drug repurposing (Consensus record) | L, abstract; authors' benchmark claims |
| S45 | Wei et al 2026, Bioinformatics, KG-Bench, GNN benchmark on Open Targets drug-disease links (Consensus record) | L, abstract |
| S46 | Abo-Dahab et al 2026, Discover Artif Intell, pharmacology knowledge graph with temporal split (Consensus record) | L, abstract |
| S47 | Manian et al 2021, Front Cell Dev Biol, GNN link prediction in gene-disease and disease-drug graphs, PMID:34604234, DOI:10.3389/fcell.2021.732370 | L, abstract; pre-2023, non-oncology disease, kept only as a plain statement of the method |
| S48 | Gadd et al 2026, npj Digit Med, SurvivEHR competing-risk time-to-event foundation model (Consensus record) | L, abstract |
| S49 | Rao et al 2026, npj Digit Med, TRisk transformer survival model, heart failure (Consensus record) | L, abstract; not an oncology study |
| S50 | Guo et al 2026, JAMIA, systematic review of foundation models for structured EHR (Consensus record) | L, abstract |
| S51 | Kedzierska et al 2025, Genome Biol, zero-shot evaluation of single-cell foundation models (Consensus record) | L, abstract |
| S52 | Gaballa et al 2026, bioRxiv, benchmarking single-cell foundation models in a zero-shot setting (Consensus record) | L, abstract (preprint, not peer reviewed) |
| S53 | Wang et al 2025, Nucleic Acids Res, FmH2ST spatial expression from histology with a foundation model, PMID:40923764, DOI:10.1093/nar/gkaf865 | L, abstract; authors' claims |
| S54 | Foppa et al 2025, Ann Surg, AI synthetic data for a surgical trial design, PMID:40767615, DOI:10.1097/SLA.0000000000006871 | L, abstract; some authors are affiliated with the generator vendor |
| S55 | Catanuto et al 2026, Eur J Surg Oncol, GAN synthetic breast cancer registry cohort and survival analysis, PMID:42430882, DOI:10.1016/j.ejso.2026.111996 | L, abstract |
| S56 | Banumathi et al 2025, Cureus, reinforcement learning in personalised medicine review, PMID:40406780, DOI:10.7759/cureus.82756 | L, abstract; narrative review |
| S57 | Irie et al 2026, Ther Drug Monit, reinforcement learning for model-informed precision dosing review, PMID:42905972, DOI:10.1097/FTD.0000000000001540 | L, abstract; narrative review |
| S58 | Wang et al 2023, Pharm Stat, top-two Thompson sampling for adaptive phase II/III trials; Kojima 2023, Artif Intell Med, bandits for dose-finding designs; Berry 2025, J Clin Med, adaptive Bayesian trials (Consensus records) | L, abstract; simulation and review papers |
| S59 | Wu et al 2024, npj Precis Oncol, multi-task learning across three TCGA cancers; Liu et al 2026, Genes, TMO-Net+ multi-omics pre-trained network; Wen et al 2025, Brief Bioinform, federated transfer learning with differential privacy for multi-omics survival (Consensus records) | L, abstract |
| S60 | Naser 2026, arXiv, cross-model citation fabrication audit; Zhao et al 2026, arXiv, non-existent references at scale; Xu et al 2026, arXiv, GhostCite citation validity (Consensus records) | L, abstract (preprints, not peer reviewed) |
| X4 | Retraction databases and their coverage of AI-cited references | X, recalled, unretrieved: no retrieved source states how often LLM-cited references are retracted papers |
| X5 | Original graph convolution, conditional GAN for tabular data and Thompson sampling papers | X, recalled, unretrieved |

## 15. Graph neural networks and knowledge graphs, with link prediction for repurposing

| Field | Entry |
|---|---|
| What it does | Builds a graph of drugs, targets, pathways and diseases and predicts missing edges (candidate drug-disease links) with embeddings or graph neural networks. Hypothesis ranking only. |
| Serves | L3 `l3_repurposed_other`, `l3_combination_interaction`, `l3_resistance_evolution`, `l3_lever_taxonomy` (graph schema); L1 `l1_hallmarks_ontology` (pathway nodes). |
| Data needed | A versioned knowledge graph with dated edges (for a temporal split) and curated hard negatives. |
| Strengths | A graph foundation model reported higher zero-shot indication prediction than eight methods and gave multi-hop explanations, with predictions that matched prior off-label use (S44, authors' claim). A benchmark of six GNN architectures reported AUC 0.91 for the best and defined a leakage-controlled retrospective split (S45). |
| Documented failure modes | Under a strict temporal split with failed-assay negatives, removing the chemical-structure encoder did not hurt and slightly raised PR-AUC, and results depended more on graph coverage than on model size (S46). Class imbalance in real repurposing sets drove F1 down to 0.28 at 1:100 for the most robust architecture (S45). A link-prediction paper compared GNN with random forest and gradient boosting and says network measures such as preferential attachment already performed well (S47, 2021). Popularity and degree can drive the score (design note, toy 5). |
| Sources | S44, S45, S46, S47; origin papers X5 (recalled, unretrieved). |
| First synthetic experiment | `kg_link` in `sim/layers_ml_toys.py`: planted latent-factor graph with hub drugs; popularity versus a low-rank score under random and degree-matched negatives. Pass rule frozen in the script. Next step: apply to the repository's own `layers/L3_treatments/families/` edges only after dated edges exist. |

## 16. Transformer and foundation survival models on EHR time series

| Field | Entry |
|---|---|
| What it does | Self-supervised pre-training on coded event sequences with a competing-risk or time-to-event objective, then fine-tuning for a downstream prognosis task. |
| Serves | L5 `l5_methods_stack` (specification of what a cohort needs); intake cohort template fields (event codes, dates, censoring). No data here. |
| Data needed | Longitudinal coded records under governance with event dates and follow-up; not available in this repository. |
| Strengths | A generative transformer pre-trained with a competing-risk objective reported discrimination across next events and gains in low-resource fine-tuning (S48, abstract). A transformer survival model reported higher C-index than a regression comparator in heart failure, with external validation via transfer (S49, not oncology). |
| Documented failure modes | In a systematic review of 53 foundation models for structured EHR only 26 percent evaluated transfer to external datasets, none described deployment and key scale and compute details were often not reported (S50). Most datasets came from one country (S50). Round-1 failure modes of deep survival models apply (S11: no model beat Cox on 34 low-dimensional datasets). |
| Sources | S48, S49, S50; round 1 S10 to S12, S33. |
| First synthetic experiment | Extend `layers_ml_survival_toy` (section 4, not yet written): simulate event sequences where a later event depends on a hidden earlier pattern; compare Cox on summary features, a sequence model, and a competing-risk-aware baseline under a coding-practice change between sites. Frozen rule: the sequence model is kept only if it beats Cox out of site on integrated Brier score. Data-gated for real use. |

## 17. Spatial and single-cell foundation models (split from section 7)

| Field | Entry |
|---|---|
| What it does | Pretrained models on single-cell expression or spatial maps, used for annotation, integration, or prediction of expression from histology. |
| Serves | L1 `l1_spatial_single_cell`; L4 `l4_imaging_ai`; L2 tissue cards (state readouts). |
| Data needed | Single-cell or spatial data with batch, donor and platform metadata; labelled subsets for any downstream claim. |
| Strengths | Embeddings gave better protein-expression prediction than the baseline in one zero-shot benchmark (S52, preprint). A histology-to-expression method with a foundation-model branch reports gains on benchmark datasets and denoising (S53, authors' claim). |
| Documented failure modes | Zero-shot, two single-cell models could be outperformed by simpler methods (S51). In a four-model benchmark the foundation embeddings did not consistently beat traditional approaches; baselines won cell-type annotation and scVI won integration (S52, preprint). |
| Sources | S51, S52, S53; round 1 S24. |
| First synthetic experiment | Simulate cell-by-gene counts with a known cluster structure and batch effect; compare a simple PCA and batch-corrected baseline with a frozen random-projection "foundation" embedding that has no batch awareness. Frozen rule: the foundation-style representation enters L1 only if it beats the baseline on cluster recovery under a held-out batch. Not yet written (listed as a gap in the dispatch table). |

## 18. Generative models for synthetic cohorts and counterfactuals

| Field | Entry |
|---|---|
| What it does | Learns the joint distribution of a tabular cohort (GAN, diffusion, copula, autoregressive) and samples synthetic records, optionally conditioned on a covariate (counterfactual sampling). |
| Serves | `layers/intake` (synthetic fixtures for protocols, privacy-preserving sharing); L5 (stress tests of a pipeline before real data); L3 (hypothetical control arms, as a specification only). |
| Data needed | A real cohort to train on (not present) or a mechanistic simulator, which this repository already has. |
| Strengths | A trial-design example reported high statistical fidelity, utility and privacy on a 653-patient cohort (S54, abstract; authors partly affiliated with the vendor). |
| Documented failure modes | A GAN trained on 325,896 registry patients had high structural fidelity (composite 0.916) but underrepresented events (overall survival events 13.8 percent versus 36.8 percent), superior survival curves and one lost prognostic effect; the authors conclude structural fidelity and survival concordance are distinct (S55). Counterfactual sampling inherits unmeasured confounding (design note, not a retrieved source). |
| Sources | S54, S55; origins X5 (recalled, unretrieved). |
| First synthetic experiment | `synth_cohort` in `sim/layers_ml_toys.py`: covariate structure kept, outcome detached; fidelity metric stays high while the exposure-outcome association is lost. Rule: a synthetic cohort enters any layer only with a report of both covariate fidelity and outcome concordance. |

## 19. Reinforcement learning and bandits for adaptive protocols

| Field | Entry |
|---|---|
| What it does | Learns a policy for sequential decisions from simulated or retrospective trajectories; bandits allocate among arms while data accrue. Here: simulation of adaptive study designs and of scheduling hypotheses inside the mechanistic cell model. No person-level decision is produced (policy rule 4). |
| Serves | L3 `l3_combination_interaction` and `l3_resistance_evolution` (scheduling hypotheses in simulation); `intake_active_design` and `intake_protocol_template` (adaptive allocation in a proposed protocol); L1 `l1_ml_hybrid_scaffold` (simulator as environment). |
| Data needed | A simulator as training environment (exists for the clonal core), or retrospective trajectories with logged actions for off-policy evaluation. |
| Strengths | Reviews report that most dosing studies trained in simulation environments from pharmacokinetic or mathematical models (S57). Bandit designs adapt best-arm identification and dose-finding to small samples (S58, simulation studies). |
| Documented failure modes | Reviews list reward design, interpretability, algorithm selection and evaluation as unresolved and call for safety and clinician involvement (S56, S57). Small-sample bandits can have heavy posterior tails and high allocation variability, which the dose-finding paper addresses with regularised variants (S58). |
| Sources | S56, S57, S58; Thompson sampling origin X5 (recalled, unretrieved). |
| First synthetic experiment | `bandit` in `sim/layers_ml_toys.py`: three arms, 120 simulated units; planted difference and null worlds; allocation share and spurious preference. Next: a policy trained inside the clonal core simulator and tested in a perturbed simulator (misspecified environment). Rule frozen: a policy is kept only if its advantage survives the perturbed simulator. |

## 20. Transfer and multi-task learning across cancers

| Field | Entry |
|---|---|
| What it does | Shares statistical strength across cancers: pre-train on large cancers and fine-tune on a rare one, or train one model with shared and cancer-specific parts. |
| Serves | L5 rare-cancer slots (`l5_risk_myeloma`, `l5_risk_thyroid` and the EMPTY long-tail L2 slots); L4 panel design for low-prevalence cancers; L2 `l2_template` (shared parameters with cancer-specific offsets). |
| Data needed | Several cancers with a common feature schema; at least a small labelled set for the target cancer. |
| Strengths | A multi-task bimodal network over three TCGA cancers raised concordance and precision-recall area most for colon, with external validation in a fourth cancer; the abstract says supplementing small datasets with other cancers can help (S59, abstract; TCGA only). A pre-trained multi-omics network reports cross-cancer transferability within TCGA (S59). Federated transfer with differential privacy targets "big p, small n" cancers (S59). |
| Documented failure modes | All three retrieved studies used public cohorts of one family (TCGA or similar); none tested a different population or platform (reading of the abstracts; absence of a statement, not a retrieved finding). Negative transfer when sources differ is a known risk (design note; shown in toy 7). |
| Sources | S59. |
| First synthetic experiment | `transfer` in `sim/layers_ml_toys.py`: related and unrelated source worlds; target-only, naive pooling and warm-start ridge. Rule: transfer is used for a slot only with a negative-transfer check against target-only on held-out target data. |

## 21. AI evidence-synthesis tooling with a retraction and hallucination audit (extends section 10)

| Field | Entry |
|---|---|
| What it does | Pipeline for card writing: retrieve by identifier, extract, compare claim to abstract, check the record is not retracted or corrected, then cite. This is the repository's existing rule (retrieve before citing) made into an auditable step. |
| Serves | Every card in every layer; the critic lens "citation honesty" of `program/LOOP-LAYERS.md`; `layers/core` lint (identifier resolution). |
| Data needed | Access to a bibliographic search tool; a retraction and correction flag per record (PubMed publication-type flags or a retraction database, X4). |
| Strengths | Multi-model agreement (more than three models citing the same work) raised accuracy to 95.6 percent in one audit; a classifier on bibliographic strings alone reached AUC 0.876 cross-validated (S60, preprint). |
| Documented failure modes | Ten commercial models produced hallucinated citation rates from 11.4 to 56.8 percent depending on model, domain and prompt (S60, preprint). Another audit of 111 million references reports a sharp rise in non-existent references after wide LLM adoption, with moderation catching only a fraction (S60, preprint). A third benchmark of 13 models found rates from 14.23 to 94.93 percent (S60, preprint). Round 1 adds fabricated references (S35) and valid identifiers on wrong papers (S37, title level). Retraction coverage: no retrieved source (X4), so the audit below treats retraction checking as a requirement without a measured catch rate. |
| Sources | S35, S36, S37, S60; X4 (recalled, unretrieved). |
| First synthetic experiment | `citation_audit` in `sim/layers_ml_toys.py`: nonexistent identifiers, wrong-paper pairings, paraphrased correct claims and planted retracted records. The toy is easy by construction (the registry is exact); it checks the logic of the rule, not real-world catch rates. A real audit step must be measured on retrieved records. |

### Audit steps for any card (applies now, no new tool)

| Step | Check | Fails when |
|---|---|---|
| 1 | Identifier resolves in the search tool in this run | no record, or a record for a different object |
| 2 | Title and first-author match the claim | title overlap low (toy rule: at least half of title words) |
| 3 | Claim supported by the abstract read | number or direction not in the abstract |
| 4 | Not flagged retracted or corrected in the record | flag present; if the tool does not expose a flag, write "retraction status not checked" |
| 5 | Reading depth stated | abstract, snippet, full text not stated |
| 6 | Preprint flag stated | peer-review status not written |

## Failure-mode test for every family

Every family has a declared failure mode and a test. "Toy" means an executable script exists in `sim/layers_ml_toys.py` and passed its frozen rule in the planted world on 2026-11-28 (run `python3 -P sim/layers_ml_toys.py --selftest`). "Specified" means the test is written but no script exists yet. No toy result is a claim about real-world frequency.

| Section | Method family | Declared failure mode | Test | Status |
|---|---|---|---|---|
| 1 | Hybrid and universal ODEs | learned term absorbs the mechanism; overconfident ensembles | null world returns term near zero; coverage under a wrong core | specified; related sketch `sim/layers_l1_hybrid_sketch.py` is SBI, not a UDE |
| 2 | Simulation-based inference | misspecified simulator gives confident wrong posterior | rank coverage with an extra hidden term | specified; related sketch `sim/layers_l1_hybrid_sketch.py` |
| 3 | Multistate models | Markov assumption on semi-Markov sojourn times; identifiability | bias of mean sojourn under Weibull world | specified |
| 4 | Survival models | flexible model no better than Cox on low-dimensional data | integrated Brier score in interaction and null worlds | specified |
| 5 | Causal ML and target trials | unmeasured confounding, immortal time | planted confounder moves the estimate; null world interval | specified |
| 6 | Conformal prediction | marginal coverage hides subgroup gaps | per-group coverage, group-conditional repair | toy `conformal` |
| 7 | Foundation models (pathology, omics) | calibration drifts under site shift while AUC holds | shift along the weight direction | toy `fm_shift` |
| 8 | cfDNA classifiers | spectrum bias between case-control and screening mix | sensitivity gap, PPV and false positives per true positive | toy `mced_spectrum`; related table `sim/layers_l4_ppv_table.py` |
| 9 | Multimodal EHR | modality carries a site artefact | fusion versus best single modality out of site | specified, data-gated |
| 10 and 21 | LLM agents and evidence-synthesis tooling | fabricated, wrong-paper or retracted citations | identifier, title, abstract and retraction flag checks | toy `citation_audit` (logic only) |
| 11 | Bayesian experimental design | design optimal for parameters, not decisions | predicted versus realised ranking of data requests | specified; related heuristic `sim/layers_intake_voi.py` |
| 12 | Federated learning and DP | worst-site and subgroup loss at small budgets | worst-site calibration gap versus budget | specified, data-gated |
| 13 | UQ and OOD | ensembles agree far from data | distance score versus ensemble spread on a far shift | toy `ood` |
| 14 | Digital twins | twin looks right with a wrong mechanism | divergence under a wrong mechanism | specified, last in order |
| 15 | GNN and knowledge graphs | popularity and leakage inflate link prediction | random versus degree-matched negatives | toy `kg_link` |
| 16 | Transformer EHR survival | no gain over Cox out of site | integrated Brier score under a coding change | specified, data-gated |
| 17 | Spatial and single-cell FMs | simpler baselines win zero-shot | held-out batch cluster recovery | specified |
| 18 | Generative synthetic cohorts | covariates faithful, outcomes not | covariate fidelity and outcome association together | toy `synth_cohort` |
| 19 | RL and bandits | reward misspecification; allocation variance in small samples | allocation share in null and planted worlds; perturbed simulator | toy `bandit` (first half) |
| 20 | Transfer and multi-task | negative transfer from unrelated sources | related and unrelated worlds against target-only | toy `transfer` |

Run record (2026-11-28, seeds fixed in the script): all nine toys passed their frozen rules. For orientation only, in the planted worlds: group-wise coverage of split conformal was 0.98 and 0.57 for the two groups at marginal 0.90; calibration-in-the-large moved by 0.23 with AUC unchanged to within 0.004; the planted late-enriched mix overstated sensitivity by 0.26 over the screening mix; popularity AUC fell from 0.80 to 0.53 under degree-matched negatives; naive pooling was worse than target-only (41.4 versus 10.9 mean squared error) when sources were unrelated. These numbers come from invented settings and are not findings.

## Per-layer map

| Layer | Slots | Methods (section number) |
|---|---|---|
| L1 general biology | `l1_ml_hybrid_scaffold`, `l1_clonal_core`, `l1_tumour_evolution_models`, `l1_spatial_single_cell`, `l1_hallmarks_ontology` | hybrids 1, SBI 2, BOED 11, spatial and single-cell FMs 17, digital twin 14, RL in simulator 19, graph schema 15 |
| L2 cancer and organ models | `l2_template`, per-organ `l2_*` | SBI per tissue 2, multistate 3 (colorectal precursors), transfer and multi-task for the EMPTY long-tail slots 20, UDE only where a term is unknown 1 |
| L3 treatments | `l3_repurposed_other`, `l3_combination_interaction`, `l3_resistance_evolution`, `l3_lever_taxonomy`, `l3_repurposed_aspirin_nsaid` | knowledge graphs and link prediction 15, causal ML and target trial 5, bandits and RL in simulation 19, evidence-synthesis audit 21 |
| L4 diagnostics and biomarkers | `l4_biomarker_panel_design`, `l4_liquid_biopsy_cfdna`, `l4_imaging_ai`, `l4_analysis_pipelines` | cfDNA classifiers and spectrum bias 8, foundation models 7 and 17, conformal 6, OOD 13, BOED 11, transfer for rare cancers 20 |
| L5 risk estimation | `l5_methods_stack`, `l5_validation_framework`, `l5_risk_*` | multistate 3, survival 4 and 16, conformal 6, UQ and OOD 13, multimodal EHR 9, causal 5, transfer 20, synthetic cohorts 18 (fixtures only), federated 12 |
| L6 prevention and early detection | `l6_screening_programmes`, `l6_stratified_pathways`, `l6_absolute_change_scenarios`, `l6_chemoprevention` | multistate scenarios 3, spectrum-bias simulation 8, target trial emulation 5, RL and bandits for adaptive protocols (simulation only) 19 |
| intake | `intake_active_design`, `intake_privacy_federated`, `intake_protocol_template`, `intake_cohort_template`, `intake_data_requests` | BOED 11, federated and DP 12, synthetic fixtures 18, bandit allocation in protocols 19, EHR field specification 9 and 16 |
| all layers | every card | evidence-synthesis audit 21 |

## Dispatch table for the autonomous loop (which method runs on which slot)

`program/LOOP-LAYERS.md` step 1 (FILL) and step 5 (COMPLETE) do not currently say which method is tried on which slot. This table is a proposal for the main session to adopt, since agents may not edit `program/`. Rule: a method runs only on a slot whose status is at least DESIGNED, only on synthetic data, and a result never changes a status by itself (policy rule: status moves through updates and the ladder in `layers/POLICY.md`).

| Trigger in the loop | Slot class | Method and script | Output written | Gate |
|---|---|---|---|---|
| Any new card in step 1 | every card | audit steps of section 21; `sim/layers_ml_toys.py --run citation_audit` for logic | card citation table | lens 2 critic confirms |
| Slot `l5_methods_stack` or any `l5_risk_*` with outcome claims | L5 | `conformal`, `ood` | `results/layers_*` coverage table | worst-subgroup coverage within stated margin |
| Slot `l4_biomarker_panel_design`, `l4_liquid_biopsy_cfdna`, `l4_imaging_ai` | L4 | `mced_spectrum`, `fm_shift` | spectrum-gap and calibration-gap table | gap reported next to every sensitivity |
| Slot `l3_repurposed_other`, `l3_combination_interaction` | L3 | `kg_link` check on any ranked candidate list | negative-sampling note | degree-matched negatives reported |
| Slot `intake_active_design`, `intake_protocol_template` | intake | `bandit`, then BOED (section 11, to write) | allocation and ranking notes | predicted and realised order agree |
| Slot `l5_risk_*` for a rare cancer, EMPTY long-tail L2 slots | L5, L2 | `transfer` | negative-transfer check | warm start must beat target-only on held-out target data |
| Any synthetic fixture used in a test | L5, intake | `synth_cohort` | fidelity and outcome concordance pair | both reported |
| Slot `l1_ml_hybrid_scaffold` | L1 | SBI and UDE (sections 2 and 1, to write) | recovery and coverage table | null world returns zero |
| Slot `l1_spatial_single_cell` | L1 | section 17 test (to write) | batch-held-out table | baseline must be beaten |

Not yet scripted: sections 1, 2, 3, 4, 5, 9, 11, 12, 14, 16, 17. They are recorded as gaps in the structured result of this round.

## Method order (extended)

The round-1 order table stands. Round 2 inserts the new families as follows.

| Order | Method | Reason |
|---|---|---|
| 1 (unchanged) | Conformal, with the subgroup toy 6 first | cheap wrapper |
| 9 (unchanged), moved up in practice | Evidence-synthesis audit 21 | binding already, runs on every card |
| 4b | Transfer and multi-task 20 | needed for sparse cancers before any rare-cancer slot is raised |
| 4c | Knowledge-graph link prediction 15 | only as a ranked hypothesis list with degree-matched negatives |
| 6b | Bandit and RL in simulation 19 | after a posterior exists for the clonal core (order 4) |
| 7b | Synthetic cohorts 18 | fixtures only; outcome concordance reported |
| 12b | Spatial and single-cell FMs 17 | after one baseline exists |
| 13b | Transformer EHR survival 16 | data-gated, with 13 |

## Open points (round 2)

- No retrieved source on the rate of retracted references cited by AI tools (X4). The audit requires a retraction check but there is no measured catch rate.
- Knowledge-graph evidence is mostly non-oncology or general (S44 to S47); the oncology-specific performance is not established by retrieved sources. S47 is 2021 and non-oncology.
- S49 and S48 are not oncology studies. They support the method line, not any cancer claim.
- Consensus returned three records per search on this plan; coverage is narrow. No full text was read for any round 2 source.
- Toys use invented settings; the 21-section catalogue has nine toys and eleven specified-only tests.
