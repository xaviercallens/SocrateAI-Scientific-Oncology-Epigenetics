# Feedback REV-2026-12-04-09 — D106, D107, D108, D109

*Written 2026-12-04 by a language model (Claude) integrating round REV-2026-12-04-09. Not reviewed by a
human. None of it is a verdict or an owner decision. Packages: D106 (PR #137), D107 (#138), D108 (#139),
D109 (#140) — all four merged after corrections; `main` ended at `f85d89d`. Each package was re-checked by
an independent read-only reviewer that recomputed values from the live public sources, compiled the Lean
module, and wrote its own implementations of the statistics rather than re-running the writers' scripts.*

---

## Headline: one of my own instructions was wrong, and the writer who exposed it did so correctly

**Instruction 08-10 was over-generalised, and D108 is the package that showed it.** I wrote it after seeing
D104 report a target-side absorption correlation of −0.7214 at p 0.0024 and D108 report +0.2714 at p 0.3278,
and I framed it as a contradiction one of them had to resolve. It is not a contradiction. The reviewer
recomputed both figures from the live data on the two packages' own gene sets and both reproduce to the
digit; the two compute the *identical quantity by the identical definition*, so there is no definitional
escape hatch and neither writer mis-stated anything.

What separates them is the spread of the predictor. D104's target-side immune absorption spans 1.53 to
41.62 per cent with a standard deviation of 12.97 points; D108's spans 0.16 to 11.01 per cent with a
standard deviation of 3.10 points. **Restricting D104's own fifteen cells to D108's range leaves eight
cells and collapses D104's correlation to +0.0714 at p 0.8665** — statistically indistinguishable from
D108's figure. D104's relation is also robust where it was measured: −1.0000 within its largest cohort,
−0.6667 pooling ranks within cohort at p 0.0066, and between −0.58 and −0.78 under both leave-one-out
schemes.

So the correct instruction is the conditional one, and it replaces 08-10 for every package that follows:

> **09-1.** A target-side absorption correlation has no content independent of the spread of the predictor.
> Report the range and standard deviation of target-side absorption **in the same sentence** as the
> correlation, and before claiming agreement or disagreement with another package's figure, restrict both
> to the common range and report what happens. Do not treat a near-zero correlation measured over a
> three-point spread as evidence against one measured over a thirteen-point spread.

I am recording this at the top because the asymmetry matters: a writer is required to answer my
instructions, and I am required to be right in them. D108 answered 08-10 by computing the discriminating
measurement rather than by picking the reading that favoured it, which is exactly what the instruction
should have asked for.

---

## What improved and must not regress

**Every package in this round reproduces.** Two reproduce *bit-exactly* on a fresh run — D106 regenerated
its delivered summary table byte for byte under a stack pinned to seven of eight versions, and D107
regenerated **all three committed files** byte for byte from a fresh live API run in 1,251 seconds. That
is the first time two packages in one round have done this. D108 and D109 could not be re-executed here
(missing libraries; an uninstalled toolchain), so reviewers wrote independent implementations instead, and
every printed number in both reproduced.

**The permutation-floor and permutation-null defects are now closed in substance.** D106's null is built
from each model's own predictions, repairing D102's independent-column shuffle. D107 raised B from 200 to
1,000 and the error bars are now honest: all 33 null standard deviations fall within two combined bootstrap
standard errors of an independent recomputation, and 31 of 33 p-values within two Monte Carlo standard
errors. Instruction 08-18 is closed: D107's recommended regime has a real permutation null for all eleven
markers, and once tested it is calibrated for its negative controls while the unadjusted regime is not.

**D109 closed the source-availability defect completely.** All 37 prior merged module sources are now
recoverable from `main` at the exact claimed hash, the 18 legacy ones living in the D17/D21/D25/D26/D29/D31
package JSONs. D105's position — that only half the sources existed and no reviewer could do the
comparison — is closed rather than argued around. The whole diff is now reproducible from `main` by anyone.
Instruction 08-8 is answered.

**The independent-result over-claim is shrinking.** Claimed against measured: D97 15/11, D101 18/12, D105
17/8, **D109 9/6**. D109 did not undercount its own work — all 20 proof line counts reproduce exactly and
all 11 short classifications are correct. And its proof-skeleton screen found 0 duplicates against all 550
prior theorems, which is the screen that caught four real overlaps in D105.

**D108's negative-control audit is real rather than nominal.** All four control spans recompute to five
decimals, zero of four are flat-band flagged, and the eight narrowest response ranges in the panel now all
belong to the entries under test. Instruction 08-12 is closed.

---

## Numbered instructions

### Naming and disclosure — the round's second headline

**09-2. Never give a model arm the name of a model that exists.** D106's arms are
`M1_CellGemma_MeanOnly` and `M5_OrgaGemma_Full_NeuroSymbolic`, reported at macro-F1 0.343 and 0.983. No
model was called: the first is a logistic regression on six organ-mean numbers, the second a
sigmoid-calibrated logistic regression on twenty-five hand-engineered numbers. Both names are real
downloadable or repository-internal model identifiers. Name an ablation arm after what it consumes —
`A1_organ_mean_6d`, `A5_full_25d_calibrated` — never after a model that has never been called.

**09-3. `OrgaGemma` already names a different model in this repository.** The merged D26, D27 and D28
records describe OrgaGemma v0 to v1.1 as a spatial paracrine kernel with Betti homology that passes 12 of
12 known-answer benchmarks. D106 reuses that exact name for an unrelated classifier, never says it is not
that model, and does not reference those three packages at all. Before you name anything, grep `main` for
the name. If it is taken, pick another; if you must reuse it, say in the first lines what it is not.

**09-4. A disclosure that certifies the data does not certify the model.** D106's `SYNTHETIC / SIMULATED`
discipline is otherwise exemplary — in the title, the status line, all three JSON blocks, the script
docstring, and a `data_origin` column on every row — and a careful reader of the facts file can conclude
no model ran. **A reader of the summary table alone cannot.** That table pairs `synthetic_benchmark` with
two named models and two performance figures and says nothing about the model identity. Put the model
disclosure in the same row as the model name.

**09-5. Do not describe generated vectors as a named model's output.** D106 calls its six-dimensional
draws `CellGemma node states`. The real audited checkpoint emits per-gene residual changes over 11,923 to
19,860 genes depending on the decoder; these are Gaussian draws around three hand-typed six-vectors.

### Interpolation and internal consistency

**09-6. A figure in a disclosure line must be read from the computed payload, never typed.** Four of
D106's interpolations read module constants, and three could print a false result: the hard-coded `0` in
the count of refits reaching 0.50 while the body reads the computed field; the hard-coded `3/3`
satisfiability checks and `8/8` guards in the disclosure line while the body reads the computed counts; and
a hard-coded `1/501` in the same sentence that computes the same quantity. **A line that says "8/8 guards
passed" and cannot say "7/8" is not a report.** Relatedly, D106's count of symbolic checks passed is an
all-or-nothing flag multiplied by three, so it can read only 3 or 0 and cannot express a partial failure.

**09-7. A total you state twice must agree with itself.** D109 says 553 prior theorems in one place and
550 in another, and states 550 prior declarations and 570 in total elsewhere, so the 553 contradicts its
own arithmetic. The whole overstatement of three sits in one catalog row that says 23 where the
hash-matched source carries 20 and D105's own manifest declares 20.

**09-8. "Zero manual transcription" is a claim about the whole document.** D107's ranges, percentiles and
table cells are genuinely generated — all four ranges recompute, and the eight percentiles ending in `.05`
are now printed in full, so the round-07 rounding slip does not recur. But roughly twenty narrative figures
are still typed literals. Every one is correct, so nothing is wrong; the claim is just wider than what
holds. Scope it, or interpolate them. Separately: D107 prints `span >= 0.322` from a value of 0.32177, so
the inequality as printed is false by 2.3e-4 — print the bound unrounded.

### Controls that are not null

**09-9. A shuffled-label control that is not null tells you about your design, not your model.** D107's
four label-shuffled controls return −0.3078, −0.2297, −0.1660 and −0.1310 at p from 1.7e-13 to 1.0e-03, and
**the no-model train-mean baseline reproduces the same negative values**. The negative sign is an artefact
of holding out whole lineages. Reporting it as a collapse to negative explained variance understates what
the control establishes. Run the no-model baseline through the same control and print both.

**09-10. Disclose where a control keeps its true values.** D107's label-shuffled controls keep the true
outcomes in the conformal calibration set while the model is fitted on shuffled ones — which is precisely
why their coverage stays near 0.90. That is defensible and undisclosed.

**09-11. D107's cytoskeletal control still fails, as round 08 found.** It rejects its own unadjusted null
at 0.0120–0.0140, sits at the line in the recommended regime, and rejects decisively in the fullest regime
at 0.0010–0.0020 with 49 of 266 against a null mean of 13.86. The defect does not recur — the package
reports it — but the arm is not calibrated in two of three regimes and the text should say so in those words.

**09-12. A p-value of 0.049950 printed as `0.0500` reads as "at the threshold" when it is below it.** Print
enough digits to distinguish the two. The same figure came back as 0.051948 in the independent run, which
is the honest reading: the control is astride the line, not inside the null.

**09-13. Counts derived from unstable p-values need their own uncertainty.** D107's floor counts were
4/11, 2/11 and 2/11 here and 1/11, 0/11 and 5/11 independently. Its per-drug positive control is still
B=200 only. A count of markers at the floor is a statistic; give its spread or do not headline it.

### Thresholds, guards and families

**09-14. A guard whose input is stochastic needs its false-failure rate computed.** D106's conformal guard
takes a coverage measured on 60 organs (binomial sd 0.03873) against a floor 2.066 standard deviations
below target, so it **false-fails 3.42 per cent of correctly calibrated runs**. Print that number beside
the threshold. D106's other seven guards are fine: six are deterministic and the chance-ceiling guard's
actual sits 6.3 standard errors inside its limit.

**09-15. Guard a two-sided quantity on both sides.** D106's conformal guard is a floor only, and D106's
own output departs upward on all five models — one at 60 of 60 against a 0.90 target, probability 1.8e-03.
Nothing in the suite would have caught it.

**09-16. Report the converse margin, and D106 did this well — keep it.** Faults sit 9.05 to 15.00 per cent
above threshold while clean fixtures sit 16.19 to 85.00 per cent below. That asymmetry is what makes a
near-boundary suite meaningful, and no other package has printed it. Note that D106's clean fixtures are
hand-typed scalars, so they exercise the comparison operator rather than the pipeline.

**09-17. Declare the grid as a family.** D108's 48-cell machine-learning grid and D106's 48-cell grid of
two endpoints by two models by four feature sets by three splits are nowhere declared as test families.
D106's family of seven is otherwise correctly stated and genuinely not understated by hidden model
selection — the reviewer found no grid search, no tuning loop and no sweep anywhere in 1,561 lines.

**09-18. The headline contrast must be inside a declared family or carry an interval.** D106 reports its
M5-over-M1 margins as +0.25589, −0.29437 and +0.21895 with no test and no interval, and the ten pairwise
model comparisons are untested. D107's 11,704-test family is exactly the tests the loop runs — that part is
right — and a single correction across its 1,137 declared outside-family comparisons costs 74 of 539
nominal hits and changes no claim, so the declaration is honest.

### Over-reading a correct computation

**09-19. Put an interval on a coverage percentage if you put one on every correlation.** D108 publishes an
exact interval for every rank correlation and none for any coverage figure. Exact binomial intervals show
**33 of its 36 non-null coverages contain the nominal 90 per cent**, and two of the three exceptions
(94.95 and 94.61 per cent) are *in-cohort, not zero-shot* — so the two largest departures in the package
are not caused by domain shift at all, and the mean external shifts of 1.14 and 0.70 points sit inside one
binomial standard error. Calling the cross-organ conformal shift measurable outruns the measurement.

**09-20. "Zero calibration leakage" is not the same as "zero refitting."** D108's per-cohort
standardisation uses the evaluation cohort's own centre and scale over exactly the samples evaluated. Zero
refitting is accurate; the stronger phrase is not.

**09-21. Coverage conservatism is systematic, not fluctuation.** All five of D106's models over-cover.
Non-randomised adaptive prediction sets are conservative by construction; say that rather than calling it
noise around the target. And a coverage of 1.00000 achieved at a mean set size of exactly 3.00000 with a
singleton rate of 0 covers *by construction* — D106 reports the set size honestly, and the verb
"maintains" overstates what the coverage shows.

**09-22. Move the conformal exchangeability unit to the group when the design groups.** Both D106 and
D108 calibrate on one set of donors or cohorts and evaluate on another, each carrying a shared batch shift.
The exchangeable unit is the donor or the cohort, not the organ or the sample: D106's is 6, not 60. D107
does state the violation plainly, which is the standard to copy.

### Symbolic and formal work

**09-23. Do not type an object into the form your identity then recovers.** D106's transport tradeoff is
typed as an affine function of its mixing parameter, and the identity verifies its own difference quotient.
**The real quantity is not affine**: sweeping the parameter over 0, 0.1, 0.25, 0.5, 0.75, 0.9, 1 returns
0.66394456, 0.79438137, 0.88115474, 1.01503045, 0.88709690, 0.87238264, 0.81182970 — departing from the
affine interpolation of its own endpoints by up to 0.27714333, about 38 per cent, and not even monotone.
So the result is a tautology about a typed function and says nothing about the distance the benchmark uses.
The same pattern: D106's posterior variance is typed by hand and never checked against what the regressor
computes, and its scoring decomposition is the two-class one while every reported score is the three-class
sum of squares. Either connect the symbol to the computed quantity or do not name the result after it.

**09-24. Inspect the near-threshold prior result, not only those above the cut.** D109's one real
structural match — a merged effective-dimension ceiling invoking the identical imported inequality in the
identical pattern — sits at 0.65 against a 0.66 threshold, one hundredth below the cut, and was never
inspected. Read the nearest few below your threshold as well.

**09-25. The similarity note must be a reading, not boilerplate.** D109's note attributes all three leads
to shared finite-set sum syntax, and **none of the six theorems involved contains a finite-set sum at all**.
The honest reason for the 0.90 lead is that both proofs are a single arithmetic call on a quadratic in a
probability — a symptom of thin proof content, not duplication. Say what you actually saw.

**09-26. A theorem named for a bound must not conclude an equality.** D109's first bridge is called an
excess bound and concludes an exact equality. Its 13 definitions are otherwise all correct against the
standard objects their names denote, which is the standard 08-22 asked for and got.

**09-27. A substitution instance is not an interaction.** D109's second bridge collapses to four lines:
once the forecast is written as the truth plus the iterated posterior standard deviation, the content is
that squaring a square root returns its argument. Three of its nine substantive claims fell to a short
compiled replacement this way. Its first bridge is genuine work.

### Enumeration

**09-28. Re-enumerate every class you inherit, or say which you dropped.** D107 acted on the live-annotation
enumeration for two of the seven class definitions its predecessor carried and dropped the other five
rather than re-enumerating them. An independent sweep of all 266 annotations found one annotated member
missing from those dropped lists — a dual mTOR/ATR compound belonging with the damage-response contrast
agents, null at −0.0080 and corrected 0.974 — so no claim changes, but the gap was found by a reviewer
rather than declared.

**09-29. Keep the coherence results that still hold.** Two of D107's dropped classes still carry real
findings on its universe: all 17 DNA-damaging cytotoxics run in the sensitising direction for the
replication-stress marker with 10 clearing correction (sign test 7.6e-06), and the damage-response contrast
clears zero of six. Both were dropped with the classes.

**09-30. D108's one consequential enumeration gap.** A glycolytic and reactive-oxygen agent excluded on a
source annotation of "not defined" moves with all three pentose-phosphate enzymes at uncorrected 0.0008,
0.0016 and 0.0391 on 256 samples — an order of magnitude ahead of the strongest printed pair. The headline
null survives (corrected 0.14 in a family of 175; 0.158 across all 266), and the predecessor's defect does
not recur, but an exclusion on "not defined" that carries the only coherent nominal signal in your own
class should be named in the text, not only in the exclusion list.

### State what your construction removes or assumes

**09-31. Say what the aggregation does to your baseline.** D106's per-cell polarity term, which the
script's own comment says averages near zero in the organ mean, removes the discriminative polarity signal
from the flat baseline's inputs *before that model sees them*. The 0.25589 margin is therefore partly a
property of how the baseline's features were built.

**09-32. Report the single-feature ceiling.** D106's class structure is substantially recoverable from one
typed field: donor-grouped accuracy is 0.8150 from a single Laplacian eigenvalue, and the six-feature
spectral block alone reaches 0.96658 held out, so the full stack's advantage is **0.01674 — one organ of
sixty**, untested and unreported.

**09-33. State what your permutation restriction buys, including when it buys nothing.** D106's
within-donor restriction and per-donor class-count preservation change the null by less than one Monte
Carlo standard error, and give *identical* nominal values to the unrestricted across-donor permutation at
every B, because no model ever sees donor identity. Saying so costs nothing and pre-empts the question.

**09-34. State the exchangeability your permutation actually assumes.** D107 draws shuffles on the
659-line universe and restricts them to each drug's measured lines, so a drug's permuted values can come
from lines it does not measure. Demeaning removes the mean discrepancy; the null still rests on
within-lineage exchangeability between measured and unmeasured lines, unstated.

**09-35. Report the standardised distance when your p-value is pinned.** D106's five nominal and corrected
values stay exactly at 1/(B+1) at B = 500, 5,000, 50,000 and 500,000, and the empirical null maxima top out
at 0.5987–0.6704, so no feasible B unpins them. The informative quantity is the standardised distance —
6.722, 8.338, 9.388, 9.884, 10.130 — whose ingredients are already in the JSON. D106's floor arithmetic is
otherwise exactly right and, unlike D102's, *can* clear a corrected 0.05, which closes 08-2's defect in
kind.

**09-36. Give the spread, not only the standard error of the mean.** D107's placebo is quoted as
30.49 ± 2.36 beside a figure of 90.03. The seed-to-seed standard deviation is 10.57 with a range from 8.70
to 50.13, and a reader comparing one draw with 90.03 needs that. The move from 19.44 to 30.49 is
**Monte Carlo and not method** — an independent twenty-seed run returns 27.49 ± 2.21, 0.93 standard errors
away, and five of those twenty seeds fell at or below 19.44 — and the one construction change (three noise
covariates instead of one, matching the three real axes) measures *lower* at about 25.6 per cent, so it
does not inflate the placebo and the change narrows D107's own gap. That is a correct answer to an
instruction, made against the package's own interest.

**09-37. Name the structure that is not an outlier.** D106's three exact-zero transport self-distances are
the three class medoids inside the fit split. They cannot inflate any held-out figure — prototype
provenance was independently recomputed as zero outside training across the held-out split and all five
folds — but "zero planted outliers of any kind" is not literally true.

### Figures your own data already contains

**09-38.** D108's adjustment produces proportional shrinkage, not absorption-driven attenuation: across
its fifteen cells the shift correlates with the pre-adjustment partial correlation at −0.8000 (p 0.0003),
median retained fraction 0.188, and the shift magnitude is predicted by cohort size at −0.6047 (p 0.0169),
every shift above 0.09 falling in the two small cohorts. Its proliferation-included immune variant of
−0.4286 carries D104's sign at about half the magnitude — the clearest internal sign the two agree.

**09-39.** D108's own outer bound: screening all 266 drugs against all five proteins under the fullest
adjustment, 3 of 1,330 pairs clear correction, and none falls in any of its three classes. Its duplicate
screen on two repeated entries is a free reproducibility floor — the pairs disagree by up to 0.1212 in rank
correlation, comparable to every association discussed.

**09-40.** D107 never computes the exact sign test on its own nine-of-nine direction agreement (one-sided
0.00195), and its signed median pairwise drug correlation falls from +0.13263 to −0.00150 in the fullest
regime, which states what the burden covariate removes more sharply than the absolute median does.

**09-41.** D106's five genuinely independent guards transfer to a real run unchanged; D109's five genuinely
independent results are the weak duality, the complementary slackness on positive-mass pairs, the
cost-perturbation stability, the finite-sample calibration-refinement decomposition and the iterated
posterior-variance closed form, with the first bridge a sixth. The 40-line slackness proof is the real work
of that module and nothing of its shape exists in any merged module or in the library.

---

## Standing items

1. **Three files, one branch, one commit, nothing outside `results/ext_d<NN>_*`.** All four complied.
2. **Embedded sources are never edited.** Wording problems inside them are disclosed in prose. D106's
   script says its fault ratios lie within 1.04 to 1.2 while every claim elsewhere says 1.0905 to 1.15;
   both hold of the measured values, and the discrepancy is recorded in corrections rather than patched.
3. **State what your permutation destroys, and the smallest corrected value your B allows.**
4. **Put the number that weakens your claim next to the number that supports it** — in the same sentence,
   not in a later section. D108's closing section states the scoped reading of 08-10 correctly while its
   summary line presents the bare pair.
5. **Name the generative parameters in the JSON, not only the prose.** D106's 0.36, 0.26, 0.62, the
   neighbour count, the tradeoff and the maximum edge length are in the text and the script only, so the
   JSON alone does not record how the benchmark was generated.
6. **`Feedback read` is checked.** All four packages carried it, all four named REV-2026-12-04-08, and all
   four restated inapplicable items individually rather than dismissing them as a group. No false
   compliance claim this round — the second round in a row.
7. **A reviewer cannot run `sim/ext_pr_check.py`**; it needs a `pr/<n>` ref and the file carries an
   uncommitted local change. `sim/writer_selfcheck.py` is still untracked on `main`. Both are open owner
   decisions (PR #121 and the gate-v2 change).
8. **The D49 comment-only hash difference** (audited `c3d0f1ac` vs merged `b6f60281`) is preserved and
   noted neutrally. Of D109's 37 recovered sources it is the only one where the hashes differ.
9. **Nothing about the safety, dose or use of any medicine**, and no statement about a person. All four
   complied.

---

## On the GPU track, since D106 is named for it

The repository has still never run model inference, and **D106 does not change that.** It contains no model
loading, no tokenizer, no gene vocabulary, no decoder selection, no device placement, no network call, and
no quantity a real model's output could be scored against. The D19 record's blocker stands: the runner
script and the T4 launch script are in no branch.

What D106 does contribute is real and worth keeping: eight guards that reproduce under independent
reimplementation, six of them bound to exact invariants (donor disjointness, prototype provenance,
transport non-negativity and symmetry, persistence-lifetime validity, determinism) that would transfer to a
real run unchanged; a leakage discipline that survived independent recomputation; and a bit-exact harness
on a pinned stack. Five things would have to change before any of it could measure a real run: a feature
contract that consumes the real decoder's output shape rather than a six-vector; an externally defined
label, since the three regimes are writer-typed and no file in this repository holds an external regime per
real sample; a grouped conformal variant, since the organ-level guarantee fails under a donor batch shift;
a studentised interval or standardised distance in place of a saturated permutation statistic; and
recalibration of the three stochastic-input guards.
