---
name: ontology-grounding
description: >-
  Antigravity version. Ground biological, oncology, epigenetic, anatomical, cellular, biomarker and data-governance concepts to verified ontology CURIEs (MONDO, DOID, NCIT, HP, GO, UBERON, CL, CHEBI, SO, ECO, OBI, DUO, EFO, ICD10CM, SNOMEDCT) through the biomed-ontology-hub MCP server (.agents/plugins/socrateai-biomed-mcp) and write an auditable retrieval log. Retrieval only; checking the log is the separate provenance-audit skill.
---

> Antigravity copy of `.claude/skills/ontology-grounding` (merged in PR #1), split in two: this skill retrieves, `provenance-audit` checks. The Claude Code original stays unchanged. Not human-checked.

# Ontology Grounding (retrieval)

Drafted 2026-11-29 by a language model, not reviewed by a human. Research infrastructure and hypothesis generation only. Binding policy: `layers/POLICY.md`. No diagnosis, no treatment advice, no dose, no personal risk figure, no instruction to a person.

## Separation of Roles & Scope

- This skill **grounds and audits vocabulary identifiers only**.
- It **never** issues a scientific verdict, **never** fits a model, **never** modifies `program/CLAIMS.psv`, `program/VERDICTS.psv`, `layers/*/manifest.json`, `layers/STATUS.md`, or `layers/POLICY.md`, and **never** overrides `status_cap` (LL-10).
- In a parallel session, write only to new disjoint `results/ext_*` files on an `ext/*` branch (Protocol Rules 1 and 3, LL-9).

## Step-by-Step Procedure

1. **Record the repository anchor (Protocol Rule 2):**
   - Run `git rev-parse HEAD` on `main` (or the base branch) and record the exact 40-character SHA at the top of your retrieval log and report.
2. **Choose the authoritative ontology** using [socrateai_ontology_map.md](./references/socrateai_ontology_map.md):
   - Cancer entities (`L2`) -> `mondo`, `doid`, `ncit`; clinical crosswalk -> `ICD10CM`, `SNOMEDCT`, `MESH` via `map_ontology_crosswalk`
   - Organs / biospecimen matrices (`L2`, `L4`, `intake`) -> `uberon` (use `hierarchicalParents` / `hierarchicalChildren` to include `part_of`)
   - Candidate cells of origin / immune populations (`L1`, `L2`, `U5`, `U6`) -> `cl`
   - Epigenetic, clonal, and hallmark processes (`L1`, `ONTOLOGY.md`, `EPIGENETICS.md`) -> `go` (+ `get_go_annotations` via QuickGO with `ECO` evidence)
   - Sequence / somatic alteration types (`L1`, `L4`) -> `so`
   - Assays & measurements (`L4`, `intake`) -> `obi`, `efo`, `ncit`
   - Pharmacologic / chemical classes (`L3`, never doses) -> `chebi`, `ncit`
   - Clinical phenotypes / adverse-event classes (`L3` harms, `L4`) -> `hp`, `ncit`
   - Cohort consent & data use permissions (`intake/GOVERNANCE.md`, `COHORTS.psv`) -> `duo`
3. **Retrieve before citing (zero-fabrication rule):**
   - Call MCP `search_ontology_terms(query=..., ontology=..., exact=True, defining=True, rows=5)`.
   - If 0 hits, fall back to `exact=False, defining=True, rows=10` and inspect the definition with `get_ontology_term`.
   - Batch-check all candidate CURIEs with `validate_curies(curies=[...], check_online=True)` to catch syntax errors and `is_obsolete=True` terms (record `replaced_by` if obsolete).
   - If an identifier cannot be retrieved online or from a local verified file, mark it `recalled, unretrieved` with tier `X` — never promote an unretrieved code.
4. **Distinguish existence from biological/clinical claim:**
   - A live OLS4/OXO/QuickGO retrieval proves **identifier existence, canonical label, and non-obsolescence** (tier `L`, existence only — analogous to `layers/CITATIONS.psv` for PMIDs).
   - A mapping between an ontology term and a C2 parameter (`r`, `g`, `rho`, `clearance`, `lag`, `e`) remains `ASSUMED` or `SUPPORTED-QUALITATIVE` (per `layers/L1_general_biology/ONTOLOGY.md`), never `TESTED-C2` without a ledger row.
   - For composite slots (e.g., `l2_colorectal`, `l2_vulvar_vaginal_penile`, `l2_mds_mpn`), use `skos:broadMatch` or `skos:narrowMatch` rather than `skos:exactMatch`.
5. **Write the auditable retrieval log (`.psv`):**
   - Pipe-separated, no pipes inside fields, starting with a `#` header containing `main_commit_sha` and UTC date:
     `curie|ontology|label|exists|obsolete|replaced_by|access_path|retrieved_date|tier|target_slot_or_file|claim_scope`
   - Save under `results/layers_retrieval/<unit>_ontology.psv` (inside `LOOP-LAYERS`) or `results/ext_<topic>_ontology.psv` (parallel `ext/*` branch).

6. **Hand the log to the `provenance-audit` skill** (`.agents/skills/provenance-audit/SKILL.md`) for the mechanical checks. This skill does not run them.

## Hard Prohibitions

- Never bypass paywalls, logins, CAPTCHAs, or anti-bot gates (Protocol Rule 7).
- Never cross NHANES deaths or cancers with exposures while an NHANES test is in preparation (Protocol Rule 6).
- Never emit dosing, therapeutic recommendations, or personal risk statements (`layers/POLICY.md` §1).
