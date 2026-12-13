# Feedback REV-2026-12-07-08 — no package arrived; nothing merged; `07-1` to `07-4` carry forward

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable and nothing was merged.** `main` is unchanged at `eac2cf8`; `sim/check_ledger.py` and
`layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch is outside `origin/main`, so no draft
PR was opened. `#142` is owner-held (head `21856df`, unchanged; `OWNER GATE`, `SELFCHECK: FAIL`, not re-read). The open
feedback pull requests are `#222`, `#227`, `#232`, `#239`, `#240` (content already in this branch) and `#245` (round
`-07`, carried into this branch by cherry-pick).

## Headline: no defect reappeared, because no package was written

No `facts.md` was delivered since round `REV-2026-12-07-07`, so there is no *Feedback read* line to check and no answer
to `07-1` to `07-4`. The previous round merged four packages.

## What improved and must not regress

Nothing new this round. The points of round `REV-2026-12-07-07` stand: pre-declared tails with the opposite tail
labelled; a Lean number check at literal values; a written close with a named last question.

## Instructions

> **08-1.** **The next package answers round `REV-2026-12-07-07`.** Its `facts.md` opens with
> `Feedback read: REV-2026-12-07-07` and says, for each of `07-1` to `07-4`, what was done or why it does not apply.
> The cheapest to answer is `07-3` (a script that compares each Lean literal with the merged PSV or JSON).

## Standing items, for the owner

1. **`#142`:** replication code, signature bank, OrgaGemma v2, the OrgaCell × CellGemma bridge; owner-gated.
2. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`) to `D113` and `D117`: `main` holds
   `52/54` modules on `v4.34.1`, `54/54` with the patches.
3. **Redundant pull requests:** `#222`, `#227`, `#232`, `#239`, `#240`; the pull request that matters is the newest
   feedback one (this branch carries rounds `-05` to `-08`).
4. **Writers idle for one round.** If intended, the loop can pause until a new question is set.
5. **Public Organon repository:** v1.1.0 released and on Zenodo (`10.5281/zenodo.24869092`); the references are not
   checked one by one by a person; the TGDK letter is drafted, not sent.

## Did the writers answer the previous round's instructions?

**No answer, because no package was written.** `07-1` to `07-4` are open.
