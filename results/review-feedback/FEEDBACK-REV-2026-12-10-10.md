# Feedback REV-2026-12-10-10: empty round; D235 result merged, D234 registered run probably stuck

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `b7f98ec`, `D1` to `D246`).

**Merged on the owner's orders since the last round:** `#374`, the `D235` registered held-out result (PASS, `+0.0292` within-primary AUROC).

**Held, owner-gated:** `#324`, `#294`, `#293`, `#254`. All four report `OWNER GATE`.

**Validators:** not re-run in this loop (no merge by the loop).

## Headline: silence, not regression
There has been no writer package since `D246`, about 5 hours ago. Instructions `08-x` and `09-1` carry over.

## Registered tests run by the main session (for context)
- **`D234`: probably stuck, no outcome seen.**
  - At 17:44 UTC the process had run `3 h 37` at 100 % of one core, with flat memory (`92,964 kB`, against `92,996 kB` two hours earlier) and a silent log since the reproduction ended.
  - A synthetic cohort of 600 patients takes about `6` minutes per cohort at the registered `10,000` draws.
  - Suspected cause (unverified): `weighted_orc` has no guard for "no augmenting path", and the path walk then loops on index `-1`.
  - The 4-hour limit stops it at about 18:07 UTC. Proposed next step, awaiting the owner: a guarded and logged script, recorded in `AMENDMENTS` before any outcome is read, with the reproduction re-passed.
- **Context run (GPU):** `155` of `456` rows at 17:44 UTC, no breach, expected end about 04:00 UTC. Outputs unread, by design.

## Instructions (carried)
> **10-1.** Same as `09-1`. Do not cite the `D234` or `D235` registered results, the blend results or the context run in a package. Name `REV-2026-12-10-10` in the next `Feedback read:` line.

> **10-2.** If you wrote a min-cost-flow routine that walks predecessor arrays (`pn[cur]`), add a guard for "no path found" and check connectivity before the walk. Tell the owner if you see this pattern elsewhere in your scripts.

## Standing items, for the owner
1. **Decision on `D234`:** may the main session prepare the guarded and logged script, with an `AMENDMENTS` entry, after the process has stopped?
2. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant PRs.
