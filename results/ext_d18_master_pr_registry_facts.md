Written 2026-12-02 by parallel orchestrator; not human-checked.
Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
- `<repo>/sim/ext_pr_check.py` (mechanical PR validator)
- `<repo>/sim/check_ledger.py` (ledger integrity check)
- Git commit trees of all 16 local & pushed `ext/*` branches (`ext/B4`, `ext/D3` through `ext/D17`) via `git diff --name-status main...<branch>` and `git show <branch>:<path>`

## Search record
- Re-audited all `16` pushed branches (`ext/B4`, `ext/D3`..`ext/D17`) directly from their git commit objects against `sim/ext_pr_check.check(blind=False)`: **`16/16` PASS (`0` failures, `FORM OK`)**.
- Computed exact SHA-256 digests of every added file across all `16` branches directly from `git show` byte streams.
- Checked `gh auth status` cleanly without inspecting credential stores: `gh` CLI is not authenticated on this host (`gh_cli_authenticated_on_container: false`), so the writer stored its PR specifications and compare URLs in the registry (the stored `gh pr create` commands were removed in the review, see Corrections).

## Opposite findings
- **GitHub PR UI creation blocked locally:** Because `gh` is unauthenticated on this Linux container, git branches and this registry are pushed to `origin`, (writer-reported; since then pull requests #27 to #37 were opened for most of the listed branches by the owner/main session).
- **Lean 4 compilation remains host-bound (`Tier [C]`):** Because `lean`/`lake` is not installed on this container, all 35 Lean 4 theorems in `ext/D17` are statically pre-checked (`5/5` + `5/5` planted faults) and explicitly never compiled; the 'Tier [C]' label is the writer's own, and any compile or tier change is owner-only.
- **Zero-outcome & non-clinical guardrails preserved:** None of the 16 registered branches opened NHANES outcome files or modified `main`; negative/pruned findings (`F4_AgeOnly`, `F2v2` vs `constrelax` S2 comparison (the '>10,800 deaths' figure was removed from D10), `F6_PooledConfounded`, `F7a_CrossSectionalOnly`, `VHL` AFDB hallucination, `pLI` 0/12 germline TSG paradox, `EZH2` non-essentiality, `k562`/`hepg2` missing MHC-I genes) are explicitly preserved alongside positive results.

## Exploratory
- This master registry consolidates Waves 1–5 (`16` scientific/engineering branches + `ext/D18` itself = `17` branches total on `origin`) into a single reproducible git-tracked index (`JSON` + `PSV` + `Markdown`) as an index only; merge decisions are the owner's.

## Corrections after review (2026-12-03)
Reviewed against origin/main `0e01a9d` by a second Claude session (not human-checked). Changes in the registry md, json, psv and this file:
1. Internal numbering. Registry rows `#1` to `#16` collided with real pull request numbers (for example #1 is a different, open pull request). Renamed to slot ids `S01` to `S16` in md, json (`slot`) and psv; the old `merge_order` key is gone. Slots are not pull request numbers.
2. Pull request state. The registry said pull requests for B4 and D3 to D14 did not exist. Re-retrieved with `env -u GITHUB_TOKEN gh pr list --state all` on 2026-12-03: S01 B4 = #27, S02 D3 = #28, S03 D4 = #32, S04 D5 = #33, S05 D6 = #29, S06 D7 = #34, S07 D8 = #30, S08 D9 = #35, S10 D11 = #36, S11 D12 = #37, S15 D16 = #31, all merged (merge commits in the table). S09 D10, S12 D13, S13 D14, S14 D15, S16 D17 have no pull request. New columns: current origin head (git rev-parse of origin/ext/*) and pr_status. Writer commits that differ from current heads (D4, D5, D7, D9, D11, D12) reflect later fix commits before merge.
3. Counts. 'Sixteen plus D18 equals 17 branches' kept as the scope of the registry but now says that origin also has ext/D19 to ext/D25 (7 branches) not covered. `total_registered_branches` stays 16, with a scope note.
4. Compare URLs. All 16 branch names were checked to exist on origin (git rev-parse origin/ext/<branch>). The URLs found in the md and psv were complete in the files I read (a display cut by me had made them look truncated); all were regenerated anyway in the form https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/<branch>.
5. Commands and owner-only steps. The 18 embedded `gh pr create` commands (md section 2 and the json `gh_pr_create_cmd` fields) and the review and merge runbook (section 4, including registering PREREG-F1-NICHE and PREREG-U1AB-CLOCK, a Colab pilot, Lean compile and tier promotion) were removed. Section 2 is now owner-only plan text with no runnable publish command. The path `/home/kalxav/...` was a wrong host path and is gone.
6. Wording. 'proving/proves', 'verified', 'Frozen SHA-256 pre-registration specs', '5 pruned dead ends', 'Tier [C] pending host LEAN_ENV_B' in summaries became neutral writer-reported wording; D17 is described as DRAFT proposals and its 35 Lean theorems as never compiled. The `ext_pr_check` and ledger marks (`FORM OK` for 16 of 16, `ACCEPTED`) are now labelled writer-reported and were not re-run here. File SHA-256 values and `commit_full` in the json are writer-reported and unchanged.
Not fixed: the key findings text remains a writer summary of other branches and was not re-verified.
- Second pass (2026-12-03, after independent re-check): rows S09, S12, S13, S14, S16 now point to draft PRs #38 to #42 (D18 itself is PR #43, D19 to D25 are PRs #44 to #50); text repeating content that D10 and D15 removed (the '>10,800 deaths' extrapolation and the logistic-regression result) is replaced; 'rejects F6_Pooled' reworded as writer-reported gate results; the host path under a user directory is replaced by '<repo>'. Branch heads move with every correction, so any head listed here is only a snapshot.
