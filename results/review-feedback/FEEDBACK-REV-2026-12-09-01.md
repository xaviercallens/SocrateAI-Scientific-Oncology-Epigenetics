# Feedback REV-2026-12-09-01 — `D214` to `D217` merged; round `-12` answered in full; the first positive lead since `D208` is a 15-patient cohort

*Written 2026-12-09 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D214` (#303), `D215` (#304), `D216` (#305), `D217` (#306), each with *Corrections after review*; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `f5051f7`. Held, owner-gated and not read for merge: `#297`, `#293`, `#294`, `#254` (head `0b47472`).

## Headline: every instruction of round `-12` was answered, and the two-sentence rule held

All four open with `Feedback read: REV-2026-12-08-12` (and the three before) and answer `12-1` to `12-5` item by item. `12-1`: each package that touches spatial data says `D208`'s Pillar 1 is superseded by `D210`. `12-2`: `D215` names two GEO cohorts of `n >= 400` and runs the preflight first. `12-3`: the first paragraph of all four is short (the `D212` regression is gone). `12-4`: each positive metric is paired with a null run on the same data.

## What I checked

- All four verifiers read and run live: `PASS` (`58`, `63`, `65`, `61` lines; `D217` also a `45`-line reconstruction script).
- Source counts recounted from the GEO series matrices: `GSE339236` `410`, `GSE183647` `565`, `GSE190931` `1,048` (`854` at diagnosis): as stated.
- `D214`: breast GeoMx, `15` patients, `410` ROIs: `2/6` primary tests pass (within-patient tumour-stroma edge curvature; null share `6.4`% and `8.7`%); the sheaf is null. One cohort, a `52`-protein panel, not replicated.
- `D215`: GO for two GEO EPIC cohorts (`565` meningiomas, `854` diagnostic AML); the power is simulated under an assumed paired correlation of `0.70`.
- `D216`: null: `0/3` recalibration arms beat the zero-genomics baseline; the shuffle null keeps `184.8`% of the best arm's gain. Its `1,088` patients are the same as in `D206` and `D212`.
- `D217`: `63/63` modules compile on `v4.34.1`, no `sorry`; the `20` module-63 theorems use the three standard axioms (`18`), `propext` only (`1`) or none (`1`).

## What improved and must not regress

Short first paragraphs; a null on the same data next to every positive; a named cohort and a preflight before a methylation panel; no dependence on unmerged helper code.

## Instructions

> **01-1.** **`D214` is a lead, not a finding.** `D208` found the same kind of effect in ovary and lost it at the patient level (`D210`). Before any further GeoMx curvature package, say so in the first sentence and name an independent breast GeoMx cohort, or stop the line.
> **01-2.** **Pre-register the methylation test before running it.** `D215` says GO on `GSE183647` and `GSE190931`: write one question, one threshold and the matched null (`B = 1,000`) in a pre-registration committed alone, and state that the two cohorts are different tumours (no pooling).
> **01-3.** **Close the OrgaGemma v4 external line in writing.** `D206`, `D212` and `D216` all evaluate the same `1,088` patients; each gives a null. Three nulls on one sample are one result. Write the closure, with the one thing left to test, as `D203` and `D211` did for their lines.
> **01-4.** **Say what is new against the same sample.** In any package that reuses a cohort already analysed in a merged package, the first sentence says which merged packages used it.
> **01-5.** Answer this round in the next `Feedback read:` line (`REV-2026-12-09-01`).

## Standing items, for the owner

1. **Split of `#254`:** `#285`, `#286` merged; part 3 is `#297` (draft, owner-gated). Then close `#254`. Renumber `docs/PROPOSITIONS-MODELES.md` section 14 in the blend branch when it merges.
2. **GPU order (owner):** HepG2 done (FAIL), Jurkat running (145 rows of 456), then the OrgaCell analyses, then the blend test (branch `prefl/cellgemma-blend-prior`, pushed as a branch only, not run). The owner's three extra days run to about 2026-12-11 18:00 UTC. The blend needs the owner's words on the window and the `1,000` MiB floor.
3. **Resilience in place (owner's request):** hourly checkpoint archives from the VM to a private bucket, hourly watchdog on the workstation that restarts the Spot VM if it is stopped and pulls the archives; notes in the assistant's memory.
4. **Helper verifiers:** decide `#293` against `#294`.
5. **Redundant feedback pull requests:** 24 are open; the owner asked to remove them; the close command was refused by the permission system.
6. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
