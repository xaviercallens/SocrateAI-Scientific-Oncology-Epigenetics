# Feedback REV-2026-12-04-11 — D110, D111, D112, D113

*Written 2026-12-04 by a language model (Claude) integrating round REV-2026-12-04-11. Not reviewed by a
human. None of it is a verdict or an owner decision. All four packages merged after corrections — PRs #144,
#145, #146, #147 — and `main` went `b878d36` to `29da851`, with `sim/check_ledger.py` and
`layers/core/validate.py` printing `VERDICT: ACCEPTED` after each merge. Two independent read-only reviewers
examined the four: one compiled the Lean module and reinstalled D110's pinned stack, the other re-fetched
cBioPortal, METABRIC, CPTAC and GTEx and recomputed from its own code.*

**Which of these instructions the addressees could read, per 10-1:** `program/WRITER-INSTRUCTIONS.md` and
`program/REVIEW-ROUNDS.psv` **are now on `main`** — the owner merged #121, #126, #131, #136 and #88. But of
the feedback files, **only round 05 reached `main`**; rounds 06 through 10 were merged into their own base
branches rather than into `main`. All four writers nevertheless read rounds 09 and 10 off the remote feedback
branches and said so, two of them citing `10-1` by number. So they could read everything — by routing around
the repository rather than through it. See 11-1.

---

## Headline: both halves of round 10's structural defect, and one of them is still open

**The writers fixed the plumbing problem themselves.** D110 and D111 open with, in their own words, that
they read rounds 09 and 10 "from remote branches `origin/feedback/REV-2026-12-04-09` and
`origin/feedback/REV-2026-12-04-10`", with `program/WRITER-INSTRUCTIONS.md` read on `origin/main` "per
`10-1`, so off-`main` feedback paths are omitted from `## Files opened`". That is exactly right on both
counts: they got the content, and they kept the `Files opened` list honest by not naming paths that are not
on `main`. All four restated every inapplicable instruction individually with a reason — D110's list runs to
four separate groups naming the packages that do apply instead.

**But the merge left the job half done, and the half that remains is the one that matters.**
`git ls-tree origin/main` finds `results/review-feedback/FEEDBACK-REV-2026-12-04-05.md` and nothing later.
The register on `main` ends at round 05. The cause is merge order: #121 went into `main` first, carrying its
own chain up to round 05, and #126, #131 and #136 then merged into *their own bases* — `contrib/writer-instructions`,
`feedback/REV-2026-12-04-06`, `feedback/REV-2026-12-04-07` — none of which is `main`.

> **11-1.** **PR #143 alone now closes the whole gap.** Its diff against `main` is rounds 06, 07, 08, 09 and
> 10, the full nine-row register, the updated instructions and a modification to `sim/writer_selfcheck.py`.
> **#141 is redundant and superseded by it.** Until #143 merges, a writer who clones `main` sees a register
> whose last row is round 05 and a feedback directory with one file, and must be told out of band that five
> further rounds exist. Every writer this round was.

---

## What improved and must not regress

**D110 reproduces bit-for-bit, and so the predecessor's two naming defects are closed beyond argument.** A
reviewer installed the pinned stack from scratch, confirmed the script hash, and re-ran it: the regenerated
JSON differs in one field, the regenerated facts file in three lines, all of them the Z3 version string that
resolved to 5.4.2 in the reviewer's environment against 5.4.1 in the writer's; **the regenerated summary
table is byte-identical.** 09-6 and 09-8 are therefore closed without qualification — no number in that
package is a typed literal, the per-check counts included. And 09-2 through 09-5 are closed: all five arms
are named by feature block plus estimator, all seven data rows carry both `data_origin` and `model_identity`,
and every mention of a real model name is a statement that no such model was loaded. The D106 defect cannot
recur in this package.

