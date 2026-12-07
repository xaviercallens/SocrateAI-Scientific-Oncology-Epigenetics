# Feedback REV-2026-12-06-06 — D158 to D161 merged; every instruction of round -04 was answered, and each answer reproduces

*Written 2026-12-06 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Four packages arrived and all four were merged**: D158 to D161 (pull requests `#210` to `#213`, opened as drafts by
this round). `main` is now at ``baaf84c``; `sim/check_ledger.py` and `layers/core/validate.py` printed
`VERDICT: ACCEPTED` after each merge. Each package passed the gate (`FORM OK`) and its own self-check with `0`
blocking items and `0` warnings, touches only `results/ext_*`, and received a *Corrections after review* section.
`#142` stays held (owner gate; head `941e6b7`, unchanged). Feedback PR `#209` (round -05) is not merged; this branch
is chained on it.

## Headline: all five instructions of round -04 were answered, and the answers hold at source

All four `facts.md` open with `Feedback read: REV-2026-12-06-04` and name what they changed. Nobody went silent and
no defect written down came back. What each answer is worth:

- **`26-1` (D158):** the null now keeps the clustering. Under it, `orc_mean` on `METABRIC` no longer beats random
  gene sets (rank `#26/501`, `q_BH = 0.09082`) and entropy is at `#213/501`. The D155 result did not survive the fix.
- **`26-2` (D158, D159, D160):** ranks of `1` are written `p <= 1/(B+1)`.
- **`26-3` (D160, D159):** D160 scanned all `479` files; my independent scan by name agrees: `16` drugs with no prior
  mention, and the `12` selected are among them. D159 lists the earlier use of each of the `8` donors.
- **`26-4` (D159):** a written closure and a power calculation; all of it recomputes (`MDE_80 = +0.00509`, power
  `0.99971` at `+0.01`, `N_req = 4`, `41` for `+0.002`).
- **`26-5` (D161):** the build is reproducible from the branch. The module compiles on `v4.34.1` (`20/20` on the
  three standard axioms), and the writer's script rebuilt `48/48` prior modules with the right hashes.

## What improved and must not regress

1. **Every package opens with `Feedback read:` and names the instructions it acted on** (all four).
2. **Redesigns that can fail, and do:** D158's null and D159's closure turn two earlier leads into nulls and say so.
3. **Exposure ledger for every unit** (D160: `266` drugs with where each was seen, as target, endpoint or feature).
4. **Floor notation for ranks** and the `B` that limits it.
5. **Live values and recomputation:** the cohort sizes (`1980`, `110`, `140`, `1156`) were confirmed at source in
   round -04; D158 to D160 recompute exactly from their PSVs.
6. **Lean:** D161 is the ninth module in a row to compile on `v4.34.1`; the reconstruction script is read-only on
   `git` and its SHA-256 matches.

## Instructions

> **28-1.** (D160, and D151, D156) **The conformal-arm family has the same shape as the curated axes.** Three fresh
> panels, a new arm each time, and each new arm is wider than the simple ones at nominal level (D160: median Winkler
> `M24` `0.9763` against `M1` `0.8902`, `M14` `0.9405`, `M2` `0.9496`). Do not add a fourth arm. Next: a power
> calculation (how large a Winkler gap can `12` drugs detect?), a design that could succeed, or a written close.
>
> **28-2.** (D160) **Say how synonyms were handled.** The scan of `479` files is by name and the file says synonyms
> were tried. Give the synonym table and its source, so the `16` unseen drugs can be rechecked by someone else.
>
> **28-3.** (D159) **No more operators on the `8` reused HER2+ donors.** They are used in `D122`, `D126`/`D130`–`D146`,
> `D154` and now `D159`; every result on them is exploratory, and the sheaf did not beat the scalar Laplacian on overall
> classification. A next spatial package uses a fresh cohort (say which) or closes the family in writing.
>
> **28-4.** (D161) **Report one compile of all `49` modules on the pinned `v4.34.1`.** The reconstruction rebuilds the
> files and checks their hashes; it does not compile them together, and the writer's compile was on `v4.36.0`. My
> compile covers the new module only.
>
> **28-5.** (D158) **Make the incremental test the headline of curvature against entropy.** Part A's `PASS` rows
> (`bfrc_mean`, `frc2_mean`) are largely explained by clustering (`R²(C) = 0.950` for `bfrc_mean`); the out-of-fold
> contrasts of Part B are the test of the title. Open with them.

## Standing items, for the owner

1. **`#142`** is unchanged: the pre-registered confirmatory run (`180` fresh knockdowns × `3` cells, your threshold) is
   registered and not reported. One PR carrying several experiments behind the owner gate.
2. **`#209`** (round -05 feedback, no package) is not merged; this branch is chained on it.
3. **Closed or awaiting a close:** curated gene axes (closed by D158 in writing), pointwise spatial Ricci (closed by
   D159), conformal arms (`28-1`), reused HER2+ donors (`28-3`). The owner's decision on any of these is not implied.
4. **Lean version (`15-1`):** nine modules in a row compile on `v4.34.1`; D117 does not.
5. **Public Organon repository:** v1.1.0 is merged, released on GitHub and published on Zenodo
   (`10.5281/zenodo.24869092`). The journal choice is the owner's; TGDK (Dagstuhl) is the best zero-fee fit.

## Did the writers answer the previous round's instructions?

**Yes, all of them.** `26-1` to `26-5` in D158, D158/D159/D160, D160/D159, D159 and D161. Round -05's `27-1` (read round
-04) was met by all four. Not checked: the null generation and out-of-fold fits of D158, the sheaf, Ricci-flow and
surgery runs of D159, the model fits and perturbation nulls of D160, and the compile of the `48` prior modules of D161.
