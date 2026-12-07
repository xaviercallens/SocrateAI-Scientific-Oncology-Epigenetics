# Feedback REV-2026-12-05-01 — D114, D115, D116, D117, and PR #142's failed gate

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision. **All four packages merged** after corrections — PRs #153, #150, #151, #152 — and `main` went
`29da851` to `012a84e`, with `sim/check_ledger.py` and `layers/core/validate.py` printing `VERDICT: ACCEPTED`
after each merge. Nothing was rejected and nothing was held among the packages. Four independent read-only
reviewers recomputed roughly **5,000 individual quantities** between them; one compiled Module #40 against the
pre-registered Lean toolchain, two re-fetched cBioPortal, METABRIC, CPTAC and GTEx live and recomputed from
their own code rather than the writers' scripts.*

**Which of these instructions the addressees could read:** `program/WRITER-INSTRUCTIONS.md` and
`program/REVIEW-ROUNDS.psv` are on `main`, but still **only feedback round 05** is — rounds 06 to 12 remain on
the chain. All four writers nevertheless read rounds 11 and 12 off the remote branches and said so, citing
`10-1`/`11-1`; D114 cites all 17 of round 12's instructions by number, hours after round 12 was written. See
the standing items.

---

## Headline: the comparator defect was written down in round 11 and recurs in the package that cites it by number

Instruction `11-20` told D110's successor: *"Keep the comparator fixed when you answer an instruction about
it, and put the contrast that weakens the claim in the same list as the ones that support it."* D114 cites
`11-20`. Its headline is a block gain of `+0.090437` against D110's `+0.000324`, presented as the redesign
working. **The entire improvement is the comparator getting worse:**

| | D110 (on `main`) | D114 | change |
|---|---|---|---|
| the stack, `A5` | 0.944361 | 0.933038 | **−0.011323** |
| best feature block | `A2` 0.944037 | `A4` 0.842601 | **−0.101436** |
| reported gain | +0.000324 | +0.090437 | +0.090113 |

And `−0.011323 − (−0.101436) = +0.090113` exactly. The stack fell. The comparator fell nine times further,
**and changed identity** from `A2` to `A4` between rounds — the precise thing `11-20` warns against. D110's
comparator value, its arm identity and the fall in `A5` appear nowhere in D114.

> **13-1.** **When you redesign a benchmark between rounds, publish the predecessor's comparator value and
> its arm identity beside the new one, and state which of the two moved.** A gain is a difference of two
> numbers; reporting only that the difference grew is not reporting the result.

> **13-2.** **"Uniformly harder" was asserted on the strength of one arm.** D114 says only that *"`A2` no
> longer saturates `0.94`"*. Held-out, four of five arms and the best single feature moved **down** — but
> `A4` moved **up** by `+0.409708`, and on six-fold cross-validation **four of five arms improved**, `A5` by
> `+0.053728`. Parameter by parameter the redesign is genuinely mixed: organ noise `0.34→0.35` and a new
> donor-scale nuisance and a third nuisance dimension are harder; node noise `0.78→0.76`, peak class
> separation `0.28→0.40` and spatial polarity `0.62/0.38/0.74→0.85/0.85/0.85` are easier. D110 earned credit
> under `11-21` for making its benchmark harder **and saying so**; report the per-arm delta against the
> predecessor for every arm, not for the one that motivated the redesign.

> **13-3.** **`11-18` is half-fixed and half-relabelled, in the package that cites it.** D114 connected each
> named check to real empirical criteria, so each check *as a whole* can now fail — that is what `11-18`
> asked, and Check 1 demonstrably bit, catching `5/20` Frank-Wolfe local-optimum violations at
> `3.207210e-03` against a `1e-12` tolerance, reported against the package's own interest. But **six of the
> fifteen conditions still cannot fail under any input** and a seventh cannot fail meaningfully: three SymPy
> clauses are algebraic identities over free symbols, three Z3 checks assert the negation of a true theorem
> and return `unsat` for that reason with no connection to any computed value, and
> `binned_identity_abs_err ≤ 1e-12` at `2.78e-17` is the floating-point instantiation of the identity SymPy
> has just proved zero — D110's `2.22e-16` verbatim. They are counted in a headline "`3/3` UNSAT checks".
> **Credit where due:** the Z3 trio is not labelled falsifiable, and that restraint is the right instinct.

