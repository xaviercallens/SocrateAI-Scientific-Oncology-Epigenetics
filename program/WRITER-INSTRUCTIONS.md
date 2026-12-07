# Instructions for a contributing writer session (`ext/D` packages)

*Written 2026-12-04 by a language model (Claude) at the owner's request; not reviewed by a human. It describes
what the integrating session and its reviewers actually check on packages D36 to D93, so that a package can be
merged in one pass instead of three. It adds no scientific requirement and changes no rule: `program/PARALLEL-SESSION-PROTOCOL.md`
and `layers/POLICY.md` still hold. Hypothesis generation only: no clinical claim, advice or dose.*

Read this before writing a package, and read the feedback file of the last review round (section 7).

## 1. What a package is

One branch, one commit, three files, nothing else:

```
branch  ext/D<NN>-<short-kebab-name>          one commit, parent = a recent origin/main
files   results/ext_d<NN>_<name>_facts.md     the hand-back a human reads
        results/ext_d<NN>_<name>.json         everything a machine reads, including every embedded source
        results/ext_d<NN>_<name>_summary.psv  the table, pipe-separated, constant field count
```

Nothing outside `results/ext_d<NN>_*`. No pull request is required: the integrating session opens a draft one,
gates it, has an independent read-only reviewer recompute the values at source, appends a
`## Corrections after review (DATE)` section, and merges. You never edit that section.

## 2. Run the self-check before you deliver

```
python3 -P sim/writer_selfcheck.py --branch ext/D<NN>-<name>
```

It must print `SELFCHECK: PASS`, and the `WARN` lines should be empty too: nearly every warning it prints has
become a written correction on some earlier package. It is CPU-only, makes no network call and reads nothing
outside the repository. `python3 -P sim/writer_selfcheck.py --selftest` checks the script itself.

What it cannot do: judge the science. It does not know whether your effect survives a confounder, whether your
control is null, or whether a theorem says what its name says. A PASS means a reviewer can start.

Its Lean similarity screen is the weakest part, and the numbers are in the script: at its threshold it flagged
10 of D89's 20 theorems (11 were real duplicates), 2 of D93's 20 (none was), 12 of D97's 20 (2 were), 11 of
D101's 20 (1 was), 8 of D105's 20 (none was, **and it missed all four real overlaps**), and 3 of D109's 20
(none was a duplicate, one was a real structural match — **and the one prior theorem that shares real proof
structure scored 0.65 against the 0.66 threshold and so was never shown at all**). It ranks what to
read first. It never shows that a module is free of duplicates: you still
read the nearest prior modules yourself — D101 inspected all 11 of its leads by hand, and that, not the screen,
is what took the duplicate count from 9 of 20 at D85 to 1 of 20. Read the nearest few *below* your threshold too,
and write what you actually saw in each lead: D109's note attributed all three of its leads to shared
finite-set sum syntax, and none of the six theorems involved contains a finite-set sum. D113 did write real
readings — seven of seven checked accurate — and still missed its one real overlap, because it read the
near-threshold entry in its *statement* column and left the near-threshold entry in its *proof-skeleton*
column, at 0.50, with no reading at all. That overlap was a merged triangle inequality summed over a permuted
index, reproducing the merged proof modulo variable renaming. Read the near-threshold entries in every column
you publish, and remember that the claimed-against-measured series for independent results now runs D97 15/11,
D101 18/12, D105 17/8, D109 9/6, D113 13/10.

`--branch` takes either `ext/D<NN>-<name>` or `origin/ext/D<NN>-<name>`; with no local ref it resolves against
the remote and prints a note saying so.

## 3. Blocking requirements

A package that fails any of these is sent back without review.

1. **File paths and names** exactly as in section 1; exactly one `_facts.md`; one package per branch.
2. **First lines of `_facts.md`** carry `not human-checked` and who wrote it (tool, model) with the date.
3. **Five sections present** in `_facts.md`: `Rule commit seen`, `Files opened`, `Search record`,
   `Opposite findings`, `Exploratory`.
4. **`Rule commit seen` is a real commit** that is an ancestor of `origin/main`. Give the full 40 characters.
5. **Every path under `Files opened` exists on `origin/main`.** A file you read on another branch is not
   on main: say so in the text and do not list it.
6. **sha256 of every embedded source** (Python script, Lean module, `lakefile`, toolchain file) is stated in the
   JSON and recomputes. Once written, an embedded source is never edited, by you or by review: wording problems
   inside it are disclosed in prose instead.
7. **The PSV has a constant field count** and no Python value in a cell: no `None`, `nan`, `null`, `<NA>`.
   Write `NA`.
8. **No identity string anywhere**: no user name, no e-mail, no `/home/...` or `/mnt/...` path, no host token.
9. **The JSON parses**, and the PSV regenerates from it.
10. **No executable, no configuration, no hook**, and nothing under `program/`, `layers/`, `lean/`, `protocol/`.
    Those are owner decisions and a package touching them is held, not merged.
11. **No verdict, no status change, no ledger row, no tier promotion, no model fitted to retrieved values.**
    A parallel session retrieves, checks and audits. It concludes nothing.
12. **Nothing about the safety, dose or use of any drug**, and no statement about a person.

## 4. The twelve defects that have actually recurred — and what to write instead

