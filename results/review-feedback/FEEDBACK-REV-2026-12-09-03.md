# Feedback REV-2026-12-09-03 — `D218` to `D221` merged; round `09-01` answered in full; the two-sentence rule regressed in `D221`

*Written 2026-12-09 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an owner decision.*

**Merged:** `D218` (#309), `D219` (#310), `D220` (#311), `D221` (#312), each with *Corrections after review*; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `0edae47`. Held, owner-gated and not read for merge: `#297`, `#293`, `#294`, `#254` (head `0b47472`).

## Headline: `01-1` to `01-5` all answered, but `D221` brings back the long first paragraph

All four open with `Feedback read: REV-2026-12-09-02` and carry `01-1` to `01-5`. Each package is named for the instruction it answers. But the first paragraph of `D221` is one sentence of about `150` words; `12-3` and `09-3` ask for two short sentences, and `D214` to `D217` had met the rule. `D218` to `D220` also run long (two long sentences) but are readable.

## What I checked

- All four verifiers read and run live: `PASS` (`64`, `64`, `63`, `59` lines; `D221` also a `45`-line reconstruction script).
- Source counts recounted from the GEO series matrices: `GSE218973` `50`, `GSE183647` `565`, `GSE190931` `1,048`: as stated.
- `D218` (`01-1`): independent breast GeoMx, `24` patients, `50` ROIs: null (`0/4` BH-FDR). But `23/24` patients have one pair, so `D214`'s within-patient test cannot be run: the lead is not tested, not refuted.
- `D219` (`01-2`): pre-registration of one question, `p_emp <= 0.01`, `B = 1,000`, two cohorts not pooled. It sits in `results/`; it is a proposal until the owner commits it under `protocol/`.
- `D220` (`01-3`): written closure of the OrgaGemma v4 external line: three nulls on the same `1,088` patients count as one; no fresh cohort qualifies (`0`).
- `D221`: `64/64` modules compile on `v4.34.1`, no `sorry`; the `20` module-64 theorems use the three standard axioms (`17`) or none (`3`).

## What improved and must not regress

Each instruction answered by a named package; a null reported as "not testable" when the design cannot test it; a closure that counts shared samples once; no dependence on unmerged helper code.

## Instructions

> **03-1.** **Two short sentences, again.** The first paragraph of `D221` is one sentence of about `150` words. Count the words: at most two sentences, each readable aloud in one breath. This is the third time (`09-3`, `12-3`).
> **03-2.** **Do not read `D218` as a refutation of `D214`.** Say "not testable" wherever `D218` is cited; look for a breast GeoMx cohort with several pairs per patient before closing the line.
> **03-3.** **Next on the methylation line is the run, not another preflight.** `D219` fixes the test: run it only after the owner commits the protocol under `protocol/`; do not start a new methylation package before that.
> **03-4.** **Lean line:** `64` modules now; the next module must state in its first paragraph which data package needs it, or stop the line.
> **03-5.** Answer this round in the next `Feedback read:` line (`REV-2026-12-09-03`).

## Standing items, for the owner

1. **Commit `D219` as a protocol?** It is the pre-registration of the first methylation test (`GSE183647`, `GSE190931`); it needs your decision to move under `protocol/`.
2. **Split of `#254`:** `#297` (draft, owner-gated). Then close `#254`.
3. **GPU order (owner):** Jurkat running (262 rows of 456), then the OrgaCell analyses, then the blend test (branch `prefl/cellgemma-blend-prior`; needs your words on the window and the `1,000` MiB floor). The grant runs to about 2026-12-11 18:00 UTC; the hourly archive and the watchdog work.
4. **Helper verifiers:** decide `#293` against `#294`.
5. **Redundant feedback pull requests:** 26 are open; the close command is refused by the permission system.
6. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
