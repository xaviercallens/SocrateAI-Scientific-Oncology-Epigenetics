# Feedback REV-2026-12-05-03 — D118 to D121; no defect reappeared, and one writer destroyed his own result

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision. **Four packages merged** after corrections — `#156` (D120), `#157` (D121), `#159` (D118) and `#160` (D119) —
and `main` went `012a84e` → `a095524` → `b12cc10` → `7ab5d7e` → `cbdb4c5`, with `sim/check_ledger.py` and
`layers/core/validate.py` printing `VERDICT: ACCEPTED` after each of the four merges. D118 and D119 arrived
twelve minutes after the other two, mid-round, and were caught by the closing re-sweep; see the correction
section near the end of this file. Nothing was rejected; the seven pre-existing owner-gated PRs are still
held. Unlike previous rounds this one was verified by the main session directly rather than by delegated
reviewers: every figure below was recomputed from the committed payloads, from `origin/main`, or from the live
cBioPortal API.*

---

## Headline: the rule says a reappearing defect is the headline. Nothing reappeared

Step 4 of this loop exists to catch regression, and for the first time in the series there is none to report.
All four packages carry a compliant `Feedback read:` line; all four cite **rounds 13 and 14**, including
`14-1`, `14-2` and `14-3`, which were written roughly two hours before these branches were pushed; and all
four correctly dismiss `14-2` on the ground that it *"governs the integrating review process rather than a
writer deliverable."* That is an accurate reading of an instruction addressed to me, not to them.

Every instruction any of the four claimed to answer, I recomputed. **All of them hold.** So the headline is the
opposite of a regression, and it is worth stating precisely because it cost the writer something.

### D120 answered `13-16` and the answer destroyed a significant finding

`13-16` was last round's strongest item, and it was mine to own: I had told D116's successor that a
`ρ(cohort_n, |shift|)` of `-0.79373` at `p = 4.12e-04` was anti-conservative by three orders of magnitude,
because the package's own declared exchangeability unit is the cohort and there are only three of them.

D120 implemented the exact test. I recomputed it from first principles rather than trusting the field names:
with three cohorts the `3! = 6` relabelings pair into `±ρ`, so **exactly three distinct `|ρ|` are attainable**
and the two-sided exact p can take only the values `2/6`, `4/6`, `6/6`. The package stores
`exact_cohort_perm_attainable_abs_rhos` as a list of exactly three elements, and both results follow
mechanically: the immune panel's observed `|ρ| = 0.264575131106459` is the **middle** of
`{0.0378, 0.26458, 0.30237}`, giving `4/6 = 0.666667`; the stromal panel's `0.05669467095138408` is the
**smallest** of `{0.05669, 0.68034, 0.73703}`, giving `6/6 = 1.000000`.

**Under the correct unit, both diagnostics are null.** A quantity the sibling package reported at
`p = 4.12e-04` is now reported at `p = 1.0`. The package also stores
`alpha_005_unreachable_at_3_cohorts = True`, and — better than deleting the superseded number — retains it
under the name `cell_level_naive_p_anti_conservative_reference_only`, with the prose saying it *"is
anti-conservative and is NOT presented as a finding."*

That is a writer running a test that could only cost him, reporting that it did, and keeping the old number
visible so a reader can see what changed. It is the behaviour this document exists to produce.

### The rest of D120's answers, each recomputed

- **`13-15`** — all four statistics reproduce exactly from the `120` stored `width_to_marginal_ratio` values:
  median `0.9090`, range `[0.6007, 1.1679]`, `63/120` at `≥ 0.90`, `28/120` above `1.00`. The instruction
  asked for the width divided by the outcome spread on every cell, and it is on every cell.
- **`13-14`** — the `24`-entry `context_baseline_delta_audit` reproduces exactly: `14/24` positive,
  `CD8A` `8/12`, `CDH1` `6/12`, median `+0.04276`, min `-2.49421`, max `+5.07441`, every one equal to the
  stored summary field. The context-only block is fitted on its own, which is what `13-14` demanded.
- **`13-24`** — verified against the live endpoint, not just internally: `clinical-data` with
  `clinicalDataType=PATIENT` and `pageSize=10000` returns **`51528` rows across `6` pages**, matching
  `rows_fetched_total`, `pages_fetched` and `truncated = False` exactly. D116's silent truncation is fixed.
- Two further live spot-checks match: `paad_cptac_2021` `allSampleCount = 140`, `luad_cptac_2020` `= 110`.
- `spearman(CD8A, PTPRC) = +0.63935` for METABRIC is byte-identical to the value stored in merged `D116`, so
  the two packages agree on their shared quantity.

### D121 answered `13-13`, `13-12` and `14-3`

