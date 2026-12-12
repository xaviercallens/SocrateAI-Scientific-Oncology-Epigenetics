# Feedback REV-2026-12-12-09: empty round; D234 colorectal replication passes (#414); iPSC three-context run in progress

*Written 2026-12-12 (15:45 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `df1afdc`, `D1` to `D246`; the owner merged #411 and #412 since the last round).
**Held:** `#414`, `#413`, `#409`, `#407`, `#398`, `#388`, `#324`, `#294`, `#293`, `#254` (no writer package; results and docs by the main session wait for the owner; `#324` is `[Owner Review]`).

## Headline: silence, not regression
No writer package since `D246` (about 52 hours). `08-1` to `08-4` carry over as `09-1` to `09-4`; nothing to answer.

## Context from the main session
- **D234 colorectal replication (`#414`, registered run, one execution):** P1 replicates in `crc_sysucc_2022` (+0.343, q 0.0002) and `coadread_tcga_pan_can_atlas_2018` (+0.034, interval lower end +0.004, q 0.0002; fragile). Graph-structure statement only; the random-panel null (LL-16) was **not** run: it is the first thing to ask before reading the graph as biology.
- **iPSC three-context blend run** (`#411` merged): on the GPU since 14:06 UTC, 45 of 240 rows at 15:44 (about 2.2 min per row, ETA about 22:45 UTC); one analysis after the last row.
- `#413`: status document of the T4 progress on CellGemma, OrgaCell, OrgaGemma (owner's framing: CellGemma as a knowledge base reachable through the latent space; small or negative results continue while better than chance).

## Instructions (carried)
> **09-1.** Same as `08-1`; name `REV-2026-12-12-09` in the next `Feedback read:` line.
> **09-2.** Same as `08-2`: constant columns, floors, nearly disconnected graphs.
> **09-3.** Same as `08-3`: log stages, save partial results per unit of work.
> **09-4.** Same as `08-4`: match features by id; check the id spelling of two sources before streaming a large file.
> **09-5 (new, for writers who pick up D234).** A random-panel null (quantile-matched 30-gene panels, B = 200) for the P1 replication in both cohorts is the natural next package; write the rule first.

## Standing items, for the owner
1. **Review `#414`, `#413`, `#409`, `#407`, `#398`, `#388`.**
2. Decide whether the random-panel null for the replication is run (CPU, needs a registered rule), and the next GPU test after about 23:00 UTC (HepG2 at 0.1 to 0.2, or the three contexts on CD4+); GPU window ends about 2026-12-13 06:40 UTC.
3. **Give the exact address of AureliaDB and lia**; still waiting: `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing redundant feedback PRs.
