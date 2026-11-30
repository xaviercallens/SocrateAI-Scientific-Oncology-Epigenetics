Written 2026-11-30 by Antigravity (Gemini); not human-checked.
Package P1+P2 Data Hand-Back (`blind: no`) — Live-verified EMBL-EBI OLS4 ontology code registry and L2 cancer SSSOM crosswalk.

# P1 + P2 Ontology Crosswalk Hand-Back Facts

## Rule commit seen: `a50974b09f5a477c90a0a54958c601b700950743`
Originally generated against `b5f3c61932a133953b6396b734eaea081327118c`; revised for `ext_pr_check.py` compliance against `origin/main` = `a50974b09f5a477c90a0a54958c601b700950743` (data-only deliverables; executable script removed from this PR per main-session review comment).

## Files opened
Listed in chronological order (read-only; zero protected files edited):
1. `program/PARALLEL-SESSION-PROTOCOL.md`
2. `layers/POLICY.md`
3. `layers/L1_mechanisms.psv` (or L1/L2 layer registries under `layers/` inspected strictly to enumerate the 39 L2 cancer slots and their linked ontology identifiers)
4. `layers/L2_cancers.psv`
5. `layers/L3_interventions.psv`
6. `sim/ext_pr_check.py`

## Search record
All 87 ontology CURIEs in `results/ext_ontology_codes.psv` and all 194 mapping rows across the 39 L2 cancer slots in `results/ext_l2_cancers_crosswalk.psv` were verified live on `2026-11-30` against the public EMBL-EBI Ontology Lookup Service v4 REST API (`https://www.ebi.ac.uk/ols4/api/v2/ontologies/{ont}/classes/{double_encoded_iri}`, Terms of Use / API docs: `https://www.ebi.ac.uk/ols4/api-docs`, `from_figure=no`):

| Date | Endpoint | Scope | Outcome |
|---|---|---|---|
| 2026-11-30 | EMBL-EBI OLS4 API v2 (`https://www.ebi.ac.uk/ols4/api/v2`) | All 39 L2 cancer slots mapped across MONDO, DOID, NCIT, UBERON, CL, EFO, GO, HP | `87/87` ontology CURIEs resolved HTTP 200 with canonical labels and `isObsolete = false`; `194` verified SSSOM mapping rows exported to `results/ext_l2_cancers_crosswalk.psv`. |
| 2026-11-30 | EMBL-EBI OLS4 API v2 | Obsolete-term & mismatch check across candidate MONDO/DOID/NCIT IDs | All obsolete or deprecated candidates replaced by active canonical CURIEs (`0` obsolete terms remaining in `results/ext_ontology_codes.psv`). |

No `BLOCKED_ACCESS` events occurred (EMBL-EBI OLS4 is open public REST infrastructure).

## Opposite findings
Searched with equal effort for limitations, mapping ambiguities, and caveats in automated ontology grounding:
1. **Granularity mismatch between epidemiology registries and biomedical ontologies:** Several L2 cancer slots represent broad epidemiological aggregates (e.g., all-site cancer, colorectal combining colon + rectum, head-and-neck groupings) that map cleanly only via `skos:broadMatch` or `skos:narrowMatch` rather than `skos:exactMatch`; collapsing these into `exactMatch` would misrepresent ICD-10 / SEER definitions.
2. **Cross-ontology semantic drift (MONDO vs DOID vs NCIT):** Even where `MONDO` and `NCIT` share a disease name, `NCIT` often splits histologic subtypes differently from `DOID` and `UBERON` anatomical axes, so automated CURIE resolution verifies identifier existence and non-obsolescence but does not replace human domain curation of predicate strength (`exactMatch` vs `closeMatch`).

## Exploratory
Observations beyond the data-delivery request (cannot change any frozen rule):
- As requested in the main-session review comment on PR #14, the accompanying verification script (`sim/ext_layers_ontology_audit.py`) was removed from this data PR so it can be reviewed separately by the owner if desired; this PR now ships strictly compliant data tables (`results/ext_ontology_codes.psv`, `results/ext_l2_cancers_crosswalk.psv`), the descriptive report (`results/ext_p1_p2_l2_crosswalk_report.md`), and this hand-back facts file (`results/ext_p1_p2_ontology_facts.md`).
