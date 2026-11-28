# Layers track G-L, night of 2026-11-28

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only. No diagnosis, no treatment advice, no personal risk figure.

## 1. What ran
- Round 1: 12 fill units (cancers_a..e, l1, l3, l4, l5, l6, intake, ml), merge, 3 critics (policy, citation, red team), repair_r1, completeness check.
- Round 2: 10 fill units (cancers_a_r2, cancers_b_r2, cancers_c_r2, l1_r2, l3_r2, l4_r2, l5_r2, l6_r2, intake_r2, ml_r2), merge, 3 critics, repair_r2, completeness check.
- 24 updates files in results/layers_updates/ (repair_r1.json and repair_r2.json included).
- Merges: round 1 ACCEPTED 134 slots (then 156 after repair_r1); round 2 ACCEPTED 240 slots; after repair_r2 ACCEPTED 245 slots (re-run now: `python3 -P layers/core/validate.py` gives ACCEPTED, 7 layers, 245 slots). `results/layers_extra_lint.py`: CLEAN.
- Self-tests passed: validate.py (12/12), and all 7 sim/layers_*.py scripts (intake_requests, intake_validate, intake_voi, l1_hybrid_sketch, l4_ppv_table, l5_calibration_sketch, ml_toys).
- No git operation, no ledger row, no edit of POLICY, core, program or protocol.
- The completeness check after round 2 still returned complete=false (section 8). The run did not reach a state with no known gaps.

## 2. Counts by status (copy of layers/STATUS.md)
| layer | slots | EMPTY | DESIGNED | PRIOR | FITTED | VALIDATED_INTERNAL | VALIDATED_EXTERNAL |
|---|---|---|---|---|---|---|---|
| L1_general_biology | 18 | 0 | 10 | 7 | 1 | 0 | 0 |
| L2_cancer_organ_models | 41 | 0 | 7 | 33 | 1 | 0 | 0 |
| L3_treatments | 35 | 0 | 15 | 19 | 1 | 0 | 0 |
| L4_diagnostics_biomarkers | 44 | 0 | 12 | 32 | 0 | 0 | 0 |
| L5_risk_estimation | 42 | 0 | 22 | 20 | 0 | 0 | 0 |
| L6_prevention_early_detection | 51 | 0 | 12 | 39 | 0 | 0 | 0 |
| intake | 14 | 0 | 12 | 2 | 0 | 0 | 0 |
| total | 245 | 0 | 90 | 152 | 3 | 0 | 0 |

The 3 FITTED slots were seeds (l1_clonal_core, l2_colorectal, l3_repurposed_aspirin_nsaid); the night added none. Nothing above FITTED. PRIOR here means "named and sourced as a concept" for most L4/L5/L6 slots, not a usable prior for a number. STATUS.md does not say so.

## 3. Files created per unit (counts from the fill reports)
- L1 (5 files in layers/L1_general_biology): README, ONTOLOGY, EPIGENETICS, HYBRID_ML (extended in round 2); sim/layers_l1_hybrid_sketch.py; results/layers_l1_germline_schema.json.
- L2 (35 cards): about 36 organ and age-stratum cards (20 main cancers, 12 round-2 entities, 3 paediatric/AYA cards).
- L3 (22 files): README, LEVERS, MATRIX, 12 family files in round 1 plus 5 round-2 family files. No per-cancer treatment cards.
- L4 (40 files): README, CATALOGUE, ANALYSES, PANEL_DESIGN, FEATURE_DICTIONARY.md, feature_dictionary.psv, MCED.md, cards for about 32 cancers; sim/layers_l4_ppv_table.py.
- L5 (41 files): README, METHODS, VALIDATION, BASELINES, CROSSCUT, MODEL_CARD_TEMPLATE, VALIDATION_CARD_TEMPLATE, cards; sim/layers_l5_calibration_sketch.py.
- L6 (53 files): README, GRADING, 11 round-1 domain files plus 7 round-2 domain files, per-cancer cards, a paediatric predisposition card.
- intake (17 files): README, GOVERNANCE, ACTIVE_DESIGN, VOI_RANKING, COVERAGE, QUICKSTART, DATA_DICTIONARY, templates, COHORTS.psv (38 rows), DATA_REQUESTS.psv (58 rows), PROTOCOLS.psv and ANALYSES.psv (both empty), RESOURCES.psv, data_dictionary.psv, one synthetic fixture; sim/layers_intake_voi.py, layers_intake_requests.py, layers_intake_validate.py; results/layers_intake_validation.txt.
- ml: layers/ML_METHODS.md (21 families); sim/layers_ml_toys.py (9 toys).
- results/layers_extra_lint.py (stopgap lint written by the repair step).

