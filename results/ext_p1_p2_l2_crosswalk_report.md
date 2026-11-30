Drafted 2026-11-30 by a language model, not reviewed by a human.

# External Contribution P1 + P2: Mechanical Ontology Audit & L2 Cancer SSSOM Crosswalk

Research infrastructure and hypothesis generation only. Binding policy: `layers/POLICY.md`. No diagnosis, no treatment advice, no dose, no personal risk figure, no instruction to a person.

## Protocol Compliance Record (Parallel-Session Rigor Protocol)

| Protocol Rule | Compliance in `ext/p1-p2-ontology-audit-and-l2-crosswalk` |
|---|---|
| **1. Separated roles** | Pure ontology verification and machine-readable crosswalk infrastructure. Zero verdicts, zero model fits, zero changes to `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/*/manifest.json`, or `layers/STATUS.md`. |
| **2. Commit order** | Branched strictly from `main` at commit `1d04a3ef33b3f664404a5f8b309065de073ffad8` (`v1.8.1`). |
| **3. Disjoint files & branch** | Branch `ext/p1-p2-ontology-audit-and-l2-crosswalk`; 4 purely additive files only (`A`), zero overlap with PR #1 (`ext/p4-ontology-mcp-skills`) or PR #2 (`ext/p4-parallel-protocol-tracks-abc`). |
| **4. Provenance** | All 87 OLS4 CURIEs (`MONDO`, `NCIT`, `UBERON`) and clinical crosswalks (`ICD10CM`, `SNOMEDCT`, `MESH`) were retrieved live on `2026-11-30` via EMBL-EBI OLS4 & OXO (<= 4 req/s) through `biomed-ontology-hub`. Zero memory-recalled IDs. |
| **5. Complete search record** | 39 primary L2 cancer/subtype slots + 16 composite subtype expansions queried live (55 disease queries, 55/55 resolved non-obsolete). Structural/demographic slots `l2_template` and `l2_aya_strata` intentionally unmapped to disease classes. `l2_paediatric_solid` resolved in `NCIT` (`NCIT:C9107`, 0 OXO xrefs at distance 1, recorded transparently). |
| **6. No pre-registration outcome read** | Zero cohort or NHANES data touched. |
| **7. Sanctioned access** | Public EMBL-EBI OLS4 & OXO APIs only (https://www.ebi.ac.uk/ols4/api-docs). |
| **8. Independent verification** | Offline mechanical gate `sim/ext_layers_ontology_audit.py --selftest` includes positive + 6 negative controls (unknown CURIE, `exists=no`, obsolete CURIE, bad flag, malformed registry). |
| **9. Exploratory containment** | No existing schema or validator altered; wiring into `layers/core/validate.py` remains an owner decision. |

## Deliverables

1. `sim/ext_layers_ontology_audit.py` — Pure stdlib Python (`python3 -P`) mechanical ontology CURIE auditor mirroring `sim/layers_citation_audit.py` (`v1.7.1`). Supports `--selftest`, `--fetch` (OLS4 <= 4 req/s), and offline registry verification.
2. `results/ext_l2_cancers_crosswalk.sssom.tsv` — **194 verified SSSOM mappings** linking all **39 cancer/subtype slots** in `layers/L2_cancer_organ_models/manifest.json` to:
   - Canonical disease classes (`MONDO` / `NCIT`) using honest SKOS predicates (`skos:exactMatch` for single entities; `skos:closeMatch` / `skos:narrowMatch` for composite and subtype-split slots such as `l2_colorectal`, `l2_mds_mpn`, `l2_vulvar_vaginal_penile`, `l2_brain_other`, `l2_paediatric_haem_cns`, `l2_leukaemia_by_type`, `l2_lymphoma_by_type`, `l2_head_neck_by_site`, `l2_breast_subtypes`, `l2_lung_by_histology`).
   - Primary anatomical sites (`UBERON`, predicate `ro:located_in`), preparing clean joins to `layers/intake/data_dictionary.psv`.
   - Distance-1 clinical registry xrefs (`ICD10CM`, `SNOMEDCT`, `MESH`) via EMBL-EBI OXO & OLS4 `database_cross_reference` (`oboInOwl:hasDbXref` / `skos:closeMatch`), preparing GL4 registry-incidence alignment (`SEER`, `NORDCAN`, `ECIS`, `CI5`, `FRANCIM`, `OMOP`, `mCODE`).
3. `results/ext_ONTOLOGY_CODES.psv` — Offline mechanical audit registry of all **87 unique OLS4 CURIEs** cited in `results/ext_l2_cancers_crosswalk.sssom.tsv` (`87/87 exists=yes, obsolete=no`).

## Known Limitations (Stated Honestly)

- **Existence vs. clinical equivalence:** Like `layers/CITATIONS.psv`, passing `ext_layers_ontology_audit.py` verifies that every `MONDO`/`NCIT`/`UBERON` identifier exists in OLS4 and is not obsolete. Assigning registry case-definition boundaries (e.g. exact ICD-O-3 topography/morphology inclusion/exclusion criteria per cancer card) still requires domain/human review before any GL4 fit.
- **Unmapped non-entity slots:** `l2_template` (card template) and `l2_aya_strata` (age-stratum specification 15–39) are not disease entities and are omitted by design.
- **Distance-1 clinical gaps:** `NCIT:C9107` (*Childhood Solid Neoplasm*) returned 0 distance-1 OXO crosswalks to `ICD10CM`/`SNOMEDCT`/`MESH`; no multi-hop guess was inserted.

## Verification Commands for Claude Code / Owner

```bash
python3 -P sim/ext_layers_ontology_audit.py --selftest
python3 -P sim/ext_layers_ontology_audit.py --registry results/ext_ONTOLOGY_CODES.psv results/ext_l2_cancers_crosswalk.sssom.tsv
python3 sim/check_ledger.py --selftest && python3 sim/check_ledger.py
python3 -P layers/core/validate.py --selftest && python3 -P layers/core/validate.py
```
