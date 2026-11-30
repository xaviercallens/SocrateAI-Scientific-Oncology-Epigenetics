---
name: parallel-data-audit
description: >-
  Run parallel external data collection (Track A), independent blind verification
  and planted-fault script audits (Track B), or value-free genetics and Layer-1
  test-plan design (Track C) under the 9-point Parallel-Session Rigor Protocol.
  Use whenever a secondary session contributes on an ext/* branch without disturbing
  the main session, ledger, or slot statuses.
---

# Parallel-Session Data Collection, Blind Verification & Audit Protocol

Drafted 2026-11-29 by a language model, not reviewed by a human. Research infrastructure and hypothesis generation only. Binding policy: `layers/POLICY.md`. No diagnosis, no treatment advice, no dose, no personal risk figure, no instruction to a person.

## The Nine Binding Rules (Protocole pour préserver la rigueur)

1. **Separated roles (Rôles séparés).** This session collects, verifies, and audits only. It **never** issues a verdict, **never** fits a model on collected values, and **never** touches `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/*/manifest.json`, or `layers/STATUS.md`.
2. **Commit order is proof (L'ordre fait preuve).** Take a task only if its governing rule is already committed on `main`, and record the exact `git rev-parse main` SHA seen at the start of the work. For blind tasks (Track B), **never** open the existing plan, extraction, or reading script before completing independent extraction from the primary source.
3. **Disjoint files & branches (Fichiers séparés).** Write **only** new `results/ext_*` files (or explicitly authorized skill/tooling files) on an `ext/*` branch, delivered by pull request — never commit directly to `main` and never overwrite files owned by the main session (LL-9).
4. **Full provenance for every number (Provenance).** Every numeric value must carry: `source` (PMID/DOI/registry), `table_or_figure`, `row_or_locator`, `access_path`, `retrieved_date` (`YYYY-MM-DD`), `from_figure` (`yes`/`no` — values read from a figure must be flagged explicitly), `tier`, and `main_commit_sha`. A value recalled from memory carries tier `X` and may never be used by any rule.
5. **Complete search record (Compte rendu entier).** Report the full search: every query string, every failed retrieval or dead end, and sources reporting opposite or null findings with equal effort in both directions.
6. **No pre-registration outcome read (Aucun résultat lu avant enregistrement).** While any test is being prepared on NHANES, **never** cross deaths or cancers with any exposure.
7. **Sanctioned access only (Accès).** Never bypass a paywall, login, CAPTCHA, or anti-bot gate. Restricted individual-level data stays strictly inside its approved environment; only authorized aggregate tables may leave.
8. **Blind verification from primary source (Vérification depuis la source).** On Track B audits, extract directly from the primary publication/table without reading the previous extraction first. After finishing, compare side-by-side and list every discrepancy transparently — never fix discrepancies silently.
9. **Exploratory containment (Hors demande = exploratoire).** Anything noticed beyond the requested scope is marked `EXPLORATORY` and never alters any frozen rule.

## Owner-Reserved Gates (Never Executed Autonomously)

Reserved strictly to the owner and main session:
- Registering or executing a registered test (`registered-test` skill)
- Changing any rule, `layers/POLICY.md`, or slot status (`status_cap`, LL-10)
- Pushing to `main`, publishing releases/Zenodo, or contacting external authors/cohorts

## Workstream Templates

### Track A — External Open-Access Aggregate Data Targets
- Save outputs as `results/ext_a_<topic>.md` + `results/ext_a_<topic>_provenance.psv` (10-column schema checked by `sim/ext_ontology_provenance_check.py`).
- Ground biological entities (tissues, cell types, biomarkers, covariates, DUO consent codes) via the `ontology-grounding` skill and `biomed-ontology-hub` MCP server.
- State explicitly when a table/supplement is paywalled or restricted (`BLOCKED_ACCESS` in the search log; never scrape around barriers).

### Track B — Independent Blind Verification & Planted-Fault Audit
- **Blind re-extraction** (e.g. UK Biobank recalculation check, provisional PMIDs, aspirin series 3):
  1. Do **not** read the existing repo extraction file first.
  2. Re-extract from the primary source into `results/ext_b_<topic>_blind.md` + `_provenance.psv`.
  3. Only after committing or freezing the blind table, diff against the repo's table in `results/ext_b_<topic>_discrepancies.md` listing every match and mismatch without silent edits.
- **Planted-fault script audit** (e.g. `sim/agegrowth_preflight.py`, future registered scripts):
  - Auditor must differ from script author (`MANIFESTO.md` #4).
  - Test at least 5 planted faults on an isolated copy (sign flip, swapped arms/ages, broken restart/optimiser trap, leaked outcome column, broken seed/checkpoint integrity) and verify each fault is caught before returning `AUDIT PASS` or `AUDIT FAIL` in `results/ext_b_audit_<script>.md`.

### Track C — Genetics & Value-Free Layer-1 Mechanism Test Plans
- Value-free plans contain **zero** extracted empirical numbers and **zero** verdicts.
- Every plan must pre-specify (per `layers/unit_validation/GATE.md`, `LL-11`, `LL-12`):
  - Exact observable & unit, band width & re-banding rule (LL-12), sex/subgroup split, refuting outcome row, rival null model, and ontology-grounded gene/pathway/tissue CURIEs (`HGNC`, `GO`, `MONDO`, `UBERON`, `CL`, `SO`).

## Pre-PR Mechanical Verification

Before requesting review on any `ext/*` branch:
```bash
python3 sim/check_ledger.py --selftest && python3 sim/check_ledger.py
python3 -P layers/core/validate.py --selftest && python3 -P layers/core/validate.py
python3 -P sim/ext_ontology_provenance_check.py --selftest
```
Verify `git diff main -- program/ layers/ lean/` is completely empty.
