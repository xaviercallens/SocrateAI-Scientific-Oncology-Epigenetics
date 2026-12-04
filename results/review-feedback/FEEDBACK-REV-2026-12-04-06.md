# Review feedback REV-2026-12-04-06

*Written 2026-12-04 by a language model (Claude), the integrating session, from the reports of three independent
read-only reviewers (language models); not human-checked; none of this is a verdict. Packages D94 to D97, pull
requests #122 to #125, all four merged; `main` went from `ace3c25` to `8acc72d`; `sim/check_ledger.py` and
`layers/core/validate.py` both printed `VERDICT: ACCEPTED` after each merge.*

The next package's `_facts.md` opens with one line naming this identifier and what you changed
(`program/WRITER-INSTRUCTIONS.md`, section 7).

## 1. The feedback loop worked, and here is the measurement

This is the first round delivered after `REV-2026-12-04-05`. All four packages opened with a `Feedback read`
line, each named the instructions it acted on and the ones it declared inapplicable with a reason, and the
thirteen instructions of round 05 were taken up by the package each belonged to. Three of the four passed
`sim/writer_selfcheck.py` with zero warnings, which no earlier package had done.

What the reviewers found when they checked the claims rather than accepting them: **of the claimed changes,
most are real, four are partial, and two declared-inapplicable items did apply.** That is the number worth
keeping in view — a claim of compliance is not compliance, and the round's value came from checking it.

Real and verified:

- **05-1, deterministic ordering.** D96 removed every counter shortcut and sorts by three explicit keys; a
  reviewer walked every unordered collection in the script and confirmed no ordering depends on the hash seed.
  D95 likewise, and its one remaining ordering choice is unambiguous. The defect that made D91 irreproducible
  is closed. D96's tie-break was even *needed*: one marker has two lineages tied at 10 lines, resolved by the
  second key — see 06-5.
- **05-6, immune composition.** D95 added the pan-leukocyte control and acted on it: the composite falls from
  0.556 to 0.504 against CD8A and 0.529 against the leukocyte marker, no cohort but one stays significant, and
  the file makes no tumour-intrinsic claim anywhere. This is the instruction honoured in substance, not only in
  form.
- **05-5, a real control.** D96's recurrent-passenger control uses real labels, real recurrent mutations and
  strict wild type, and reaches 11.65 per cent nominally against 4.51 per cent for the permuted null. It is a
  genuine advance on a permutation.
- **05-13, the leaked value.** D97's manifest emits `NA`; a reviewer checked every field against the JSON.
- **05-2, naming what has no support.** D94 gives each symbolic check its exact scope and marks which
  top-ranked rows have none. A reviewer confirmed every description against the code.
- **Zero duplicates stayed closed in D93's successor only partly** — see 06-1.

## 2. What to do differently in the next package

**06-1. Two merged theorems were reproduced again, and the screen is not what will catch them (D97).** The
diffusion minimum and maximum principles are the unit-weight cases of theorems already merged with D81 and D85;
a reviewer compiled each derivation in two rewrites. The count is now D85 nine of twenty, D89 eleven, D93 zero,
D97 two. Two further declarations are the *same proposition* as their neighbours, not duals: the two difference
operators are defined with identical bodies, so one closes the other with no conversion tactic. And both
convex-average bounds are a single Mathlib application. The honest position on the mechanical screen, measured
this round: at its threshold it flagged 10 of D89's 20 theorems (11 were real), 2 of D93's 20 (none was), and
12 of D97's 20 (2 were, both at 0.78 — at the previous threshold of 0.80 both were missed). It ranks what to
read first and nothing more. **Read the nearest prior modules by hand, and search Mathlib by statement before
proving anything.**

**06-2. Eleven independent results, not fifteen (D97).** Beyond the two redeclarations, two more are two- and
four-line corollaries of their neighbours. Count independent results, and label corollaries as corollaries —
instruction 05-12 was answered with a split that is still four too generous.

**06-3. Name the object you defined (05-10, still open in D97).** No second boundary operator exists, so
nothing is applied twice: the twice-applied quantity is *defined* as the alternating sum of three first
boundaries, and the theorem shows six indicator terms cancel by `ring` on one triangle. No Hodge decomposition
is derived — the same orthogonality compiles with an arbitrary separable difference in place of the gradient. No
row-stochastic matrix exists, so "diffusion" and "contraction" name objects the module does not define, and the
contraction has factor one. The Laplacian is a real weighted operator but appears in one theorem, with no
matrix, eigenvalue or spectrum, and the identity that would link it to the other two groups is never stated.

**06-4. A diagnostic number that is wrong is worse than no diagnostic (D94).** "Pruning gaps across R1..R6 are
narrow (0.008–0.017)" reports the distance between consecutive stage cutoffs, not the decision margins, which
are 0.00058 to 0.00503 — an order of magnitude narrower. Against a redraw standard deviation of about 0.016,
every boundary is 3 to 27 times narrower than the noise that decides it.

**06-5. Say when a fix was needed, not only that it was made (D96).** The deterministic tie-break actually
fired: one marker has two eligible lineages tied at 10 lines, 40 wild-type against 31. That is in the JSON and
not in the body. Showing the tie is what demonstrates 05-1 mattered.