## 4. Citations
Counts are the sum of per-unit fill reports (not de-duplicated; a PMID used by two units counts twice).
- Round 1: 412 retrieved, 27 recalled-unretrieved (l1 3, l3 8, l5 6, intake 6, ml 4).
- Round 2: 254 retrieved, 22 recalled-unretrieved (l1 3, l3 5, intake 12, ml 2).
- Total: 666 retrieved, 49 recalled-unretrieved (tier X). Cancer-card units reported 0 recalled citations but name unretrieved items in the card text as tier X.
- All reading is abstract-level. Some PMIDs are title-only (thyroid overdiagnosis 25372084, 27532827; 28449284, 36076232, 40750786); one has no abstract (15879791). One retracted record (35912147) was excluded. Several sources are preprints or alphaXiv/Consensus snippets, tagged X in the repair.
- Critic spot checks: about 150 identifiers resolved; one numeric mismatch found (prostate comparator AUC upper bound 0.77, correct 0.78; fixed). Critic claims of PMIDs for ML_METHODS Consensus-only sources were not applied because they were not re-retrieved by the repair step.

## 5. Critic findings
Three lenses per round: overclaim and policy, citation honesty, scientific red team.
- Round 1: about 30 findings (3 blocking after de-duplication: l6_stomach recommendation wording, l5_population_baseline unsupported PRIOR, l3 targeted_hormonal header misstating reading depth).
- Round 2: about 35 findings (2 blocking: l5_population_baseline, l1_immune_layer PRIOR).
- Kept and fixed (repair_r1, repair_r2): guideline wording reframed as source statements; "none" in harm cells replaced; per-number tier tags in stomach, pancreas, oesophagus, liver L6 cards; card headers vs manifest status disclosed on 11+ cards; PRIOR rule defined in L3 README; lever labels declared untestable in C2 (E47, C-068, G-T4 not passed); radiotherapy double counting (B-06 inside EBCTCG); repurposed split into chemoprevention vs adjuvant; Huaier, MOSAIC, PIVOT, KEYNOTE-177, KATHERINE, PROfound abstracts re-retrieved and re-tiered; funding/harm fields added to L3 family files; C-087, C-090, C-071 added to aspirin slot; L1 endpoint table; lead-time, length-bias, overdiagnosis table in GRADING; constant-relative-effect restriction in GRADING steps 4-5; invented tier labels ("C-synthetic", "A-style") replaced by X; sketches strengthened (planted subgroup miscalibration, competing-risk case, free-rho and misspecified worlds, SBC, correlated-error PPV); stale script names in ML_METHODS; doses removed from COHORTS.psv; 14+5 EMPTY slots added for absent cancers and modalities.
- Rejected or only partly valid: "UKCTOCS absent" (it was cited); "Cochrane 8-trial meta-analysis on the L6 lung card" (it sits in the screening domain file); adding BASELINES.md PMIDs to l5_population_baseline; blanket "all L3 PRIOR untrustworthy" (10 of 20 have two or more unique retrieved sources); critic-supplied PMIDs for ML_METHODS not applied.
- Not done (minor): organ-specific L2 acceptance strings, multi-PMID figure attribution in myeloma card, lead-time case in the calibration sketch, per-row sponsor/funding fields (mostly "not recorded, tier X"), free-rho contrast in the L1 sketch unexplained.

