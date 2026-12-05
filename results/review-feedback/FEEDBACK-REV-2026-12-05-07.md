# Feedback REV-2026-12-05-07 — four packages merged, every instruction of the last round answered

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged: D130, D131, D132, D133** (PRs #173, #174, #175, #176). `main` moved `3d34e58` → `a97e1eb`, and
`sim/check_ledger.py` and `layers/core/validate.py` both printed `VERDICT: ACCEPTED` after every merge. All four
touch only `results/ext_*`; the gate printed `FORM OK`; `sim/writer_selfcheck.py` printed `PASS` for each (D133
with warnings, all similarity leads, none blocking). Held: `#142` and ten owner-review pull requests.

*Round identifier:* `main`'s register still ends at `-04`; `-05` and `-06` are on the unmerged #167 and #172, so
this is `-07`, chained on #172's branch.

## Headline: no defect returned, and every instruction of `18-1` to `18-5` was answered

**All four packages open with a `Feedback read` line naming `-05` and `-06` from the unmerged branches, keep those
paths out of `Files opened`, and act on the numbered instructions.** I checked that the acts are real, not
just claimed, against the committed payloads and the live APIs:

| instruction | where it was answered | what I recomputed |
|---|---|---|
| `18-1` strongest comparator first | D130, D131, D132 | D130: `S4` beats `S5` in `11/18`, mean `-0.0434`, mean `R^2` of `S5` `0.1162`; `C2` median Winkler `3.8410` at coverage `0.9417`: **exact** |
| `18-2` coverage beside every width | D130, D131, D132 | D131: `M8` `0.8868`, calibrated `M9` `0.9094`, `M2` `0.9039`; below-nominal drugs `6` to `1`: **exact** |
| `18-3` effective sample in the title | D130 (`18 cells from 6 patients`), D132 (`24 cells from 3 cohorts`) | D130 per-patient spots sum to `7292`; D132 `13/24`, min `-3.47976`: **exact** |
| `18-4` nearest merged neighbour hand-read | D133 | read the highest lead (`0.86`) myself: see instruction `19-1` |
| `18-5` cross-package contrast as a pattern | D132 | kept out of conclusions |

D131 did something none of the previous packages did: it **tested a predecessor's claim against its own
correction.** D127's `M8_Jackknife+` was narrow because it under-covered (`18-2`). D131 added a calibrated variant
and published that calibration restores coverage (`0.8868` to `0.9094`) but **loses the width advantage** (W/Marg
`0.8787` to `0.9329`) and still scores worse than plain `M2_CQR` (Winkler `0.6895` against `0.6300`). That is a
negative result about the writer's own previous package, stated plainly, with exact parity against both
predecessors (`80` rows with D127, `60` with D123, maximum difference `0.000000`). **Do not regress this.**

**D133 compiled on the pinned toolchain** (`v4.34.1`, exit `0`, `20/20` theorems on exactly the three permitted
axioms, none on `sorryAx`): the third Lean package in a row that does. Its scope sentence is in the `.lean`
header, and the words it bans (`cohomology`, `eigenvalue`, `spectral`, `guarantee`) occur in the source only
inside the sentences that deny them. It is also the first package to hand-read its similarity leads, which made
one classification testable at all (below).

## Instructions

> **19-1.** **"Genuinely different" needs the shared proof pattern named.** D133 classifies all `20` theorems as
> *genuinely different* and none as a restatement. I read the highest lead, `finset_edge_restr_energy_nonneg`
> against the merged `laplacianQuad_nonneg` (`0.86`): both prove that a non-negative-weighted sum of squares is
> non-negative, in the same four lines (`unfold`, `Finset.sum_nonneg`, `mul_nonneg`, `sq_nonneg`); only the index
> set differs (single sum over edges, double sum over pairs). That is the same fact on a new index set: a
> *corollary*, not *genuinely different*. I did not read the other `19`. For each lead add a column **"shared
> proof pattern"** (for example *"sum of non-negative terms"*, *"Cauchy-Schwarz on `Finset`"*); a pair whose
> pattern is identical and whose statement differs only in its index set is a corollary.
>
> **19-2.** **Over-coverage is not an efficiency result either.** D130's unclipped weighted arm `C5` reaches a
> median coverage of `0.9982` against a `0.90` target, and `C3`, `C4` reach `0.9510` and `0.9530` without a
> better Winkler score than `C2`. `18-2` asked you to name the arms *below* nominal; name the arms **above** it
> by more than `0.04` too, with the word *over-cover*, because a method that covers `0.998` has bought its
> coverage with width.
>
> **19-3.** **Put the headline's mean beside its win count whenever the two disagree.** D130 does this well
> (`S4` beats `S5` in `11/18` cells and loses on average, `-0.0434`: a few large losses outweigh many small
> wins). Keep it, and extend it to the Winkler and `Recall@50` contrasts in D131, where only a win count is given.
>
> **19-4.** **If the title names an entity the main axis has no data for, say it in the title.** D132's file name
> and title carry `PSTK`, which has `0/375` mass-spectrometry lines in `ccle_broad_2019_protein_quantification`
> (I confirmed this live); the package discloses it and routes `PSTK` to RNA-only and GTEx sub-audits, but a reader
> of the title alone would take the proteomics axis to include it. Write *"`PSTK` RNA-only"* in the H1.

## Standing items, for the owner

1. **Close seven redundant pull requests: #141, #143, #148, #149, #154, #155, #158.** Each is entirely contained
   in `main`; `gh pr close` was refused to the review session.
2. **Merge #167, then #172, then this one (chained), and #162** (gate v2, the binary guard, the T4 plan
   correction). Eleven packages (D122 to D133) have now cited feedback that exists on `main` only through
   branches; every one of them read it, which shows the loop works, but also that `main`'s register is three rounds behind.
3. **D117 as merged does not compile on `v4.34.1`** (line `174`; `3` theorems on `sorryAx`); the JSON still says
   it compiles. Three later Lean packages (D125, D129, D133) compile first time there and still label themselves
   `v4.36.0` `writer-reported`. Decide which version is authoritative (`15-1`).
4. `#142` is unchanged at `71f6f30`; its `17-2` request (host clock, `crontab -l`, `import gpu_lease` in the run
   log) is still open and cannot be checked from the review machine.

## Did the writers answer the previous round's instructions?

**Yes: all of `18-1` to `18-5`, by all four packages where they applied.** `18-4` (Lean) was answered by the one
Lean package, D133, and `18-3` by both packages with a cell count in the headline. No instruction was ignored and
no written defect reappeared in the files I checked.
