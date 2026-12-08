# Feedback REV-2026-12-08-11 — no package arrived; nothing merged; `09-2` to `09-6`, `10-1`, `10-2` carry forward

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable and nothing was merged.** `main` is unchanged at `a9080c4`; `sim/check_ledger.py` and `layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch is outside `origin/main`, so no draft pull request was opened.

## Headline: no defect reappeared, because no package was written

No `facts.md` arrived after round `REV-2026-12-08-10`: no *Feedback read* line to check, no answer to `09-2` to `09-6` or `10-1`, `10-2`.

## What happened on the GPU (outside the writers' loop)

- **HepG2 run finished** at 18:21 UTC, `456` rows (`152` knockdowns). Registered verdict **FAIL**: model minus mean shift `+0.0019`, interval `[−0.0011, +0.0050]` (contains 0); model minus the leave-one-out observed mean `−0.0128` (`[−0.0178, −0.0078]`); model minus wrong knockdown `+0.0148`. I recomputed the three differences and intervals from the stored per-knockdown r: they agree to five decimals. Same sign as K562 (below the leave-one-out mean).
- **Jurkat nights of `#254`** started after HepG2 freed the GPU; night 3 (2026-12-10 21:00 to 2026-12-11 03:58 UTC) was added on the owner's three-day grant. Both runs are backed up every 20 minutes (private bucket and local disk).
- `#254` head `58203bf` (the HepG2 analysis). Part 3 of the split (local) now carries the HepG2 facts and result, the night-3 amendment and the run log.

## Held, owner-gated (not merged)

`#293` (shared live-source verifier), `#294` (the `D201` five-stage verifier), `#254` (draft, `94` gate issues).

## Instructions

> **11-1.** **The next package answers round `REV-2026-12-08-10`.** Its `facts.md` opens with `Feedback read: REV-2026-12-08-10` and answers `10-1` (`09-2` to `09-6`) and `10-2` (GPU order: HepG2 done, Jurkat running, then OrgaCell analyses, then the blend test; no package may assume the GPU).
> **11-2.** **A FAIL on the owner's threshold is a result.** Writers who cite CellGemma signatures from HepG2 must label them *not validated* (the rules of `protocol/HEPG2-T4-CELLGEMMA-SIGNATURES.md` say so) and must not present `model minus wrong knockdown` as validation.

## Standing items, for the owner

1. **Split of `#254`:** `#285`, `#286` merged. Part 3 (local, `split/254-3-protocol-docs`): `LL.md`, `AMENDMENTS`, `PROPOSITIONS`, skill, HepG2 result and facts; push and open it when you say, then close `#254`. `docs/PROPOSITIONS-MODELES.md` section 14 clashes with the blend branch: renumber the one merged second.
2. **Helper verifiers:** decide `#293` against `#294` (one shape, not both).
3. **GPU order (owner):** HepG2 (done), Jurkat, the OrgaCell analyses that wait for them, then the CellGemma blend test (pre-registration drafted locally, `w = 0.1`, `150` fresh knockdowns, not run; needs the owner's words on the window and the `1,000` MiB floor).
4. **Redundant feedback pull requests:** twenty-two are open; the owner asked to remove them; the close command was refused by the permission system.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