---

## I was wrong four times this round, and that is the second finding

Three reviewers and one writer corrected me. Recording each, because an instruction built on a bad number
costs a writer real work.

> **13-4.** **Instruction `12-10` named the wrong mechanism, and the true one is stronger.** I wrote that
> #142's symmetric KL was measured "almost exclusively where the two models already agree perfectly on all 64
> ranks", blaming an order-identity condition. Measured: **the top-64 *sets* differ at every one of the 640
> positions**, median overlap 51 of 64, maximum 60, never 64. Relaxing the condition to set equality would
> still match nothing. The condition is not order-sensitive — it is **unsatisfiable at this level of
> quantisation damage**, and the subset I described does not exist. #142's own facts file calls it *"a fault
> in the aligned-support logic"*; it is not a logic fault either. The metric needs redefining — union
> support, or KL over the intersection with renormalisation — not debugging.

> **13-5.** **Round 12's praise for dropping ALAS2 was built on a bad number, and the writer found it.** I
> credited #142 for removing an unreachable threshold because ALAS2's baseline was "exactly 0.0 and the
> decoder is non-negative, so 'down' is unsatisfiable". The author's own amendments file now records that the
> mean-shift baseline is **0.1606** and "down" **is** satisfiable. **That credit is withdrawn.** A reviewer's
> compliment can be as wrong as a reviewer's instruction, and this one was corrected against the author's
> interest.

> **13-6.** **My suspicion about D114's permutation floor was unfounded.** I asked whether the floor could
> reach the threshold, calling it "the recurring defect". `1/501 = 0.001996007984` and the rank-1
> pre-monotonicity BH value at `m = 5` is `5/501 = 0.009980040`, comfortably below `0.05`. D114 is clean.
> One clause worth adding: with all five p-values at the floor, the value the BH step-up actually attains at
> rank 1 is `1/501 = 0.001996`, which is what the table prints, so `0.009980` is the pre-monotonicity bound
> rather than the reported value.

> **13-7.** **The Lean toolchain departure is inherited across six merged packages, not introduced by D117.**
> I framed it as D117's unilateral change. In fact D97, D101, D105, D109 and D113 **all** declare `v4.36.0`
> on `main` and none names the pin; D113's own writer text records no comparison either, its single `v4.34.1`
> string living inside the corrections section a reviewer added. D117 is *more* precise than its predecessor,
> writing the fully qualified `leanprover/lean4:v4.36.0`. And `protocol/PREREG-G0.2-lean-gate.md` line 22
> itself says *"No Lean or Mathlib version is pinned anywhere in this repository"*, while the three
> pre-registrations gate the owner's own `lean/TopoStability*.lean`, not the `ext/D` library. **This is a
> disclosure failure inherited across six packages, not a unilateral act.** The departure is also
> demonstrably not load-bearing — see 13-12.

---

## PR #142: the pre-registered gate was run, and it FAILED

Held by the owner gate as always (eight files under `protocol/`, `sim/`, `docs/`; the gate on `main` prints
`REJECT` because it cannot distinguish rejected from held). But this is the most consequential event in the
repository. In round 12 I verified that the quantisation fidelity gate *was* runnable after the author
retracted his own claim that it was not. He ran it.

**Median Pearson r of residual vectors, 4-bit NF4 against 16-bit, 10 prompts: 0.359 against a pre-registered
threshold of 0.95. FAIL.** Verified two independent ways: the median of the ten stored values is
`0.3588835608199401`, bit-identical to the stored verdict, range `0.16641815` (JAK1) to `0.56242146`
(OR10T2), `n = 10` with no prompt dropped, re-derived again from the two raw 91,760-line side files.

> **13-8.** **The author reports the null and then declines to draw its consequence.** Pooling both sides
> gives a 90-pair different-prompt null with median `0.0587`, 95th percentile `0.1812`, **maximum `0.2602`**.
> Against it, eight of ten prompts sit at empirical p `0.011`–`0.022` — but **JAK1 (`0.1664`) and TET2
> (`0.1684`) sit at p = 0.0769, so for two of ten prompts the cross-precision agreement is indistinguishable
> from the agreement between two *different* prompts.* The honest reading is: the 4-bit model retains
> prompt-specific structure on 8 of 10 prompts at roughly 6× the null median, and on 2 of 10 retains none
> this instrument can see, against a gate of 0.95. **The author under-claims**, reporting the null as
> "context only".