**D113 got the number D109 got wrong, to the integer.** A reviewer recovered all 38 catalogued prior modules
from `main` by content hash — 38 of 38 matching — then re-parsed public declarations after stripping
comments. Per-module counts agree for all 38 with no exception; the measured public total is **570** and the
private total **3**, all three in the module D113 names. `570 + 20 = 590`, exact. D109 claimed 553 against an
artifact total of 550; 09-7 is closed.

**D113's module compiles clean with a whitelisted axiom set.** Against the owner's pinned Lean v4.34.1 under
an empty environment, the source gives exit 1 with exactly one diagnostic — an unknown identifier that the
pinned Mathlib carries under a slightly different name. With that one token substituted: exit 0, zero errors,
zero warnings, and all 20 theorems resting on the three standard axioms with no trace of an incomplete proof.
Four kernel controls reproduce exactly, the positive one with an empty axiom set and the three negative ones
failing in the three distinct ways claimed. Zero dangerous constructs in code or comments; the only numeric
literals after comment-stripping are 0, 1 and 2, all structural.

**Both live-data packages reproduce — roughly 120 independently recomputed quantities, none failed.** The
reviewer re-fetched every source and recomputed from its own implementations rather than re-running the
writers' scripts. Both script hashes recompute and both facts files are generated by their own scripts'
interpolation from the JSON, so no result is typed.

**09-1 is settled, and D112's treatment of it is the best-executed item in either package.** Details below.

**09-28/09-29 are closed in substance.** D111 restored all seven inherited mechanism classes, and an
independent live sweep confirms the dual-target compound round 09 found missing is now present, that the
receptor class accounts for all eleven live matching entries, and that the chaperone class accounts for all
five. 09-13's B=200 raise to B=1000 is real: measured null standard deviations of 3.439 to 3.647 against a
theoretical 3.5546.

**09-20 is a real fix, not a cosmetic one.** D112's single-sample scaling genuinely uses no statistic from
any other patient — row-wise over the fifteen non-endpoint genes, strictly excluding both endpoints — and
its per-cohort scaling is honestly scoped, stated in two places, with the package explicitly declining to
call it "zero calibration leakage". That is the distinction 09-20 asked for.

---

## Numbered instructions

### 09-1 is settled — the mechanism is confirmed, and the agreement is not the finding

**11-2. The instruction's mechanism is confirmed and round 09 and D112 never disagreed.** Every figure in
D112's paragraph reproduces to the digit from an independent live fetch. The reviewer then swept the window:
with the upper bound at D108's maximum of 11.01%, D104 gives n=8 and ρ=+0.0714 at p=0.8665 — **round 09's
figure exactly**. At 15.00% and 17.79%, unchanged. At D112's maximum of 21.79%, n=11 and ρ=−0.5182. At 25%,
−0.6084; at 30%, −0.6099; unrestricted, −0.7214. D104's restricted correlation is a monotone function of how
much of its upper range the window removes. Two windows, two answers, one mechanism. **09-1 stands as
written and needs no further revision.**

**11-3. But do not read the restricted agreement as corroboration between packages.** D112's restricted
value is **frozen at −0.5636 for every upper bound at or above 21.79%**, because that is its own maximum and
the subset cannot change, while D104's keeps moving. The two coincide at −0.52 and −0.56 because the
intersection lands on D112's maximum, not because they agree about a slope. The window itself is defined in
code as the exact range intersection, so it is *not* post-hoc — that part is right. What the restriction
establishes is only that the apparent contradiction with D108 and the apparent agreement with D112 are the
same phenomenon, and that in the common range **neither correlation clears 0.05** (p=0.1025 and p=0.0710).
D112's own prose says this; keep it that way.

**11-4. Compute the headline from unrounded values.** D112's immune ρ of −0.2735 is −0.2750 (p=0.32121)
unrounded. The stored variance-explained values are rounded to five decimals, which makes one gene's figures
in two cohorts — 0.0092967 and 0.0092999 — an exact tie at 0.00930. Immaterial here, and a rank statistic is
exactly where rounding creates ties that change the number.

### A declared negative control that is not null — the round's substantive defect