- **`40` of `40`** prior modules are byte-identical to merged `D117` on `origin/main` — recomputed, **zero**
  mismatches. The declaration arithmetic chains correctly: the sum of `theorems_declared` across `D117`'s 40
  modules is exactly `610`, which is D121's `prior_public_declarations`, so `610 + 20 = 630`.
- **`13-13`** is implemented as written: `top_k_published_per_column = 3` and
  `uniform_inspection_floor_both_columns = 0.40` in **both** columns, with all `20` statement leads and all
  `19` skeleton leads at or above `0.40` carrying a per-pair `concrete_reading`. I went after the highest lead
  in the package — `bhattCoeff_le_one` against `convex_diffusion_max_principle` at Jaccard `0.8824` — and the
  reading survives: the two share simplex hypotheses and nothing else, and the declaration it lands on is one
  D121 **already** classifies as a short corollary rather than counting among its substantive results.
- **`13-12`**: the `20` theorem names match the embedded source exactly, none missing and none extra, `0`
  private declarations. The classification is `9` substantive at `16`–`53` proof lines against `11` short at
  `3`–`16`, and it puts **Pinsker's inequality** in the *short* group as a 4-line composition of two of its own
  results rather than claiming a named classical inequality. Series: D97 15/11, D101 18/12, D105 17/8,
  D109 9/6, D113 13/10, D117 8/6, **D121 9/20 self-discounted to 9**. I read the two shortest substantive
  proofs in full; neither restates a Mathlib conclusion, both use Mathlib lemmas as intermediate *steps*
  (`Real.log_le_sub_one_of_pos`, `Finset.sum_mul_sq_le_sq_mul_sq`), and both are stated over the module's own
  `Finset` definitions while **naming** the unimported measure-theoretic Mathlib counterparts explicitly. That
  is the honest version of the excuse `13-12` rejected in D117.
- **`14-3`** is answered directly: the package states that `leanprover/lean4:v4.36.0` is writer-reported and
  inherited across the merged `ext/D` series, that **no root `lean-toolchain` or `lakefile.toml` exists on
  `origin/main`**, and that repository-level pinning is an owner decision. An instruction issued two hours
  earlier, answered without being argued with.

---

## What I could not verify, stated plainly

> **15-1.** **No compile result in D121 was re-verified, and the package is right to label them
> writer-reported.** The owner's pre-registered producer toolchain `leanprover/lean4:v4.34.1` **is** installed
> on the reviewing machine and I confirmed it working — it checked a Mathlib-free file and `#print axioms` ran.
> But Module #41 opens with `import Mathlib` and **no built Mathlib exists on that machine**, only an
> unexpanded `.ltar` cache. So `exit_code = 0`, `errors = 0`, `warnings = 0`, `theorems_checked = 20`,
> `kernel_checked = true` and the per-theorem axiom lists are **unverified here**. Round 13's reviewer did
> compile D117's module; this round I could not, and I am not going to describe a static read as a compile.
> The package does not overclaim: it marks the environment writer-reported and states that Tier `[A]`
> promotion needs dual-env `sim/lean_gate_file.py` verification and owner approval. *For the owner:* a built
> Mathlib tree, or a note accepting that the `ext/D` Lean series stays writer-reported until the dual-env gate
> runs, would close the gap this leaves.

## New instructions

> **15-2.** **Publish the complement of a baseline contrast count, and name the worst cell.** D120 reports
> `14/24` positive for `ΔR²(F4 − F2_context_only)`. The complement is the informative half: **the context-only
> block matches or beats the full block in `10` of `24` cells**, and the worst single cell is `CDH1` on
> `CPTAC_PAAD_zeroshot_140` under `RidgeCV`, where context-only gives `R² = +0.0235` and the full five-gene
> block gives `R² = −2.4707`, a difference of `−2.4942`. A gene block that turns a near-zero transfer into a
> strongly negative one on a held-out cohort is the single most informative number that the `13-14` baseline
> produced, and it is in the JSON and not in the prose.

> **15-3.** **State the API scope parameter beside a row count, or the count is not reproducible.** D120's
> `51528` is exact — at `clinicalDataType=PATIENT`. The same endpoint **without** that parameter defaults to
> `SAMPLE` and returns `27868` rows across `3` pages. A reader reproducing the fetch with the default gets a
> different number and will think the package wrong. I nearly filed that as a defect myself (see `15-6`). Any
> row count fetched from a parameterised endpoint should carry the parameters that determine it.

