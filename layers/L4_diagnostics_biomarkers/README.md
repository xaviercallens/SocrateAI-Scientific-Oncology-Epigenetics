Drafted 2026-11-28 by a language model, not reviewed by a human.

# Layer 4: diagnostics, biomarkers and analyses (cross-cutting)

Policy: `layers/POLICY.md`. Manifest: `manifest.json`. Per-cancer cards: `cards/`. Companion files: `CATALOGUE.md`, `ANALYSES.md`, `PANEL_DESIGN.md`.
This layer is research infrastructure. It describes which tests and analyses exist, what they measure and how to judge them. It gives no diagnosis, no advice and no figure for a person.

## 1. Scope
- Inventory of modalities and biomarker classes (`CATALOGUE.md`).
- A standard entry format (section 2) so that any future assay, cohort or paper lands in one place with one acceptance rule.
- Analysis pipelines to run when data arrive (`ANALYSES.md`).
- Panel and ordering design under cost and harm (`PANEL_DESIGN.md`).
- Out of scope: reading any test for a person, choosing a test for a person, screening schedules. Those belong to physicians and guideline bodies.

## 2. Ontology fields (slot `l4_ontology`)
Every entry of the catalogue, and every card row, fills these fields. An empty field is written `unknown`, never guessed.

| field | meaning | example of a valid value |
|---|---|---|
| analyte | what is measured | cfDNA methylation at a fixed set of regions |
| matrix | where it is measured | plasma, urine, stool, tissue, breath, image |
| method | how | targeted bisulfite sequencing, immunoassay, MRI |
| analytic validity | does it measure the analyte correctly and repeatably: accuracy, precision, limit of detection, interference, lot and site variation | coefficient of variation, limit of detection with its sample type |
| clinical validity | how well it separates the target condition from others, in a named population | sensitivity, specificity, AUC, with confidence intervals and the reference standard |
| clinical utility | does using it improve an outcome that matters (mortality, stage shift is only a surrogate, harm avoided) | randomised or emulated trial result, or `none shown` |
| intended use | the question the test answers: screening, early detection in symptomatic people, diagnosis, staging, prognosis, prediction of response, monitoring, recurrence | one value only; a different use is a different entry |
| sensitivity, specificity | by stage, age and risk stratum when known | with the spectrum of the cases (stage mix) stated |
| predictive values by prevalence | PPV and NPV recomputed at the target population prevalence (section 4) | table or function, not one number |
| cost | money, time, invasiveness, follow-up burden, harms of false positives | unit cost plus downstream work-up cost, with currency and year |
| evidence tier | A kernel-checked, C computed and audited, L cited and retrieved, X unverified | `L, PMID:..., abstract only` |

Rules:
- One intended use per entry. A test good for monitoring is not thereby good for screening.
- Sensitivity and specificity are properties of a test in a spectrum of people. They are quoted with that spectrum (case-control versus consecutive, stage mix, age).
- Predictive values are never quoted without the prevalence they were computed at.
- Surrogate endpoints (stage shift, detection rate) are labelled as such. Overdiagnosis and lead-time bias are named where they apply.
- Analytic validity, clinical validity and clinical utility are separate rungs. A filled higher rung with an empty lower rung is flagged.

## 3. Slots covered here
| slot | file | state in this unit |
|---|---|---|
| `l4_ontology` | this file | DESIGNED already |
| `l4_screening_tests`, `l4_blood_biomarkers`, `l4_liquid_biopsy_cfdna`, `l4_tissue_molecular`, `l4_imaging_ai` | `CATALOGUE.md` (class level), `cards/` (per cancer) | class-level design, acceptance rules in the updates file |
| `l4_biomarker_panel_design` | `PANEL_DESIGN.md` | PRIOR (existing) |
| `l4_analysis_pipelines` | `ANALYSES.md` | DESIGNED |

## 4. Base-rate arithmetic: predictive value versus prevalence
For sensitivity Se, specificity Sp and prevalence p in the tested population:

- PPV = Se p / (Se p + (1 - Sp)(1 - p))
- NPV = Sp (1 - p) / (Sp (1 - p) + (1 - Se) p)
- false positives per true positive = (1 - Sp)(1 - p) / (Se p)

The same test has a different PPV in a screened population (low p) and in a symptomatic referral population (higher p). This is arithmetic that is exact once the inputs are given, tier [X, arithmetic only, inputs synthetic]; the inputs below are synthetic and no ledger row exists.

Computed by `sim/layers_l4_ppv_table.py` (run `python3 -P sim/layers_l4_ppv_table.py --selftest`, then without argument). Tier [X, arithmetic only, inputs synthetic]; no real test, no ledger row.

Test A: Se 0.90, Sp 0.95.

| prevalence | PPV | NPV | false positives per true positive | per 100000 tested: true pos | false pos | missed |
|---|---|---|---|---|---|---|
| 0.0005 | 0.009 | 0.9999 | 111.1 | 45 | 4998 | 5 |
| 0.0010 | 0.018 | 0.9999 | 55.5 | 90 | 4995 | 10 |
| 0.0050 | 0.083 | 0.9995 | 11.1 | 450 | 4975 | 50 |
| 0.0100 | 0.154 | 0.9989 | 5.5 | 900 | 4950 | 100 |
| 0.0500 | 0.486 | 0.9945 | 1.1 | 4500 | 4750 | 500 |
| 0.1000 | 0.667 | 0.9884 | 0.5 | 9000 | 4500 | 1000 |
| 0.3000 | 0.885 | 0.9568 | 0.1 | 27000 | 3500 | 3000 |

