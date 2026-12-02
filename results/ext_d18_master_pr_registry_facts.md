Written 2026-12-02 by parallel orchestrator; not human-checked.
Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
- `/home/kalxav/SocrateAI-Scientific-Oncology-Epigenetics/sim/ext_pr_check.py` (mechanical PR validator)
- `/home/kalxav/SocrateAI-Scientific-Oncology-Epigenetics/sim/check_ledger.py` (ledger integrity check)
- Git commit trees of all 16 local & pushed `ext/*` branches (`ext/B4`, `ext/D3` through `ext/D17`) via `git diff --name-status main...<branch>` and `git show <branch>:<path>`

## Search record
- Re-audited all `16` pushed branches (`ext/B4`, `ext/D3`..`ext/D17`) directly from their git commit objects against `sim/ext_pr_check.check(blind=False)`: **`16/16` PASS (`0` failures, `FORM OK`)**.
- Computed exact SHA-256 digests of every added file across all `16` branches directly from `git show` byte streams.
- Checked `gh auth status` cleanly without inspecting credential stores: `gh` CLI is not authenticated on this host (`gh_cli_authenticated_on_container: false`), so all PR specifications, compare URLs, and `gh pr create` commands are persisted in git on `origin/ext/D18-master-pr-registry-and-results-catalog`.

## Opposite findings
- **GitHub PR UI creation blocked locally:** Because `gh` is unauthenticated on this Linux container, git branches and this registry are pushed to `origin`, while opening GitHub Pull Request web objects requires running the stored `gh pr create` commands after `gh auth login` (or clicking the 17 compare URLs).
- **Lean 4 compilation remains host-bound (`Tier [C]`):** Because `lean`/`lake` is not installed on this container, all 35 Lean 4 theorems in `ext/D17` are statically pre-checked (`5/5` + `5/5` planted faults) and explicitly held at `Tier [C]` pending `sim/lean_gate_file.py` execution on the `LEAN_ENV_B` host.
- **Zero-outcome & non-clinical guardrails preserved:** None of the 16 registered branches opened NHANES outcome files or modified `main`; negative/pruned findings (`F4_AgeOnly`, `F2v2` vs `constrelax` >10,800-death floor, `F6_PooledConfounded`, `F7a_CrossSectionalOnly`, `VHL` AFDB hallucination, `pLI` 0/12 germline TSG paradox, `EZH2` non-essentiality, `k562`/`hepg2` missing MHC-I genes) are explicitly preserved alongside positive results.

## Exploratory
- This master registry consolidates Waves 1–5 (`16` scientific/engineering branches + `ext/D18` itself = `17` branches total on `origin`) into a single reproducible git-tracked index (`JSON` + `PSV` + `Markdown`) to streamline Claude Code main-session spot-checking and sequential merging.