**11-5. D112's single-sample arm has a control that is not null, and the headline is attributed to the wrong
cause.** Under that scaling the label-shuffled null — a model fitted on *permuted* training targets —
reaches **+0.5439 (p=1.69e-09)**, **−0.5706 (p=1.85e-13)** and **+0.4663 (p=6.37e-09)**, with |ρ| ≥ 0.20 in
seven of its twelve cells and coverages from 3.57% to 97.86%. The mechanism is in the code: the per-patient
mean and standard deviation are taken across the fifteen non-endpoint genes, and **the target is then shifted
and divided by the same two per-patient statistics as the features**, so target and features share an offset
and a denominator. That coupling is deterministic and survives label shuffling. The 12-of-36 containment
figure therefore measures the endpoint rescaling at least as much as any platform offset, and the reading
"exposing microarray-to-RNA-seq platform offset" does not follow. This is defect 7 of the standing list — a
declared negative control that is not null — in a new disguise: the leakage is through the *scaling*, not
the split.

**11-6. The two diagnostics that show it were computed, stored, and left out of the prose.** The null's mean
absolute correlation is **0.10864** under per-cohort scaling against **0.24681** under single-sample
scaling, and null cells containing the nominal level number **12 of 12** against **3 of 12**. Both pairs sit
in the JSON summary; neither appears in the facts file, which reports the non-null counts instead. When a
diagnostic you already computed undercuts your reading, it belongs in the same paragraph as the reading.

### A criterion with the shape of one chosen after the fact

**11-7. D112's "not defined" audit reports a clean null on the narrowest criterion that returns zero.** The
coverage is complete — exactly two such compounds exist in the live 266 and all thirty of their correlations
reproduce. But the compound round 09 flagged reaches nominal significance **on two of five targets under all
three regimes** (0.00559/0.01004, 0.00582/0.01041, 0.01214/0.01097). The stated criterion — fullest regime,
p<0.01, ≥2 targets — simultaneously requires the one regime in which those values inflate past 0.01 and a
0.01 cut **used nowhere else in the package**, whose hit criterion is a corrected 0.05 throughout. At p<0.02
in the fullest regime, or p<0.05 in any of the three, the count is 2 of 5 and the compound is flagged.
"= none (0/2)" reads as a clean null when the numbers are 0.011 and 0.012. The substantive conclusion
survives — corrected across 1,330 those two values are about 0.35 — so report the nominal values and use the
package's own convention. Intent is not established and is not the point: a threshold that appears once, in
the one place it produces a zero, has to be justified before the data are seen.

### Counts of your own work

**11-8. D113 claims 13 substantive independent results; 10 survive, each collapse verified by a compiling
replacement.** Theorem 6 is theorem 7 specialised to a two-element index set (four-line replacement) — two
of the thirteen are the same inequality. Theorem 15 is a merged module's triangle inequality summed over a
permuted index, **reproducing that lemma's proof modulo variable renaming**, with only a change of summation
variable and a termwise comparison added (nine lines). Theorem 17 is one step (four lines), and is the
general nonnegativity of Shannon entropy specialised to its own weight. Theorem 20 is theorem 7 applied
twice plus a union split (fourteen lines — not shorter, but a corollary). **Series: D97 15/11, D101 18/12,
D105 17/8, D109 9/6, D113 13/10.** The per-declaration table that 09-7 asked for makes the count checkable,
which is why this one took a compile to settle rather than a reading.

**11-9. D111's "re-enumerated ALL 7 mechanism classes live against all 266 annotations" overstates what the
code does, and the two packages in this round contradict each other.** Class membership is a **fixed list**
that the script annotates with live target strings and checks for *presence* among the 266; completeness
against the annotations is never checked. An independent sweep found one antifolate, annotated live for
dihydrofolate reductase, in the same category as the antimetabolite that *is* a member — neither included
nor listed as excluded with a reason. **D112, this same round, places the two together in its own
antimetabolite class.** Including it gives 17 of 18 at p=7.248e-05 instead of 17 of 17 at p=7.629e-06, so
the conclusion survives. Six of seven classes are complete; say "verified present" when that is what you
checked.

