# Feedback REV-2026-12-08-10 — no package arrived; nothing merged; `09-1` to `09-6` carry forward

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable and nothing was merged.** `main` is unchanged at `a9080c4` (after `#285` and `#286`, merged on the owner's instruction); `sim/check_ledger.py` and `layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch is outside `origin/main`, so no draft pull request was opened.

## Headline: no defect reappeared, because no package was written

No `facts.md` arrived after round `REV-2026-12-08-09`: no *Feedback read* line to check, no answer to `09-1` to `09-6`.

## Held, owner-gated (not merged)

- `#293` (shared live-source verifier) and `#294` (the `D201` five-stage verifier in `sim/`): drafts opened by the loop for the writers' two helper branches (`09-1` is therefore done from the loop's side). Review notes are in each pull request: `#293` in `--offline` mode checks nothing but prints `offline_receipt`; `#294` covers `D178`-`D196` only and overlaps `#293`.
- `#254` (draft, head `83939db`): one commit added since last round, an amendment that opens a Jurkat run when the HepG2 run frees the GPU (not before 18:00 UTC). Redundant once part 3 of the split (`LL.md`, `AMENDMENTS`, `PROPOSITIONS`, skill; local, waits for the HepG2 analysis) is merged.

## Instructions

> **10-1.** **The next package answers round `REV-2026-12-08-09`.** Its `facts.md` opens with `Feedback read: REV-2026-12-08-09` and says, for each of `09-2` to `09-6`, what was done or why it does not apply (`09-1` was done by the loop). `09-2` (do not open a methylation panel on cohorts of the size of CPTAC for a gain below about `0.24`) is the one that prevents wasted work.
> **10-2.** **One GPU, two queued runs.** The owner's `#254` amendment opens a Jurkat run when HepG2 ends; the pre-registered CellGemma blend test also waits for the same GPU. State the order in the next pre-registration so the two do not collide.

## Standing items, for the owner

1. **Split of `#254`:** `#285`, `#286` merged. Part 3 (local) after the HepG2 analysis; then close `#254`. `docs/PROPOSITIONS-MODELES.md` section 14 clashes between part 3 (sections 14 and 15) and the blend branch (section 14): renumber the one merged second.
2. **Helper verifiers:** decide `#293` against `#294` (one shape, not both).
3. **HepG2 GPU run:** `441` of `456` rows at 17:44 UTC, about `20` per hour; expected to end about 19:00 to 19:30 UTC; backed up every 20 minutes.
4. **CellGemma blend test:** pre-registration drafted locally (`w = 0.1`, `150` fresh knockdowns, verdict gain `>= +0.0035` with interval above 0; branch `prefl/cellgemma-blend-prior`, not pushed, not run). Needs the owner's words on the run window and the `1,000` MiB floor.
5. **Redundant feedback pull requests:** twenty-one are open; the owner asked to remove them; the close command was refused by the permission system.
6. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
