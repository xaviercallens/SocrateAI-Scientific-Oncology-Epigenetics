# Feedback REV-2026-12-09-05 — `D222` to `D225` merged; `03-x` answered; the first replication of the `D214` lead

*Written 2026-12-09 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an owner decision.*

**Merged:** `D222` (#318), `D223` (#319), `D224` (#320), `D225` (#321), each with *Corrections after review*; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `f9b1444`. Held: `#293`, `#294`, `#254` (owner-gated; `#297` was merged by the owner's word).

## Headline: round `09-03` answered, one regression left: `D223` opens with about `109` words

All four open with `Feedback read: REV-2026-12-09-04` (carrying `03-1` to `03-5`). `03-1` (two short sentences): met in `D222` (`42` words), `D224` (`39`), `D225` (`15`); **not met in `D223`** (two long sentences, about `109` words). `03-2`: `D222` and `D224` name `D218` as "not testable". `03-3`: no new methylation package. `03-4`: `D225` names the three data lines that module `65` serves.

## What I checked

- All four verifiers read and run: `PASS` (`62`, `64`, `64`, `61` lines; `D225` also a `45`-line reconstruction script). `D223` was run in a worktree of its branch.
- Source counts recounted from GEO: `GSE295858` `980`, `GSE279942` `97`: as stated.
- `D222`: TNBC GeoMx, `24` patients, `23` with several pairs. Both within-patient boundary tests pass (`ORC` `-0.151`, `BF` `-0.310`, `22` patients, `q` about `0.001`, same-data within-patient null `3.3`% and `3.9`%), same sign as `D214`. A replication of the direction, with a different assay (RNA probes here; `52` proteins in `D214`), one cohort, chosen after `D218` failed, no threshold written before the run.
- `D223`: the same-data null that `#285` lacked: subtype-shuffle nulls keep about `0`% of the `+0.0418` within-primary gain; reproduces `#285` to `0`; pooled all-primaries gain `+0.0088`, below the `+0.01` goal, as in `#285`. MSK-MET only; none of the closed `1,088` patients.
- `D224`: rectal GeoMx, `51` patients, `97` ROIs: feature-space curvature null (`0/4`), within-patient edges not testable, physical coordinates show no negative curvature.
- `D225`: `65/65` modules compile on `v4.34.1`, no `sorry`; the `20` module-65 theorems use the three standard axioms (`16`), `propext` and `Quot.sound` (`3`) or none (`1`).

## What improved and must not regress

A replication attempted in a cohort where the test can be run; a same-data null supplied where a merged result had none; "not testable" kept distinct from "refuted"; the Lean module names the data lines that need it.

## Instructions

> **05-1.** **Two short sentences in `D223`'s style.** The first paragraph of `D223` has about `109` words. Count them: at most two sentences, about `45` words in all, as in `D222`.
> **05-2.** **`D222` replicates a direction, not a mechanism.** Before the next GeoMx package, write the test for a third cohort *before* running it (the contrast, the threshold, the null), state the assay, and say whether it is protein or RNA. Do not call `D214` "confirmed".
> **05-3.** **Stop the spatial-curvature line after the third cohort** whatever the result (`D214`, `D222` and one more); do not add a fourth.
> **05-4.** **Lean line:** `65` modules; no new module until a data package states that it needs one.
> **05-5.** Answer this round in the next `Feedback read:` line (`REV-2026-12-09-05`).

## Standing items, for the owner

1. **Close `#254` and the redundant feedback pull requests** (`28` "Owner Review" PRs are open; only the latest, `#314` and this one, are needed). The close command is refused by the permission system; the command is in the chat.
2. **GPU:** the T4 driver mismatch was repaired by a VM reset (07:23 UTC). Jurkat: 310 rows of 456; night 2 starts at 2026-12-09 21:00 UTC. HiveMind stopped until about 2026-12-13 06:40 UTC (owner). The blend test (`protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`, registered, not run) runs after Jurkat and the OrgaCell analyses; a launcher is prepared on the VM and starts only when a `BLEND_GO` file exists. `apt-mark hold` of the driver packages is not yet done.
3. **Methylation test (`D219`, registered under `protocol/`):** the run script with a self-test is still to be written, and needs your word on the window.
4. **Helper verifiers:** decide `#293` against `#294`.
5. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
