---
name: aureliadb-scientific-memory
description: >-
  Query, analyze, rerun, and update AureliaDB (LiaDB) via the `lia` CLI or
  `aurelia-mcp` MCP server. Use before designing any new experiment to avoid
  repeating falsified hypotheses, during statistical meta-analysis (`cal_lens`),
  for hybrid HNSW vector + BM25 search and Kuzu Cypher graph traversal, and at
  wave end to ingest new positive/null/falsified results and verify reruns.
---

# AureliaDB (`LiaDB`) Scientific Memory & Agent Rerun Skill

Use **AureliaDB** (`lia` CLI + `aurelia-mcp` stdio MCP server) as the persistent multimodal memory layer (DuckDB 2.0 `vss` HNSW + `fts` BM25 + Parquet + Kuzu 0.11 Cypher graph + `O.R.E.O.` ledger + `cal_lens` statistics) before, during, and after every research wave.

> **Core Principle:** *"Never re-run a falsified hypothesis blind, and never let a null result disappear from memory — check the O.R.E.O. ledger, vector neighborhood, and knowledge graph first, then log and verify every new outcome."*

---

## Mandatory Autonomous-Loop Hooks

### 1. Pre-Wave Recall & Anti-Duplication (Before Choosing Cohorts or Models)
Run BEFORE authoring any new experiment package:
1. **Check O.R.E.O. falsified/null memory:** `lia oreo --limit 15` (or MCP `aurelia_overview` + `aurelia_hybrid_search` with `outcome_filter="FALSIFIED"`).
2. **Semantic + statistical similarity check:** `lia search "<proposed hypothesis / cohort / modality>" --top-k 8` (MCP `aurelia_hybrid_search`) to surface matching past failures AND matching `LL-NN` rules.
3. **Graph saturation & `04-2` hold-out lock check:** Query Kuzu Cypher (`lia graph` / MCP `aurelia_graph_cypher`) to confirm a candidate cohort has `0` prior runs and `is_restricted_holdout = FALSE` in `cohorts`.
4. **Calibration baseline check (`cal_lens`):** Run `lia stats --kind full` (MCP `aurelia_cal_lens_stats`) to review cross-study baseline deltas, `#335` random-panel shares, and `03-1` transductive-vs-inductive behavior.

### 2. Mid-Wave Verification & Deterministic Rerun
- Retrieve and rerun any stored `verifier_script` or `sim/` `--selftest` directly from AureliaDB:
  - `lia rerun <EXP_ID> --mode offline_verifier` (or `--mode selftest`)
  - MCP: `aurelia_rerun_experiment(exp_id="<EXP_ID>", mode="offline_verifier")`
- **Strict Hold-Out Guard (`04-2` / `LL-37`):** The runner blocks `--run-holdout` / `--run-registered` with `HoldoutGuardError`; never bypass this guard.

### 3. Post-Wave Ingestion & Public Snapshot Sync
At the close of every wave (right after pushing the wave and updating `LL.md` & portable skills):
1. Re-ingest the updated repository, `LL.md`, and `CATALOG.json`:
   ```bash
   uv run --project /path/to/aureliadb lia ingest \
     --repo /path/to/repo --ll-file /path/to/LL.md --catalog /path/to/CATALOG.json
   ```
2. Verify every newly added experiment via `lia rerun <NEW_EXP_ID> --mode offline_verifier` (`sha256_verified = true`, `exit_code = 0`).
3. Verify `lia bootstrap` (rebuilding from open Parquet) and zero host paths before publishing snapshots.

---

## Available Agent MCP Tools (`aurelia-mcp`)

See [Agent Workflows & Cypher/SQL Recipes](./references/agent-workflows.md) for copy-paste queries across all 9 MCP tools:
`aurelia_overview`, `aurelia_hybrid_search`, `aurelia_similar_experiments`, `aurelia_sql_query`, `aurelia_graph_cypher`, `aurelia_experiment_card`, `aurelia_cal_lens_stats`, `aurelia_rerun_experiment`, and `aurelia_log_experiment`.
