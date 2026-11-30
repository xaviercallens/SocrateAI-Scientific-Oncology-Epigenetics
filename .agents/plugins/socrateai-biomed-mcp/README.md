Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# SocrateAI Biomedical & Ontology MCP Plugin — Owner Review Guide

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical diagnosis, no treatment guidance, no regimen specification, no personal risk figure, no instruction to a person.

## Why This Dedicated Owner-Review PR Exists

Per `program/PARALLEL-SESSION-PROTOCOL.md` §5 and the main-session review on PR #1 (`ext/p4-ontology-mcp-skills`), persistent MCP tool integrations are **owner decisions**, separate from the 2-hourly data-only parallel pull-request stream. This plugin replaces any unpinned third-party binary with:

- **Tier 1 (Default active in `mcp_config.json`) — Zero-install official institutional Streamable-HTTP MCP servers:** Connects directly over HTTPS (MCP Streamable HTTP `2025-03-26`) to EMBL-EBI OLS4, Open Targets Platform, and EMBL-EBI IntAct/DisProt. **Zero local executables are installed or launched.**
- **Tier 2 (Opt-in only in `mcp_config_with_biomcp.json`) — Pinned local oncology MCP (`biomcp-cli==0.9.3`):** Isolated in a separate opt-in file with exact upstream GitHub commit, MIT license, and live-verified PyPI wheel SHA-256 checksums in `CHECKSUMS.sha256` (plus pure-Python `biomcp-python==0.7.3` wheel and sdist digests for auditability).
- **Companion offline deterministic Python ontology tools (NOT MCP servers):** `oaklib==0.7.5` (Apache-2.0) and `sssom==0.4.23` (MIT) pinned in `CHECKSUMS.sha256` for reproducible offline ontology/crosswalk validation without network dependence.

---

## Tier 1: Official Institutional Streamable-HTTP MCPs (Default Active)

All three endpoints were live-verified on **2026-11-30T08:20:15Z** via JSON-RPC 2.0 `initialize` + `notifications/initialized` + `tools/list` plus one read-only `tools/call` smoke test each (**42 live tools total, 0 local binaries**):

| Server ID | Streamable-HTTP Endpoint | Live Server Info (2026-11-30) | MCP Protocol | Verified Tool Count | Upstream Source & License | Terms of Use |
|---|---|---|---|---:|---|---|
| `embl-ebi-ols4` | `https://www.ebi.ac.uk/ols4/api/mcp` | `mcp-server` `1.0.0` | `2025-03-26` | 12 | `https://github.com/EBISPOT/ols4` (Apache-2.0) | `https://www.ebi.ac.uk/about/terms-of-use/` |
| `opentargets-platform` | `https://mcp.platform.opentargets.org/mcp` | `Model Context Protocol server for Open Targets Platform version 2026.7.1` | `2025-03-26` | 5 | `https://github.com/opentargets/platform-mcp` @ `742f7ef452a2d4a2bfdace32e9fe689fc6c717c1` (Apache-2.0) | `https://platform-docs.opentargets.org/licence` |
| `embl-ebi-intact` | `https://www.ebi.ac.uk/intact/mcp` | `intact-disprot-mcp` `0.1.0` | `2025-03-26` | 25 | EMBL-EBI IntAct / DisProt (`https://www.ebi.ac.uk/intact/documentation/about`) | `https://www.ebi.ac.uk/about/terms-of-use/` |

### Live-Verified Tool Inventory (2026-11-30T08:20:15Z)

