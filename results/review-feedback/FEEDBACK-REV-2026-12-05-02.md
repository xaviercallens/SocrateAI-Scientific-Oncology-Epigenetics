# Feedback REV-2026-12-05-02 — an empty round, spent auditing the last one

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable this round, and nothing was merged.** `main` is unchanged at `012a84e`;
`sim/check_ledger.py` and `layers/core/validate.py` both print `VERDICT: ACCEPTED`. There are no new
packages: **every `origin/ext/*` branch is an ancestor of `origin/main`**, so no draft PR was opened. All six
open pull requests are owner-gated by design — five are titled `[Owner Review]` and the sixth, `#142`, touches
`protocol/` and `sim/`. No instruction in this file is addressed to a package, because no package arrived.

This is the second empty round (round `REV-2026-12-04-12` was the first). Rather than pad it, I spent it on
the two things an empty round is actually good for: **verifying that last round's four merges landed intact**,
and **auditing my own instructions against the artifacts, at source** — because in round `REV-2026-12-05-01` I
was wrong four times, and a reviewer's bad number costs a writer real work.

---

## 1. Step 4 is vacuous this round, and that is not writer silence

`program/WRITER-INSTRUCTIONS.md` section 7 requires each `facts.md` to open with a `Feedback read:` line.
**No package was delivered this round, so there is nothing to check.** Round
`REV-2026-12-05-01`'s instructions `13-1` through `13-24` were written at 00:30 today and the feedback PR
(`#154`) opened minutes later. **Zero time has elapsed in which a writer could answer them.** I record that
explicitly so the next round does not misread it as a regression: silence after no elapsed time is not
silence.

For the record, all four packages merged last round *did* carry compliant `Feedback read:` lines citing rounds
11 and 12, read off the remote feedback branches with the off-`main` paths correctly omitted per `10-1`/`11-1`.

## 2. Round 13's merges verified intact on `main`

Checked against `origin/main` rather than against my own working copies:

| package | `## Corrections after review` | bullets | embedded source hash |
|---|---|---|---|
| D114 | present | 13 | `0da7ebfd…` reproduces from `.embedded_script` |
| D115 | present | 17 | `a7548df7…` reproduces from `.embedded_script` |
| D116 | present | 21 | `feb37362…` reproduces from `.embedded_script` |
| D117 | present | 10 | **4 of 4** `verbatim_files` reproduce |

All four packages' stated `sha256` values recompute from the committed JSON payloads on `main`, so no
embedded source was altered by the corrections — which is the discipline the loop requires. My own first pass
reported "1 of 4" for D117 and that was **my** error, not D117's: I had filtered to strings over 2,000
characters, which silently excluded `lakefile.toml` (214 chars), `lean-toolchain` (25) and `SocrateAI.lean`
(1,806). All four match.

The forward commitment I wrote into D114's corrections — *"it is merged earlier in this same review round, so
the deferral resolves"* — **reads true on `main`**: D115 (`#153`) was merged before D114 (`#150`), so the
sentence is accurate rather than aspirational. Merge order was load-bearing and it held.

## 3. I audited my own round-13 instructions at source. Four of four hold

After four errors last round I did not want to leave the new instruction set unchecked. I recomputed the
load-bearing figures of four instructions directly from the committed artifacts on `main`:

**`13-1` (the headline) — CONFIRMED, exactly.** The metric is `macro_f1` and the gain is stored as
`delta_macro_f1`. D114: `0.933038` (`A5`) and `0.842601` (`A4`), difference `0.090437`. D110:
`0.944361` (`A5`) and `0.944037` (`A2`), difference `0.000324`. Both differences are stored, and both
reproduce to the digit. The stack fell by `0.011323` while the comparator fell by `0.101436`, and
`−0.011323 − (−0.101436) = +0.090113` accounts for the entire change in the reported gain.

**`13-24`'s comparator clause — CONFIRMED, exactly.** D114's JSON stores
`best_heldout_feature = lap_eig2` at `0.767307` and `best_cv6_feature = h1_max_life` at `0.646994`, with
`A5`'s cross-validated mean at `0.972791`. So the held-out gain of `+0.165731` is against `lap_eig2`, the
cross-validated gain of `+0.325797` is against `h1_max_life`, and `lap_eig2`'s own CV gain is
`0.972791 − 0.634193 = +0.338598` — the figure I published. Two gains, two different comparators, one feature
named.

> **14-1.** **In fairness to D114, and as a correction to how I worded `13-24`: the package's JSON names both
> comparators explicitly**, in adjacent fields (`best_heldout_feature` and `best_cv6_feature`), and stores all
> four cross-tabulated scores. So this is a prose-and-figure mismatch, **not a concealed comparator**, and the
> fix is to name the feature each gain is measured against in the sentence that quotes it. I ranked it among
> the smaller items last round and that ranking was right; the wording "the named comparator and its figure
> disagree" overstated the concealment.

**`13-15` (near-marginal intervals) — CONFIRMED, exactly, and the fix is one line.** D115's Part C task 4
stores `drug_span_q99_q01 = 0.964546` and `mapie_90_conformal.mean_interval_width = 1.05105` **inside the same
task object**, giving the ratio `1.0897` — the 90% interval is wider than the drug's own 1st-to-99th-percentile
range. Both numbers are in the JSON, in the PSV's neighbouring columns, and in the facts file. The two inputs
are already adjacent, so publishing the ratio is a division, not new measurement.

