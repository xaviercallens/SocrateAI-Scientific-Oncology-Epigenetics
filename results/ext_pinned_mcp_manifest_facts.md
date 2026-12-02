Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Owner-Review Pinned Biomedical & Ontology MCP Configuration

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no regimen specification, no personal risk figure, no instruction to a person. This Draft PR is an **Owner-Review integration package** under `program/PARALLEL-SESSION-PROTOCOL.md` §5 fulfilling the main-session split request on PR #1 (NOT a 2-hourly data-only auto-merge package).

## Rule commit seen: a50974b09f5a477c90a0a54958c601b700950743

## Files opened

This is an Owner-Review tooling/configuration PR (`blind: no`, not a blind Track A/B data package). Repository files opened in order at `origin/main` commit `a50974b09f5a477c90a0a54958c601b700950743`:

1. `program/PARALLEL-SESSION-PROTOCOL.md` (governing protocol, especially §2 and §5 owner-decision gate)
2. `sim/ext_pr_check.py` (mechanical form/provenance rules for `results/ext_*_facts.md`)
3. `sim/check_ledger.py` (claim ledger gate)
4. `.claude/skills/parallel-data-audit/SKILL.md` (and header lines of `p0-preflight`, `registered-test`, `resume-lost-session` under `.claude/skills/`)
5. `layers/POLICY.md` and `layers/core/extra_lint.py` (policy and advice-lint compliance reference)
6. `results/ext_c2_unit_designs_facts.md` (house hand-back formatting reference)
7. PR #1 review thread and prior `ext/p4-ontology-mcp-skills` commits (read-only via `gh pr view 1` and `git show` to fulfill the exact split request)

Zero existing repository files were modified. Zero files under `program/`, `layers/`, `lean/`, `protocol/`, `LL.md`, `sim/check_ledger.py`, or NHANES data (`/mnt/data/...`) were touched or tabulated.

## Files added

1. `.agents/plugins/socrateai-biomed-mcp/plugin.json` — Plugin manifest (`version: 1.0.0`) with Apache-2.0 / MIT upstream source metadata and owner-review scope.
2. `.agents/plugins/socrateai-biomed-mcp/mcp_config.json` — Default active Tier 1 config containing ONLY the 3 official institutional Streamable-HTTP MCP URLs (zero local executables).
3. `.agents/plugins/socrateai-biomed-mcp/mcp_config_with_biomcp.json` — Opt-in Tier 1 + Tier 2 config adding pinned `uvx --from biomcp-cli==0.9.3 biomcp run`.
4. `.agents/plugins/socrateai-biomed-mcp/CHECKSUMS.sha256` — Live-verified GNU-format SHA-256 checksums, byte sizes, upload timestamps, and PyPI file URLs for `biomcp-cli==0.9.3` (all 5 platform wheels), `biomcp-python==0.7.3` (wheel + sdist), `oaklib==0.7.5` (wheel + sdist), and `sssom==0.4.23` (wheel + sdist).
5. `.agents/plugins/socrateai-biomed-mcp/rules/AGENTS.md` — Binding SocrateAI provenance, zero-fabrication CURIE, NHANES P0 barrier, and non-bypass policy rules for MCP sessions.
6. `.agents/plugins/socrateai-biomed-mcp/README.md` — Owner-review guide documenting Tier 1 vs Tier 2, live tool counts, verification commands, and live-checked Terms-of-Use links.
7. `.agents/skills.json` — Clean Antigravity manifest indexing `.claude/skills` (including `.claude/skills/parallel-data-audit/SKILL.md`) and documenting optional pending skills.
8. `results/ext_pinned_mcp_manifest_facts.md` — This hand-back provenance, live-verification, search, and risk-audit record.

## Provenance table (all values freshly verified live on 2026-11-30T08:20Z)