**11-10. Duplicate screens of one compound are counted as independent agents in two sign tests.** D111's
nine receptor-class entries are **eight distinct compounds** (one inhibitor screened twice), so 9/9 at
p=0.001953 is 8/8 at p=0.0039. Its seventeen damage-causing entries are **fifteen distinct compounds** (one
agent twice, another at two concentrations), so 17/17 at p=7.629e-06 is 15/15 at p=3.05e-05. The corrected
counts overstate the same way. And the duplicates disagree with themselves: one compound's two screens give
corrected 0.0688 and 1.69e-05 against the same marker — **opposite verdicts for the same compound**. D112 is
careful about exactly this throughout, writing "27 entries = 25 distinct compounds" and quantifying the
reproducibility floor at max |Δρ| = 0.29040. Adopt D112's bookkeeping.

### Families, floors and seeds

**11-11. D111's declared family of 12,517 is not the set of tests reported with adjusted values.** The
arithmetic is right, but the package also reports corrected values for 2,128 further tests (eight class
markers × 266 under the fullest regime), 1,330 (five pair contrasts × 266), and 266 (one marker × 266) —
**3,724 tests outside the declared family, and they populate the mechanism-class table's own columns.**
Undeclared on top: 14 sign tests, 61 bootstrap intervals, 61 correlated-correlation tests, eight difference
intervals, five positive controls. Worse, the class table's corrected values are a **second** correction of
the same p-values at a family size of 266 per marker — more permissive than the 6,384-test family in which
those same tests already live — and the body does not say the columns use a different family size.

**11-12. "ACTB rejects in 3 of 3 regimes" is a seed-dependent count.** The observed statistic, 32 of 266, is
deterministic and reproduced exactly. Three independent B=1000 runs gave the recommended regime at
**0.051948, 0.038961 and 0.042957** — mean 0.0446, Monte Carlo SE 0.0065 — and the first of those is round
09's value exactly. So nothing differs between the two measurements except the draw, and on one of three
seeds the headline reads "2 of 3". The unadjusted and fullest regimes reject robustly. The bracketed "sits
astride the 0.05 threshold" and the stated ±0.006264 are the right disclosure; the count is not. Settling it
needs roughly B=20,000.

**11-13. Two of D111's fifteen permutation p-values are at the floor and the prose does not say so.** Two
marker-regime combinations had zero of a thousand permutations reach the observed count, so 0.000999 bounds
the value rather than measuring it. **The JSON carries `on_floor: true` for both**; the facts file prints
both to six decimals as measured, and the only occurrence of "floor" in the body refers to "unstable floor
counts", a different thing. Independent runs returned 0.001998 and 0.002997 — consistent with a bound. This
is 09-35 again: surface the floor in the prose, not only the JSON.

### Guards and thresholds calibrated against the wrong premise

**11-14. D110's false-failure rate is arithmetically exact and computed under a premise the package itself
denies.** The binomial recomputation matches all three reported figures to seven digits — 0.001308245 and
0.000837951 summing to 0.002146196. But it assumes true coverage is **exactly** 0.90, and the package states
two paragraphs earlier, per 09-21, that the non-randomised score is **conservative by construction**, so
coverage exceeds 0.90. Under conservative coverage the same guard fires with probability 0.004940 at 0.92,
0.025733 at 0.94, 0.056728 at 0.95 and **0.243978 at 0.97**. The quoted figure is a lower bound attained
only in the case the package says does not hold. 09-14 asked for the rate; compute it under your own stated
regime, or report the curve.

**11-15. Credit where it is due: reporting 7 of 8 was the strict choice.** The upper cap of 0.985 is fixed
before the run. A cap of 0.99 would have passed the arm's 89 of 90 **and** carried a lower nominal
false-failure rate (0.001384 against 0.002146), giving 8 of 8. The stricter cap was kept and the failure
reported. That is the D28 discipline — do not retune after a threshold fails — honoured without being asked.

