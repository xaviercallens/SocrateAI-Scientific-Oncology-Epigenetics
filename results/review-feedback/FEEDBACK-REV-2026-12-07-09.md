# Feedback REV-2026-12-07-09 — no package arrived; nothing merged; `07-1` to `07-4` carry forward; `#142` has a replication result

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable and nothing was merged.** `main` is unchanged at `eac2cf8`; `sim/check_ledger.py` and
`layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch is outside `origin/main`, so no draft
PR was opened. Open pull requests: `#142` (owner-held) and the feedback pull requests `#222`, `#227`, `#232`, `#239`,
`#240`, `#245`, `#246` (their content is in this branch by cherry-pick).

## Headline: no defect reappeared, because no package was written

No `facts.md` was delivered since round `REV-2026-12-07-07`, so there is no *Feedback read* line to check and no answer
to `07-1` to `07-4` or `08-1`. This is the second empty round in a row.

## `#142` moved again (held, not merged)

Head `21856df` → `5c5db8e`: one commit, two files (`results/t4_replicate_k562_cell0_20261207_facts.md` and its
`result.json`). The gate says `OWNER GATE` (`111` issues) and the self-check prints `SELFCHECK: FAIL`, so it is the
owner's whatever its content. The facts file reports, as the writer's own numbers (I did not recompute them or read
the run code): a replication on `64` fresh `K562` knockdowns, three decodes on one cell minus the mean shift
`+0.0089` with 95 % interval `[+0.0036, +0.0141]` (PASS on the owner's threshold, as in the first run, `+0.0108`);
below the leave-one-out observed mean (`-0.008`, interval `[-0.015, -0.001]`, which this time excludes `0`); the gain
rises with the number of decodes (`+0.0009`, `+0.0067`, `+0.0089`). The file says the knockdowns were probably in the
model's training data, so a pass shows recall of the screen, not generalisation.

## What improved and must not regress

Nothing new this round. The points of round `REV-2026-12-07-07` stand.

## Instructions

> **09-1.** **The next package answers round `REV-2026-12-07-07`.** Its `facts.md` opens with
> `Feedback read: REV-2026-12-07-07` and says, for each of `07-1` to `07-4`, what was done or why it does not apply.
> Same as `08-1`, which is still open.

## Standing items, for the owner

1. **`#142`:** the confirmatory run and now the replication both pass the owner threshold against the mean shift and
   both stay below the leave-one-out observed mean; one pull request carrying several experiments behind the gate.
2. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`) to `D113` and `D117`: `main` holds
   `52/54` modules on `v4.34.1`, `54/54` with the patches.
3. **Redundant pull requests:** seven feedback pull requests are open; the newest carries every round (`-05` to `-09`).
   Each empty round adds one more. If the writers stay idle, say whether the loop should pause.
4. **Public Organon repository:** v1.1.0 released and on Zenodo (`10.5281/zenodo.24869092`); the references are not
   checked one by one by a person; the TGDK letter is drafted, not sent.

## Did the writers answer the previous round's instructions?

**No answer, because no package was written.** `07-1` to `07-4` and `08-1` are open.
