---
name: provenance-audit
description: >-
  Antigravity version. Mechanically check an ontology retrieval log or an external-data provenance table (.psv) with sim/ext_ontology_provenance_check.py, plus the repository's layer and ledger checks, before committing on an ext/* branch. Checks form and provenance only, never the truth of a value or a verdict.
---

> Split from the Claude Code `ontology-grounding` skill (PR #1). Not human-checked. Research infrastructure only: no diagnosis, no treatment advice, no dose, no personal risk figure (`layers/POLICY.md`).

# Provenance Audit

## Scope
- Reads a `.psv` and reports pass or fail. It never edits the file, the ledger, manifests or slot statuses, and never issues a scientific verdict.
- Two schemas are auto-detected from the header row: the 11-column ontology retrieval log (`curie|ontology|label|exists|obsolete|replaced_by|access_path|retrieved_date|tier|target_slot_or_file|claim_scope`) and the 10-column external-data provenance table (Parallel Protocol Rule 4).

## Procedure
1. Self-test the checker first (positive and negative controls):
   `python3 -P sim/ext_ontology_provenance_check.py --selftest`
2. Check each table: `python3 -P sim/ext_ontology_provenance_check.py <file.psv>`
3. Layer policy and ledger integrity: `python3 -P layers/core/validate.py` and `python3 sim/check_ledger.py`
4. Report each failure with file and row. Do not fix a table by changing a value; send it back to the retrieval step. A code that could not be retrieved stays tier `X` ("recalled, unretrieved").
5. On a parallel `ext/*` branch, write only new `results/ext_*` files; `sim/ext_pr_check.py N` is the merge gate.

## Hard Prohibitions
- No paywall, login or CAPTCHA bypass (Protocol Rule 7).
- No NHANES deaths or cancers crossed with exposures while an NHANES test is in preparation (Protocol Rule 6).
- No dosing, therapeutic recommendation or personal risk statement.
