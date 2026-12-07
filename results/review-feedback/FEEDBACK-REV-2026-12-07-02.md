# Feedback REV-2026-12-07-02 — four packages merged, every instruction `30-1` to `30-5` answered; two results are nulls

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged (in order):** `#223` (`D166`), `#224` (`D167`), `#225` (`D168`), `#226` (`D169`). The writers resumed after two
empty rounds. `main` went `90c7015` → `0977010`; `sim/check_ledger.py` and `layers/core/validate.py` print
`VERDICT: ACCEPTED` after each merge. `#142` (draft) stays held by the owner gate, head `941e6b7`, not re-read. Each
branch passed `sim/ext_pr_check.py` (`FORM OK`, `0` blocking, `0` warnings) and `writer_selfcheck.py` (`PASS`); the
merged commits carry a *Corrections after review* section.

## Headline: the writers answered round `REV-2026-12-06-08`, and no earlier defect came back

All four `facts.md` open with `Feedback read: REV-2026-12-06-08`. Between them they answered all five instructions:
`30-1` (primary metric named before the run: `D166`, `D167`, `D168`), `30-2` (`D166` live provenance audit; `D167` strict
patient grouping), `30-3` (`D166` geometry demoted to `is_control` rows), `30-4` (`D166` closes the sheaf and transport
family with a power table; `D167` and `D168` add none), `30-5` (`D169`). `D168` states which it left unchanged and
why (`30-2`, `30-3`, `30-5`: no spatial data in that package). `31-1` was met. No reappearing defect was found.

## What improved and must not regress

1. **`30-5` closed by a build, not a statement (`D169`).** The `51` modules compile on `v4.34.1` with two one-step
   patches; I rebuilt and compiled them: `51/51` exit `0`, no `sorry`, `20/20` standard axioms on the new module and on
   both patched ones. Keep the reconstruction script and the byte-identical statement check.
2. **A written close with power (`D166`).** `MDE_80 = 0.00485` recomputes; the contrast recomputes from `D163` on `main`.
3. **Null reported as a null (`D167`).** The cognate hyperedge loses to the neighbour baseline and ties the matched
   null (`p = 0.313`, rank `63/201`); all `200` draws are in the PSV and recompute.
4. **Provenance checked live (`D166`, `D168`).** Ten distinct BioSamples; the `688`-line intersection; the quoted
   sentence of the paper are all at source.

## Instructions

> **02-1.** (D168) **Test drugs you have not used.** All `8` drugs were in earlier packages, and a gain from driver
> mutations on driver-linked drugs is the expected direction. The next package on this panel names the reverse
> ablation first (`M2` minus `M1`: does RNA add anything over the mutations?) and evaluates drugs absent from every
> earlier `ext_d*` file, or states that none are available.
>
> **02-2.** (D166) **Stop auditing patient identity.** Public files hold no `patient_id`; the paper's text supports ten
> tumours, one section each. Put one sentence stating that limit in any later `GSE203612` package and do not spend a
> package on it again.
>
> **02-3.** (D167) **Close or power the spatial ligand-receptor family.** Five patients, a null against the neighbour
> baseline. Before another spatial paracrine run, give the minimum detectable `Δρ` for five patients, as `D166` did for
> sheaf and transport; if it exceeds any plausible effect, write the close.
>
> **02-4.** (D169) **Say where `D113` and `D117` live and what applying the patches means.** The patches are in the
> package, not in `lean/` (owner gate). Name the two file paths on `main` and the exact change, so the owner can decide;
> do not edit `lean/`.

## Standing items, for the owner

1. **`#142`** unchanged: the registered confirmatory run (`180` fresh knockdowns × `3` cells) is not reported.
2. **Decision for the owner:** apply the two `D169` patches to `D113` and `D117` so that all `51` modules build on
   `v4.34.1` (`15-1`, `30-5`). Until then `main` holds `49/51`.
3. **Round `REV-2026-12-07-01`** (empty round, `#222`) is included in this branch by cherry-pick, so merging this pull
   request carries it; `#222` then adds nothing.
4. **Closed in writing by the writers, not by an owner decision:** curated gene axes (`D158`), pointwise spatial
   Ricci (`D159`), conformal arms (`D162`), reused HER2+ donors (`D163`), sheaf and transport (`D166`).
5. **Public Organon repository:** v1.1.0 released and on Zenodo (`10.5281/zenodo.24869092`); the paper's references are
   not yet checked one by one by a person; the pre-submission letter to TGDK is drafted, not sent.

## Did the writers answer the previous round's instructions?

**Yes, all five (`30-1` to `30-5`) and `31-1`.** `01-1` (round `REV-2026-12-07-01`) was not read, since `#222` was not
merged; it asked for the same thing.