| Source ID | Where | Value / Digest Verified | Access Route | Status |
|---|---|---|---|---|
| `embl-ebi-ols4` | `https://www.ebi.ac.uk/ols4/api/mcp` (`initialize` + `tools/list` + `searchClasses`) | HTTP 200; MCP `2025-03-26`; `serverInfo`: `mcp-server` `1.0.0`; **12 tools**; smoke test `searchClasses("clonal hematopoiesis")` returned `mesh:D000082182` | Streamable-HTTP JSON-RPC 2.0 (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `opentargets-platform` | `https://mcp.platform.opentargets.org/mcp` (`initialize` + `tools/list` + `search_entities`) | HTTP 200 (SSE stream); MCP `2025-03-26`; `serverInfo`: `Open Targets Platform version 2026.7.1`; **5 tools**; smoke test `search_entities(["TP53"])` returned `ENSG00000141510` | Streamable-HTTP JSON-RPC 2.0 (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `embl-ebi-intact` | `https://www.ebi.ac.uk/intact/mcp` (`initialize` + `Mcp-Session-Id` + `tools/list` + `ping`) | HTTP 200 (SSE stream with session header); MCP `2025-03-26`; `serverInfo`: `intact-disprot-mcp` `0.1.0`; **25 tools**; smoke test `ping()` returned `ok: true` | Streamable-HTTP JSON-RPC 2.0 (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `opentargets/platform-mcp` | GitHub API `repos/opentargets/platform-mcp/commits/742f7ef452a2d4a2bfdace32e9fe689fc6c717c1` | HTTP 200; license `Apache-2.0`; commit `742f7ef452a2d4a2bfdace32e9fe689fc6c717c1` (`2026-06-15T11:29:45Z`, current `main` HEAD) | GitHub REST API v3 (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `genomoncology/biomcp` | GitHub API `repos/genomoncology/biomcp/commits/561d3fe06d9dff5485f13a82a4108371f6fdfe88` & tag `v0.9.3` | HTTP 200; license `MIT`; `main` HEAD `561d3fe06d9dff5485f13a82a4108371f6fdfe88` (`2026-11-05T16:23:00Z`); release tag `v0.9.3` points to `5641de7d7b79b53872f8599dbb4dba22e611dcaf` (`2026-10-18T18:24:51Z`) | GitHub REST API v3 (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `EBISPOT/ols4` | GitHub API `repos/EBISPOT/ols4` | HTTP 200; license `Apache-2.0`; `main` HEAD `6f2455d9d979e4f6058df602806ad68177f8d699` (`2026-11-29T21:57:02Z`) | GitHub REST API v3 (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `biomcp-cli==0.9.3` (Linux x86_64 wheel) | `https://pypi.org/pypi/biomcp-cli/0.9.3/json` | `biomcp_cli-0.9.3-py3-none-manylinux_2_28_x86_64.whl` (17,553,402 bytes; latest=`0.9.3`; MIT); SHA-256 `7432e77b0f224a03048aaaa2e3105cc7f73391f5521137bcd731a470f73c5b9a` | PyPI JSON API (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `biomcp-cli==0.9.3` (4 other platform wheels) | `https://pypi.org/pypi/biomcp-cli/0.9.3/json` | Linux aarch64 `180bf35ac8e325839be397b13be647d9accb92e64e547518036936a141b4f11c`; macOS arm64 `0627961e2b6447c911720de4f737483821b7d21c6f7dfb68e5546c9940a10fa0`; macOS x86_64 `77a152f7cf1b7e6e81f8f0ef85c4141668cf99159659065447ec75daf9403eeb`; Win amd64 `cf4fb9e50c5a70a002bf0495268129caba229947b0bb8aa9061a680e01afdad3` | PyPI JSON API (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `biomcp-python==0.7.3` | `https://pypi.org/pypi/biomcp-python/0.7.3/json` | Wheel `biomcp_python-0.7.3-py3-none-any.whl` (295,196 bytes; SHA-256 `80dfae9eb9c47cee35801cd334df57b05225bb023343183f6035f3303c7a960b`); sdist `biomcp_python-0.7.3.tar.gz` (246,218 bytes; SHA-256 `ab3550e09ef10b53f7218a53116b2fb32ccddab413eb203a3b3b82f9253f1638`); latest=`0.7.3` | PyPI JSON API (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `oaklib==0.7.5` | `https://pypi.org/pypi/oaklib/0.7.5/json` & `INCATools/ontology-access-kit` | Wheel `oaklib-0.7.5-py3-none-any.whl` (739,527 bytes; SHA-256 `69ba75efb2f7840662a615b4673764841aacbb7729357816e4064f2de18b31b2`); sdist `oaklib-0.7.5.tar.gz` (31,719,114 bytes; SHA-256 `9f35702786da29ca4bc8189a10d38c3a5ae50cf07527cb9ac6377e3c71c918f1`); Apache-2.0; latest=`0.7.5` | PyPI JSON API & GitHub REST API (`2026-11-30T08:20Z`) | `[V]` from_figure=no |
| `sssom==0.4.23` | `https://pypi.org/pypi/sssom/0.4.23/json` & `mapping-commons/sssom-py` | Wheel `sssom-0.4.23-py3-none-any.whl` (244,078 bytes; SHA-256 `399838cf9941c0acde025ec29ba2b3b9626dce7e658219f0f852462ab8701c0b`); sdist `sssom-0.4.23.tar.gz` (230,899 bytes; SHA-256 `3b547da07e9e9721554090cd4304cdc564eac3e7ebf6da86b5dcee010266b5e2`); MIT; latest=`0.4.23` | PyPI JSON API & GitHub REST API (`2026-11-30T08:20Z`) | `[V]` from_figure=no |

## Search record

All live verification probes were run on `2026-11-30T08:20Z` using Python 3 stdlib `urllib.request` with explicit user-agent identification and polite single-request probing (no scraping, no authentication bypass):

1. **Streamable-HTTP MCP probes (`initialize` -> `notifications/initialized` -> `tools/list` -> 1 read-only `tools/call` smoke test):**
   - `https://www.ebi.ac.uk/ols4/api/mcp`: HTTP 200 (`application/json`), stateless (no `Mcp-Session-Id`), 12 tools; `searchClasses` returned valid JSON.
   - `https://mcp.platform.opentargets.org/mcp`: HTTP 200 (`text/event-stream`), 5 tools; initial smoke test with singular key `query_string` returned Pydantic validation error identifying required plural key `query_strings`, after which `search_entities({"query_strings": ["TP53"]})` succeeded with HTTP 200 and structured target/disease/study output.
   - `https://www.ebi.ac.uk/intact/mcp`: HTTP 200 (`text/event-stream`), requires `Mcp-Session-Id` header issued during `initialize`, 25 tools; `ping()` returned `{"ok": true, "server": "intact-disprot-mcp", "version": "0.1.0", ...}`.
2. **PyPI JSON API lookups (`https://pypi.org/pypi/<pkg>/<ver>/json` and `/pypi/<pkg>/json`):**
   - `biomcp-cli==0.9.3` (HTTP 200; latest=`0.9.3`; 5 platform wheels, 0 sdists).
   - `biomcp-python==0.7.3` (HTTP 200; latest=`0.7.3`; 1 pure-Python wheel + 1 sdist).
   - `oaklib==0.7.5` (HTTP 200; latest=`0.7.5`; 1 wheel + 1 sdist).
   - `sssom==0.4.23` (HTTP 200; latest=`0.4.23`; 1 wheel + 1 sdist).
   - Unrelated PyPI package collision check: `https://pypi.org/pypi/biomcp/json` returned HTTP 200 for `biomcp==0.0.1` (`"MCP servers for bioinformatics"`, author `Huajian Mao`, unrelated to `genomoncology/biomcp`).
3. **GitHub REST API commit, tag, and license checks:**
   - `opentargets/platform-mcp` commit `742f7ef452a2d4a2bfdace32e9fe689fc6c717c1` (HTTP 200, `Apache-2.0`).
   - `genomoncology/biomcp` commit `561d3fe06d9dff5485f13a82a4108371f6fdfe88` and tag `v0.9.3` -> `5641de7d7b79b53872f8599dbb4dba22e611dcaf` (HTTP 200, `MIT`).
   - `EBISPOT/ols4` (`Apache-2.0`), `INCATools/ontology-access-kit` (`Apache-2.0`), `mapping-commons/sssom-py` (`MIT`) — all HTTP 200.
4. **Terms-of-Use and documentation URL checks (including 1 dead link caught and excluded):**
   - HTTP 200: `https://www.ebi.ac.uk/about/terms-of-use/`, `https://www.ebi.ac.uk/ols4/`, `https://www.ebi.ac.uk/intact/documentation/about`, `https://platform-docs.opentargets.org/licence`, `https://biomcp.org`, and both pinned GitHub `LICENSE` blob URLs.
   - HTTP 404 (failed / excluded from docs): `https://platform-docs.opentargets.org/data-access/mcp-server` returned 404 and was NOT linked in plugin documentation.
5. **`BLOCKED_ACCESS` entries:** None; all institutional APIs, GitHub repositories, and PyPI endpoints were publicly accessible without login or anti-bot gates.

## Opposite findings

Counter-arguments, failure modes, and supply-chain risks examined with equal weight for owner review:

1. **Upstream mutability of hosted Tier 1 Streamable-HTTP endpoints:** Although Tier 1 avoids executing any local third-party binary, remote servers (`embl-ebi-ols4`, `opentargets-platform` `2026.7.1`, `embl-ebi-intact` `0.1.0`) are operated externally and can update underlying database releases, schemas, or tool sets without changing any git commit in this repository. In particular, `embl-ebi-intact` reports early version `0.1.0` and requires stateful `Mcp-Session-Id` negotiation. Therefore, live MCP queries cannot substitute for timestamped retrieval logs (`results/ext_*`) or offline deterministic validation (`oaklib==0.7.5`, `sssom==0.4.23`).
2. **Network dependence and availability limits:** Tier 1 endpoints require internet connectivity and respect institutional fair-use rate limits; air-gapped or CI-offline validation runs must rely on local PSV/JSON artifacts and offline Python tooling rather than live MCP calls.
3. **Compiled binary wheels without sdist in `biomcp-cli==0.9.3`:** PyPI `biomcp-cli==0.9.3` distributes five ~16–18 MB compiled platform wheels with **zero PyPI source tarball (`sdist`)**, preventing direct source inspection from the PyPI artifact alone. Furthermore, PyPI release `v0.9.3` was built from commit `5641de7d7b79b53872f8599dbb4dba22e611dcaf` (2026-10-18), whereas `genomoncology/biomcp` `main` HEAD is `561d3fe06d9dff5485f13a82a4108371f6fdfe88` (2026-11-05, later repository housekeeping). By contrast, legacy `biomcp-python==0.7.3` ships both a pure-Python wheel and an `sdist` (though its PyPI metadata leaves `license` unset while the GitHub repository declares `MIT`). This justifies keeping BioMCP strictly **Tier 2 opt-in** (`mcp_config_with_biomcp.json`) rather than enabled by default.
4. **PyPI package-name collision hazard (`biomcp` vs `biomcp-cli`):** Live PyPI verification confirmed that bare `biomcp` (`0.0.1`) is an unrelated third-party package (`author: Huajian Mao`). An unpinned or mistyped `uvx biomcp` invocation risks executing unintended third-party code. Pinning `--from biomcp-cli==0.9.3` and documenting the warning mitigates this hazard.
5. **Intentional non-applicability of data-only auto-merge gate (`sim/ext_pr_check.py`):** Because this PR adds `.agents/*` configuration files outside `results/ext_*` and `program/parallel/*`, `sim/ext_pr_check.py` intentionally marks `.agents/*` as outside data-only parallel scope. That confirms this PR must remain an **Owner-Review Draft PR (§5)** rather than entering the 2-hourly automated data merge stream.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):

- **Coordination with PR #1 (`ext/p4-ontology-mcp-skills`):** Once PR #1 merges `.claude/skills/ontology-grounding/SKILL.md` and `sim/ext_ontology_provenance_check.py`, `.agents/skills.json` will automatically expose `ontology-grounding` alongside `parallel-data-audit` without further edits.
- **Open questions for the owner:**
  1. Confirm whether Tier 1 (`mcp_config.json` with `embl-ebi-ols4`, `opentargets-platform`, `embl-ebi-intact`) should remain active by default upon merge, or whether `"disabled": true` should be added to `plugin.json` so each workstation opts in via `~/.gemini/config/config.json`.
  2. Decide whether Tier 2 (`mcp_config_with_biomcp.json`) should stay as a documented opt-in template or be removed if the repository prefers zero local third-party binaries in any config file.
  3. Confirm whether `.agents/skills.json` should keep its informational `indexed_skills` / `optional_skills` inventory keys or be trimmed strictly to `{"entries": [{"path": ".claude/skills"}]}`.
