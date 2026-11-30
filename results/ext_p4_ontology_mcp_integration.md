Drafted 2026-11-29 by a language model, not reviewed by a human.

# External Contribution P4: Ontology MCP Integration, Skills, and Provenance Validator

Research infrastructure only. Binding policy: `layers/POLICY.md`. No diagnosis, no treatment advice, no clinical regimen, no personal risk figure, no instruction to a person.

## Protocol Compliance Record (Parallel-Session Rigor Protocol)

| Protocol Rule | Compliance in this PR (`ext/p4-ontology-mcp-skills`) |
|---|---|
| **1. Separated roles** | Tooling, skill, and offline provenance validator only. Zero verdicts rendered, zero models fitted, zero edits to `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/*/manifest.json`, or `layers/STATUS.md`. |
| **2. Commit order** | Branched strictly from `main` at commit `1d04a3ef33b3f664404a5f8b309065de073ffad8` (tag `v1.8.1`). No blind test plans or reading scripts opened or altered. |
| **3. Disjoint files & branch** | Branch `ext/p4-ontology-mcp-skills`; purely additive new files only. Zero existing repository files modified (respecting LL-9 and LL-10). |
| **4. Full provenance** | Every ontology CURIE in `results/ext_p4_sample_ontology_retrieval.psv` was queried live on `2026-11-29` via EMBL-EBI OLS4 (`ols4:search+get_term`) with exact existence and non-obsolescence checks; zero memory-recalled IDs promoted. |
| **5. Complete search record** | Recorded below (18/18 OLS4 queries resolved on exact match, 0 failed; noted that `DNA methylation` exact-defining match resolved to `GO:0141119`, narrower than general `GO:0006306`, documented transparently). |
| **6. No pre-registration outcome read** | Zero NHANES files read; zero outcome-exposure cross-tabulations performed. |
| **7. Access ethics** | Only public open APIs (`https://www.ebi.ac.uk/ols4/api`) queried under <= 4 req/s rate limiting; zero paywall, login, or anti-bot bypass. |
| **8. Independent verification** | Independent positive/negative self-tests included in `sim/ext_ontology_provenance_check.py` (2 positive, 8 negative controls). |
| **9. Exploratory containment** | No frozen rules modified; `layers/core/validate.py` and `sim/check_ledger.py` remain untouched and `ACCEPTED`. |

## Files Added

1. `.agents/skills.json` — Exposes `.claude/skills` cleanly to Antigravity without duplicating existing skills (`p0-preflight`, `registered-test`, `resume-lost-session`).
2. `.agents/plugins/biomed-ontology/` (`plugin.json`, `mcp_config.json`, `rules/AGENTS.md`, `README.md`) — Portable read-only MCP plugin definition connecting `biomed-ontology-mcp` (OLS4, OXO, Monarch Initiative, QuickGO, local OBO/SSSOM) with `layers/POLICY.md` rules.
3. `.claude/skills/ontology-grounding/` (`SKILL.md`, `references/socrateai_ontology_map.md`) — Operational runbook mapping layers `L1`–`L6` and `intake` to defining ontologies, enforcing zero-fabrication CURIE rules, retrieval logs, and `ASSUMED`/`SUPPORTED-QUALITATIVE` preservation.
4. `sim/ext_ontology_provenance_check.py` — Pure stdlib Python (`python3 -P`) offline validator for both ontology retrieval logs (11 columns) and Parallel Protocol Rule 4 external provenance tables (10 columns), with `--selftest` (2 positive + 8 negative controls).
5. `results/ext_p4_sample_ontology_retrieval.psv` — 21 live-verified CURIEs across `MONDO`, `UBERON`, `CL`, `GO`, `CHEBI`, `SO`, `EFO`, and `DUO` (20 active + 1 live obsolescence catch: `GO:0006306`) demonstrating the auditable retrieval-log format.

## Search & Verification Log (Rule 5)

- **Queries attempted (2026-11-29 via `biomed-ontology-hub` -> EMBL-EBI OLS4 API):** 21 queries across 8 ontologies (`mondo`, `uberon`, `cl`, `go`, `chebi`, `so`, `efo`, `duo`).
- **Resolved:** 20 active non-obsolete terms (`exists=yes`, `obsolete=no`) + 1 obsolete term caught live (`GO:0006306`).
- **Live obsolescence catch (Rule 5 — illustrates why zero-fabrication verification matters):** Checking `GO:0006306` (*"DNA methylation"*, frequently cited from memory in epigenetics literature) returned `is_obsolete=true` (*"This term was obsoleted because it represents a molecular function"*). Live OLS4 search instead returned the active biological-process term `GO:0141119` (*chromosomal DNA methylation maintenance following DNA replication*) and molecular-function term `GO:0003886` (*DNA (cytosine-5-)-methyltransferase activity*). Both are logged in `results/ext_p4_sample_ontology_retrieval.psv`.
- **Repository gates checked on this branch:**
  - `python3 -P sim/ext_ontology_provenance_check.py --selftest` -> `SELFTEST OK`
  - `python3 -P sim/ext_ontology_provenance_check.py results/ext_p4_sample_ontology_retrieval.psv` -> `VERDICT: ACCEPTED`
  - `python3 sim/check_ledger.py --selftest` & `python3 sim/check_ledger.py` -> `A 10, C 99, L 5, X 18, VERDICT: ACCEPTED` (unchanged)
  - `python3 -P layers/core/validate.py --selftest` & `python3 -P layers/core/validate.py` -> `layers: 7, slots: 261, VERDICT: ACCEPTED` (unchanged)

## Owner Gates Remaining (Reserved to Owner / Main Session)

- Reviewing and merging this PR into `main`.
- Deciding whether to wire `sim/ext_ontology_provenance_check.py` into `layers/core/validate.py` or `.github/workflows/` in a future iteration.
- Any slot status update, ledger entry, test registration, or external correspondence.