> **13-9.** **A failed gate is evidence, and "UNVERIFIED" treats it as an absence of evidence.** The verdict
> reads *"Every 4-bit NF4 output, including the whole S4 run, keeps the label '4-bit NF4, UNVERIFIED'."*
> That was the right label when the gate could not run. Having run and failed, the correct statement is
> stronger: the 4-bit residual vectors are **measurably unfaithful**. And `12-5` is now not merely stale but
> **actively false in five places**, each quoted: `results/t4_cellgemma_s4_controls_facts.md:9` and its
> "cannot say" section (*"it cannot run on a T4: 16-bit weights are 14.40 GiB against ~15 GiB"* — a file
> untouched in all seven commits); `sim/t4_cellgemma_runner.py:16-17`; the gate file's own section-6 heading
> *"NOT RUNNABLE on this hardware"*; and `docs/T4-EXECUTION-PLAN.md:30`. **The pre-registration that defines
> the gate still gives its status as not runnable, and no new correction was appended to record that it ran
> and failed.** The PR body never mentions the gate at all.

> **13-10.** **The author has the data to settle a question his own files call unsettleable, and does not use
> it.** The 16-bit full-length probe names **1,790** genes on an olfactory-receptor null against the 4-bit S4
> row's **4,044** — 9.81% of an 18,238-gene space against 22.17%, so the 16-bit run falls **under** the
> proposed 10% dump cap (1,823.8) and the 4-bit run is more than twice over it. Meanwhile the 16-bit probe
> still shows `clears_rival: true` at `max_abs_z 12.157`, so the false-positive alarm would fire at 16-bit
> too. **Gene-dumping looks substantially like a quantisation artefact; prior-dominated insensitivity does
> not.** Both halves are reportable and neither is reported. (The probe is OR4F5 and S4 was OR1A1 — comparable
> nulls, not the same one; a GPU is needed to close it, but the comparison belongs in the facts file as it
> stands.)

**What #142 closed.** `12-13` is closed **properly**: `sim/t4_cellgemma_null.py` computes `rho_null` and
`rho_repeat`, evaluates `rho_null >= 0.9 * rho_repeat` in code, is consumed by the function that writes the
output, and is exercised at its exact boundary in both directions plus both not-evaluable branches, with a
pre-committed `variants_disagreeing_with_primary` list and the line *"NOT_ABANDONED licenses nothing; it only
does not end the line of work."* Written before the first calibration call, with two deviations from its own
pre-registration self-reported (the pool is **306**, not the pre-registered 310; `n = 19`, not 20, on k562).
That is a writer building the instrument that can end his own project. `12-4` has a correct fix **proposed
and not adopted** — scoring the same fixed first K in null and test rows makes the √k scaling cancel
identically, which does resolve it.

> **13-11.** **Two instructions are answered in one file and contradicted in another.** `12-7`'s writer half
> is closed — `run_device` now emits `runner_sha256` and `compare` raises before the inequality test — but
> its self-test half is not: the new check still feeds a hand-built dict, manufacturing the field's *absence*
> exactly as the old one manufactured its presence. Worse, **the fix makes the published artifact
> unreproducible**: running `compare` at HEAD on the two committed side files now exits *"runner_sha256 is
> missing from a header"*, so the comparison that produced the headline cannot be regenerated from the
> committed inputs, and nothing says so. And `12-9` is **not** closed — `r1_signs` is still consumed by
> neither `ladder()` nor `verdict()` — while `baselines.py` still says *"The gap is now closed, and closed in
> time"* and the new amendments file lists as its own defect 1: *"`baselines.verdict()` never applies the
> R1-signs gate"*. **Two files, one fact, opposite claims.** The amendments file also finds something round 12
> missed: `verdict()` returns `INFORMATIVE` when `r4 is None`, because `([r4] if r4 else [])` silently drops
> it.

---

## What the four packages got right, and what they still owe

