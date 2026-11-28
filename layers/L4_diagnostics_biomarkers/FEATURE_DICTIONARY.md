Drafted 2026-11-28 by a language model, not reviewed by a human.

# L4 feature dictionary: the interface from biomarkers to risk models

Slot `l4_feature_dictionary`. Status: DESIGNED. Machine-readable file: `feature_dictionary.psv` (pipe-separated, one row per feature, header line starts with `#`). Rows are structure only: no value, threshold or performance figure is stated, and every row has tier X until a dataset and an assay description fill it.

## 1. Why this file exists
Layer 5 risk-model cards (`layers/L5_risk_estimation/cards/`) and layer 6 pathway cards use biomarker inputs. Without a shared dictionary each card would define "PSA", "ctDNA" or "methylation score" in its own way, and a model fitted on one definition would be applied to another. The chain is

`l4 assay entry` -> `feature dictionary row` -> `l5 model card input` -> `l5 validation` -> `l6 pathway card`

and the manifests carry it as dependencies (see section 5).

## 2. Fields
| field | meaning | rule |
|---|---|---|
| feature_id | stable key, prefix `f_` | never reused; a changed definition gets a new key |
| marker | what is measured, in words | one analyte per row |
| class | demographic, exposure, germline, serum marker, stool test, ctDNA, cfDNA methylation, fragmentomics, MCED output, tissue molecular, histopathology, imaging, radiomics, digital pathology, breath, wearable, derived | matches the classes of `CATALOGUE.md` |
| assay | method and platform class | a lot, kit or model version goes in the dataset record, not here |
| matrix | sample type | as in the ontology |
| unit | unit or coding | `unknown` when not fixed; models and versions named for scores |
| timing | when measured relative to time zero | time zero is declared in the protocol; a feature measured after time zero is not an input of a risk or detection model |
| missingness_pattern | the mechanism to expect | complete-case use needs a justification (`ANALYSES.md` section 1) |
| intended_use | one use | same rule as `README.md` section 2 |
| leakage_risk | how the feature can carry the outcome by construction | see `ANALYSES.md` section 3 |
| cards | cancer cards where the feature is relevant | free list |
| tier | A, C, L, X | X for every row now |

## 3. Rules for L5 cards
1. A model card names each input by `feature_id`. A new input gets a row here first.
2. The card states for each input its timing against time zero and its missingness handling (imputation, indicator, or model that tolerates missing values), consistent with the row.
3. Inputs that exist only after diagnosis (tissue molecular, pathology, treatment) are not inputs of a risk model for incidence. They are inputs of prognosis or response models, which belong to other slots.
4. A score from a trained model (`f_cfdna_meth_score`, `f_imaging_score`, `f_path_slide_embedding`) is an input only with its model version, its training cohort and a statement that the downstream cohort did not overlap that training cohort.
5. Units are converted once, in the data intake step, and the conversion is logged.

## 4. Extending
Add a row, never edit one in place. Fill `unit` and `timing` from the assay description in the protocol before any outcome is read. A row gains tier L only when its assay description is cited from a retrieved source; it gains C only with a computed and audited harmonisation check across two datasets.

## 5. Manifest links
- `l4_feature_dictionary` depends on `l4_ontology`.
- Each `l5_risk_<cancer>` depends on `l4_<cancer>` and on `l4_feature_dictionary`.
- Each `l6_<cancer>` depends on `l4_<cancer>` and on `l5_risk_<cancer>`.
- `l4_<cancer>` depends on `l2_<cancer>` (the organ model supplies what the biomarker is a proxy of) as well as `l4_ontology`.

## 6. Sources
| source | tier | reading |
|---|---|---|
| `layers/L4_diagnostics_biomarkers/README.md` ontology | repository | read |
| PMID:25569120 Collins 2015 (TRIPOD, DOI:10.1136/bmj.g7594) for predictor definition and timing reporting | L | abstract only, retrieved in the first L4 unit |
