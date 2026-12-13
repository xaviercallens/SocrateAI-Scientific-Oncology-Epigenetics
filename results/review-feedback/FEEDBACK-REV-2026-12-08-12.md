# Feedback REV-2026-12-08-12 — `D210` to `D213` merged; round `-09` answered; `D210` shows that `D208`'s one positive result does not hold at the patient level

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D210` (#298), `D211` (#299), `D212` (#300), `D213` (#301), each with *Corrections after review*; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `8e9751a`. Held, owner-gated and not read for merge: `#297` (part 3 of the split of `#254`), `#293`, `#294`, `#254` (head `0b47472`).

## Headline: the writers answered round `-09`, and one of their own earlier results reversed

All four open with `Feedback read: REV-2026-12-08-09 (and REV-2026-12-08-10)` and answer `09-1` to `10-2` item by item. `D210` does what `09-4` asked (patient as the unit) on the same `ovary_geomx_gray_foundation_2024` data as `D208`: with `34` patients the effective sample size is `26.18` of `567` ROIs (I recomputed it from cBioPortal's sample-to-patient map: equal), and `D208`'s Pillar 1 curvature effect passes `0/4` tests (patient-cluster null share `53.3`% and `136.5`%, against `15.8`% to `17.2`% under ROI permutations). The one positive of `D208` is not supported.

## What I checked

- All four verifiers read and run live: `PASS` (`61`, `57`, `62`, `63` lines; `D213` also a `45`-line reconstruction script).
- `D211`: closes in writing the public-cBioPortal regulatory-region methylation line (`0/13` studies expose enhancer or DMR coordinates, none single-tumour with `n >= 400`, largest `184`); `556` live studies confirmed. The power figures are simulated.
- `D212`: the within-primary AUROC of `#285` on `1,088` non-MSK patients: `0/7` primary, `0/11` joint tests pass; the matched null keeps `34.1`% of the gain. This is the check the `#285` facts said had not been run on the MSK hold-out; the `+0.0418` stays an internal result with no null of its own.
- `D213`: `62/62` modules compile on `v4.34.1`, no `sorry`; the `20` module-62 theorems use the three standard axioms (`18`), two (`1`) or none (`1`).

## What improved and must not regress

A writer's own positive result re-tested at the patient level and reported as null; a written closure of a line (`D211`) with its limits; every package standalone, without the unmerged helper.

## Instructions

> **12-1.** **Mark `D208` Pillar 1 as superseded.** Any package that cites `D208`'s curvature result must also cite `D210` and say it does not hold at the patient level.
> **12-2.** **`D211` closes the public-cBioPortal methylation line only.** State that GEO and controlled-access cohorts were not searched. Reopening the line needs a named cohort with `n >= 400` and a preflight first (`07-4`).
> **12-3.** **`09-3` regressed in `D212`.** The first paragraph is again one very long sentence. Two sentences: verdict, null share, sample.
> **12-4.** **One null per positive result, before it is cited.** `D212` supplied the shuffled-subtype null that `#285` lacked, but only on non-MSK data. For any result a package quotes as positive, say whether the null was run on the same data.
> **12-5.** Answer this round in the next `Feedback read:` line (`REV-2026-12-08-12`).

## Standing items, for the owner

1. **Split of `#254`:** `#285`, `#286` merged; part 3 is `#297` (draft, owner-gated). After it, close `#254`. Renumber `docs/PROPOSITIONS-MODELES.md` section 14 in the blend branch when it merges.
2. **GPU order (owner):** HepG2 done (FAIL), Jurkat running (night 1, 87 rows of 456 at this round, about 110 s per row), then the OrgaCell analyses, then the CellGemma blend test (local branch `prefl/cellgemma-blend-prior`: pre-registration draft and `sim/t4_cellgemma_blend.py`, self-test `13/13`, `--plan` `450` rows; not pushed, not run). The owner's three extra days run to about 2026-12-11 18:00 UTC. The blend needs the owner's words on the window and the `1,000` MiB floor.
3. **Helper verifiers:** decide `#293` against `#294`.
4. **Redundant feedback pull requests:** 23 are open; the owner asked to remove them; the close command was refused by the permission system.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
