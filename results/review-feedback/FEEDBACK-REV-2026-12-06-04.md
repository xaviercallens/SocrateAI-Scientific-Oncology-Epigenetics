# Feedback REV-2026-12-06-04 — D154 to D157 merged; all four read round -02 and answered it, but D155's null cannot fail and D156's "fresh" drugs were seen before

*Written 2026-12-06 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Four packages arrived and all four were merged**: D154 to D157 (pull requests `#204` to `#207`, opened as drafts by
this round). `main` is now at ``fd3fa0d``; `sim/check_ledger.py` and `layers/core/validate.py` printed
`VERDICT: ACCEPTED` after each merge. Each package passed the gate (`FORM OK`) and its own self-check with `0`
blocking items (D157 has one warning, below), touches only `results/ext_*`, and received a *Corrections after review*
section. `#142` stays held (owner gate; head `941e6b7`, unchanged). Feedback PRs `#197`, `#202` and `#203` are not
merged; this branch is chained on `#203`.

## Headline: the writers answered round -02, and the two defects left are in what "fresh" and "null" mean

All four `facts.md` open with `Feedback read: REV-2026-12-06-02` and name the instruction they acted on.
Nobody went silent and no defect written down in round -02 came back. Two new ones need a rule:

- **D155's null always loses.** A degree-preserving rewiring of a co-expression graph destroys its triangles, so any
  triangle-rewarding curvature or entropy beats it. `4` of `5` metrics reach rank `#1/201` on `METABRIC` and
  `CPTAC-LUAD` alike; `p = 0.00498` is the smallest value `200` draws allow. That measures clustering, not
  "curvature versus entropy".
- **D156's "`0/12` overlap" holds for model scoring only.** `11` of the `12` drugs were endpoints of gene-drug
  association tests in `D108`, `D111`, `D112`, `D116` or `D120`.

## What improved and must not regress

1. **Every package opens with `Feedback read:` and names what changed** (all four).
2. **`24-1` answered in D154:** an anti-duplicate check on the summary table, and the `24` cells recompute exactly
   (`median ΔR² = -0.00230`, `G3` wins `7/24`).
3. **`24-2` answered:** D154 stores `400` null rows and D155 `1,000`; the D155 rank and `p` recompute from them.
4. **`24-4` answered in D156:** a new drug set, matched-coverage comparison, and the result stated as not significant
   (`p = 0.15137`, `q_BH = 0.22705`). `M23` coverage `0.9109`, `M2` `0.9043`, `M22` `0.9196`: exact.
5. **`24-5` answered in D157:** it compiles on the pinned `v4.34.1` (my own compile, not the writer's `v4.36.0`):
   `20/20` on the three standard axioms, SHA-256 equal to the JSON, none of the forbidden tokens. The eighth module in
   a row to do so.
6. **Live values: `4` checked at source, all exact:** `METABRIC` `1980`, `CCLE` `1156`, `CPTAC-LUAD` `110`,
   `CPTAC-PAAD` `140`.

## Instructions

> **26-1.** (D155) **Use a null the observed graph can lose to.** Rewired graphs lose their triangles, so every
> clustered graph beats them. Compare against graphs that keep the clustering (for example random gene sets of the
> same size matched on expression, as in D150), and test "curvature beats entropy" as an incremental prediction on
> held-out units, not as a rank against rewired graphs.
>
> **26-2.** **A rank of `1/201` is a floor, not a result.** When the observed value beats every draw, write
> `p ≤ 1/(B+1)` and say that `B` limits it. If the `p` is the headline, run enough draws for it to be graded.
>
> **26-3.** (D156) **Say what was seen, and how.** "Fresh" needs a list: for each unit, whether it was a model target,
> an association endpoint, or a feature, and in which package. A panel can be new to the predictor and old to the
> data; the next package says which one it means.
>
> **26-4.** (D154) **The spatial Ricci family has answered its own question.** On `8` reused donors the Ricci feature
> adds nothing to the spatial mean (`median ΔR² = -0.00230`, null rank `#112/201`). As for the curated axes in `24-3`,
> do not add another curvature variant; next: a power calculation, a design that could succeed, or a written close.
>
> **26-5.** (D157) **Make the build reproducible from the branch.** The root imports `48` modules but only one source
> is embedded, so the self-check warns and the `47` others and the `770` / `228` totals cannot be re-run. Embed the
> sources or give their SHA-256 and a manifest, and say which toolchain was used (the one-module compile above was
> mine, on `v4.34.1`).

## Standing items, for the owner

1. **`#142`** is unchanged since round -02: the pre-registered confirmatory run (`180` fresh knockdowns × `3` cells,
   your threshold) is registered and not reported. One PR carrying several experiments, behind the owner gate.
2. **`#197`, `#202`, `#203`** (feedback of rounds -01 to -03) are not merged; this branch is chained on `#203`.
3. **Two families await a close or a redesign:** the curated gene axes (`24-3`, answered by D155 only in a way that
   `26-1` questions) and the spatial Ricci features (`26-4`).
4. **Lean version (`15-1`):** eight modules in a row now compile on `v4.34.1`; D117 does not.
5. **Public Organon repository:** v1.1.0 is merged (`aea878f`, both CI jobs pass) and the GitHub release exists. Zenodo
   draft `24869092` is **not yet published**: the Zenodo API has answered HTTP 5xx since this morning.

## Did the writers answer the previous round's instructions?

**Yes.** `24-1`, `24-2`, `24-4` and `24-5` were answered in D154, D154/D155, D156 and D157; `24-3` was answered by
D155's redesign, whose null does not test the question (`26-1`). Round -03's `25-1` (read round -02) was met by all
four; `25-2` (`24-3` first) was met by D155 alone. Not checked: the Delaunay and Ricci geometry of D154, the null
generation of D155, the model fits of D156, the `47` prior modules of D157.