- **`embl-ebi-ols4` (12 tools):** `fetch`, `getAncestors`, `getClassSimilarity`, `getChildren`, `getDescendants`, `getSimilarClasses`, `listEmbeddingModels`, `listOntologies`, `search`, `searchClasses`, `searchClassesWithEmbeddingModel`, `searchWithEmbeddingModel`.
- **`opentargets-platform` (5 tools):** `batch_query_open_targets_graphql`, `get_open_targets_graphql_schema`, `get_type_dependencies`, `query_open_targets_graphql`, `search_entities`.
- **`embl-ebi-intact` (25 tools):**
  - Utility / PSI-MI / UniProt (4): `ping`, `validate_uniprot`, `mi_search`, `mi_descendants`.
  - IntAct interactions & complexes (12): `intact_search_interactors`, `intact_interactions`, `intact_query_fields`, `intact_interaction_details`, `intact_features`, `intact_protein_features`, `intact_export_interaction`, `intact_facets`, `intact_statistics`, `intact_network`, `intact_complex`, `intact_interactor_details`.
  - DisProt disorder & composite IntAct-DisProt analyses (9): `disprot_disorder`, `disprot_search`, `disprot_release_compare`, `disprot_batch`, `disprot_list_ids`, `disprot_statistics`, `disordered_interactions`, `feature_disorder_overlap`, `enrichment_disorder`.

---

## Tier 2: Optional Pinned Local Oncology MCP (`biomcp-cli==0.9.3`)

Antigravity automatically reads **only** `mcp_config.json`. The file `mcp_config_with_biomcp.json` is **inactive by default** and provided solely if the owner chooses to opt into local BioMCP execution.

- **Launch command:** `uvx --from biomcp-cli==0.9.3 biomcp run`
- **Upstream repository:** `https://github.com/genomoncology/biomcp` (MIT)
  - `main` HEAD verified on 2026-11-30: `561d3fe06d9dff5485f13a82a4108371f6fdfe88` (2026-11-05)
  - Release tag `v0.9.3` commit: `5641de7d7b79b53872f8599dbb4dba22e611dcaf` (2026-10-18)
- **Documentation:** `https://biomcp.org`
- **Supply-chain warning (PyPI name collision):** Always pin `biomcp-cli==0.9.3` (or pure-Python legacy `biomcp-python==0.7.3`). Never install bare `biomcp` from PyPI (`biomcp==0.0.1` is an unrelated third-party package, not GenomOncology BioMCP).
- **Binary wheel audit note:** `biomcp-cli==0.9.3` publishes platform-specific prebuilt wheels (~16–18 MB) without a PyPI source tarball (`sdist`). For pure-Python source auditability, `CHECKSUMS.sha256` also records the live-verified wheel and `sdist` SHA-256 digests for `biomcp-python==0.7.3`.

### Summary of Primary SHA-256 Digests (Full Multi-Platform List in `CHECKSUMS.sha256`)

| Package & Version | Artifact | Role | License | Live-Verified SHA-256 (2026-11-30) |
|---|---|---|---|---|
| `biomcp-cli==0.9.3` | `biomcp_cli-0.9.3-py3-none-manylinux_2_28_x86_64.whl` | Tier 2 optional local MCP (Linux x86_64) | MIT | `7432e77b0f224a03048aaaa2e3105cc7f73391f5521137bcd731a470f73c5b9a` |
| `biomcp-python==0.7.3` | `biomcp_python-0.7.3-py3-none-any.whl` | Tier 2 pure-Python alternative (wheel) | MIT (repo) | `80dfae9eb9c47cee35801cd334df57b05225bb023343183f6035f3303c7a960b` |
| `oaklib==0.7.5` | `oaklib-0.7.5-py3-none-any.whl` | Companion offline ontology CLI/lib (not MCP) | Apache-2.0 | `69ba75efb2f7840662a615b4673764841aacbb7729357816e4064f2de18b31b2` |
| `sssom==0.4.23` | `sssom-0.4.23-py3-none-any.whl` | Companion offline SSSOM crosswalk lib (not MCP) | MIT | `399838cf9941c0acde025ec29ba2b3b9626dce7e658219f0f852462ab8701c0b` |

---

## Reproducible Verification Commands (For Owner Review)