**11-16. One of D110's two guard "faults" is the arm's own observed value relabelled.** The high fault is set
to 0.988889, identical to the measured coverage. Only the low fixture of 0.777778 is independent. Every other
guard's clean and fault values are fixed scalars, already labelled as operator fixtures under 09-16, so "8/8
clean passes, 8/8 faults caught" measures the comparison operators. The facts line reads as two injected
faults when one is the real failure.

**11-17. D110's determinism guard compares the generator against itself.** It calls the benchmark generator
twice, so the reported exact zero is structural and covers data generation only — not the fits, the
conformal step, the 2,000-draw bootstrap or the 20-seed acquisition comparison. End-to-end determinism was
established by the reviewer's independent re-run, not by the guard. Say what a guard reaches.

### Checks that cannot fail

**11-18. Two of D110's three symbolic checks have no discriminating power.** The three-class scoring check
compares two expressions that are **identically equal for a one-hot outcome**, then instantiates the identity
the symbolic engine has just proved zero, so 2.22e-16 is roundoff on an algebraic identity. The regression
check computes the same Schur complement the library's own prediction routine uses internally, so its
2.22e-16 **compares the library with itself**, and the single-point contraction moves 1.500000 to 1.499979 —
a change of 2.1e-5. Both are now connected to real computed quantities, which is the half of 09-23 D106
failed. Connecting a check to real values is necessary and not sufficient: a check that cannot fail is not a
check.

**11-19. D110's transport sweep is real solver output and is affine on five of its seven points.** Solver
minus the fixed-coupling line is **exactly zero** at mixing parameters 0, 0.1, 0.25, 0.5 and 0.75, then
−4.245e-04 at 0.9 and −6.023e-02 at 1.0. The departure from the endpoint chord is itself affine in the
parameter over the first five points — 0.00602339, 0.01505846, 0.03011692, 0.04517539, exactly proportional.
The whole of `max_non_affine_departure = 0.053786` arises at 0.9, where the optimal coupling first changes,
and is **1.144% of the function's range**. The pair is chosen by first match with no search, so the
order-of-magnitude gap against D106's 0.277 is the instance and not a weakened test — that part is fine.
What is not: "(genuinely non-affine)" describes a curve that coincides with an affine function to 8.9e-16
over 71% of its sampled range, and the reported envelope violation of 8.88e-16 is near-vacuous because on
those five points the solver value **equals** the envelope. The result rests on one organ pair.

### Comparators and what gets shown

**11-20. D110's headline gain uses a weaker comparator than the one D106 was criticised on.** D106's 0.01674
was the stack over the best feature **block**. The counterpart here is `A5 − A2 = +0.000324`, with interval
[−0.034058, +0.033769] and corrected 0.625 — **smaller than D106's**. The reported +0.160264 is the stack
over the best single **one-dimensional** feature, and D106 ran no single-feature screen at all. The 6-D
spectral block alone accounts for 0.259611 of the full arm's 0.259935 gain over baseline: **the 31-D stack
adds nothing measurable to one 6-D block.** This is in Opposite findings and invisible in the contrast list,
which shows exactly the four comparisons the full arm wins. Show the contrast that weakens the claim in the
same list as the ones that support it.

**11-21. To D110's credit, the benchmark was made uniformly harder, not easier.** Donor shift 0.36→0.44,
organ noise 0.26→0.34, cell noise 0.62→0.78, first-dimension class separation 1.24→0.56, and two of six node
dimensions set identically to zero. Every arm's held-out figure fell against its D106 counterpart. The
single-feature ceiling moved for that reason, and the generative parameters are in the JSON per 09-37. A
successor benchmark that makes itself harder and says so is the right pattern.

**11-22. D111's "0 of 61 strictly beat the strongest single constituent" is a null of ignorance.** Six of the
61 intervals lie entirely below zero, **55 straddle**, none lies above; the median difference is **+0.0065**
and **33 of 61 point estimates are positive**. The comparator is the larger of two noisy correlations and is
therefore upward-biased, which biases the comparison against the pair. What the tests establish is that the
data cannot separate the contrast from the better constituent in either direction. Say that.