Test B: Se 0.90, Sp 0.995.

| prevalence | PPV | NPV | false positives per true positive |
|---|---|---|---|
| 0.0005 | 0.083 | 0.9999 | 11.1 |
| 0.0010 | 0.153 | 0.9999 | 5.6 |
| 0.0050 | 0.475 | 0.9995 | 1.1 |
| 0.0100 | 0.645 | 0.9990 | 0.6 |
| 0.0500 | 0.905 | 0.9947 | 0.1 |

Test C: Se 0.50, Sp 0.995.

| prevalence | PPV | NPV | false positives per true positive |
|---|---|---|---|
| 0.0005 | 0.048 | 0.9997 | 20.0 |
| 0.0010 | 0.091 | 0.9995 | 10.0 |
| 0.0050 | 0.334 | 0.9975 | 2.0 |
| 0.0100 | 0.503 | 0.9949 | 1.0 |
| 0.0500 | 0.840 | 0.9742 | 0.2 |

Two synthetic tests in series (A then B, both positive, conditional independence assumed): PPV rises from 0.154 to 0.970 at prevalence 0.01. Real tests on the same biology are rarely independent, so this is an upper bound, and each added step has its own cost and loss of sensitivity (the series sensitivity is the product).

Correlated-error variant (repair round 2, `sim/layers_l4_ppv_table.py`, tier [X, arithmetic only, inputs synthetic]). PPV of the same A then B pair at prevalence 0.01 when a share of A's false positives are also positive on B: 0.970 (share 0), 0.392 (0.25), 0.246 (0.5), 0.154 (0.9; B removes almost no false positive). The independence figure is a bound, not a result. Full table by prevalence: run the script.

Reading the table:
- At prevalence 0.001, test A yields about 55 false positives per true positive. High specificity, not high sensitivity, drives PPV in screening populations.
- Test B and C differ only in sensitivity; the PPV gap is the price of missed cases being fewer true positives in the numerator.
- NPV stays near 1 at low prevalence even for a weak test. A high NPV alone says little about a screening test.
- Real example of an input, for scale only: a retrieved abstract reports specificity 99.5% (95% CI 99.0% to 99.8%) and overall sensitivity 51.5% for a methylation-based multi-cancer test, in a case-control validation set [L, PMID:34176681, abstract only]. The abstract does not give a prevalence for a screened population; the table above says what such a specificity would imply per 100000 non-cases (500 false positives at 99.5%, tier [C] arithmetic). Case-control validation sets do not carry screening prevalence, so these are not performance claims for screening.

## 5. How new data enter
1. Request in `layers/intake/` (cohort, assay, protocol).
2. Fill the ontology fields for the assay from the protocol before looking at outcomes.
3. Run the pipeline of `ANALYSES.md` with the analysis frozen first (see its section on pre-specification).
4. Update the slot through an updates file; status changes follow the ladder in `layers/POLICY.md`.

## 6. Sources
| source | tier | reading |
|---|---|---|
| PMID:34176681 (Klein 2021, Annals of Oncology, DOI:10.1016/j.annonc.2021.05.806) | L | abstract only |
| PMID:17099194 (Vickers and Elkin 2006, Medical Decision Making, DOI:10.1177/0272989X06295361) | L | abstract only |
| PMID:25569120 (Collins 2015, TRIPOD, BMJ, DOI:10.1136/bmj.g7594) | L | abstract only |
| PMID:20838408 (Leek 2010, Nature Reviews Genetics, DOI:10.1038/nrg2825) | L | abstract only |
| `sim/biomarker_panel.py` (E37) | repository script, not re-run here | see `PANEL_DESIGN.md` |
| `sim/layers_l4_ppv_table.py` | C (self-test PASS, arithmetic) | run in this unit |

## 7. Chain: biomarker, risk model, pathway (round 2)
The chain is carried by manifest dependencies, not only by prose.

| link | dependency | what passes |
|---|---|---|
| organ model to biomarker | `l4_<cancer>` depends on `l2_<cancer>` and `l4_ontology` | what the biomarker is a proxy of, stage and site structure |
| biomarker to risk model | `l5_risk_<cancer>` depends on `l4_<cancer>` and `l4_feature_dictionary` | named inputs with unit, timing and missingness (`FEATURE_DICTIONARY.md`) |
| risk model to pathway | `l6_<cancer>` depends on `l5_risk_<cancer>` and `l4_<cancer>` | calibrated absolute risk strata and the performance of the tests used at each step |
| multi-cancer detection | `l4_mced_classifier` depends on `l4_liquid_biopsy_cfdna`, `l4_ppv_base_rate`, `l4_feature_dictionary`; `l6_screening_programmes` depends on it | cross-cancer PPV and tissue-of-origin design (`MCED.md`) |
| pipelines | `l4_analysis_pipelines` depends on `l4_ontology` | the fields every analysis reports |

New files: `FEATURE_DICTIONARY.md` with `feature_dictionary.psv` (slot `l4_feature_dictionary`) and `MCED.md` (slot `l4_mced_classifier`). Both are DESIGNED; nothing in them is a performance claim.
Script: `python3 -P sim/layers_l4_ppv_table.py --selftest` now also checks the multi-cancer arithmetic; `--mced` prints the synthetic cross-cancer table.
