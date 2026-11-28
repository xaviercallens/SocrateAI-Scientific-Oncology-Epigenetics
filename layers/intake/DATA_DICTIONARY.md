Drafted 2026-11-28 by a language model, not reviewed by a human.

# Data dictionary and common data model for incoming data

Slot: `intake_data_dictionary` (proposed in `results/layers_updates/intake_r2.json`). Machine-readable file: `data_dictionary.psv` (55 fields, 12 columns). Checker: `sim/layers_intake_validate.py`. This is infrastructure: it fixes names, types, units and codes so that tables from different cohorts can be compared. It is not a clinical standard and it never holds row-level data from a real person.

## 1. Sources and tiers
| statement | source | tier |
|---|---|---|
| OMOP is a relational common data model; national EHR, claims and prescription data (150824 people, 10 percent sample) were converted to OMOP CDM 5.3 with a mapping rate near 95 percent and over 90 percent for conditions, observations, drugs and measurements; SNOMED CT was the usual target vocabulary | PMID:38058679 (abstract only) | L |
| OMOP-CDM exists as a relational schema; a translation to an OWL ontology was proposed to serve decision support | PMID:35672974 (abstract only; metadata read in this run) | L |
| OHDSI built tools on the OMOP model to generate evidence from many databases | PMID:26262116 (abstract only) | L |
| mCODE is a consensus oncology data standard with 6 domains (patient, laboratory and vital, disease, genomics, treatment, outcome), 23 profiles and 90 data elements in version 1.0, as an HL7 FHIR implementation guide | PMID:33136433 (abstract only) | L |
| an Asia-Pacific application of mCODE exists | PMID:33683920 (title and indexing only; abstract not available) | L, title only |
| exact OMOP table names, FHIR resource names, LOINC and ATC codes, ICD-O-3 patterns and UCUM units in `data_dictionary.psv` | recalled by the author, unretrieved | X |
Practical consequence: the mapping columns `omop_table` and `fhir_mcode` are a starting point to be checked by a person who works with the target schema before any real conversion.

## 2. Design choices
| choice | rule | why |
|---|---|---|
| identifiers | `pseudo_id` and `specimen_pseudo_id` are random keys issued by the holder; the key map never leaves the holder | policy rule 7 |
| dates | years or day offsets only; a full date is a fault | linkage and re-identification risk (see `GOVERNANCE.md` section 3) |
| units | UCUM in the `unit` column; a submission may state `<field>__unit` and it must equal the dictionary unit | silent unit mismatch is a common cause of failed pooling |
| cancer site and type | ICD-O-3 topography and morphology; stage with the edition named in `stage_system` | edition changes move cases between stage groups |
| missing | an empty cell means not recorded; `unknown` is an explicit enum value where the holder asked and the answer is unknown | the two carry different information |
| aggregate tables | columns `n` and `cell_suppressed`; cells under the holder threshold (default 5 in the checker, the holder rule governs) need `cell_suppressed=yes` | small-cell risk |
| model outputs | only aggregate calibration bins (`bin_mean_predicted`, `bin_observed_rate`) are fields; no per-person probability field exists | policy rules 1 and 4 |
| drugs | `drug_code_atc` and `drug_exposure_days` record exposure in a cohort; there is no dose field | no dose figure anywhere in the layers |

## 3. Field groups
| domain | fields |
|---|---|
| person | pseudo_id, birth_year, sex_at_birth, ancestry_self_reported, country_iso, age_at_enrolment |
| cohort | enrolment_year |
| exposure | tobacco_status, pack_years, alcohol_intake, bmi, waist_circumference, physical_activity, family_history_first_degree, hpv_status, drug_code_atc, drug_exposure_days |
| disease | cancer_topography, cancer_morphology, tumour_grade, stage_system, stage_group, diagnosis_year, diagnosis_basis, screen_detected, biomarker_subtype |
| treatment | treatment_class, treatment_start_offset |
| outcome | event_type, event_offset, vital_status |
| specimen | specimen_pseudo_id, specimen_type, collection_year, fasting_status, preanalytic_delay, storage_temperature, freeze_thaw_cycles |
| assay | assay_platform, assay_version, assay_batch, lab_blinded, genome_build, analyte_code, analyte_value, analyte_unit, limit_of_detection, below_lod, methylation_beta, cfdna_concentration, sequencing_depth |
| aggregate | n, cell_suppressed, bin_mean_predicted, bin_observed_rate |

## 4. Minimum assay metadata (the fields that decide whether two assays can be pooled)
platform class, version, batch, laboratory blinding, genome build, analyte code, unit, limit of detection, specimen type, pre-analytic delay, storage temperature, freeze-thaw cycles. These are the `C` (conditional) fields of the specimen and assay domains. Layer 4 slots (`l4_liquid_biopsy_cfdna`, `l4_blood_biomarkers`, `l4_analysis_pipelines`) depend on them, and `l1_epigenetic_state` depends on batch and version for array and sequencing methylation data.

## 5. Mapping to other models
| target | what is mapped | caution |
|---|---|---|
| OMOP CDM | person, observation_period, condition_occurrence, measurement, specimen, drug_exposure, procedure_occurrence, death | the vocabulary step (source code to standard concept) is the hard part; the Estonian conversion reports about 95 percent mapped, so about 5 percent of entries needed other handling (PMID:38058679) |
| FHIR and mCODE | Patient, Condition, Observation, Specimen, MedicationStatement, Procedure | mCODE is a data-sharing standard, not an analysis model; version 1.0 was a standard for trial use in 2020 (PMID:33136433) |
| registries | ICD-O-3, TNM edition, basis of diagnosis | registry coding practice differs by country |
| assay repositories | analyte, unit, batch, build | repository metadata quality is uneven (tier X) |

## 6. Versioning
The dictionary version is 1 and appears in each submission as `dict=1`. A change that renames or retypes a field raises the version; adding a field does not. Old submissions stay valid against the version they state.

## 7. Limits
- The dictionary covers what the six layers currently need; it has no field for imaging features, free text or pathology reports.
- A pass in the checker means the form is right. It says nothing about the truth, completeness or representativeness of the data.
- Terminologies are licensed and updated by their owners; the file holds names and patterns, not the vocabularies.
