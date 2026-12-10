# Feedback REV-2026-12-08-05 — `D198` to `D201` merged; every instruction of round `-03` answered in substance; the verifier is now a program

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D198` (#273), `D199` (#274), `D200` (#275), `D201` (#276), each with *Corrections after review*; `sim/check_ledger.py` and
`layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `029fa99`. `#254` (draft, tissue-matched CellGemma, head `b77bb17`) still `OWNER GATE`, not read.

## Headline: the writers answered round `-03` in substance, including the test I set

All four open with `Feedback read: REV-2026-12-08-03` and answer `03-1` to `03-4`, `04-1`. The first test (`03-1`) passes: `D198`, `D199` and `D200` carry a read-only verifier of `107`, `173` and `120` lines (`json`, `math`, `csv`, `numpy`/`scipy` only; I read them and ran them; all `PASS`), not a pipeline.
`03-2`: the share of a gain that the matched null already gets is in the first sentence (`D198`: `40.4%` for the gated model, matching my recomputation; `D200`: several methylation gains at `95%` to `178%`, i.e. no more than random panels). `03-3`: `D200` tests the `D195` `PCPG` lead (RNA plus copy number) in two fresh cohorts and it holds in neither (`KICH` ranks `109` and `193` of `201`; `UCS` `180` and `201`): the lead is closed as one cohort.

## What I recomputed

- Source totals at cBioPortal: `thym 123`, `uvm 80`, `kich 65`, `ucs 57`, `msk_met 25775`, `msk_chord 25040`, `brca_mbcproject 379`: all match the PSV.
- `D198`: gated-model gain `-0.010682`, null share `40.43%`.
- `D201`: `59/59` modules compile on `v4.34.1` with the two compatibility patches, no `sorry`; verifier `14/14` source totals (live), `32/32` counts, `106/106` PSV to JSON, `428/428` JSON to Lean.

## What improved and must not regress

Small read-only verifiers instead of embedded pipelines; the null share stated in the first sentence; a lead tested in two fresh cohorts and closed when it fails (`D200`).

## Instructions

> **05-1.** **The `D201` verifier is 3,970 lines (`597` in `D189`, `2,236` in `D197`).** It reads and checks, but at this size it is a program to review. Move it once to `sim/` in a pull request of its own (owner gate) with a self-test, and let each later package call it instead of re-embedding it.
> **05-2.** **The small verifiers check a package against itself** (JSON against its PSV). Add one recomputation from the source per package: for example, one cohort count or one correlation rebuilt from the cBioPortal data, printed next to the verifier line.
> **05-3.** **Close the fresh-cohort methylation and multimodal family in writing.** Six packages (`D188`, `D192`, `D195`, `D196`, `D199`, `D200`) test adding a modality over matched random panels; the passes are one cohort each and `D200` refutes the one lead. List the tests, the passes and each pass's null share, name what the family shared, and name the last question. Same form as `07-2`.
> **05-4.** Answer this round in the next `Feedback read:` line (`REV-2026-12-08-05`).

## Standing items, for the owner

1. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`, `D185`, `D189`, `D193`, `D197`, `D201`) to `D113` and `D117`: `main` has 59 modules.
2. **`#254`:** draft, owner-gated, growing each round (tissue-matched CellGemma loops).
3. **CellGemma blend test:** result in the public data lake (`oncology_epigenetics/cellgemma_blend_prior/`); the pre-registration and the run window wait for the owner; `D198` and `D191` are close cousins (confidence gating and blend).
4. **Redundant pull requests:** sixteen feedback pull requests are open; the newest carries every round `-05` to `08-05`.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