## 6. Failures and open faults
- Write collision: cancers_a_r2 and l6_r2 wrote the same four L6 cards; the earlier text was overwritten (cards untracked, not recoverable). Slot evidence for sarcoma, biliary, anal, skin_non_melanoma in cancers_a_r2.json lists PMIDs no card records; l6_r2.json replaces them and must be merged after cancers_a_r2.json. The cancers_a_r2 card text (L6 side) was not recreated. Recorded as LL-9.
- Updates files that replace depends_on lists (cancers_b_r2, l4_r2, repair_*) are order dependent. The final merge was ACCEPTED, but nobody checked that the resulting dependency lists are the intended ones.
- Statuses cannot be lowered through updates. Slots whose status exceeds their support remain PRIOR (section 7).
- validate.py (core, not editable) still has a weak advice lint (markdown only, global negation, narrow patterns) and a PRIOR rule that only requires non-empty evidence. ACCEPTED does not depend on results/layers_extra_lint.py.
- STATUS.md carries no caveat for FITTED or disputed slots.
- Several fill units could not run apply_updates.py or validate.py end to end (permission or role); only the merge steps did.
- The L1 sketch: with a perfect synthetic model the g interval is narrow (about 0.0035 at 60,000 cases, about 0.026 at 1,000 cases); misspecification is flagged by ABC distance, not by coverage; in the null world g is estimated outside the prior. Sketches show detectability only.
- VOI_RANKING ties and placeholder constants make the ranking heuristic; DATA_REQUESTS.psv (58 rows) predates the final merge and needs regeneration.

## 7. Owner decisions needed to lower status (an update cannot)
- Blocking: l5_population_baseline (PRIOR, tier X, only colorectal ledger rows C-085, C-087, C-090); l1_immune_layer (repository documents only).
- L5: l5_risk_leukaemia, l5_risk_glioma, l5_risk_kidney, review l5_risk_myeloma; l5_risk_breast, colorectal, head_neck, lung, melanoma, prostate (card text reads DESIGNED).
- L6: l6_lymphoma, l6_head_neck, l6_melanoma, l6_thyroid.
- L3: l3_alt_ketogenic, l3_trad_tcm, l3_traditional_plants_tcm, l3_repurposed_other, l3_proton_sbrt, l3_adc, l3_conventional_immunotherapy, l3_conventional_radiotherapy, l3_conventional_chemotherapy, l3_conventional_targeted_hormonal.
- FITTED caveats: l3_repurposed_aspirin_nsaid (descriptive, not discriminating from a constant effect), l1_clonal_core (C-068 is a refutation of the measured-growth reading), l2_colorectal (incidence under screening; adenoma line stopped, C-087, C-090).

## 8. Gaps left (completeness check, round 2, complete=false)
- L3: no per-cancer treatment cards; MATRIX.md is stale and has no rows for later L2 slots; no retrieved conventional-treatment source for liver, oesophagus, endometrium, thyroid; five EMPTY-of-source families (lung targeted/chemo, kidney/liver systemic, endocrine deprivation and aromatase inhibitors, ablation/HIPEC, stem-cell transplant); surgery has breast/prostate/one testicular source only.
- Cross-layer: layers/schemas/ is empty; no machine-checkable interface between L1/L2 parameters, L4 feature ids, L5 inputs and outputs, L6 gates.
- L4: feature dictionary about 24 features for about 34 cancers; no slots for treatment-response monitoring, MRD, recurrence surveillance, companion biomarkers; no paediatric/AYA diagnostics card.
- intake: PROTOCOLS.psv and ANALYSES.psv empty, no worked synthetic examples or deliberately failing fixtures, no cross-check of ids across registries, no route without a git edit; 11 cohort rows recalled-only; Africa, Latin America, Middle East, South Asia nearly absent.
- L2: split slots (breast subtypes, lung histology, head and neck by site, leukaemia by type, lymphoma by type) have no cards, and no subtype split in L4, L5, L6. Entities not tracked or scoped: GIST, uveal and acral/mucosal melanoma, small-bowel, appendiceal, adrenocortical, thymic, salivary, medullary thyroid, male breast, separate paediatric solid tumours.
- ML: Mendelian randomisation, polygenic and ancestry transfer, missing data and imputation, measurement error, tabular foundation models and GP survival, proteomics/metabolomics, LLM information extraction, wearables absent from ML_METHODS.md. Seven toys specified but not written (sections 1-5, 9, 11, 12, 14, 16, 17 have tests only on paper).
- L6: no domain files for adult germline-carrier pathways, novel nicotine products, ultra-processed food, drinking-water arsenic, oral health; L6 cards for biliary, mesothelioma, MDS/MPN, neuroendocrine, CUP, brain_other are DESIGNED.
- L1: no per-cancer parameter contract (units, priors) from L1 to L2 and L5; L1 to L3 and L5 inputs from survivorship and metastasis slots undefined. Dependencies from L2-L6 slots on the new L1 germline, pharmacogenomic, survivorship, cachexia, ageing slots were not added (units cannot edit other manifests).
- Retrieval gaps: age-specific incidence and stage tables for most cancers; attributable fractions; NordICC and colonoscopy RCTs; tomosynthesis, dense-breast, HPV self-sampling; no published incidence model for leukaemia, glioma, kidney, thyroid, lymphoma; multi-cancer joint risk; LMIC sources.
- Policy tooling: no scripted check that card header status equals manifest status; no check that PRIOR has two non-ledger retrieved sources; no check of dependants capped at dependency status.