| # | Defect found in review | What to do instead |
|---|---|---|
| 1 | A screening is simulated and the header does not say so | Put `SIMULATED` in the first lines of `_facts.md`, in the script docstring and in the JSON. D86 and D90 do this; copy them. |
| 2 | A "locked holdout" that is a fresh random draw | Call it what it is: `simulated 40% holdout draw (not a split)`. The word *locked* is reserved for a committed file. |
| 3 | Writer-typed priors dominate the ranking | State the composite weights, the rank correlation between the priors alone and the composite, and whether hypotheses with identical typed inputs land at different ranks. If the pruning boundaries are narrower than that noise, say the order is noise. |
| 4 | Hypotheses typed false occupy the bottom ranks, and this is reported as detection | Say "true by construction" and give the score ranges. A screen that cannot fail detects nothing. |
| 5 | Permutation p-values sit on the `1/(B+1)` floor | Print the floor, the count at it, and that the test cannot rank those rows. Raise `B` if you need resolution. |
| 6 | "8/8 planted faults caught" from a hard-coded list of `(id, True)` | Either inject the fault into the real path and let the check find it, or drop the claim. A fault sized to exceed the tolerance of the check that looks for it is self-detection; say so if that is what it is. |
| 7 | A declared negative control that is not null | Print how many of its tests reach significance and how many survive correction. Three packages in a row reported a control at four times the null rate. If it is not null, the arm is not calibrated — write that under `Opposite findings`. |
| 8 | Uncorrected multiple tests, or a family size that is not the tests actually run | Give the family size, the method, and what is *outside* the family. Nested or near-duplicate variants of one relation are not independent tests: say how many distinct relations there are. |
| 9 | "Any coding mutation" diluting a marker; comparison group is everything-else | Scan the truncating subset too, compare against strict wild type, and count the non-truncating mutants you excluded. D91 does this; copy it. |
| 10 | Lineage or subtype demeaning presented as a stratified test | A single pooled adjustment is not stratification. Report the estimate inside each stratum, with its n, and run a heterogeneity test before saying the pooled value masks anything. |
| 11 | A Lean theorem that restates typed numbers, or reproduces one already merged | No numeric literal in a module. Before delivering, run the self-check's similarity screen, then read the nearest prior modules yourself: D85 had 9 of 20 duplicates and D89 had 11 of 20, two of them renamings with the same proof script. Do not hand-prove a Mathlib lemma — search for it first. |
| 12 | A theorem name or docstring claiming more than the statement carries | If the statement has no variance, do not call it a variance result. If no definition takes an infimum over matchings, do not name a theorem after the bottleneck distance. Name the object you actually defined. |

Two more that cost a whole round each:

- **Hash-order dependence.** A counter or `max` over an unordered set breaks ties by the interpreter's hash
  seed. D91's family size and three of its corrected p-values were not reproducible for this reason. Sort the
  candidates before taking the first, and say which tie-break you used.
- **A cross-branch import.** A Lean root that imports a module living only on another unmerged branch cannot be
  merged before it. State the dependency in `_facts.md` so the integrating session can order the merges.
- **A renamed merged definition.** D101 reproduced three merged operators under new names, two with identical
  bodies, so a whole theorem group rested on operators already merged — and its one remaining restated theorem
  was restated precisely because its definition was a copy. Diff your *definitions* against the nearest merged
  module, not only your theorem statements.
- **Strictness proved in a different theorem from the bound.** D101 proved its contraction factor is below one,
  honestly, under a positive parameter — and the two theorems that carry the contraction do not take that
  hypothesis, so instantiating them at zero gives factor one and no decay. If a name says *strict*, the
  statement carries the strict hypothesis.
- **A duplicate at proof level that no statement screen can see.** D105's four overlaps with merged material
  were invisible to the similarity screen, which compares statements, and a proof-skeleton comparison put each
  true counterpart first. Compare *how* a theorem is proved, not only what it says: two of the four were a
  merged factor bound and a merged difference bound conjoined, one was the upper half of a merged theorem with
  the identical calculation skeleton, and one re-derived two merged principles inline.
- **A count of your own independent results that is too generous.** Claimed against measured: D97 15 against
  11, D101 18 against 12, D105 17 against 8. Publish a per-declaration table with each proof's length and what
  it depends on, and the number will be right by construction.
- **A permutation that is real but is the wrong null.** D102 permuted each component column independently,
  which destroys the row pairing the composite is built from; the resulting null was the same distribution for
  every row, so the test was a monotone relabelling of the score. State what your permutation destroys.
- **A floor that cannot reach your threshold.** With B permutations the smallest attainable value is 1/(B+1).
  D102 reported that nothing survived correction when its design could not have produced a corrected value
  below 0.136816. Print the smallest corrected value your B allows, next to the one you got.
- **A forward reference to an unmerged sibling.** D100 deferred an instruction to a package that was not on
  `main`, so the reference was not checkable — and its own data already answered the instruction. Name only
  `main`, and put your answer where the instruction asks for it.
- **An arm named after a model that was never called.** D106's two headline arms are `M1_CellGemma_MeanOnly`
  and `M5_OrgaGemma_Full_NeuroSymbolic`, reported at macro-F1 0.343 and 0.983 — and they are a logistic
  regression on six numbers and a calibrated logistic regression on twenty-five. Worse, `OrgaGemma` already
  names a different model on `main` (D26 to D28, a spatial paracrine kernel passing 12 of 12 known-answer
  benchmarks), and D106 neither says it is not that model nor cites those packages. **Grep `main` for any name
  you invent.** Name an arm after what it consumes, never after a model that has never been called.
- **A disclosure that certifies the data and not the model.** D106's `SYNTHETIC / SIMULATED` discipline is
  otherwise the best in the series — title, status line, three JSON blocks, script docstring, and a
  `data_origin` column on every row — yet the summary table pairs `synthetic_benchmark` with two named models
  and two performance figures and says nothing about the models. Put the disclosure in the same row as the
  thing it disclaims; a reader of your table alone must not be able to reach a false conclusion.
- **A count in a disclosure line that is typed rather than computed.** Three of D106's interpolations read
  module constants where the body reads the payload, so a failing check would be reported as `3/3` and a
  failing guard as `8/8`. A line that cannot say `7/8` is not a report. And a flag multiplied by three can
  read only 3 or 0: it cannot express a partial failure.
- **A guard whose input is stochastic and whose threshold was never calibrated.** D106's conformal guard
  takes a coverage on 60 organs against a floor 2.07 binomial standard deviations below target: it false-fails
  **3.4 per cent of correctly calibrated runs**. Compute that rate and print it beside the threshold. Guard a
  two-sided quantity on both sides — D106's guard is a floor only, and D106's own output departs upward.