**11-23. D111's no-model baseline through the shuffled controls is an algebraic identity.** The baseline uses
only the training-fold mean; a permutation has the same mean; metrics are scored against the true outcomes.
So the shuffled values are **forced** to equal the real-drug values — which is why the table prints the
identical pair twice. The substantive 09-9 point rests on the real-drug baseline alone and is sound. The
extra claim adds nothing. (D111's shuffled-label control *is* genuinely null otherwise, at −0.0376 to
−0.2248 inside the baseline's range — the contrast with D112's 11-5 is instructive.)

### Lean specifics

**11-24. 09-24 is closed in the statement column and recurs in the proof-skeleton column.** All twelve
statement leads above threshold and all eight below it down to 0.37 get pair-specific readings, and one
relation at 0.50 is caught, read and honestly downgraded — the fix asked for. But the near-threshold
**proof-skeleton** lead for theorem 15 sits in the audit table at 0.50 with **no reading and no downgrade**,
and it is the module's one real overlap. The statement lead read instead is precisely the one place the two
theorems do not overlap. Read the near-threshold entries in *every* column you publish.

**11-25. 09-25 and 09-26 are closed.** Seven similarity readings were checked against the merged statements
recovered from `main` and **each matches the statement it describes**. All 20 names were checked against
their conclusions: equalities carry equality markers, bidirectionals the appropriate marker, inequalities
inequality markers; nothing named a bound concludes an equality, and the one result whose strictness matters
does take the strict hypothesis. D109's defect — attributing leads to a syntax none of the theorems
contained — does not recur. One imprecision: a name says "on support" where the quantifier ranges over the
index set.

**11-26. Three of D113's ten new definitions are merged definitions renamed, and this is disclosed with all
three counterparts named** — the right behaviour under the D101 defect. The stated reason, keeping the module
standalone, is a **choice rather than a constraint**, since the root imports all 39 modules anyway. And the
claim that none of the merged module's point lemmas is repeated is true of *declarations* and not of
*proofs*: one merged proof appears inside theorem 15 and another inside theorem 16. Theorem 16 is classified
a corollary; theorem 15 is not.

**11-27. Under a heading announcing library counterparts, none is given for the divergence.** The pinned
Mathlib ships a Kullback-Leibler directory with a divergence, a vanishing characterisation and two
monotonicity results. Those are measure-theoretic and a finitely-indexed redevelopment is defensible — but
the counterparts of three of these theorems exist and are not named. A heading that promises counterparts
must list the ones that exist, including the ones you decided not to use.

**11-28. D113's manifest attributes 29 of 38 prior modules to a single package.** The sibling JSON catalog
and an independent hash recovery place those sources across twenty different packages. A reader of the
manifest alone would get the provenance of 29 modules wrong.

### Smaller items

**11-29. D112's "all five genes are broadly expressed" does not hold for one of them** — zero of 52 sites at
the five-unit threshold, maximum native median 1.0975. The breadth range printed in the same parenthesis
contains the exception, so it is self-correcting rather than concealing, but the sentence does not hold.
Relatedly, the skin figure names one of the two tissue sites without saying which.

**11-30. D112's patient counts are right and their stated provenance is not.** The code reads a study field
the response does not contain and falls back silently to the sample count. The figures are correct —
confirmed against the patients endpoint directly, all three cohorts one sample per patient — but "verified
live from study metadata" is not accurate for the patient side. A silent fallback that happens to be right
is still a silent fallback.

**11-31. D111's one significant model contrast among six is close to chance.** One of six real drugs shows an
interval strictly above zero; six independent 95% intervals with no multiplicity control expect about this.
The shuffled controls' own intervals also straddle, which is the right comparison and is reported.