### 1. Verify Tier 1 Streamable-HTTP MCP Handshake & Tool Counts
```bash
python3 - <<'PY'
import json, urllib.request
for name, url in [
    ("embl-ebi-ols4", "https://www.ebi.ac.uk/ols4/api/mcp"),
    ("opentargets-platform", "https://mcp.platform.opentargets.org/mcp"),
    ("embl-ebi-intact", "https://www.ebi.ac.uk/intact/mcp"),
]:
    hdrs = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    init = {"jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "owner-check", "version": "1.0"}}}
    req = urllib.request.Request(url, data=json.dumps(init).encode(), headers=hdrs, method="POST")
    with urllib.request.urlopen(req, timeout=20) as r:
        sid = r.headers.get("Mcp-Session-Id") or r.headers.get("mcp-session-id")
        r.read()
    if sid:
        hdrs["Mcp-Session-Id"] = sid
    req2 = urllib.request.Request(url, data=json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}).encode(), headers=hdrs, method="POST")
    with urllib.request.urlopen(req2, timeout=20) as r:
        raw = r.read().decode()
        payload = next((json.loads(l[5:].strip()) for l in raw.splitlines() if l.startswith("data:")), None) or json.loads(raw)
        print(name, "HTTP", r.status, "tools:", len(payload["result"]["tools"]))
PY
```

### 2. Verify Tier 2 & Companion PyPI Wheels Against `CHECKSUMS.sha256`
```bash
mkdir -p /tmp/socrateai-mcp-verify && cd /tmp/socrateai-mcp-verify
pip download --no-deps --only-binary=:all: \
  biomcp-cli==0.9.3 biomcp-python==0.7.3 oaklib==0.7.5 sssom==0.4.23
sha256sum --ignore-missing -c \
  /path/to/repo/.agents/plugins/socrateai-biomed-mcp/CHECKSUMS.sha256
```

### 3. Opt Into Tier 2 BioMCP (Owner Decision Only)
Only after inspecting and verifying `biomcp-cli==0.9.3` against `CHECKSUMS.sha256`, the owner can either:
- Copy `mcp_config_with_biomcp.json` over `mcp_config.json`, or
- Register the `biomcp` server locally in `~/.gemini/config/mcp_config.json` without modifying the repository default.

### 4. Disable Plugin Globally (If Desired)
In `~/.gemini/config/config.json`:
```json
{
  "plugins": {
    "socrateai-biomed-mcp": { "enabled": false }
  }
}
```

### 5. Companion `.agents/skills.json` Note
`.agents/skills.json` registers `.claude/skills` via Antigravity's standard `entries` array (indexing `.claude/skills/parallel-data-audit/SKILL.md` and the existing repository skills) while documenting optional skills (`ontology-grounding` in PR #1 and complementary MIT skills in a separate Owner-Review PR). If a future strict schema validator rejects informational keys outside `entries`/`inherits`, trim `.agents/skills.json` to `{"entries": [{"path": ".claude/skills"}]}`.

---

## Terms of Use & License Links (Live-Verified HTTP 200 on 2026-11-30)

- EMBL-EBI Terms of Use (OLS4 & IntAct): https://www.ebi.ac.uk/about/terms-of-use/
- EMBL-EBI OLS4 Service & Apache-2.0 Source: https://www.ebi.ac.uk/ols4/ | https://github.com/EBISPOT/ols4
- EMBL-EBI IntAct Documentation: https://www.ebi.ac.uk/intact/documentation/about
- Open Targets Platform Licence & Apache-2.0 MCP Source: https://platform-docs.opentargets.org/licence | https://github.com/opentargets/platform-mcp/blob/742f7ef452a2d4a2bfdace32e9fe689fc6c717c1/LICENSE
- BioMCP Documentation & MIT Source: https://biomcp.org | https://github.com/genomoncology/biomcp/blob/561d3fe06d9dff5485f13a82a4108371f6fdfe88/LICENSE
- Ontology Access Kit (`oaklib==0.7.5`, Apache-2.0): https://github.com/INCATools/ontology-access-kit
- SSSOM-Py (`sssom==0.4.23`, MIT): https://github.com/mapping-commons/sssom-py