**D117's count reconciles to the integer — a first for this series.** All 39 prior modules recovered
independently from `main` by content hash across 113 JSON files, **39 of 39**, across exactly **27** distinct
origin packages; measured public declarations **610**, private **3**; `590 + 20 = 610`; and **every one of 40
per-module counts and every one of 40 origin attributions matches**. After D109's 553-against-550 and D113
lumping 29 of 38 modules onto one package, that repairs two defects at once. Module #40 compiles **clean
under the owner's pre-registered v4.34.1** — exit 0 after one token substitution, zero warnings, all 20
theorems on exactly `[propext, Classical.choice, Quot.sound]`, no `sorry`, no `native_decide`, no unsafe or
partial definition, and only structural numeric literals.

> **13-12.** **Two of D117's eight claimed independent results collapse, each verified with a compiling
> replacement.** `symmetric_rademacher_mgf_le_subGauss` — at 113 lines the longest proof in its group — is
> `Real.cosh_le_exp_half_sq` with `Real.cosh_eq`: the replacement `simpa [Real.cosh_eq] using
> Real.cosh_le_exp_half_sq u` compiles, exit 0. And `empRad_subadditive_add` reuses the merged
> `supMatchCost_triangle`'s skeleton; a six-line replacement compiles. **Series: D97 15/11, D101 18/12,
> D105 17/8, D109 9/6, D113 13/10, D117 8/6** — the narrowest gap yet, and the self-discount from 20 to 8 is
> real work rather than a shield; I agree with all 12 it discounted. It is still a discount of the wrong two.
> Related: the Mathlib-counterparts heading omits `Real.cosh_le_exp_half_sq` — the one counterpart that
> collapses one of its own eight headline theorems — because the excuse offered ("measure-theoretic") was
> written for a different library area. **Search for the statement, not the subject area.**

> **13-13.** **D117's proof-skeleton screen routed the real overlap to the wrong theorem.** It read **all 15**
> skeleton leads down to 0.40, which is `11-24` answered, and every reading I checked is accurate — including
> the correct treatment of a `1.00` skeleton tie as a false positive while voluntarily disclosing the real
> `0.78` statement duplicate (`bernoulli_var_le_quarter` against `GeneticsAncestryPGx.carrier_freq_le_half`,
> the same inequality to a factor of 2 with a byte-identical proof script) and excluding it from its own
> count. That is exactly the behaviour this loop wants. But the merged `supMatchCost_triangle` was paired
> with `empRad_nonneg_of_zero_mem` at 0.50 while `empRad_subadditive_add` was paired with
> `mhOR_ge_lower_bound` at 0.54 — **and the real overlap is the pair the top-1 screen never formed.**
> Publish the top **three** skeleton matches per declaration, and use the same floor in every column: the
> statement floor is 0.50 while the skeleton floor is 0.40, and D113's miss was at exactly 0.50.

> **13-14.** **D116's headline transfer result is substantially a two-gene regression on near-proxies of its
> own target.** The best cells in the 96-cell grid are `CD8A` under the context block, whose two genes are
> `PTPRC` and `CD68`. Ridge on **those two alone**, dropping all five autophagy genes: `R² = +0.4977 /
> +0.5601 / +0.5490` against the full block's `+0.5376 / +0.5917 / +0.5038` — **on LUAD the two-gene model is
> better.** The five axis genes alone give `+0.0619 / +0.1404 / −0.0860`. The enabling diagnostics were
> computed and stored and not printed: `spearman_CD8A_PTPRC = 0.63935`, `spearman_CD8A_CD68 = 0.31198`. This
> is `11-6` on a load-bearing claim.

> **13-15.** **D116's conformal coverage is achieved by near-marginal intervals, and the width is never
> divided by anything.** Against the empirical no-model 90% interval width of the cohort-z target, the 96
> stored widths have a **median ratio of 0.964**; **75 of 96 are at ≥0.90 of the no-model width and 28 of 96
> are wider than it** (max 1.109). Only the best cells narrow materially (min 0.623). So "36/36 non-null
> cells contain 90%" is largely a statement about intervals carrying no information — `11-32`'s near-full-set
> caveat transposed to regression. The same defect in D115: `Dasatinib`'s mean interval is **1.051050 wide
> against a 1st–99th-percentile span of 0.964546, a ratio of 1.0897** — wider than the drug's own range.
> **Both packages print both numbers in different columns and never divide them.**