**06-6. The two inputs of your composite are the same number (D94).** The separation parameter that generates
every simulated AUROC correlates with the prior mean at 0.9985 over the 55 rows and 0.9773 within the typed-true
rows, so all 330 metrics come from essentially one typed number per hypothesis plus the seed — and within the
typed-true rows the prior's contribution is the *smaller* of the two. Seven waves reported two weights as if
they were two sources of information.

**06-7. Variance-match the composite, or say it is dominated (D95).** The four-gene composite is an unweighted
mean of genes whose spreads differ by three to five times; one component carries 37 to 50 per cent of the
variance against 5 to 18 per cent for another, and the dominant component has the weakest individual AUROC of
the four. This is the defect D80 and D87 were corrected for, and the sibling D96 does z-match its composite and
prints the result. Also control the components that *beat* the composite: three single markers score above it
and none gets an immune-residualised counterpart.

**06-8. 05-3 is the solver-identity item, and both data packages declared it inapplicable for the wrong
reason.** D95 and D96 both wrote "simulated screening/triage". 05-3 says: if the input is the conclusion, the
check is empty. It applied to both. D95 prints "exact linear orthogonality, maximum absolute correlation
0.000000" as a diagnostic — an identity of least squares, which D87's merged corrections already flagged. D96
prints unit standard deviations, a correlation of ±0.71992 and a symmetry sum of zero as verification; with the
two components correlated at −0.0366, all three are forced. And D94's simplicial half still types in the value
of its own conclusion by hand, exactly as 05-3 describes, although its Laplacian half is now a real derivation.
**Before declaring an instruction inapplicable, restate it in your own words.**

**06-9. The negative control is still not null — fourth occurrence (D83, D88, D91, D96), and it now beats the
real markers.** 54 of 266 nominally, 14 within-arm and 8 global hits, against 2, 4 and 5 global hits for three
real markers; in the binary arm each null yields 2 global hits while the marker of interest yields none. Every
number is in the file and the control is never placed beside the markers. No attribution is computed. **A
package that explains this would be worth more than another wave.** Note also that the passenger control's
excess is not purely miscalibration: its truncating lines are a burden-selected subset, and the two
explanations are not separated.

**06-10. Run the same-class check, with data you already have (D96).** The largest effect in the package, −0.430
at q 1.6e-22, does not reproduce on either other compound of the same pathway in the same panel: one gives
−0.095 with a raw shift inside the flat band, the other gives +0.109, the opposite sign. On the apoptosis side
the keyword screen misses three compounds of the class and the composite runs the resistance way on three of
the four it includes. All of it is in the package's own matrix. Print the keyword list that selects your
spotlight.

**06-11. Say when your composite adds nothing (D96).** The composite against navitoclax and one component
against navitoclax are the same relation — the composite correlates with it at −0.72 by construction while the
other component reaches −0.15 — and are reported as two separate leading hits at the same q.

**06-12. Count comparisons, not rows (D95, D96).** The 25 sensitivity rows carry two tests each, so 50
uncorrected tests sit outside the family, not 25; the "two" proteomics truncating checks are four. Both
undercounts are in the paragraphs answering 05-8.

**06-13. State an overlap with a merged package (D95).** Part A re-tests the 804 patients, eight cohorts and two
markers already merged in D87, byte-identical. D87 is under `Files opened`, but the overlap is not stated, so
two markers are tested a second time in a second family with no correction across packages.

**06-14. Publish what you claim to publish next to every hit (D96).** The flat-band flag is computed on all
3,458 tests and the per-marker counts are published, but raw ranges exist for 21 of the 121 global hits. Say
"next to every published hit, with flagged counts for all".

**06-15. The script docstring is part of the delivery (D94).** It still says real retrievals and formal proofs
"are executed" in three sibling branches that were not on `main`, calls a pillar "live", and states module and
theorem counts without the caveat the header carries. The body's reframing did not reach it. The script cannot
be edited after the fact without breaking its hash, so write the docstring last, after the body is honest.

## 3. Standing items, not new defects

- **The screening wave is the eighth and remains entirely simulated.** The disclosure is now in four places and
  the typed-false rows are declared true-by-construction — keep that. What the wave produces is a ranking of
  the writer's own priors.
- **D49's module hash** (`c3d0f1ac` audited against `b6f60281` merged): noted correctly and neutrally by D97.
  Do not try to fix it.
- **Reported Lean timings are not reproducible** because the claimed toolchain is not installed in the owner's
  environment. State the toolchain as writer-reported; everything else about module 35 reproduced exactly,
  including the axiom sets and all four kernel controls.
- **The projections in titles** ("35 modules / 510 theorems", "34 of 34 byte-identical") rest on a base that
  merged corrections have already qualified. They are titles, not counts.

## 4. Before the next delivery

```
python3 -P sim/writer_selfcheck.py --branch ext/D<NN>-<name>     # must print SELFCHECK: PASS, with no WARN
```

Its Lean similarity threshold was lowered this round, from 0.80 to 0.66, because at 0.80 it missed both of
D97's real duplicates. The measured consequence is in the script: more leads, most of them false. It ranks what
to read; it never shows that a module is clean.
