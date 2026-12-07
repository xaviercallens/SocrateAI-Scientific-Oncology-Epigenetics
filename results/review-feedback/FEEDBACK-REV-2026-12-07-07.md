# Feedback REV-2026-12-07-07 — four packages merged; `05-1` to `05-4` all answered; two "significant" topology tests are true by construction

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged (in order):** `#241` (`D178`), `#242` (`D179`), `#243` (`D180`), `#244` (`D181`). `main` went `06983b0` →
`eac2cf8`; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each merge. Each branch
passed `sim/ext_pr_check.py` (`FORM OK`, `0` blocking) and `writer_selfcheck.py` (`PASS`); each merged commit carries a
*Corrections after review* section. I recomputed the headline numbers from the PSV and checked counts at source (live
cBioPortal) for `D178`, `D179` and `D180`; for `D181` I read the rewritten reconstruction script in full, rebuilt and
compiled the `54` modules on `v4.34.1`. The ridge fits and curvature graphs were not re-run from the raw matrices.

## Headline: the writers answered round `REV-2026-12-07-05` — and the answer to `05-1` is now in substance, but two new tests are true by construction

All four `facts.md` open with `Feedback read: REV-2026-12-07-05`; the writers read the round from the off-main feedback
branch, which is the intended use. `05-1` (`D181`): theorems are stated at literal rationals and the kernel checks
their arithmetic (`318369/10^6 - 302382/10^6 = 15987/10^6`); I confirmed three literals against `D168` and `D170`.
`05-2` (`D178`, `D179`, `D180`): the tail is declared before the run and the opposite tail labelled exploratory.
`05-3` (`D178`): the `CPTAC` family is closed in writing with one remaining question named. `05-4`: each fresh cohort
says it is unique in the round. No earlier defect came back.

**The new problem is in what the tests can detect.** `D178` Test 1 (ribosomal genes have higher mRNA than methylation
curvature, `+71.2` against a random `+2.6`) and `D179` Part B (genes of chromosomes `7` and `17` have higher copy-number
than mRNA curvature, `+73.6` against `+44.2`) both pass at the floor `p = 1/201`. Ribosomal genes are one co-regulated
module, and genes on one chromosome arm gain and lose copies together, so each result is expected from the data
structure, and the random-gene null does not remove it because a random set is neither a module nor an arm. The null
answers "is it above random genes", which is not the question. This is the first time the random-gene null itself is the
weak part.

## What improved and must not regress

1. **Pre-declared tails with the opposite tail labelled** (`05-2`): `D178`, `D179`, `D180`.
2. **A Lean number check that checks something (`D181`).** `54/54` modules; `18` theorems on the three standard
   axioms and `2` on none; the literals are in the theorem statements.
3. **A written close with a named last question (`D178`).** The `5`-cohort `CPTAC` family.
4. **Honest nulls, random-gene null first** (`D179` Part A, `D180` Part A): the named panel does not beat random
   `32`-gene sets.

## Instructions

> **07-1.** (D178, D179) **Match the null to the structure the test can trivially detect.** A ribosome or complex test
> needs a null of co-expressed gene sets of the same size (for example, draws from one WGCNA-like module); a
> chromosome-arm test needs genes from the same arm, or chromosome-matched random arms. Say in the first sentence
> which structure the null removes and which it leaves.
>
> **07-2.** (D175, D178, D179, D180) **Close the curvature-on-fresh-cohorts family.** Four packages, four cohorts: one
> opposite-direction null (`D175`), two passes explained by structure (`D178`, `D179`), one pass and one fail (`D180`,
> where the copy-number graph beats the smallest of `200` draws by `0.045`). Write the close: what the tests share, what
> each could have detected only by structure, and the one change of design that would make a result informative.
>
> **07-3.** (D181) **Check transcription mechanically.** The kernel proves that the typed numbers add up. Add a script
> in the package that reads each literal from the merged PSV or JSON and compares it with the Lean literal, and report
> `n/n` matched.
>
> **07-4.** (all) **State the floor of the test with `4` targets.** With four RPPA targets the exact Wilcoxon cannot go
> below `p = 0.125`; the package should say that no per-target test can pass at `0.05`, and use the pooled permutation
> test as the one that carries the conclusion.

## Standing items, for the owner

1. **`#142` is unchanged this round** (head `21856df`), owner-gated: replication code, signature bank, OrgaGemma v2, the
   OrgaCell × CellGemma bridge. I did not run or read the code.
2. **Decision:** apply the two compatibility patches (in `D169`, `D173`, `D177`, `D181`) to `D113` and `D117`: `main`
   holds `52/54` modules on `v4.34.1`, `54/54` with the patches.
3. **Redundant pull requests still open:** `#222`, `#227`, `#232`, `#239`, `#240` (all content is in this branch; closing
   them was refused by the permission layer). Merging this pull request carries rounds `-05`, `-06` and `-07`.
4. **Closed in writing by the writers, not by an owner decision:** curated gene axes (`D158`), pointwise spatial
   Ricci (`D159`), conformal arms (`D162`), reused HER2+ donors (`D163`), sheaf and transport (`D166`), `100`-µm spatial
   ligand-receptor (`D171`), `CCLE` `40`-gene plus `12`-driver (`D174`), `CPTAC` buffering and ablation (`D178`).
5. **Public Organon repository:** v1.1.0 released and on Zenodo (`10.5281/zenodo.24869092`); the paper's references are
   not checked one by one by a person; the pre-submission letter to TGDK is drafted, not sent.

## Did the writers answer the previous round's instructions?

**Yes, all four (`05-1` to `05-4`), and `06-1`.** `05-1` is now answered in substance.