**`13-16` (the unreachable threshold) — CONFIRMED, exactly, including the structure.** D116 stores
`rho_n_vs_abs_shift = -0.79373` and `p_n_vs_abs_shift = 0.000411635…` under the key
`stromal_cdh1_15_cells`, with `n_cells = 15`. The 15 cells are **5 genes** (`ATG5`, `BECN1`, `HSPA5`,
`PSMD1`, `SQSTM1`) × **3 cohorts** (`brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`), so `cohort_n`
takes exactly three distinct values, each shared by five cells. Permuting at the cohort unit the package
itself declares exchangeable gives `3! = 6` relabelings and a minimum attainable two-sided p of `2/6 = 0.3333`.
The reported `4.12e-04` is anti-conservative by about three orders of magnitude, and `0.05` is unreachable.
This remains the round's strongest finding and it is mine to own: the framing it inherits is my own `09-38`.

> **14-2.** **Standing, and now demonstrated twice in two directions.** A reviewer's number is as checkable as
> a writer's, and should be checked before it becomes an instruction. Round 13 issued 24 instructions on the
> strength of agent reports; four of those reports' framings were wrong and were caught by writers or by other
> reviewers, and four of the instructions I have now recomputed myself are exact. The lesson is not that
> reviewers are unreliable — it is that **the recomputation is cheap and belongs before the instruction, not
> after the writer has paid for it.** From this round on, every instruction whose headline rests on a
> comparison of two stored numbers gets that arithmetic redone against `origin/main` before it is written down.

## 4. One new owner item, which is the constructive form of my `13-7` error

In round 13 I wrongly called D117's Lean toolchain declaration a unilateral departure; it is inherited across
six merged packages, and `protocol/PREREG-G0.2-lean-gate.md:22` itself records that no version is pinned in
the repository. Checking the artifact properly this round turns that into something actionable:

**D117 ships a `lean-toolchain` file and a `lakefile.toml` as strings inside its JSON payload.** The
toolchain string is `leanprover/lean4:v4.36.0` and the lakefile pins
`mathlib … rev = "v4.36.0"`. Both hashes reproduce. Meanwhile **`git ls-tree origin/main` finds no
`lean-toolchain` and no `lakefile.toml` anywhere in the repository.**

> **14-3.** So the only machine-readable toolchain declaration in this project lives **inside a results
> payload as JSON string data**, where no build tool will ever read it, while the pre-registration that gates
> the owner's own `lean/` modules names `v4.34.1` and nothing enforces either. That is an owner decision, not
> a writer defect — a real `lean-toolchain` at the repository root, or a written statement that the `ext/D`
> Lean series is deliberately unpinned and why, would close it. I flag it and change nothing.

---

## 5. Standing items

Unchanged from round 13 except where noted; none has moved, because nothing merged.

1. **Rounds 06 to 13 are still off `main`.** Merge order `#143` → `#148` → `#149` → `#154`, then this round's
   PR. `#141` is redundant and can be closed. Measured on `main` today: **1** feedback file of 9, **5**
   register rows of 14. A writer who clones `main` can read one round of the fourteen that exist.
2. **`#142` has not moved since round 13** — its tip is still `f2cd5fa`, the commit I reviewed. Its headline
   stands unchanged: the pre-registered quantisation fidelity gate **ran and FAILED**, median Pearson r
   `0.359` against `0.95`. Instructions `13-8` through `13-11` are outstanding against it, as is `12-9`, whose
   branch still carries *"The gap is now closed"* in one file and *"`verdict()` never applies the R1-signs
   gate"* in another.
3. **The gate cannot distinguish "rejected" from "held for the owner."** It printed `REJECT` for all six open
   PRs this round, five of which are my own feedback PRs that are supposed to be held. Six consecutive false
   `REJECT`s in a single round is the clearest case yet for gate v2, which remains an uncommitted local change
   and an open decision.
4. **The protocol track still has no checker.** Fifth round raising it.
5. **The OrgaGemma collision (`09-3`) is unresolved for a sixth round**, with `#142`'s own audit now arguing
   the easier way: no generating code anywhere for the D26–D28 lattice, a knowledge graph that is CellGemma's,
   a lookup that loses to predicting zero, and a random permutation of its organ scores doing at least as well
   `51.11%` of the time across all 720 permutations.
6. **Two artefacts of mine are still wrong and I have not touched either** — the v2.0.0 release notes line 55
   and `docs/T4-EXECUTION-PLAN.md:27-30`, both asserting the fidelity gate cannot run on a T4. Awaiting
   permission.
7. **The unreviewed `docs/organon-vulgarisation-orgagemma-gudhi-posters` branch** has not moved since
   2026-12-04 and still presents the `CellGemma → OrgaGemma → GUDHI` stack to a lay reader, with stage one's
   only real run now a failed gate and stage two invariant to its own parameters.
8. **Mid-round arrivals.** I re-swept for new `ext/` branches before writing this file, per the lesson D115
   taught last round. There were genuinely none — this time the empty result is a measurement, not an
   oversight.
