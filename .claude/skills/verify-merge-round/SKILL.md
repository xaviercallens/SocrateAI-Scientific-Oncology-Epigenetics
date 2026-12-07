---
name: verify-merge-round
description: >-
  Run one round of the parallel verify-and-merge loop on the ext/D-series: list open pull
  requests and unmerged ext branches, gate each package, recompute its values at source,
  append "Corrections after review", merge the passing ones, then write the round's feedback
  file, registry row and owner-gated feedback pull request. Use when the owner sends the
  "2-hour parallel-session verify-and-merge loop" prompt, or asks to merge, review or
  feed back on ext/ packages.
---

# One verify-and-merge round

Use `env -u GITHUB_TOKEN` for every `git` and `gh` command. Never print a token. Work in
`/mnt/data/xdev-cache/tmp/claude-1000/` worktrees and `$CLAUDE_JOB_DIR/tmp` for scratch;
never `rm -rf`, never `pkill`. Everything is written by a language model: say so in each file.

## 0. Round id

`REV-<today>-<nn>`: the next free `nn` for today in `program/REVIEW-ROUNDS.psv`, **also counting rounds
that live only in open feedback pull requests** (look at `gh pr list` and `origin/feedback/*`).

## 1. List

`git fetch --prune`; `gh pr list --state open`; every `origin/ext/*` not an ancestor of `origin/main`
gets a draft PR (title `D<n>: <slug>`, body with the round id). Note the head of `#142` and say if it moved.

## 2. Gate

For each PR: `python3 sim/ext_pr_check.py N` and `python3 -P sim/writer_selfcheck.py --branch origin/<branch>`.
Success is the line `FORM OK, READY FOR VALUE SPOT-CHECK` **and** no `OWNER GATE` (LL-14: they are on different
lines). `[Owner Review]` titles, anything under `program/ layers/ lean/ protocol/`, executables, MCP or hooks:
held, never merged. Save the three package files with `git show origin/<branch>:<path>` into scratch.

## 3. Read before you trust

- **Feedback read.** The first lines of `facts.md` must contain `Feedback read: REV-...` naming the last round,
  and say what was done for each numbered instruction. Silence, or a defect that returns after being written
  down, is the headline of the round.
- **Code.** Read any script in the package before running it: list `subprocess`, network, `write_text`, `rmtree`.
  Run it with `python3 -I`, output into scratch.
- **Values, at least three per data package, at source.** Live cBioPortal (`/api`, `User-Agent: Python-urllib/3.11`),
  GEO SOFT (`acc.cgi?targ=self&form=text&view=brief`), NCBI efetch for PMC full text (Europe PMC returned 500).
  Recompute the pooled contrasts, Wilcoxon `p`, null mean/SD/max and rank from the PSV rows. Use the AutoevolveAI
  venv python for scipy.
- **MDE / power.** Bracket `delta` in non-centrality 0.5-5.5 (LL-15).
- **Lean packages.** Rebuild with the package's reconstruction script, compile in dependency order with
  `-o` `.olean` output (isolated compiles fail: modules import each other), toolchain `v4.34.1`, then
  `#print axioms Namespace.theorem` for the new and patched modules: expect `propext`, `Classical.choice`,
  `Quot.sound`, no `sorryAx`. A script that only renames from an already-reviewed one: normalise the numbers and diff.
- Say what was **not** re-run (ridge fits from raw matrices, downloads of supplementary tables).

## 4. Corrections and merge

Append `## Corrections after review` to each `facts.md` in a detached worktree on the ext branch: what was checked
and correct, what differs, the honest reading (nulls as nulls; reused cohorts as recoveries; random-gene null
first, LL-16), what was not re-run. Commit, push to the same ext branch, `gh pr ready`, re-run the gate,
`gh pr merge N --merge --match-head-commit <head>`, fast-forward local `main`, then **after each merge**
`python3 sim/check_ledger.py` and `python3 layers/core/validate.py` must both print `VERDICT: ACCEPTED`.

## 5. Feedback

`results/review-feedback/FEEDBACK-<id>.md`: headline; what improved and must not regress; instructions keyed
`<nn>-1`...; standing items for the owner (decisions, `#142`); "did the writers answer the previous round".
Row in `program/REVIEW-ROUNDS.psv`: `id|date|packages|PRs|merged|held|main-hash-at-start|feedback-path`.
Branch `feedback/<id>` from `origin/main`, **cherry-pick earlier open feedback rounds first** (LL-13), one PR
`[Owner Review] Feedback <id>`, not merged unless the owner orders it.

## 6. Report

Merged / rejected with gate reasons / held; the feedback PR number; whether writers answered the last round;
decisions for the owner. Update the "Parallel loop state" line of `MEMORY.md`.
