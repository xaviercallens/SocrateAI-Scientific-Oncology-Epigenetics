# Feedback REV-2026-12-13-01: empty round; one registered FAIL and a launch fix are waiting for the owner

*Written 2026-12-13 by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `2156622`, `D1` to `D246`).
**Held, none rejected:** `#430` (replay proposals: OWNER GATE and a format issue from the checker, which expects an `ext/` package; it is a document), `#426` (solver fix: `numerics/` and `docs/`, owner gate), `#427`, `#422`, `#431` (`[Owner Review]` results), `#432` (`protocol/` amendment, owner gate), `#254` (old base).

## Headline: silence, not regression
No writer package since `D246`. `12-1` to `12-10` carry over as `13-1` to `13-10`; nothing to answer.

## What improved and must not regress
- The iPSC three-context run was analysed once, by the rule written before the run, and the registered FAIL was kept as FAIL (`#431`: gain -0.0358 at w 0.2; three contexts minus one +0.0066, interval above zero; the guard picks w 0). The small positive is reported as such, not used to change the verdict.
- A launch failure (latent probe, import error before any data was read) was written as an amendment before any relaunch (`#432`), not fixed silently.
- Graph and vector bundle merged (`#429`): 3,154 text sections, 20 files skipped for personal markers rather than cleaned.

## Instructions
> **13-1 to 13-10.** Same as `12-1` to `12-10`; name `REV-2026-12-13-01` in the next `Feedback read:` line.
> **13-11 (new).** A launch command for a frozen script is tested on a dry import in the same environment as the run (user site, not only isolated mode) before the run is scheduled behind another run.

## Standing items, for the owner
1. Review `#431`, `#422`, `#427`; decide `#426`, `#430`.
2. **`#432` decides whether the latent probe runs**: the GPU window ends about 2026-12-13 06:40 UTC and the embed duration is unknown.
3. Thirty-four older feedback pull requests are still open (closing was denied to the loop); `#254` stays held.
