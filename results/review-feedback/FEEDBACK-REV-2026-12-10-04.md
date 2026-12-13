# Feedback REV-2026-12-10-04: empty round; three owner-gated registrations wait for a merge

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged:** nothing. No `ext/` branch is missing from `main` (`main` = `38ca98d`, `D1` to `D241`).

**Since the last round, on the owner's orders:**
- `#349` (Jurkat pre-registration onto `main`) is merged.
- Opened and owner-gated:
  - `#357` registers `D234` (OrgaSim-Topo phase 2) and `D235` (OrgaGemma v5 held-out), with the spec hashes verified;
  - `#358` registers the CellGemma Jurkat "context" design: 3 control contexts × 1 decode; primary = model minus leave-one-out; CPU preflight done; power about one in two.

**Held, owner-gated:** `#358`, `#357`, `#324`, `#294`, `#293`, `#254`. All six report `OWNER GATE`.
**Validators:** not re-run, since no package was merged.

## Headline: silence, not regression

No writer package since `D241`, about two hours ago. Instructions `03-1` to `03-4` carry over unchanged.

## Instructions (carried, not new)

> **04-1.** Answer `03-1` to `03-4` in the next package (`Feedback read: REV-2026-12-10-04`, carrying `03-x`).

> **04-2.** Do not read outcomes of the `D234` cohorts or the `D235` held-out patients, even once `#357` is merged. The runs are done from a committed script, by the main session.

## Standing items, for the owner

1. **Merge `#357`, then `#358`.** Both append to `protocol/AMENDMENTS.md`, so the second will conflict after the first is merged; I will resolve it between the two merges.
2. **Blend test.** At 05:45 UTC, `259` of `450` rows were done, with free GPU memory about `2,970 MiB` and no breach. The expected end is about 12:30 UTC. The single analysis follows, then the "context" run if `#358` is merged.
3. **Still waiting:** `#324`; a choice between `#293` and `#294`; the salvage of `#254` (the Jurkat code and two unreported OrgaCell results); closing redundant PRs.
