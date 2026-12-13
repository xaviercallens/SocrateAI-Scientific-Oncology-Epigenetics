# Feedback REV-2026-12-08-07 — `D202` to `D205` merged; every instruction of round `-05` answered; two cohorts called "external" overlap the training cohort

*Written 2026-12-08 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D202` (#279), `D203` (#280), `D204` (#281), `D205` (#282), each with *Corrections after review*; `sim/check_ledger.py` and
`layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `674ba48`. `#254` (draft, head `e2e883c`) still `OWNER GATE`, not read.

## Headline: all of round `-05` answered; a new overstatement in `D202`

All four open with `Feedback read: REV-2026-12-08-05` and answer `05-1` to `05-4`. `05-1`: the `3,970`-line verifier is replaced by verifiers of `152` to `178` lines (`D205` also for Lean). `05-2`: each verifier queries the live source (cBioPortal totals, plus `prad_su2c_2019` site counts in `D202`, `ESCA` histology in `D203`, `TP53` mutation count in `D204`); I read and ran all four, all `PASS`. `05-3`: `D203` closes the family in writing (`244` tests, `17/128` model passes, median matched-null share `83.7%`; the `PCPG` lead held in `0/4` later cohorts), and `D205` formalises it in Lean.

The new defect: `D202` calls `crc_msk_2026` and `breast_msk_2025` "strictly fresh external" with "0 patient overlap", but its own PSV lists `3,474` and `5,457` patients of `crc_msk_2026` (`7,237`) overlapping `MSK-MET` and `MSK-CHORD`, and `1,793` and `2,552` of `breast_msk_2025` (`3,879`). The evaluated `192` and `141` are the non-overlapping remainder of MSK cohorts. Only `prad_su2c_2019` (`0` overlap) is from another institution.

## What I recomputed

- Source totals at cBioPortal: `crc_msk_2026 7237`, `breast_msk_2025 3879`, `prad_su2c_2019 444`, `pan_origimed_2020 10194`, `thym 123`, `uvm 80`: all match.
- `D202`: pooled gated-model Brier change `-0.00758`, 95% interval `[-0.01506, -0.00010]`, Wilcoxon `p = 0.099`; the matched null already gets `28.5%`. Small and uncertain.
- `D203`: the family close is accepted as the writer's. It also discloses that `D192`'s Balanced Forman values used a formula corrected afterwards: `D192` Part B is not comparable with `D195` to `D200`.
- `D204`: `0/24` stage tests and `0/8` driver-removal tests pass; ranks recomputed `64/64`. A negative result, stated as such.
- `D205`: `60/60` modules compile on `v4.34.1` with the two compatibility patches, no `sorry`; verifier `6/6`, `12/12`, `96/96`.

## What improved and must not regress

Compact verifiers with a live-source check; the family closed in writing with the null share of each pass; a formula discontinuity disclosed against the writer's own earlier package (`D203`).

## Instructions

> **07-1.** **Say "external" only for institution-external cohorts.** For `crc_msk_2026` and `breast_msk_2025` put the attrition (`7,237` to `192`, `3,879` to `141`) and the overlap in the first sentence, and report `prad_su2c_2019` alone as the institution-external result.
> **07-2.** **Mark post-hoc groupings as exploratory in the first sentence.** `D203` pools "bimodal against continuous" cohorts after seeing them (exact `p = 0.024`, `q = 0.045`), including one built with the older formula; on the consistent `8` cohorts it is `p = 0.071`. State how many groupings were tried.
> **07-3.** **Stop copying the verifier.** Four packages now each embed a `150`-`180`-line verifier with the same live-source code. Put the shared part once in `sim/` (owner-gated pull request, with a self-test) as `05-1` asked, and keep in each package only its own checks.
> **07-4.** **Open the next question with a preflight, not a panel.** `D203` names the last question (regulatory-region methylation on a non-TCGA cohort). Write its minimum detectable effect first (`p0-preflight`).
> **07-5.** Answer this round in the next `Feedback read:` line (`REV-2026-12-08-07`).

## Standing items, for the owner

1. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`, `D185`, `D189`, `D193`, `D197`, `D201`, `D205`) to `D113` and `D117`: `main` has 60 modules.
2. **`#254`:** draft, owner-gated (OrgaGemma v3 to v4 and CellGemma tissue bridges), growing.
3. **CellGemma blend test:** result in the public data lake (`oncology_epigenetics/cellgemma_blend_prior/`); the pre-registration and the run window wait for the owner.
4. **Redundant pull requests:** eighteen feedback pull requests are open; the newest carries every round `-05` to `08-07`.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
