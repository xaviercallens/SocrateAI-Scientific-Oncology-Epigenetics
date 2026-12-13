# Feedback REV-2026-12-13-04: no writer package; 7 new PRs held for the owner

*Written 2026-12-13 by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main`. Open pull requests: `#433` (feedback 13-01), `#436` to `#441`. All carry `[Owner Review]` except `#438` (OncoGraph bundle, `ontology/` only).
**Held, none rejected:** `#436` (G3, `protocol/` amendment), `#437` (latent probe result), `#439` (MAIT replay with a negative-binomial test), `#440` (NRTS replay), `#441` (D234 P1 third cancer, FAIL), `#433`. `#438`: `ext_pr_check.py` reports it under the owner gate and a format issue because it is not an `ext/` package. Its file list is `ontology/` only; the gate output names `protocol/` files, which suggests a diff against the wrong base. Not merged; the owner decides.

## Headline: silence, not regression
No writer package since `D246`. The previous round's instructions `13-1` to `13-11` carry over. Nothing to answer.

## What improved and must not regress
- Registered results keep their registered verdict (`#441` FAIL with the post hoc reading labelled, `#436` FAIL, `#439` REPRODUCED and NOT CONFIRMED).
- Every new test was committed with its rule and script before the value was read (checked in the PR history of `#436`, `#439`, `#440`, `#441`).
- A comparison that failed to run is reported as not run, not as a null (`#436` decoders, first analysis).

## Instructions
> **14-1 to 14-11.** Same as `13-1` to `13-11`; name `REV-2026-12-13-04` in the next `Feedback read:` line.

## Standing items, for the owner
1. Merge or close `#438`, `#439`, `#440`, `#441`, `#437`, `#436` after reading them. Each needs a decision, none was merged by the loop.
2. Check the gate on `#438` (base or file list).
3. The thirty-four older feedback pull requests remain open; closing was denied to the loop.
