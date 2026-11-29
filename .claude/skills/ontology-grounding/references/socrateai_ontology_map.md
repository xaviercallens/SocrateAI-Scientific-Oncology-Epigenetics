Drafted 2026-11-29 by a language model, not reviewed by a human.

# SocrateAI Layer-to-Ontology Selection Map

Research infrastructure only (`layers/POLICY.md`). Use this reference to pick the defining ontology before calling `biomed-ontology-hub` MCP tools. Every CURIE still requires live retrieval and logging; nothing in this reference table bypasses verification.

| Repository Surface | Biological / Clinical Concept | Primary Ontology (OLS4) | Crosswalk / Companion | Relation / Predicate Guidance |
|---|---|---|---|---|
| `layers/L1_general_biology/ONTOLOGY.md` (`l1_hallmarks_ontology`) | Hallmarks, proliferation, apoptosis, senescence, immune evasion, angiogenesis | `go` (Biological Process), `ncit` | `eco` (evidence class) | Keep `ASSUMED` / `SUPPORTED-QUALITATIVE` / `TESTED-C2` flags separate from term existence |
| `layers/L1_general_biology/EPIGENETICS.md` (`l1_epigenetic_state`) | DNA methylation maintenance, PRC2 spreading, chromatin remodelling, histone modification | `go`, `so` | QuickGO (`get_go_annotations` with `ECO` + `PMID`) | Distinguish cell-line evidence from primary tissue |
| `layers/L1_general_biology/` (`l1_clonal_core`, `l1_mutational_signatures`, `l1_germline_susceptibility`, `l1_pharmacogenomic_modifiers`) | Clonal haematopoiesis, driver genes (`DNMT3A`, `TET2`, `SF3B1`, `DPYD`, `UGT1A1`), mutational signatures | `mondo`, `so`, `go` | Monarch (`HGNC`/`NCBIGene` ↔ `MONDO`/`HP`), QuickGO | Never assign a single clonal growth parameter across genes without gene-stratified data |
| `layers/L2_cancer_organ_models/` (41 slots, ~36 cancer entities + 5 subtype splits) | Cancer entity & histology | `mondo`, `doid`, `ncit` | OXO -> `ICD10CM`, `SNOMEDCT`, `MESH`, `OMIM`, `Orphanet` | Use `skos:broadMatch` / `skos:narrowMatch` for composite slots (`l2_colorectal`, `l2_mds_mpn`, `l2_vulvar_vaginal_penile`) |
| `layers/L2_cancer_organ_models/` & `layers/unit_validation/` (`U0`–`U9b`) | Organ, epithelium, stem cell / cell of origin, immune subsets (`naive T cell`) | `uberon`, `cl` | OLS4 `hierarchicalParents` / `hierarchicalChildren` | Prefer `hierarchical*` (`part_of`, `develops_from`) over plain `is_a` |
| `layers/L3_treatments/` (agents, families, harm gaps) | Pharmacologic classes, repurposed drugs, adverse-event classes (never doses) | `chebi`, `ncit`, `hp` | OXO -> `MESH`, `SNOMEDCT` | Strictly no dose or prescribing wording (`layers/POLICY.md` §1) |
| `layers/L4_diagnostics_biomarkers/feature_dictionary.psv` | Biomarkers, biospecimen matrices (`plasma`, `serum`, `stool`), assays (`cfDNA`, `IHC`, `NGS`) | `uberon` (matrix), `obi` (assay), `ncit`, `efo`, `so` | BioPortal `LOINC` (only if `BIOPORTAL_API_KEY` is configured and retrieved) | Unretrieved LOINC/OMOP codes stay tier `X` |
| `layers/intake/data_dictionary.psv`, `COHORTS.psv`, `GOVERNANCE.md` | Cohort data governance, consent codes, ancestry, measurements | `duo`, `hancestro`, `efo`, `obi` | OMOP / FHIR mCODE (retrieved sources only) | Restricted individual data remains in approved enclave; aggregates only |