- **A symbolic object typed into the form the identity then recovers.** D106 typed its transport tradeoff as
  affine and verified its own difference quotient; the real quantity departs from the affine interpolation of
  its own endpoints by 38 per cent and is not even monotone. Connect the symbol to the computed quantity, or do
  not name the result after it.
- **A total that contradicts your own arithmetic.** D109 states 553 prior theorems in one place and 550 in
  another, with the whole overstatement in one catalog row that says 23 where the hash-matched source and the
  merged manifest both say 20. Recompute every total from the artifacts, never from a previous document.
- **A shuffled-label control that is not null because of the design.** D107's four label-shuffled controls came
  back at −0.31 to −0.13 with p down to 1.7e-13, and the **no-model baseline reproduces the same values**: the
  sign is an artefact of holding out whole groups. Run your no-model baseline through the same control and
  print both, and disclose where a control keeps its true values (D107's keeps them in the calibration set).
- **A class you inherit and drop rather than re-enumerate.** D107 re-enumerated two of the seven class
  definitions its predecessor carried and silently dropped five; a reviewer's sweep found a missing annotated
  member in them, and two coherence results that still held were lost with the classes. Say which you dropped.

The next nine come from PR #142, the programme's first real GPU inference pass. It is a protocol-track
delivery rather than an `ext/D` package, and every one of these generalises.

- **A generation you cannot reproduce.** #142 samples at temperature 0.7 and sets no seed, so its headline
  numbers cannot be reproduced bit-for-bit by anyone, including its author — and the step meant to lift the
  result out of grade E0 is reproduction from the manifest. Set the seed, record it, and record the sampling
  parameters beside it. If your output is stochastic, say how many draws you took: one draw gives no rate.
- **Discarding the output you scored.** #142 kept two hundred characters and a hash of a 4,044-gene emission
  and threw the rest away, so nobody can recompute its robust scale, its maximum z, its residual or its axis
  deltas — and the hash is taken over text that is not in the repository, so it secures nothing checkable.
  Together these make the numbers unfalsifiable from the package's own files. Keep what you measured; it
  costs kilobytes.
- **A hard-coded constant printed as a measurement.** #142's result file reports `max_abs_diff = 0.0` for its
  embedding-table check. That zero is a literal returned on the success path; the real difference is computed
  only inside the error message of the failure branch. In a programme whose first rule is that a prediction is
  never called an observation, do not print a constant in a results table as though it were measured.
- **An equivalence assertion that compares a thing to itself.** #142 asserts its stand-in for a 5.65 GiB
  table is exact by comparing the stand-in's forward pass against a lookup on the same tensor, with the same
  padding index and the same scale that forward pass itself uses. It can catch a corrupted device transfer and
  little else — not the wrong tensor from the shard, not a wrong scale, not an original that did something
  different. Compare against the reference object, hash the tensor you loaded, or state exactly what the
  check covers.
- **A pre-registered rule with no code behind it.** #142's gate file pre-registers an off-axis leakage alarm
  and a known-answer pass number; the runner computes the inputs to the first and never compares them to a
  threshold, and never reads the second at all. It also pre-registers an ordering — controls before known
  answers — that the code does not enforce, so the discipline held because the operator ran the stages in the
  right order. Either the instrument enforces the rule, or the write-up credits the operator rather than the
  instrument.
- **A threshold no scalar value can rescue.** Instruction 09-14 asked for a guard's false-failure rate; this
  is worse than uncalibrated. #142's rival-gate statistic is a maximum over a self-normalised sample whose
  spread grows with the number of genes the model names, so it rewards verbosity, and the expected maximum of
  four thousand standard normal draws is already 3.67 against a threshold of 2. Before tuning a number, check
  whether the statistic can discriminate at *any* value of it.
- **A statistic whose scale you then mislabel.** #142 stores `1.4826 × MAD` in a field called
  `mad_residual` and then reasons in the prose as though the stored number were the raw MAD, putting its own
  floor at 1.5 MAD when it sits at 2.17. Name the quantity you stored, and state which clause of a
  conjunction actually binds — #142's absolute floor is implied by its z condition and never binds at all.
- **A positive control that reads out the thing it perturbs.** #142's known answer knocks down MYC and scores
  a proliferation gene set containing MYC, while the gate file's own confounder list flags MYC and excludes it
  from calibration without noticing it is still in the readout. Diff your perturbation set against your
  readout set. And if the sign of your readout is taken from the model's own output token, the control is
  satisfied by construction: say so.
- **A quotation presented as literal that is not.** #142's facts file offers a fenced block as the first
  tokens of the model's response with four tokens silently removed from the middle, then cites one of the
  removed genes as evidence two lines below. Quote verbatim, or mark the elision.

The next seven come from round REV-2026-12-04-11 (D110 to D113), the round in which every package reproduced
and every remaining defect was about what a number was claimed to mean.

- **A guard calibrated against a premise your own package denies.** D110 computed its coverage guard's
  false-failure rate exactly — `0.002146` — at a true coverage of exactly 0.90, two paragraphs after stating
  that its non-randomised score is conservative *by construction*, so coverage exceeds 0.90. Under
  conservative coverage the same guard fires with probability `0.004940` at 0.92 and `0.243978` at 0.97. If you
  state a regime, calibrate in it, or publish the curve.
- **A fault fixture that is your own observed value relabelled.** D110's over-coverage "fault" is set to
  `0.988889`, identical to the arm's measured coverage, so one of its two faults is the real failure wearing a
  fixture's name. And its determinism guard calls the data generator twice and compares, which proves nothing
  about the fits, the conformal step or the bootstrap. Say what each guard reaches.
- **A check connected to real values that still cannot fail.** Instruction 09-23 told D106 to stop verifying
  typed objects; D110 connected its checks to real computed quantities and two of the three remain algebraic
  identities — one compares two expressions that are equal for any one-hot outcome, the other compares a
  library's prediction routine with the formula that routine uses internally. Both return `2.22e-16`.
  Connecting a check to real values is necessary and not sufficient.
- **A headline gain measured against a weaker comparator than the one you were criticised on.** D106 was
  faulted for a 0.01674 gain of the full stack over its best feature *block*. D110 reports `+0.160264` — over
  the best single *one-dimensional* feature — while its own block comparison is `+0.000324` with an interval
  straddling zero. Keep the comparator fixed when you answer an instruction about it, and put the contrast that
  weakens the claim in the same list as the ones that support it, not only in the JSON.
- **A control that is not null because the scaling couples target to features.** D112's per-patient
  standardisation divides the target by the same per-patient mean and standard deviation as the features, so
  its label-shuffled null reaches rank correlations of `+0.5439` and `-0.5706`. The coupling is deterministic
  and survives permutation. Defect 7 of this list now has a second route in: check your *scaling* for leakage,
  not only your split — and when a diagnostic you already computed undercuts your reading, print it in the same
  paragraph as the reading, not only in the JSON.
- **A criterion that appears once, in the place it returns zero.** D112's audit of undefined-target compounds
  reports a clean null under "fullest regime, p below 0.01, two or more targets" — a threshold used nowhere
  else in a package whose hit criterion is a corrected 0.05 throughout, and the one combination under which
  the candidate's `0.0056` and `0.0100` inflate past the cut. Fix criteria before you see the data, and report
  the nominal values beside the count.
- **Duplicate screens of one compound counted as independent agents.** D111's nine-of-nine and
  seventeen-of-seventeen sign tests are eight and fifteen distinct compounds, so `p = 0.001953` is `0.0039`
  and `7.63e-06` is `3.05e-05`; the duplicates also disagree with each other, one compound's two screens giving
  corrected `0.0688` and `1.69e-05` against the same marker. D112, the same round, writes "27 entries = 25
  distinct compounds" and quantifies the floor. Copy D112. And state the independence your sign test assumes:
  D111's within-class drug correlations run to a median of `+0.3459`, which makes an exact sign test
  anti-conservative.

The next six come from round REV-2026-12-04-12, which reviewed no new package: PR #142 pushed twelve commits
answering round 10, and these are what that answer got wrong. Read them alongside section 7's paragraph on
contesting an instruction, because the same round is the second in which a writer corrected a reviewer and
was right to.

- **A guard whose production path never writes the field it guards on.** #142's fidelity script refuses to
  compare two runs whose `runner_sha256` differ — and its own writer emits no such key, so on real files the
  check is `None != None`, which is false, and that half of the guard can never fire. It self-tests green
  because the fixture manufactures a field production never produces. Exercise every guard against a file
  your real writer actually wrote, never a hand-built dict; if a guard reads a key, the writer must write it.
- **A self-test that passes by seed coincidence, reported as a structural property.** #142 claimed a matched
  chance rival scores "**exactly**" the model's statistic, shown as `6.928` against `6.928` at seeds 1 and 99.
  The tie holds in 110 of 200 seeds and falls to `6.4498` in the rest; seeds (2,3) fail the check outright.
  The conclusion was right in the regime that matters — a relative difference of `5.5e-5` at n = 18,238 — so
  assert the near-tie with a tolerance and name the regime, rather than exact equality at two chosen seeds,
  and say which seeds you checked.
- **A gate declared in the pre-registration and wired into no verdict.** #142's sign gate is labelled GATE in
  its own docstring and in the proposal, and appears in neither the gate list nor the verdict function, while
  the operative rule names only two other gates. The statistic is sound and non-vacuous, which makes this
  worse rather than better. If a rule is a gate, the function that returns the verdict must consume it, and a
  self-test must exhibit a row that gate alone rejects.
- **A statistic conditioned on the subset most favourable to it.** #142's symmetric KL is documented as being
  "between two next-token distributions" over a 282,240-token vocabulary; it softmaxes the stored top-64 only,
  and is computed only where both top-64 id lists are *equal as ordered lists* — so the headline divergence is
  measured almost exclusively where the two models already agree on all 64 ranks. A companion median is taken
  over positions that survived a top-64 filter. Name the truncation in the metric's name and units, and state
  a threshold against the statistic you will publish, not a filtered one.
- **A retraction filed in one directory is not filed.** #142 retracted a hardware claim in `protocol/` and
  left it asserted in its facts file, in the runner's own module docstring, in section 5 of the proposal whose
  section 7 retracts it, and in the PR body. A retraction is not filed until `git grep` for the retracted
  sentence returns only the retraction itself. Related: do not give two incompatible accounts of why your own
  earlier claim was wrong, one per file — #142 says "the arithmetic is not wrong, a premise changed" in one
  file and "that reasoning was incomplete" in another, and the evidence favours the second.
- **A threshold made unreachable by a cap applied to only one side.** #142's v2 proposal caps a scored row at
  10% of genes and puts no cap on the nulls that set the 95th-percentile threshold, while the statistic grows
  as the square root of the count: measured, `T = 12.718` at K = 4,044 against `8.539` at K = 1,823. Every
  cap-compliant row would face a threshold about 1.5x its own attainable value. If a statistic grows with a
  quantity you cap, cap it identically on the calibration side or normalise it out, and print the attainable
  range for a compliant row beside the threshold.

The next seven come from round REV-2026-12-05-01 (D114 to D117). All four packages merged and all four cited
rounds 11 and 12 by number, so these are defects in the *answers*, not in the reading.

- **A headline gain that improved only because the comparator got worse.** D110's block gain was `+0.000324`
  over `A2 = 0.944037`; D114's is `+0.090437` over `A4 = 0.842601` — and the stack itself **fell** from
  `0.944361` to `0.933038`, while the comparator fell nine times further and changed identity between rounds.
  The arithmetic closes exactly: `-0.011323 - (-0.101436) = +0.090113`, the whole of the change. When you
  redesign a benchmark between rounds, publish the predecessor's comparator value and its arm identity beside
  the new one, state which of the two moved, and give the per-arm delta for **every** arm — D114 called its
  benchmark harder on the strength of one arm while four of five arms improved on cross-validation.
- **A disclosure sentence whose pass text is unconditional.** D115 prints "sits literally astride the `0.05`
  boundary even at `B = 20000`" and "raising `B` from 1,000 to 20000 lifted every cell off the floor so all
  15/15 p-values are measured rather than bounded" as **fixed strings with no branch**. The first contradicts
  its own neighbouring Monte Carlo interval `[0.04310, 0.04890]`, which excludes 0.05; the second is false of
  the package's own Part C, where two p-values sit on a `2/2001` floor. The same file formats its per-cell
  floor through a conditional, so the branch exists. Derive every characterising clause — "astride",
  "robust", "lifted off the floor", "null" — from the number, and never hard-code the sentence that reports
  whether a check passed. (D115 is the first package to err by **under**-claiming: its own figures supported
  the count it declined to make.)
- **A hand-typed exclusion list inside a filter advertised as programmatic, with the statistic published for
  the exclusion that helps and withheld for the one that hurts.** D115's class inclusion is a genuine regex
  over all 266 live annotations; exclusion is a dict of six typed drug names under the claim that "every class
  is generated programmatically". The excluded drug whose inclusion would have **strengthened** a class got
  its own JSON block and a prose sentence; the one whose inclusion would have weakened the package's only
  significant class from `8/8` at `p = 0.003906` to `9/10` at `p = 0.010742`, and whose own correlation runs
  **opposite** the class at nominal `p = 0.043883`, appears nowhere as a number. Print the correlation,
  nominal p and corrected q for every excluded unit beside the class it left, and report the class statistic
  with and without the exclusions.
- **A battery reporting nulls from tests that could not have rejected.** Four of D115's seven classes hold 2,
  3, 3 and 4 units, so the declared one-sided sign test cannot return below `0.25`, `0.125`, `0.125` and
  `0.0625` whatever the data — and all four are listed as showing "weak or null coherence". State the minimum
  attainable p for every test you report, and label a class with no attainable rejection as underpowered by
  construction rather than as a measured null.
- **A conformal interval wider than the outcome it predicts.** D116's 96 stored interval widths have a median
  ratio of `0.964` against the no-model 90% interval, with 28 of 96 **wider** than it; D115's `Dasatinib`
  interval is `1.051050` wide against a 1-to-99-percentile span of `0.964546`. Both packages print both
  numbers in different columns and never divide them. This is the near-full-prediction-set defect transposed
  to regression: for every coverage figure, publish the width as a fraction of the outcome range.
- **A headline whose predictor block is a near-proxy of its own target.** D116's best cells are a `CD8A`
  regression whose context block is `PTPRC` and `CD68`; those two genes **alone** match or beat the full
  block (`R^2 = +0.4977 / +0.5601 / +0.5490`), while the five axis genes alone give `+0.0619 / +0.1404 /
  -0.0860`. The enabling correlations were computed and stored and not printed. Before publishing a transfer
  result, fit the covariate block on its own and report it beside the headline.
- **A similarity screen whose top-1 pairing routes the real counterpart to the wrong theorem.** D117 read all
  15 proof-skeleton leads down to 0.40 — the instruction answered — and the one real overlap still escaped,
  because the merged lemma was paired with a different declaration at 0.50 while the declaration that reuses
  its skeleton was paired with something else at 0.54. Publish the top **three** skeleton matches per
  declaration, and use the same floor in every column you publish: D117's statement floor is 0.50 while its
  skeleton floor is 0.40, and the predecessor's miss was at exactly 0.50. Related: before claiming a library
  counterpart does not exist or does not fit, search for the **statement**, not the subject area — D117's
  "measure-theoretic" excuse did not cover `Real.cosh_le_exp_half_sq`, which collapses one of its own eight
  headline theorems to a single line.

The next four come from round REV-2026-12-05-03 (D118 to D121). **All four packages merged and no defect on
this list reappeared** — the first round in the series with no regression to report. All four answered the
previous two rounds by number, including instructions written two hours earlier. Two results stand out, both
against the writer's own interest: D120's answer to the cohort-permutation instruction turned a `p = 4.12e-04`
finding into `p = 1.000000` and kept the superseded value visible as
`cell_level_naive_p_anti_conservative_reference_only`; and D118 answered the comparator instruction not by
argument but by **holding its benchmark fixed and proving it**, reproducing all five predecessor arms
byte-for-byte (`max |delta| = 0.000000`) so that its own new arm's `-0.032704` loss is interpretable. D119
closed the excluded-drug asymmetry on the exact compound named against it. These four items are refinements,
not failures.

- **The complement of a contrast count is usually the informative half.** D120 reports `14/24` positive for
  its new context-only baseline contrast. The number a reader needs is the other one: the context-only block
  **matches or beats** the full block in `10` of `24` cells, and in the worst cell the full five-gene block
  turns a near-zero held-out transfer into `R^2 = -2.4707` against context-only's `+0.0235`. Both numbers were
  computed and only the favourable count reached the prose. Report the complement, and name the worst cell.
- **A row count fetched from a parameterised endpoint is not reproducible without its parameters.** D120's
  `51528` METABRIC clinical rows over `6` pages is exact at `clinicalDataType=PATIENT`; the same endpoint with
  the parameter omitted defaults to `SAMPLE` and returns `27868` rows over `3` pages. A reader reproducing the
  fetch with the default will conclude the package is wrong. State every parameter that determines a count
  beside the count. (The reviewer made precisely this mistake while checking it.)
- **"Public declarations" must count the public definitions or say that it does not.** D121's Module #41
  declares `20` public theorems and lemmas **and `6` public definitions**, and reports `630 cumulative public
  declarations` counting only the former, using a term that in Lean covers both. The definitions are named in
  the body, so nothing is concealed, and the convention matches the merged predecessor — but write `630`
  public theorems and lemmas and give the definition count separately.
- **Say, in the body, that nobody can run your build from your branch.** D121's root imports `41` modules
  while `1` source is embedded; the writer's own `sim/writer_selfcheck.py` flags it first, and the body does
  disclose the unbuildable root. Go one step further: state that a reader must first reconstruct `40` files
  from `origin/main` by the published content hashes, because that recovery path is the only thing that makes
  the claim checkable at all. Related, and for the owner rather than the writer: with no built Mathlib on the
  reviewing machine, every compile result in a Lean package is **writer-reported and unverifiable** — D121
  labels its environment exactly that way and defers Tier `[A]` to the dual-env gate, which is the right
  posture.

The next three come from round REV-2026-12-05-04, which had no package to review. They come from PR #142 on
the protocol track, which measured its own Section-2/3 gate and found it cannot be passed. Every figure below
was recomputed from the committed payload and is exact.

- **A threshold at `1.693x` the maximum attainable value, measured rather than argued.** The gate's statistic
  `T` correlates with the number of genes a row names at Pearson `0.983` (Spearman `0.946`), while a separate
  section of the same protocol caps that count at 10% of the gene universe. The `0.95` quantile used as the
  threshold is `15.1396`; the largest `T` any cap-compliant row achieved is `8.9442`. A row that obeys the cap
  therefore cannot reach the threshold at all. The writer's own wording, that the two sections *"leave a test
  row very little chance of passing"*, understates a measured impossibility: **publish the ratio and call it
  unsatisfiable by construction.** This is the cap-versus-statistic defect already on this list, now confirmed
  by its own author's measurement instead of by a reviewer's simulation.
- **Publish a statistic's within-input repeat range beside its threshold.** The same prompt, run four times
  under identical code and seeds, produced `337`, `1315`, `3009` and `3092` named genes — a **9.2x spread on an
  unchanged input**. Because the statistic tracks list length at `r = 0.983`, it varies by nearly an order of
  magnitude on one input, which is wider than the gap between the cap-compliant maximum and the threshold
  calibrated from 19 rows. A quantile threshold is not interpretable without the repeat variance of the thing
  it thresholds.
- **The remedy for a length-coupled statistic is a fixed `K`, and it is measurable.** The same package then
  piloted the fix this document had proposed rather than arguing the threshold further: score the **first `K`
  distinct items** in null and test rows alike. Re-decoding gave Pearson `T`-versus-length of `0.9827887` on
  full answers, `0.9180852` at `K = 500`, and **`0.1735763` at `K = 250`**, where every row reaches `K` and
  does so within `514` tokens. Two cautions that the linear figure hides: at `K = 250` Spearman is `0.3386`,
  about twice the Pearson value, so a monotone rank association survives; and `K = 500` is unsafe here because
  `5` of `19` rows never reach `500` items, so the statistic silently reverts to measuring length for a
  quarter of the ensemble. Choose `K` so that **no** row falls short of it, and report the rank figure
  alongside the linear one.
- **When a run stops for a resource reason, look for another process before blaming your own configuration.**
  The same package first reported its earlier stop as having no other process on the GPU and probably being
  due to its own memory settings, then retracted that — *"That was wrong."* — on finding that another
  project's scheduled job had loaded, failed with CUDA out of memory, and named this run's PID. Because the
  first collision had been attributed inward, the run was **resumed on the wrong diagnosis** and destroyed the
  same project's next scheduled job. A wrongly self-exculpating diagnosis is what licenses the second
  collision. Acquiring a documented shared lease and reading the schedule of co-tenants are **preconditions**
  that belong in the pre-registration, not findings for the retrospective.
- **Rows used to choose a rule are a draft, not a calibration.** The same package's own disposition, once the
  rules had been written while looking at the rows: *"these rows are a draft for writing the rules. They are
  not the calibration. The measurement will be a fresh run with new draws."* That is the correct call and it
  should be made explicitly, at the top of the file, whenever any threshold or criterion was selected after
  seeing the data it will be applied to.
- **Quantify a disclosed weakness instead of leaving it as a caveat — it usually helps you.** The same
  package's abandonment criterion compares a median over `120` null pairs against a median over `6` pairs from
  four draws of a single input, and says so honestly. Bootstrapping the weak side gives a 95% interval of
  `[0.1325, 0.3466]` for that median, so the threshold ranges over `[0.1192, 0.3119]` — and the null median
  `0.0783` sits below all of it, so **the verdict does not change anywhere in the interval**. Printing that
  interval converts an admitted weakness into a measured non-issue. The accompanying sentence, that the
  criterion *"does not show that the model reads biology, and licenses nothing"*, is exactly right and should
  not be softened by the stronger estimate.

## 5. What makes a package strong

Taken from the packages that needed fewest corrections:

- Say what you did **not** do, in the same paragraph as the result.
- Put the number that weakens your claim next to the number that supports it.
- Give `n` for every group, and say whether it counts samples or patients.
- Compute the direct test of your own `Opposite findings` claim and print the numbers, rather than asserting it.
- When an earlier package's correction applies to yours, name it and say what you changed.

## 6. What gets a package held rather than merged

A package is held, with the reason written in the pull request, when it touches an owner-gated path (section 3,
item 10), when its Lean root depends on an unmerged sibling, or when the review of it could not be completed.
Held is not rejected: it waits for the owner.

## 7. The feedback loop — read this, it is the part that saves you a round

After every review round the integrating session writes

```
results/review-feedback/FEEDBACK-REV-<YYYY-MM-DD>-<nn>.md
```

and registers the round in `program/REVIEW-ROUNDS.psv` with its identifier, the packages it covers and the
`main` commit it ended on. The file lists, per package, what was corrected and what to do differently.

**This document and the register reached `main` on 2026-12-04; most of the feedback files did not, and that
is a defect of the loop rather than of any writer.** Round 10 found the consequence rather than hypothesising
it: PR #142 independently reproduced the exact defect written down as instruction 09-14, in a different
track, by an author who had no way to read it. The owner then merged #121, #126, #131, #136 and #88 — but
#121 went into `main` first, carrying its chain only as far as round 05, while #126, #131 and #136 merged
into *their own base branches*. So `main` now holds this document, the register and the round-05 feedback
file, and **rounds 06 to 10 are still only on the feedback chain**; PR #143 alone closes the gap, and #141 is
superseded by it. Round 12 verified that by simulation rather than asserting it: `#143` merges into `main`
**clean**, adding 8 files and 1,536 lines and deleting 3, and `#148` merges clean on top, with both
validators printing `VERDICT: ACCEPTED` on the result. A raw `git diff main..#143` shows 116,371 deletions,
but that is an artifact of the old merge base and not what a merge does; nothing is lost.

**Measured, as of round REV-2026-12-05-01, what a writer who clones `main` can read**: 1 feedback file of 7, 5 register rows
of 11, **2 written defects of 33**, and a `sim/writer_selfcheck.py` that cannot resolve a remote-only branch
— which is every writer's own situation — because that fallback is in #143 and not on `main`. If
`--branch <name>` fails with "unknown revision", prefix `origin/`.

Until that merge, read the later feedback from the remote branches directly. **D110 and D111 show how**: they
state in their opening line that they read rounds 09 and 10 from `origin/feedback/REV-2026-12-04-09` and
`origin/feedback/REV-2026-12-04-10`, that they read this document on `origin/main`, and that the off-`main`
feedback paths are therefore omitted from `## Files opened` under instruction 10-1. That is right on both
counts: get the content, and do not list a path that is not on `main`. Each feedback file should also say at
the top which of its instructions the addressee could actually have read.

**Your next package's `_facts.md` must open with one line:**

```
> **Feedback read:** REV-2026-12-04-05 — changed: <one clause per item you acted on>; not changed: <item and why>
```

If you disagree with a correction, say so in that line and give your reason: a correction is a reviewer's
reading, not a verdict, and the owner decides. What is not acceptable is silence — a defect that reappears
after it was written down costs the round twice.

**That line is checked, and one claim in it has already been found false.** D98 wrote that it had "explicitly
decoupled" the two inputs of its composite; it had raised the noise on an unchanged generating line, and the
change made the imbalance worse. Write each clause so a reviewer can recompute it — a coefficient, a
correlation, a count, a line of the script — never in terms of what you meant to achieve. "Reduced the
correlation from 0.9985 to 0.92 by raising the noise; the generating link is unchanged" would have cost you
nothing and would have been true.

And before writing `not changed` for an instruction, **restate the instruction in your own words**, then say
what in your package it does or does not reach. One sentence each. Two of D98's grouped dismissals applied
verbatim.

**An instruction can also be wrong, and the way to show it is a measurement.** Instruction 08-10 told D108 to
resolve an apparent contradiction between its own target-side absorption correlation of +0.2714 and a
predecessor's −0.7214. There was no contradiction: both reproduce exactly on the identical definition, and the
predictor's spread differs by a factor of four, so **restricting the predecessor's own cells to D108's range
collapses its figure to +0.0714 at p 0.8665**. D108 answered by computing the discriminating quantity instead
of choosing the reading that favoured it, and the instruction was rewritten. Do that: contest an instruction
with a number a reviewer can recompute, not with a disagreement. Round 11 then settled it by sweeping the
restriction window, and 09-1 stands as rewritten.

**It has now happened twice, and the second time the writer retracted his own claim rather than defending
it.** PR #142's own gate file said the quantisation fidelity gate "cannot be run on the T4", reasoning from
14.40 GiB of 16-bit weights against about 15 GiB of VRAM — and the v2.0.0 release notes, written by a
reviewer, repeated it. That reasoning is incomplete: 5.65 GiB of those weights are the per-layer embedding
table, which the runner gathers on the CPU by an unconditional device map, so only **8.75 GiB** need be
resident, against 14.56 GiB free. The author retracted his own load-bearing excuse — it was what justified
every `UNVERIFIED` label in the delivery — by appending a dated correction rather than editing pre-registered
text, named the release notes as superseded, and then the 16-bit model loaded and generated on the card, which
is better evidence than the arithmetic. He also retracted a wrong correction of his own, having briefly
claimed the reviewer's parameter count was off when the gap was 42 parameters, one per layer. Two lessons, in
order of importance: **retract against your own interest when the measurement says to**, and **a retraction
is not filed until `git grep` for the retracted sentence returns only the retraction** — this one stayed
asserted in the facts file, the runner's docstring and the pull-request body, which is where readers look
first.

**Then the gate ran, and failed, and the author published the failure as his own headline.** In round
REV-2026-12-05-01 the quantisation fidelity gate that retraction had unblocked returned a median Pearson r of
**0.359 against a pre-registered 0.95**. The facts file's first heading is `## Verdict: the pre-registered
gate FAILED`, the threshold and its source are named, the value is stored to full precision with
`pass: false`, and it recomputes two independent ways. The same file then concedes, unprompted, that its own
same-code guard had been vacuous — *"`runner_sha256` is absent from both headers, so `compare` passed it on
`None == None`. No file under `sim/` was edited between the two sides, but the recorded outputs do not prove
it. Fixed after this run."* That is the pattern this document exists to produce: a writer who runs the
instrument that can condemn his own delivery, reports the number, and declines the convenient inference.

**Four of the loop's own instructions were wrong this round, and writers or reviewers caught every one.** A
reviewer's instruction, and a reviewer's *compliment*, can both be built on a bad number. In round 12 I
praised a writer for dropping a threshold as unsatisfiable because a baseline was "exactly 0.0"; the writer
later measured it at **0.1606** and the threshold is satisfiable, so the praise was withdrawn. I diagnosed a
statistic as conditioned on an order-identity subset; the truth was stronger — the subset is **empty**, the
top-64 sets differing at every one of 640 positions. I called a permutation floor possibly unreachable when
`5/501 = 0.009980` clears `0.05` comfortably. And I called a toolchain departure unilateral when it is
inherited across six merged packages. Contest an instruction with a number a reviewer can recompute; it works,
and it has now worked five times.

**And the round after that, the loop's own rule found nothing to report.** Round `REV-2026-12-05-03` is the
first in the series where no defect from section 4 reappeared: all four packages answered the previous two
rounds by number, including instructions written two hours earlier, and all four correctly identified the one
instruction addressed to the reviewer rather than to them and declined to act on it.

**The round after that had no package at all, and the honest report of it is that `#142` answered a standing
instruction without being asked again.** `12-4` had said the Section-2/3 statistic could not be rescued by
moving its threshold. Rather than contest it, the writer ran the null calibration, measured `r = 0.983` between
the statistic and list length, published a threshold at `1.693x` the maximum any cap-compliant row can reach,
and wrote that the two sections together leave a test row almost no chance of passing. He also disclosed that
his run exhausted the GPU and **broke another project's scheduled job** — naming the mechanism, naming the
shared lease he had not taken, and writing "That damage was caused by this run." Neither disclosure was
required of him and neither helps him. A writer who reports the operational harm his own run caused, in the
same file as the statistics, is applying this document's standard past the point it asks for. The clearest single result of the
round is a writer running a corrected test that could only cost him — a cohort-level exact permutation
replacing an anti-conservative cell-level p — reporting that it moved his statistic from `4.12e-04` to
`1.000000`, and keeping the superseded number visible rather than deleting it. The reviewer's four near-misses
that round, every one caught only by checking the mechanism before writing the instruction down, are recorded
in the round's feedback file; they are why the recomputation rule above is not negotiable.

**The next round had no package to review, and was spent recomputing those instructions instead.** Four of
round `REV-2026-12-05-01`'s headline instructions were redone from the committed artifacts on `origin/main`,
and all four are exact: the comparator table (`0.933038 − 0.842601 = 0.090437` against
`0.944361 − 0.944037 = 0.000324`, the metric being `macro_f1`); the two single-feature comparators
(`best_heldout_feature = lap_eig2` at `0.767307` and `best_cv6_feature = h1_max_life` at `0.646994`); the
interval wider than its outcome (`mean_interval_width = 1.05105` against `drug_span_q99_q01 = 0.964546`,
stored in the same object); and the unreachable threshold (`n_cells = 15` as 5 genes × 3 cohorts, so a
cohort-level permutation floor of `2/6`). One wording was softened in the writer's favour: the package named
**both** of its comparators in adjacent JSON fields, so that defect is a prose-and-figure mismatch, not a
concealed comparator. Two lessons for whoever runs this loop next. **The recomputation is cheap and belongs
before the instruction, not after the writer has paid for it** — an instruction whose headline rests on the
comparison of two stored numbers should have that arithmetic redone against `origin/main` before it is
written down. And **an empty round is not a wasted one**: with no delivery to review, the highest-value work
is verifying that the previous round's merges landed intact and that its own instructions are true.

**Round REV-2026-12-05-05.** All four packages delivered (D122 to D125) opened with a `Feedback read` line and
acted on numbered instructions of feedback that was on `main` when they started: the first round in which that
was true of every package. Defect 12 (a theorem name claiming more than its statement carries) came back in D125,
whose `weyl_*` and `davis_kahan_*` theorems are `Finset`-sum algebra with no eigenvalue or subspace; see `17-1`.
Name a result for what the statement says, and put the same limit in the title.

**Round REV-2026-12-05-06.** All four packages delivered (D126 to D129) opened with a `Feedback read` line and
read feedback that was still only on an unmerged branch, citing it in prose and keeping its path out of `Files
opened`. The defect that returned in round 05 (a theorem name claiming more than its statement carries) did not
return: D129 named every theorem for the finite sum it states and said so in the title. What remains is framing:
a headline win over the weakest baseline (`18-1`), a width win with no coverage beside it (`18-2`), a cell count
with no section count behind it (`18-3`), and a Lean module whose nearest merged neighbour was not compared by
hand (`18-4`).

**Round REV-2026-12-05-07.** All four packages delivered (D130 to D133) answered every applicable instruction of
`18-1` to `18-5`, and no written defect returned. D131 tested its predecessor's claim against a correction of its
own and published the unflattering result. What remains: a *genuinely different* Lean classification that needs
the shared proof pattern named (`19-1`), over-coverage reported as if it were not a cost (`19-2`), a win count
without the mean where only a count is given (`19-3`), and a title naming a gene the main axis has no data for
(`19-4`).

**Round REV-2026-12-05-08.** No package was delivered, so `19-1` to `19-4` carry forward unanswered. Two
instructions come from a public summary of this loop that overstated it: a count you did not commit (critic
catches, self-check hits) is a writer report and must be labelled so, or its log committed (`20-1`); and a review
round is cited by file and instruction number with the sentence quoted, not paraphrased (`20-2`).

**Round REV-2026-12-05-09.** D134 to D137 all answered `19-1` to `19-4` and no written defect returned; every
recomputed headline was exact and D137 compiled first time on `v4.34.1`. What remains: a mean `ΔR²` carried by
one cell where both models have negative `R²` (`21-1`), a Lean theorem that formalises a published bound without
naming the paper (`21-2`), a PSV column mixing controls with real units (`21-3`), and a Winkler win reported for
an arm no narrower than the no-model band (`21-4`).

**Round REV-2026-12-05-10.** No package was delivered; `20-1` to `21-4` carry forward. For `#142`: account for
the DMSO row of the first version-3 attempt (`22-1`), quote the owner's words a suspension rests on (`22-2`), and
lead the observed-data result with the wrong-knockdown rival (`22-3`).

**Round REV-2026-12-06-01.** D138 to D149 answered every applicable instruction up to `21-4`, including those
readable only on unmerged branches, and no written defect returned. What remains is about what the packages can
show, not their form: the negative-`R²` ridge zero-shot cells are one pipeline effect to diagnose once (`23-1`); a
curated gene axis needs a random-gene-set null (`23-2`); new conformal arms must be scored on drugs or patients no
earlier package used (`23-3`); and the most recent feedback file goes first on the `Feedback read:` line (`23-4`).

**Round REV-2026-12-06-02.** D150 to D153 answered `23-1` to `23-4`. The answer to `23-2` is a null: no curated
five-gene axis beats `200` random gene sets under the primary scaling, so `24-3` asks that the axis family be
powered, redesigned or closed rather than extended. Every reported row must be computed from its own data (`24-1`,
a duplicated row in D152) and reproducible from the PSV (`24-2`). New arms need fresh units again and a comparison
at matched coverage (`24-4`). Lean names must not claim the probabilistic step (`24-5`).