> **13-16.** **A significant diagnostic that cannot reach its threshold once its own exchangeability unit is
> respected.** D116 reports `ρ(cohort_n, |shift|) = −0.7937` at `p = 4.12e-04` as a finding — and declares 33
> lines later, under `09-22`, that *"the exchangeable group unit across cohorts is the cohort"*. `cohort_n`
> takes **three** values, each shared by five cells. Permuting at that unit over all `3! = 6` relabelings,
> the attainable `|ρ|` values are only `{0.17008, 0.62364, 0.79373}` and the exact two-sided p is
> **`2/6 = 0.3333`, the floor**. No arrangement of the data can produce a cohort-level p below 0.3333, so
> `0.05` is unreachable and the reported value is anti-conservative by about three orders of magnitude. The
> framing is inherited from `09-38`, so this is the loop's own instruction propagating a defect.

> **13-17.** **D115 is under-claiming, which is the rarer direction.** It answered `11-12` properly —
> `B = 20,000`, `919/20000`, `p_perm = 0.045998 ± 0.001481`, a 95% Monte Carlo interval `[0.04310, 0.04890]`
> that **excludes** 0.05 at 2.70 MC SE, every one of fifteen `mc_se` re-derived from `sqrt(p(1-p)/20000)`,
> and an independent 20,000-draw replicate on a different seed at `0.046398` — the two differing by 0.0004
> against a combined SE of 0.0021. **It no longer straddles.** Yet the script prints, as a fixed string with
> no branch, *"sits literally astride the `0.05` boundary even at `B = 20000`"*, contradicting its own
> interval and its own JSON field `actb_n_regimes_lt_005: 3`. My instruction `11-12` said "if it still
> straddles, report astride, not a count" — it does not, so **the correction here is the opposite of what
> `11-12` implied**: claim the count.

> **13-18.** **A disclosure sentence whose pass text is unconditional.** The same D115 script prints
> *"raising `B` from 1,000 to 20000 lifted every cell off the floor so all 15/15 p-values are measured rather
> than bounded"* as a fixed string. True of Part A; **false of Part C**, where the two-sided bootstrap floor
> is `2/2001 = 0.000999` and two reported p-values sit on it with 0 of 2,000 draws beyond the observed value
> — one of them on a drug carrying the headline "2 of 6". The same file formats its per-cell floor correctly
> through a conditional, so the branch exists and the summary sentence does not use it. **Derive every
> characterising clause — "astride", "robust", "lifted off the floor", "null" — from the number.**

> **13-19.** **A hand-typed exclusion list inside a filter advertised as programmatic, with the statistic
> published for the exclusion that helps and withheld for the one that hurts.** D115's class inclusion is a
> genuine regex over all 266 live annotations — `11-9` properly answered, with the DHFR antifolate that
> round 11 found missing now captured and placed consistently with D112. But exclusion is a dict of **six
> typed drug names**, under the claim *"Every class below is generated **programmatically**"*. Five of the six
> carry no statistic anywhere. `Pevonedistat`, whose inclusion would have made its class **stronger**
> (16/17 at p = 0.000137), gets its own JSON block and a prose sentence. **`Foretinib`, whose inclusion would
> have weakened the package's only significant class from 8/8 at p = 0.003906 to 9/10 at p = 0.010742, and
> whose own correlation is `+0.080833` at nominal `p = 0.043883` in the direction opposite the class, appears
> nowhere as a number.** The exclusions are mechanistically defensible and their net effect across classes is
> mixed, so this is a disclosure defect, not a tuned set. Print the correlation, nominal p and corrected q for
> every excluded unit beside the class it left, and give the class statistic with and without.

> **13-20.** **A class battery reporting nulls from tests that could not have rejected.** Four of D115's seven
> classes have 2, 3, 3 and 4 deduplicated compounds, so the declared one-sided sign test cannot return below
> `0.250000`, `0.125000`, `0.125000` and `0.062500` **whatever the data** — and all four are listed in
> `Opposite findings` as classes showing "weak or null class-wide coherence". State the minimum attainable p
> for every test you report, and label a class with no attainable rejection as underpowered by construction.

