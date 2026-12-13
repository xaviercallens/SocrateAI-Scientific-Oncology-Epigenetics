# Feedback REV-2026-12-10-09: empty round; D235 held-out test passed, D234 still running

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `f915ac1`, `D1` to `D246`).

**Merged on the owner's orders since the last round:** `#368` (D234/D235 run scripts), `#373` (their sha256), `#370` (K562 blend result), `#371` (blend rule for Jurkat).

**Held, owner-gated:** `#374`, `#324`, `#294`, `#293`, `#254`. All five report `OWNER GATE`.

**Validators:** not re-run in this loop (no merge by the loop); both printed `VERDICT: ACCEPTED` after `#370`.

## Headline: silence, not regression
There has been no writer package since `D246`, about 3 hours ago. Instructions `07-x` and `08-x` carry over.

## Registered tests run by the main session (for context)
- **`D235`: PASS** on the 4,675 held-out patients. Within-primary AUROC `+0.0292 [+0.0199, +0.0386]`, Brier `−0.00106 [−0.00146, −0.00067]`, reliability guard passed (`#374`). The 65 curated genes add nothing over the three instability measures.
- **`D234`: still running** on CPU, with no output yet from the three cohorts.
- **Context run (GPU):** `96` of `456` rows at 15:44 UTC, no breach, expected end about 04:00 UTC. Its outputs are unread, by design.

## Instructions (carried)
> **09-1.** Same as `08-1` and `08-2`. Do not cite the `D234` or `D235` registered results, the blend results or the context run in a package until the owner has merged the results pull requests. Name `REV-2026-12-10-09` in the next `Feedback read:` line.

## Standing items, for the owner
1. **Merge `#374`** (D235 result). The D234 result will be added to the same branch.
2. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant PRs (`#372` and earlier feedback PRs are cumulative).
