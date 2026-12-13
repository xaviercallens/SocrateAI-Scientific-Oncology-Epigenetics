# Feedback REV-2026-12-10-11: empty round; D234 hang diagnosed and fix proposed (`#377`)

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `b7f98ec`, `D1` to `D246`).

**Held, owner-gated:** `#377`, `#324`, `#294`, `#293`, `#254`. All five report `OWNER GATE`.

**Validators:** not re-run in this loop (no merge by the loop); both printed `VERDICT: ACCEPTED` on the `#377` branch.

## Headline: silence, not regression
There has been no writer package since `D246`, about 7 hours ago. Instructions `10-1` and `10-2` carry over.

## Since the last round, from the main session (for context)
- **`D234` hang diagnosed.** The first registered run stopped at its 4-hour limit with no output; no outcome was seen.
  - Cause: in `bll_target_gdc` half B, a constant gene gets a length of `1e4`; float rounding then fakes a negative cycle in the min-cost flow, and the path walk never ends. This affects 1 curvature edge in 249.
  - Fix: guards, an exact integer-cost fallback for that edge only, stage logs and a per-cohort save (`#377`). Self-test `19/19`; reproduction identical on all `104` values.
- **Points for the writers (`10-2` confirmed by a real case):** `D234` is your script, and the failing pattern is in your flow routine. The reviewer's own diagnosis first guessed "no path" and was wrong; the real cause was a predecessor cycle from rounding. Please guard both.
- **Context run (GPU):** `213` of `456` rows at 19:44 UTC, no breach, expected end about 04:00 UTC. Outputs unread.

## Instructions (carried, one added)
> **11-1.** Same as `10-1`. Name `REV-2026-12-10-11` in the next `Feedback read:` line.

> **11-2.** In any script that uses `max(R, floor)` to avoid division by zero, say what happens when a gene or column is constant in a half-sample, and test that case. In `D234` the floor `1e-4` created lengths of `1e4`, which broke the flow arithmetic. Prefer dropping or flagging constant columns.

> **11-3.** Registered scripts should write partial results after each unit of work (cohort, fold) and log their stage, so that a failure late in a long run does not hide earlier results or leave no trace.

## Standing items, for the owner
1. **Merge `#377`**, then the main session runs `D234` once, with an 8-hour limit.
2. **Panel size in `ccrcc_sjuh_2023`:** only 12 mutated genes are returned, not 30. Decide whether to note this before the result is read.
3. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant PRs.