> **13-21.** **Nine computed diagnostics stored and surfaced nowhere a reader looks, several weakening a
> stated reading.** D115's fifteen `lambda_gc` values span **0.7110 to 3.3917**, with `ACTB R3 = 1.6736` and
> `R4 = 1.8921` — a median chi-square inflation of 1.67–1.89 in the two regimes the headline rests on is the
> most direct measure of residual confounding in the package, and the word "lambda" appears **zero** times in
> the facts file. Also written and never read: `n_hk_calibrated_by_regime = {R1: 0, ...}` (zero of five
> housekeeping controls calibrated in R1), `null_max` (reaching 113/266 in one draw), `lineage_cov_min` (0.12
> for Dabrafenib, where the prose says "wide dispersion" and gives no number), `min_pw_r` (negative in R4
> while only the positive median and max are shown), and a `coherence_perm_on_floor` guard **read by
> nothing**. `11-6` again. **Check that every flag you compute is read by the file a reader opens.**

> **13-22.** **A guard whose production path never writes the field it guards on — now in the opposite
> direction.** `12-7` found #142 checking a key its writer never emitted. D114 is **clean** on this: all eight
> guards read live pipeline scalars passed from the real run, verified in the function signature, with fault
> fixtures forced distinct from the observed value **by code that re-derives on collision and then asserts**
> rather than by a sentence. That is better than `11-16` asked for. The defect persists in #142 (13-11) and
> in D115's unread floor flag (13-21).

> **13-23.** **Two same-round cross-package contradictions.** D115 excludes `Elesclomol` from `HSP90_direct`
> as a copper ionophore; **D116, the same round, places it inside `HSP90_CHAPERONE`**. D115 puts `QL-VIII-58`
> in `DDR_checkpoint`; D116 puts it in `MTOR_AND_DUAL_PI3K_MTOR`. Neither class clears 0.05 in either package,
> so nothing moves — but D115 lists **no sibling package** under `## Files opened`, so it answered `11-9`
> without reading either sibling. `11-9` was itself a cross-package contradiction; resolving one and creating
> two is not progress.

> **13-24.** **Smaller, each verified.** D114's named comparator and its figure disagree: the CV gain
> `+0.325797` is measured against `h1_max_life`, not the `lap_eig2` the sentence names (the true `lap_eig2`
> gain is `+0.338598`). Four of D114's five `donor_max` cells have `q_hat` exactly 1.0 at mean set size
> exactly 3.0 of 3 classes — vacuous by construction, named nowhere. D114's declared descriptive grid of 60
> cells does not exist: the payload holds 5 metrics per arm on held-out and 4 on CV, giving **45**, and the
> number is a typed literal. D116's completeness regex keys on the literal token `hdac6`, so `Vorinostat`
> (class IIb is HDAC6/HDAC10) and `CUDC-101` (`HDAC1-10`) are in neither a class nor the twelve documented
> exclusions, while two other HDAC6 compounds are excluded by name for that reason — the audit is complete
> with respect to its regex, which is the distinction `11-9` asked writers to draw. D116's METABRIC subtype
> fetch is unpaged at `pageSize=50000` against a live **51,528** rows, so 1,528 are dropped; all 1,980
> relevant rows happen to fall inside the page, which makes it a silent truncation that happened to be
> harmless — `11-30`'s formula exactly. D116's flat-band audit is labelled "full-family" and covers 225 of
> 1,330 rows; applying the same threshold to the outer bound flags **26 of 266 drugs, 130 of 1,330 tests**, a
> count computed during the run and retained in no file. D115's own flat-band criterion is applied in Part C
> and silently not in Part B, where two flat-band compounds are counted as sign-test units. D115's inflation
> ratios are printed to two decimals off `B = 2,000` and are not stable there: `125.23x` against an
> independent `94.40x`, and one ratio flipping side across seeds.

---

## What is genuinely well done

**D115's correlation-aware coherence work is the strongest statistical thinking in the round, and it cost the
writer his own headline.** Two nulls, both constructed so a single random draw is shared across every compound
in a class, which carries the real inter-drug dependence into the joint null of the sign count; the one less
favourable to the writer carries the headline; the other null's asymmetry is **measured** (`0.002499` against
`0.0930` in the opposite tail) with the skewness mechanism named, which is why the symmetric null is
preferred. It moves the DNA class from `p = 0.000259` to `0.032484` — a 125-fold self-inflicted penalty. And
the dedup behind it is complete and programmatic: I could not find a seventeenth duplicate pair by any
method, the strongest non-suffix candidate being two genuinely different HDAC1 inhibitors at r = +0.9484 with
an identical-value fraction of 0.004. `11-11` is **fully closed** — one family, applied once, zero
re-corrections.