## 9. Ledger-worthy items (no rows written)
- Reading of aspirin FITTED as non-discriminating from a constant effect (C-085, C-088, C-089) with the failing adenoma line (C-087, C-090).
- Synthetic findings: serial-test PPV 0.154 to 0.970 (independent) falls to 0.246 at shared false-positive share 0.5 (arithmetic, tier X unless audited); naive 1-KM 0.0943 vs cumulative incidence 0.0779 vs truth 0.0787 in the competing-risk toy; L1 SBC coverage 0.92; null-world g outside prior.
- The mapping caution that fitted g is a death-endpoint net rate, not an on-treatment or incidence growth (E47, C-068).
- Candidate hypotheses for registration only after preflight: none registered.

## 10. Open owner gates (program/LAYERS-GOAL.md)
Any status above PRIOR; any ledger row; registering a test; contacting a cohort or investigator; any personal-data content; anything published or pushed; changing layers/POLICY.md; releasing any layer-5 or layer-6 output other than as a specification. GL4 (first FITTED slot beyond colorectal, via registered test) and GL5 (first VALIDATED_EXTERNAL with an independent human reviewer) are not autonomous. None of these were exercised. Nothing was pushed. Working tree has uncommitted changes and many untracked files.

## 11. What to do next (priority order)
1. Owner decision on section 7, starting with l5_population_baseline and l1_immune_layer; lower statuses by editing manifests.
2. Fold results/layers_extra_lint.py checks into layers/core/validate.py; add "PRIOR needs at least two non-ledger sources, each in a listed card", status-header consistency, dependant cap, FITTED note column and a PRIOR meaning column in STATUS.md.
3. Recreate the lost L6 text for sarcoma, biliary, anal, skin_non_melanoma (cancers_a_r2 side) and re-check slot evidence PMIDs against card files.
4. Verify merged dependency lists after the order-dependent replacements.
5. Write L3 per-cancer cards for the top 10 cancers by burden; regenerate MATRIX.md from manifests; retrieve the five empty L3 families.
6. Write layers/schemas/ and a checker for L4 feature ids, L5 inputs, L6 gates; extend feature_dictionary.psv.
7. Write cards for the five split slots (breast, lung, head and neck, leukaemia, lymphoma) and matching L4-L6 notes.
8. Retrieve registry incidence tables (SEER, NORDCAN, ECIS, CI5) as a first real data step for L1/L2/L5 baseline; regenerate DATA_REQUESTS.psv and VOI_RANKING.md.
9. Add worked synthetic registry examples and failing fixtures to intake; document non-Western cohorts.
10. Extend ML_METHODS.md (MR, imputation, measurement error, ancestry transfer) and write the missing toys.
11. Commit the work if the owner approves (nothing committed).