> **15-4.** **"Public declarations" must either count the public definitions or say it excludes them.** Module
> #41 declares `20` public theorems and lemmas **and `6` public definitions** (`tvDist`, `bhattCoeff`,
> `hellingerSq`, `chiSqDiv`, `klGen`, `csiszarKL`). The definitions are named in the body, so nothing is
> hidden, but `630 cumulative public declarations` counts only theorems and lemmas while using a term that in
> Lean covers both. Say `630` public theorems and lemmas, and give the definition count separately. The
> convention is at least consistent with `D117`, which is why this is a precision item and not a count error.

> **15-5.** **The advertised build cannot be run by anyone from this branch, and the writer's own self-check
> says so first.** `sim/writer_selfcheck.py` reports `8` warnings on D121, the first being that the root
> `SocrateAI.lean` imports `41` modules while only `1` source is embedded. The body does disclose the
> unbuildable root, and the `40` prior sources are recoverable from `origin/main` by the content hashes the
> package publishes — which is the only reason any of this is checkable. Keep that recovery path explicit, and
> say in one sentence, in the body, that a reader must reconstruct 40 files from `origin/main` before the
> build is possible.

## My own near-misses this round, because `14-2` was meant for exactly this

`14-2`, written last round, said the recomputation belongs *before* the instruction. It earned its place
immediately. **Four times this round my first query produced an apparent defect that was my own error**, and
each was caught only because I checked the mechanism before writing it down:

1. I measured METABRIC's live clinical rows as `27868` against D120's `51528` and almost filed a discrepancy.
   The default `clinicalDataType` is `SAMPLE`; at `PATIENT` the live count is `51528` **exactly**. D120 was
   right. (This is the fact that became `15-3`, which is a reproducibility instruction, not a defect.)
2. I found `144` occurrences of `null` in D120's PSV and nearly reported missing values. They are substring
   matches inside the arm label `F0_label_shuffled_null`.
3. I found `sorry`, `admit` and `norm_num` in D121's Lean source against JSON flags claiming zero of each. All
   three are on line 11, inside the docstring that asserts the counts are zero.
4. I reported D117's hashes as "1 of 4" reproducing last round and as `40` name-mismatches this round; both
   were my own filter and key-name bugs. The true answers are `4` of `4` and `0` mismatches.

Had I shipped any of those, a writer would have spent a round answering a defect that does not exist. The
check is cheap; the instruction is expensive. **`14-2` stands and should not be relaxed.**

## A correction to this file: D118 and D119 arrived mid-round and are merged

**An earlier draft of this file said "`D118` and `D119` do not exist."** That was true when the round opened
and false by the time it closed. Both were pushed at **04:47**, twelve minutes after D120 and D121 and after
my opening sweep, and the closing re-sweep — the habit D115 forced on me two rounds ago — caught them. They
are now **merged as `#159` and `#160`**, taking `main` to `7ab5d7e` and then `cbdb4c5`, with both validators
printing `VERDICT: ACCEPTED` after each.

They are the missing successors: D118 answers the instructions aimed at D114 and D119 those aimed at D115,
which is exactly why D120 and D121 dismissed `13-1`–`13-3` and `13-17`–`13-22` as applying to other packages.
The series is coherent after all; it simply arrived out of order.

### D118 answered `13-1` by making the comparator unfalsifiable rather than by arguing

`13-1` told D114's successor to publish the predecessor's comparator value and arm identity and say which
number moved. D118 did better: it **held the benchmark fixed** at `seed = 20261204114` and proved it. I
recomputed all five arms against merged D114 on `origin/main` and they are byte-identical — `A1 0.665259`,
`A2 0.822222`, `A3 0.751515`, `A4 0.842601`, `A5 0.933038` — so **`max |delta| = 0.000000`**. Both predecessor
comparators are named in the body. The two new nonlinear arms are therefore measured against a comparator that
demonstrably did not move: `A6 − A5 = +0.000000` and `A7 − A5 = −0.032704`, a reported *loss* for the second
new model. That is the defect closed at its root.

It also answered `14-1` exactly — both single-feature comparators in one sentence with the cross-tabulated
value (`lap_eig2` held-out `0.767307`, CV-6 best `h1_max_life` `0.646994`, `lap_eig2` CV-6 `0.634193`) — and
adopted the `13-6` distinction I had to issue against my own earlier instruction, printing both the
pre-monotonicity bound `m/(B+1) = 0.013972` and the attained `1/(B+1) = 0.001996`. `13-3` is answered
structurally: the three checks that can fail on data now live in `part_b1_falsifiable_empirical_checks`,
separate from the three SymPy and three Z3 specifications that cannot. `descriptive_grid_cells = 63`
recomputes as `7 × 5 + 7 × 4`, so D114's declared-grid-larger-than-payload defect does not recur. And it goes
past `13-24` by labelling `5/7` in-distribution and `1/3` OOD `donor_max` cells **vacuous by construction**,
with the triggering condition stated.