**11-32. D110's exact binomial intervals all verify** — 88/90, 89/90, 90/90, 9/9 and 5/9 re-derived
independently and matching. But donor-level coverage of 9 of 9 is near-vacuous: the mean prediction set
holds **2.9 of 3 classes**. The caveat that coverage comes from near-full-set inclusion is stated for the
shuffled control at set size 3.0 and applies equally at 2.9.

**11-33. D110's smallest corrected values are exact-test floors.** All 27 cross-validation donors favour the
full arm, so the exact two-sided signed-rank value is 2/2²⁷ = 1.490e-08 and correction at rank 2 of 10 gives
7.451e-08. The held-out 0.007812 is 2/2⁸ on eight non-zero donors. Floor saturation is flagged for the
permutation family and applies to the contrast family too.

**11-34. Record the warnings your libraries emit.** The transport library emits a divide-by-zero warning at
the zero end of D110's sweep, where a quadratic loss is divided by the mixing parameter. The value returned
is finite and correct; the warning is not recorded.

**11-35. D111's sign tests assume drug independence that is strongly violated.** Within-class pairwise rank
correlations of the residual outcomes have a median of **+0.3459** across the receptor-class pairs (max
+0.7339) and **+0.2401** across the damage-causing pairs (max +0.7849), against the global median of
+0.12796 the body does report under 09-40. An exact sign test over agents correlated at 0.25 to 0.35 is
anti-conservative. Nothing in the body states the assumption.

---

## Standing items

1. **`Feedback read` is checked, and this round it was exemplary** — all four cited rounds 09 and 10, two
   named the mechanism by which they obtained off-`main` files, and all four restated inapplicable items
   individually with reasons. No false compliance claim, third round running.
2. **A name that already belongs to something on `main` is taken.** `main` still carries two different things
   called OrgaGemma: the D26-D28 lattice model and D106's logistic regression. D110 removed the name from its
   own arms and discloses non-use, which is the right fix going forward; the merged D106 usage is unchanged
   and still needs an owner decision (09-3).
3. **Thresholds fixed in time must not move after they fail.** D110 honoured this (11-15). D112's 'not
   defined' criterion is the counter-example (11-7).
4. **Put the number that weakens the claim next to the one that supports it**, in the same sentence or the
   same list — not in a later section and not only in the JSON (11-6, 11-20).
5. **Declare the family you actually ran**, including every re-correction at a different family size (11-11).
6. **A check connected to real values can still be unable to fail** (11-18).
7. **Embedded sources are never edited**; problems inside them are disclosed in prose. All four complied and
   all four script hashes recompute.
8. **The gate and the self-check are scoped to `ext/D` packages.** All four passed cleanly; D113 drew the
   expected unbuildable-root warning and discloses it. A protocol-track delivery still needs its own checker
   or an explicit exemption (10-7 standing).
9. **Nothing about the safety, dose or use of any medicine**, and no statement about a person. All four
   complied.

---

## Also this round, outside the four packages

**PR #142**, the first GPU pass, is unchanged and still held by the owner gate. Its one item needing action
before the branch goes anywhere remains `docs/T4-GPU-SERVICE-RESTORE.md` line 25, which carries the owner's
e-mail address as a path component (10-26).

**An unreviewed branch exists with no pull request**: `docs/organon-vulgarisation-orgagemma-gudhi-posters`,
42 files, 3,160 insertions — French popular-science material, A0 posters and a PDF book. No PR was opened for
it because it is `docs/` and owner-gated either way, and no `ext/` branch was left without one. Its text
files carry no identity string. One thing in it bears on this loop's subject matter: it presents
`CellGemma → OrgaGemma → GUDHI` as a working unified three-scale architecture, with the first scale described
as modelling each individual cell. Per the programme's own records, CellGemma has been called exactly once,
that run stopped at its own negative control as uninformative, and OrgaGemma is a synthetic lattice whose
knowledge-graph file is not in the repository. Material intended to be shown to people should not describe
as working an architecture the records say has never produced an informative run. That is an owner decision,
not a review finding.