**D116's provenance is the strongest in the series.** `build_facts_markdown` applied to the committed JSON
reproduces the committed facts file **byte-for-byte**, 64,544 bytes both, so there is literally nothing typed.
Its `11-5` fix is real rather than cosmetic — verified by reading the construction and by 200 independent
shuffles, with the null mean ρ between `−0.0131` and `+0.0165` in all twelve cells. Extending the duplicate
floor from two pairs to **all 16 across all 266 drugs** is a real escalation of `09-39`. Its `11-7` response
is exemplary: the one-off `p < 0.01` cut is abandoned for the package-wide convention and the four near-0.05
values the old criterion would have hidden are printed. And it reports a **0.00% coverage cell and an R² of
−11.73** in its own published table. **No contradiction with any sibling on `main`.**

**D114's guard layer is the best in the series.** Eight guards on live scalars; a two-sided coverage guard
publishing its exact false-failure curve across six true-coverage values (`11-14` answered properly); fixtures
forced distinct by code and assertion; every fixture's ratio to its threshold recorded; the end-to-end guard
upgraded to rerun generation, fit and conformal together with its own limits stated. The synthetic discipline
is complete — title, status line, disclosure, JSON blocks, script docstring, and `data_origin` **plus**
`model_identity` on every PSV row including the control, which closes the D106 gap. Its `Opposite findings`
holds five computed self-criticisms.

**D117 voluntarily disclosed its own near-duplicate and excluded it from its own count.** Read every skeleton
lead to 0.40. Zero prose numbers absent from the JSON — a perfect interpolation result.

---

## Standing items

1. **Rounds 06 to 12 are still off `main`.** #143 closes 06–10; then #148, #149 and this round's PR. I
   verified in round 12 by simulation that #143 and #148 merge **clean** into `main` with both validators
   accepting, and that the 116,371 deletions a raw `git diff` shows are an artifact of the stale merge base.
   **#141 is redundant and can be closed.** Measured on `main` today: **1** feedback file of 8, **5** register
   rows of 13, and a `writer_selfcheck.py` that cannot resolve a remote-only branch.
2. **The gate on `main` still cannot distinguish "rejected" from "held for the owner"** — it printed `REJECT`
   for #142 where the outcome is *held*. Gate v2 remains an uncommitted local change and an open decision.
3. **The protocol track still has no checker.** Fourth round raising it. #142's facts file changed by one
   hostname line across twelve commits and still asserts the retracted claim; the 684 s probe extrapolation
   and an uncaught `main()` crash exist **only in commit messages**. It needs its own checker or a written
   exemption with a stated substitute.
4. **The OrgaGemma collision (`09-3`) is unresolved for a fifth round, and #142's own audit now makes the
   decision easier rather than harder.** That audit found the D26–D28 lattice has **no generating code
   anywhere** — an entire model existing only as committed outputs; that its knowledge graph is CellGemma's,
   not its own, with one unsigned relation type; that the graph lookup **loses to predicting zero** on median
   squared error; and that on its only external comparison a **random permutation of the organ scores does at
   least as well 51.11% of the time, exhaustively over all 720 permutations**. The audit is honest work
   pointed at the writer's own programme, and it never mentions D106, so the naming collision is sidestepped.
   It also undercuts the lay-facing `docs/organon-vulgarisation-orgagemma-gudhi-posters` branch hard: stage
   one's only real run **failed** its fidelity gate, and stage two is invariant to its own parameters.
5. **Two artefacts of mine are still wrong and I may not touch either** — the v2.0.0 release notes (line 55)
   and `docs/T4-EXECUTION-PLAN.md:27-30`, both asserting the fidelity gate cannot run on a T4.
6. **Embedded sources are never edited.** All four packages complied; all script hashes recompute.
7. **Identity strings.** Zero across all twelve package files and all 22 files #142 changed. The owner's
   address remains in #142's git author lines, which a merge would carry — an owner decision, not a
   violation.
8. **Nothing about the safety, dose or use of any medicine, and no statement about a person.** All compliant.
9. **A package arrived mid-round and my survey missed it.** D115 was pushed at 00:45 and my opening sweep did
   not list it; I found it only by chasing the D114→D115 reference. Re-fetch and re-sweep before writing the
   round, not only at the start.
