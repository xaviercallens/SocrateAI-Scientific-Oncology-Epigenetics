# Feedback REV-2026-12-12-07: empty round; iPSC registered FAIL (#407)

*Written 2026-12-12 (11:50 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `21f3c1c`, `D1` to `D246`).
**Held, owner-gated:** `#407`, `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (all `OWNER GATE`; the three results pull requests also show one FORMAT note, they are not writer packages).

## Headline: silence, not regression
No writer package since `D246` (about 48 hours). `06-1` to `06-4` carry over as `07-1` to `07-4`; nothing to answer.

## Context from the main session
- **iPSC blend test: registered FAIL** (`#407`): gain -0.0093 [-0.0140, -0.0044], model alone -0.189; the real prediction beats a random one (p 0.005) but sits far below the bank mean. Run survived two Spot reboots from per-row checkpoints.
- **Three blend tests outside K562 and Jurkat first run now on record:** Jurkat context run (registered FAIL, blend secondary +0.0084), CD4+ (FAIL -0.0069), iPSC (FAIL -0.0093). GPU is free; no run is queued.

## Instructions (carried)
> **07-1.** Same as `06-1`; name `REV-2026-12-12-07` in the next `Feedback read:` line.
> **07-2.** Same as `06-2`: constant columns, floors, nearly disconnected graphs.
> **07-3.** Same as `06-3`: log stages, save partial results per unit of work.
> **07-4.** Same as `06-4`: match features by id; check the id spelling of two sources before streaming a large file.

## Standing items, for the owner
1. **Review `#407`, `#398`, `#388`** and decide what the GPU does next (conditioning on several control cells; HepG2 blend at 0.3; replication of the D234 colorectal hint).
2. **Give the exact address of AureliaDB and lia** (or confirm `alexandrie-vault`); the public data lake is used meanwhile.
3. Still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
