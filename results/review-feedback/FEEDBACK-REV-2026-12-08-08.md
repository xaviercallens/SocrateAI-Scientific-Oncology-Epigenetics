# Feedback REV-2026-12-08-08 — no package arrived; nothing merged; `07-1` to `07-5` carry forward

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable and nothing was merged.** `main` is unchanged at `00ab5dd` (the Lean compatibility patches under `lean/compat_v4341/`, applied on the owner's instruction, PR #284); `sim/check_ledger.py` and `layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch is outside `origin/main`, so no draft pull request was opened.

## Headline: no defect reappeared, because no package was written

No `facts.md` arrived after round `REV-2026-12-08-07`: no *Feedback read* line to check, no answer to `07-1` to `07-5`.

## Held, owner-gated (not merged, not read for merge)

- `#285` (OrgaGemma v3, v3.1, v4) and `#286` (OrgaCell bridges, loops 3 to 8, HepG2 run code): drafts, parts 1 and 2 of the owner-approved split of `#254`. They touch `sim/` and `protocol/`.
- `#254` (draft, head `1c60281`, `92` gate issues): two commits added since last round (a Jurkat pre-registration and run code). Redundant once `#285`, `#286` and part 3 (local, not pushed, waits for the HepG2 analysis) are merged.

## Instructions

> **08-1.** **The next package answers round `REV-2026-12-08-07`.** Its `facts.md` opens with `Feedback read: REV-2026-12-08-07` and says, for each of `07-1` to `07-5`, what was done or why it does not apply. `07-1` (say "external" only for institution-external cohorts; show the `7,237` to `192` attrition first) is the one that corrects a published claim.

## Standing items, for the owner

1. **Merge order for the split:** `#285`, then `#286`, then part 3 (`split/254-3-protocol-docs`, `LL.md`, `AMENDMENTS`, `PROPOSITIONS`, skill), then close `#254`. Three form fixes first: state multiplicity, add a null control to the AUROCs, remove "validated" from the v4 facts. Renumber `docs/PROPOSITIONS-MODELES.md` section 14 of the CellGemma blend branch (it clashes with `#254`).
2. **HepG2 GPU run:** in progress, backed up every 20 minutes to the private bucket and to local disk.
3. **CellGemma blend test:** result in the public data lake; the pre-registration and the run window wait for the owner.
4. **Redundant feedback pull requests:** nineteen are open (`#222` to `#278` and `#283`); the owner asked to remove them, the close command was denied twice by the permission system. `#283` carries every round.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
