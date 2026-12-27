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

## 5b. Improve from the failures (self-improvement step, every round)

The aim is that the approach is a little better after each round, measured, never assumed. A round with no failure
says so in one line and changes nothing.

1. **Harvest.** List every failure the round touched: gate or self-check blockers (by kind), verdicts that came out
   REFUTED / NOT CONFIRMED / INCONCLUSIVE / FAIL, defects a writer disclosed (unreachable threshold, mis-calibrated
   control, coding error in a script, a result file with a private string), defects that came back after being
   written down, and failures of the loop itself (a merge race, a short sha, a missing `env -u GITHUB_TOKEN`, an idle round).
2. **Sort method from science.** A claim that fails honestly under a rule written before the run is a *result*, not a
   defect: it improves nothing and is never "fixed". Only **method failures** (the rule, the control, the threshold,
   the script, the review, the loop) drive a change. Never change a verdict, and never loosen a registered rule
   after seeing a result; tightening a future rule is allowed, loosening needs the owner.
3. **Prefer a check to a sentence.** For each method failure ask which mechanical check would have caught it
   (a line in `sim/writer_selfcheck.py` or `sim/ext_pr_check.py`, a required assertion in `--selftest`, a field in the
   pre-registration template). Write the check as a proposal; write an instruction `<nn>-k` only when no check is possible.
4. **Evidence bar.** Change the standing text only for a failure seen at least twice, or one that cost a run. A
   single odd event becomes a *watch* item with a `check-by` round, and is dropped if it does not return. At most
   three changes per round, so the loop does not churn.
5. **Record.** One row per change in `program/IMPROVEMENT-LEDGER.psv`:
   `id|round|failure class|evidence (PR or file)|change|kind (LL/check/instruction/skill)|status|check-by|outcome`.
   Status is `proposed` (in the owner-review feedback PR), `adopted` (merged), `watch`, `ineffective` or `reverted`.
   A new class of failure also gets a numbered entry in `LL.md` (taxonomy in the `lessons-learned-curator` skill).
6. **Score the earlier changes.** At the start of 5b, for every row whose `check-by` round has come: did the failure
   class recur in this round's packages? Mark `held` (no recurrence), `ineffective` (it recurred: rewrite the change
   or replace the sentence by a check), or `reverted` (it caused a worse failure). Report the count in the feedback file.
7. **Where changes go.** Text changes (feedback file, ledger, `LL.md`, instructions) ship in the round's
   `[Owner Review]` feedback PR. A change to an executable (`sim/*.py`) goes in a separate PR that the loop never merges.
   The loop does not edit its own gate to make a PR pass.

*Idle rounds (owner to confirm).* When no package and no new commit on any open branch appeared since the previous
round, harvesting finds nothing and the round only adds a feedback pull request (rounds 10-11 of 2026-12-13 and 01-03
of 2026-12-14 did). Until the owner decides otherwise the owner's prompt rule applies (one feedback PR per round); the
feedback file then states "idle round, no failure, no change" and the report recommends stopping the loop.

## 6. Report

Merged / rejected with gate reasons / held; the feedback PR number; whether writers answered the last round;
decisions for the owner; the improvements proposed and the earlier ones scored (step 5b). Update the "Parallel loop state" line of `MEMORY.md`.
