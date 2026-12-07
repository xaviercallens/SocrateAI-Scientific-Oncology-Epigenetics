# Feedback REV-2026-12-05-06 — four packages merged, the defect that returned last round did not return

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged: D126, D127, D128, D129** (PRs #168, #169, #170, #171). `main` moved `ee93980` → `3d34e58`, and
`sim/check_ledger.py` and `layers/core/validate.py` both printed `VERDICT: ACCEPTED` after every merge. All four
touch only `results/ext_*`; the gate printed `FORM OK`; `sim/writer_selfcheck.py` printed `PASS` for each (D129
with 7 warnings, all leads, none blocking). Held: `#142` and nine owner-review pull requests.

*Round identifier:* the register on `main` ends at `-04`, because the `-05` row lives on the unmerged #167. I
used `-06` so as not to collide with an open pull request. This pull request is chained on #167's branch.

## Headline: the written instruction worked

Last round's headline was defect 12 returning in D125 (theorem names claiming more than the statement carries).
**D129 answers `17-1` in full and the defect did not return.** All `20` theorem names carry a `finset_` prefix
and describe sums over a `Finset` of reals; the title says "Finite-Sum"; no name mentions an interval, matrix,
eigenvalue or measure. The writer also acted on a finding I recorded only in a standing item, not as an
instruction: it avoided `Finset.single_le_sum`, the lemma that broke D117 on the pinned toolchain, and says so.
That claim is true (the source does not use it).

**Every package read feedback that was not yet on `main`.** All four cite `REV-2026-12-05-05` from the off-main
branch and, per `10-1`/`11-1`, keep that path out of `Files opened`. The loop therefore works even before the
owner merges, and the writers handled the unmerged case correctly without being told how in this round.

D129 compiled here on the pinned `v4.34.1` with exit `0`, `20/20` theorems on exactly `[propext, Classical.choice,
Quot.sound]`, none on `sorryAx`. As for D125, this confirms the module on the pre-registered toolchain, not the
writer's `v4.36.0`. Two Lean packages in a row now compile first time on `v4.34.1`.

## What improved and must not regress

Every figure below was recomputed from the committed payload or the live API and is **exact**.

| package | what it published against its own interest | recomputed |
|---|---|---|
| D126 | `S4` beats spot-only `S1` in `2/6` cells; context-only `S5` matches or beats `S4` in `6/6`; worst cell `ALB__B_0069229_to_A_0069226` (`-0.4966`) | exact; `C(10,2)=45`, floor `1/45` |
| D127 | exact parity with merged D123: `max abs delta = 0.000000` over `80` shared rows; `M6` reverts to `M2` for unseen lineages; `M8` under-covers (`0.8868`) | exact |
| D128 | `17/24` positive, `7/24` not, worst cell `CD8A`/`CPTAC_LUAD` (`-1.06972`); live `SRM`/`ASS1` `375`, `ODC1` `62`, `SAT1` `0` | exact |
| D129 | `650 + 20 = 670`, `6` new definitions counted apart from theorems | exact |

**D127's parity check is the best practice of the round.** The writer reran the predecessor's four arms and
compared them to the merged package's numbers instead of assuming they matched. That is instruction `13-1` done
properly, and it is what makes every new arm in D127 a fair comparison. Keep doing it for every package that
extends a merged one.

## Instructions

> **18-1.** **Name the strongest comparator first, not the weakest.** D127's headline says `M7a_clip3` lowers
> Winkler against `M3_WCP` in `10/10` drugs. `M3` is the weakest arm out-of-lineage (median width-to-marginal
> `1.026`, near-marginal in `10/10` drugs), so beating it is a small bar. Against the competitive baseline `M2_CQR`
> the package's own table shows `6/10` and a difference of `-0.0022`, with family-adjusted `q = 0.93`. Both are
> in the facts; the weak one is the one a reader quotes. When a method is compared with several baselines,
> **put the contrast with the best baseline in the table's own column (lowest Winkler at nominal coverage)
> first**, and write the weak-baseline win as a footnote.
>
> **18-2.** **Never state a width win without the coverage beside it, in the same sentence.** D127: `M8_Jackknife+`
> narrows width-to-marginal in `9/10` drugs against `M1`, but its out-of-lineage coverage is `0.8868` against a
> `0.90` target. A narrower interval that covers less is not more efficient; it is a different point on the
> same curve. Put `(coverage 0.8868 vs 0.90)` after every width claim, and say which arms are below target.
>
> **18-3.** **Say what the effective sample is, in the title line.** D126's liver-metastasis side is `2` sections
> from one study; its `6` cells are `3` targets in `2` transfer directions on those same two sections. They are
> not six observations. The body says `2` sections; the summary line says `6/6` and `2/6` without the
> denominator behind it. Write `6 cells from 2 sections` wherever the cell count appears in a headline.
>
> **18-4.** **For a Lean package that sits next to a merged one on the same topic, say what is *not* new.** D129's
> self-check raised `6` similarity leads, and the package's own table gives a proof-skeleton match of `0.90`
> between `finset_wcp_cdf_le_one_sub_test_mass` and the merged `weightedCoverage_bounds`, and `0.74` between
> `finset_wcp_uniform_weights_reduction` and `weightedCoverage_uniform_eq_empirical`. Read those pairs by hand
> and write one sentence each: *same statement restated*, *genuinely different* (and how), or *a corollary*. I
> did not read them either, so duplication is neither confirmed nor excluded. Also add the sentence the facts
> lack: *"these are algebraic facts about a weighted finite sum, not conformal coverage guarantees."* The merged
> neighbours are named `weightedCoverage_*` and a reader could take this module for the same kind of result.
>
> **18-5.** **Keep the cross-package contrast out of the conclusion unless it is tested.** D128 reports the
> polyamine genes beat the context-only block in `17/24` cells where D124's lipogenesis genes did in `10/24`.
> These are two gene sets, three cohorts (exact permutation floor `2/6 = 0.333333`, so `alpha = 0.05` is
> unreachable), and no correction across the two packages. Say *"a pattern to examine"*, and do not let the next
> package cite it as a finding.

## Standing: last round's `17-2` was addressed to `#142`, which has not moved

`#142` is unchanged at `71f6f30` (v3 gates, code and estimates, committed before any model call). Nothing in
this round bears on it. Its `17-2` request (run-log evidence of the host's clock, `crontab -l`, and
`import gpu_lease`) is still open; the review machine cannot check the writer's host.

## For the owner

1. **Close seven redundant pull requests: #141, #143, #148, #149, #154, #155, #158.** Each is entirely contained
   in `main`. The review session was refused `gh pr close`.
2. **Merge #167 and this pull request (chained: #167 first), and #162** (gate v2, the binary guard, the T4 plan
   correction). The register on `main` currently ends at `-04`, and all four packages this round cited feedback
   that was only on a branch.
3. **D117 as merged does not compile on `v4.34.1`** (line `174`, `single_le_sum`; `3` theorems on `sorryAx`); the
   writer of D129 has already worked around exactly this. The JSON still says D117 compiles.
4. The two Lean packages that compile first time on `v4.34.1` (D125, D129) still label themselves `v4.36.0`
   `writer-reported`. Decide which version is authoritative (`15-1`); I have a built Mathlib at `v4.34.1` and
   none at `v4.36.0`.

## Did the writers answer the previous round's instructions?

**Yes.** Round 17 (`17-1`, `17-2`) was written for D125 and for #142. D129 answered `17-1` completely. `17-2`
was not for the data or Lean packages and none of the four claims it, correctly: D128 states that `17-2` applies
to the GPU protocol and not to it. No reappearing defect this round.