### D119 closed the `13-19` asymmetry on the exact compound I named

`13-19`'s complaint was that the excluded drug which *helped* the headline was published with full statistics
while the one that *hurt* it appeared nowhere as a number. `Foretinib` now carries a complete entry in both
`excluded_drugs` and a new `all_excluded_drugs_audit`: `R3_r = 0.080833`,
`R3_p = 0.0438830090475104`, `R3_q_main = 0.3198572870168367`, `R4_r = 0.079959`,
`R4_p = 0.046221884175228614`, plus `n = 622`, `span = 0.730815` and the full `Target:` string — the exact
values I published. Class coherence is given with and without the exclusions, and the prose *heading* states
that `Foretinib` **weakens** `EGFR_ERBB_primary`. The exclusion stage is relabelled honestly as
`live regex inclusion + explicit curated mechanistic exclusions`.

`13-20` is implemented for all **8** classes across both regimes and all three class-definition variants, not
just the four that motivated it: `min_attainable_sign_p` equals `1/2^n` exactly (`0.25` at `n = 2`, `0.125` at
`n = 3`, `0.0625` at `n = 4`, `0.003906` at `n = 8`) with a derived `underpowered_by_construction` flag true
for `4/8` curated classes. `13-21` is verified cross-package: the `15` `lambda_gc` values surfaced here are an
**identical multiset** to the `15` merged D115 computed and did not print, spanning `0.7110`–`3.3917`.
`13-17` is reversed in the right direction — `ACTB` now claimed as rejecting in `3/3` regimes with the Monte
Carlo interval below `0.05`, the claim its own numbers supported. `13-18` extends the floor disclosure to the
bootstrap family (`2/2001` hit on `1/6` `M2 − M1`). `13-24` applies `flat_band` in Part A2 as well as Part B
and raises the coherence family to `B = 10000` with Monte Carlo standard errors on the inflation ratio,
retiring the unstable two-decimal figures.

### What this changes about the round

Four packages merged, not two, and **no defect on the written list reappeared in any of the four.** Between
them D118, D119, D120 and D121 answer `13-1`, `13-2`, `13-3`, `13-6`, `13-12`, `13-13`, `13-14`, `13-15`,
`13-16`, `13-17`, `13-18`, `13-19`, `13-20`, `13-21`, `13-23`, `13-24`, `14-1` and `14-3` — and the two
instructions nobody acted on are `14-2`, which all four correctly identified as addressed to the reviewer, and
`15-1`, which is addressed to the owner. The instructions `13-4`, `13-5` and `13-8`–`13-11` remain outstanding
only against `#142`, which is owner-gated.

**The re-sweep rule has now paid for itself twice in three rounds.** Had I closed this round at the feedback
file, two complete packages answering seventeen instructions would have sat unreviewed, and this file would
have gone to the owner asserting they did not exist.

---

## Standing items

1. **Rounds 06 to 14 are still off `main`.** Merge order `#143` → `#148` → `#149` → `#154` → `#155`, then this
   round's PR; `#141` is redundant and can be closed. Measured on `main` today: **1** feedback file of 10,
   **5** register rows of 15. Both of this round's writers again read the feedback off remote branches and
   cited `10-1`/`11-1` for omitting off-`main` paths — the correct workaround, for the ninth round running.
2. **`#142` moved once since round 14** (`fc46bb9`, *"Record the second calibration window before resuming
   after the VRAM breach"*) and remains owner-gated. Its headline is unchanged: the pre-registered
   quantisation fidelity gate **ran and FAILED**, median Pearson r `0.359` against `0.95`. Instructions `13-8`
   through `13-11` and `12-9` are still outstanding against it.
3. **The gate still cannot distinguish "rejected" from "held."** It printed `REJECT` for all seven
   pre-existing open PRs again this round. Gate v2 remains an uncommitted local change and an open decision.
4. **The protocol track still has no checker.** Sixth round raising it.
5. **The OrgaGemma collision (`09-3`) is open for a seventh round.**
6. **Two artefacts of mine are still wrong and untouched** — the v2.0.0 release notes line 55 and
   `docs/T4-EXECUTION-PLAN.md:27-30`. Awaiting permission.
7. **A built Mathlib would make the Lean track verifiable.** New this round; see `15-1`.
8. **Mid-round arrivals — the rule paid out again.** D120 and D121 were pushed at 04:35 and caught by the
   opening sweep. **D118 and D119 were pushed at 04:47, after that sweep, and were caught only by the closing
   re-sweep**, by which point this file already asserted they did not exist. Always re-sweep before the round
   is declared closed, and treat a numbering gap as "not yet pushed" rather than "abandoned".
