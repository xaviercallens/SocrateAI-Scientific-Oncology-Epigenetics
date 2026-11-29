Drafted 2026-11-29 by a language model, not reviewed by a human.

# Biomed Ontology Hub — Antigravity / Claude MCP Plugin

Research infrastructure only. Binding policy: `../../../layers/POLICY.md`.

## Purpose

Exposes the read-only `biomed-ontology-hub` MCP server (EMBL-EBI OLS4, OXO, Monarch Initiative v3, QuickGO, optional NCBO BioPortal, and local OBO/SSSOM datasets) to agent workflows so that ontology CURIEs cited in `layers/` and `results/ext_*` are mechanically verified rather than recalled from memory (tier X).

## Local Setup

`mcp_config.json` expects `biomed-ontology-mcp` on `PATH`. If installed inside a dedicated `uv` workspace (for example `biomed-ontology-hub`), either:

1. Add its `.venv/bin` to `PATH` (or symlink `biomed-ontology-mcp` into `~/.local/bin`), **or**
2. Configure your personal machine-local `~/.gemini/config/mcp_config.json` (or Claude Code `.mcp.json`, gitignored) using `uv --directory <PATH_TO_BIOMED_ONTOLOGY_HUB> run biomed-ontology-mcp`.

For offline or air-gapped runs, set `BIOMED_ONTO_OFFLINE=true` in your local environment; cached SQLite lookups and local `.obo` / `.sssom.tsv` datasets remain queryable with zero network traffic.

## Verification

Validate any generated ontology retrieval log or external provenance table offline with pure stdlib Python:

```bash
python3 -P sim/ext_ontology_provenance_check.py --selftest
python3 -P sim/ext_ontology_provenance_check.py results/ext_p4_sample_ontology_retrieval.psv
```

## Terms of Use & Rate Limits

EMBL-EBI OLS4, OXO, and QuickGO queries obey EBI's Terms of Use (https://www.ebi.ac.uk/ols4/api-docs) via built-in rate limiting (<= 4 req/s) and SQLite caching. No personal, cohort-level, or unpublished project data is ever transmitted—only public ontology identifiers and labels.
