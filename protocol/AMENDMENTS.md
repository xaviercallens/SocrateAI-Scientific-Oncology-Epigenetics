# Amendments to PREREG-determinacy.md

Each amendment below was made **after** the screening data were seen. That is
stated here rather than hidden, because an amendment whose timing is concealed
is worth nothing. For each, the entry records what was ambiguous, which way the
decision cuts, and what the alternative reading would have produced.

---

## Amendment 1 — codebook gap: no code for an inclusion-criterion failure

**Raised by:** all six extraction passes, independently.

**The gap.** The protocol lists inclusion criteria I1–I4 and exclusion codes
E1–E6. An article that satisfies I1–I3 but fails I4 — it reports a trial-level
association with a confidence interval, but attaches no verbal strength
category to it and states no numeric threshold — has no code. Every pass
flagged this rather than forcing such articles into E3 or E4, which would have
been factually wrong: they *do* print a confidence interval, and they *are*
applied analyses of real trials.

**Resolution.** Add code **E7 — fails I4: no verbal strength category on the
association, and no threshold-dependent conclusion.**

**Effect on results: none.** These articles are excluded under I4 whatever code
documents the exclusion. The amendment is nomenclature only.

**Articles affected:** 32651542, 41906095, 39938127, and — under the strict
reading adopted in Amendment 2 — 37882339 and 28747249.

---

## Amendment 2 — I4 ambiguity: per-association or per-article?

**Raised by:** the divergence between pass A and pass B on batch 2. Across all
65 articles this was the **only** source of screening disagreement between the
two independent passes, and it affected **exactly two articles**.

**The ambiguity.** I4 reads: *"The paper assigns a verbal strength category to
that association, or its stated conclusion turns on a numeric threshold."* One
pass read the first limb per-association (strict); the other read it
per-article — a strength word anywhere in the surrogacy assessment satisfies it
(lenient).

**Resolution: the strict reading.** Two reasons, and the second is the one that
matters:

1. It is what the text says. *"to that association"* is singular and refers to
   the association being graded. The second limb stays article-level, since a
   conclusion is a property of the paper.
2. **It is conservative against our own hypothesis.** Both disputed articles
   are *indeterminate*: Zhan 2023 (r = 0.750, 95 % CI 0.228–0.937; on the R²
   scale 0.052–0.878) and Kataoka 2017 (R² = 0.283, 95 % CI 0.00–0.90) are each
   compatible with both weak and strong surrogacy. Including them raises the
   indeterminate share; excluding them lowers it. We adopted the reading that
   works against the result we were looking for.

**Sensitivity, both readings reported.**

| Reading | n | determinate | indeterminate |
|---|---|---|---|
| Strict (adopted) | 28 | 8 (29 %) | 20 (71 %) |
| Lenient | 30 | 8 (27 %) | 22 (73 %) |

Both fall inside the pre-registered corroboration band of 5–35 % determinate.
The ambiguity does not change the verdict.

**Residual, declared.** Saad 2019 (30709633) attaches no verbal label to its
trial-level R² and was retained on I4's second limb, because its conclusion
rests on numeric surrogate threshold effects. A surrogate threshold effect is a
minimum treatment effect, not a strength threshold, so this is the loosest
inclusion in the corpus. Both passes included it. Removing it would leave 27
rows and does not change the verdict.

---

## Amendment 3 — one statistic-type disagreement, recorded not resolved

**Yang 2022 (35155246).** One pass recorded the trial-level statistic as R²,
the other as r; the PubMed text strips the superscript and the abstract's
methods say only "correlation analysis ... by a weighted linear regression
model". We record **r**, the more conservative transcription, and flag it.

**Effect on results: none.** Under either reading the evaluation is
*determinate*: as r, the R²-scale interval is 0.594–0.630 (moderate
throughout); as R², it is 0.771–0.794 (strong throughout).

This was the **only** numeric or typing disagreement between the two passes
across all 65 articles. No confidence-interval bound differed anywhere.

---

## What the double extraction did and did not establish

It established that transcription is reliable: zero disagreements on any
confidence-interval bound across 65 articles screened twice.

It did **not** establish inter-rater reliability in the proper sense. The two
passes are not independent in training or disposition, as the protocol said in
advance. The agreement reported here is evidence that the numbers were copied
correctly, and nothing more.

---

## Amendment 4 — four borderline decisions in the disjoint set

Raised by the query-sensitivity extraction. All four were settled the same way
as Amendment 2: by checking which direction the decision cuts, and taking the
one that works against the hypothesis.

| Article | Issue | Decision | Determinacy if included |
|---|---|---|---|
| Huang 2024 | abstract never states the association is between treatment effects | exclude E2 | indeterminate |
| Ajani 2022 | conclusion rests on a LOOCV calibration criterion, not a strength threshold | exclude E7 | indeterminate |
| Shore 2025 | publishes a Bayesian 95 % **credible** interval; I3 asks for a confidence interval | exclude E3 | indeterminate |
| Bommier 2026 | "trials" are arms of real RCTs artificially re-paired, so not randomised comparisons | exclude I1 | indeterminate |

All four are indeterminate, so every exclusion *lowers* our headline figure.
Including all four would give 16 eligible articles and 3 determinate (19 %),
further from 29 % than the adopted 25 %, in the direction that favours us.

Both passes included Ajani and Shore, reading I4's threshold limb literally.
We overrode that convergent reading because Amendment 2 had already fixed the
limb as a threshold on association *strength*, and because the override is
conservative. The alternative reading is recorded here.

## Amendment 5 — one headline disagreement, immaterial

Ficek 2023: one pass marked the odds-ratio row as headline, the other the
rate-difference row. The abstract's conclusion states that rate differences are
more strongly associated than odds ratios, so the rate-difference row is
correct. Both rows are indeterminate; the choice changes nothing.

## Inter-pass agreement, disjoint set

54 articles screened twice. **One** inclusion disagreement (Huang 2024, settled
above). Two statistic-type disagreements (Roviello 2017, Zhao 2019), both on
articles whose superscripts PubMed had stripped; both are immaterial —
Roviello is indeterminate and Zhao determinate under either reading. Zero
disagreements on any confidence-interval bound.

---

# 16 November 2026 — non-benefit study and autoresearch-style loop

## Note IV wording reduced, as pre-committed

`PREREG-nonbenefit.md` fixed that with fewer than eight eligible
publications, note IV's sentence calling the pattern "the same confusion" as
study II would be reduced to the cases examined. Three were eligible. The
sentence was replaced in both editions.

## Non-benefit study: one coding choice not foreseen

The protocol listed verbal claims of "no benefit" without separating them
from "no significant difference". Leo 2026 and Shen 2026 use the weaker form.
They are recorded under their own labels (`not-observed`, `not-significant`)
and no count is drawn from this field. Direction: against the hypothesis that
authors over-claim.

## Small-sample simulations: scale reduced before any result

The first version (100 trees, 100 repetitions, 20 000 test points) was killed
by the execution time limit having printed nothing. It was rerun with 50
trees, 60 repetitions and 5 000 test points. No result of the first version
was ever seen.

## Autoresearch-style loop: two defects left in place

Found after the run, in code frozen at commit 604b81b and therefore not
altered: (1) the L1 penalty of H3 zeroes every coefficient on the colon trial
and on the self-test, so H3 is not a real test there; (2) for H9 on the colon
trial the two cross-validation repeats return z = −0.74698 and +0.74698,
unexplained. Neither changes a keep/discard decision. `autoresearch_posthoc.py`
was written after reading the results and is labelled exploratory.

## Prostate positive control: run on 16 November 2026, verdict uninformative

Run once, with the code and the three directions exactly as registered
(commit f8e6c7c; the directions had been stated from memory and were not
checked beforehand, at the first author's decision). P3 detected the largest
injected signal in 36 % of replicates, below the 50 % required, so the
registered verdict is "uninformative whatever P2 shows". P2 itself passed
(z = −3.67, three signs as expected) and is reported, but the verdict is not
upgraded on that account.

Consequence for note V, stated here rather than by editing the note: its
"personalisation not found" results come from a harness now measured as
insensitive, and should be read as "could not have been found with this
harness at these sample sizes".

Observation, not planned: the unspiked permutation distribution of the
cross-fitted metric has a 95th percentile of +2.18, above the +1.64 a
standard normal would give. Thresholds for this metric must therefore come
from permutation, as they did here, never from the normal table.

## G0.2 Lean gate: examiner invocation changed before any compilation

2026-11-17. The first launch of `sim/lean_gate.py` (as registered at commit
39facef) stopped with `FileNotFoundError` while printing its header: the
examiner directory `/mnt/data/home/<user>/lean-builds/anse-formal-lake` holds
a built `.lake` (Mathlib tag v4.34.0-rc2) but no `lean-toolchain` and no
lakefile, so `lake env lean` cannot run there. **No file had been compiled and
no result seen.** Change: the examiner reads its pin from the Mathlib package
and calls `lean +leanprover/lean4:v4.34.0-rc2` directly with `LEAN_PATH` set
to that directory's built packages. Controls, audit copy, producer gate and
verdict table are unchanged. Direction of the deviation: none intended; the
examiner stays independent of `lean_runner` and of the producer environment.

## G0.2 Lean gate: run on 17 November 2026, verdict not established

Run once after the amendment above (commit abe8686). All four controls
behaved as required. The shipped file does not compile in the producer
environment (Lean v4.34.1, Mathlib v4.34.1), so the registered verdict is
"not established at this pin". Two deviations from the registered procedure,
neither able to change that verdict:

1. **The examiner did not work.** Its environment answered "incompatible
   header" on a Batteries olean: those libraries were not built by the
   toolchain their Mathlib package names. The examiner line of the log
   ("0 of 21") therefore reflects a broken environment, not the file. Had the
   producer gate passed, the verdict would have been "uninformative".
2. **`lean_runner` reports one row per file on a compile failure**, not one
   per theorem, so the log reads "0 of 1".

Exploratory, after reading the verdict (`results/lean_gate_diagnostic.txt`):
six errors in four theorems (`ripsSimplex_empty`, `ripsValue_le_iff`,
`sqrt_not_lipschitz`, `sqrt_holder_half`); two are identifiers that no longer
exist in this Mathlib (`Finset.not_mem_empty`, `div_lt_div_iff`). This is
compatible with Mathlib drift but does not show that the file ever compiled:
the repository pins no version. Lean replaces a failed proof by `sorryAx`,
which then reaches `ripsValue_lipschitz` and `pipeline_stability`.

## 2026-11-17 — G1 screen: status of the named examiner

`PREREG-G1-prior-art-screen.md` §6 names "a human reading by Aurélia Callens"
as the examination step. After the result was committed, the owner clarified
that Aurélia Callens is a biology student who is learning with the project.
Change: her readings are recorded as a student's human readings
(`cours/CARNET.md`); a verdict of the screen changes or becomes final only
after a qualified person has read the paper concerned. Direction of the
deviation: **against** the hypothesis-friendly reading — it makes the
examination harder to discharge, and leaves all three verdicts provisional.
No verdict is altered by this entry.

Process note: commit `95f4a04` (the course) states in its message that this
entry was recorded; the script that writes it had failed, and the entry was
added in the following commit.

## 2026-11-17 — G1b: the agent redoes the family 2 search

`PREREG-G1-prior-art-screen.md` §5 said that after a failed retrieval control
the family 2 search was "to be redone by a human". `PREREG-G1b` has the agent
redo it with three new fixed queries while the human readings are pending.
Direction of the deviation: neutral as to the hypothesis; it weakens the
independence of the redo. The human redo remains owed and the family 2
verdict stays provisional.


## 2026-11-17 — G4d: valley criterion tightened before any data was read

While writing `sim/methylation_bimodality.py`, and before any beta value or
any control was computed, the agent saw that the valley criterion of
`PREREG-G4d` §3 ("density in [0.4, 0.6] lower than in both end bands") would
be met by pure chance about one time in three on uniform data, where the
bimodality coefficient also sits at its threshold of 5/9. The negative
control "uniform" would then fail by construction. Change: the valley is
true only if the density in [0.4, 0.6] is **less than half** the density in
each end band, [0.0, 0.2] and [0.8, 1.0]. Direction of the deviation:
against the hypothesis; "bimodal" becomes harder to obtain. Controls,
thresholds and verdict table are otherwise unchanged.

## 2026-11-17 — G3.1: second gate run after an examiner failure on an optional theorem

First gate run (`results/lean_gate_methylation_log_run1.txt`): the five
required theorems were clean in both environments; `no_collab_unique`
(stretch) also; `jacobian_is_derivative` (optional by `PREREG-G2.1-G3.1` §2)
was clean in the producer environment and **failed in the examiner**
(Lean v4.34.0-rc2: `ring_nf made no progress` after `convert`). The agent
had passed all seven names as required, so the script printed
UNINFORMATIVE. The proof body of that one theorem was rewritten to avoid
`convert` (statement unchanged) and the gate was run a second time. Both
logs are kept. Direction of the deviation: a second run favours the
hypothesis; it is limited to an optional theorem, the five required ones
passed in run 1, and the protocol did not fix the number of runs. The
episode shows the examiner environment doing its job.

## 2026-11-17 — G2.2/G2.3: first enclosure run UNINFORMATIVE; negative control 2 redesigned

First run (`results/enclosure_log_run1.txt`, 1,804 s): both enclosures valid,
half-widths below 1e-22; positive controls 1 and 2 passed; negative controls
1 and 3 passed; **negative control 2 failed**, so the pre-registered verdict
of that run is UNINFORMATIVE and stands.

Cause, found after the run: the control corrupted the cubic Taylor
coefficient by 1e-3 on one step. With a step of 5e-6 this moves the
polynomial by about 1e-19. The script recomputed the defect honestly and
returned a valid enclosure of half-width 2e-20, which still contains the
true solution. The checker was right and the control was wrong: the
corruption was too small to make the certificate bad at the 1e-10 target.

Change for a second run: negative control 2 corrupts the **linear**
coefficient by 1 (a displacement of about 5e-6 over one step, far above the
tube radius of 1e-8); negative control 3 uses the same corruption. Nothing
else changes: method, constants, steps, degree, targets, the other controls.
Direction of the deviation: favours a pass, and it is made after seeing a
result. It is justified only by the control having been mis-sized; readers
should weigh the second run accordingly. The first-run enclosures and the
second-run enclosures are compared in the log of the second run.

## 2026-11-17 — G3.2: two gate runs; hypotheses of three statements lighter than registered

First gate run (`results/lean_gate_region_log_run1.txt`): the six registered
theorems were clean in both environments, but the file also contains a
helper lemma, `offdiag_h`, without its `#print axioms` line; the strict gate
counts any unaudited theorem as a failure and printed NOT ESTABLISHED. The
audit line was added (no proof or statement changed) and the gate rerun,
as `PREREG-G3.2` §3 allows; both logs are kept.

Statements as proved, against the registration: `asym_stable`,
`no_asym_outside` and `diag_unique` were registered "for any positive
constants"; the proofs need fewer positivity hypotheses and the Lean
statements drop the unused ones (k1 in the first and third; k1 and k2 in the
second). The theorems proved are therefore slightly stronger than
registered, not different. No conclusion is changed.

## 2026-11-17 — G3.3: hypotheses lighter than registered

The four uniqueness theorems were registered with k1, k2, k3, k4 > 0, all
collaborative constants ≥ 0 and both points in the open simplex. The proofs
do not use all of these, and the Lean statements drop the unused ones (for
example `unique_of_a_d_zero` needs only k2, k3 > 0; `unique_of_b_c_zero` does
not need u + m < 1). The theorems proved are slightly stronger than
registered, not different. One gate run; the helper lemma `pos_of_pos_mul`
carries its audit line.


## 2026-11-17 — Citation corrected: Sontag, Lorincz and Luebeck (2006)

The paper found at rank 8 of the G1c semantic screen (PMID 16806276,
doi 10.1016/j.jtbi.2006.05.012, *J Theor Biol* 242:890–9) was cited in
several files, including result files, as "Sontag, Lorincz, Singer". The
third author's name came from the agent's memory and was wrong: the PubMed
record gives Sontag LB, Lorincz MC, Luebeck EG. The scripts' logs carried
only the PMID and title, which were right. The name is corrected everywhere;
no verdict depends on it. Also noted: the *Phys Rev E* 2016 paper on
nucleosome occupancy lists Sneppen K, Dodd IB (the bioRxiv version read
lists them in the other order).


## 2026-11-20 — G3.4: what differed from the registration

- **Script repaired before its first complete run.** The first execution of
  `sim/threshold.py` stopped on a programming error (a sign taken on a
  symbolic value) after printing the four roots of the discriminant and
  before any count of steady states. Three things were then changed: the
  sign function; the choice of sample points (midpoint of each gap between
  discriminant roots); and the line that evaluates prediction P1, which was
  wrong as first written. The agent had seen the four discriminant roots,
  not the counts, when it rewrote that line. The predictions themselves are
  those of the registration, unchanged.
- **Two discriminant roots change nothing.** The discriminant has four roots
  in (0, 10]; the count changes at two of them. The other two (near 0.1227
  and 1.9306) correspond to multiple roots that are complex or outside the
  simplex. Predictions P1 and P3 are about changes of the count and are
  confirmed as written.
- **Negative control weaker than it looks.** With a = d = 0 the polynomial
  drops to degree 3 and its leading coefficient vanishes at one θ of the
  range, so the prose lemma's hypothesis does not hold for the control
  system; its count of 1 rests on one exact sample and on theorem
  `unique_of_a_d_zero` (A-005), not on the lemma. The lemma's hypotheses do
  hold for the system studied.
- **Lean statement chosen after the computation, and stronger than
  registered.** The stretch was registered as uniqueness "at one rational θ
  below θ_lo". After the computation the agent looked at the coefficients of
  the eliminated quartic and saw that the four lower ones are negative for
  θ up to about 0.676; the theorem proved covers every θ in (0, 2/3] and
  needs only u > 0. It does not reach the threshold (about 0.957): between
  2/3 and the threshold, uniqueness is tier C only.
- **Two gate runs.** The first failed on a missing import
  (`Mathlib.Data.Real.Basic`); log kept as
  `results/lean_gate_threshold_log_run1.txt`. No proof was changed between
  the runs.
- **A finding against the earlier results' weight.** The bistability window
  is narrow (θ from about 0.957 to 1.037). The G3.1 witness was found by
  fitting constants to three chosen points, which may explain it; whether
  the published model is as fragile at biologically estimated constants is
  not known and is not claimed.


## 2026-11-20 — G4e: nothing changed after the run; what the failed controls mean

`sim/demethylation_memory.py` was run once and not modified afterwards. The
verdicts are those of the registered table.

- **Clone dataset uninformative, by a design error of the registration.**
  The control "sites unaffected in the treated bulk must be high in the
  clones" assumed that the treated bulk shows which sites the drug hit. It
  does not: the treated bulk of GSE149255 is almost unchanged (median
  difference +0.01 at sites high in the mock), while every clone is strongly
  demethylated. The set S built from the bulk is therefore mostly noise, as
  the label-shuffle control shows (21 % against a bar of 5 %). The registered
  verdict UNINFORMATIVE stands. The predictions D1 to D3 are **not** judged.
- **Assumption not in the registration.** The file of GSE149255 names its
  columns SAMPLE 1 to 11 and the GEO records do not say which sample is
  which; accession order was assumed. The two first columns have a mean
  beta near 0.59 and the nine others between 0.36 and 0.47, which fits that
  order but does not prove it. For GSE51810 the records carry the labels.
- **Filter.** The detection p-value filter was applied (both files carry
  the column), as registered conditionally.
- **Exploratory script.** `sim/demethylation_memory_explore.py` was written
  after the registered run, to describe the clones against the mock bulk and
  the shape of the recovery. Its numbers are tier X (ledger X-005). One of
  them goes against the digital picture the agent had registered as D1: the
  clones' values are spread over the whole range.
- **Reading, against our hypothesis.** The registered sentence "D2 and T1
  both refuted: the data contradict persistent demethylation" does not
  apply (T1 is confirmed). But T2 is refuted and 85 % of the sites are still
  rising: for most sites of this experiment the simplest reading is a slow
  return, not a stable second state.


## 2026-11-20 — G4f: registered run uninformative; an exploratory continuation was added

- The registered run of `sim/which_sites_stay.py` stopped at its controls:
  the set STAY has 1,931 probes of Infinium design I and 81 of design II,
  below the registered minimum of 100 per design. Verdict UNINFORMATIVE, as
  registered. H1 to H4 are not judged.
- After that verdict, a flag `--explore-design-I` was added to the script.
  It continues past the failed control and restricts STAY, BACK and T to
  design I probes. Nothing else differs from the registration: same
  definitions, same thresholds. The output prints CONFIRMED or REFUTED
  beside each hypothesis; in this continuation those words only say on
  which side of the registered threshold the number falls. The results are
  tier X (ledger X-006) and are worded as such everywhere.
- This change favours a positive reading: it was made after a failure and
  removes the obstacle. It is defensible (one probe chemistry, no
  stratification needed) but it was not planned.
- Why the imbalance matters: within T, 4.5 % of design I probes are STAY
  against 0.5 % of design II probes, and the median recovery at day 68 is
  0.58 against 0.80. Design I probes lie in CpG-dense regions and read a
  wider range of beta. The registration did not anticipate this.
- The shuffle control of H3 was not recomputed in the continuation; the
  observed AUCs (0.99, 0.91) are far from the shuffled range seen in the
  registered run.
- Not checked: copy number (chromosome 18 has an unusual STAY to BACK
  ratio, 0.79 against 0.18 overall), cross-reactive or SNP probes, and
  whether the two "knockout" series are what their GEO labels say (both
  carry the characteristic "DNMT3B KO"; one title reads "1KO").


## 2026-11-20 — G4g: one wording bug fixed after the run; reading of the result

- `sim/confirm_other_lines.py` was run once. Its last line printed
  "C2 UNINFORMATIVE" although the prediction line above it printed
  "C2 ... REFUTED": a programming error in the sentence, not in a number.
  The sentence was corrected and the script rerun; the two logs differ by
  that line only (`results/confirm_other_lines_log_run1.txt` kept).
- The registered verdict is the third row of the table: reproducible in
  HCT116 across laboratories and drugs; not shown to be general.
- Lines not evaluable: RKO, SW480 and COLO205 have almost no probe that
  drops by 0.2 at day 3, while COLO201 and DLD1 have more than 60 %. Such a
  spread between lines was not anticipated; whether it reflects the drug's
  effect, the timing, or sample handling was not examined.
- HCT116 itself: 10.9 % of probes eligible, 581 STAY and 2,446 BACK probes.
- The agent had written "C1 likely, C2 uncertain". C2 is not close: several
  lines are below 0.5, that is, the HCT116 "stay" probes recover slightly
  faster than the "back" probes there.
- What the pair C1 confirmed, C2 refuted allows one to say: the set is a
  property of the sites **in this cell line**. It does not say why. A
  line-specific chromatin state is one reading; a line-specific genetic
  feature (copy number, a deletion) is another; neither was tested.


## 2026-11-20 — G4h: no deviation; how far the numbers can be trusted

`sim/chromatin_lag.py` was run once and not modified. Notes for the reader:

- The odds ratio of 293 for H3K36me3 is the ratio of 23.3 % to about 0.1 %,
  that is about 2 lagging probes out of 1,931 inside a peak. With 2 probes
  the size of the ratio is unstable (interval 114 to 700); what is solid is
  that lagging probes are almost never in H3K36me3.
- The odds ratio of 56 for H3K27me3 compares 2.6 % (about 50 probes) with
  almost none. K2 is confirmed as registered, but 97 % of the lagging
  probes are **not** in an H3K27me3 peak: the guess "Polycomb targets" made
  from the gene names does not describe the set.
- K5 fails on the Caco-2 side. That side had little power, which the
  registration did not foresee: the Caco-2 H3K36me3 map covers 0.5 % of the
  probes against 3.4 % for HCT116 (an older, sparser ENCODE experiment),
  and in Caco-2 the median recovery at day 21 is already 1.0, so there is
  little difference left to explain. The registered verdict stands: the
  cross-over is not shown.
- The negative control passed close to its bound (1.19 for an allowed
  0.8 to 1.25): gene-rich regions keep some H3K36me3 a megabase away.
- A consequence for our model, against it: the equations of
  `program/MODEL.md` let methylated sites recruit methylation. These data
  point to recruitment by a histone mark that the model does not contain.


## 2026-11-20 — G3.5: the script was corrected after its first run, in our favour

`sim/histone_input.py`, run 1 (`results/histone_input_log_run1.txt`),
printed M1, M3, M4 and M5 **REFUTED**. Cause: the script, written before
any output was seen, assumed that the discriminant would have a single
root and took its **last** root as the threshold. The discriminant has two
roots in the range, near 487.63 and near 8631.93. The exact count printed
by the same run is 3 | 1 | 1: the number of steady states changes at the
first root only; at the second, a double root appears outside the open
simplex and nothing changes inside.

- Change: the threshold is now the root at which the count changes, which
  is what the registration says ("the σ at which the number of steady
  states in the open simplex changes"). M1 to M5 are evaluated at that
  root. Nothing else was changed.
- **Direction: the change turns four REFUTED into four CONFIRMED.** A
  reader should check it: the counts 3 | 1 | 1 and the two roots are
  printed identically in both logs; only the lines under PREDICTIONS
  differ.
- M4 in run 1 was measured at the wrong root (slope −0.001, no slowing
  down, as expected far from a fold). At the true threshold the slope is
  −0.505.
- M4 is a postdiction: the absence of a plateau (G4e) was known before
  model H was written.
- Lean: the bound σ ≥ 500 was chosen after the computation, as the
  registration declares. Two differences from the registered wording: the
  theorem assumes m > 0 as well as u > 0, and the proof does not use a
  sign pattern of the quartic in u (none has a single sign change); it
  eliminates u instead of m, so that σ enters linearly and disappears from
  the uniqueness step. The file is generated by `sim/gen_histone_lean.py`;
  Lean checks the generated certificates.
- The owner asked for "a histone-mark feedback". What was built is an
  input, because the records screened support recruitment by H3K36me3 and
  no return path from DNA methylation to that mark
  (`results/g3_5_histone_input_screen.md`). The narrowing is the agent's.


## 2026-11-20 — G4i: no deviation; what the confirmation is worth

`sim/histone_reader_ko.py` was run once and not modified.

- D1 to D4 confirmed, D5 refuted as expected: without DNMT3B the mark
  keeps an advantage (AUC 0.63). Model H with e = 0 predicts none. Either
  another enzyme reads the mark, or the mark stands for something else
  (gene bodies, replication timing); not tested.
- The confirmation was expected: the source paper states that gene-body
  remethylation requires DNMT3B, and the G4f exploratory log already
  showed the returning sites returning less in this series.
- There is one culture per series. The intervals are bootstrap intervals
  over chromosomes within a culture; they say nothing about what a second
  culture of the same line would give.
- Outside the mark the recovery is also lower in the DNMT3B-deficient
  series (0.40 against 0.54): part of the loss is not specific to the mark.
- The model agreeing with G4h proves nothing (it was built from G4h). G4i
  is the only test of model H on data not used to build it, and it is a
  reproduction.


## 2026-11-20 — G4j: no deviation; what the confirmation is worth

`sim/mark_dose.py` was run once and not modified. Its coverage function
was checked beforehand on made-up intervals (`--selftest`), without data.

- S1 to S8 confirmed. Eight confirmations out of eight is a reason for
  suspicion as much as for comfort: the thresholds registered for the new
  predictions were low (AUC ≥ 0.55), and S4, S5 follow from G4i if NEAR
  probes are simply marked probes that the peak caller missed.
- That is the simplest reading and it is modest: the called peaks are a
  few hundred bases wide in a mark that covers whole gene bodies. 3.4 % of
  probes are inside a peak, 18.7 % have a peak within 2,500 bases. The
  yes/no measure of G4h and G4i undercounted the marked region.
- The shift control passed narrowly: AUC 0.529 (limit 0.55), ρ +0.037
  (limit 0.05). Peaks moved by a million bases still carry a little
  information, so part of the association lives at a scale larger than a
  gene. The registered limits were not changed.
- The other laboratory gives a much weaker contrast (AUC 0.61 against
  0.81). Drug, day and eligibility rule differ; the comparison of sizes
  means nothing.
- Caco-2: both groups are close to full recovery at day 21 (medians 1.04
  and 0.99); the AUC of 0.62 rests on small differences.
- Descriptive only: by dose class the curve is a step (0.23 at dose 0,
  0.75 to 0.93 above) and flat in the DNMT3B-deficient series (0.14, then
  about 0.20). Not registered; arrays average over cells; no claim about
  the model's threshold is drawn from it.
- Not causal. One culture per series in GSE51810.


## 2026-11-20 — G4k: no deviation; a prediction of ours refuted

`sim/transcription_or_mark.py` was run once and not modified. Its
stratified AUC was checked beforehand on made-up numbers (`--selftest`).

- T2 refuted. We predicted that the mark, at fixed expression, would carry
  more than expression at fixed mark. It is the reverse: 0.676 against
  0.754, difference −0.078 (−0.115 to −0.042). The registered verdict is
  "both go with recovery; not separated".
- T1 confirmed, but half of the raw association goes when expression is
  held fixed (0.807 becomes 0.676; 0.5 means none).
- T5 refuted by a hair (0.548 for a bar of 0.55, interval above 0.5). The
  bar is not moved. In Caco-2 both groups are near full recovery at day
  21, as noted in G4j.
- Two readings fit and this analysis cannot choose. (a) The mark does the
  work; peak calls measure it badly; the gene's expression is a better
  measure of the true level of mark. (b) Transcription favours
  remethylation by a route that does not pass through this mark.
- Descriptive, not registered: without DNMT3B the association of
  expression with recovery is nearly gone as well, and at fixed
  expression the mark has no advantage left (0.489). Under reading (b),
  the other route would also need DNMT3B. This is one culture.
- Choices made at registration that a reader may question: the polyA
  RNA-seq experiment ENCSR000CWM was taken for HCT116 because the many
  total RNA-seq experiments of the line were not examined for their
  conditions; ten expression classes; probes naming exactly one gene.


## 2026-11-21 — G4l: UNINFORMATIVE, control L1 failed

`sim/setd2_knockout.py` was run once (`results/setd2_knockout_log.txt`).
Before the run, its self-test failed because the *expected* value written
in the test was wrong (2·4 + 3·2 instead of 2·5 + 3·2 for a window of five
bases); the expectation was corrected, the code was not touched. No data
had been read at that point.

- L1 failed: gene-body probes inside a called H3K36me3 peak, EV 28.8 %,
  KO 21.0 %; the bar was KO ≤ half of EV. The run stopped before the
  predictions; Q1–Q4 were not computed.
- Likely reason, the agent's reading: peaks are called relative to the
  input of the same cells, with no spike-in, so a global loss of the mark
  does not have to show as a loss of peaks. The control was badly chosen
  for that reason; the risk was noted in the registration (§2) but the bar
  was not changed. The paper shows the loss by Western blot (tier L).
- **Seen in this run, beyond the controls**: medians of β on eligible
  gene-body probes, day 0 / 5 / 15 / 39 — EV 0.932 / 0.497 / 0.562 / 0.545,
  KO 0.938 / 0.532 / 0.624 / 0.653. The KO line drops less and regains
  more, in agreement with the paper's statement of higher levels in KO.
  This is not a comparison between regions, but it is outcome information
  and any later analysis of these data must declare it.


## 2026-11-21 — G4l-b: what the run says, and where its verdict line misleads

`sim/setd2_knockout.py --l1-from-paper` was run once. The only code change
since G4l is the option that skips L1 (five lines; `git diff f91f3a1`).

- The verdict line printed by the script, chosen from the registered
  table, is "the advantage of transcription survives the loss of the
  mark". **That wording does not fit the numbers**: Q3 is refuted because
  transcription has no advantage in either line (0.493 in EV, 0.492 in
  KO), not because an advantage survived. The table did not foresee the
  case "no advantage in the control line". The line is left as printed;
  the ledger gives the reading.
- Q1 refuted narrowly (0.547 for a bar of 0.55, interval above 0.5): the
  mark's advantage at fixed transcription exists in EV but is small,
  against 0.68 in HCT116 (G4k).
- Q2 confirmed: that small advantage is gone in KO (0.492; difference
  +0.059, +0.046 to +0.073). This is the only result here that fits model
  H's reading, and it is small.
- Against model H, seen before G4l-b was registered: the KO line as a
  whole drops less and recovers more (median R39 0.32 against 0.10).
  Model H with no mark predicts less recovery. Other differences between
  the clone and the control (proliferation, which the paper reports as
  lower in KO after DAC; other roles of SETD2) could explain it; not
  tested.
- Different cell type (kidney), drug schedule (one pulse) and platform
  (EPIC) from G4e–G4k; the HCT116 associations are not reproduced here.


## 2026-11-21 — E1-a, the test of E1 changed before any data was read

Found by the self-test on synthetic data, before the series matrix of
GSE75133 was downloaded. Direction: **it makes P1 easier to confirm than
the registered statistic would have, and removes three verdicts.**

- With three experiments and four labels, a relabelling keeps a given
  chemical "aligned" (same role in the three experiments) once in 16.
  So for the statistics registered in
  `protocol/PREREG-E1-exposure-methylation.md` (counts against the
  vehicle), p cannot go much below 1/16 = 0.0625, whatever the data. The
  bar p ≤ 0.05 was out of reach by construction. The self-test showed it
  (planted effect, p = 0.055).
- P1 now uses the number of moved probes summed over the **six pairs of
  labels**, which does not depend on which label is the vehicle. With
  effects in two chemicals or more, p can go down to about 0.005. With
  an effect in one chemical only, the floor of 1/16 remains: **P1 can
  only be confirmed if at least two of the four conditions differ from
  the rest in distinct ways.**
- P2, P3, P4 (one chemical each) keep their registered statistic but
  give **no verdict**; the observed count, the relabelling distribution
  and their ratio are printed.
- The self-test now plants two effects. P5, P6 and the controls are
  unchanged.

## 2026-11-21 — E1 and E2, after the runs

E1 (`sim/exposure_methylation.py`), one run. A first launch stopped at
`import numpy` before reading anything and was relaunched; no code
change. P1 and P5 REFUTED, P6 CONFIRMED. Not foreseen: hold-out
agreement below 0.5 for two chemicals (0.443, 0.402); not investigated.
The test has little power and does not show that the chemicals do
nothing.

E2 (`sim/exposure_work_income.py`), one run, no change.

- The printed verdict combines two rows of the registered table ("follows
  income but not manual work" and "no single social direction"); both
  apply.
- Not foreseen: for PFOS and PFOA the raw medians are higher in manual
  workers (12.8 against 10.5) while the stratified AUC is below 0.5.
  Manual workers are mostly men and men carry more PFOS; within sex and
  age, manual workers carry less. The stratified figure is the
  registered one.
- Many cells of the occupation table are empty (fewer than 10 per
  stratum): the urine and serum measures cover a third of the sample.
- The cancer lines are descriptive: all intervals include 0.5.

## 2026-11-21 — E3, after the run

`sim/pesticides_organic.py`, one run on the data. Before the run the
synthetic self-test failed once (+0.231 for a planted +0.200 with 6,000
draws); the synthetic sample was enlarged to 60,000 (+0.196). No data
had been read, and the tolerance was not changed.

- O2 is refuted **in the opposite direction**: organic buyers have more
  DMTP (0.556, interval above 0.5), and more 2,4-D (0.540). Not
  foreseen. A possible reason, not tested: these metabolites are also
  present on fruit and vegetables, and buyers may eat more of them; and
  "bought any organic food in 30 days" does not mean an organic diet.
- I1 is refuted in the opposite direction too: DMTP, TCPy and 2,4-D are
  higher at high income.
- The farm lines print "AUC nan": no stratum has 10 farm workers. They
  are UNINFORMATIVE as expected; the printed interval there is
  meaningless.
- The cancer line (+2.8 points at high income) is descriptive. It counts
  living people who report a diagnosis.

## 2026-11-21 — E4, after the run

`sim/autoresearch_income_diet.py`, one run, no code change.

- A5 is CONFIRMED as registered (the income coefficient shrinks by 62 %
  on the locked control) **but the figure is not robust**. A check made
  after seeing the output (post-hoc, tier X; not in the registration)
  refitted the reference and the final model on each part:

  | Sample | cancer deaths | reference | with tobacco and cotinine | final model |
  |---|---|---|---|---|
  | development | 526 | 0.822 | 0.850 | 0.816 |
  | locked control | 350 | 0.909 | 0.961 | 0.964 |
  | all adults | 876 | 0.856 | 0.893 | 0.870 [0.824, 0.919] |

  On all adults the coefficient shrinks by about 10 % (27 % with tobacco
  alone). The two halves differ by chance more than expected; the
  registered reading (locked control) is the favourable one. The honest
  summary is that most of the income gradient is **not** accounted for.
- Direction of this note: against the registered conclusion.
- In the final model education has a hazard ratio above 1 at fixed
  income (1.09 per standard deviation); income and education are
  correlated and the sign should not be read alone.
- The "missing" indicators of the three diet variables are the same
  column; their intervals are meaningless (the ridge penalty keeps the
  fit defined).
- Alcohol on the recall day has a hazard ratio below 1 (0.91). One day
  of recall, and people who are ill drink less: not a protective effect.

## 2026-11-21 — E5, after the run

`sim/epigenetic_clocks.py`, one run, no code change. M1 to M7 CONFIRMED.

Checks made after seeing the output (post-hoc, tier X; not in the
registration), cancer death per standard deviation of acceleration:

| | people | cancer deaths | GrimAge2 | Horvath | pack-years estimate |
|---|---|---|---|---|---|
| no past cancer at examination | 2,186 | 201 | 1.391 [1.213, 1.594] | 1.226 [1.059, 1.420] | 1.444 [1.272, 1.638] |
| the same, with tobacco in the model | 2,134 | 199 | 1.245 [1.052, 1.474] | 1.194 [1.030, 1.384] | 1.344 [1.118, 1.615] |
| never smokers only | 1,013 | 75 | 1.316 [1.037, 1.670] | 1.240 [0.972, 1.581] | 1.143 [0.905, 1.444] |
| deaths in the first two years left out | 2,066 | 186 | 1.191 [1.001, 1.417] | 1.185 [1.016, 1.383] | 1.270 [1.048, 1.538] |

- Direction: these checks weaken the registered figures (1.337 becomes
  1.19 to 1.25) without removing them.
- Why they were made: people who reported a past cancer have a higher
  acceleration (AUC 0.563), so part of M3 could be an existing cancer.
- Reading that the registration did not foresee: the methylation
  estimate of pack-years predicts cancer death **beyond declared
  smoking status and cotinine** (1.351). "Beyond measured tobacco" may
  therefore still be tobacco, measured better by methylation than by a
  questionnaire. In never smokers that estimate no longer predicts
  (1.143, interval through 1) while GrimAge2 still does (1.316), on 75
  deaths only.
- M7 is confirmed but small (-0.058).

## 2026-11-21 — E6, after the run

`sim/grimage_components.py`, one run, no code change.

- **E6 corrects the reading of E5.** E5's "beyond measured tobacco"
  (1.337) used declared status and cotinine. With the methylation
  estimate of pack-years added, GrimAge2 acceleration no longer predicts
  death from cancer (1.068, 0.847 to 1.345), and none of the nine other
  components does. The E5 verdict line stays as printed; ledger row
  C-025 now points to C-026.
- Caveat on N3: the pack-years estimate is one of the components of
  GrimAge2, so adjusting for it removes part of the clock from itself.
  The component table (N2) does not have that problem and gives the same
  answer.
- Not foreseen: several components go with lower income at fixed tobacco
  (B2M, cystatin C, TIMP1, CRP, HbA1c) without predicting cancer death.
  Lower income does leave a trace in blood methylation beyond tobacco;
  it is the step to cancer death that is not shown.
- Not foreseen: measured HbA1c has a hazard ratio below 1 (0.812, upper
  bound 0.995). Descriptive, one of many lines; not interpreted.
- The summary line of N4 reads "REFUTED" because it required both lead
  and body-mass index; body-mass index alone is clearly associated
  (+0.218).

## 2026-11-21 — E7, after the run

`sim/clock_vs_blood.py`, one run on the data. Before the run the
self-test stopped on two coding slips (an array treated as a table; the
code "50 years or more since quitting" filtered out before being read).
Both were corrected before any data was read.

- Part A CONFIRMED (A1 to A4); Part B: B1, B2, B3, B5 REFUTED, B4
  CONFIRMED. Verdict as printed.
- Not a contradiction with E5: there the hazard ratio of the clock with
  declared tobacco was 1.337 in the fitted model; here the question is
  whether it helps to rank people out of sample, and the gain is +0.001.
  A hazard ratio of that size moves a concordance very little.
- B2 was expected to pass and did not: eleven routine tests add nothing
  measurable (+0.0019, interval -0.019 to +0.016). With 199 deaths the
  intervals are wide; a gain of one or two points of concordance cannot
  be excluded.
- B5 just misses (1.183, lower bound 0.984).
- Part A compares different people at one time. "The clock slows after
  quitting" is the registered wording; it is a cross-sectional gradient,
  and people who quit long ago differ from recent quitters in other ways
  (they smoked less, are older).

## 2026-11-21 — E8, after the run

`sim/corpulence_clock.py`. A first launch stopped on a table join (a
column present twice) before any analysis; one line was corrected and
committed, then the script was run once.

- F1 to F6 CONFIRMED; G1 to G5 REFUTED. Verdict as printed.
- The five hazard ratios of part G are all above 1 (1.13 to 1.26) and
  all their intervals include 1. Read as "not shown", not as "absent":
  with 194 to 199 deaths (68 to 73 in the subgroups) the test could not
  detect an effect of that size.
- G3 was partly seen before registration (Horvath 1.194 with declared
  tobacco). With the methylation estimate of smoking, body-mass index
  and waist in the model it is 1.153 and no longer clears 1.
- Not foreseen, descriptive: DunedinPoAm has a hazard ratio **below** 1
  (0.780, 0.645 to 0.943) at fixed tobacco, body-mass index and waist.
  It is highly correlated with the smoking estimate already in the
  model; the sign should not be read alone.
- Not foreseen, descriptive: people who lost 5 % of their weight in the
  year before have a faster clock (+0.61 against -1.07) but fewer cancer
  deaths (7.1 % against 10.0 %, not adjusted for age).
- Body-mass index under 18.5 among never smokers: 6 people; no reading.

## 2026-11-21 — E9 UNINFORMATIVE, then E9-b

- E9 (`sim/pooled_risk_factors.py`, one run): control K1 failed, 57
  cancer deaths in the 2013–2014 wave against a bar of 80. Verdict
  UNINFORMATIVE; log kept (`results/pooled_risk_factors_log.txt`). The
  script printed the Part 1 table before stopping, so those numbers were
  seen.
- E9-b (`protocol/PREREG-E9-b-pooled-rerun.md`, registered after the
  failure): bar lowered to 50; white cells entered as a logarithm. One
  run with `--rerun-b`. Part 1 is identical to what had been seen except
  the white-cell row (1.077, through 1).
- A placement error in the first edit of the option (a list used before
  its definition) was corrected before the re-run; the self-test was
  re-run.
- Not foreseen: on the locked part, adding body, income, education and
  diet **lowers** the concordance (−0.0051, interval below 0). Sixteen
  more coefficients fitted on 738 deaths; over-fitting is the likely
  reason. It does not mean these factors protect.
- Fibre and vitamin C have 95 % intervals that touch or just exclude 1
  (0.92; 0.94) and do not pass the correction for 25 factors. Leaving
  out the first two years, fibre is 0.897 (0.829 to 0.970). Reported as
  suggestive, not as confirmed.
- Education has only four waves: the college category has fewer than 20
  cancer deaths in the others.
- "Under 18.5" has no row: fewer than 20 cancer deaths in every wave.

## 2026-11-21 — E10 UNINFORMATIVE, then E10-b

- E10 (`sim/mediators_and_ml.py`, one run): control K1 failed, 563
  cancer deaths within ten years against a bar of 600. The script
  stopped after the two control lines; no result was computed.
- E10-b (`protocol/PREREG-E10-b-rerun.md`): bar lowered to 500, nothing
  else. One run with `--rerun-b`. Because nothing had been seen, its
  predictions are still blind; the lowered bar is the only weakness.
- **The neural network result is a failure of configuration, not a
  finding.** An area of 0.553 means it barely learned: 2.5 % of people
  have the outcome, and early stopping on accuracy stops such a network
  almost at once. B2 is REFUTED as registered; it says nothing about
  what a properly tuned network would do. It was not re-tuned: tuning
  after seeing the locked result would not be a test.
- The obesity shares have upper bounds above 100 %. The coefficient of
  obesity is small (hazard ratio 1.24, lower bound 1.05), so a ratio of
  two noisy coefficients is unstable. A3 is CONFIRMED by the letter of
  the registration with a lower bound of 1 %; read it as "suggestive".
- Not foreseen: for obesity, the measures of blood sugar and fat
  (HbA1c, glucose, triglycerides, uric acid) account for nothing, while
  CRP, albumin and GGT do. Inflammation rather than blood sugar, in
  these data.
- Not foreseen: adding 29 variables to age, sex and tobacco lowers the
  area slightly, for the formula as for the trees (as in E9-b).
- Cadmium: 42 % of the smoking coefficient. As registered, this cannot
  be read as mechanism: cadmium accumulates with every cigarette and
  stays for decades, so it also measures the dose better than
  "current smoker".

## 2026-11-21 — E11 and E12, after the runs

E11 (`sim/disruptors_epigenome_models.py`), one run, no change. All
predictions REFUTED; the two positive controls passed (cotinine in Part
A; the neural network learned, 0.8118, in Part C).

- Post-hoc, after seeing Part A (tier X, not registered): the phthalate
  metabolite MnBP (1.207, 1.035–1.408, not passing the correction for
  ten) was refitted with income and education (1.259), body-mass index
  (1.258), urinary creatinine as a covariate (1.285, 1.087–1.519) and
  without the first two years (1.227). Bisphenol A stayed near 1.15
  with an interval touching 1. Direction: these checks made the result
  look stronger. That is why it was not reported as a finding but put
  to a registered replication.
- E12 (`sim/phthalate_replication.py`), registered before the 1999–2004
  phthalate files were read, one run: R1 REFUTED (1.041, 0.906–1.195),
  R2 REFUTED. The E11 figure is read as chance among ten tests.
- The eight waves together give 1.117 (1.005–1.242). This pools the
  discovery waves with the replication waves and is not evidence on its
  own.
- Part C: the neural network and the formula with curves are slightly
  **worse** than the straight formula (intervals below 0). With 563
  events, added flexibility costs more than it gives.
- Part C pools within-fold ranks to compute one area over the five
  folds; the registration said "pooled out-of-fold predictions".
- Part B: DunedinPoAm again has a hazard ratio below 1 at fixed tobacco
  including the pack-years estimate (0.808), as in E8; it is strongly
  correlated with that estimate and is not interpreted.

## 2026-11-21 — E13, after the run

`sim/mechanistic_backtest.py`, one run, no change. T1 to T6 CONFIRMED,
T7 UNINFORMATIVE. Verdict as printed.

- The printed verdict says the model predicts "as well as a free
  statistical model". More exactly: slightly better than the free model
  with age, sex, smoking status and cotinine (0.8529 against 0.8476;
  difference with an interval just excluding 0), and **identical** to a
  free model given the same three inputs. So the gain comes from the
  inputs (cadmium and the inflammation index in place of declared
  smoking and cotinine), not from the biological form. Superiority was
  not a registered prediction.
- Observed/expected is 0.908 with an interval below 1: the model
  over-predicts deaths in 2005–2014 by about 9 %. Not foreseen; a fall
  of cancer mortality over calendar time, which the model ignores, would
  produce it. Not tested.
- The lowest fifth has a ratio of 0.51 on 3.9 expected deaths; it is
  outside the registered rule's scope (fewer than 20 expected).
- phi = 1.41 rests on 20 cancer deaths with a family history, and the
  later waves give 0.88 (0.74–1.05) for death from any cancer. The
  hereditary factor of the model is therefore **not supported** for
  all-cancer death; only the cross-sectional link with one's own
  prostate cancer is (1.96, 1.36–2.72). The "with the hereditary base"
  perturbation line should not be used.
- The disruptor lines against the model's own score repeat E11 with a
  different adjustment; they are descriptive and none excludes 1.
- 4,885 men were asked about family history, of whom 216 report their
  own prostate cancer; these include men with a past cancer, who are
  excluded from the mortality analyses.

## E14 — the decline over the years, and the model continued (2026-11-21)

One run, nothing changed after it. Notes, each against the reading the
model had offered:

- **The explanation given after E13 is not supported.** The E13 note
  said a fall of cancer mortality over calendar time "would produce"
  the 9 % over-prediction. The fitted calendar term has the opposite
  sign (−1.70 % a year, −3.53 to +0.13, on the early waves; −1.09 %,
  −2.52 to +0.33, on all waves). A4 and A5, which the model expected to
  pass, are REFUTED.
- The over-prediction goes with **time since examination**: observed/
  expected of the E13 model is 0.60 in the first two years, 0.82 from
  two to five, then 1.11 and 1.04. The later waves have a shorter
  follow-up, hence more of the low-ratio years.
- The log prints "A2 REFUTED" for h = 0.71 (0.49–1.04). More exactly:
  not confirmed on the early waves, the interval reaching 1.04; on all
  waves 0.63 (0.50–0.80), a description, not a registered test.
- A3 is REFUTED and the reason is a **flaw of the registered shape**: a
  two-year step is too crude (the effect fades over about five years),
  so the calendar term absorbed the rest with a rising sign, and the
  ratio on the later waves went from 0.910 to 0.871 instead of towards
  1. The continued model M4 is worse calibrated still (0.827,
  0.759–0.894). Direction: against the model. No re-fit with another
  shape was done; that would need a new registration.
- Calendar time and time since examination are poorly separated in
  these data (in the early waves they differ by at most six years).
  "No fall seen" means "not seen at equal age, cadmium and
  inflammation", not "cancer mortality did not fall".
- B5 was expected to fail and is CONFIRMED (+0.0054, 0.0019–0.0091):
  the first registered gain in ranking over an earlier model in this
  series. It is small, it comes with years smoked as an input (a free
  model on the same inputs gives 0.8562), and the held-out
  log-likelihood gain (B2) has an interval through 0.
- The sample is smaller than in E13 (people with years smoked and the
  metabolic index known: 551 and 457 deaths instead of 596 and 502).
- The self-test recovered the planted values on 38,752 synthetic
  deaths, far more than the 551 real ones; it checks the code, not the
  power. A first self-test launch was stopped for slowness and the
  optimiser changed before any data were read.

## E15 — the entry effect modelled (2026-11-21)

One run, nothing changed after it. All six predictions CONFIRMED. Notes:

- **Not a blind test of the shape.** The fading shape of g was chosen
  after E14 showed the ratio by time since examination on all eight
  waves, back-test waves included. Only the numbers b and s are learnt
  on 1999–2004. This is the third reading of the 2005–2014 waves.
- C1: b lies between 0 and 1 by construction, so its lower bound cannot
  reach 0; the script used 0.02 as the bar. The interval is 0.37–0.95.
- The ratio is 0.948 (0.857–1.034): the interval now contains 1, but
  the point estimate is still a 5 % over-prediction. "Calibrated" means
  "not distinguishable from 1 with 457 deaths".
- The landmark version (no g at all, first five years discarded) gives
  the same ratio (0.952) and the same θ (0.242); it does not depend on
  the chosen shape, at the price of fewer deaths (295).
- s = 2.7 years (1.0–7.3) is wide and is not a duration of disease.

## E16 — four biological ideas, one kept (2026-11-21)

One run, nothing changed after it. Notes:

- The model expected R1 (tobacco also acts late) to pass. It did not
  (likelihood ratio 1.10). Direction: against the model's expectation.
- Only intensity is kept (likelihood ratio 5.40 against 3.84). With four
  ideas tried, the chance that at least one passes by chance alone is
  about 19 %; no correction for four was registered. Read as weak
  support.
- The kept term predicts nothing more on 2005–2014 (held-out gain
  +2.18, −2.69 to +6.87; concordance +0.0003). R6 REFUTED.
- "Not kept" is not "absent": with all cancers together and 551 deaths,
  a sex difference in the age curve (+0.027) and an unobserved
  susceptibility (v = 0.36) cannot be told from nothing.
- The self-test took 34 minutes (12 numbers on 60,000 synthetic people);
  the script was not changed between self-test and run.

## E17 — a model written at the level of the cell (2026-11-21)

One run of `sim/cell_level_model.py`; the log is not edited. Notes:

- **Defect in the registered script, found after the run.** The S5 line
  compares the log-likelihood of the cell model (rates per year) with
  that of v4 (rates per decade): each death adds ln 10 to v4. The log
  prints −1057.22 [−1151.14, −963.96] on 2005–2014 and −1268.85 on
  1999–2004. Post-hoc check, declared as such:
  `sim/cell_level_unit_check.py` reruns the registered script unchanged
  with the v4 contribution put on the per-year scale;
  `results/cell_level_unit_check_log.txt` differs from the log in that
  line only: **−4.94 [−11.41, +0.96]** and **−0.13**. Direction: the
  defect made the cell model look far worse than it is. S5 is REFUTED
  in both readings; no other line is touched. Units were not covered
  by the self-test; they should have been.
- The model expected promotion to lead the other two sites by less than
  2 units of log-likelihood. It leads by 6.31. Direction: against the
  model's expectation, towards the literature (Hazelton 2005).
- S3 failed as expected (initiation adds nothing to promotion: × 0.98).
- Sensitivity (lag 0 or 10 years; current smokers stopping at the
  examination): log-likelihood within 0.7 unit, observed/expected
  0.944 to 0.948.
- The pre-registration cites a Cell paper on the Virtual Cell Challenge
  2026 (S0092-8674(26)00931-1) from one search result; a second search
  did not find the 2026 results. That citation is unverified and is not
  carried into `program/REFERENCES.md` as a result.
- The self-test took 28 minutes; the script was not changed between
  self-test and run.

## E18 — each factor placed on a cell property (2026-11-21)

One run of `sim/cell_factors_model.py`; nothing changed after it. One
line of the script was changed after the self-test and before any data
was read (a `.copy()` on the epigenetic columns, to avoid writing into
a read-only array); it does not touch the model. Notes:

- **Waist is kept, against the model's expectation** (F3: likelihood
  ratio 4.91 on initiation, 4.58 and 4.26 on the other sites). Three
  sites were tried and no correction for three was registered: weak
  support. On 2005–2014 the evolved model predicts no better (−2.71,
  −7.12 to +1.89) and ranks slightly lower (0.8536 against 0.8545).
- **The sites are not told apart for any factor.** Largest lead: 1.49
  units (cadmium on clonal growth), under the registered bar of 2.
  F1 is CONFIRMED only in the sense registered (higher likelihood on
  clonal growth, +0.29); it is not evidence that inflammation acts on
  clonal growth.
- **F8 was expected UNINFORMATIVE and is REFUTED**: the men asked about
  prostate cancer in a relative count 254 cancer deaths, enough by the
  registered threshold; the coefficient is −0.133 (likelihood ratio
  0.53). Direction: against a hereditary effect on all-cancer death,
  with one question on one cancer.
- Bisphenol A (3.90 on conversion) and the Horvath residual (3.78,
  4.41, 4.74) exceed the uncorrected 3.84 and not the registered bar of
  10.4 for 39 tests. With 39 tests about two are expected above 3.84 by
  chance; four are. They are not reported as findings.
- Part B used the model kept in Part A (with waist), as registered.
- The self-test took 22 minutes.

## E19 — weight history; the cell model on prostate cancer (2026-11-21)

One run of `sim/cell_weight_prostate.py`; the log is not edited. Notes:

- **Defect in the registered script, found after the run (line B1).**
  The expected number of men with a prostate cancer is computed at the
  age of *diagnosis* for the men who have one, instead of the age at
  the examination, and the table "examined at" sorts them by age at
  diagnosis. The log prints 342 observed, 244.8 expected, ratio 1.397
  [1.255, 1.530]. Post-hoc check, declared as such:
  `sim/cell_prostate_b1_check.py` rebuilds the same men, refits the
  same three numbers (g 0.227, log-likelihood −1776.74, as in the log)
  and uses the age at the examination: **258.9 expected, ratio 1.321
  [1.187, 1.461]**. Direction: the defect made the model look worse.
  B1 is REFUTED in both readings. This is the second defect of this
  kind in three tests (E17: units); the self-tests covered the
  likelihood, not the read-out lines. Future scripts must self-test
  every printed comparison.
- The same check shows that the age pattern is poorly fitted **in the
  fitting waves themselves** (examined under 70: 66 observed, 39.5
  expected; at 80 or more: 104 against 137.5). The three-number cell
  model does not describe prostate diagnoses told by survivors well.
  Not registered; reported as a limit.
- **A4 REFUTED: the waist result of E18 does not hold on the E19
  sample** (likelihood ratio 2.23 on 8,980 adults and 515 deaths,
  against 4.91 on 11,126 and 551). The two samples differ by the people
  without a weight history and those under 27. Direction: against the
  E18 addition, already called weak. Waist is no longer counted as part
  of the reference cell model.
- A1 and A3 failed as expected: neither a duration of obesity drawn
  from reported weights nor the body-mass index at 25 is kept.
- B4: heredity is supported on every site; the registered site
  (initiation) is the least supported (11.25 against 15.84 and 16.56).
  The sites that fit better make the rate ratio fall with age (about 3
  at 55, 1.2 at 75, model output). Whether this reflects biology,
  earlier screening of men with a family history, or better recall
  among men with a cancer cannot be told here.
- The sample of Part B (men aged 20 or more) includes men with a past
  cancer, unlike all earlier tests; the body-mass index at 25 is read
  on men aged 27 or more.
- The self-test took 33 minutes.

## E20 — screening era; alcohol, origins, viruses (2026-11-21)

One run of `sim/cell_leads_model.py`; nothing changed after it. Two
edits were made after the first self-test and before any data was read,
in parts the self-test does not exercise (the alcohol zero, below; the
E19 reproduction made with the E19 fitting routine). The self-test was
run again on the final file, with the same output. Notes:

- **A defect found in earlier scripts while preparing this one.** The
  survey's transport files store 0 as a number near 5e-79, not as 0.
  `years_smoked` (written for E14) tests "age started = 0" (never
  smoked regularly) with an equality that therefore never holds. Up to
  995 people over the eight waves who smoked 100 cigarettes but never
  regularly were **excluded** from the samples of E14 to E19 (their
  years smoked were left unknown) instead of being counted with 0 year.
  No value is wrong; the samples are slightly smaller and miss a group
  of very light smokers. Direction unknown, expected small. The earlier
  tests are not rerun (their controls reproduce one another on that
  sample); a future test should correct `years_smoked` and say what
  changes. The same trap was avoided here for "no drink in the past
  year".
- **M = 5.23 is not a measure of screening.** It rests on 19 diagnoses
  before 1990 in the fitting waves, among men who then lived ten years
  or more to be examined: survival and screening are mixed. What is
  shown is narrower: one number for "after 1990", learnt on 1999–2006,
  brings the count of 2007–2014 from 1.32 to 1.05 (0.94–1.15).
- A3 passes on the registered rule (bands with at least 20 expected);
  the band under 60 has 13.2 expected and 26 observed (1.97) and the
  band 60–69 stands at 1.34. The model still under-predicts younger
  men in the later waves. The model expected A3 to fail.
- The model expected HPV 16/18 to be UNINFORMATIVE; 149 deaths and 15
  among the positive made it informative; it does not pass (× 0.73).
  Serology misses most infections and the people tested were under 60.
- B1 and B2 failed against the model's expectation: lifetime heavy
  drinking × 1.16 (3.76) and hepatitis C × 1.48 (4.81) are in the
  expected direction and exceed neither the corrected bar (7.24) nor,
  for alcohol, the uncorrected one. Not shown; not absent.
- Origins: the two measures pass (born outside the United States
  × 0.73; ethnic group 16.46 on 4 degrees of freedom). For prostate
  cancer the differences are larger (non-Hispanic Black men × 1.87,
  Mexican American men × 0.47). These are records of the person's own
  answer; they reflect income, access to care, screening, exposures
  and diet as much as biology. For prostate cancer **told by the man**,
  a group that is screened less also reports fewer cancers.

## E21 — the stored zero corrected, E14 to E20 run again (2026-11-21)

- Correction as registered: under `ELENCHUS_ZERO_FIX=1`, `years_smoked`
  tests the survey's "never smoked regularly" code with a tolerance.
  Without the switch nothing changes.
- **The first launch failed for six of the seven scripts** on a shell
  error of the launcher (the output folder variable was not passed);
  they stopped before starting and wrote nothing. Only E14 ran. The
  six were launched again, unchanged. No result was seen in between.
- Result: 736 people regained (364 in the fitting waves, 372 in the
  later ones); **0 of 56 verdict lines changes**; the main numbers move
  in the second or third digit (comparison in
  `results/zero_fix/comparison_log.txt`, ledger C-041).
- The waist result weakens a little more (4.12 on the full sample,
  1.74 on the weight-history sample): consistent with its withdrawal
  after E19.
- Documents now give the corrected figure where they state a number
  for the reference model; the registered figures stay in their ledger
  rows.

## E22 — clonal growth measured directly (2026-11-21)

- One run, as registered. D1, D3, D4 CONFIRMED; D2 REFUTED (0.040 per
  year against a lower bound of 0.044). No post-hoc check was run.
- Between the self-test and the real run one printed label was changed
  ("people not identified" for file 2, which has no person identifier,
  instead of a count of clones called people). No computation changed;
  the self-test was run again before the real run.
- Direction of the refuted line: the primary set of file 2 keeps clones
  already at 0.02 at the first measurement, which pulls the rate down
  (stated beforehand). The sensitivity read-outs give 0.046 (both
  measurements at 0.02 or more), 0.053 (logit) and 0.063 (all clones):
  inside the band, but they carry no verdict.
- What the result is not: a validation of the cell model. It shows
  that the inferred g (0.088 per year) has the size of a growth rate
  seen in living people, in another tissue. The model's value is above
  the interval of file 1 (0.060 to 0.076).
- D4 (no change with age) concerns people examined from 55 to 103 and
  the slope of ln(VAF) only. Fabre et al. report a slowing in old age
  with another method (growth before the study compared with growth
  during it); that comparison was not redone here.
- A quarter of the clones shrink over the follow-up. The model has one
  net rate; this spread is not in it.

## E23 — size, energy, and the second Betti number (2026-11-22)

- One run of each part, as registered. Part A: A2, A3, A5 CONFIRMED;
  A1, A4 REFUTED. Part B: T1 CONFIRMED; T2 REFUTED (as predicted);
  T3 REFUTED (predicted CONFIRMED).
- T3 failed by degeneracy, not by evidence against its idea. Its
  registered measure was the number of pairs at k = 5; all 435 pairs
  are faces in the data and in every random table of both references,
  so both z are 0. The measure was badly chosen at registration (no
  count had been looked at). The verdict stands as REFUTED and is not
  re-run on another measure. Read-outs printed by the same run, which
  carry no verdict: against the reference that ignores the cancer
  type, beta_2 at k = 5 has z = +9.3 (against +3.8 stratified) and
  triples z = -11.1 (against -4.4). Direction: ignoring the cancer
  type inflates the departure, as the idea of T3 said.
- The five avoided quadruples named in the log (for instance KRAS +
  FAT1 + SMARCA4 + STK11: every three together in at least 15
  tumours, the four in 4) are descriptive. None was tested one by
  one; nothing says the four together are lethal for a cell.
- No post-hoc check was run.
- A2 is CONFIRMED by its letter (the interval of the power, -0.72 to
  +2.33, overlaps 1 to 3) but the interval also contains 0: the sample
  does not tell a power of 0 from a power of 1.7 or 2.3. A2 says
  little. The value 3 (cancer in exact proportion to the number of
  cells of a body of the same shape) lies just outside the interval.
- Post-hoc arithmetic on the width of that interval (no new look at
  the data; standard error 0.78): a true power of 3 would have passed
  the bar about nine times in ten with these 1,026 deaths; a true
  power of 1.7 needs about 2,400 deaths to pass four times in five.
  Declared after the result; it carries no verdict.
- After the run the owner pointed to the programme's summary document
  (Parts I to VI). Its three lessons (selection after the fact makes
  signal; prior knowledge before algorithms on small samples; the
  number of events bounds everything) are used to frame the leads
  document. No computation was added or changed.
- Lactate dehydrogenase passes on the whole follow-up (likelihood
  ratio 15.34) and falls to 6.21 with the first five years left out,
  against a bar of 6.24. Direction: towards a part of the signal
  coming from tumours already present at the examination. That
  read-out is fitted on a different sample (entry five years after the
  examination) and carries no verdict.
- Correction of that reading, after the owner pointed to the
  programme's note on surrogate endpoints (direction D1, 7 November
  2026: an ordering of nested strata cannot be read without their
  intervals; publish the interval and withhold the label). The two
  coefficients are +0.121 [+0.061, +0.182] and +0.092 [+0.020,
  +0.164]: the intervals overlap almost entirely, so a weakening is
  not established. Arithmetic on the printed numbers, done after the
  result: with the same coefficient and 753 deaths instead of 1,033
  the likelihood ratio would be about 11; the observed 6.21 adds the
  lower coefficient. Neither "the signal comes from hidden tumours"
  nor the contrary can be said. The same holds for the pulse (+0.073
  then +0.021) and for height in men and in women (+0.41 and +1.43):
  not ordered.
- Same rule for Part B: with 200 random tables a z is known to a few
  tenths, and the null distribution of beta_2 at k = 5 is not normal
  (18.1 +/- 9.2, never negative). T2 says that beta_2 does not do
  better than the counts; it does not establish that the counts do
  clearly better. The z of beta_2 at the four nested thresholds
  (+5.3, +3.8, +7.7, +0.7) are not ordered.
- Pulse: 5.59 on the whole follow-up, 0.33 with the first five years
  left out. Same direction.
- Part B: all 435 pairs of the 30 genes are faces at k = 3, 5 and 10.
  beta_0 is 1 and beta_1 is 0 at k = 3 and 5 in the data and in every
  random table. The number of avoided triples is then 4,060 minus the
  number of triples: the two carry the same information (z of opposite
  sign, same size).
- Part B: the direction of T1 was not predicted. Observed: more voids
  than the reference (53 against 18.1), with fewer triples and fewer
  quadruples than the reference. The departure is seen at least as
  well by the plain counts (|z| 5.0 and 4.4 against 3.8): the gate of
  Part I is not cleared.
- Part B, read-out at k = 20: beta_1 = 36 against 5.3 (z = +13.4) and
  quadruples z = +9.4, while beta_2 does not depart (z = +0.7). The
  primary threshold was k = 5; this is not a verdict.
- The tumour table was fetched through the storage endpoint named in
  the datahub repository (the files in the repository are pointers);
  the checksum registered beforehand matched (K1).

## The cell-model module extended (2026-11-22, software, not a test)

- Request from the owner: go further on the biological model, from
  the work of other researchers and public code, to make it better,
  easier to extend, and usable on other subjects.
- What was done: four files added to `cellmodel/` (multi-stage
  engine, the clone as a birth-death process, exposure helpers, a
  registry of parameter sets with sources). The first file and its
  results are unchanged. No data were read; no pre-registration.
- What it changes in the reading of an earlier result (E22): under a
  birth-death process most clones die out and the surviving ones are
  larger than exp(g t), so the growth of visible clones is not the g
  of the model. The comparison of 0.088 with 0.069 and 0.040 per year
  remains a check of size; it is weaker than a like-for-like
  comparison. Direction: unknown without the division rate of the
  cells.
- Not done, and said so: no fit of the multi-stage engine to our
  data (it would be a new test, to be registered first); no tissue
  values from the literature (no verified table found; one web
  search); the public code of other groups was not run.

## E24 — organs, stem cells, one more stage (2026-11-22)

**Written before the real run, after the self-test on simulated
people.**

- Deviation from the registered likelihood. The registration said
  "followed from birth", with people diagnosed before 20 left out. The
  self-test showed that this biases the fit: on people simulated with
  one event, the model with one more stage gained 9 to 12 units of
  log-likelihood (bar 3.94) and was wrongly "retained"; the two-stage
  fit itself sat 5 units above the truth. Cause: the early cases are
  removed while the years before 20 are still counted. Corrected
  before any real fit: each adult is followed **from age 20** to
  diagnosis or examination. With this the false gain is 0.7. Direction
  of the change: against the extra stage (S1 becomes easier to
  confirm) and towards lower g.
- The same flaw was in the prostate fits of E19 and E20. It is
  negligible there (no prostate cancer before 20) and those tests are
  not re-run.
- What the method can see, learnt on simulated people before the run:
  with people followed from 20, an extra stage is detected only when
  the first event is the slow step (planted: gain 118). When the
  first event is frequent (planted: gain 0.6 and 0.15), two-stage and
  three-event models give the same ages. A verdict "no organ retains
  the extra stage" will therefore not mean that organs need one event
  only (Brouwer, Meza, Eisenberg 2017 say the same).
- The simulation of the self-test was rewritten once (exact ages
  recorded in whole years, realistic risks) after its first version
  made every comparison fail for reasons unrelated to the method.

## E25 — couplings from below (2026-11-22)

Written before the real run.

- **No deviation from the registered design.** Two implementation
  points, without direction: the likelihood is summed over six chunks
  of people in parallel (same value); the optimiser is a quasi-Newton
  search followed by a short simplex polish (E23 used a long simplex).
- **What the method can see (self-test, simulated people).** A planted
  effect of a personal factor on conversion (−0.30 per SD) is kept
  (−0.28), replicated on the locked control, and stays with the first
  five years left out; 0 of 20 shuffled loops keeps anything. Sites are
  **not** told apart cleanly: the same planted effect gives likelihood
  ratios of 29.9 on conversion, 25.5 on clonal growth and 15.4 on
  initiation — so a kept term says "this factor goes with the rate",
  not "it acts on this site" (as in E18). A planted rise of conversion
  with age at 0.044 per year is found with only 483 deaths (0.049
  [0.036, 0.062]), and where none was planted the thymic rate is
  rejected (likelihood ratio 110): in simulation the rise **can** be
  told from g, against what the pre-registration expected. The
  registered prediction for A1 and A2 is left as written.
- **Cross-check with the R package `msce` (tier L).** With constant
  parameters our engine reproduces the package's published test values
  to ten digits. With a one-year change of the conversion rate, the
  package's formula (ported by us to Python; the port reproduces the
  package's own "spikes" test value) differs from our engine by 0.05 %
  on the log-survival; a direct numerical integration of the backward
  equation agrees with our engine to ten digits. We did not determine
  the reason (a different convention for a time-varying conversion
  rate is possible) and make no claim about the package. A change of
  the division rate alone cannot be written in our three-number model.
  Two tests added to `cellmodel/` (21 pass).

## E26 — the dual model (2026-11-22)

Written before the real run.

- **Deviation (stricter).** The pre-registration gives V3 ten degrees
  of freedom and a bar of 18.31. The statistical layer as registered
  has eleven terms besides the level (three for age, sex, former,
  current, dose, years smoked, inflammation, two for time since the
  examination): the count was wrong. The bar used is 19.68 (eleven
  degrees of freedom). Direction: harder to confirm V3.
- **Concordance and calibration read-out, specified.** The
  pre-registration does not say how people are ranked. Concordance
  ranks by expected deaths per year of follow-up, the same for the
  three models. The calibration read-out ranks people by the rate
  predicted for their first interval: the self-test showed that
  ranking by a quantity that depends on the length of follow-up puts
  the people who die early in the lowest tenths (a selection on the
  outcome), with the true model looking miscalibrated.
- **What the method can see (self-test, simulated people).** An effect
  the frozen cell model lacks (former smokers × 1.42) is found by the
  dual model (+0.35 planted) and the dual model then beats both others
  out of sample. With a planted fall of 22 % in the later waves, the
  self-adjustment recovers about half of it (0.76 to 0.87 for M): it
  is shrunk and it lags, by construction; V5 can therefore fail where
  the drift is large. Without drift the adjustment moves the ratio by
  less than 0.05, in either direction: **V4 can be confirmed or
  refuted by noise alone when there is little drift to correct.** When
  the cell model is the truth, the statistical model has a lower
  concordance by about 0.01 and the dual model does not beat the cell
  model.
- Self-test rewritten twice before any real fit (a wrong expectation
  of mine about a world with both drift and a missing effect; a noise
  assertion).

### E25 and E26 after the runs (2026-11-22)

- **E25.** No safeguard failed; no deviation. Five of six predictions
  held (H1, H2, H4, H5, H6 not kept); the one positive prediction
  (H3, the neutrophil-to-lymphocyte ratio) failed. The sample is
  smaller than the pre-registration implied when it counted blood
  measurements: 31,158 adults and 1,032 cancer deaths enter Part A
  (the E23 sample), 619 of them in development. In simulation a
  personal effect of −0.30 per SD needed no more than 1,746 deaths to
  give a likelihood ratio of 30; with 619 deaths an effect of that
  size would still be expected to pass, a smaller one might not. The
  rejection of the thymic rate concerns one form only: conversion
  multiplied by exp(0.044 × age) on top of the cell model as written.
  It does not test immune surveillance in general.
- **E26.** No safeguard failed. Two of my five predictions failed (V3,
  V4). **Post-hoc explanation of V3, not registered:** the cell model
  was fitted by maximum likelihood on the same people with the same
  information; its own nine numbers already sit at their optimum, so
  the eleven-term layer has few free directions left, and a likelihood
  ratio far below eleven is what one should have expected. In the
  self-test the cell model held the true values, not fitted ones,
  which is why the ratio there behaved as a chi-square with eleven
  degrees of freedom. The bar of 19.68 was therefore the wrong
  yardstick for "nothing is missing"; the result still says that a
  free curve of age, sex, smoking status, years smoked and time since
  examination add nothing the cell model had not captured on its
  fitting sample. V4: the level had not drifted (0.98), so the shrunk
  recalibration could only add noise; this was announced by the
  self-test before the run.
- Citation corrected: the flexible parametric framework is cited as
  Crowther et al. 2014 (the pre-registration wrote "Crowther and
  Lambert 2014"; the search record gives the first author and year
  only).
- E24 (organs, stem cells) was still computing when E25 and E26 were
  recorded; ledger rows C-046 and C-047 were therefore given to E25
  and E26.

### E24 after the run (2026-11-22)

- **Safeguard K2 failed: E24 is UNINFORMATIVE.** Prostate gives
  g = 0.129 per year for a registered range of 0.18 to 0.27. The
  script printed its verdict lines all the same; they are kept in the
  log, unedited, and are **read-outs, not verdicts**. The run is not
  repeated.
- **Why K2 failed (post-hoc, not registered).** The range came from
  E20, where ρ was fitted for prostate (8.63e-08) on the 1999–2006
  waves, people followed from birth. E24 fixes ρ at the all-cancer
  value (4.38e-06), uses all waves to 2014 and follows people from age
  20. With another ρ the fitted g is another number: the safeguard
  compared two different parametrisations. That is my error in writing
  the safeguard, found only when it failed.
- **Other defects visible in the log.** Four fits sit on a bound of
  the search (cervix and ovary at g = 0.800, uterus and thyroid at
  0.003): the two-stage model with ρ fixed cannot follow cancers that
  appear in young adults (cervix) or that hardly rise with age
  (thyroid, uterus as told by the person). O2 ("0.088 lies between the
  smallest and the largest") is then true by construction. In Part C
  the model with one more stage lost up to 27.8 units of
  log-likelihood (cervix, uterus): the search did not converge there,
  so "not retained" means nothing for those organs. The interval of
  the slope (+0.23 to +0.29) resamples people, not organs: with eight
  organs it says nothing about tissues in general.
- **What may be kept as a lead, tier X until tested again:** a
  detection factor above 1 in eight of ten organs; a positive rank
  correlation (+0.55) between lifetime stem-cell divisions and risk,
  not significant with eight organs; "stem cells × divisions" fitting
  better than "stem cells alone", both rejected; an extra stage
  suggested for prostate and breast.
- **Run time:** 5 h 12 min on one core.
- A corrected test (E24-b) would need: ρ free or profiled per organ
  with the safeguard written in the same parametrisation; organs of
  young adults left out or given their own onset; a convergence check
  (the larger model never below the smaller); resampling of organs.
  It is not started: it is the owner's decision.

## E24-b — organ by organ, done again (2026-11-22)

Written before the real run.

- **Deviation (wider intervals).** The pre-registration takes the
  interval of the slope from 2,000 resamples of the organs. The
  self-test showed that with eight organs this interval is too narrow:
  on pure noise it excluded zero. It is replaced by the classical
  interval over organs (Student, n − 2 degrees of freedom), which
  contains zero in 95.1 % of 2,000 pure-noise samples of eight organs.
  The range when one organ is left out is still printed.
- **Search tolerances tightened** before the run (one g for all
  organs; the constant of the stem-cell constraints): with thousands
  of cancers a coarse tolerance cost several units of log-likelihood.
- **Lighter searches than the full grid, declared.** For the common g,
  the constraints and the extra stage, each organ uses its own best
  conversion rate and its two neighbours on the grid (the extra stage:
  its own best only), not the whole grid. Direction: slightly against
  the constrained models and the common g (they have less freedom),
  so O1 is a little easier to confirm and the constraints a little
  easier to reject.
- **A chance failure in the self-test, kept on record.** With the main
  seed, a simulated world in which "stem cells × divisions" was true
  rejected it (likelihood ratio 9.55 for a bar of 7.81, p about 0.02).
  Two other seeds gave 2.48 and 6.06, and the likelihood at the
  planted values was unremarkable. That sub-test now has its own seed.
  The bar keeps its nominal 5 % of false rejections.
- **What the method can see.** With the conversion profiled, a planted
  g is recovered (0.099 for 0.10; 0.201 for 0.20); two organs with the
  same g and conversion rates a hundred times apart are not said to
  differ; a planted slow first event is retained (+14.8) and a single
  event is not (+1.2), the larger model never below the smaller. The
  conversion rate itself is known only from above: below about 1e-06
  the likelihood is flat.

## E24-b after the run (2026-11-22)

One run, 70 minutes, log not edited.

- **Verdicts.** O1 and O3 confirmed on the seven organs kept. K1
  refuted and K2 uninformative, both as predicted. K3 refuted. S1
  uninformative: safeguard K4 failed for melanoma (the larger model
  ended 1.39 below the smaller, for a tolerance of 0.5).
- **A prediction that was wrong in its detail.** The pre-registration
  expected both stem-cell constraints rejected with "× divisions"
  the better of the two, as in E24. Both are rejected, but "stem
  cells alone" fits better, by 63.48. The verdict (REFUTED) is the
  one predicted; the reason given for it was not. Post-hoc: the
  ranking of the two constraints changes with the treatment of the
  conversion rate, so neither E24's ranking nor this one should be
  read as a result.
- **Post-hoc, not registered.** With the conversion rate profiled, no
  organ gains more than 2.22 from one more stage (prostate +2.11,
  breast +1.11; E24: +17.05 and +11.62 with conversion fixed). This
  suggests the extra stage of E24 was making up for the fixed
  conversion rate. S1 has no verdict, and Part C used only each
  organ's own best conversion rate (declared before the run).
- **Set aside by the rule:** cervix (g at 0.800), ovary (g at 0.003)
  and uterus (conversion at the upper edge of the grid), as expected.
- The run is not repeated.

## The loop on the dual model, E27 to E32 — before the runs (2026-11-22)

Written before any real run of E27 to E32.

- **How the tests were prepared.** Each pre-registration and script was
  written by a language-model agent working outside the repository,
  then checked by a second, sceptical agent (blindness, script against
  pre-registration, strength of the self-test). All five audits found
  blindness intact and no blocking defect; four made small fixes to
  the self-tests without changing a rule, a bar, a seed or an order
  (listed at the end of each pre-registration). No person has read
  them. E32 is being audited the same way and is registered only after.
- **Seen beyond headers, declared.** For E27 the preparer ran the
  loader on the 1999–2004 files and read marginal deaths by cause
  group (no factor against any death). For E29 an earlier, already
  seen number of G4f was reproduced. Both are in section 0 of the
  pre-registrations.
- **No locked control for E28, E29, E30** (too few independent units),
  as the plan said; replaced by cross-validation by person, by line or
  by family of tissues, and by null loops. The owner launched the loop
  knowing this.
- **Order and stop rule** (`docs/PLAN-BOUCLE-DUAL.md`, section 3,
  rule 9). E27, E28 and E29 are started together, since no test waits
  for another; their results are read in the order of the ranks. If
  two tests in a row end UNINFORMATIVE by their own power gate, or a
  safeguard K1 or K2 fails, the loop stops and the following ranks are
  not run.
- **Deviation, by the owner's decision.** Rank 6 (E32) is run whatever
  the stop rule says: the owner asked for it explicitly on 22 November,
  after the plan was written, and it is a harness exercise on another
  disease that feeds nothing into the dual model. Direction: one more
  set of verdict lines than the rule would allow; they are counted in
  the final tally of verdicts.
- **Count of verdicts.** The plan budgeted about eight verdict lines
  for six tests. The scripts print more (E27 five, E32 four). The
  tally at the end gives all of them and the number of false positives
  expected at 5 %.
- The cross-reactive probe list used by E29 is kept outside the
  repository and is not redistributed.

## E32 — before the run (2026-11-22)

- The independent audit found blindness intact (one declared slip:
  pCR by array-type file had been seen) and no rule broken. It found
  the first self-test too weak: two planted errors (the 95th null
  percentile in place of the 98.3rd; an arm permutation without
  strata) passed it. Checks were added until seven planted errors are
  each caught; no rule, bar, seed, effect size or order was changed
  (section 11 of the pre-registration).
- Undeclared details found by the audit and now written in section 11:
  the power gate of KA is nearly vacuous (power 1.00); even when no
  step passes its gate, the outcome is opened for K1 and K2, and pCR
  by arm and the out-of-fold loss of H0 are printed; the deposit has
  fourteen arm labels, not thirteen.
- The series was downloaded by the owner's decision after the terms
  were read (no restriction found; the GEO disclaimer page itself could
  not be opened and is quoted only through a search engine). The data
  are not redistributed.
- One run. The script has no guard against a second launch; it will
  not be launched twice.

## The loop after the runs of E28, E29 and E32 (2026-11-22)

- **E28: UNINFORMATIVE** by its power gate (smallest power 0.414 for a
  floor of 0.80). The real slope was not computed.
- **E29: UNINFORMATIVE**: safeguard K6 (power on the real design with a
  simulated outcome) failed, 0 of 20 planted worlds confirmed. No real
  outcome was read.
- **Stop rule applied.** Two tests in a row without answer by their own
  power gate: E30 and E31 stay registered and are not run. The lack is
  in the data, not in the ideas.
- **E32** (run by the owner's decision): KA confirmed, H1 refuted, H0′
  and H2 uninformative, all four as predicted. Nothing kept.
- **E27** was still computing when this was written; its four first
  safeguards had passed. Its result is recorded separately.
- **Tally so far:** three verdict lines read on real outcomes (KA, H1
  of E32; none for E28 and E29), none of them a new term kept. At 5 %
  each, 0.15 false positive was expected among three.

## E27 after the run, and the tally of the loop (2026-11-22)

One run, log not edited.

- **Verdicts.** S4 confirmed (three factors that pass the plain reading
  on cancer death are shared with other deaths: inflammation, red cell
  distribution width, tobacco dose). S3 refuted, against the
  prediction: the tobacco score is stronger for cancer than for other
  deaths. S1 and S2 uninformative. S5 refuted as predicted.
- **Two predictions wrong or unreadable.** Tobacco was predicted
  "shared"; it is stronger for cancer. Income and albumin were
  predicted "shared"; their labels could not be read (power 0.34 and
  0.69).
- **Caution on the one positive label.** In the null loops some factor
  among eleven is labelled "stronger for cancer" in 20.5 % of loops
  (declared in the limits before the run). With the first five years
  left out the tobacco score is labelled "shared". The label is not
  robust and is not a cause.
- **Order of reading.** E27 finished after E28, E29 and E32 were read,
  because it was the longest; the tests do not depend on one another.
  It is not UNINFORMATIVE as a whole, so the stop came from E28 and
  E29 as recorded.
- **The Zenodo record** published today says of E27 "registered;
  computing at the date of this version". This result is not in it.
- **Final tally of the loop.** Six tests registered; four run (E27,
  E28, E29, E32); two not run by the stop rule (E30, E31). Verdict
  lines read on real outcomes: five for E27 and two for E32, seven in
  all; two more (E32) and all of E28 and E29 stopped by power gates.
  At 5 % each, 0.35 false positive was expected among seven. Kept as a
  new term of the dual model: nothing, as the plan predicted.

## Four tests from the physician's remarks, E33 to E36 — before the runs (2026-11-22)

Written before any real run of E33 to E36. The owner asked for these
four tests to be run and finished without further questions.

- **Origin.** Each question comes from an oral remark of Dr Maurin
  (`docs/RELECTURE-Dr-Maurin-2026-11-22.md`, a summary he has not
  read). A remark is an expert opinion, not a source.
- **Preparation and audit** as for E27 to E32: one language-model agent
  wrote each pre-registration and script, a second audited it. All four
  audits found blindness intact and no blocking defect, and
  strengthened the self-tests without changing a rule. No person has
  read them.
- **What is foreseeable, said before the runs.**
  - *E33 (threshold at 15 cigarettes a day).* The gate was set, on
    simulated data only and before registration, at a complete
    threshold; a threshold of the size E16 could have seen is invisible
    to this test (5 to 14 % of simulated worlds). Likely outcome:
    UNINFORMATIVE. It will be neither for nor against the remark.
  - *E34 (dose shape of disruptors; mixture).* Only four of nine
    chemicals pass the power gate; the mixture does not (0.54). The
    first verdict can end CONFIRMED or UNINFORMATIVE, never REFUTED;
    the mixture verdict will be UNINFORMATIVE. The run is made all the
    same, at the owner's request, because a confirmed non-monotone
    shape would matter.
  - *E35 (gamma-GT).* Correction to the record: gamma-GT was not "never
    tested" — it was a candidate mediator in E10-b and a feature in E10,
    E11 and E14 on all waves, so the locked waves are not untouched for
    it. The power gate sits at 0.20 per standard deviation; two of
    three sources suggest about 0.13, where the test would confirm in
    57 % of simulated worlds. A REFUTED will be read as "not kept under
    this bar", never as "no association".
  - *E36 (organic buying at equal intake).* No fruit-and-vegetable
    quantity can be built from the files held: the test uses a proxy
    (fibre, vitamin C, potassium), named as such in every verdict
    line. Given what E3 printed, a REFUTED on A3 is close to
    predetermined and will say almost nothing about the remark; a
    CONFIRMED would keep its meaning.
- The four are run together; none waits for another. The stop rule of
  the earlier loop does not apply: this is a separate set, asked for
  by the owner.

## E33 to E36 after the runs (2026-11-22)

One run each, logs not edited.

- **E33:** T1 and T2 uninformative. A threshold near 15 a day and a
  graded effect describe the data about as well (0.12 and 1.46 for a
  bar of 3.84). As foreseen.
- **E34:** D1 and D2 uninformative. Four chemicals readable of nine,
  none passing. As foreseen. One uncorrected read-out (MnBP, spline,
  p 0.0056) is recorded as a read-out and nothing more; E12 had not
  found this metabolite again.
- **E35:** G1 refuted by the rule (the development clause fails), with
  the three other clauses holding. Not foreseen in this form: the
  association is absent in 1999–2004 (+0.064) and clear in 2005–2014
  (+0.190). Post-hoc, not registered: pooled over all waves the
  coefficient is +0.126 [+0.063, +0.189]; the reason for the difference
  between periods is not known (chance, a change of assay, or a change
  in who is examined). No second run with the waves swapped.
- **E36:** A1 and A2 confirmed, A3 refuted. The adjustment moves the
  buyers' excess in the direction the physician named (from +25 % to
  +14 %), without reversing it.
- **Tally of this set:** eight verdict lines; two confirmed (E36), two
  refuted (E35 G1, E36 A3), four uninformative. Nothing changes in the
  cell model. At 5 % each, 0.2 false positive was expected among the
  four lines read as confirmed or refuted.
- **The owner's clarification** (blood markers were examples; gamma-GT
  an indirect sign of liver function) came while these tests were
  running. A wider test on a panel of routine blood markers (E37) is
  being prepared.

## E37 — before the run (iteration 63)

Pre-registration `protocol/PREREG-E37-biomarker-panel.md` was committed and pushed alone
(0e96838), then audited by an independent agent before this entry (self-test: 45 checks pass,
twelve planted mutants caught; the audit added a one-run guard and an argument check, with no
change of rule, bar, seed or order). Declared here, before the run:

- The main session knew E35's result (gamma-GT refuted by its development clause) when E37 was
  written; E37 is not blind to that, only blind to every other marker's relation to death.
- The power gate of 0.20 on the effect size is an assumption, not a measured value. At the
  published size for alkaline phosphatase the test would see it about one time in three. A
  "refuted" therefore means "no new marker as strong as the best known", not "no marker".
- Alkaline phosphatase was published on partly the same people; if kept, it is a replication.
  Prediction P2 is therefore not untouched.
- Only straight-line effects are visible; a marker dangerous at both extremes would not show.
- Foreseeable outcome: P1 weakly refuted, P2 weakly confirmed, P3 uninformative or refuted.
- Command, one run only: `ELENCHUS_ZERO_FIX=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -P sim/biomarker_panel.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool`

## E37 — after the run

Run once; log `results/biomarker_panel_log.txt`. All gates and safeguards pass (G1 0.86, G2 0.87,
K3 positive control on red cell distribution width +0.199, LR 18.90; null loops 3 and 9 of 200).

- **P1 refuted**, as foreseen: of 32 markers, one passes development, red cell distribution width,
  already seen, which cannot count. None of the 14 new markers is kept.
- **P2 refuted**, against the prediction (weakly confirmed): the liver group gives LR 8.04 for a bar
  of 11.07 on development; alkaline phosphatase alone +0.056, LR 1.58. The published association is
  not seen here, at this power.
- **P3 refuted** (read-out): red cell distribution width is SHARED with death from other causes.
- Read-out, not a result: albumin −0.159, LR 9.11, just under the bar; lymphocytes −0.018, LR 0.18.
- Nothing enters the cell model. Tally: three verdict lines, all refuted, one against prediction.

## E38 — before the run (iteration 64)

Pre-registration `protocol/PREREG-E38-immunodeficiency-known-answer.md` committed and pushed
alone (8b7d50f), after an independent audit (READY-AFTER-FIXES: 24 planted mutants, 11 of 22
caught before (4 only by chance), 24 of 24 after; self-test PASS, 64 checks, run again from
`sim/` before the run; all 182 transcribed rows compared with the re-retrieved sources, 0
mismatches). Declared before the run:

- First test of the third model R, stage 1 (R-pop). It fits nothing to the deaths of this
  programme.
- The audit found that all four Part B lines (B1-G, B2-G, B1-S, B2-S) are fixed by the algebra and
  Warny's interval, not by the transcribed SIRs: with Γ = 1.097, B1-G is expected REFUTED and B2-G
  SURVIVES whatever the table. Part B therefore tests the links, not the table; only A1, A2, V and
  W depend on the SIRs. Recorded in section 8 of the pre-registration; no rule was changed.
- Text slips fixed in the pre-registration and script: first author of the 2019 Annual Report is
  Ward EM; Engels Table 2 has 49 rows plus 2 NHL sub-rows; rounding of HIV expected counts reaches
  1.2 % (uterus). The comment lines of the `.psv` keep the old wording so the registered checksum
  stays valid.
- The input table (sha256 `d99cb739…65a0`) is a transcription of numbers from two PMC author
  manuscripts, one PMC article and two abstracts. Its reuse terms are not established, so it is
  **not committed**; a copy is kept on the data disk (`/mnt/data/xdev-cache/elenchus-geo/e38/`).
- Command, one run only: `TMPDIR=/mnt/data/xdev-cache/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -P sim/immune_known_answer.py /mnt/data/xdev-cache/elenchus-geo/e38/immunodeficiency_sir_transcription.psv`

## E38 — after the run

Run once; log `results/immune_known_answer_log.txt`; safeguards K0–K5 and gate G1 passed.
- **A1 refuted, A2 confirmed:** the transplant table predicts the order of the HIV table on the 26
  virus-unrelated sites, but only with a generic factor; the strict one-λ form of R-pop fails by far.
- **V refuted:** the virus-driven sites are not shown to scale differently (very wide interval).
- **W uninformative** in its specific form; the generic read-out fits under the ceiling.
- **Part B:** the linear link is refuted and the tail link survives, in both readings, as the audit
  had shown the algebra forces. What it says: if R-pop is right, the effect of lymphocytes on
  cancer death must be small, about 0.03 per SD, which E37 cannot see.

## E39 — before the run (iteration 65)

Pre-registration `protocol/PREREG-E39-metabric-topology.md` committed and pushed alone
(ca9c429), after an independent audit (READY-AFTER-FIXES: 20 planted mutants, 11 missed and 2
caught only by chance before, all 20 caught after; self-test PASS, 35 checks; the alpha-complex H1
agrees with gudhi 3.13.0 to 6e-13 µm on 154 point clouds, 59 of them from real images). Declared
before the run:

- Second test of the third model R, stage 2 (tissue topology). Three departures from the first
  draft were made before registration, from a preview on simulated worlds and on real positions
  and phenotypes only (no outcome): largest H1 persistence instead of total H1; a permutation null
  within 200 µm blocks instead of a global one; Basel replication on T cells (Basel has no CD8).
  No separate written approval of these departures by the owner is on record.
- In the preview the positive control K4 found 0.683 and gate G1 0.672, both under the 0.80
  floor. Decision: run as written. A denser control ring or a moved gate is not taken, because
  changing a control or a gate after seeing its power on the real design defeats the gate. P1 and
  P1-CD8 are therefore expected UNINFORMATIVE (a failed K4 blocks both, as registered); P2
  (generic versus breast-specific tissue markers) is still read if G2a or G2b passes (G2a was at
  its floor, 0.800, in the preview).
- Text notes from the audit, kept in section 9 of the pre-registration: 56 Basel deaths in the
  preparer's output against 55 in section 0 (the 55 of complete cases, which K1 checks, is
  unaffected); 718 patients and 794 images in the files against the paper's 693 tumours.
- Raw data are not redistributed (licences in the pre-registration and `README-downloads.md`).
- Command, one run only: `TMPDIR=/mnt/data/xdev-cache/tmp python3 -P sim/tissue_topology.py /mnt/data/xdev-cache/elenchus-geo/tissue/metabric_imc /mnt/data/xdev-cache/elenchus-geo/tissue/basel_zurich_imc`

## E39 — after the run

Run once (8.3 minutes of processor time, far under the 40 estimated); log
`results/tissue_topology_log.txt`. K1–K3 and K6 passed.
- **K4 failed as declared before the run** (planted ring found in 0.670 of images; G1 0.693): P1 and
  P1-CD8 print UNINFORMATIVE and the outcome was never set against the ring score. Whether the
  shape of the T-cell arrangement tells anything about survival stays open; this design cannot
  say. The control ring and the gate are not changed after the fact.
- **P2:** breast-specific markers carry information beyond the generic ones (confirmed); the
  generic tissue markers add nothing beyond the specific ones (refuted). This agrees with E40,
  where the generic markers held for immunotherapy: what is generic depends on the question.

## E40 — before the run (iteration 66)

Pre-registration `protocol/PREREG-E40-immunotherapy-phenotype.md` committed and pushed alone
(d4e4b83), after an independent audit (READY-AFTER-FIXES: 28 planted mutants, all but one
equivalent mutant caught; self-test PASS, 33 checks; the data reader and the normalisation agree
with a second reader and with the package's own R code to 1e-13). Declared before the run:

- First test of the third model R (`docs/MODELE-RESEAU.md`), stage 3. Registered before E38 and E39
  although numbered after them; the numbers follow the model's stages, not the order of runs.
- A five-row slip during preparation: five samples' phenotype, response and survival were seen
  side by side. They stay in every line; no sensitivity analysis without them is registered.
- P2 (phenotype beyond TMB and PD-L1) has power 0.688 under the 0.80 gate: it will print
  UNINFORMATIVE, as foreseen. No replication cohort with the same phenotype is public.
- One single-arm trial: a marker of response cannot be told from a marker of prognosis.
- Command, one run only: `python3 -P sim/immunotherapy_phenotype.py /mnt/data/xdev-cache/elenchus-geo/tissue/imvigor210/extracted/IMvigor210CoreBiologies`

## E40 — after the run

Run once (100 s); log `results/immunotherapy_phenotype_log.txt`. Known answers KA1–KA4 recovered.
- **P1 refuted**, against my prediction (confirmed, about 60 %): the shares are in R's order
  (20.3 %, 24.8 %, 30.6 %) but the trend per step (odds ratio 1.32, p 0.17) is far from the
  registered odds ratio 2.0. The way I expected P1 to fail (excluded against desert) did not
  happen; the failure is the size. Stage 3 of R keeps its direction and loses its size.
- **P2** uninformative by its gate, as foreseen.
- Read-outs under Holm: generic markers hold (mutational burden, neoantigens; PD-L1 IC and CD8 on
  survival); the bladder-specific block adds on survival only. No line of model R holds.

## E42 — before the run (iteration 68)

Pre-registration `protocol/PREREG-E42-lymphopenia-tail.md` committed and pushed alone (b425754), after
rule P0 (power study before registration) and an independent audit (READY-AFTER-FIXES: 42 planted faults
plus 7 in the added code, 49 of 49 caught; self-test PASS, 65 checks, run again from `sim/` before the
run). Declared before the run:

- Test of the population stage of model R: the only surviving link of E38 (the tail link), against the
  known answer of Warny et al. 2020 (CMAJ, doi:10.1503/cmaj.191024; lymphopenia under 1.1 x 10^9/L,
  hazard ratio 1.67 for death from a non-haematological cancer).
- Design changes made after seeing power on simulated outcomes only, before registration: all waves
  pooled (the split of E37 gave 0.35); one-sided Holm in Warny's direction (two-sided would also have
  passed the gates, 0.887 and 0.853: to be named when P1 is reported); more gating worlds.
- P3 (specific against shared) is under its gate (0.593) and is expected to print UNINFORMATIVE.
- The public file gives no organ: haematological cancer deaths stay in the outcome.
- A minor P0 infringement found by the audit: the preflight printed person-years by lymphopenia group,
  which leaks a little all-cause mortality by group (10.2 against 12.1 years per person, mostly age). It
  bears on no cancer-death comparison; declared in the pre-registration.
- Safeguard K7 added by the audit (other deaths in 1999-2004 equal E27's 2,232).
- Command, one run only: `ELENCHUS_ZERO_FIX=1 TMPDIR=/mnt/data/xdev-cache/tmp OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/lymphopenia_tail.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool`

## E43 — before the run (iteration 69)

Pre-registration `protocol/PREREG-E43-factors-immune-markers.md` committed and pushed alone (e2d3fe0),
after rule P0 and an independent audit (READY-AFTER-FIXES: 31 planted faults, all caught; self-test PASS,
77 checks). Declared before the run:

- Link (b) of docs/IMMUNITE-FACTEURS.md: do PFOS, PFOA, cadmium, lead, CRP and hepatitis C lower measured
  immune markers (lymphocyte count, lymphopenia, methylation-estimated CD8T, CD4T, NK and B shares)? No
  death is read: the cancer side comes from upper limits already printed in the logs of E9, E11, E20, E27.
- R's tail mapping cannot refute R here (bound corrected by the audit; printed per line): read-outs.
- The proportional mapping (loss of E = relative loss of the marker, scale k = 1) is a declared,
  uncalibrated assumption: its lines test R and this mapping jointly; neither REFUTED nor SURVIVES says
  anything about R alone. Confirmatory on the count only.
- Methylation shares are shares of all white cells (a rise in neutrophils lowers them); estimated counts
  are added as read-outs; verdicts on shares stay verdicts on shares.
- CMV and depression dropped before registration (no overlap with the methylation ages; no logged
  cancer-death bound). The cadmium bound of E27 is on another scale (declared). The hepatitis C bound is
  derived from E20's likelihood ratio (approximate, declared).
- Risk declared: the null-loop safeguard K4 fails by chance in about 7.6 % of runs (then UNINFORMATIVE).
- Command, one run only: `PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/factors_immune_markers.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool /mnt/data/xdev-cache/elenchus-geo/nhanes/dnam/dnmepi.sas7bdat`

## E42 — after the run

Run once; log `results/lymphopenia_tail_log.txt`; K1-K7 passed; G1 0.91 and G2 0.86 passed, G3 0.59 failed
as foreseen.
- **P1 confirmed:** Warny's known answer is recovered in NHANES (1.59 [1.21, 2.10] against 1.67). Holm was
  one-sided in Warny's direction (two-sided would also have passed the gates).
- **P2 confirmed:** the excess sits in the low tail; the straight line on the count is flat (-0.026 per SD),
  inside the interval R's tail link predicted. This is the first data in the programme that bear on R's
  tail link other than through algebra.
- **P3 uninformative** by its gate; read-out SHARED (other deaths 1.78): lymphopenia marks general ill
  health as much as cancer. A hidden tumour does not explain it (first five years left out: 1.78).

## E43 — after the run

Run once; log `results/factors_immune_markers_log.txt`; K1-K5 and the known answers passed.
- No factor lowers the lymphocyte count (six lines refuted; all go slightly the other way). CRP goes with
  more lymphopenia. The methylation share changes (CRP, cadmium) vanish when converted to estimated cell
  counts: they are compositional, as declared.
- Link (b) of docs/IMMUNITE-FACTEURS.md is not seen for cell numbers; the R composition was therefore not
  read. Immune function (e.g. antibody response) is not tested.

## E45 — before the run (iteration 71)

Pre-registration `protocol/PREREG-E45-depression-lymphocytes.md` committed and pushed alone (7a43fbf), after
rule P0 and an independent audit (READY-AFTER-FIXES: 87 planted faults, all caught; the original self-test
caught only 39 of the first 80; self-test PASS, 69 checks, run again from `sim/` before the run). The
analysis code had no defect; the defects were in the text and the self-test. Declared before the run:

- Link (b) for the stress family: do depressive symptoms (PHQ-9 score per SD, and score of 10 or more) go
  with a lower lymphocyte count or a higher neutrophil-to-lymphocyte ratio in NHANES 2005-2014 (19,466
  adults)? Four confirmatory lines (power at least 0.96 at 0.05 SD, simulated outcomes); lymphopenia is a
  read-out with no verdict (power 0.69 and 0.31). No death is read; no line on cancer death is registered
  (about 2,600 events would be needed for 1.05; PSY-CA is null).
- CONFIRMED means distinguishable from zero, not reaching the 0.05 or 0.10 SD bar; interval and EXCLUDED
  flag are quoted beside each verdict. REFUTED means no linear weakening shown, not no association.
- A linear term can miss a U-shaped link; the two Holm lines share a denominator; the score and the cut
  are not corrected against each other (chance of any CONFIRMED line under the null about 0.05-0.09);
  cotinine, BMI and income may be mediators.
- The earlier text said the lymphopenia read-outs were "expected UNINFORMATIVE by its gate": the code
  prints READ-OUT with no verdict; text fixed.
- Run time: about 1 to 3 minutes (the earlier 10-20 minutes was wrong).
- Command, one run only: `PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/depression_lymphocytes.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool /mnt/data/xdev-cache/elenchus-geo/nhanes_e45`

## E45 — after the run

Run once; log `results/depression_lymphocytes_log.txt`; K1, K2, K4, K5, the seven gates and the three known
answers passed. All four confirmatory lines CONFIRMED in the direction of a weaker marker, with small sizes
(per SD of score: lymphocytes -0.015 SD, NLR +0.031 SD; score of 10 or more: -0.086 and +0.107 SD). A
weakening of 0.05 SD per SD of score is excluded. Lymphopenia read-outs: OR 1.20 and 1.55. First positive
link (b) in the programme, small, with no cancer or function reading.

## E44 — before the run (iteration 70)

Pre-registration `protocol/PREREG-E44-pfas-vaccine-antibody.md` committed and pushed alone (57455f8), after rule P0
and an independent audit (READY-AFTER-FIXES: 91 faults planted, 88 caught, the 3 others change no result; the
draft self-test caught only 42 of the first 79; self-test PASS, 65 checks, run again from `sim/`; script sha256
9f6ddbb20466f5a74fa55e6556c6412bb158bccf2b6d8374cba0979c47cc8486, same as the prereg). Declared before the run:

- Immune FUNCTION, not counts: summed serum PFAS (PFOS, PFOA, PFHxS, PFNA; equal potency, as EFSA) against
  rubella IgG titre among seropositive people (C1) and anti-HBs seropositivity (C2), ages 12 to 49, NHANES
  1999-2012. Two confirmatory lines, Holm one-sided in the direction of a lower antibody (power 0.95 and
  0.98 at the registered effects); age strata and single compounds are read-outs.
- The first design had three split lines (powers 0.69, 0.56, 0.82); the strata were pooled before
  registration on simulated outcomes only, effects not lowered (allowed by P0 rule 3).
- C2's effect size (OR 0.90 per doubling) has no published source: it is a stated smallest effect worth
  knowing. C1's is half of Stein 2016 (PFOS alone, 12-19, weighted).
- **Residual confounding probably favours CONFIRMED on C2** (PFAS and anti-HBs both move with age and
  birth cohort; the model has age, age squared and one birth-era step). Adjustment left unchanged to keep the
  audited preflight valid. A CONFIRMED C2 is weak evidence; a REFUTED C2 would be the stronger statement.
- The anti-HBs assay changed in 2007-08 (confounded with wave). Anti-HBs mixes vaccination, infection and
  waning; unweighted.
- The anti-HBs marginals by age band (55.6 % at 12-19, 25.5 % at 20-49) were seen before registration (an
  outcome table without exposure; judged no leak by the audit); KA2 is a coding check already seen to pass.
- Command, one run only: `TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/pfas_antibody.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool /mnt/data/xdev-cache/elenchus-geo/nhanes_e44`

## E44 — after the run

Run once; log `results/pfas_antibody_log.txt`; K0 (all sizes), the known answer KA1, KA2 and the null loops (3 of
200, limit 18) passed. C1 CONFIRMED (rubella titre -8.8 % per doubling [-12.3, -5.1]); C2 REFUTED (anti-HBs OR
1.051 [0.988, 1.119]; the residual-confounding risk flagged before the run would have favoured CONFIRMED, which
did not happen). Read-outs: rubella lower for each compound and larger at 12-19 (-13.1 %) than 20-49 (-6.3 %);
anti-HBs no lower in any stratum or compound.

## E46 — before the run (iteration 72)

Pre-registration `protocol/PREREG-E46-mr-lymphocytes-cancer.md` committed and pushed alone (b3905de), after
rule P0 and an independent audit (READY-AFTER-FIXES: 218 faults planted, 216 caught, 2 equivalent; the
author's own 82-check self-test left 73 of the first 200 mutants alive; self-test PASS, 160 checks, run
again from `sim/`). No outcome file was read before registration (the audit confirmed). Declared:

- Two-sample Mendelian randomisation, CC0 GWAS Catalog summary statistics only: genetically higher
  lymphocyte count (Loya 2025, UK Biobank, 410 instruments, mean F 87, R2 0.071) against cancers under
  strong immune control (melanoma, malignant lymphoma) versus weak control (lung, colorectal, breast,
  prostate); primary contrast D_all and D_lung, Holm over the two; single sites, CLL, DLBCL, FL are read-outs.
- **Power is conditional**: 0.92 (D_all) and 0.84 (D_lung) only at the declared pleiotropy level tau 0.5,
  chosen after seeing the 0.5/1/2 table (the gate uses the same tau and so passes by construction); at
  tau 1.0 the IVW-test power is 0.77 and 0.67, and the actual CONFIRMED rule (IVW plus weighted-median and
  Egger agreeing) has power 0.90, 0.75, 0.37 at tau 0.5, 1.0, 2.0. The test may well end NOT CONFIRMED or
  UNINFORMATIVE; a null cannot exclude an effect smaller than about an odds ratio of 0.85 and does not
  refute the tail hypothesis of E42 (genetic lifelong shifts within the normal range, not acquired
  lymphopenia).
- Not blind: lymphocyte-colorectal, lung and prostate MR estimates are already published; this is a
  replication plus a new contrast. The anchor OR 0.84 is a multivariable-adjusted colorectal estimate.
- Sample overlap with UK Biobank (melanoma about 86 %, Sakaue sets about half, CLL/DLBCL/FL partly; lung
  none): bias estimated at about 0.001 to 0.006 toward D = 0 against an SD of D of about 0.05.
- Distance pruning (1 Mb) without a linkage-disequilibrium panel; Sakaue colorectal, breast and prostate
  files are East Asian-heavy while the instruments are European; lymphoma is a lymphocyte-lineage cancer
  (a positive bias, making CONFIRMED less likely); the negative-control gates have low sensitivity.
- Outcome files downloaded on the owner's approval, md5 equal to the Catalog (9 files, 4,582,027,214 bytes),
  not read before the run. The run first checks headers only and exits 2, writing nothing, on a format problem.
- Command, one run only: `TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/mr_lymphocytes_cancer.py /mnt/data/xdev-cache/elenchus-geo/mr_e46`

## E46 — after the run

Run once; log `results/mr_lymphocytes_cancer_log.txt`; the nine outcome files, K1, K2, the four power gates
(0.91, 0.83, 1.00, 0.96) and the known answers KA1 to KA4 passed. Verdict **REFUTED**: the contrast D_all is
+0.056 (SE 0.055) and D_lung +0.022 (SE 0.066), neither negative; a contrast as large as the external
anchor (odds ratio ratio 0.84) is excluded at one-sided 95 % with realised power 0.89. Read-outs: no lower
risk at the strong-control sites; colorectal (OR 0.90) and breast (0.93) lower per SD, in the weak group.
The haematopoietic-loci read-out (15 instruments removed) leaves D_all at +0.041. Heterogeneity is large.
The result does not touch the low-tail hypothesis of E42 and cannot exclude an effect smaller than about
an odds ratio ratio of 0.92.



## E50 — before the run (iteration 76)

Pre-registration `protocol/PREREG-E50-topology-redesign.md` committed and pushed alone (24ce10f), after rule P0
and an independent audit (READY-AFTER-FIXES: 59 planted faults, 57 caught, 2 equivalent; the defects were in the
self-test, not the analysis; self-test PASS run again from `sim/` before the run). Declared before the run:

- Redesign of E39's topology question: T cells, images scored from 10 T cells, patient score weighted by sqrt of
  the T cells, both cohorts in one Cox model stratified by cohort (234 deaths from breast cancer). Primary line
  D2: does topology add beyond density, Ripley, mixing and clinical columns (LR above 3.84 and |log-HR| per SD
  of at least 0.140). Power 0.87 to 0.89 at a hazard ratio of 1.25 per SD, on an effect on the observed score
  only (0.66 to 0.70 at 0.17 to 0.19). REFUTED means no effect of 1.25 per SD or more on the observed score.
- Two declared design changes made on simulated outcomes: pooling instead of the E39 replication step, and a
  known-answer ring of 48 cells instead of 36 (easier to pass than E39's safeguard; the verdict text must say so).
- Predicted: REFUTED. A failed safeguard means UNINFORMATIVE, with no rerun and no outcome read.
- Command, one run only: `TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/topology_redesign.py /mnt/data/xdev-cache/elenchus-geo/tissue/metabric_imc /mnt/data/xdev-cache/elenchus-geo/tissue/basel_zurich_imc`


## E50 — after the run (iteration 76)

One run, 5.0 minutes of main-process time, log `results/topology_redesign_log.txt`. All safeguards and gates passed
(K1 to K4, G_D2 0.885, G_dens 0.945, K6 at most 0.068). D2: log-HR per SD -0.014 (SE 0.064), HR 0.987 [0.870, 1.119],
likelihood ratio 0.04 against the bar 3.84: REFUTED, as predicted. Read-outs: METABRIC alone -0.014 [-0.155, +0.128],
Basel alone -0.012 [-0.309, +0.284], same sign. Nothing was changed after the result. Reading rules: REFUTED means no effect of
1.25 per SD or more on the observed score beyond density and the baseline, not no effect; the known-answer ring is larger than E39's
(48 against 36 cells), so E50's safeguard was easier to pass. Lean arithmetic: 76 comparisons, ESTABLISHED
(`results/lean_gate_verdict_v6_log.txt`).


## E47 preflight — threshold by parametric bootstrap, before the run (iteration 77)

Owner's decision (24 November 2026): before registering E47, calibrate the threshold of its likelihood-ratio test on
null worlds. This is a P0 preflight, not a test: it reads the pooled E17/E21 sample (31 275 adults, covariates, follow-up
used as the censoring time), never the cancer-death indicator. The first preflight's script was not kept (session lost);
`sim/e47_threshold_preflight.py` rebuilds it from its description in `docs/PROPOSITIONS-MODELES.md` §8, so its numbers
are not expected to match the earlier 14 of 14 and 2 of 11 exactly.
- Worlds: model C2 at the registered E21 numbers; alternative g = 0.088, null g = 0.069 with r scaled to the same
  expected deaths (1 046.3 in both). 40 null worlds, 20 alternative worlds, seed 4747.
- Threshold T = max(empirical 95th percentile of the null ratios, mean null ratio x 3.84): the reading unfavourable to E47.
- Rule fixed now: E47 registrable on this plan only if power at T is 0.80 or more; otherwise not registered.
- Direction: the fits use one or two starts per model instead of E17's two-to-three-stage restarts; a fit stuck short of
  its optimum would move the ratio either way. The restricted fit is restarted from the free optimum and back, which
  keeps every ratio at or above zero.
- Command, one run: `TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/e47_threshold_preflight.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool`


## E47 preflight — after the run (iteration 77)

One run, 60 worlds, about 4.5 hours on 7 processes (23 to 44 minutes a world); log `results/e47_threshold_preflight_log.txt`,
self-test PASS in `results/e47_threshold_preflight_selftest.txt`. No outcome was read.
- Null worlds (true g = 0.069): mean likelihood ratio 0.772 (1 for a chi-square with one degree of freedom); 1 of 40
  above 3.84 (0.025); 95th percentile 2.48 [bootstrap 1.67, 4.50]; mean x 3.84 = 2.97. Threshold by the fixed rule: T = 2.97.
- Alternative worlds (true g = 0.088): 20 of 20 above T and above 3.84 (Wilson 0.84 to 1.00); smallest ratio 5.85; median
  fitted g 0.085.
- By the rule fixed before the run: **E47 is registrable on the pooled 1999-2014 plan.**
- Reading rules. (1) The rule gives a threshold *below* 3.84; with 40 null worlds the percentile is coarse (its interval
  reaches 4.50), so the unfavourable choice for a registration is the larger of 2.97 and 3.84, that is 3.84, at which
  power is unchanged (20 of 20). (2) The inflated null ratio of the first preflight (mean 1.9, 2 of 11) is not reproduced
  once each fit is restarted from the other's optimum; fits stopping short are the likely cause, not shown, since the
  first script is lost. (3) Power is for a true g of 0.088 exactly and for worlds that follow model C2; the real data
  need not. (4) The null world rescales r only; rho is kept at its fitted value. (5) This registers nothing: E47 needs
  its own pre-registration, which must state the threshold, the optimiser settings and the restart rule (`LL.md`, LL-4).


## E47 preflight 2 — cheaper fit and more worlds, before the run (iteration 78)

Following `LL.md` (LL-2, LL-3). Still a P0 preflight: the outcome is never read.
- **Cheaper fit, `sim/cell_fast_fit.py`.** Same likelihood as E17. The four linear numbers (level by sex, cadmium term,
  inflammation term) are solved exactly by Newton for each value of the cell numbers, so the search covers five numbers
  instead of nine. Self-test (`results/cell_fast_fit_selftest.txt`): split likelihood equal to E17's; same optimum as the
  E17-style fit (3489.3578 both), same likelihood ratio (10.809 both), same optimum from a far start. A world costs about
  2.5 minutes instead of 23 to 44. Optimiser: BFGS (gtol 1e-5, at most 200 iterations), then Nelder-Mead (at most 120
  evaluations, xatol 1e-5, fatol 1e-6); Newton inside to 1e-10. Restart rule: restricted fit from the free optimum and from
  the start, both moved to g = 0.069; free fit restarted from the restricted optimum if that one is better.
- **Worlds, `sim/e47_preflight_v2.py`:** 300 at g = 0.069 (null), 150 at g = 0.088, 150 at g = 0.080; seed 4748; same
  construction as the first study. Self-test PASS (`results/e47_preflight_v2_selftest.txt`).
- **Rules fixed now:** threshold T = max(3.84, 95th percentile of the null ratios, mean null ratio x 3.84); type I error at
  3.84 must be 0.08 or less; E47 stays registrable only if power at T for g = 0.088 is 0.80 or more. Power at 0.080 is a
  read-out. Direction of the change from study 1: T can no longer fall below 3.84 (unfavourable to E47).
- Command, one run: `MALLOC_MMAP_THRESHOLD_=4294967296 MALLOC_TRIM_THRESHOLD_=4294967296 TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/e47_preflight_v2.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool`
  (the two MALLOC settings only avoid system time on temporary arrays; they change no number).


## Weight-loss preflight (intentional against unintentional loss) — result and one deviation (iteration 79)

Owner's decision (25 November 2026): examine the alternative-treatment candidate ranked 1 in `docs/TRAITEMENTS-ALTERNATIFS.md`
section 5. Rule P0 first: `sim/weightloss_preflight.py`, self-test PASS (`results/weightloss_preflight_selftest.txt`), log
`results/weightloss_preflight_log.txt`. No death indicator was read; expected cancer deaths come from model C2 at the E21
numbers on each person's own age and follow-up.
- **Sizes** (WHQ060, 2001-2014, design complete): on purpose 3 278, not on purpose 1 979. Expected cancer deaths 94 and 68.
- **Line M (markers):** power 0.94 for a difference of 0.10 SD, 0.42 for 0.05; smallest difference with power 0.80: 0.080 SD.
  **Registrable** at the declared smallest effect, 0.10 SD (chosen as a size worth knowing; CALERIE moved CRP by about 0.4 SD).
- **Line D (death from cancer):** hazard ratio 0.70 has power 0.61 (0.60: 0.89; smallest with power 0.80: 0.64), and expected
  deaths are below the floor of 100 in the smaller group. **Not registrable.** If the test is registered, line D is not part of it.
- **Deviation, disclosed.** The first run (`results/weightloss_preflight_log_first_run.txt`, kept) printed the mean inflammation
  score of each group (+0.15 and +0.22), a crude read of line M's outcome, which P0 point 5 forbids. It was noticed on reading the
  log, before any registration. The script no longer prints or summarises any marker (a self-test check enforces it) and was rerun;
  the sizes, expected deaths and powers are identical. **Consequence stated plainly:** the crude difference of 0.07 SD, in the
  direction expected for a loss on purpose, has been seen by the author; it is unadjusted (the groups differ in age, 47.2 and
  50.4 years) and is not part of any verdict. Any pre-registration must say so, and its marker contrast must be adjusted and
  registered with its threshold and direction fixed in advance.
- Not registered: no pre-registration exists for this test.


## E47 preflight 2 — result, after the run (iteration 80)

`results/e47_preflight_v2_log.txt` (600 worlds, 10.7 h wall time, 7.5 min a world; no outcome read, every death simulated).
- **Null (g = 0.069), 300 worlds:** fitted g mean 0.0693, SD 0.0048; mean ratio 0.961; above 3.84: 13 of 300 = 0.043
  [Wilson 0.025, 0.073]; 95th percentile 3.68 [bootstrap 3.33, 3.96]; mean x 3.84 = 3.69. Threshold rule gives **T = 3.84**.
- **Power at T:** g = 0.088: 143 of 150 = 0.953 [0.907, 0.977]; g = 0.080 (read-out): 98 of 150 = 0.653.
- **Decision by the rules fixed before the run:** type I error 0.043 (limit 0.08), power 0.953 (floor 0.80): **E47 registrable, threshold 3.84.**
- Not registered yet. The pre-registration follows, committed alone, and is shown to the owner before the real run.


## E47 — pre-run amendment, before the single real run (iteration 80)

Pre-registration `protocol/PREREG-E47-measured-growth.md` committed alone (d6b9dd7). Script `sim/measured_growth.py`: self-test PASS
(`results/measured_growth_selftest.txt`, rerun after the changes below). Independent audit by a separate agent: **AUDIT: PASS**, no blocking defect.
Changes made after the audit (none touches a registered number or the order of the run):
- A real ratio that is not finite or below -1e-6 gives **UNINFORMATIVE** (before: it would have read NOT REFUTED). Two self-test cases added. Conservative; deviation from the verdict table, which did not cover this case.
- The log is created in exclusive mode (`open(LOG, "x")`): a second launch cannot pass the one-run guard.
- **Disclosed, unchanged:** the gates also require every simulated ratio >= -1e-6 (not written in the pre-registration; conservative, cannot turn REFUTED into NOT REFUTED).
  Read-outs R1/R2 refit the restricted model from one start only (read-outs, no verdict). Seeds reach the workers by fork (Linux, Python 3.12, verified by the auditor).
  K3 compares with a design recomputed now, and the design carries the all-cause follow-up time (inherited from the preflight; a stated limit).
  A crash after the log exists blocks a rerun; deleting the log by hand is not allowed and would be disclosed.
- Command, one run: `OMP_NUM_THREADS=1 TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/measured_growth.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool`


## E47 — the first real run was interrupted; disclosed rerun (iteration 81)

Owner's decision (26 November 2026): keep the partial log and rerun once.
- The run launched on 25 November (~19:00) died with its session at 22:14. `results/measured_growth_log_interrupted.txt` (kept, unedited,
  moved not deleted) holds controls K1-K3 (PASS) and gates G1 (4 of 100 null worlds above 3.84) and G2 (59 of 60) (PASS), then the
  header of M1 and **no ratio**: the M1 outcome was never printed or read by anyone.
- Nothing registered changes: pre-registration, script, seeds, threshold 3.84 and the command are those of d6b9dd7 and da5645f. The
  script is not edited; the guard stays, and now passes only because the interrupted log has a different name.
- The gates use the same seed (4749), so they should repeat; any difference from the interrupted log will be reported.
- Same command as the pre-run amendment, one run.


## E47 — after the run (iteration 81)

`results/measured_growth_log.txt` (192 minutes). Controls K1-K3 and gates G1 (4 of 100 = 0.040) and G2 (59 of 60 = 0.983) passed, identical
to the interrupted log (same seed). **M1: likelihood ratio 18.64 against 3.84: REFUTED.** Free g 0.0906; g not rejected 0.081 to 0.102.
Read-outs (no verdict): each period alone 8.98 and 8.82; r x 3.99 when g is fixed; back-test with g = 0.069 observed/expected 0.938 [0.854, 1.018].
The run is the single registered run, resumed once after a crash before any ratio was printed (amendment above). Limits as pre-registered:
C2 only; blood-clone growth need not apply to solid-tumour precursors. Ledger rows E47_G1, E47_G2, E47_LR; claim C-068.


## G-T2 (treatment track), preflight step 1: model-only prediction, before any years-since-quitting outcome is read (iteration 82)

`sim/gt2_prediction.py` (self-test PASS), log `results/gt2_prediction_log.txt`. Deterministic: closed-form C2 hazard at the E21 fit
(g 0.088, smoking x1.245 on g) and the pooled free fit (0.0906), lag 3, 5 and 8 years, smoking from age 20, stop ages 40, 50, 60. No data, no outcome.
- **Result:** share of the smoking excess remaining 10 years after stopping: 74.5 %, 79.8 %, 82.4 % (stop 40, 50, 60; lag 5), against the published
  36.9 % (28.3-47.9, PMID 32603182). No stop age and no lag gives a value inside the published interval (see the log for lags 3 and 8). The promotion-only reading
  therefore decays far more slowly than the published curve; the structure also keeps 100 % of the excess at 1 year because of the fixed lag.
- **Docs figures recomputed:** current smoker at 60 x1.98 (docs said x2.05); stopped at 50, age 60: x1.78 (docs x1.84). Same order, not equal; the docs lines
  stay marked "not computed" in favour of this log.
- **Reading:** the known-answer comparison against the published curve is decided by this arithmetic without NHANES; it is a statement about model structure
  (a g-only reading with a fixed lag), not a validation or a refutation by data. Whether NHANES years-since-quitting data can tell a relaxation-time alternative
  from the g-only reading is the open P0 question (power by simulated worlds on the real design, effect from the published curve), not yet done.


## G-T2, preflight step 2: not registrable as designed (iteration 82)

`sim/gt2_relax.py` (C2 with a relaxation of the smoking multiplier after stopping; limits checked: tau -> 0 equals C2, tau -> infinity equals smoking
continued K = 40 years) and `sim/gt2_power_preflight.py` (self-test PASS; checkpointed, resumable per LL-7; `results/gt2_power_log.txt`).
- **Finding:** switching the growth multiplier off at once (the strongest relaxation) leaves 79.8 % of the excess at 10 years after stopping (stop 50, lag 5), the same
  as step 1: clones already initiated keep growing toward cancer after the stop. No relaxation time can reach the published 36.9 %, so the alternative "published decay"
  does not exist inside the C2 family. **No worlds were run**; the power preflight stops by itself on this check.
- **Decision (rule from the goal file's kill criterion):** G-T2 is **NOT REGISTRABLE** as designed. The structural result stands as the G-T2 outcome, with its limits:
  C2 with growth-only action and a fixed 5-year lag cannot reproduce the published decay of the excess after stopping (about 37 % at 10 years); a reading in which stopping also
  removes or arrests initiated clones (clearance, a lag shorter than 5 years, an effect on initiation or conversion) would be needed. This is a statement about the model,
  not about any person, and not a data test.
- Consequence for G-T3 and G-T4: a g multiplier stays a smoking-specific assumption; any drug "g lever" reading must report that the cessation yardstick fails.


## G-T3 (treatment track), preflight step 1: aspirin as one multiplier on g, model-only prediction (iteration 83)

`sim/gt3_aspirin_prediction.py` (self-test PASS), log `results/gt3_aspirin_prediction_log.txt`. Deterministic, no data. Ages 50-70, both sexes; multiplier on g from
randomisation; calibrated ONLY on the incidence OR 0.76 from year 3 (PMID 22440946); incidence = C2 malignancy rate (lag 0), death = same with the fixed lag.
- **Calibration needs a very large effect on g:** exp(-c) = 0.42 (window 8 years), 0.29 (window 6), 0.51 (window 10); for window 6 the lower end of the published incidence interval (0.66)
  is not reachable by any multiplier (incidence ratio floors near 0.69 in 6 years).
- **Predictions (window 8, lag 5):** cancer-death OR from year 5 = 0.925 (band from the incidence interval 0.889-0.964); overall 0.966 (0.950-0.984); onset of the death effect
  (ratio under 0.95) in year 6.5. Published: 0.63 (0.49-0.82) from year 5, 0.85 (0.76-0.96) overall. With lag 3: 0.838 from year 5, onset 4.5; with lag 8 the death effect is
  almost absent in 10 years. **Refuting row of the goal file (year-5 OR outside 0.49-0.82, or onset under 2 or over 8 years): MET** in the base case; and in every window x lag
  shown the year-5 OR stays above 0.82. The model band (0.075 wide) is narrower than the published interval (0.33), so the comparison is informative.
- **Reading, model structure only:** a single multiplier on growth, calibrated on incidence, cannot give the published size or timing of the effect on cancer death
  (the effect is far weaker and later). The onset follows the fixed lag by construction (lag sweep). Cautions kept from the goal file: the year-5 OR is a post hoc analysis of
  trials of mixed doses; incidence and death ORs share trials; ASPREE (HR above 1 at 70+) is outside what a one-multiplier model can produce and is reported as such.
  No dose, no use, no statement for any person. The comparison is arithmetic against a published number; it is not a data test and not a pre-registered one.
- Not done: smoker versus never-smoker split, metastasis contrast (no metastasis stage in C2).


## G-T7 (treatment track): two workflow rounds, no survivor (iteration 84)

Targets, intervals and pass rule were committed before any fit (526632d). Workflow `.claude/workflows/gt7-mechanism-loop.js`, run wf_75f116e0-701: 18 agents, 2 rounds, 7 mechanisms,
each with a script, self-test (all re-run by the main session: PASS), a fit on calibration targets only, one held-out read, and an independent critic. Reports `results/gt7_round1.md`, `results/gt7_round2.md`.
- **Round 1:** lethal (lethality of arriving malignancies plus lag spread) and regrate (clone regression) UNREACHABLE (calibration not met); depfrac (promotion-dependent fraction) and convert (exposure acts on conversion) calibrate
  (6 of 6) and fail held-out targets (halflife under 50; all three).
- **Round 2:** lethclass, recolonise, memory calibrate 6 of 6 and each passes only 1 of 3 held-out targets (year-5 aspirin OR, or the under-50 half-life).
- **Reading, limits stated:** fast removal of one pool of clones collapses to one number (about 23 % removed) and gives half-lives (3.3-3.7 y at 40, 8.2 y at 70) too short and an aspirin year-5 OR of 0.80-0.83 against 0.63;
  the data seem to want a tail that grows with age at stopping and a deepening of the aspirin effect from 0.85 to 0.63, which none of the seven forms produces. A variant that removes only exposure-attributable clones is untried.
  Held-out targets are few; two use a +-30 % tolerance declared by the workflow, not a published interval; aspirin calibration and held-out come from the same trials; E17 S7 already seen; mechanisms were designed after earlier
  failures were known. A refuted description says only that these forms do not fit; it is neither support for nor evidence against a biological mechanism. No clinical claim.
- Disclosed: `results/gt7_memory_err.txt` is a stray stderr file from a builder; kept unedited. Agents wrote only new files; the main session reviewed, re-ran the self-tests and committed.

## G-T7 round 3 (treatment track): one descriptive candidate, no survivor (iteration 85)

The workflow gained `startRound` and `prior` arguments (a round can start from earlier failures); the targets, intervals and pass rule are unchanged. Run wf_ba5dd9ef-60b: 8 agents, 3 mechanisms
(logage, freeze, durscale), self-tests re-run by the main session: PASS. Report `results/gt7_round3.md`, claim C-072.
- freeze and durscale: 6 of 6 calibration, 2 of 3 held-out. logage: 6 of 6 and 3 of 3, but not a survivor under the pass rule (flat profile on theta, equal-fit rival, critic found a break).
- Disclosed limits: logage's functional form was chosen after model-side half-lives from rounds 1-2 were known, so its half-life pass is not an independent test; its smoking leg does not use the C2 clone dynamics;
  the aspirin held-out depends on the window; the half-life tolerance (+-30 %) is the workflow's. Next honest step, if the owner wants it: pre-register a logage-type form with a stated window and onset on data not yet seen. No clinical claim.

## Logage preflight (rule P0): decision rule fixed before the run (iteration 86)

Owner's decision (2026-11-27): prepare a registered test of the logage form (claim C-072). Script `sim/logage_preflight.py` (self-test PASS, `results/logage_preflight_selftest.txt`).
- **Read:** the design of the pooled NHANES 1999-2014 sample only; every death is simulated; the outcome column is not read.
- **Worlds:** 100 null (C2, E21 numbers) and 100 alternative (former smokers follow h_n + (A/T)^beta (h_c - h_n), beta 5.3334 frozen in `results/gt7_logage_log.txt`; r scaled to equal expected deaths); seed 5301; 7 processes; checkpoint `results/checkpoints/logage_preflight.jsonl` (a resumed run is the same run).
- **Test:** fit C2 by `sim/cell_fast_fit.py` (BFGS gtol 1e-5, 200 iterations, Nelder-Mead polish, start at the E21 numbers); S = (observed - expected)/sqrt(expected) among former smokers 10 or more years after stopping; one-sided.
- **Rule:** threshold on -S = max(1.645, 95th percentile of -S in null worlds); type I error at most 0.08; power at least 0.80; otherwise NOT REGISTRABLE on this sample. S by age at stopping (before 50, 50 or later) is a read-out, not a gate.
- **Disclosed before the run:** the sample is not virgin for this question. E17 S7 already showed observed/expected of 0.91, 0.93, 1.04 by time since stopping under C2 on 2005-2014, which makes a rejection of C2 unlikely;
  the published curves are for lung cancer and NHANES gives all-cancer death (dilution); the logage family was chosen after earlier failures were seen. A registration on this sample would therefore be a test of a foreseeable outcome and must say so.
- Command, one run: `OMP_NUM_THREADS=1 TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/logage_preflight.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool > results/logage_preflight_log.txt`

## Logage preflight, after the run: NOT REGISTRABLE on the pooled NHANES sample (iteration 87)

One run, 1.53 hours, no restart, empty error file. Log `results/logage_preflight_log.txt`, checkpoint `results/checkpoints/logage_preflight.jsonl`.
- Design: 31275 adults, 6650 former smokers, 4235 stopped 10 or more years before examination (3381 before age 50, 854 at 50 or later). Expected deaths in that group: C2 276.2, logage 234.7 (ratio 0.850).
- Null worlds: S mean +0.011, SD 0.736; threshold 1.645 (the 95th percentile of -S is lower, so the floor 1.645 applies); above it 3 of 100 (Wilson 0.010-0.085): type I error within 0.08.
- Logage worlds: S mean -1.990, SD 0.782; power 70 of 100 = 0.700 (Wilson 0.604-0.781): **below 0.80**. The refit of C2 absorbs part of the difference (fitted smoking effect e2 falls from 0.213 to 0.186).
- Read-out: S by age at stopping is -1.39 (before 50) and -1.46 (50 or later): the sample cannot see the logage signature (slower decay for a later stop).
- **By the rule fixed before the run: no registration on this sample; no pre-registration file is written; the outcome stays unread for this question.**
- Exploratory, after the result, not a rule change: with the empirical null percentile alone (no 1.645 floor) power would be higher, but the floor was fixed beforehand and the null SD below 1 comes from the refit; a redesign (statistic with unit null variance, a site-specific outcome, or more deaths) would need its own preflight. No clinical claim.

## Target articles re-read (improvement S1): full texts not accessible; one unverified assumption found (iteration 88)

Record: `docs/LECTURE-CIBLES.md`. Full texts of PMID 32603182, 23764305 and 22440946 could not be read (subscriber-only or blocked; none in PubMed Central). From the abstracts, re-read:
- The half-lives 6.98 and 12.99 years (PMID 23764305) are given "by age" without a definition; G-T7 read them as age at stopping. This is an unverified assumption that bears on claims C-071 and C-072 (held-out half-life targets) and on the logage signature. The claims stand as computed; their reading is weaker than stated.
- A half-life with a published interval exists (9.93, 9.31-10.60) and a published share at 20 years (19.7 %, 13.3-26.4) was not used. Exploratory check after the fact: logage gives about 16.6 %, the constant-rate rival about 14.7 %; both inside.
- The aspirin death OR (34 trials, all doses) and incidence OR (six primary-prevention low-dose trials) come from different sets of trials. `program/TREATMENT-GOAL.md` section 9 is not edited.

## Search for the target articles, and an open target by age at stopping: rule written before the calculation (iteration 89)

Owner's instruction (2026-11-27): no copies available; search and continue. Searched: Europe PMC, OpenAlex, PubMed Central, publisher pages, the first author's site, an open book chapter.
- PMID 32603182, 23764305, 22440946: still no readable full text (not in PubMed Central or Europe PMC; publisher pages refuse automated access). An open chapter by the same group repeats the abstract of PMID 23764305 and does not define "age" either. The assumption recorded in iteration 88 stays unverified.
- Open replacement with a DEFINED age at stopping, read in full in PubMed Central: Pirie et al. 2013 (PMID 23107252, PMC3547248, doi 10.1016/S0140-6736(12)61720-6), lung cancer mortality in UK women, relative risk against never smokers: stopped at mean age 22: 1.56 (1.03-2.37); 29: 1.84 (1.45-2.34); 39: 3.34 (2.76-4.03); 49: 5.91 (5.01-6.97); continuing smokers 24.0 (21.3-27.1); mean start ages 17, 18, 19, 19.
- **Rule (script `sim/pirie_agestop_check.py`, nothing fitted):** share = (RR ex - 1)/(RR continuing - 1); interval = widest combination of the two published intervals (declared, not published); attained age 63 central, 58 and 68 as sensitivity ("mainly in their 60s"); forms frozen as in `results/gt7_logage_log.txt` (C2; logage beta 5.3334; constant rate d 0.0959). A form whose count of targets inside changes between 58 and 68 is called fragile.
- **Status: exploratory, not a held-out test.** The two relaxation forms are closed-form and their values were worked out by hand while this rule was being written (logage near the lower edge at stop 29; constant rate inside all four at 63). The attained age 63 was taken from the article's wording, and the hand values were known before the script ran. Not corrected: lung cancer against all-cancer death, women only, lighter smoking in early quitters, healthy-entrant selection. `program/TREATMENT-GOAL.md` section 9 is not edited.

## Open target by age at stopping, after the calculation (iteration 90)

Log `results/pirie_agestop_log.txt` (rule committed before the run: cd0297d). Nothing fitted.
- At the central attained age 63: C2 (growth-only, fixed lag) is outside all four intervals, with shares 3 to 5 times the published ones (7.8, 19.2, 39.9, 67.8 % against 2.4, 3.7, 10.2, 21.4 %). This repeats claim C-069 on an independent source.
- logage is inside 3 of 4 (1.60 % against a lower edge of 1.72 % at stop 29); the constant-rate relaxation is inside 4 of 4. Over the declared range 58-68 all counts change (logage 3, 3, 2; constant rate 2, 4, 3; C2 0, 0, 1): every form is fragile by the rule, and the two relaxation forms are not separated.
- **Reading:** in the one open source where age at stopping is defined, a decay rate that slows with attained age (logage) does no better than one constant rate. The "signature" attributed to logage in C-072 has no support here. Exploratory; lung cancer mortality in women; no dose; no clinical claim.

## V2 held-out read, after the run (iteration 91)

Rule frozen in e6cf2be and script in cdaf573, both before the numbers were read; extraction by a separate agent into `results/targets_v2_holdout.json` (PDF-text extraction for Wakai, matched by column order: not checked by a person). One read: `results/v2_holdout_log.txt`.
- **H2, Park 2024 (Korean men, incidence, 5147 / 2310 / 527 cases):** published share of the continuing excess 97.6 % (89.3-107.1) at < 10 y, 44.1 % (38.1-50.0) at 10 to < 15 y, 8.3 % (3.6-13.1) at >= 15 y.
  C2: 100.0, 72.0, 64.1 % (1 of 3); logage 60.2, 30.4, 23.7 % (0 of 3); constant rate 61.9, 30.2, 22.6 % (0 of 3); same counts at stop ages 40 and 60. **All three forms fail H2.**
  The relaxation forms fall too fast at first and too slowly later; C2 holds the plateau but does not fall.
- **H1, Wakai 2001:** does not fit the frozen definition (Table III uses 10-year attained-age bands, Table II 5-year bands); only two rows matched by accident, with intervals 17-165 % and 38-219 %. **By section 3.4 H1 is dropped; the "PASS" printed for H1 in the log is void.**
- Exploratory, after the source was read (not a test; `sim/v2_wakai_explore.py`, `results/v2_wakai_explore_log.txt`): pooling the two 5-year non-smoker bands and using the printed mean ages, 11 rows with 5 or more deaths: C2 11, logage 10, constant 9 inside. The intervals are so wide (deaths 5 to 25) that this source cannot separate the forms; the non-smoker rates rest on 4 to 13 deaths and their uncertainty is not carried. Signature pairs: the published share rises with stop age in 11 of 17 overlapping pairs: weak, pairs not independent.
- **Reading:** no frozen form survives V2. Across the open sources the published decay disagrees in shape (Reitsma: smooth, 36.9 % at 10 y; Park: near 100 % for under 10 y, then 8 % beyond 15 y; Pirie: small residuals for early stoppers). A lead, formulated after seeing Park and therefore not tested: a plateau followed by a fast fall (a lag with a decay), which none of the three forms has. Park's quit groups are quitters during follow-up, adjusted for pack-years, incidence not death; the mean time since stopping inside "< 10 y" is not known. No clinical claim.

## V2 round 1, after the held-out read (iteration 92)

Plan and H3 rule f36f7d2; fit frozen 136ee00 (the extraction file existed when the fit ran, but the fit does not open it and it was not read before the freeze). Logs: `results/v2_round1_fit_log.txt`, `results/v2_round1_h3_log.txt`.
- **Calibration on all seen sources (12 rows):** no form fits them together: losses weibull 109.2, lagexp 103.2, constant rate 162.1 (an adequate fit would be near 12). Park 2024 gives most of the excess (its plateau then fast fall); the seen sources disagree with each other. Both 2-number forms beat the rival on calibration (differences 53 and 59, bar 3.84); no profile is flat.
- **H3, CHANCES (Ordóñez-Mena 2016), read once:** published shares 56.7, 27.5, 8.0 % (incidence) and 67.1, 34.3, 10.2 % (mortality) for <= 9, 10-19, >= 20 years since stopping.
  Inside at the central t: weibull 3 of 6, lagexp 5, constant rate 5; at the sensitivity choices weibull 4 and 4, lagexp 4 and 4, constant 4 and 6. **Verdict: weibull fails; lagexp and the constant rate pass; no 2-number form is preferred over the rival.**
- **Reading:** a large pooled source of 19 cohorts shows a smooth decay close to a constant rate (half-life about 8 years), like Reitsma, and not Park's plateau. The plateau-then-fall lead (C-075) is not supported: Park's shape may come from its design (quitting during follow-up, pack-year adjustment). The cell model C2 (growth-only, fixed lag) remains the part that fails (C-069, C-074, C-075). No clinical claim.

## C2 with a constant-rate relaxation in former smokers: design-only screen, rule before the run (iteration 93)

Owner's go-ahead (2026-11-27, "Continue" after the proposal). Before a 1.5-hour P0 preflight, a design-only screen (`sim/constrelax_screen.py`, self-test PASS; no death read):
expected deaths among former smokers 10 or more years after stopping under C2 and under h_f = h_n + exp(-d (T - A)) (h_c - h_n), d 0.0837 (frozen, C-076), r scaled to equal total deaths.
z = (E_C2 - E_alt)/sqrt(E_C2). **Rule:** if z for the constant rate is at most z for logage (which gave power 0.70, C-073), the full preflight is forecast NOT REGISTRABLE and is not run; otherwise it is run with the decision rule of iteration 86.

## Constant-rate screen, after the run (iteration 94)

Log `results/constrelax_screen_log.txt`. Expected deaths among former smokers 10 or more years after stopping: C2 276.2; constant rate 236.3 (z 2.40); logage check reproduced (234.7, z 2.50).
**By the rule: z 2.40 <= 2.50, the full preflight is forecast NOT REGISTRABLE and is not run.** The pooled NHANES sample cannot tell C2 from a relaxation of the excess after stopping, whatever its form; a test of this question needs more deaths or a site-specific outcome (improvement S2) or a new cohort (S4). No clinical claim.

## S3 round 1: survival module in place of the fixed lag (aspirin), rule before the run (iteration 95)

Owner's choice "3" (2026-11-27). Plan and rule `results/s3_round1_plan.md`, script `sim/s3_survival_aspirin.py` (self-test PASS), committed in 6ddb353 before the full run.
Forms: R0 fixed lag 5 (rival, G-T3); F1 exponential time from diagnosis to death among fatal cases, mean m swept 0 to 5 years (not fitted); F2 = F1 with a factor 0.64 on the fatal fraction in the aspirin arm (distant-metastasis HR, PMID 22440947 abstract, used as input).
Disclosed: the self-test printed the F1 bound (0.727 at m = 0, window 8) before the plan was committed. Consistency read only: every aspirin number is seen.

## S3 round 1, after the run (iteration 96)

Log `results/s3_survival_aspirin_log.txt`. Window 8, multiplier on g 0.418 (calibrated on the incidence OR 0.76 only).
- R0 fixed lag 5: death OR from year 5 0.925, overall 0.966: both outside (as C-070).
- **F1 (survival timing only, no extra aspirin effect):** from year 5 0.727, 0.744, 0.760, 0.790, 0.814, 0.845 and overall 0.811 to 0.907 for m 0, 0.5, 1, 2, 3, 5. Both inside for m up to 3 years; at m 2 inside at windows 6, 8 and 10 (not fragile); at m 3 the year-5 OR leaves the interval at window 6 (0.822).
- **F2 (with the post-diagnosis factor 0.64):** year-5 OR inside for m 2 and above, but the overall death OR falls to 0.52-0.71, below 0.76, for every m: F2 overshoots in both variants.
- **Reading:** the failure of G-T3 on cancer death (C-070) comes from the fixed 5-year lag, not from the single multiplier on g. With a realistic spread of time to death among fatal cases (mean 3 years or less), one multiplier calibrated on incidence alone gives death ORs inside both published intervals, though at the upper side of the year-5 one (0.79 against 0.63 at m 2). Adding the metastasis HR on top is too strong. Next step: read an external survival source to fix m (not fitted), then a blind aspirin source outside Rothwell's trial set for a held-out test. Consistency only, seen numbers, overlapping trials; no dose; no clinical claim.

## S3: external time to death from SEER, rule then read (iterations 97-98)

Source chosen blind (SEER Cancer Statistics Review 1975-2017, Table 2.9, all sites, relative survival); rule committed in 30c2139 before extraction; extraction by a separate agent (`results/s3_seer_survival.json`, pdftotext, not checked by a person); one read `results/s3_seer_read_log.txt`.
- From the 1990-1994 column, the time to death among excess deaths within 20 years has a mean m of 3.59 years and a median/ln 2 of 1.87 years; the distribution is heavy-tailed.
- **Primary verdict (exponential at the mean m, window 8): NOT CONSISTENT.** The year-5 death OR is 0.825, just above 0.82; overall 0.894 is inside.
- **FRAGILE:**
  - window 10 gives both inside;
  - the median reading and the empirical SEER distribution give both inside at every window (0.787-0.801 from year 5);
  - 1985-1989 gives 0.822, out.
- Reading: with an external time to death, a single multiplier on g lands at the upper edge of the published year-5 interval. The fixed lag was most of the C-070 failure, but not all of the gap to 0.63 is closed. Consistency only, seen numbers.

## S3: JPPP held-out test, rule then read (iterations 99-100)

Source chosen blind: JPPP cancer sub-analysis, PMID 30046729, outside Rothwell's 2012 sets by date. Predictions and rule committed in 7b6f397, read script in 31828dd, both before the numbers were opened. Extraction by a separate agent (`results/s3_jppp_extracted.json`); one read: `results/s3_jppp_read_log.txt`.
- **Published:**
  - new cancers: HR 1.24 (1.06-1.46), 332 against 271;
  - cancer-related death: HR 1.08 (0.85-1.38), 134 against 125.
- **Predicted (frozen):** incidence 0.881 and death 0.901. T1 is outside, T2 inside. Over the sensitivity choices 0 or 1 of 2 are inside.
- **Verdict: F1 FAILS JPPP (FRAGILE only between 0 and 1 of 2).** The null ratio 1.0 is outside the T1 interval, so the source is informative. Rival R0 also fails T2: it predicts no death within 5 years, and there were 259.
- **Reading:**
  - A multiplier on g of 1 or less cannot give more cancers in the aspirin arm. This is the same structural limit as ASPREE (C-070).
  - Possible reasons were not tested: detection through bleeding in an open-label trial (not checked against the trial's discussion), an older population (mean age 70.6), a Japanese population, a short follow-up.
  - Not used, as it is not a target: cancer deaths after year 5 (5 against 16, "data not shown").
  - One source only; V2 needs two for a survivor. No clinical claim.

## S3 round 2: ASCEND and WHS held out, detection form D (iterations 101-102)

Plan, predictions and rule 55b66a7 before extraction; extraction by a separate agent (`results/s3_round2_extracted.json`, main texts only, not checked by a person); one read `results/s3_round2_read_log.txt`.
- **Published (new cancers):** ASCEND rate ratio 1.01 (0.92-1.11), 897 against 887; WHS trial period HR 1.00 (0.93-1.07), 1568 against 1568. Cancer death is not in either open main text (supplement or appendix only): T2 is missing for both, recorded.
- **F1 (one multiplier on g, calibrated on Rothwell's incidence OR 0.76):** predicted 0.829 and 0.759, outside both intervals at every follow-up. **F1 fails ASCEND and WHS, and JPPP (C-080): three of three placebo-era trials.**
- **D (earlier diagnosis, delta calibrated on JPPP):** it needs delta 0.97 at L 2 years, which is implausible, and cannot reach JPPP at all at L 1. It is inside ASCEND (1.064) but FRAGILE (out at 6 years), and fails WHS (0.928; FRAGILE). It does not survive. By the letter of the rule it is "preferred over F1", but only on ASCEND, where the null ratio 1.0 is also inside: **not separated from no effect.** No support for a detection mechanism.
- **Reading:**
  - In three trials chosen blind (JPPP, ASCEND, WHS: 5 to 10 years, about 70,000 people), aspirin shows no fall in new cancers. The model calibrated on Rothwell's incidence OR 0.76 predicts a clear fall in all three.
  - The disagreement is between the calibration target and the held-out trials, before it is about any mechanism. A growth-slowing aspirin effect that is large within 10 years is not supported.
  - Not tested: a late effect, after 10 years and for colorectal cancer, which long follow-ups report.
  - Not corrected: populations, dose (WHS every other day), adherence. No clinical claim.

## S3 round 3: late aspirin effect, design table, rule then read (iterations 103-104)

Plan and rule b8d12cd before extraction; extraction by a separate agent (`results/s3_round3_extracted.json`, not checked by a person); one read `results/s3_round3_read_log.txt`.
- **Design-only (no target):** in C2, no cell property acted on by aspirin gives a late-only effect.
  - Initiation: under 0.5 % at any time.
  - Conversion: immediate effect, with a rebound after stopping.
  - Promotion: the effect starts during treatment and the late effect is tied to the early one. With 5 years of aspirin, early 0.95 gives late 0.927.
- **WHS, post-trial (held out):** published total-cancer HR 0.93 (0.85-1.02). Calibrated on the trial period (1.00), C2 predicts 1.000 (band 0.90-1.10). It is inside, but so are the rival (late = early) and no effect: **NOT SEPARATED.**
- **ASPREE extended follow-up:** the full text could not be opened, so the source is dropped under section 3.4. It was not replaced by the abstract, and its abstract was not read by the main session.
- **Reading:** C2 is not contradicted by WHS's late period, but WHS cannot separate it from a constant effect or from no effect. With one usable source the tied form does not survive the V2 bar of two. The late, colorectal-specific effect that long follow-ups report cannot be checked here, because C2 is all-site. Not corrected: women only, every-other-day dose, opting in, post-trial aspirin use. No clinical claim.

## S3c: colorectal aspirin, source screen and P0 preflight on PHS (iteration 105)

Owner chose "option 1" (colorectal aspirin model, blind source, P0 first) on 2026-11-27. Inputs gathered by separate agents, no aspirin outcome passed: SEER colorectal age-specific incidence 2013-2017 (`results/s3c_seer_colon_incidence.json`) and a design-only candidate list (`results/s3c_candidate_sources.md`). The seen colorectal numbers (CAPP2, WHS, ASPREE-XT) are calibration only, not held out.
- **Independent sources:** only the Physicians' Health Study (PMID 9556464) is patient-independent of the seen list and has a post-trial phase (open-label, self-selected after 1988). TPT, BDAT, SALT and UK-TIA sit inside Rothwell 2010.
- **P0 (`sim/s3c_p0_power.py`, self-test PASS, log `results/s3c_p0_power_log.txt`, claim C-083):** expected control cases 74-171 over 12 years against 355 needed for HR 0.80. Power at most 0.49 (HR 0.80), 0.10 (HR 0.93). **NOT REGISTRABLE on PHS.**
- **Disclosed deviation:** script and decision rule were not committed before the run. The calculation reads no outcome.
- **Reading:** a colorectal held-out test needs far more colorectal events than any one independent trial gives here. Options for the owner are pooled sources (Rothwell 2010 is seen), cohorts of 100,000 or more (NHS, CPS-II: observational, dose by self-report), or no held-out test and a consistency read only.

## S3c: dedicated colorectal model, base fit fails its acceptance (iterations 106-107)

Plan and rule 0a5dfe5, script and self-test (PASS) before any fit; round 1 fails rule 1 (0.247 men, 0.307 women, `results/s3c_colon_log.txt`); round 2 rule committed after a look at the residuals (50-54 left out: screening-onset jump in SEER), run `results/s3c_colon_round2_log.txt`: men 0.136 accepted, **women 0.195 rejected** (claim C-084). The rule says stop: the aspirin calibration and the consistency reads were **not run**, and no further rule change was made in this session.
- **Reading:** a smooth constant-coefficient two-stage model does not follow the colorectal age curve (a young-age flattening, an excess at 45-54 from screening) within the declared tolerance. No aspirin number was involved.
- **Options (owner):** (a) round 3 restricted to ages 55 and above, the range of the aspirin follow-ups, a second rule change after seeing data, to be disclosed as such; (b) add an age-dependent initiation rate (one more number per sex), declared before the run; (c) stop the colorectal model here.

## S3c round 3: variants a and b, colorectal aspirin consistency read (iterations 108-109)

Rules 780dcdc before the runs; a variable name clash crashed the first launch after the accepted base fits and was fixed (`sim/s3c_colon.py`) without a rule change; logs `results/s3c_colon_round3a_log.txt` and `..._round3b_log.txt`; claim C-085.
- **Base fits accepted in both forms** (a: ages 55+, 0.037/0.050; b: age-dependent initiation, 0.053/0.071). Known misfit: in (a) the model overshoots under 50 (up to +0.83 at 30-34), in (b) it undershoots 50-54 (-0.22, -0.26, screening).
- **Aspirin on clone growth passes both consistency reads in both forms, FRAGILE and NOT SEPARATED from a constant effect of 0.80.** Initiation cannot reach 0.80; conversion fails (a) or is unreachable (b).
- **Reading:** the colorectal model removes the all-site obstacle of C-080 to C-082 but does not give the late-only pattern the published 0.58 suggests: the early ratio is 0.81-0.84. Both reads are on seen numbers.
- **Not done:** the control-event count for a future test (plan item 7). Recommended next: that count from these design outputs, then P0 on a larger cohort source (owner decision).

## S3c: control events needed, plan item 7 (iteration 110)

`sim/s3c_events_needed.py` (asserts the 355 events of C-083 for HR 0.80) reads only the design ratios printed in the round-3 logs; output `results/s3c_events_needed_log.txt`; claim C-086. No outcome read, no rule change.
- **Promotion slot, one 5-year period against no effect:** 192-704 control events with 5 years of aspirin, 233-2185 with 10 years, smallest at years 5-15 after the start. Initiation does not reach 0.80; conversion needs 21-24 events early but its late ratio is 1.1 and it failed the reads.
- **Not done, owner decision:** P0 on NHS or CPS-II. Event counts are not the obstacle there; the obstacle is design: exposure is self-reported, not randomised, with no post-start window structure, so the model's period ratios cannot be read directly. I did not run a P0 from remembered cohort facts.
- **Options:** (a) a P0 only after the full texts give person-years and exposure by period; (b) stop the aspirin track here, keeping C-085 and C-086 as consistency reads with the design output; (c) another cancer or treatment track.

## S3c: cohort design facts and mechanism review (iteration 111)

Owner (2026-11-28): continue the aspirin track and look at the principle behind the effect for use in other cases. Two agents, no aspirin effect size requested from either.
- **Cohort design facts (`results/s3c_cohort_design_facts.md`, X-008):** NHS read from the full text page (82,911 women, 962 cases, non-users 219 cases in 412,064 person-years; duration of use and dose by period reported; years since start of use not seen), numbers read by a small-model tool and not checked against the tables. CPS-II: paywall, nothing obtained. The P0 on a cohort is therefore **not run**: the control is non-users, not a randomised arm, and the model's period ratios have no matching window.
- **Mechanism review (`results/aspirin_principles_review.md`, X-009):** abstract-only evidence. Main points: PGE2 blockade acts on net growth of initiated clones (supports the promotion slot as an argument, not a proof); the effect is conditional on tissue state (15-PGDH, PIK3CA) so a cohort ratio is a mixture; growth slowing and immune clearance are not separable in a net-growth model; the fitted g is not a division rate; benefit may vanish in old age (ASPREE); the harm side comes with the same COX inhibition; observational drug-cancer links (metformin, statins, beta blockers) carry immortal-time bias and should be discounted before reuse.
- **Reading:** the principle that transfers is a conditional, net-growth multiplier on initiated clones with a delay and an age limit, not a free multiplier. No clinical claim.

## Aspirin track: other drugs and non-cancer aspirin evidence (iteration 112)

Owner (2026-11-28): apply the principle to other drugs, keep the aspirin results; aspirin also shows benefits in other conditions and some very old healthy people take small doses (remark from Dr Maurin's circle, an anecdote, not data).
- **Other drugs (`results/other_drugs_principle_review.md`, X-010):** best next candidate celecoxib/NSAIDs (same slot, adenoma and adjuvant trials give a stage contrast); then sirolimus (strongest randomised effect but transplant skin cancer only); vitamin D only with a mortality endpoint. Not to model: metformin, statins, beta blockers, SGLT2/GLP-1.
- **Aspirin outside cancer (`results/aspirin_non_cancer_elderly_review.md`, X-011):** balance sheet at equal weight. Clear benefit in secondary prevention; in primary prevention a small vascular gain with more major bleeding; in healthy people aged 70 and over (ASPREE, ASPREE-XT) no gain in disability-free survival, dementia or healthspan and more bleeding; the sight of healthy very old people on aspirin is weak evidence because of survivorship and healthy-user bias (inference, no aspirin-specific paper found). No trial of stopping in healthy very old people found.
- All abstract-only, no full texts, no clinical claim; individual decisions belong to a physician (6 questions listed in the file). All earlier aspirin results kept.

## S3d: celecoxib/NSAID design-only source screen (iteration 113)

Owner (2026-11-28): go ahead; PMIDs of the earlier reviews taken as OK for now, human check later (stays "none" in the ledger). Agent screen, no effect size read (`results/s3d_nsaid_candidate_sources.md`, X-012).
- Six candidate trials, all adenoma or recurrence endpoints, about 3 years of treatment, no post-trial cancer follow-up, none independent of the abstract-level reading already done for APC and CALGB 80702.
- **No P0 run, and the rule answer is "not registrable on these sources":** none reaches 100 control-arm invasive cancers, and the model predicts invasive incidence, not adenomas. Testing it would first need an adenoma stage in the model (an extra pre-malignant compartment), which is a model change, not a test.
- **Options (owner):** (a) add an adenoma compartment to the colorectal model, then screen adenoma trials (APC, PreSAP, SECT) for a held-out read; (b) stop the NSAID line and keep the aspirin results with the design table; (c) open another drug from the shortlist (sirolimus, vitamin D).

## S3d: adenoma compartment, base fit and control-arm check (iteration 114)

Plan and rule eb6261e, script and self-test (PASS, after fixing a death-versus-birth term in the survival integral caught by test (a), before any fit) in the commit before the runs; logs `results/s3d_adenoma_round3a_log.txt` and `..._round3b_log.txt`; claim C-087. Inputs: Liang 2022 prevalence by age and sex (full text, by an agent), placebo-arm recurrence of APC and PreSAP (abstracts).
- **Prevalence fit:** variant a accepted (0.051 men, 0.111 women); variant b fails for women (0.428). The prevalence curve flattens after 70 while variant b's rising initiation overshoots (0.71 vs 0.50 at 85+).
- **Rule 3 (control-arm 3-year recurrence) fails in both variants:** predicted 1 to 5 % against 49 to 61 % observed.
- **By the frozen rule the held-out aspirin read on adenoma trials (AFPPS, UKCAP) is not run, and no rule was changed after seeing the numbers.**
- **Reading:** prevalence is reproduced, incidence of new lesions is not. The rate of new clones implied by the cancer curve is about ten times too low for surveillance populations, whose recurrence is mostly missed or persistent lesions and a higher-risk subgroup. An independent-Poisson compartment cannot carry that; a model with a subject-level risk (frailty) or detection process would be needed: a new model, not a test.
- **Options (owner):** (a) add a subject-level risk (two groups: average and high-risk) and a detection probability, rules frozen first, then rerun rule 3; (b) stop the colorectal adenoma line and keep C-085 to C-087; (c) open sirolimus or vitamin D.

## S3e: sirolimus design-only source screen (iteration 115)

Owner: continue as proposed, record inconclusive tests (2026-11-28). Screen by an agent, no effect size read (`results/s3e_sirolimus_candidate_sources.md`, X-013), abstracts only.
- **No P0 run; not registrable on these sources:** none documents 100 control-arm events (TUMORAPA 56 control patients; CONVERT about 21 skin cancers in 2 years; others too small or too short). The comparator (calcineurin inhibitor) adds harm, so one multiplier cannot separate the drug effect from the removal of harm.
- The two-stage model could represent transplant skin SCC (immunosuppression as raised initiation or clone survival) but needs age- and time-since-transplant incidence and prior-SCC counts from a registry (ANZDATA, SRTR), not yet gathered.
- Recorded in `docs/ASPIRINE-NON-CONCLUANT.md`. Options (owner): (a) gather registry inputs and screen heart/liver trials and ORION/RESCUE (full texts); (b) vitamin D with a mortality endpoint; (c) pause the drug line and take one of the untried aspirin angles.

## S3g and S3f: responder mixture and vitamin D screen, in parallel (iterations 116-117)

Owner (2026-11-28): angle 1 (mixture) and the vitamin D line in parallel; vitamin D is also recognised for general benefits, so its review is balanced.
- **S3g (C-088):** plan and rule 4232241, script and self-test (PASS) before the runs, logs `results/s3g_mixture_round3a_log.txt` and `..._round3b_log.txt`. The mixture cannot reach 0.80 at f 0.25, the late ratio stays 0.77-0.79 against the published 0.58, and passing is the same as the f = 1 model: NOT SEPARATED, no support for a responder subtype. No rule changed.
- **S3f (X-014):** design-only screen and balanced review by an agent, abstracts only (`results/s3f_vitamin_d_screen.md`). Only VITAL and D-Health plausibly reach the event bar; all trials enrolled mostly replete people, so the question for deficient people is open; no P0 run, and the model would first need a mortality endpoint.
- **Options (owner):** (a) vitamin D: full texts of VITAL and D-Health for control-arm counts, then P0 on a cancer-incidence endpoint with a model that has a deficiency state; (b) aspirin angle 4 (age-dependent effect) or 3 (frailty and detection in the adenoma model); (c) pause the drug lines and go back to the main programme.

## S3h: age-dependent aspirin effect (iteration 118)

Owner (2026-11-28): angle 4. Plan and rule b4995a6, script and self-test (PASS) 4827b36, both before the runs; logs `results/s3h_age_effect_round3a_log.txt` and `..._round3b_log.txt`; claim C-089. Session was cut during the runs; the logs were complete on resume and were recorded as they stood, with no rerun and no rule change.
- **Result:** all A0 in {65, 70, 75, 80} pass both reads in both variants. WHS after 10 years stays 0.77-0.80 against 0.58 (no nearer than f = 1). ASPREE-XT ratio is 1.0 by construction for A0 of 70 or below; at A0 75 and 80 it is 0.92-0.96 and inside, and the calibration-0.67 fragility of C-085 is removed. Calibration 0.97 still puts the late WHS ratio out.
- **Verdict by frozen rule 5:** age dependence fixes the ASPREE fragility only; the WHS late dip is not explained; NOT SEPARATED from the constant effect. A0 is not identified; a real test needs age-stratified trial results not yet read.
- **Options (owner):** (a) read age-stratified results of aspirin trials (full texts) and freeze a test; (b) aspirin angle 3 (frailty and detection in the adenoma model); (c) vitamin D full texts of VITAL and D-Health; (d) pause the drug lines and return to the main programme.

## S3i, S3f full texts and S3j (iteration 119)

Owner (2026-11-28): "continue sur a et c et après b". Two agents read sources in parallel (abstracts or full text as marked in each file, no human check).
- **(a) S3i, X-015 (`results/s3i_age_stratified_facts.md`):** no age-defined stratum with a reported control-arm count was found. Whole-trial counts only (WHS colorectal placebo 249, 99 post-trial; ASPREE colorectal placebo 137). The likely sources are WHS Appendix Table 2 and ASPREE Figure 3 (a figure), not opened. **No age-stratified test could be frozen.**
- **(c) vitamin D, X-016 (`results/s3f_vitamin_d_fulltext_facts.md`):** VITAL placebo 824 invasive cancers, 187 cancer deaths; deficient stratum (below 50 nmol/L) 2001 people, 63 placebo cancers; D-Health placebo 1304 cancers, no baseline 25-OH-D, placebo cancer deaths not retrieved. Both pass the 100-event floor on all-cancer incidence; a deficiency-specific endpoint would very probably fail (judgement, not simulated). **No P0 run;** the model would first need a 25-OH-D distribution, dose response, mechanism and lag.
- **(b) S3j, C-090:** plan and rule 23a7bc3, script and self-test (PASS) before the runs, logs `results/s3j_frailty_round3a_log.txt` and `..._round3b_log.txt`. 33 cells, none reaches rule 3 in both sexes (best predicted recurrence 0.37 in a, 0.45 in b, against 0.49-0.61). **By the frozen rule the colorectal adenoma line stops; the held-out aspirin adenoma read is not run.** No rule changed.
- **Options (owner):** (a) obtain WHS Appendix Table 2 and ASPREE Figure 3 (PDFs or browser) and freeze an age-stratified test; (b) ask the VITAL and D-Health investigators or supply PDFs for the missing counts, then build a deficiency state; (c) pause the drug lines and return to the main programme.

## Unit validations on non-cancer biology, round 1 (iteration 120)

Owner (2026-11-29): validate each part outside cancer with biological data, as unit tests, so that a cancer use case is integrated on tested parts. Plan and rules `results/unitval_plan.md` frozen in 16809a4 before any data was retrieved; scripts and self-tests (PASS) in 6031293 before any input was read; inputs by two agents (`results/unitval_chip_facts.md`, `results/unitval_crypt_mutation_facts.md`, not human-checked). Registry `layers/unit_validation/UNITS.json`, gate `layers/unit_validation/GATE.md` (written by the validator). No rule changed after the numbers were seen.
- **U2, clone equation against clonal haematopoiesis by age (C-091): FAIL, form holds, parameter differs.** The birth-death equation reproduces the age pattern only with growth 0.10 to 0.40 per year (best 0.14); the growth measured in old age (0.033 to 0.076, C-042) fails in every setting. The equation is usable; a single constant growth equal to the late-life measurement is not. The sources themselves state faster growth earlier in life.
- **U7, fitted colorectal g against crypt fission in normal colon (C-092): BORDERLINE.** Fitted 0.067 to 0.138; mutant crypts 0.019 to 0.137 per year (KRAS 0.12), wild-type about 0.007 to 0.011. Same order of magnitude as mutant crypts, ten times the wild-type rate. Disclosed: two fusion rows entered the lower bound as run; verdict unchanged with fission rows only.
- **U1, mutation burden linear in age (X-017): CONTRADICTED, weakly.** Linear in 11 tissue groups; two single-cell studies of differentiated cells fit an exponential rise, significance against a linear fit not documented. Recorded against the assumption, as the loop requires under ambiguity.
- **U0 (C-042, C-068), already known: FAIL.**
- **Gate after round 1:** `l1_clonal_core` TESTED-FAIL (U0, U2 on the parameter; the form holds), `l1_mutational_signatures` TESTED-FAIL (weak); every other layer-1 mechanism UNTESTED; conversion and lag have no healthy-tissue observable.
- **What it means for a cancer use case:** the growth of a clone cannot be taken as one constant measured in old age. The next model step it names is an age- or size-dependent growth (fast early, slow late), to be written as a mechanism with its own frozen rule and tested first on blood, where both the age pattern and serial growth are measured.
- **Forking paths declared:** zero-prevalence and under-18 bands left out (decided before the data); the primary cohort chosen by the rule has no band under 60; tissue names in U1 not harmonised.
- **Options (owner):** (a) freeze rules for U3 to U9 from the design-only screen (`results/unitval_design_screen.md`) and run them; (b) write the age-dependent growth mechanism and test it on blood (U2 again with a new rule, serial growth as hold-out); (c) get age bands under 60 from a large cohort (figures only in UK Biobank, TOPMed, Iceland: needs supplementary tables).

## Unit validations, round 2: bands under 60 and age-dependent growth (iteration 121)

Owner (2026-11-29): option c, then b. The rule for b (`results/unitval_u2b_plan.md`, 7db0265) and its script with self-test (a84a322) were committed before the search of option c returned anything, so the new numbers could not shape the rule.
- **(c) bands under 60 (`results/unitval_chip_young_facts.md`, `results/unitval_chip_inputs_young.json`):** one large cohort, UK Biobank (n 360,451, threshold 2 %): 1.41 % at 40-49, 2.90 % at 50-59, 5.70 % at 60-69, back-calculated by the agent from event counts and percentages of a supplementary table (totals reconcile; to be human-checked first). TOPMed, Iceland, Kessler and Kar: age only in figures, not obtained.
- **(b) U2b, C-093:** growth fast before a switch age and equal to the measured late value after it. Calibrated on Jaiswal (60 and over), read on the UK Biobank bands under 60. Constant growth fails the younger bands (under-predicts 40-49 by a factor of about 2.9). The age-dependent form passes at the primary switch age 50, at the edge (log error -0.687 against 0.69), clearly at 40, and fails at 60. **Verdict by the frozen rule: SUPPORTED AND SEPARATED, fragile.** Early growth is not identified by the calibration bands; the switch age is a sensitivity axis that matters; one cohort and three bands. A candidate mechanism, not a validated one. No rule changed.
- **Gate:** `l1_clonal_core` stays TESTED-FAIL (U0, U2), with U2b as a passing candidate for the replacement.
- **Options (owner):** (a) human check of the UK Biobank back-calculation, then a second held-out cohort (a preprint on deceleration in 420,000 adults was seen in search results and not opened); (b) put age-dependent growth into the cancer core and rerun a registered cancer test (P0 first); (c) units U3 to U9.

## Age-dependent growth in the cancer core: preflight rule, fixed before the run (iteration 122, rule P0)

Owner (2026-11-29): option b of iteration 121 (put age-dependent growth into the cancer core, P0 first). Nothing is registered by this entry.
- **Mechanism:** in cell model C2, the net growth of an initiated clone is kappa x g while the person is younger than A0 = 50 on the model's clock, g after. kappa = 1 is C2 exactly (self-test).
- **Effect size from outside NHANES:** kappa = 0.140 / 0.069 = 2.029, the early-to-late growth ratio of unit U2b on blood clones (C-093, itself fragile and not human-checked). Carrying a ratio measured in blood to all cancers is an assumption; U0 already showed that the blood growth value does not carry over (C-068).
- **Worlds:** null = C2 with the E21 numbers; alternative = the same with kappa 2.029, r scaled to the null's expected deaths. 100 null and 60 alternative worlds, seed 5501, on the design of the pooled NHANES 1999-2014 sample (31,275 adults). **The outcome is not read.**
- **Statistic:** likelihood ratio, kappa free against kappa = 1, A0 fixed. Restart rule in the script header; no ratio may be negative.
- **Decision:** threshold T = max(95th percentile of the null ratios, mean null ratio x 3.84). REGISTRABLE only if type I error at T is at most 0.08, power at least 0.80 and no negative ratio. Otherwise NOT REGISTRABLE on this sample, recorded, no pre-registration written.
- **Run:** checkpointed per world (`results/checkpoints/agegrowth_preflight.jsonl`); resume with the same seeds is one run. Command: `OMP_NUM_THREADS=1 TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/agegrowth_preflight.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool > results/agegrowth_preflight_log.txt`, launched with `sim/run_resilient.sh`. A timing of one null and one alternative world (`--time`, seeds outside the run, nothing kept) comes first.
- Script `sim/agegrowth_preflight.py`, self-test PASS (`results/agegrowth_preflight_selftest.txt`), committed with this entry before the run.

## Unit validations, round 3 (U3, U4, U5, U6, U9): after the read (iteration 123)

Rules frozen in b02879b before retrieval (`results/unitval_round3_plan.md`); three retrieval agents, values in `results/unitval_r3_*.json`, facts in `results/unitval_r3_*_facts.md`; log `results/unitval_round3_log.txt`. Not blind, agent extraction, not human-checked.
- **U3 INCONCLUSIVE** (C-094): endometrium only; growth form and neutral accumulation both fit four bands.
- **U4 CONTRADICTED by the letter, weakly** (X-018): gain at Polycomb-target sites in adult somatic tissues in 8 independent groups; the contradiction is no change in gonads (abstract) and loss at bivalent enhancers in children. The rule is not relaxed after the fact.
- **U5 CONTRADICTED on strict monotonicity** (C-095): both naive subsets fall overall; naive CD4 percentages have more than one upward step on five-year bands. The rule was written with decade bands of counts in mind; it is applied as written.
- **U6 FAIL** (C-096): blood stem-cell number in the table about 1,350 times recent measurements (declared beforehand); colon consistent; no independent division rates.
- **U9 INCONCLUSIVE** (C-097): named tables not obtained; strict reading NOT ASSESSABLE.
- **Script defects found after the read, disclosed, verdicts unchanged:** in U9 series of one article with the same name overwrite each other and means and interleukin-6 series count as sources. U3 primary observable is drivers per gland, not a strict share.
- **Gate:** no layer-1 mechanism is TESTED-PASS; 6 TESTED-FAIL, 2 TESTED-INCONCLUSIVE, the rest UNTESTED (`layers/unit_validation/GATE.md`).
- **What would make these reads decisive:** per-donor oral-epithelium data with age (U3); counts of naive cells by decade in CMV-negative adults (U5); the NHANES high-sensitivity CRP files, public and not yet read here, with a rule frozen first (U9); the table's own reference list (U6).

## U2c, second held-out read of age-dependent clone growth: after the read (iteration 124)

Rule frozen in c1db83b. Verdict **NOT REPLICATED** (C-098): selected cohort MSK-IMPACT (patients; no population cohort qualified), mechanism at A0 50 misses 40-50 by -0.82, rival by -1.17; A0 40 and 60 in the log. Unit U2b lowered from PASS (fragile) to INCONCLUSIVE: one hold-out passed at the edge, one failed. Loader change after retrieval (bands without a lower age limit dropped) disclosed. Consequence for the age-growth preflight already running (iteration 122): its effect size (kappa 2.029) comes from C-093 and is now weaker support; the preflight answers only whether the sample could detect such an effect, and nothing is registered.

## U9b, C-reactive protein by age on NHANES 2005-2010: after the read (iteration 125)

Rule frozen in 2a51ab4. Verdict **CONTRADICTED** (C-099): men rise 2.1-fold, women do not; between-person spread exceeds the age effect. Unit U9 set to FAIL. Consequence for layer 1: a future inflammation term must not be a function of age alone; sex and body weight are needed (design note, no equation changed).

## Age-growth preflight: timing note during the run (iteration 122, no rule changed)

Timing worlds (seeds outside the run, not counted): null 20.9 min alone, alternative 71.8 min; under 7 processes the first null worlds take 54 to 61 min. Expected wall time about 27 hours, not 8. The run continues unchanged (checkpointed, detached). Owner on 2026-11-29: "enregistre sur le modèle du cancer": a pre-registration will be written only if the preflight prints REGISTRABLE, with the calibrated threshold, optimiser settings and restart rule; otherwise the decision is recorded as NOT REGISTRABLE and the design is changed first.

## Age-growth preflight: after the run (iteration 126)

Run finished 2026-11-30 11:51 (exit 0, 23.8 h wall, 100 null and 60 alternative worlds, seed 5501, rule unchanged since the pre-run amendment; log `results/agegrowth_preflight_log.txt`, checkpoint `results/checkpoints/agegrowth_preflight.jsonl`).
- Null: mean LR 0.957, 95th percentile 4.191, threshold T 4.191, above T 5 of 100 = 0.050 (Wilson 0.022-0.112), fitted kappa median 0.994.
- Alternative (kappa 2.029 before age 50): power 59 of 60 = 0.983 (Wilson 0.911-0.997); constant-g fit absorbs the effect with g median 0.2216; negative ratios 0.
- **Decision by the rule frozen before the run: REGISTRABLE on the pooled NHANES sample (threshold 4.19).** No pre-registration is written in this entry.
- External audit B3 (PR 11, not human-checked) found self-test gaps in the script (outcome-column leak into `design()`, seed/checkpoint key, `kappa` bounds not exercised; scalar-T NaN path not used in the run). The run is not invalidated per that audit; the gaps must be closed in the registered script (planted-fault self-test) before the one registered run.
- Next: prereg alone, then script + self-test + independent audit, pre-run amendment, one run (skill registered-test).

## Tissue-matched signature test (OrgaCell x CellGemma loops 3+): preflight rule, before the run (2026-12-07)

Written by a language model (Claude), not human-checked. Script `sim/orgacell_tissue_match_preflight.py`, engine `sim/orgacell_tissue_match.py`.
- **What is read:** only the signature bank v1 (observed K562 deltas, already reported). No spatial data. Tissue expression is simulated (two sections of 1,200 and 1,900 spots, 15 smooth spatial factors).
- **Worlds:** 5 per level of f (0, 0.01, 0.03, 0.10), seeds 1000·level + 0..4; f is the share of each target gene's variance that is linear in one real signature's score. No published value of f exists, so the preflight reports a minimal detectable f, not the power at a cited effect.
- **Test simulated:** exact permutation p from 199 gene-relabelled sets (one permutation per set), 10 rule-chosen targets, both directions (20 cells). Pass at p ≤ 0.05/3 (three primary matched pairs), also reported at 0.05.
- **Decision:** REGISTRABLE if the null level passes in at most 1 of 5 worlds and the f = 0.10 level passes in at least 4 of 5 (power bar 0.80). The smallest f with at least 4 of 5 passes is recorded as the minimal detectable share. Otherwise NOT REGISTRABLE and the design changes first.
- **Expected wall time:** one world is about 17 CPU-minutes (timed: 72 s on 7 cores for 99 sets); 20 worlds on 7 processes, about 50 to 90 minutes.
- **Command:** `OMP_NUM_THREADS=1 python3 -I -B sim/orgacell_tissue_match_preflight.py <bank.npz> results/orgacell_tissue_match_preflight_20261207.json`

## Tissue-matched preflight: first launch stopped for memory, no world finished (2026-12-07, launched about 18:25 UTC, stopped before 18:33 UTC)

Written by a language model (Claude), not human-checked.
- **What happened:** the launch that followed commit `d5dbccb` (made at 18:25 UTC) was stopped by the session's memory guard. An earlier wording of this entry gave 18:05 UTC for the launch; that was an error, corrected here from the commit time and the log file's time stamp. The log is empty: no world finished, no p-value was produced or seen.
- **Cause (the script's own):** the engine kept 200 full relabelled copies of the signature matrix per section (about 5 GB per world); 7 worlds in parallel exceeded the machine's 29 GB.
- **Change (memory only, no rule changed):** null sets are stored as gene indices; set j is `W[:, idx_j]`, with the same permutations as before (`default_rng(seed + j).permutation`). A new self-test line checks that projections and weights equal the explicit relabelled matrices (engine self-test 8/8). The preflight pool uses one fresh process per world.
- **Measured after the change:** one world of real size holds 948 MiB at peak before fitting (probe seed 987654, outside the registered seeds; no fit, no p-value). Seven in parallel: about 7 GB.
- **Decision rule, worlds, seeds, levels, thresholds:** unchanged from the entry above.
- **Relaunch:** not done by the writer; it waits for the owner's word, because the memory guard asks for it.
- **Later the same day (commit `0617e66`):** a reader of gzipped Visium folders (`read_visium`, spots under tissue with at least 100 counts) was added to the engine, with its own self-test line (9/9). No function used by the preflight changed. Sizes of the real sections were read (spots, genes, depth); no fit on a real section was run.

## Tissue-matched preflight: relaunch on the owner's word (2026-12-07, about 20:05 UTC)

Written by a language model (Claude), not human-checked.
- The owner answered « fait les 2 » (about 19:53 UTC) to the request to relaunch this preflight and to start the HepG2 GPU run.
- Worlds, seeds, levels, null sets, thresholds and the decision rule are unchanged from the first entry.
- Only change: 6 worker processes instead of 7, because the HepG2 GPU run started at 19:54 UTC and needs a core. The number of processes does not enter any result (every world has its own seed). The script takes it as an optional third argument.
- Memory at launch: 23.9 GB available; expected use about 6 GB. Expected wall time about 60 to 100 minutes.
- **Command:** `OMP_NUM_THREADS=1 python3 -I -B sim/orgacell_tissue_match_preflight.py <bank.npz> results/orgacell_tissue_match_preflight_20261207.json 6`

## Tissue-matched preflight: after the run (2026-12-07, 20:58 UTC)

Written by a language model (Claude), not human-checked. Run launched 20:03 UTC, exit 0, 20 worlds, 6 processes at low priority beside the HepG2 GPU run; log `results/orgacell_tissue_match_preflight_20261207_log.txt`, result `results/orgacell_tissue_match_preflight_20261207.json`. Peak memory 1,146 MiB per process. Rule unchanged since the first entry.

| share f of a target's variance along one signature | worlds passing at p ≤ 0.0167 | at p ≤ 0.05 | median p | median z |
|---|---|---|---|---|
| 0 (null) | 0 of 5 | 0 of 5 | 0.64 | −0.36 |
| 0.01 | 0 of 5 | 1 of 5 | 0.23 | +0.79 |
| 0.03 | 3 of 5 | 4 of 5 | 0.005 | +3.60 |
| 0.10 | 5 of 5 | 5 of 5 | 0.005 | +2.70 |

- **Decision by the rule fixed before the run: REGISTRABLE.** Null passes 0 of 5 (at most 1 allowed); f = 0.10 passes 5 of 5 (at least 4 required). **Minimal detectable share: 0.10** (0.03 reaches 3 of 5 only).
- In every world the rule selected the designated targets. In null worlds the real set still adds R² (mean gain +0.030 to +0.042): any 180 projections help, which is why the test compares with relabelled copies and not with zero.
- Limits: 5 worlds per level is coarse (5 of 5 has a 95 % lower bound near 0.57). The worlds use 180 signatures on 7,631 genes and two sections of 1,200 and 1,900 spots; the registered run uses 152 signatures on 6,449 genes and sections of 759 to 4,991 spots, with 60 cells in marrow. The planted programme is the most favourable alternative (exactly along one signature).
- Next: pre-registration alone, then one run.

## Loop 5 preflight (knockdown signatures against known gene modules): rule before the run (2026-12-07, about 22:25 UTC)

Written by a language model (Claude), not human-checked.

- **Why.** Loop 3 (`results/orgacell_tissue_match_20261207_facts.md`) read "generic": measured signature sets beat their gene-relabelled copies in spleen and liver, with no advantage for the matched cell line. The proposal's rule for that case is to compare with known gene modules. The new test adds the scores of the 50 MSigDB Hallmark gene sets (release 2023.2.Hs, CC BY 4.0, file sha256 `8ff1f036…`) to the baseline of every fit, for the real set and for its copies alike, and asks whether the real set still beats its copies.
- **Engine change.** `run_tissue` takes an optional `extra_baseline=(M, genes)`; `None` changes nothing (engine self-test 10/10, with a new line: the planted signature placed in the baseline removes the real set's lead, unrelated scores do not). The engine used by loop 3 (sha256 `aa0b593c…`) is kept in a frozen copy of commit `c375742` for the loop 4 call that was registered with it.
- **Script.** `sim/orgacell_modules_preflight.py` (self-test 6/6) and `sim/gene_modules.py` (4/4). Read: the measured K562 signatures of the 3-line file (152 × 6,449) and the Hallmark file. No spatial dataset is read; tissue is simulated as in the first preflight (two sections of 1,200 and 1,900 spots, 15 smooth factors, ten designated targets), with the 2,476 Hallmark genes outside the signature genes added to the world.
- **Worlds.** Four kinds, five worlds each, seeds 50000 + {0, 1000, 2000} + 0..4, 199 relabelled copies:
  - `null`: no programme; module scores in the baseline.
  - `signature`: 10 % of each target's variance along one real signature; module scores in the baseline.
  - `module`: 10 % of each target's variance along one Hallmark module score; module scores in the baseline.
  - `module_plain`: the same worlds as `module`, plain baseline. Descriptive only: it shows whether a module programme alone makes the real signature set beat its copies.
- **Decision rule, fixed now.** At p ≤ 0.05 / 3 = 0.0167: **REGISTRABLE** if `null` passes in at most 1 world of 5, `module` in at most 1 of 5, and `signature` in at least 4 of 5. Otherwise the module question is **not registered**; the plain replication on fresh sections stays covered by the first preflight (same test) and may be registered alone.
- **Sizes read (rule P0, no fit).** Fresh myelofibrosis spleen sections of GSE332563, never read before: MPN3 4,866 usable spots (median 1,972 genes per spot), MPN4 4,968 (636), MPN5 4,860 (1,554), MPN6 4,989 (1,130), MPN7 4,660 (1,402). 6,129 of the 6,449 signature genes and 4,182 of the 4,384 Hallmark genes are present in every one.
- **Section rule, fixed now.** The run uses the first three fresh sections, in GEO order, with a median of at least 1,000 genes per usable spot: **MPN3, MPN5, MPN6**. MPN4 is too thin (loop 3's marrow sections, 420 to 790 genes per spot, gave a baseline R² of 0.02). MPN7 and CTRL3 stay unread as a reserve.
- **Cost.** 3 processes at low priority: another session's computation holds 4 of the 8 cores and the HepG2 GPU run one. About 2 hours expected (the first preflight ran 20 worlds of the same size in 55 minutes with 6 processes); about 1.2 GB per process. The number of processes does not enter any result (every world has its own seed).
- **Command:** `OMP_NUM_THREADS=1 python3 -I -B sim/orgacell_modules_preflight.py <signatures_3lines_v1.npz> <h.all.v2023.2.Hs.symbols.gmt> results/orgacell_modules_preflight_20261207.json 3`

## Loop 5 preflight: after the run (2026-12-07, 23:52 UTC)

Written by a language model (Claude), not human-checked. Launched 22:24 UTC at commit `98aac50`, exit 0, 20 worlds, 3 processes at low priority, 88 minutes (about 14 minutes per world with module scores in the baseline, 10 without); about 0.9 GB per process. Log `results/orgacell_modules_preflight_20261207_log.txt`, result `results/orgacell_modules_preflight_20261207.json`. Rule unchanged since the entry above.

| kind of world | baseline | worlds passing at p ≤ 0.0167 | at p ≤ 0.05 | median p | median z |
|---|---|---|---|---|---|
| `null` (no programme) | with modules | 0 of 5 | 0 of 5 | 0.645 | −0.45 |
| `signature` (10 % along one real signature) | with modules | 5 of 5 | 5 of 5 | 0.005 | +6.83 |
| `module` (10 % along one Hallmark score) | with modules | 0 of 5 | 0 of 5 | 0.61 | −0.29 |
| `module_plain` (the same worlds) | plain | 0 of 5 | 0 of 5 | 0.655 | −0.37 |

- **Decision by the rule fixed before the run: REGISTRABLE.** `null` 0 of 5 (at most 1 allowed), `module` 0 of 5 (at most 1 allowed), `signature` 5 of 5 (at least 4 required).
- With module scores in the baseline, a programme along one signature stands out more clearly than in the first preflight (median z +6.8 against +2.7): the module scores take up shared variation that the copies otherwise fit.
- Descriptive, `module_plain`: in these simulated worlds a programme along one Hallmark score does **not** make the K562 signature set beat its copies. So Hallmark membership alone, in tissue without real gene-gene co-expression, would not produce loop 3's pattern. Real tissue has co-expression that the simulation lacks; this line does not settle the question the run asks.
- In every world the rule selected the designated targets.
- Limits: 5 worlds per kind (5 of 5 has a 95 % lower bound near 0.57; 0 of 5 an upper bound near 0.43). Two simulated sections of 1,200 and 1,900 spots against three real sections of about 4,900. The planted programmes are the most favourable cases (exactly along one signature, or exactly one module score).
- Next: pre-registration alone, then one run.

## Loop 6 preflight (one more look on the reserve spleen section): rule before the run (2026-12-08, about 03:25 UTC)

Written by a language model (Claude), not human-checked.

- **Why.** Loop 5 (`results/orgacell_modules_20261208_facts.md`) left two observations that one test each does not settle: the measured Jurkat set still beat its copies with the Hallmark modules in the baseline (p = 0.010, one of three gated tests), and CellGemma's predicted K562 signatures reached p = 0.035 with the plain baseline (one uncorrected secondary test; loop 3 had found nothing in four tissues). Loop 5's pre-registration did not name what follows a "mixed" reading, so this loop is the writer's proposal, not the consequence of a rule written before.
- **Design that would be registered.** Sections MPN3, MPN5, MPN6 (used in loop 5) and **MPN7, never read** (4,660 usable spots, median 1,402 genes per spot; sizes read under rule P0 on 2026-12-07). Every ordered pair that includes MPN7: 6 pairs, 60 cells. Every fit or score then involves the fresh section. Two primary lines, Bonferroni 0.05 / 2 = 0.025:
  - `jurkat_obs` with the 50 Hallmark scores in the baseline;
  - `k562_cellgemma` with the plain baseline.
- **Script.** `sim/orgacell_reserve_preflight.py` (self-test 4/4). Read: the two signature matrices and the Hallmark file. No spatial dataset. Worlds as in the loop 5 preflight (two sections of 1,200 and 1,900 spots, both directions, 20 cells): the smaller case of the 60-cell design.
- **Worlds.** Per line, 5 worlds without programme and 5 with 10 % of each target's variance along one signature of that line's matrix; seeds 60000 + 1000 × {0, 1, 2, 3} + 0..4; 199 relabelled copies.
- **Decision rule, fixed now, per line.** At p ≤ 0.025: **REGISTRABLE** if the null worlds pass at most 1 time in 5 and the signature worlds at least 4 times in 5. A line that is not registrable is run as a description only, said so in the pre-registration.
- **Cost.** 20 worlds, 3 processes at low priority (another session's computation still holds 4 cores, the HepG2 GPU run one); about 80 minutes; about 0.9 GB per process.
- **Change to committed code.** `sim/orgacell_modules_run.py` will take an optional list of section pairs per tissue (loop 5 used every ordered pair; its run is finished and its result does not change). The version that ran loop 5 is commit `eed40b2` (sha256 `05b2c766…`).
- **Command:** `OMP_NUM_THREADS=1 python3 -I -B sim/orgacell_reserve_preflight.py <signatures_3lines_v1.npz> <h.all.v2023.2.Hs.symbols.gmt> results/orgacell_reserve_preflight_20261208.json 3`

## Loop 6 preflight: after the run (2026-12-08, 04:29 UTC)

Written by a language model (Claude), not human-checked. Launched 03:23 UTC at commit `0cfdd39`, exit 0, 20 worlds, 3 processes at low priority, 66 minutes. Log `results/orgacell_reserve_preflight_20261208_log.txt`, result `results/orgacell_reserve_preflight_20261208.json`. Rule unchanged since the entry above.

| line | kind of world | worlds passing at p ≤ 0.025 | at p ≤ 0.05 | median p | median z |
|---|---|---|---|---|---|
| `jurkat_obs`, modules in the baseline | no programme | 0 of 5 | 0 of 5 | 0.615 | −0.33 |
| | 10 % along one Jurkat signature | 5 of 5 | 5 of 5 | 0.005 | +4.14 |
| `k562_cellgemma`, plain baseline | no programme | 0 of 5 | 1 of 5 | 0.88 | −1.10 |
| | 10 % along one predicted signature | 5 of 5 | 5 of 5 | 0.005 | +7.08 |

- **Decision by the rule fixed before the run: both lines REGISTRABLE.**
- One Jurkat world passes exactly at the threshold (p = 0.025). In every world the rule selected the designated targets.
- Limits: 5 worlds per kind; simulated worlds of 20 cells against 60 in the registered design; the planted programme is the most favourable case.
- Next: pre-registration alone, then one run.

## Autoresearch round 1 for the cell-to-tissue bridge: rule fixed before the first experiment (2026-12-08, 05:38 UTC)

Written by a language model (Claude), not human-checked. Asked by the owner on 2026-12-08: improvements built on five hypotheses, tested "in autoresearch mode" (one fixed measure, one fixed budget, one change at a time, keep or discard, every experiment logged), and three specialised bridges. **This round is exploratory. It is not a test and gives no result about tissue.** It tunes the instrument; the setting it keeps earns one registered test on sections never read.

- **Script.** `sim/orgacell_autoresearch.py` (self-test 12/12). Engine and null unchanged: `sim/orgacell_tissue_match.py`, gene-relabelled copies. Every change below commutes with relabelling genes (checked in the self-test), so the copies stay a fair null.
- **Sections read.** Only sections already used in loops 1 to 5: healthy marrow GSE269875 (hHBM1, hHBM2, hHBM3; 6 ordered pairs, 60 cells) and liver metastasis Zenodo 18306028 (A, B; 2 pairs, 20 cells). **Not read:** spleen (closed by the loop 6 pre-registration) and the healthy liver sections of loop 7 (A1, B1, C1 in use, D1 in reserve).
- **Measure, fixed.** Per (tissue, measured source): z of the real set against 99 gene-relabelled copies (seeds 20261208 + j, the same in every experiment), 10 targets per pair, plain baseline. Dev score = mean z over the 6 pairs (2 tissues × the measured K562, HepG2 and Jurkat sets). Reported with it: mean real gain and mean lead, in R².
- **The instrument is tuned on measured signatures only.** They are the ceiling a perfect model would reach. CellGemma's predicted K562 set enters no keep-or-discard decision. It is read twice, with the starting setting and with the final one, as a share of the ceiling (its lead over the measured K562 set's lead, same tissue, same setting).
- **Five hypotheses, one change each, values fixed now.**

| | hypothesis | change | second value if kept |
|---|---|---|---|
| H1 | 152 scores are too many; the information sits in a few axes | top 10 axes of the signature matrix (SVD) | 30 |
| H2 | spot-level scores are noisy; neighbours help | spatially smoothed scores added (OrgaCell operator, target gene removed first) | smoothed scores only |
| H3 | the effect common to all knockdowns hides the specific part | mean signature removed | none |
| H4 | weak knockdowns add noise | the 30 knockdowns with the largest effect (row norm) | 60 |
| H5 | signatures of a cell line speak about its own cell type | the half of the spots with the highest score for the matched cell type's markers (marrow: `HAY_BONE_MARROW_ERYTHROBLAST`; liver: `AIZARANI_LIVER_C11_HEPATOCYTES_1`; MSigDB C8 v2023.2, sha256 `3fb5ee65…`, sets chosen by name before any fit) | the top third |

- **Keep rule, fixed now.** A change is kept if the dev score rises by at least 1.0 over the starting setting and the mean real gain does not fall by more than 0.0005 of R². Each kept hypothesis gets its second value; the better of the two stands. If two or more hypotheses are kept, their combination is run once; it is the final setting if its score is within 0.5 of the best single change, otherwise that single change is. Nothing kept: the starting setting stays. At most 11 experiments. The script applies the rule by itself; no experiment is added or dropped by hand.
- **Cost.** About 5 to 10 minutes per experiment with 6 processes at low priority (estimate, not timed); launched when the loop 7 part A run has ended.
- **What this round cannot show.** Tuning on two tissues can fit their noise: a higher dev score is a reason to test, not a finding. H5 changes the spots, so its score is compared with the others with that caveat.
- **After the round.** Ledger and result are committed whatever they show. The final setting is frozen in the three specialised bridges (liver with HepG2, blood with K562, T cell with Jurkat) and goes to one registered test on fresh sections, with the unchanged engine beside it.
- **Command:** `nice -n 19 env OMP_NUM_THREADS=1 python3 -I -B sim/orgacell_autoresearch.py --run <out dir> 6`

## OrgaGemma v3 preflight: rule fixed before the run (2026-12-08, 06:12 UTC)

Written by a language model (Claude), not human-checked. Asked by the owner on 2026-12-08: improvements after the narrow failure of v2, and loops for v3 and v4 with a realistic, even modest, goal.

- **v3, fixed before any new source is read** (`sim/orgagemma_v3.py`, self-test 8/8; rows frozen in `results/orgagemma_v3_metastatic_rows.psv`): (1) a row counts patients with a recorded distant metastasis at a site (MSK-MET `DMETS_DX_*` columns), not biopsy sites; (2) a primary is an anatomical site with its ICD-10 code (oesophagus without stomach, colon without rectum, liver with intrahepatic bile ducts); (3) every primary with at least 100 metastatic patients gets a row: 18 rows. Source: MSK-MET, cBioPortal `msk_met_2021`, ODbL, `data_clinical_sample.txt` sha256 `ff04df09…`. No weight set by hand.
- **Fresh source chosen:** Hara et al., Oncology 2025;103:655-666, doi 10.1159/000542684, PMC12324694, CC BY-NC 4.0: Japanese nationwide autopsy registry 1993-2021, 332,195 autopsies, 76 primaries by ICD-10, 48 organs, no lymph nodes; a metastatic organ is "an invasion or distant metastasis". Never used in this repository. **Not downloaded.** A screening agent reported its layout, row labels and numbers of autopsies, and printed no site value; it says it saw some frequencies while screening.
- **Modest goal of v3:** on this source, be closer than the no-model profile, with the 95 % interval of the mean gain above 0. Same form as the v2 test, which missed by 0.008.
- **Script.** `sim/orgagemma_v3_preflight.py` (self-test 9/9). Read: the frozen v3 and v2 rows and the published v2 result against Riihimäki 2018. Simulated test: per primary, gain = TV(mean of the other tested primaries' source rows, source row) − TV(v3 row, source row) over liver, lung, bone, peritoneum and brain without the primary's own organ; PASS if the percentile-bootstrap 95 % interval of the mean gain is above 0.
- **Effect size from outside the new source.** The disagreement between a model row and a source row is set to what the v2 test saw (mean total-variation distance between v2 rows and Riihimäki rows, 5 primaries), by calibration of a log-normal disagreement per site. The spread of zero-mean gains is the spread of the five v2 gains (mean +0.112, sd 0.154).
- **Worlds.** 2,000 per kind, seed 20261208, 2,000 bootstrap draws per world (the registered test will use 10,000), 500 records per simulated source row. Designs: 15 primaries (rows known to exist in the source) and 17 (with mesothelioma and testis, not checked). Nulls: zero-mean normal gains; the five v2 gains centred and resampled; one common source row for all primaries; source rows swapped between primaries. Alternatives: source rows agree with the model up to the calibrated disagreement; 1.5 and 2 times that disagreement; three primaries answering to another primary's row.
- **Decision rule, fixed now.** **REGISTRABLE** if, with 15 primaries, every null passes at most 5 % of the time and the alternative at the calibrated disagreement passes at least 80 % of the time. Otherwise the test is run as a description only, said so in the pre-registration.
- **Limits known now.** The source counts direct invasion with metastasis, at autopsy, in Japan (oesophageal cancer there is mostly squamous; MSK-MET's is adenocarcinoma). The simulated disagreement is random; a systematic one (for example every bone count too low) is only partly covered by the "three broken primaries" world.
- **Cost.** One process, a few minutes.
- **Command:** `python3 -I -B sim/orgagemma_v3_preflight.py --run results/orgagemma_v3_preflight_20261208.json`

## OrgaGemma v3 preflight: after the run (2026-12-08, 06:15 UTC)

Written by a language model (Claude), not human-checked. Launched 06:12 UTC at commit `2fbb141`, exit 0, one process, about 3 minutes. Log `results/orgagemma_v3_preflight_20261208_log.txt`, result `results/orgagemma_v3_preflight_20261208.json`. Reference taken from the v2 test: mean distance between a v2 row and its Riihimäki row 0.168; calibrated disagreement sigma 0.51.

| world (2,000 each) | 15 primaries: pass rate | mean gain | 17 primaries: pass rate |
|---|---|---|---|
| null, zero-mean normal gains | 0.042 | −0.001 | 0.039 |
| null, the five v2 gains centred and resampled | 0.034 | 0.000 | 0.032 |
| null, one common source row | 0.000 | −0.094 | 0.000 |
| null, source rows swapped between primaries | 0.000 | −0.064 | 0.001 |
| source agrees up to the calibrated disagreement | 0.989 | +0.118 | 0.991 |
| 1.5 times the disagreement | 0.840 | +0.092 | 0.858 |
| 2 times the disagreement | 0.627 | +0.075 | 0.675 |
| three primaries answer to another primary's row | 0.568 | +0.079 | 0.669 |

- **Decision by the rule fixed before the run: REGISTRABLE** (every null at most 0.042; power 0.989 with 15 primaries).
- The simulated mean gain at the calibrated disagreement (+0.118) is close to what v2 showed against Riihimäki (+0.112): the calibration is coherent.
- Limits: power falls to 0.63 if the new source disagrees twice as much as the Swedish registry did, and to 0.57 if three of fifteen primaries do not answer to the same disease (the oesophagus is a candidate: squamous in Japan, adenocarcinoma at MSK). The disagreement is simulated as random, not systematic.
- Next: pre-registration alone, then download, then one run.

## OrgaGemma after the v3 failure: one exploratory look at a calibration step, stated before it is run (2026-12-08, 06:19 UTC)

Written by a language model (Claude), not human-checked. The registered v3 test failed (`results/orgagemma_v3_sites_20261208_facts.md`); by its pre-registration v3 is not retouched on that source and v4 does not open. The owner asked for improvement loops with modest goals, so the next version is prepared, on sources already used only.

- **Idea.** The model brings what is specific to a primary; the level of each site in a source is learnt on the other primaries of that source (leave one primary out), exactly as the no-model profile is. `sim/orgagemma_v3_calibrated.py` (self-test 6/6).
- **What is read.** Hara 2025 through the result file of the registered test, and Riihimäki 2018 through the v2 result file. Both are used sources. **This is exploration, not a test, and it cannot rescue v3.**
- **Stated before the run.** If the calibrated gain has its 95 % interval above 0 on both used sources, a calibrated version ("v3.1") is proposed for one registered test on a third, fresh source. If not, the calibration idea is dropped and said so. Either way the numbers are committed.
- **Command:** `python3 -I -B sim/orgagemma_v3_calibrated.py --explore results/orgagemma_v3_calibrated_explore_20261208.json`

## OrgaGemma calibration step: after the exploratory look (2026-12-08, 06:20 UTC)

Written by a language model (Claude), not human-checked. Run at commit `baa65ef`. Result `results/orgagemma_v3_calibrated_explore_20261208.json`, log beside it. **Exploration on two used sources, not a test.**

| source (already used) | primaries | v3 plain: mean gain, 95 % interval, positive | v3 calibrated | calibrated minus plain |
|---|---|---|---|---|
| Hara 2025, autopsy | 16 | +0.003, [−0.034, +0.040], 9/16 | +0.058, [+0.015, +0.096], 13/16 | +0.055, [+0.025, +0.083] |
| Riihimäki 2018, registry | 12 | +0.175, [+0.114, +0.242], 11/12 | +0.182, [+0.129, +0.235], 12/12 | +0.007, [−0.049, +0.057] |

- Mean site factors learnt: autopsy source lung 1.54, liver 1.23, bone 0.80, peritoneum 0.82, brain 0.43; Swedish registry peritoneum 0.39, the others between 0.81 and 1.19.
- **By what was stated before the run:** the calibrated gain has its interval above 0 on both used sources, so a calibrated version ("v3.1") is proposed for one registered test on a third, fresh source. Nothing here changes the registered v3 verdict (FAIL).
- On the Swedish registry the v3 rows alone would have been above 0 with 12 primaries. That source was used for the v2 test: this is a description, not a pass.
- Limits: the calibration was thought of after seeing the failed test's profiles; both sources had been seen. Only a fresh source can test it.

## OrgaGemma v3.1 preflight: rule fixed before the run (2026-12-08, 06:51 UTC)

Written by a language model (Claude), not human-checked. Rule P0 (`protocol/POWER-PREFLIGHT.md`).

- **What v3.1 is.** The frozen v3 rows, plus one calibration step per source: the level of each site is learnt on the other primaries of the source (leave one primary out), as the no-model profile is. Proposed after the exploratory look of 06:20 UTC on two used sources.
- **Test under study.** `sim/orgagemma_v31_sites.py` (self-test 10/10) against US SEER data at diagnosis (Hudock et al., Commun Med 2023;3:76, CC BY 4.0, Supplementary Data 3): 13 primaries expected, four sites (liver, lung, bone, brain), own organ dropped. The file is not downloaded. A screening agent reported its layout and its list of primaries, and no site value.
- **Verdict form, stricter than for v3.** PASS only if two 95 % percentile-bootstrap intervals of the mean gain are above 0: (1) calibrated v3 row against the no-model profile (mean of the other primaries' source rows, as before); (2) calibrated v3 row against the same calibration applied to a row common to all primaries. The second condition is there so that the calibration alone cannot pass.
- **Read by the preflight.** The frozen v3 rows and the two used sources cut to the four sites (residual distance after calibration, spread of the site levels). Nothing of the new source.
- **Simulation.** `sim/orgagemma_v31_preflight.py` (self-test 9/9). 2,000 worlds per kind, 2,000 bootstrap draws, seed 20261208, 500 records per simulated source row. Nulls: zero-centred gains (normal, and resampled from a used source), a source with one common row, source rows swapped between primaries, a model with one common row. Alternatives: the source follows the model with its own site levels and a disagreement set to the less favourable of the two used sources; the same with 1.5 and 2 times that disagreement; three primaries answering to another primary's row.
- **Decision rule.** REGISTRABLE if, with 13 primaries, every null passes in at most 5 % of worlds and the alternative passes in at least 80 %. The smallest number of primaries that gives a verdict is 10 if the 10-primary design meets the same two bars, otherwise 13. If not registrable, the test is not run as a confirmatory test and that is said.
- **Cost.** 0.005 s per world timed under the load of the moment; about 5 minutes expected.
- **Command:** `python3 -I -B sim/orgagemma_v31_preflight.py --run results/orgagemma_v31_preflight_20261208.json`

## OrgaGemma v3.1 preflight: after the run (2026-12-08, 06:53 UTC)

Written by a language model (Claude), not human-checked. Run at commit `ab8b81a`, 06:51:40 to 06:53:14 UTC. Result `results/orgagemma_v31_preflight_20261208.json`, log beside it. Simulation only; no value of the new source read.

| share of 2,000 worlds in which the test passes | 13 primaries | 10 primaries |
|---|---|---|
| null: zero-centred gains, normal | 0.036 | 0.040 |
| null: zero-centred gains, resampled from a used source | 0.038 | 0.034 |
| null: the source has one common row | 0.000 | 0.000 |
| null: source rows swapped between primaries | 0.000 | 0.000 |
| null: the model has one common row | 0.000 | 0.001 |
| alternative: the source follows the model, own site levels, disagreement as on the used sources | **0.907** | **0.803** |
| 1.5 times that disagreement | 0.646 | 0.545 |
| twice that disagreement | 0.439 | 0.359 |
| three primaries answering to another primary's row | 0.344 | 0.184 |

- **Decision by the rule fixed before the run: REGISTRABLE.** With 13 primaries the nulls pass in at most 3.8 % of worlds and the alternative in 90.7 %. The 10-primary design meets both bars too (4.0 %, 80.3 %), so 10 is the smallest number of primaries that gives a verdict.
- Inputs taken from the two used sources cut to four sites: residual distance after calibration 0.095 (autopsy registry, 12 primaries) and 0.115 (Swedish registry, 12 primaries), the larger used; spread of the site levels 0.64 and 0.16 (sd of the mean log factors), the larger used; fitted disagreement 0.37.
- **What the 0.907 does not say.** The simulated alternative has a mean gain of about +0.10. On four sites the two used sources gave +0.035 (autopsy registry, interval [+0.001, +0.071], 8 of 12) and +0.16 (Swedish registry, [+0.103, +0.219], 11 of 12); neither figure is a test. A source that behaves like the autopsy registry would pass well under 90 % of the time: the rows "1.5 times", "twice" and "three primaries" (0.34 to 0.65) are the honest range for that case.
- The 0.001 in "the model has one common row" comes from rounding noise around an exact 0 (values near 1e-17).
- The heading of the rule above first said 06:53 UTC; its commit time is 06:51:34 UTC and the heading was corrected. No rule changed.

## OrgaGemma v4 preflight: rule fixed before the run (2026-12-08, 07:02 UTC)

Written by a language model (Claude), not human-checked. Rule P0 (`protocol/POWER-PREFLIGHT.md`). The v4 loop was opened by the registered pass of v3.1 (`results/orgagemma_v31_seer_20261208_facts.md`).

- **What v4 is.** One more piece of information per patient: the tumour subtype (column `SUBTYPE` of MSK-MET; 41 primary-subtype pairs over the 18 v3 primaries, 13 primaries with at least two subtypes). Chosen from the column names and the sizes only. The columns that describe the sequenced sample or count metastases (`SAMPLE_TYPE`, `METASTATIC_SITE`, `MET_COUNT`, `MET_SITE_COUNT`) are not used: they would leak the outcome.
- **Test under study.** `sim/orgagemma_v4.py` (self-test 9/9). Metastatic patients of the 18 v3 primaries (15,330). Split fixed by a hash of the patient identifier: 4,675 test patients, never fitted. For each of the six sites, AUROC over the test patients of v4 (subtype share pulled towards the primary's share with 20 pseudo-patients, fitted on the training patients) minus AUROC of "primary alone" (the primary's share in the training patients); own organ left out; mean over the six sites.
- **Verdict form.** PASS if the mean gain is at least +0.01 (the goal written in the v3 and v3.1 pre-registrations) and its 95 % percentile-bootstrap interval over test patients is above 0.
- **Read by the preflight.** Exposures only: primary, subtype and side of the split of each patient. No metastatic site of a patient is read; the site shares per primary come from the frozen v3 rows.
- **Simulation.** `sim/orgagemma_v4_preflight.py` (self-test 5/5). The real patients keep their primary, subtype and split; their sites are drawn. Log-odds of a site = the primary's, plus a shift per subtype and site with standard deviation tau for primaries with several subtypes. tau = 0 (null): 1,000 worlds; tau = 0.15, 0.25, 0.35, 0.5: 400 worlds each; 400 bootstrap draws per world; seed 20261208.
- **Effect size: an assumption, said as such.** P0 asks for a published estimate. None was extracted: one attempt to read a table of a registry paper failed, and the abstract found (according to PubMed, Riihimäki et al., Lung Cancer 2014, doi:10.1016/j.lungcan.2014.07.020: liver in 35 % and nervous system in 47 % of metastatic small-cell patients, bone in 39 % for adenocarcinoma) gives no pair to compare. The bar is therefore set on an assumed tau = 0.35 (a typical subtype has odds about 1.4 times above or below its primary's), and the whole curve is printed so that a reader can judge.
- **Decision rule.** REGISTRABLE if the null passes in at most 5 % of worlds and tau = 0.35 passes in at least 80 %. If not registrable, the test is not run as a confirmatory test and that is said.
- **Cost.** 0.22 s per world timed under the load of the moment; about 10 minutes expected.
- **Command:** `python3 -I -B sim/orgagemma_v4_preflight.py --run <data_clinical_sample.txt> results/orgagemma_v4_preflight_20261208.json`

## OrgaGemma v4 preflight: after the run (2026-12-08, 07:13 UTC)

Written by a language model (Claude), not human-checked. Run at commit `fffae1b`, 07:02:24 to 07:12:22 UTC. Result `results/orgagemma_v4_preflight_20261208.json`, log beside it. Simulation only: 15,330 patients, 4,675 in the test set, 41 primary-subtype pairs, 13 primaries with several subtypes, no patient meeting two primary rules. No metastatic site of a patient read.

| subtype effect (tau) | worlds | test passes | mean AUROC gain (all primaries together) | gain at least +0.01 | interval above 0 |
|---|---|---|---|---|---|
| 0 (null) | 1,000 | 0.000 | −0.0006 | 0.000 | 0.001 |
| 0.15 | 400 | 0.000 | +0.0006 | 0.000 | 0.21 |
| 0.25 | 400 | 0.000 | +0.0022 | 0.000 | 0.82 |
| 0.35 (the bar) | 400 | 0.000 | +0.0044 | 0.000 | 0.995 |
| 0.5 | 400 | 0.155 | +0.0082 | 0.155 | 1.000 |

- **Decision by the rule fixed before the run: NOT REGISTRABLE.** The test is not run in this form.
- **Why.** With all primaries together, most of the AUROC comes from the primary itself (prostate against pancreas). A subtype effect of the assumed size moves the pooled AUROC by +0.004, never by +0.01. A gain would be detected (interval above 0 in 99.5 % of worlds) but the goal of +0.01 is out of reach by construction. The goal was written in the v3 and v3.1 pre-registrations before any design work; it is not changed here.
- **One second design, and no third.** The question "does the subtype tell which patient" is asked inside a primary, where the primary alone says nothing (AUROC 0.5 exactly). A second form of the test measures AUROC over pairs of patients of the same primary, with the same goal of +0.01 over "primary alone", and gets its own preflight with its rule fixed before the run. The pooled gain against the earlier goal stays in the report, as "reached" or "not reached". If the second design is not registrable either, v4 is not run and the choice goes to the owner.
- The heading of the rule above first said 07:03 UTC; its commit time is 07:02:17 UTC and the heading was corrected. No rule changed.

## OrgaGemma v4, second design (within the primary): preflight rule fixed before the run (2026-12-08, 07:15 UTC)

Written by a language model (Claude), not human-checked. Rule P0. The first design was not registrable (entry above). This is the one second design announced there; there will be no third.

- **Test under study.** `sim/orgagemma_v4.py` (self-test 11/11; the pooled measure and its random draws are unchanged). Same patients, same split, same model (subtype share pulled towards the primary's share, 20 pseudo-patients, fitted on the training patients). **New measure:** for each of the six sites, AUROC of v4 over pairs of test patients of the same primary (one with the site, one without; ties count half; own organ left out). "Primary alone" gives exactly 0.5 there. Primaries with a single subtype stay in the count with 0.5 for each of their pairs. Gain = mean over the six sites of (that AUROC minus 0.5).
- **Verdict form.** PASS if the gain is at least +0.01 and its 95 % percentile-bootstrap interval over test patients is above 0.
- **The earlier goal is kept, not changed.** The pooled gain (all primaries together) is reported against +0.01 as "reached" or "not reached". The first preflight says "not reached" is the expected outcome even if the subtype matters.
- **Read by the preflight.** Exposures only, as in the first preflight. No metastatic site of a patient.
- **Simulation.** `sim/orgagemma_v4_within_preflight.py` (self-test 3/3). Same worlds as the first preflight, with a seed of its own (20261209): tau = 0, 1,000 worlds; tau = 0.15, 0.25, 0.35, 0.5, 400 worlds each; 400 bootstrap draws per world.
- **Decision rule, the same bars.** REGISTRABLE if the null passes in at most 5 % of worlds and tau = 0.35 passes in at least 80 %. The effect size is an assumption, as said above. If not registrable, v4 is not run and the choice goes to the owner.
- **Cost.** About 10 to 12 minutes expected (0.22 s per world for the first design, a little more here).
- **Command:** `python3 -I -B sim/orgagemma_v4_within_preflight.py --run <data_clinical_sample.txt> results/orgagemma_v4_within_preflight_20261208.json`
- The heading of the entry above ("after the run") first said 07:12 UTC, the end of the run; its commit time is 07:13:50 UTC and the heading was corrected. No rule changed.

## OrgaGemma v4, second design: preflight after the run (2026-12-08, 07:25 UTC)

Written by a language model (Claude), not human-checked. Run at commit `2a3e59e`, 07:15:22 to 07:24:05 UTC. Result `results/orgagemma_v4_within_preflight_20261208.json`, log beside it. Simulation only; no metastatic site of a patient read.

| subtype effect (tau) | worlds | test passes | mean gain within the primary | interval above 0 | pooled gain, for comparison |
|---|---|---|---|---|---|
| 0 (null) | 1,000 | 0.000 | −0.0001 | 0.023 | −0.0006 |
| 0.15 | 400 | 0.380 | +0.0087 | 0.735 | +0.0006 |
| 0.25 | 400 | 0.968 | +0.0179 | 0.995 | +0.0024 |
| 0.35 (the bar) | 400 | 1.000 | +0.0261 | 1.000 | +0.0042 |
| 0.5 | 400 | 1.000 | +0.0390 | 1.000 | +0.0080 |

- **Decision by the rule fixed before the run: REGISTRABLE.** The null never passes; the assumed effect passes in every world; half of it (tau 0.15 to 0.25) passes in 38 % to 97 %.
- What the test can and cannot say: a pass says that, inside a primary, the subtype ranks patients for a site at least 0.01 of AUROC better than chance on patients never fitted. It does not say the pooled goal of +0.01 is reached; the simulation says it will not be.
- The effect size is an assumption (see the first rule). A weak real effect (tau near 0.15) would fail most of the time.
- The heading of the rule above first said 07:16 UTC; its commit time is 07:15:14 UTC and the heading was corrected. No rule changed.

## Loop 8 (specialised bridges on fresh sections): preflight statement before the pre-registration (2026-12-08, 07:33 UTC)

Written by a language model (Claude), not human-checked. Rule P0.

- **Test.** `sim/orgacell_bridges_run.py` (self-test 7/7) through `sim/orgacell_bridges.py` (self-test 9/9), setting frozen after autoresearch round 1 (the starting setting). Two bridges, each on a tissue never read: T cell (Jurkat signatures on healthy thymus, GSE207205, 8 sections) and liver (HepG2 signatures on liver cancer of other patients, GSE238264). Per bridge: the matched measured set against 199 gene-relabelled copies, plain baseline, on a ring of section pairs; threshold 0.05 / 2 = 0.025.
- **Read so far, under P0.** Sizes only: spots and genes per section (thymus 1,623 to 2,594 usable spots, 2,008 to 5,162 genes per spot; liver cancer 1,293 to 3,000 spots, 318 to 4,511 genes per spot). No score, no fit.
- **Quality rule fixed from the sizes.** A section is used if its median number of genes per usable spot is at least 500. This leaves out one liver cancer section (HCC2R, 318). Expected design: 8 pairs and 80 cells for the thymus, 6 pairs and 60 cells for the liver.
- **No new simulation, and why.** The statistic, the code path and the threshold are those of the loop 6 preflight (entry of 2026-12-08, 04:29 UTC): for a set read with the plain baseline at p ≤ 0.025, 0 of 5 worlds without programme passed and 5 of 5 worlds with 10 % of each target's variance along one signature passed, with 20 cells. The bridges module was checked equal to the engine in its self-test. The present designs have 60 and 80 cells. A new run of 20 worlds would cost about an hour and answer the same question. This is a departure from "one preflight per test", said here.
- **Decision: REGISTRABLE on that basis.** Limits carried over: 5 worlds per kind; the planted programme is the most favourable case; nothing is known about power for a weak programme.

## HepG2 GPU run interrupted by Spot reboots, resumed from its checkpoints; Jurkat run set up (2026-12-08, 14:55 UTC)
Written by a language model (Claude). No rule of either pre-registration is changed. No HepG2 or Jurkat score has been read.
- The VM was preempted twice (boots at 12:30 and 12:42 UTC). The HepG2 run stopped at 393 of 456 rows (131 complete
  knockdowns). The automatic resume of 12:33 was cut by the second reboot. At the second boot the HiveMind services
  came back and held the GPU; the resume line was disabled so that no analysis could start by accident.
- The owner chose, at 14:20 UTC: « stop hievemind et continue le travail sur GPU en reprenant le dernier chekcping ».
  HiveMind's GPU services were stopped (its monitor first, as it restarts the others). The HepG2 run was relaunched
  at 14:53 UTC; rows already on disk are skipped by their fingerprints. Rows decoded before and after the reboots
  use the same frozen code, model, seeds and prompts.
- Owner, then: « store les informations entre temps pour eviter les problems de boot et premption ». One after-boot
  script (`cellgemma_runs/gpu_resume_after_boot.sh` on the data disk) stops the HiveMind services, waits for an
  empty GPU and relaunches the HepG2 run, then the Jurkat nights loop.
- Jurkat (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`, `8ecaa06`; code `1c60281`): frozen copy and a night
  launcher in `cellgemma_runs/jurkat_1c60281/`. The launcher never analyses; it refuses rather than stopping any
  service. Nights: 2026-12-08 and 2026-12-09, 21:00 to 03:50 UTC. One analysis, by hand, after night 2.

## Jurkat run: night 1 starts when the HepG2 run frees the GPU, with the best time estimates (2026-12-08, 17:12 UTC)
Written by a language model (Claude) before any Jurkat output. The verdict rule, the inputs and the single analysis
after the last night are unchanged. Owner, 2026-12-08: « Continue le travail sur gpu », then « Adapt avec les
meilleures estimations ».
- Measured on the HepG2 run: 154 s per row overall (429 rows), 161 s over the last 20 (other projects' processor
  jobs run beside it), about 115 s on a quiet machine; the model loads in about 6 minutes.
- With the windows of the pre-registration (21:00 to 03:50 UTC, two nights, about 13.5 hours) that gives about
  300 rows (100 knockdowns) at 161 s, short of the 456 planned.
- Change: night 1 opens as soon as the HepG2 run frees the GPU (not before 18:00 UTC; the launcher retries every
  5 minutes while the card or the lease is held) and no row starts after 2026-12-09 05:30 UTC; the process is
  stopped at 05:50 UTC. That stays inside the owner's two-day GPU grant, which ends near 05:56 UTC (the HepG2 run
  had the same limits). Night 2 is unchanged: 2026-12-09 21:00 to 2026-12-10 03:50 UTC.
- Expected at 161 s per row: about 245 rows on night 1 and 150 on night 2, about 395 rows (131 knockdowns); all 456
  if the machine is quiet. Knockdowns left incomplete are not scored, as before.

## Jurkat run: owner extends the GPU time by three days; a third night is added (2026-12-08, 17:58 UTC)
Written by a language model (Claude) before any Jurkat output. The verdict rule, the inputs and the single analysis
after the last night are unchanged; only the windows grow. Owner, 2026-12-08: « Donnes toi plus de temps 3 jours »
(GPU time to about 2026-12-11 18:00 UTC; it replaces the two-day grant that ended near 2026-12-09 05:56 UTC).
- Night 3 added to `cellgemma_runs/jurkat_1c60281/NIGHTS`: 2026-12-10 21:00 to 2026-12-11 03:50 UTC (no new row after
  03:50, process stopped at 03:58). Nights 1 and 2 as in the amendment of 17:12 UTC. The previous file is kept as
  `NIGHTS.before_3day_grant`. Night 3 does nothing if every row is already complete.
- Expected rows at 161 s per row: about 395 after nights 1 and 2, up to the planned 456 after night 3.
- GPU order, owner 2026-12-08: HepG2, then Jurkat, then the OrgaCell analyses that wait for them, then the blend test
  (`protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`, draft). No two runs share the GPU.

---

## Registration 2026-12-09 — enhancer methylation versus random CpGs (GEO EPIC, D219)

**Decision (owner, 2026-12-09):** the pre-registration drafted in package `D219` becomes protocol `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md`.
**Rule:** frozen specification (cohorts `GSE183647`, `GSE190931`; no pooling; `p_emp <= 0.01`, `B = 1,000`; Bonferroni `0.02`; L2 logistic, `C = 1.0`). No outcome read before this registration. The run is a separate step; it needs the owner's word on the window and uses no GPU.
**Command:** none yet; the run script will be added in `sim/` with a `--selftest` and committed before the run.

## CellGemma blend as a prior: registration rule (2026-12-08, before any prediction)

Rule frozen by `protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`: w = 0.1, 150 fresh K562 knockdowns (population excludes the 150 of `obs_60cedad` and the 180 of the confirmatory bank), reference mean = the 180 confirmatory knockdowns, verdict = mean gain in Pearson r >= +0.0035 with the lower end of the 95% bootstrap interval above 0 (10,000 draws, seed 0). Preflight: REGISTRABLE with reservations (power 0.81 at +0.0036, false pass 0.026; planning gain +0.0073 measured on 40 knockdowns already used up). Run only after the HepG2 run has ended and the owner has confirmed the window and the memory floor in words. Not run.

GPU order fixed by the owner on 2026-12-08: HepG2, then Jurkat (#254), then the OrgaCell analyses that wait for them, then the blend test. No two runs share the GPU.

Owner choices 2026-12-09 for the blend run: window = chain after Jurkat and the OrgaCell analyses, day and night, inside the grant; memory floor 1,000 MiB; the prereg is merged before the run. Not run.

Owner word 2026-12-09 06:40 UTC for the blend run: « garde HiveMind arrêté après 03:50 UTC et pendant 4 jours ». HiveMind stays stopped until 2026-12-13 about 06:40 UTC. This replaces the end of the window written in `protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md` ("inside the grant, about 2026-12-11 18:00 UTC"): the blend may run day and night until then, after Jurkat and the OrgaCell analyses. The 03:50 UTC stop does not apply to it. Floor 1,000 MiB unchanged. Not run.

Owner word 2026-12-09 08:05 UTC for the Jurkat run (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`): « Oui avance jurkat maintenant ». The GPU was free (driver repaired by a VM reset at 07:23 UTC), so a day window 2026-12-09 08:10 to 20:30 UTC (last row start 20:30, kill 20:40) was added to `NIGHTS` before night 2; nights 2 and 3 stay as backup. Rules, inputs, verdict and the single analysis are unchanged. HiveMind stays stopped (owner word of 2026-12-09 06:40 UTC). 310 rows were on disk before this window.

## Jurkat run: all 456 rows are on disk; the owner orders the single analysis now (2026-12-09)
Written by a language model (Claude) before the Jurkat analysis was run. Nothing of the model's Jurkat scores had been read: only the row count and the launcher log.
- State: the day window of 2026-12-09 (08:10 to 20:30 UTC) decoded every row; the VM log says `run exit 0` at 12:57 UTC with `456` rows on disk (`152` knockdowns x `3` decodes). Nights 2 and 3 would have nothing to decode (the amendment of 2026-12-08 17:58 UTC: "Night 3 does nothing if every row is already complete").
- Owner word, 2026-12-09: « lance l'analyse Jurkat maintenant ». The registered text said "one analysis, after the second night"; the owner moves it to now because the rows are complete. Verdict rule, inputs, bootstrap (10,000 draws, seed 0), threshold (95 % CI of model minus mean shift above 0) and the order of reported quantities are unchanged (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`, branch of `#254`).
- Command, on the VM, from the frozen copy: `cd .../jurkat_1c60281/frozen && python3 -I -B sim/t4_cellgemma_jurkat.py --analyse --out-dir ../out`. It runs once; its output is reported whatever the verdict.
- Nights 2 and 3 remain in `NIGHTS`; they find no row to decode. Not cancelled by me.

## Methylation protocol: status after the run, and correction of the matched-null-share flag (2026-12-09)
Written by a language model (Claude) after `D226` was merged, at the owner's request (« Résout le protocole de méthylation et le drapeau "part du nul < 50 %" »). It changes no verdict, threshold, test or frozen specification.
- **Status.** `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md` said "Registered, not run". `D226` (PR #325) ran it on 2026-12-09: meningioma FAIL (`p_emp = 0.942`, enhancer AUROC `0.7662` below the matched-random mean `0.7797`); paediatric AML meets the sole primary criterion (`p_emp = 0.000999`, enhancer AUROC `0.9156`, random mean `0.9019`, null SD `0.00384`). The status line now says so. Fact for the record: the run took place without a recorded owner word on its window; the standing item of 2026-12-04 to 09 ("the D219 run script needs your word on the window") had not been answered. This entry records the fact; it does not grant or refuse anything retroactively.
- **Flag.** The protocol (copied from `D219`) said the matched-null share was "flagged when below `50.0`". The share is `100 * (null mean - 0.5) / (enhancer AUROC - 0.5)`: the part of the enhancer advantage that matched random CpGs reproduce. A low share is the favourable reading (`D214`, `D222`, `D223`, `D228` all read it so, with `D228` keeping a hypothesis only below `35 %`). The text was reversed. Corrected: flagged when `50.0` or above. This is descriptive and was never a pass criterion; `p_emp <= 0.01` stays the sole primary criterion.
- **Effect on `D226`.** Both cohorts are flagged under the corrected rule (`105.1 %`, `96.7 %`); under the reversed text neither would have been. The AML result stays a pass of the primary criterion; the flag says that random CpG sets reproduce almost all of its AUROC (the enhancer set exceeds them by `+0.0137`). The correction was written after the share was known, so it is a clarification of intent, supported by the convention of five other packages, not a pre-run choice; no number in `D226` depends on it.
- **Next.** A third cohort remains the only step the protocol names after a pass; nothing is planned or authorised here.

## GPU chain of 2026-12-09: T-cell line run, Jurkat nights cancelled, blend test started (2026-12-09)
Written by a language model (Claude). Records what was done on the owner's order, « Dans l'ordre avec workflow goal et loop ligne T-cell du pont thymus (qui utilise ces signatures), puis les autres analyses OrgaCell, puis le test de mélange avec le fichier BLEND_GO ». No rule, threshold or frozen file was changed.
- **T-cell line** (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`, section "What the signatures are for"). It ran from 17:41 to 20:52 UTC on the VM's CPUs, from the frozen copy of commit `f5aa57c`. Reading: "no signal shown" (`p = 0.975`). Result in PR #346.
- **Other OrgaCell analyses.** Loop 4, loop 7 part B and loop 8 part B (HepG2) had already run on 2026-12-08. Loop 8 part B had not been reported, and it is added to PR #346. No other OrgaCell analysis waits for the GPU runs.
- **Jurkat nights 2 and 3 cancelled** at 19:05 UTC (`jurkat_1c60281/CANCEL`). All `456` rows were complete and analysed, and cancelling keeps the GPU for one run at a time.
- **Blend test** (`protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`). `BLEND_GO` was written at 20:52 UTC, and the run started at 20:52:30 UTC through `blend_prior_a0dc05a/blend_chain.sh`.
  - The window follows the owner's word of 2026-12-09 06:40 UTC: day and night, no new row after 2026-12-13 06:10 UTC, process stopped at 06:25 UTC.
  - Floor `1,000 MiB`; frozen rules and code checked by sha256 in `launch.sh`.
  - HiveMind stays stopped. The GPU was empty at the start.
- **Infrastructure on the VM.** `gpu_resume_after_boot.sh` now resumes the blend chain after a reboot while `BLEND_GO` exists and the chain has not finished. The hourly backup `vm_backup.sh` named the folder `blend_prior` instead of `blend_prior_a0dc05a` and would have archived nothing; this is corrected. The previous versions are kept as `*.before_blend`.

## Registration 2026-12-10 — OrgaSim-Topo phase 2 (D234) and OrgaGemma v5 held-out test (D235)

**Decision (owner, 2026-12-10):** « 2 va B enregistre les 2 même un faible gain est bon car on fera évoluer. Comme par d235 ». The two proposals become `protocol/ORGASIM-TOPO-PHASE2-PREREG.md` (spec sha256 `22cc2dcc…`) and `protocol/ORGAGEMMA-V5-HOLDOUT-PREREG.md` (spec sha256 `9c0f3715…`), each with the frozen specification copied byte for byte from the merged package and verified by its hash. No outcome of the three phase-2 cohorts or of the 4,675 held-out patients has been read. A pass is any gain whose interval excludes zero (owner's word: a small gain is welcome). Run scripts with `--selftest` will be committed, and their sha256 recorded here, before the runs; neither run needs the GPU. Written by a language model (Claude).

## Registration 2026-12-10 — CellGemma Jurkat, three control contexts instead of three decodes

**Decision (owner, 2026-12-10):** « 1 va sur B et propose une amélioration basée sur le premier échec ou limite », then « Ok approve » on the proposal "context instead of decodes". The design becomes `protocol/JURKAT-CONTEXT-CELLGEMMA-PREREG.md`, with code `sim/t4_cellgemma_jurkat_ctx.py` (self-test 12/12) and a CPU preflight made before any output. One verdict: model minus observed leave-one-out, with the 95 % CI above 0; a small gain counts. The GPU run follows the blend run inside the window of the owner's word of 2026-12-09 06:40 UTC. Not run. Written by a language model (Claude).

## D234 and D235: the run scripts must first reproduce the writer's numbers, with lenient tolerances (2026-12-10)
Written by a language model (Claude), before any outcome of the D234 cohorts or the D235 held-out patients is read. Owner's word: « Ok pour les recommandations, ne soient pas trop strict au début ».
- **Why.** The fitting code of `D234` and `D235` is not in the repository; the packages hold only short verifiers. A reimplementation from the specification could test a model other than the one whose power was measured.
- **Rule.** The writer commits the run script in `sim/` with a `--selftest` (owner-gated pull request). Before it reads any held-out outcome, the script is run on the data already used, and it must reproduce the writer's numbers within these tolerances:
  - `D235`, inside the `10,655` training patients: within-primary AUROC of `Instability_Only_H20` `0.57684 ± 0.003`, and mean Brier over six sites `0.17575 ± 0.0003`. The baseline `H00` must give `0.53485 ± 0.003`.
  - `D234`, simulated worlds with the package's seed: Type I `<= 0.05` at `n = 600` and `n = 1,000`, and power within `± 0.10` of the reported values (`0.74` at `600`, `0.92` at `1,000`).
- **Leniency at the start.** A difference inside these tolerances is accepted and reported. A difference outside them stops the run and is reported. The script is then corrected and checked again on the same already-used data, never on held-out data. Tolerances may be tightened for later tests; they are not loosened after a result is seen.
- Nothing else in either registration changes.

## D234 and D235: run scripts fixed by sha256, reproduction passed (2026-12-10)
Written by a language model (Claude), before any held-out outcome or phase-2 cohort is read. This applies the rule of 2026-12-10 ("the run scripts must first reproduce the writer's numbers, with lenient tolerances").
- **Scripts** (pull request `#368`, branch `feat/d234-d235-registered-run-scripts` at `c34eff1`):
  - `sim/run_d234_phase2.py`, sha256 `81a08ebf4c796a89c3dee1ab902b0372937d99aa834aa0c873b7697b0c013191`;
  - `sim/run_d235_holdout.py`, sha256 `99c145303dc454b3c778fa401c7b6783907b77cb90a69ba79a067976592c6f92`.
- **Reproduction, re-run by the main session** (`python3 -I -B`, 2026-12-10):
  - self-tests `16/16` and `11/11`;
  - `--reproduce-only` `PASS` for both.
    - `D235`: AUROC `0.576843`, Brier `0.175755`, `H00` `0.534846`, all within tolerance and identical to the package. `7,764` held-out identifiers were skipped before any outcome column was read.
    - `D234`: Type I `0.030` and `0.020`; power `0.740` and `0.915`.
- **Run.**
  - Once `#368` is merged, the main session checks both sha256 against `main` and runs each test once on CPU:
    - `python3 -I -B sim/run_d234_phase2.py --run-registered --repro-passed --confirm-owner-authorized-holdout`
    - `python3 -I -B sim/run_d235_holdout.py --run-holdout --confirm-owner-authorized-holdout`
  - The owner flag in these commands stands for the owner's merge of `#368` and of this entry.
  - Each result is reported whatever it is, under the verdict rules of `protocol/ORGASIM-TOPO-PHASE2-PREREG.md` and `protocol/ORGAGEMMA-V5-HOLDOUT-PREREG.md`.

## Blend prior: pre-specified secondary on the two Jurkat runs (2026-12-10)
Written by a language model (Claude) on the owner's word « Interprète les résultats et continuer » (2026-12-10), after the K562 blend test passed (`+0.0067`, CI `[+0.0039, +0.0095]`, results PR `#370`). Written before any blend is computed on Jurkat, and before any output of the context run is read.
- **Rule, unchanged from the K562 test.** `blend = 0.9 × observed leave-one-out mean + 0.1 × model`. The gain is, per knockdown, `r(blend) − r(leave-one-out mean)` in Pearson r against the measured Jurkat effects. PASS if the mean is at least `+0.0035` and the 95 % bootstrap lower bound is above 0. The weight is the registered `w = 0.1`, **not** the `w = 0.3` seen afterwards on K562.
- **Specificity control.** The same blend with the model prediction of another knockdown (rows shifted by one); the blend should beat it.
- **Where.**
  1. **First Jurkat run** (`protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md`, pseudobulk 0 × 3 decodes). Computed once after this entry is pushed. Its outcomes were already read for other contrasts, so this is a **replication on another cell line with outputs already seen**, reported as such.
  2. **Context run** (`protocol/JURKAT-CONTEXT-CELLGEMMA-PREREG.md`). A secondary, computed once after the registered analysis. It does not change that analysis's primary or verdict.
- **Code:** `sim/t4_cellgemma_blend_secondary.py` (sha256 `1b9ec46b760cf39bcb9c47a45b41f37782a9d9b4f3c827a0f15a14d0b708e91f`, self-test 4/4). It wraps the registered analysis without changing it, and it runs on a copy of the run folder.

## D234: the first registered run did not finish; cause found and removed; corrected script fixed by sha256 (2026-12-10)
Written by a language model (Claude), on the owner's word « Test d'abord l'hypothèse et après la correction ». No outcome of the three phase-2 cohorts has been seen: the first run wrote nothing, and the diagnosis below computed graph structures only, never a test statistic, a bootstrap or a p-value.
- **What happened.** The run of `sim/run_d234_phase2.py` (sha256 `81a08ebf…`, `main` `b22b2df`) started at 14:07 UTC. Its reproduction gate passed. It then stayed at 100 % of one core with no output until my 4-hour limit stopped it at 18:07 UTC (exit 124). No result file exists.
- **Cause, found with a stack dump of a separate diagnostic process.**
  - It is the walk back along the shortest path in `weighted_orc` (min-cost flow).
  - In `bll_target_gdc`, half B contains one constant gene. The script gives it an affinity floor of `1e-4`, hence a length of `1e4`.
  - With costs up to `1e4`, float rounding (about `2e-12`) exceeds the search tolerance (`1e-12`) and fakes a negative cycle (measured cycle cost `-2.6e-13`).
  - The predecessors then form a cycle that never reaches the source, and the loop never ends.
  - Only 1 of 249 curvature edges is affected (half B of `bll_target_gdc`, edge `0-25`). `coadread_dfci_2016`, `ccrcc_sjuh_2023` and half A of `bll_target_gdc` terminate.
- **Correction (no change to any computed number).**
  1. The flow code moves to `_min_cost_flow`. It raises an error instead of looping if the search finds no path, a predecessor cycle, or more than `1,000,000` queue pops.
  2. On that error, only that edge is solved again with costs rounded to multiples of `1e-6`, where the arithmetic is exact. Each such edge is recorded in `flow_fallbacks` in the result. A second failure stops the run with an explicit error.
  3. Per-stage progress lines, and a stack dump of the process every 30 minutes.
  4. The cohorts finished so far are saved to `<out-json>.partial.json` after each cohort, so a late failure cannot lose earlier ones. These partial files are not read until all three cohorts are done.
- **Checks.**
  - Self-test `19/19` (3 new checks). One uses the failing graph as a fixture (indices, affinities and lengths only, no patient or outcome data): the frozen script of `b22b2df` is still running on it after 20 s, the corrected script finishes with exactly one fallback, on edge `0-25`.
  - `--reproduce-only`: `REPRO_GATE: PASS`, and all `104` recorded values are identical to the first reproduction (differences excluding timings: `0`).
- **Corrected script:** `sim/run_d234_phase2.py`, sha256 `b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b`. Everything in `protocol/ORGASIM-TOPO-PHASE2-PREREG.md` is unchanged: spec, tests, thresholds, seeds, `B = 10,000`.
- **Run.** Once this pull request is merged, the main session checks the sha256 on `main` and runs the test once, on CPU, with a time limit of 8 hours:
  `python3 -I -B sim/run_d234_phase2.py --run-registered --repro-passed --confirm-owner-authorized-holdout --out-json OUT.json`
  The owner's merge of this pull request replaces the authorisation given for the first script. The result is reported whatever it is, under the verdict rules of the preregistration, with the cohorts and fallbacks in the order they finish.
- **Point for the owner, not changed here.** `ccrcc_sjuh_2023` returns only `12` mutated genes in the cBioPortal mutation fetch, so its panel has `12` genes, not `30`. The script runs on it (checked on synthetic data of that shape). The registered design says "30-gene panel"; the owner may want to note this before the result is read.

## D234: panel size in `ccrcc_sjuh_2023` is 12 genes, not 30; recorded before any outcome is read (2026-12-10)
Written by a language model (Claude), on the owner's request to note the gap. No test statistic of the three phase-2 cohorts has been seen. The second registered run (script sha256 `b2d3dd31…`, started 2026-12-10 19:59 UTC) was running when this was written.
- **Observation.** In a diagnostic run that fetched the cohorts and computed graph structures only, `ccrcc_sjuh_2023` returned `943` sequenced patients and `12` genes with mutations in the cBioPortal fetch. The other cohorts were not affected by this.
- **What the script does with it (read from `sim/run_d234_phase2.py`, not changed).**
  - The panel is "the top 30 most frequently altered genes on half A, or all of them if fewer" (`_select_top30_panel_on_half_a`). Here the panel is therefore all `12` genes, so the panel is not selected.
  - P1 and P3 run on this `12`-gene panel. The registered design says "30-gene panel"; for this cohort that is a smaller panel, with a smaller graph (`66` possible edges instead of `435`).
  - P2c (curated panel against matched random panels) needs at least `30` donor genes outside the panel and is recorded as `SKIPPED_INSUFFICIENT_DONOR_GENES` for this cohort. P2 is descriptive, so no registered criterion is affected.
  - The P3 target counts non-synonymous mutations outside the panel; with every mutated gene in the panel, it is built from the remaining mutation count only.
- **Rule for reading the result, fixed now.**
  1. The result of `ccrcc_sjuh_2023` is reported as obtained, and labelled "panel of 12 genes, not 30".
  2. It stays in the registered family (P1 and P3 over three cohorts, Benjamini-Hochberg) exactly as registered; nothing is dropped, replaced or re-run.
  3. A reading that depends on this cohort alone is stated as such, with the other two cohorts shown beside it.
  4. If the count of genes in the fetch is different from `12` in the registered run, the log line `fetched` and the cohort's `n_genes` field give the true value, and that value replaces `12` in this entry's reading.

## CD4+ T cell blend prior: decoder and control cell fixed; two scripts fixed by sha256; before any data build or model call (2026-12-10)
Written by a language model (Claude). The pre-registration `protocol/CELLGEMMA-BLEND-CD4-PRIMARY-PREREG.md` (merged) left two points open or wrong. They are fixed here, before any observed signature was built and before any model call. Only the structure of one lane file (feature types, guide counts, cells per target) has been read.
- **Decoder: `jurkat`.** The model ships no CD4 decoder; `jurkat` is the knockdown decoder of a T-lineage cell and the one used in the Jurkat runs. The PBMC decoders model cytokine perturbations, not knockdowns. No other decoder is tried.
- **Control cell replaces the "1,000-cell subset" sentence of the pre-registration.** The control cell is a **micro-pseudobulk of 3 assigned reference cells of one lane**, over the 18,238 genes of the Jurkat decoder, scaled to 12,142, log1p (the recipe of `jurkat_controls_v1.json`, which the model was built around), 80 pseudobulks from 80 lanes (seed 20261215). Pseudobulk 0 is used, 3 decodes (0, 1, 2), 450 rows. A 1,000-cell average is not what the model sees in training.
- **Scripts (sha256).** `sim/cd4_perturbseq_bulk.py` (download of the 94 Rest lanes, assignment, bulk file, control cells; self-test 8/8): `8c3815b9927e63a2899001b6acae6f548aed7b3956f6d0b866b76d8536e71d1b`. `sim/t4_cellgemma_cd4.py` (plan, run, analyse, with the eligibility filter, the 150 + 180 split, the blend and its null; stand-in self-test 9/9 on the VM, CPU): `61fa6ad525cb454b66c7b333e0e0a54b370829a472691a32d74d74c5a72da3fb`. It reuses the blend analysis (`sim/t4_cellgemma_blend.py`) and the context-run code (`sim/t4_cellgemma_jurkat_ctx.py`) unchanged.
- **Correction of the bulk script before its first complete run (same day).** The first build stopped at the 47th lane: the 26 lanes of series R2 list the same 18,130 genes in another order. The script now maps each lane to the gene order of the first lane by gene id (it still refuses if the id sets differ), with a test that a permuted lane gives the same bulk file. The earlier sha256 `30c72f4b5e5b51cc…` is replaced by the one above; no output of the first, stopped build was read.
- **Next record, before the run.** The sha256 of the bulk file and the control file, and the output of `--plan` (counts of eligible, evaluation and bank knockdowns), will be added here before the first model call. The run command is then: `CELLGEMMA_DIR=… CD4_BULK=… CD4_CONTROLS=… python3 -I -B sim/t4_cellgemma_cd4.py --run --out-dir D --stop-new-rows-at T --expect-bulk-sha … --expect-controls-sha …`.
- **Not changed:** question, sizes, weight 0.1, threshold +0.0035, the single analysis, the limits (unseen by us, not provably unseen by the model; noisier pseudobulks; no non-targeting reference).

## CD4+ T cell blend prior: data files built; plan recorded; run command fixed; before any model call (2026-12-11)
Written by a language model (Claude). Follows the entry of 2026-12-10 (scripts fixed by sha256). Nothing of the observed signatures has been opened: only counts were read.
- **Build** (`sim/cd4_perturbseq_bulk.py`, sha256 as above, 94 Rest lanes of `GSE314342`, build log kept): `11,491,456` cells, `8,868,053` assigned (77 %), `12,752` targets with cells, median `609` cells per target, `11,558` targets with at least 100 cells, `80` control pseudobulks.
- **Files:** `cd4_rest_bulk.npz` sha256 `5bf4f17534c8ff4a7ae7a26a937b56cf590b6ecb871d182e630896fb44fd587b`; `cd4_rest_controls.json` sha256 `3c4b32463cff5ee1d316b276fef1b0c5a15c376c93980a04a4905d0a26a909aa`.
- **`--plan`** (`sim/t4_cellgemma_cd4.py`, sha256 `61fa6ad525cb454b66c7b333e0e0a54b370829a472691a32d74d74c5a72da3fb`; the only expression read is the fraction of each target's own gene): `450 rows; 150 evaluation knockdowns; eligible in the KG: 6679`; first row `CD4_000_HSDL1_c0__r0`, last `CD4_149_FDFT1_c0__r2`. The bank therefore has its full `180` knockdowns; no rule is relaxed.
- **Run command (one run, after `#383` is merged):** `CELLGEMMA_DIR=… CD4_BULK=… CD4_CONTROLS=… python3 -I -B sim/t4_cellgemma_cd4.py --run --out-dir D --stop-new-rows-at T --expect-bulk-sha 5bf4f175… --expect-controls-sha 3c4b3246…` from a frozen copy of `main`; memory floor 1,000 MiB, cap 12,900 MiB, a breach stops the run with no resume; expected duration about 16 hours. Then, once, `--analyse` with the same pins (CPU). The result is reported as obtained under the pre-registered rule.

## iPSC blend test: bulk builder fixed by sha256 (cell id spelling corrected before any build finished) (2026-12-11)
Written by a language model (Claude). Follows the draft pre-registration `protocol/CELLGEMMA-BLEND-IPSC-PRIMARY-PREREG.md` (merged, #391, owner command 2026-12-11). Nothing of the observed signatures has been read.
- **Correction found at the first build attempt:** the metadata spells cell ids `PC-P1-D3_I1_BARCODE-1`, the count file header `P1_I1_BARCODE-1` (same cells: the counts per inlet are equal in both). The first attempt stopped at once with "no non-targeting cell found"; no gene row had been read. The script now maps the metadata spelling, and refuses if fewer than 98 % of the assigned metadata cells are found in the header. Self-test 9/9.
- **Script fixed:** `sim/ipsc_perturbseq_bulk.py` sha256 `f75345c69553b337d1780bd54c3f9d2c8cad49ebb52ba7830f3035643ddde3f9`.
- **Build (CPU, about 4 to 6 hours, started 2026-12-11 from a frozen copy of the file above):** `python3 -I -B ipsc_perturbseq_bulk.py --build --rna TargetedScreen_RNA-UMI-Counts.csv.gz --meta TargetedScreen_Cell-Metadata.tsv.gz --out-dir out --decoder-genes vcc_genes.txt`; inputs: RNA file md5 `f0d613b1ea8147425501baddba034158` (verified), decoder genes = the 18,080 keys of `decoders/vcc/mean_delta_global.json`.
- **Next record, before the model run:** the shas of the bulk and controls files, the run script sha256 and its `--plan` output.

## iPSC blend test: run script fixed by sha256 (2026-12-11)
Written by a language model (Claude). Derived from `sim/t4_cellgemma_cd4.py` (merged, run in progress) by name and constant changes only: decoder `vcc`, tag `ipsc-blend-v1`, seed base 20261216, environment `IPSC_BULK` and `IPSC_CONTROLS`, row ids `IPSC_nnn_SYMBOL_c0`; the one rule change is the one written in the draft pre-registration: **evaluation set = min(150, floor(0.6 x eligible)), bank = the next up to 180** (`EVAL_FRAC = 0.6`). The Jurkat context module's decoder name is set to `vcc` by one assignment (`jc.DEC = DEC`).
- **Script:** `sim/t4_cellgemma_ipsc.py` sha256 `c5ade3408dce73146e7efea3f3c70c804f3f9410cbde8875a29f7deb0b6e9075`; stand-in self-test 10/10 on the T4 VM (CPU, no weights).
- **Still to record, before any model call:** sha256 of `ipsc_t_bulk.npz` and `ipsc_t_controls.json` (build running), the `--plan` output (number eligible, evaluation and bank sizes), and the run command.

## iPSC blend test: data files built; plan recorded; run command fixed; before any model call (2026-12-11)
Written by a language model (Claude). Follows the two entries of 2026-12-11 (builder and run script fixed by sha256). Nothing of the observed signatures has been opened: only counts were read.
- **Build** (`sim/ipsc_perturbseq_bulk.py`, sha256 `f75345c69553b337d1780bd54c3f9d2c8cad49ebb52ba7830f3035643ddde3f9`, log kept): 1,161,865 columns in the count file; 635,022 cells with an author call; `8,241` non-targeting cells; `444` targets, all with at least 100 cells (median `1,355`); `36,508` unique gene symbols; `80` control cells of 3 non-targeting cells each.
- **Files:** `ipsc_t_bulk.npz` sha256 `d008cfa98f8f21712b3399b296c6d9da6de3861cc57760cd0b7820ebaef5f636`; `ipsc_t_controls.json` sha256 `d2982e93b4a41587f07ef6df9a7bcc2c6eb8575940217b22f773bf005f0e283f`.
- **`--plan`** (`sim/t4_cellgemma_ipsc.py`, sha256 `c5ade3408dce73146e7efea3f3c70c804f3f9410cbde8875a29f7deb0b6e9075`): `450 rows; 150 evaluation knockdowns; eligible in the KG: 392`; first row `IPSC_000_GABPA_c0__r0`, last `IPSC_149_RPS12_c0__r2`. Under the written rule (evaluation = min(150, floor(0.6 x 392) = 235) = 150) the bank is the next 180: the full sizes; no rule is relaxed.
- **Run command (one run, after this record is merged and the CD4+ run has ended):** `CELLGEMMA_DIR=… IPSC_BULK=… IPSC_CONTROLS=… python3 -I -B sim/t4_cellgemma_ipsc.py --run --out-dir D --stop-new-rows-at T --expect-bulk-sha d008cfa9… --expect-controls-sha d2982e93…` from a frozen copy of `main`; memory floor 1,000 MiB, cap 12,900 MiB, a breach stops the run with no resume; expected about 12 to 16 hours. Then once `--analyse` with the same pins (CPU). The result is reported as obtained under the pre-registered rule.

## D234 colorectal replication: wrapper script, cohorts and run command fixed before any test statistic (2026-12-12)
Written by a language model (Claude). Companion of `protocol/ORGASIM-TOPO-REPLICATION-PREREG.md` (draft; registered when merged). Nothing of the replication has run.
- **Script:** `sim/run_d234_replication.py` sha256 `348b5f9601666a7420e279bc54ed1ab92196a53f65e728afb802f4eaa180fead`; offline self-test 5/5. It imports `sim/run_d234_phase2.py` **unchanged** (sha256 `b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b`, checked at start) and replaces only the cohort list by `crc_sysucc_2022` and `coadread_tcga_pan_can_atlas_2018`.
- **Fetch check (sizes only):** SYSUCC 1,015 patients x 500 genes; TCGA PanCancer Atlas 534 sequenced patients x 500 genes; (not used: `crc_msk_2017`, 1,099 x 422, targeted panel).
- **Rule:** P1 per cohort, one-sided p <= 0.05, interval above 0, BH q over the two P1 p-values <= 0.05; P3 descriptive.
- **Run command:** `python3 -I -B sim/run_d234_replication.py --run-replication --confirm-owner-authorized-holdout --repro-passed --out-json OUT.json`, frozen copy of `main`, timeout 8 h, one run.
## iPSC three-context blend test: script, plan and run command fixed before any model call (2026-12-12)
Written by a language model (Claude). Follows the iPSC single-context entries (the registered run FAILED, -0.0093). Companion of `protocol/CELLGEMMA-BLEND-IPSC-CTX3-PREREG.md` (draft; registered when merged). Nothing of the new design has run.
- **Script:** `sim/t4_cellgemma_ipsc_ctx3.py` sha256 `e7330f9f04d6f74cc6e0db0350cea708e7b9a5442abc0183946ca1885c39ae7f`, derived from the registered iPSC script; stand-in self-test 10/10 on the T4 VM (CPU, no weights). Helpers `sim/t4_cellgemma_ipsc.py` sha `c5ade340…`, `sim/t4_cellgemma_jurkat_ctx.py` and the blend module are unchanged.
- **`--plan`** (VM data of the single-context run): `240 rows; 80 evaluation knockdowns; eligible in the KG: 392`; first `IPSCX_000_GABPA_c0__r0`, last `IPSCX_079_SRF_c2__r0`.
- **Run command (one run, after the merge):** `CELLGEMMA_DIR=… IPSC_BULK=… IPSC_CONTROLS=… python3 -I -B sim/t4_cellgemma_ipsc_ctx3.py --run --out-dir D --stop-new-rows-at T --expect-bulk-sha d008cfa9… --expect-controls-sha d2982e93…` from a frozen copy of `main`; floor 1,000 MiB, cap 12,900 MiB; about 8.6 hours; then once `--analyse` with the same pins. Result reported as obtained.

## CellGemma latent probe: script and run command fixed before any representation is extracted (2026-12-12)
Written by a language model (Claude). Companion of `protocol/CELLGEMMA-LATENT-PROBE-PREREG.md` (draft; registered when merged). The GPU step has not run.
- **Script:** `sim/cellgemma_latent_probe.py` sha256 `2a4483da2bd4f5b835cfad63d5981ce59be1dab6ebc41087d6b41315f5a6676d`; statistics self-test 8/8 (planted structure passes, noise fails, generic effect and offsets removed); the analyse path was dry-run on the VM CPU with random stand-in representations on the real iPSC signatures (rho -0.005 / -0.003, text baseline 0.094, disclosed in the pre-registration). The embed path (GPU) is untested and gets a 5-gene smoke check first.
- **Commands:** `CELLGEMMA_DIR=… IPSC_BULK=… IPSC_CONTROLS=… python3 -I -B sim/cellgemma_latent_probe.py --embed --out-dir D --expect-bulk-sha d008cfa9… --expect-controls-sha d2982e93…`, then `--analyse` with the same pins; one run each.
## D234 P1 matched-random-panel null: script, cohorts and run command fixed before it runs (2026-12-12)
Written by a language model (Claude). Companion of `protocol/ORGASIM-TOPO-P1-PANEL-NULL-PREREG.md` (draft; registered when merged). Nothing has run.
- **Script:** `sim/run_d234_p1_panel_null.py` sha256 `42492132279fe452a9273c93334bd4e5e8a748b5918fb3a481cdf443f4b18bad`; offline self-test 6/6; imports `sim/run_d234_phase2.py` unchanged (sha256 `b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b`, checked at start). Timing check on TCGA: observed P1 difference reproduced (0.0340), one random panel scored in about 12 s.
- **Run command:** `python3 -I -B sim/run_d234_p1_panel_null.py --run --out-json OUT.json`, frozen copy of `main`, one run, CPU, about 80 minutes.

## MAIT / Enterococcus replay of a 2026 paper on its own public RNA-seq: script and run command fixed before it runs (2026-12-12)
Written by a language model (Claude). Companion of `protocol/MAIT-ENTEROCOCCUS-REPLAY-PREREG.md` (registered by this commit, owner merge confirms). Nothing has run on the real data.
- **Script:** `sim/mait_enterococcus_replay.py` sha256 `cbe395576565712ae553763df1f4634d9e7598fc86dccfff8072113fcf2af03c`; self-test 5/5 (needs numpy and scipy).
- **Data:** GEO GSE320009 count matrix sha256 `c71c5c6b397a00f94c29fd986e620a246efd9d92154d40ac98b19c5ac96cd1c3` (checked by the script).
- **Run command:** `python3 -I -B sim/mait_enterococcus_replay.py --run --counts GSE320009_gene_count_all_samples.txt.gz --out-json OUT.json`; CPU, about one minute; one run, one analysis.

## 2026-12-12 — Latent probe: launch command fix (environment only, code and rules unchanged)

*Written by a language model (Claude). Not human-checked.* The first launch of `sim/cellgemma_latent_probe.py --embed` (chain `latent_chain.sh`, 2026-12-12T22:15:52Z) stopped at import, **before any model load and before any data was read**: started with `python3 -I`, the script imports numpy from the system (1.21.5) before the user site is added, and the user-site `accelerate` needs numpy 2 (`AttributeError: numpy has no attribute _core`). The ctx3 run did not fail because its module puts the user site on the path first. **Change: the two commands (`--embed`, `--analyse`) start with `python3 -B -u` (no `-I`), so the user site (numpy 2.2.6, torch 2.7.1, accelerate 1.15.0, transformers 5.17.0, all importing: checked on the VM, CPU, no model loaded) is found first.** Script sha256 `2a4483da…` (unchanged), rules file unchanged, frozen copy unchanged, same expected input shas, same output folder (no row written by the failed start). Nothing else is altered; the failed start is kept in `embed.log`. One embed, one analysis, as registered.

## D234 P1 on a third cancer type (breast, `brca_tcga_gdc`) with a frequency-and-length-matched panel null: rules, script and run command fixed before any value is read (2026-12-13)
Written by a language model (Claude). Not human-checked. Companion of `protocol/D234-P1-THIRD-CANCER-PREREG.md` (committed and pushed before the run; owner merge confirms). Answers instruction 12-5 of `FEEDBACK-REV-2026-12-12-12`. Nothing has run on the cohort.
- **Rules file:** `protocol/D234-P1-THIRD-CANCER-PREREG.md` sha256 `f2114d3dda023975a73667a6cdf013bf5013b4492c0493544ebbf42e4ed10ef6`.
- **Script:** `sim/run_d234_p1_third_cancer.py` sha256 `577dc0388a380ed2c309128d786852b85b9d9a1f67aeab9be65e52d654428dd2`; offline self-test 16/16 (synthetic data). Imports `sim/run_d234_phase2.py` unchanged (sha256 `b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b`, checked at start); does not modify the colorectal scripts.
- **Cohort check (size only):** `brca_tcga_gdc_sequenced` 971 samples, 965 sequenced patients; study id unused elsewhere in the repository.
- **Rule:** P1 PASS iff one-sided bootstrap p <= 0.05 and 95 % interval above 0 (10,000 draws, seed 20261210234); a FAIL is reported as FAIL. Matched null (B 200, frequency quintile x length tertile cells, lengths from Ensembl REST release 116 canonical translation): descriptive reading at empirical p <= 0.05, "matching weak" flag above 50 % fallback picks.
- **Run command:** `python3 -I -B sim/run_d234_p1_third_cancer.py --run --out-prefix results/d234_p1_third_cancer_<YYYYMMDD> --checkpoint <scratch>/ckpt.json`, one run, CPU, about 1 hour.

## 2026-12-13 — Replay of a second recent paper: NRTS signature and MPR, GSE343205 (registered before the run)

*Written by a language model (Claude). Not human-checked.* Rules `protocol/NRTS-REPLAY-PREREG.md` sha256 `af7400cd18785b3e08f510757be8568897cff35889d1dd34f3d80467c49a3b48`; script `sim/nrts_replay.py` sha256 `0531dd58b9602be1ce8cb6fd7e472e7ba954ebac1db5e3f937858eabb142bd0a` (self-test 4/4; input files pinned by sha256 inside the script). One run, one analysis.


## 2026-12-13 — RP1, negative-binomial replay of Birla et al. Fig. 4A (registered before the run)

*Written by a language model (Claude). Not human-checked.* Rules `protocol/MAIT-NB-REPLAY-PREREG.md` sha256 `82edb188b4fc1d650b136d9cdd9f358d91e855c485b073fc444ce6c10ff57387`; script `sim/mait_nb_replay.py` sha256 `14647eda77edb29f53cfecfedc46ae1ae5bf7156db686e542560ecb8bf85ba18` (self-test 4/4: 60/60 planted genes recovered, 0 calls in a no-effect contrast). Counts `c71c5c6b…`. One run, one analysis, pydeseq2 in a scratch environment.


## 2026-12-13 — Length guard replay (CPU): files and command fixed before the run

*Written by a language model (Claude). Not human-checked.* Rules: `protocol/CELLGEMMA-GUARD-REPLAY-PREREG.md` sha256 `078a30eacabda35a3613ffcc5377384f302774f2245cf25173487c027e3d9c4c`. Scripts: `sim/cellgemma_guard_replay.py` `ce947fe8461af6aefeb8ea594898faef31bdd254c50d33f7c3bfa14ed649af18`; `sim/cellgemma_length_guard.py` `aeb6bae577321e29937a059bcb2ba80d96d965828294c706b42ce6674cb674a7`. One run per data set, one analysis, on the frozen copies of the finished runs plus these two files, `python3 -B`, `CUDA_VISIBLE_DEVICES=` empty. CD4+: bulk `5bf4f175…`, controls `3c4b3246…` (full values from the original result file); iPSC: bulk `d008cfa9…`, controls `d2982e93…`. The registered FAIL of both original tests stays.

## 2026-12-13 — Decoder comparison on the common genes (second analysis of P2, named as such)

*Written by a language model (Claude). Not human-checked. Committed before the run.* The first analysis of P2 (`protocol/CELLGEMMA-GUARD-REPLAY-PREREG.md`) stopped for `parse`, `tisch`, `vcc` with a KeyError before any value was computed for them (their mean-delta tables lack some CD4+ control genes, e.g. OR4F5). P1 (−0.0006, FAIL) and P3 (+0.0014, FAIL) are already read and unchanged. **Change:** every decoder, `jurkat` included, is scored on the CD4+ control genes present in all four mean-delta tables; guard on; w 0.1; same pass rule; `parse` remains the only decoder named a priori, `tisch` and `vcc` descriptive. Script `sim/cellgemma_decoder_replay.py` sha256 `b0b6341319e27b6d4a98427d596ae22ea8cea8df140b8622b181ac1a28b89ebf`, run once on the frozen CD4+ copy, CPU. This is a second analysis of one secondary comparison; it is reported as such.

## G4 (5 decodes instead of 3, Jurkat): preflight rule fixed before the run (2026-12-13, 09:32 UTC)
Written by a language model (Claude). It was written before any G4 decode and before the preflight was run. Owner, 2026-12-13:
« oui GPU, G3 puis G4 ».

G3 is not run. Its GPU step was gated on P1 of `protocol/CELLGEMMA-GUARD-REPLAY-PREREG.md` ("il ne sera proposé que si P1 passe"), and P1 failed (#436).

- **Script.** `sim/cellgemma_g4_preflight.py`, self-test 4/4. It reads no Jurkat value.
  - The effect comes from the K562 decodes preflight: b = 0.0119, so going from 3 to 5 decodes adds b·(1/3 − 1/5) ≈ +0.0016.
  - The spread comes from the HepG2 run: the per-knockdown difference between 3 and 2 decodes, scaled by 0.8.
- **Worlds.**
  - 2,000 per setting, seed 20261213.
  - Per world, the question is whether the bootstrap interval of the mean 5-minus-3 difference is above 0.
  - Settings: n = 60 and n = 75 knockdowns, each under the null (true mean 0), the full effect and half the effect.
- **Rule.** G4 is registrable at the smallest n that has null rejection ≤ 0.05 and power ≥ 0.80 at the full effect. If neither n qualifies, G4 is not run.
- **Command.** `python3 -I -B sim/cellgemma_g4_preflight.py --run results/cellgemma_g4_preflight_20261213.json`.

## G4 preflight after the run (2026-12-13, 09:33 UTC)
Run once with the rule above.

| n | null rejection | power at the full effect (+0.0016) | power at half the effect |
|---|---|---|---|
| 60 | 0.020 | 1.000 | 0.887 |
| 75 | 0.030 | 1.000 | 0.935 |

**Registrable at n = 60**, the smallest n that meets the rule.

Result in `results/cellgemma_g4_preflight_20261213.json`, log in `results/cellgemma_g4_preflight_20261213_log.txt`.

If decode noise is independent, a 5-decode average is expected to beat a 3-decode one. The test measures by how much, on real Jurkat decodes.

## G4: the run starts now instead of 21:00 UTC (2026-12-13, 10:23 UTC)
Written by a language model (Claude), before any G4 decode. The test, inputs, knockdowns, seeds, margin, threshold and single analysis are unchanged; only the window moves.
Owner, 2026-12-13: « sinon peux tu lancer G4 maintenant ». This came after the owner asked to use the GPU for HiveMind for a few hours. The owner's margin word was « oui marge G4 », 09:56 UTC.
- **New window:** no row starts after 2026-12-13 18:30 UTC, and the process is stopped at 18:40 UTC. At about 150 s per row, the 120 rows end near 15:30 UTC; the GPU is then free for HiveMind.
- **Departure from the owner's standing rule:** heavy GPU runs normally go in the night window, 21:00 to 04:00 UTC. The owner moves this one run to the daytime.
- **If rows remain at 18:30 UTC:** the analysis is still run once on the complete knockdowns (NOT_EVALUABLE under 40), as the pre-registration says.

<!-- integrated from prefl/cellgemma-blend-prior (not on main) -->

## CellGemma blend as a prior: registration rule (2026-12-08, before any prediction)

Rule frozen by `protocol/CELLGEMMA-BLEND-PRIOR-PREREG.md`: w = 0.1, 150 fresh K562 knockdowns (population excludes the 150 of `obs_60cedad` and the 180 of the confirmatory bank), reference mean = the 180 confirmatory knockdowns, verdict = mean gain in Pearson r >= +0.0035 with the lower end of the 95% bootstrap interval above 0 (10,000 draws, seed 0). Preflight: REGISTRABLE with reservations (power 0.81 at +0.0036, false pass 0.026; planning gain +0.0073 measured on 40 knockdowns already used up). Run only after the HepG2 run has ended and the owner has confirmed the window and the memory floor in words. Not run.

GPU order fixed by the owner on 2026-12-08: HepG2, then Jurkat (#254), then the OrgaCell analyses that wait for them, then the blend test. No two runs share the GPU.


## G4: first launch stopped at model load, before any decode; import order fixed (2026-12-13, 10:27 UTC)
Written by a language model (Claude). No G4 decode exists and no value was read.

- **What happened.** The run launched at 10:24 UTC stopped at 10:26 UTC while loading the model: `AttributeError: module 'numpy' has no attribute '_core'`, raised in `accelerate`. No row was written (0 of 120).
- **Cause.** `sim/t4_cellgemma_jurkat_g4.py` imported numpy before the frozen Jurkat code put the user's site-packages back on the path (`t4_cellgemma_null.py` does this under `-I`). So the system numpy 1.21 was loaded, while `accelerate` expected the user's numpy 2.2.6.
- **Fix.** The G4 script now adds the same directory before importing numpy. Nothing else changes. Self-test 7/7 passes, and the script now loads numpy 2.2.6.
- **Unchanged.** The test, the inputs, the knockdowns, the seeds and the window of the amendment of 10:23 UTC.
- The frozen copy and the launcher's code pin are replaced with this version, then the run is relaunched.

## 2026-12-13 — Replay of a recent paper: DNA methylation and azacitidine response in MDS, GSE281562 (registered before the run)

*Written by a language model (Claude). Not human-checked.* Paper: Yang et al., J Clin Invest 2026 (PMID 42809629, doi 10.1172/JCI208317). Rules `protocol/EPIGENETIC-THERAPY-REPLAY-PREREG.md` sha256 `cee4543f3e6a0abc0d9e7608808258a96d9114f40567109544eff5ca84b475ff`; script `sim/epigenetic_therapy_replay.py` sha256 `97ee24c9a4c17ad6d3720abecc5a447da4b7ace3cd2b936d3982fabf5ae8222f` (self-test 22/22 on synthetic data; the four input files are pinned by sha256 inside the script). Three statements on gene expression are replayed on the deposited RNA-seq counts: R1 "transcriptional profiles alone failed to distinguish responders" (cross-validated classifier, 1,000 label permutations; confirmed below AUC 0.65 or p > 0.05, refuted from AUC 0.70 with p <= 0.05), R2 "only 25 DEGs" (pydeseq2, platform + response; confirmed up to 125, refuted above 250), R3 "a lower degree of inflammation" in responders (Hallmark Inflammatory Response against 10,000 expression-matched random panels, seed 20261213). The methylation statements (AUC 0.82, 0.93, 0.88) are not replayed: the ERRBS archive GSE281610 is 20 GB. Before this commit only sample counts, labels, platforms and file formats were read. One run, one analysis. Research only.

## 2026-12-13 — Replay of Yang et al. (MDS, azacitidine), after the run

*Written by a language model (Claude). Not human-checked.* Run once from the script committed at `8763ec7`, no crash, no rule changed. R1 CONFIRMED (expression-only cross-validated AUC 0.48, label-permutation p 0.58; a planted 0.8 SD signal in 100 genes is detected, a 0.4 SD one is not). R2 CONFIRMED (18 differential genes against the paper's 25). R3 NOT CONFIRMED under the rule (Hallmark Inflammatory Response lower in responders, pooled AUC 0.606, label-permutation p 0.067; share of matched random panels 0.0001). The methylation statements of the paper were not replayed (20 GB archive). Facts in `results/epigenetic_therapy_replay_20261213_facts.md`, with a section labelled post hoc. Research only.

## 2026-12-13 — Replay of a recent paper: PNI / nerve-injury signature and anti-PD-1 non-response, GSE289743 (registered before the run)

*Written by a language model (Claude). Not human-checked. Research only.* Paper: Baruch et al., Nature 2025, PMID 40836096. Rules `protocol/IMMUNOTHERAPY-SIGNATURE-PNI-REPLAY-PREREG.md` sha256 `007527ee54db32841483d4e91390fd4cd7d1370082b14539c04ba4d8ff234ed9`; script `sim/immunotherapy-signature-pni_replay.py` sha256 `a69c79159176b48a731e83004183be480ff730c250d8bc00e897253d51c1b241` (self-test 9/9 on synthetic data; the three input files are pinned by sha256 inside the script). Looked at before the rule: file formats, sample counts and labels (17 pretreatment samples, 15 patients, 5 non-responders), gene presence (44 genes in Supplementary Table 1 where the paper says 46; 31 pass the expression filter). No expression value by group, no statistic. One run, one analysis, CPU.

## 2026-12-13 — Replay of a recent paper: CellFM perturbation prediction against the mean of the training perturbations (registered before the run)

*Written by a language model (Claude). Not human-checked.* Rules `protocol/CELLFM-PERTURBATION-MODEL-REPLAY-PREREG.md` sha256 `8246c38515217455b2543eaf6059ceb889f0ebf27822d05e2428303ca08179a9`; script `sim/cellfm_perturbation_model_replay.py` sha256 `b50b304d4ca816bddfa784fcc53b12785e969add1b892f2627bb1462abf89f0e` (self-test 9/9; the two input h5ad files and the values published by the paper are pinned inside the script). Paper: Zeng et al., Nat Commun 2025;16:4679, PMID 40393991. Data: GEARS files on Harvard Dataverse (Norman 6154020, Adamson 6154417). Before this entry only cell and condition counts, labels, file formats, the authors' code and the published values were read. One run, one analysis.

## Replay of a recent article (TERT promoter and TP53 co-mutation, bladder cancer): rule fixed before the run (2026-12-13)
*Written by a language model (Claude). Not human-checked. Research only. Committed before the run.*

- **Article.** Tornesello et al., Frontiers in Immunology 2026 (PMID 41878440, doi 10.3389/fimmu.2026.1771897). Data: public cBioPortal studies `paired_bladder_2022` and `blca_msk_2024`, the two cohorts the article names; ten raw API files pinned by sha256 in the script.
- **Rule.** `protocol/COMUTATION-OR-TOPOLOGY-REPLAY-PREREG.md`: five claims R1 to R5; crude test as in the article (Pearson chi-square, plus one-sided Fisher); matched control = 10,000 permutations of mutation status within strata of mutation burden (quintiles) and sample type, seed 20261213; verdict thresholds written there.
- **Script.** `sim/comutation_or_topology_replay.py`, sha256 `c42d74075c998e4d00edbeba041a6480cd0ce22241a663ca84f9d72468bd05d9`, self-test 10/10 on synthetic data.
- **Read before the rule.** The article in full; in the data, only attribute names, one mutation record format, gene panel contents and sample counts by label. No mutation cross-table and no gene frequency was computed.
- **Known before the run.** The article's selection (1,111 patients) is not recoverable to the unit from its description; the registered selection gives 1,173 patients. A failure to reproduce would therefore not refute the article's numbers.
- **Command.** `python -I -B sim/comutation_or_topology_replay.py --run DATA_DIR --out results/comutation_or_topology_replay_20261213_result.json`. One run, one analysis.

## 2026-12-13 — Replay of a tumour-microbiome paper: Silver et al., Nature Cancer 2026, in vitro part, GSE307471 (registered before the run)

*Written by a language model (Claude). Not human-checked. Research only.* Rules `protocol/TUMOUR-MICROBIOME-HNSCC-REPLAY-PREREG.md` sha256 `8c4eed08177db8c7a44232e3016c907dd222f58cafb35f28202d97b8c838b6b6`; script `sim/tumour_microbiome_hnscc_replay.py` sha256 `48af483a6eeb8ca611a345527227558a7ffc6fe568c3d38e986ca03d817f5fc3` (self-test 8/8; the two input tables pinned by sha256 inside the script). Three claims: R1 changes conserved between Fusobacterium and Prevotella (split-control correlation, thresholds 0.50 and 0.20), R2 nine chemoattractants among the most induced genes (10,000 random panels matched on mock-expression decile, seed 20261213, share <= 0.05, and >= 5 of 9 in the top 1 %), R3 same in murine MOC1 cells and human-mouse correlation. Before this commit only sample labels, row counts and file formats were read; no expression value. The clinical claim of the paper (bacterial burden and response to immunotherapy) is on controlled-access data and is not replayed. One run, one analysis.

## 2026-12-13 — Replay of a recent paper: USP8 and ARID1A deficiency, DepMap 24Q4 (registered before the run)

*Written by a language model (Claude). Not human-checked. Research only.* Paper: Saito et al., npj Precision Oncology 2025;9:69, PMID 40074856, doi 10.1038/s41698-025-00850-8. Rules `protocol/USP8-ARID1A-DRUG-DEPENDENCY-REPLAY-PREREG.md` sha256 `5c1f5a269e02aa73630e7ba86cde061a52e1e901311929221550cd1b50687605`; script `sim/usp8_arid1a_drug_dependency_replay.py` sha256 `879c6ecf556cb7e242d5c37a50e1732e29c1b34dfd9b955cabb771a11bcdd7a6` (self-test 9/9 on synthetic data; the three DepMap 24Q4 files are pinned by sha256 inside the script). Four claims: R1 USP8 dependency index <= -0.30 in ARID1A-deficient vs proficient ovarian lines (label permutation); R2 the four genes the paper names (USP8, ARID1B, EGLN1, EEF1A1) pass the same threshold; R3 USP8 rank <= 10 genome-wide; R4 pan-cancer lineage-stratified difference against 10,000 expression-matched random genes. Planted-signal feasibility check written in the rule (instruction 16-13). Before this commit only lineage and ARID1A-mutation counts were read (15 deficient, 44 proficient ovarian lines); no gene-effect value. The paper's DepMap release and line selection are not stated, so a failure is not a refutation of its numbers. One run, one analysis.

## 2026-12-13 — Replay of Saito et al. (USP8, ARID1A), after the run

*Written by a language model (Claude). Not human-checked. Research only.* Run once from the script committed at `30c8944`, no crash, no rule changed (75 s). R1 REFUTED (USP8 index +0.021 against the -0.30 cut; permutation p 0.58; 15 deficient vs 44 proficient ovarian lines). R2 NOT CONFIRMED (2 of the 4 named genes reach -0.30: ARID1B, EGLN1; EEF1A1 not evaluable; 21 genes pass in this release against a chance median of 5). R3 REFUTED (USP8 rank 11,511 of 17,205). R4 REFUTED (pan-cancer lineage-stratified +0.014; share of matched random genes as low 0.70). Release and line selection differ from the paper's (not stated by it); wet-lab claims not replayed. Facts in `results/usp8_arid1a_drug_dependency_replay_20261213_facts.md`, with a section labelled post hoc.

## 2026-12-13 — Replay of a recent paper: DDR and TP53 co-mutation and survival on immunotherapy in NSCLC, cBioPortal tmb_mskcc_2018 (registered before the run)

*Written by a language model (Claude). Not human-checked. Research only.* Paper: Ye et al., Discover Oncology 2026, PMID 41489765 (doi 10.1007/s12672-025-03775-7). Rules `protocol/CBIOPORTAL-OUTCOME-DDR-TP53-REPLAY-PREREG.md` sha256 `d5c9c834ab79cfbdb2ea3d593cb9bd98d5aae2a134ff13f0247915820ce2b3ac`; script `sim/cbioportal_outcome_ddr_tp53_replay.py` sha256 `1c50a2a1e647ebedaf9ccb29185e0f4ae8b0e353bbfba328b292a4c8258e0686` (self-test 12/12 on synthetic data; six input files pinned by sha256 inside the script). Six claims R1 to R6 (cohort descriptives; DDR and TMB with a matched random-gene-set control; log-rank OS of DDR+/TP53+ vs DDR+/TP53- with a TMB-quintile-stratified permutation, 10,000 draws; multivariable Cox; TMB and drug-type hazard ratios). The paper's 276-gene DDR list could not be retrieved: a fixed 39-gene proxy is registered, so group sizes will differ from the paper's. Planted-signal feasibility (instruction 16-13): power 0.68 at the paper's group sizes with HR 1.6. Read before the rule: attribute names, value labels, sample counts by cancer type, panel gene lists; no mutation cross-table, gene frequency, group size or survival value. One run, one analysis.

## 2026-12-13 — Replay of Ye et al. (DDR and TP53 co-mutation, NSCLC immunotherapy), after the run

*Written by a language model (Claude). Not human-checked. Research only.* Run once from the script committed at `0bcd9d0`, no crash, no rule changed. R1 REPRODUCED (13 of 13 items: 350 patients, TP53 62.0 %, KRAS 35.4 %, median TMB 6.92, deceased 62.6 %). R2 CONFIRMED CRUDE ONLY (TMB higher in DDR-mutant patients, p 5e-18, but 37 % of matched random gene sets do as well). R3 NOT CONFIRMED (DDR+/TP53+ vs DDR+/TP53-: HR 0.88, log-rank p 0.54, the opposite direction to the paper; proxy DDR list, power about 0.65). R4 CONFIRMED (multivariable HR 1.96, 1.23-3.11; similar for every genotype class, post hoc). R5 CONFIRMED (TMB HR 0.971), R6 CONFIRMED (drug type HR 2.44). The paper's 276-gene DDR list was not retrievable (39-gene proxy fixed before the run). Facts in `results/cbioportal_outcome_ddr_tp53_replay_20261213_facts.md`, with a section labelled post hoc (`sim/cbioportal_outcome_ddr_tp53_posthoc.py`).

## 2026-12-13 — Replay of a recent paper: cell-state changes in the ESCC tumour microenvironment under neoadjuvant therapy, GSE314906 (registered before the run)

*Written by a language model (Claude). Not human-checked. Research only.* Paper: Zhao et al., Nature Communications 2026 (PMID 42768014, doi 10.1038/s41467-026-76959-6). Rules `protocol/TUMOUR-MICROENVIRONMENT-ESCC-CX3CR1-REPLAY-PREREG.md` sha256 `dec1a9d36ba6001d4c87add46d329d5f7dc7775e08853f0187904f53e82695a4`; script `sim/tumour_microenvironment_escc_cx3cr1_replay.py` sha256 `c59340ff0dad39cdf4480ec6b7821ab6086b9a54910fdc23ca11e4fea02ba1ae` (self-test 8/8 on synthetic data; the input file is pinned by sha256 inside the script; launch tested by a dry import in isolated and non-isolated mode). Six claims R1 to R6 on cluster abundance before and after treatment in responders and non-responders (paper's own test: two-sided rank-sum, BH), verdict thresholds and planted-signal feasibility check (3-fold, power at least 0.8) written there; label-permutation control, 2,000 draws, seed 20261213. Looked at before the rule: formats, labels, sample counts (they match the paper: R 22/19, NR 16/13) and, for feasibility only, pre-treatment samples; no pre/post or response contrast. Known in advance: R2 cannot be REFUTED by the rule (CD8_CXCL13 power about 0.69). Not replayed: TCR clonotypes (not deposited), mutations, epithelial groups, viral RNA, expression of chemokines (need the 25 GB h5ad). Command: `python -I -B sim/tumour_microenvironment_escc_cx3cr1_replay.py --run DATA_DIR --out results/tumour_microenvironment_escc_cx3cr1_replay_20261213_result.json`. One run, one analysis.

## 2026-12-13 — Replay of Zhao et al. (ESCC tumour microenvironment, GSE314906), after the run

*Written by a language model (Claude). Not human-checked. Research only.* Run once from the script committed at `06c4291`, no crash, no rule changed, script not edited after the run. **Coding error found after the run, disclosed before any fix:** in the script, `evaluate()` tests `R_significant_in_expected_direction` for R3, which is `None` by construction for a "no change" claim, so the script printed R3 NOT CONFIRMED whatever the data; the written rule (not significant in R and NR, planted power at least 0.8 in R in both directions) was not coded. The self-test did not assert R3. The numbers in the result file are not affected (CD8_CX3CR1: R adjusted p 0.284, NR 0.670, planted power 0.99 in R); the verdict under the rule as written, applied to those numbers, is R3 CONFIRMED, and the facts file reports both. Other verdicts: R1 NOT CONFIRMED (CD8_GZMK adjusted p 0.076), R2 CONFIRMED, R4 CONFIRMED, R5 CONFIRMED, R6 CONFIRMED. Facts: `results/tumour_microenvironment_escc_cx3cr1_replay_20261213_facts.md`.

## 2026-12-13 — Replay of a liquid-biopsy paper: Dama et al., Biomarker Research 2025 (plasma 9-microRNA signature, lung cancer early detection), GSE279209 (registered before the run)

*Written by a language model (Claude). Not human-checked. Research only.* Rules `protocol/LIQUID-BIOPSY-MIRNA-LUNG-REPLAY-PREREG.md` sha256 `e577cc885f8d4470f7fbd8ca07289eca3b1a981c7ef6b07e9143f9a5e52faa26`; script `sim/liquid_biopsy_mirna_lung_replay.py` sha256 `216996190c54584c1f2fe48a37c6ce443bbf6ee760e2421ce2210881eac7fd92` (self-test 11/11 on synthetic data, with the planted-signal and noise-ceiling check run before the thresholds were fixed; the two input tables pinned by sha256 inside the script). Six claims R1 to R6: AUC 0.78 in MUG (R1), 0.75 in HUM as refit and as transfer (R2a, R2b), stage I AUC 0.76 and 0.69 (R3), benign-nodule AUC 0.71 (R4), the authors' optimism-adjusted AUC 0.73 and 0.64 (R5), and specificity against 10,000 detection-matched random 9-miRNA panels plus a 1,000-permutation selection-noise null (R6a, R6b). Before this commit only identifiers, group counts, row names, file formats, the paper text and its supplementary tables were read; no expression value and no AUC was computed on the data. Known before the run: the paper's table S6 fits the model within each centre, so the HUM figure of 0.75 is in-sample; the selection-noise ceiling (mean apparent AUC 0.752 for 9 of 49 selected on permuted labels at 50 versus 150) sits close to the claimed 0.78, so R6b has about 53 % power at a planted apparent AUC of 0.795 and a DANS-LE-BRUIT verdict there is weak evidence. One run, one analysis.

## 2026-12-13 — Replay of a recent paper: second primary breast cancers, DNA methylation and the epiTOC clock, GSE302010 (registered before the run)

*Written by a language model (Claude). Not human-checked. Research only. Committed before the run.* Paper: Sci Rep 2026, PMID 42204273, doi 10.1038/s41598-026-54795-4. Data: GEO GSE302010 (authors' normalised EPIC beta matrix, series matrix, annotation file) plus the public Zhou-lab EPIC manifest and the epiTOC CpG list of the EpiMitClocks package; five input files pinned by sha256 inside the script.
- **Rule.** `protocol/CHROMATIN-METHYLATION-SPBC-REPLAY-PREREG.md` (sha256 `aab9c68243e1f4dec23cb4ca4db750a26da59ab07b69d9e8197acdbf22d6f4d9` at the time of this entry): claims R1 (11,321 DMS with |diff| >= 0.15 and p < 0.05; hypo > hyper; 1,743 after FDR; "not random"), R2 (epiTOC higher in SPBC, P = 0.028, age-adjusted 0.026), R3 (hyper-DMS at high CpG density, hypo-DMS at low density, with a density proxy). Matched random controls: 1,000 within-batch label permutations, 2,000 mean-beta matched probe sets (R3), 2,000 epiTOC-size sets matched on mean beta x density (R2s). Planted-signal feasibility checks F1-F3 inside the script (16-13). Seed 20261213.
- **Script.** `sim/chromatin-methylation-spbc_replay.py`, sha256 `572efed162fb446ab962fe66967ab3842ed6f12e2ee50aefae6c3ce3236649d5`, self-test 13/13 on synthetic data.
- **Read before the rule.** Labels, sample counts, formats, probe ids; one beta row of 5 values was printed by accident (cg07881041). No contrast or count computed. Known before the run: batch is confounded with group (all 13 SPBC on Array 1); GEO titles and the annotation file disagree for one sample; the paper's text and Figure 1 legend differ by 10 DMS.
- **Command.** `python -I -B sim/chromatin-methylation-spbc_replay.py --run DATA_DIR --out results/chromatin-methylation-spbc_replay_20261213_result.json`. One run, one analysis.

## 2026-12-14 — Replay of a recent paper (Loop 1): BRD9 dual MYC/cell-cycle and STAT1/IRF1/PD-L1 programs in colorectal cancer, Qian et al., Clin Transl Med 2026, GSE324386 (registered before the run)

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only. Committed before the run. Feedback read: REV-2026-12-14-04.* Paper: Qian C, Fu G, Fu Y, Li F, Shi X, et al., *Clinical and Translational Medicine* 2026 (Dec 2026), PMID `43159214`, `PMC13850867`, `doi:10.1002/ctm2.70944`. Data: GEO `GSE324386`, `GSE324386_raw_count_matrix.csv.gz` (pinned sha256 `142c712a7dabd2dacc64fe820efc9b2028373132c384bfac76053cc0c6658a5a`, 51,826 genes x 29 MC38 batch1 samples: 4 `BKO`, 18 `WT`, 4 `LKO`, 3 `RKO`).
- **Rule.** `protocol/BRD9-CRC-DUAL-AXIS-REPLAY-PREREG.md` (sha256 `9298e5812f8cf33b165191b75e3507e2bfe579f1e5e702f78fb469b1e15729f1`): claims R0 (`Brd9` knockdown), R1 (MYC/cell-cycle 6-gene directional composite: `-Myc, -Ccnd1, -Cdk4, -Cdk6, +Cdkn1a, +Cdkn1b`), R2 (STAT1/IRF1/PD-L1 3-gene directional composite: `-Stat1, -Irf1, -Cd274`), R3 (combined 9-gene dual-axis composite, excluding `Brd9`), R4 (`Jak1`/`Jak2` stability within `|log2FC| < 0.50` and Welch `p >= 0.05`), R5 (knockout specificity of `BKO` over batch-matched `Limch1`-KO and `Rad51d`-KO on R3). Null controls: exact sample-label permutations (`C(22,4) = 7,315`, `p_floor = 0.000137`; `C(8,4) = 70` and `C(7,4) = 35` for R5) plus 2,000 expression-matched random gene panels (seed `20261214`). WT-only pre-run feasibility (`IM-01`) and control-ceiling (`IM-02`) check run on `WT_1..WT_18` only: at planted `log2FC = 0.50`, conjunction power is `1.000` (R1), `0.983` (R2), `1.000` (R3); null conjunction rate `0.017–0.060`.
- **Script.** `sim/brd9_crc_dual_axis_replay.py` (sha256 `a4c5fa0ca18e39a2a5c13d08974b179becadf8dc6dfb6ecbbbd5fc992f04e919`), self-test `25/25` asserting every claim ID (`R0`–`R5`) and every verdict word (`IM-03`).
- **Read before the rule.** GEO GSM titles/characteristics, CSV header, row count, presence of the 14 gene IDs, and WT-only (`WT_1..WT_18`) expression/feasibility check. No `BKO`, `LKO`, or `RKO` value was read before this commit. Known before the run: `Limch1` is essentially unexpressed in WT (`mean log2(CPM+1) = 0.040`).
- **Command.** `uv run --project aureliadb python -I -B sim/brd9_crc_dual_axis_replay.py --run DATA_DIR --out results/brd9_crc_dual_axis_replay_20261214_result.json`. One run, one analysis.

## 2026-12-14 — Replay of Qian et al. 2026 (BRD9 dual MYC/STAT1 programs in CRC, GSE324386), after the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* Run once from the script committed at `ae238c9` (`sim/brd9_crc_dual_axis_replay.py`, sha256 unchanged, no crash, no rule changed). Verdicts: **R0 CONFIRMED** (`Brd9` `log2FC = -1.0504`, exact `p = 0.000137`), **R1 NOT CONFIRMED** (MYC/cell-cycle composite `+0.2728`, exact `p = 0.006152`, matched panels `p = 0.1344`; `Cdk4 -0.7121` BH `q = 0.00685` and `Cdkn1b +0.8512` `p = 0.0214` hold while `Myc +0.2244` does not decrease), **R2 NOT CONFIRMED** (STAT1/IRF1/PD-L1 composite `+0.0715`, exact `p = 0.2872`, matched panels `p = 0.4113`; `Cd274 +0.2453`), **R3 NOT CONFIRMED** (combined 9-gene composite `+0.2057`, exact `p = 0.013671`, matched panels `p = 0.1629`), **R4 NOT CONFIRMED** (`Jak1 +0.1508` stable, `Jak2 +0.8017` Welch `p = 0.001416`), **R5 CONFIRMED** (`BKO +0.2057` > `LKO -0.0091` exact `p = 0.014286` and `RKO -0.0273` exact `p = 0.028571`). Facts: `results/brd9_crc_dual_axis_replay_20261214_facts.md`.

## 2026-12-14 — Replay of a recent paper (Loop 2): longitudinal blood gene expression under immune checkpoint blockade in metastatic NSCLC, Lusky et al., Transl Lung Cancer Res 2026, GSE305086 (registered before the run)

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only. Committed before the run. Feedback read: REV-2026-12-14-04.* Paper: Lusky F, Elshiaty M, Shi S, Gaissmaier L, Sakellariou A, Janke F, et al., *Translational Lung Cancer Research* 2026 (Nov 25, 2026; 15(11):347), PMID `43141254`, `PMC13834787`, `doi:10.21037/tlcr-2026-1065`. Data: GEO `GSE305086` (Affymetrix HG-U133 Plus 2.0, `GPL570`, 173 human blood samples: `1LIO` 29 pairs, `CHTIO` 22 pairs, `2LIO` 25 pairs, `control group` 21 age-matched healthy donors; three input files pinned by sha256 inside the script).
- **Rule.** `protocol/NSCLC-BLOOD-ICB-REPLAY-PREREG.md` (sha256 `eae13cf2288809bf235b94c93470ff893ac8e6c827a89f1df0db124f7795d0da`): claims R1 (baseline 1L NSCLC vs controls depression across 10 mapped immunological genes), R2 (Table 3 global baseline deregulation asymmetry `n_up > n_down` and `>= 5,000` probes at BH `FDR < 0.10`), R3a (`1LIO` 4C vs BL increase), R3b (`CHTIO` 4C vs BL decrease), R3c (`1LIO` vs `CHTIO` longitudinal interaction), R4 (`2LIO` 4C vs BL increase), R5 (Table 3 longitudinal quiescence across all `26,452` probes). Dual-null controls (carrying Loop 1's lesson): `2,000` unpaired/paired patient sign-flip permutations + `2,000` expression-matched random 10-gene panels (`seed = 20261214`), plus `100` global label permutations for R2. Control-only pre-run pilot (`n = 21` healthy donors, zero patient values read): caught `28.7%` panel-only null inflation from blood lymphocyte co-expression, while the conjunction full rule stays calibrated at `0.057` with `0.993` power at planted `0.40`.
- **Script.** `sim/nsclc_blood_icb_replay.py` (sha256 `55e8181c7970cc82c82e228ce5a1467cc34125363a4b70c1f61cf2b27129e5e6`), self-test `29/29` asserting every claim ID (`R1, R2, R3a, R3b, R3c, R4, R5`) and every verdict word (`IM-03`).
- **Read before the rule.** GEO series metadata (groups, pairing counts), CSV header/delimiter/row count, `GPL570` probe-to-symbol mapping (`10/12` named genes mapped; `FOXP3` and `TBX21` absent from the 26,452-probe matrix), and control-only (`R*`) feasibility pilot. No patient (`1LIO`, `CHTIO`, `2LIO`) value was read before this commit.
- **Command.** `uv run --project aureliadb python -I -B sim/nsclc_blood_icb_replay.py --run DATA_DIR --out results/nsclc_blood_icb_replay_20261214_result.json`. One run, one analysis.

## 2026-12-14 — Pre-analysis parser amendment for Loop 2 (GSE305086, before any statistic was computed)

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* On the first launch of `sim/nsclc_blood_icb_replay.py` (commit `cc81e56`), CSV parsing raised `ValueError: could not convert string to float: ''` before any expression contrast or statistical test was computed: the final line of `GSE305086_Expression_matrix_final.csv.gz` (row 26,453, probe `217164_at`) has 77 empty trailing fields out of 173 columns (the other 26,451 rows are complete). Updated `load_real_data()` to drop rows with empty numeric fields and record `dropped_incomplete_probes` in the JSON output; no rule, gene list, threshold, or statistical test changed (direction of change: neutral; removes 1 truncated probe of 26,452). Re-committed with passing self-test (`29/29`) before launching the run.

## 2026-12-14 — Replay of Lusky et al. 2026 (NSCLC blood ICB transcriptomics, GSE305086), after the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* Run once from the script committed at `063782d` (`sim/nsclc_blood_icb_replay.py`, sha256 unchanged, no crash, no rule changed; 1 truncated final probe row `217164_at` dropped as pre-specified, `26,451` complete probes analysed). Verdicts: **R1 CONFIRMED** (baseline 1L NSCLC vs controls 10-gene immune depression composite `+0.5996`, `8/10` lower, label perm `p = 0.000500`, matched random panels `p = 0.000500`; `CD247 -1.45`, `PRF1 -1.42`, `GATA3 -1.08`, `GZMB -1.08`, `FASLG -0.67`), **R2 CONFIRMED** (`19,867 / 26,451` probes at BH `FDR < 0.10`: `12,405` up vs `7,462` down, `62.44%` up, global perm `p = 0.009901`), **R3a CONFIRMED** (`1LIO` `4C - BL` `10/10` genes increase, composite `+0.2498`, paired sign-flip `p = 0.000500`, matched random panels `p = 0.003998`; `PRF1 +0.606`, `CD247 +0.537`, `FASLG +0.419`), **R3b REFUTED** (`CHTIO` moves up `+0.0862` instead of down; `7/10` increase, paired sign-flip `p = 0.9600`), **R3c NOT CONFIRMED** (`1LIO - CHTIO = +0.1636`, arm perm `p = 0.0175`, matched panels `p = 0.2294`), **R4 NOT CONFIRMED** (`2LIO +0.1899`, paired sign-flip `p = 0.000500`, matched panels `p = 0.1294`, `PDCD1 -0.217` `q = 0.00107`), **R5 REFUTED** (paired Wilcoxon BH `FDR < 0.10` yields `11,136` [`1LIO`], `13,667` [`CHTIO`], and `14,287` [`2LIO`] probes vs Table 3's `0 / 1 / 1`). Facts: `results/nsclc_blood_icb_replay_20261214_facts.md`.

## 2026-12-14 — Replay of a recent paper (Loop 3): pharmacological MBD2 inhibition (KCC-07) versus genetic siMbd2 knockdown in breast cancer, Mahmood, Szyf, Rabbani et al., Transl Oncol 2026, GSE317591 (registered before the run)

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only. Committed before the run. Feedback read: REV-2026-12-14-07.* Paper: Mahmood N, Dumas O, Arakelian A, Szyf M, Rabbani SA, *Translational Oncology* 2026 (Dec 2, 2026; 103137), PMID `43125741`, `PMC13852938`, `doi:10.1016/j.tranon.2026.103137`. Data: GEO `GSE317591`, `GSE317591_Genes.RawCounts.csv.gz` (sha256 `57f4ca726716c8eca9e2ccdf518b6474e33e16c2c0495bf84af57425576a90e1`, `55,335` rows × `12` libraries in `PyMT-R221A`: 3 DMSO, 3 KCC-07, 3 Scramble, 3 siMbd2).
- **`IM-07` full-file completeness preflight**: parsed all `55,335` rows × `12` numeric columns (`0` bad/empty rows) before writing the rule.
- **Rule.** `protocol/MBD2-KCC07-BREAST-REPLAY-PREREG.md` (sha256 `e329448f34097a24e2f39c1793e5e6d899b93df60e4bcd547bbd8d56675d83d9`): claims R0 (`siMbd2` knockdown of `Mbd2` and `Plau`), R1 (`KCC-07` net upregulation asymmetry, Fig. 2B), R2 (`KCC-07` 7-gene marker composite `+Polk, +Cdk18, +Plk3, +Xdh, +Cnnm2, +Mx2, -Postn` vs 2,000 matched random panels and exact `C(6,3)=20` permutations with disclosed `p_floor = 0.0500`), R3 (`siMbd2` opposite downregulation asymmetry, Fig. 5C), R4a (continuous genome-wide Spearman divergence between `KCC-07` and `siMbd2`), R4b (Fig. 5D 5-gene exact directional pattern). Control-only pre-run check (`18` balanced mixed-control splits, zero treatment values read): null DEG ceiling = `0.0` (max `0`); R2 marker panel null pass rate = `0.000`, planted `0.50` power = `1.000`.
- **Script.** `sim/mbd2_kcc07_breast_replay.py` (sha256 `ac5728881bb2ed736b3f876ccdd2365f46fa5edf6c7c4706b9f8090e3ce3b3f1`), self-test `22/22` asserting every claim ID (`R0, R1, R2, R3, R4a, R4b`) and every verdict word (`IM-03`).
- **Command.** `uv run --project aureliadb python -I -B sim/mbd2_kcc07_breast_replay.py --run DATA_DIR --out results/mbd2_kcc07_breast_replay_20261214_result.json`. One run, one analysis.

## 2026-12-14 — Replay of Mahmood et al. 2026 (MBD2 inhibitor KCC-07 vs siMbd2, GSE317591), after the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* Run once from the script committed at `f1243c0` (`sim/mbd2_kcc07_breast_replay.py`, sha256 unchanged, zero parse errors under `IM-07`, no rule changed). Verdicts: **R0 CONFIRMED** (`Mbd2` rank #1 genome-wide, `log2FC = -1.1446`, `mod_q = 0.00668`; `Plau -0.6489`, `mod_p = 0.00443`), **R1 NOT CONFIRMED** (`41` up vs `16` down = `71.93%` up matching paper's `69.8%`, binomial `p = 0.00126`, but `n_deg = 57 < 200` under conservative `log2(CPM+1)` moderated-t), **R2 CONFIRMED** (7-gene `KCC-07` marker composite `+0.9591`, `7/7` direction-matched, matched random panels `p = 0.000500`, exact `C(6,3)` `p = 0.0500`; `Postn -2.759` `q = 0.040`, `Plk3 +1.143`), **R3 NOT CONFIRMED** (`siMbd2` `20` down vs `18` up = `52.63%`, `p = 0.871`), **R4a CONFIRMED** (continuous genome-wide `KCC-07` vs `siMbd2` Spearman `rho = +0.0459`, Pearson `r = +0.0628`, `0` shared DEGs), **R4b CONFIRMED** (`5/5` Fig. 5D directional pattern exact match). Facts: `results/mbd2_kcc07_breast_replay_20261214_facts.md`.

## 2026-12-14 — Replay of a recent paper (Loop 4): MHC-I loss, Wnt divergence, and cICB CD8+ T-cell licensing in MMRd colorectal cancer, Requesens et al., EMBO Mol Med 2026, GSE330748 (registered before the run)

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only. Committed before the run. Feedback read: REV-2026-12-14-07.* Paper: Requesens M, Gneo L, Tomasevic T, van Rooij N, Plat A, et al., *EMBO Molecular Medicine* 2026 (Dec 2026), PMID `42934339`, `PMC13845092`, `doi:10.1038/s44321-026-00538-x`. Data: GEO `GSE330748`, `GSE330748_gene_counts.tsv.gz` (sha256 `fd593cbb52deefad4cc64d593120e1f13c08a23487e56c027b4e0f9af447c878`) and `GSE330748_series_matrix.txt.gz` (sha256 `809299b2c1fbe25bc23eb4e53d1629e687b37e140b04fc366864dc77f84af26e`): `54,035` genes × `28` murine RNA-seq libraries (`5` MMRd normal, `7` MMRd polyps/tumours, `4` MMRp normal, `4` MMRp polyps, `4` CT26 `Mlh1-KO B2m-KO` cICB, `4` Isotype CTRL).
- **`IM-07` full-file completeness preflight**: parsed all `54,035` rows × `28` numeric columns (`0` bad/empty rows) before writing the rule.
- **Rule.** `protocol/MMRD-MHCI-CICB-CRC-REPLAY-PREREG.md` (sha256 `28b748b424052b3446e455e4630c9e1d22c3e93b60c7a9335d10b96a255f052b`): claims R0 (`Mlh1` deletion in normal intestine), R1a & R1b (8-gene MHC-I antigen-presentation downregulation in MMRd and MMRp lesions vs normal), R2a & R2b (9-gene Wnt upregulation in MMRp and mouse-paired `MMRp - MMRd` differential activation), R3a (6-gene cytotoxic CD8+ surge & `min(Cd8a, Cd8b1) > Cd4 > 0.50` hierarchy under cICB in CT26 `MHC-IKO`), R3b (4-gene γδ-TCR unchanged under cICB). Dual-null controls: exact sample/mouse permutations (`C(9,5)=126`, `C(12,7)=792`, `C(8,4)=70`, `C(9,4)=126`) + `2,000` expression-matched random panels (`seed = 20261214`). Normal-intestine-only pre-run check (`9` normal samples, zero tumour/polyp/cICB values read) caught `31.2%`/`37.6%` matched-panel-only null inflation (motivating dual-null conjunction, `4.8%` null rate) and disclosed `< 0.80` unpaired power at `1.0 log2FC` (`0.40`/`0.27`), gating `REFUTED` vs `INCONCLUSIVE`.
- **Script.** `sim/mmrd_mhci_cicb_crc_replay.py` (sha256 `3b1c031fc68e5b9128f381498c8e8d939ce9804d4e498cb67e1cb20c0dead173`), self-test `27/27` asserting every claim ID (`R0, R1a, R1b, R2a, R2b, R3a, R3b`) and every verdict word (`IM-03`).
- **Command.** `uv run --project aureliadb python -I -B sim/mmrd_mhci_cicb_crc_replay.py --run DATA_DIR --out results/mmrd_mhci_cicb_crc_replay_20261214_result.json`. One run, one analysis.

## 2026-12-14 — Replay of Requesens et al. 2026 (MMRd MHC-I loss & cICB CD8 licensing in CRC, GSE330748), after the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* Run once from the script committed at `72627a7` (`sim/mmrd_mhci_cicb_crc_replay.py`, sha256 unchanged, zero parse errors under `IM-07`, no rule changed). Verdicts: **R0 CONFIRMED** (`Mlh1` `log2FC = -0.7374`, exact `p = 0.02381`, Welch `p = 0.0197`), **R1a NOT CONFIRMED** (MMRd bulk MHC-I composite `+0.2827`, exact `p = 0.237`, panels `p = 0.224`; `B2m -1.287`), **R1b NOT CONFIRMED** (MMRp MHC-I `8/8` down, composite `+0.8934`, matched panels `p = 0.00400`, exact `C(8,4)` `p = 0.05714`), **R2a CONFIRMED** (MMRp Wnt `9/9` up, composite `+2.3797`, exact `p = 0.01429`, matched panels `p = 0.000500`), **R2b NOT CONFIRMED** (mouse-paired Wnt `MMRp +2.380` vs `MMRd +0.492`, `delta = +1.8878`, matched panels `p = 0.000500`, exact mouse perm `p = 0.05556`), **R3a CONFIRMED** (CT26 `MHC-IKO` cICB vs Isotype `6/6` cytotoxic CD8+ surge, composite `+2.3890`, exact `p = 0.01429`, matched panels `p = 0.000500`; `Cd8a +3.827`, `Cd8b1 +3.196` > `Cd4 +1.774` `p = 0.00097`), **R3b NOT CONFIRMED** (γδ-TCR composite `+0.3721`, small relative to `Cd4`/`Cd8a` but exact two-sided `p = 0.02857`). Facts: `results/mmrd_mhci_cicb_crc_replay_20261214_facts.md`.

## 2026-12-17 — Replay of a recent paper (Loop 11): ADRN/MES cell-state plasticity, DNMT1 inhibition (GSK-3484862), and cGAS-STING (diABZI) competence in neuroblastoma, Di Giulio et al., EMBO Rep 2026, GSE316865 (registered before the run)

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only. Committed before the run. Feedback read: REV-2026-12-14-07.* Paper: Di Giulio S, Schirano R, Salerno D, Manfredi C, Sibilio P, ..., Thiele CJ, Veschi V, Giannini G (32 authors), *EMBO Reports* 2026 (2026-12-05), PMID `43143519`, `doi:10.1038/s44319-026-01001-1`. Data: GEO `GSE316865` (`PRJNA1405377`, public 2026-12-11), `GSE316865_raw_counts.txt.gz` (sha256 `cc715017eba72fecb1e0d730b19f2b53b32b93a1654b29cf100c09a50dad8939`), `GSE316865_series_matrix.txt.gz` (sha256 `a10b62e8df438ba5e52e5b5e0f65da4d93599155caeb684afba6f34043c6defc`), and `hgnc_complete_set.txt` (sha256 `40c6b8be5076a51627fad2ce94a7d3b454d02eeae29a235548b1d73834bca4ea`): `62,330` Ensembl gene rows × `40` human neuroblastoma RNA-seq libraries (`10` arms × `4` biological replicates: `LAN-1`, parental `SK-N-SH`, and isogenic `SK-N-MYC`; `diABZI`, `STING1` transfection, and `GSK-3484862` DNMT1 inhibition).
- **`IM-07` full-file completeness preflight**: parsed all `62,330` rows × `40` columns (`2,493,200` integer cells) with `0` bad/empty rows, `0` duplicates, `0` fractional/negative values, and exact 1:1 library-name bijection; `19,205` HGNC-approved protein-coding genes (`13,231` pooled mean CPM >= 1.0); `SYCP1` (`CTA_DEMETH_8`) disclosed label-blind as `0` counts across all 40 samples.
- **Rule.** `protocol/NB-STING-PLASTICITY-REPLAY-PREREG.md` (sha256 `7064976df4748ab5239272cfb0915c65ae4537dcf4df1173e49a2e44a5697e05`): 10 pre-registered claims (`R0a, R0b, R0c, R1, R2, R3, R4a, R4b, R5, R6`). Dual-null controls: exact permutations (`C(8,4) = 70`, `p_floor = 0.014286`; `2x2` within-stratum `4,900`, `p_floor = 0.000204`) + `2,000` expression-matched protein-coding random panels (`seed = 20261217`, `p_floor = 0.000500`), plus `HK_NEG_10`, `WRONG_OBJECT_10`, and genome-wide shifts. Blind calibration on `54` within-arm balanced DMSO splits gave `0.00` mean / `0` max DEGs and `0.000` null FPR / `1.000` power at `thr + 0.25` across all 5 primary panels.
- **Script.** `sim/nb_sting_plasticity_replay.py` (sha256 `bb0421d290466d247cf01b3c629df56af3e9670089f60830056a835c7efdda55`), `--selftest` `180/180` checks covering `10/10` claim IDs and `4/4` verdict words (`IM-03`).
- **Command.** `uv run --project aureliadb python -I -B sim/nb_sting_plasticity_replay.py --run DATA_DIR --out results/nb_sting_plasticity_replay_20261217_result.json`. One run, one analysis.

## 2026-12-17 — Replay of Di Giulio et al. 2026 (ADRN/MES plasticity, DNMT1 inhibition, and cGAS-STING competence in neuroblastoma, GSE316865), after the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* Run once from the frozen script committed at `73f6402c2189388d38036fee61d3d0b4df187a8c` (`sim/nb_sting_plasticity_replay.py`, sha256 `bb0421d290466d247cf01b3c629df56af3e9670089f60830056a835c7efdda55` unchanged, all 3 input SHA-256s verified, `0` parse errors under `IM-07`, no rule changed). Verdicts (`9/10 CONFIRMED`, `1/10 NOT CONFIRMED`, `0 REFUTED`, `0 INCONCLUSIVE`): **R0a CONFIRMED** (`STING1` `S3-S1 +7.988`, `q=3.33e-13`; `MYCN` `S7-S5 +8.287`, `q=1.11e-16`), **R0b CONFIRMED** (`MES_MINUS_ADRN_20` `S5-S1 +8.5627`, `S5-S7 +6.7692`, both `p_exact=0.01429, p_panel=0.0005`), **R0c CONFIRMED** (`CTA_DEMETH_8` `S9-S7 +1.8362`, `p_exact=0.01429, p_panel=0.0005`), **R1 CONFIRMED** (`STING1` `S5-S1 +5.616`, `S5-S7 +4.980`; `PROXIMAL_STING_2 +2.6924/+2.4696`; caveat: `CGAS` near zero and opposite `-0.23/-0.04`), **R2 CONFIRMED** (`ISG_IFN_12` `S6-S5 +4.1431` vs `S2-S1 -0.0033`, `S8-S7 +0.0019`; `int_LAN1 +4.1464`, `p_exact=0.00612, p_panel=0.0005`; `int_MYC +4.1412`, `p_exact=0.00755, p_panel=0.0005`), **R3 NOT CONFIRMED** (partial rescue, not strict refractoriness: `LAN-1 STING+` `S4-S3 +1.3832`, `33.4%` of `SK-N-SH`, `p_exact=0.01429, p_panel=0.0005`, `17 up / 0 down` DEGs, tonic `S3-S1 +0.0342`, `SH - LAN1+ = +2.7599`, `p_exact=0.04388, p_panel=0.0005`; exploratory split shows `ISG15 +4.14` and `IFIT1 +3.84` induced while `STAT1/STAT2/IRF7/OAS1/RSAD2/CCL5/CXCL10` stay flat), **R4a CONFIRMED** (`STING1` `S9-S7 +2.180`, `q=9.42e-10`; `MYCN -0.01`; `MES-ADRN +0.8074`), **R4b CONFIRMED** (`ISG_IFN_12` `S10-S9 +4.3921`, `int_GSK +4.3903`, `106.0%` of `SK-N-SH`, `p_exact=0.00755, p_panel=0.0005`; basal `S9-S7 +0.2899` not panel-specific `p_panel=0.2279`), **R5 CONFIRMED** (`MHCI_APM_6` `S6-S5 +1.3096`, `int +1.3178/+1.2270`, `S9-S7 +1.1661`, `S10-S9 +1.0858`), **R6 CONFIRMED** (frozen `STROMA_6` tracks tumor-intrinsic MES in pure tumor cells with 0 CAFs: `S5-S1 +7.3039`, `S5-S7 +4.3911`). Facts: `results/nb_sting_plasticity_replay_20261217_facts.md`.

## 2026-12-18 — External result recorded: JEPA-BioLM Amendment B2 (HiveMind PR #1194, 36 Oncology tasks, NOT_MET / FAIL)

*Recorded by a language model (Antigravity / Gemini). Not human-checked. Research only. Feedback read: REV-2026-12-14-07.* External run executed and judged by HiveMind (`PR #1194`, merge `ff2c61e4`, commit `f2c4e49f`, pre-registration lock `c8f075e9`, merged `2026-12-18T05:19:01Z`; T4 run `2026-12-17 18:12–22:55 Paris`) on the 36 post-`d3e0aeb` Oncology Loops 1–10 tasks (`tasks_sha256 = c3d6ea49770c994c1d6215a44e1ccf27958436c5dce22a94b5c420d0b6fcc3eb`, `12/12/12`). Iteration 1 scored `62.11` on the 12 validation tasks vs `65.56` for the start checkpoint `jepa_bio_v2_7b_p0.pt` (`9,952.3` GPU-s; `zero_forget_ok = true`; iteration 2 stopped at the `9,000` GPU-s cap; total training `14,682.0` GPU-s). Iteration 0 was retained (max weight difference `1.5e-8`). The single 5-seed rescore on the 8 historical bio tasks (`2,293.0 s`) scored **`85.73`** (`80.98–89.73`, `RankMe = 54.619`, `22/22` local checks), below the pre-registered `>= 89.0` gate (and legacy JSON field `target_mean_ge = 94.0`): verdict **`NOT_MET`** (recorded here as **`FAIL`**), not promoted, no re-run with other seeds. Facts: `results/jepa_biolm_b2_external_20261218_facts.md`. Registry row `nbi_bio_b2_pending` updated to `nbi_bio_b2_external` (`FAIL`), and ingested into `AureliaDB` (`349 -> 350`).

## 2026-12-18 — Loop 12: Frustrated-Optimality to Protein Local-Frustration Bridge across 30 X-Ray PDB Structures (registered before the run)

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only. Committed before the run. Feedback read: REV-2026-12-14-07.* Source memo: *"Optimisation frustrée et biologie : protéines et capsides de virus"* (SocrateAI Lab, 2026-12-17, v1; model-drafted, not human-checked), evaluated against `xaviercallens/SocrateAI-Scientific-FrustratedOptimality@35144c80fd24` and `xaviercallens/SocrateAI-Scientific-FrustratedMatter@1e6c44f3f5fb` (disclosing honestly that neither companion repo contained a 3D finite Cα point-cloud index prior to this commit; `G_dZeta12_ns`, `G_Q6def_ns`, `G_dualscale_ns`, and `G_Zraw_neg` are explicit Tier C/X finite-cloud adaptations). Oracle: official Python `frustratometer 0.3.2` (AWSEM-2015, Bueno & Jaafari, Wolynes group; Parra *et al.*, *NAR* 2016, `doi:10.1093/nar/gkw304`), isolated-chain mode (`burial_in_context=False`).
- **`IM-07` blind preflight:** `30` distinct high-resolution X-ray PDB chains (`1.13–2.20` Å, `4,375` residues, `56 <= N <= 274`, `10` classic + `10` *Homo sapiens* oncology + `10` *Homo sapiens* epigenetic regulators; `1UBQ` and `4ZKQ` excluded as calibration/RAM checks), `0/30` engineered mutations, `0` missing CA/CB, `0` non-standard/MSE residues, `26/30` zero-gap (`4` oncology chains with 1 internal gap disclosed), max pairwise `SequenceMatcher` ratio `0.336` across `435` pairs, `17` co-crystallized ligand/peptide/DNA complexes (`331` binding-site residues at `<= 4.0` Å heavy atom) for `H6a`, `11/11` canonical hotspot residues verified by AA identity for `H6b`. Zero frustration or geometry correlation inspected before this commit.
- **Rule.** `protocol/FRUSTRATED-PROTEIN-GEOMETRY-PREREG.md` (sha256 `dc960007f0313488815e46bd246451c0e31852f6af74ea19ff3c5eec09ae2ed1`): `13` pre-registered claims (`H0a, H0b, H1a–H1d, H2a, H2b, H3, H4, H5, H6a, H6b`), testing the memo's `rho >= 0.30` gate against plain burial baselines (`B_negZ10`, `B_negZ8`, `B_rmean12`, `B_negRho`, `B_dist_cent`, `B_HSE_asym`), 4- and 5-covariate burial-residualized partial Spearman (plus 19 AA-identity dummies and `Z_10`-quartile permutations `B = 1,000`), `50`-draw (`SR`) / `10`-draw (`mut`) composition-preserving shuffled-sequence decoys, wrong-object coordinate shuffles (`B = 50`), all 7 AWSEM readouts (`L_sr_elec`, `L_sr_noelec`, `L_mut_noelec`, `L_mut_hf_frac`, `L_mut_elec`, `L_cfg_noelec`, `L_cfg_hf_frac`), and `Z_10`-matched (`|ΔZ_10| <= 2`, `B = 2,000`) binding-site/hotspot contrasts.
- **Script.** `sim/frustrated_protein_geometry_replay.py` (sha256 `05c93b0546687e1edc21af28cbe12a69b5786673b3d8663d980c8dcd53ba0681`), `--selftest` `81/81` checks (`13/13` claim IDs, `4/4` verdict words under `IM-03`).
- **Command.** `PYTHONHASHSEED=0 python3 -W ignore sim/frustrated_protein_geometry_replay.py --run PDB_DIR --out results/frustrated_protein_geometry_20261218_result.json --facts results/frustrated_protein_geometry_20261218_facts.md`. One run, one analysis.

## 2026-12-18 — Loop 12: Frustrated-Optimality to Protein Local-Frustration Bridge (30 PDB chains), after the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* Run once from the frozen script committed at `6b134c168fb33608643df1cd282a9b71af7ff8ed` (`sim/frustrated_protein_geometry_replay.py`, sha256 `05c93b0546687e1edc21af28cbe12a69b5786673b3d8663d980c8dcd53ba0681` unchanged, `30/30` PDB SHA-256s verified, `0` parse/completeness errors, `4,375` residues, runtime `596.45 s`). Operational & independent Goldfish-audit notes (`447/447` recomputed JSON values matched, `13/13` verdicts match prereg): (1) the shell wrapper exited `-1` right at the `600 s` cap immediately after both `result.json` (`357,477` bytes) and `facts.md` (`27,761` bytes) were completely written and internally asserted; `--verify-facts` confirmed byte-for-byte JSON-to-Markdown parity (`VERIFY_FACTS: PASS`), while `results/frustrated_protein_geometry_20261218_log.txt` stops at `[29/30] 1O9S_A` (missing 15 trailing stdout lines: `[30/30] 3GLR_A`, `RUN COMPLETE`, and 13 verdict lines) and is preserved verbatim without editing; (2) `Wilcoxon p = 0` in rounded 6-decimal output means `< 5e-7`, equaling exact two-sided `2 * 2^-30 = 1.863e-09` only when `30/30` (or `0/30`) chains share the same sign (`14/15` such rows in `facts.md` H1), whereas `G_dZeta12_ns4` (`27/30 > 0`) satisfies `2.608e-08 <= p < 5e-7` (`24` `raw_spearman` entries in `result.json` with `n_gt_0` not in `{0, 30}` round to `0.0`); (3) `stratified_perm_spearman` (`replay.py:406-407`) computes `p_two` without centering around the conditional null mean `E[rho | Z_10-quartile]` — it affects **none** of the 13 verdicts, but the rightmost diagnostic column `Z10-quart perm p<0.05 (two-sided)` in `facts.md:81-98` must not be interpreted as a calibrated two-sided test; (4) `facts.md:30,31,33` contain unescaped `|` pipes in the verdict table, `L81` `5 burial` denotes `5` covariates total (`4` CA + `rho_r`), `L43` permutes precomputed `geom[gk]` vectors, `z_matched_site_contrast` draws with replacement without adjusting for adjacent-residue autocorrelation on `H6b`, `aggregate_contact_frustration` uses array-index `|i-j| >= 2` vs PDB `resnum` at the 1 gap boundary on 4 gapped oncology chains, `min_sequence_separation_electrostatics` remains at AWSEM default `1`, and `H2a` picks best plain baseline in-sample on the same 30 chains. Verdicts (`2/13 CONFIRMED`, `11/13 NOT CONFIRMED`, `0 REFUTED`, `0 INCONCLUSIVE`): **H0a CONFIRMED** (`30/30` SHA/complete, `N=4,375`), **H0b NOT CONFIRMED** (`29/30` native `<` all 50 shuffled decoys; sole outlier `4MN3_A` `CBX7` `N=56` isolated from synthetic chromodomain-antagonist peptide chain B `ACE-F-A-Y-M3L-S-NH2`, `Z=1.13`, `25.0%` SR HF; canonical median SR HF `11.16%`, MF `40.08%`, mut HF `11.21%`, MF `38.72%`), **H1a–H1d NOT CONFIRMED** (memo `< +0.30` kill criterion fired on default `L_sr_elec`: `G_Zraw_neg +0.2127`, `G_dZeta12_ns +0.2527` [95% CI `+0.1979..+0.2747`, `30/30 > 0`], `G_Q6def_ns +0.0355` [`p=0.096`], `G_dualscale_ns +0.2334`; on secondary `L_mut_noelec`, raw `G_Zraw_neg +0.3199`, `G_dZeta12_ns +0.3012`, `G_dualscale_ns +0.3005` barely exceed `+0.30` yet lose to plain `B_negZ10 +0.3782`), **H2a NOT CONFIRMED** (best plain CA baseline `B_negZ10 +0.2529` matches/beats `G_dZeta12_ns` `Δ|ρ| = -0.0042` [`14/30` wins, worst `2OCJ_A` `-0.1781`] and beats `G_Q6def_ns` `30/30` [`Δ|ρ| = -0.1672`]), **H2b NOT CONFIRMED** (5-burial partial `rho` collapses to `+0.0818` [`G_dZeta12_ns`] / `+0.0253` [`G_Q6def_ns`], and adding 19 AA-identity dummies drops them to **`+0.0010`** / `+0.0275`; `L_mut_noelec` drops to `+0.0647` / `-0.0314`; across all 3 geometric indices and 4 reported outcomes, full-AA partial medians span `-0.0719` to `+0.0681`), **H3 CONFIRMED** (native minus 50-shuffle `rho` = `+0.2448` [`30/30`] for `G_dZeta12_ns`, matched by plain `B_negZ10 +0.2477` [`30/30`], showing the raw gradient is genuine evolved core-vs-surface hydrophobic sorting, not a zeta-specific geometric effect), **H4 NOT CONFIRMED** (`L_cfg_noelec` weaker than `L_sr_elec`, `G_dZeta12_ns Δ|ρ| = -0.1341`, `G_Q6def_ns -0.0322`), **H5 NOT CONFIRMED** (KW `p >= 0.288` on primary 4-metric gate; exploratory SR HF% outside gate `8.43 / 11.77 / 13.50`, `p=0.0223 > 0.01`, non-significant), **H6a NOT CONFIRMED** (`17` complexes `Z_10`-matched `L_sr_elec +0.0369`, `G_dZeta12_ns -0.0497` [CI `-0.1622..-0.0187`, `4/17 > 0`, `p_boot=0.0162`, `p_W=0.0505`]; exploratory split shows polar/DNA/GDP pockets `KRAS/MBD2/UHRF1/STING1/SETD7 > 0` vs hydrophobic grooves `MDM2/BRD9/BCL2/Myoglobin/CBX7 < 0`, with `UHRF1 p=0.0625` and `STING1 L_sr p=0.159, L_mut -0.171` NS), **H6b NOT CONFIRMED** (`11` hotspots `L_sr_elec +0.3564 p=0.197`, `L_mut_noelec +0.5493 p=0.032`, `G_dZeta12_ns` raw within-chain z `9/11` negative [mean `-0.4557`] and `Z_10`-matched delta `-0.2858 p=0.0530`). Results commit: `e1463f3`. Facts: `results/frustrated_protein_geometry_20261218_facts.md`. Cross-repo synthesis: `docs/FRUSTRATED-OPTIMALITY-BIO-BRIDGE-2026-12.md`.

## 2026-12-20 — Loop 13: Randomized Phase 2 Metastatic NSCLC Trial of Pembrolizumab +/- Vorinostat (`GSE343570` / `NCT02638090`), before the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only. Committed before the run. Feedback read: REV-2026-12-14-07.* Source dataset: NCBI GEO `GSE343570` (*"Pembrolizumab with or without vorinostat in first-line metastatic non-small cell lung cancer: a randomized phase 2 trial"*, Moffitt Cancer Center, Saltos, Yu, Beg, Prabhakaran *et al.*, released `2026-09-22`; companion Zenodo `10.5281/zenodo.22944774` & `10.5281/zenodo.23048035`; ClinicalTrials.gov `NCT02638090` posted endpoints: Arm A Pembrolizumab ORR `28%`, median PFS `4.5` mo [`2.1–9.3`]; Arm B Pembrolizumab + Vorinostat ORR `41%`, median PFS `4.3` mo [`2.8–9.4`]; prior Phase I/Ib Gray *et al.* *Clin. Cancer Res.* 2019 `PMID:31409616`).
- **`IM-07` blind preflight (zero numeric expression counts read):** `GSE343570_batch01.rsem.count.txt.gz` (`3,526,982` B, SHA-256 `086131c655d60546e3a307ace98eb249b6fc37ee4ae8f01811b9b859ae39655d`), `60,627` rows × `67` libraries, `67/67` exact GSM↔column match, `45` unique patients (`21` paired Pre→On: `10` Arm A, `11` Arm B; `17` same-anatomic-site pairs: `8` Arm A, `9` Arm B; `33` unique Pre-Tx [`15 PR` vs `18 SD+PD`], `33` unique On-Tx [`10 PR` vs `23 SD+PD`] after patient-level averaging of `P125`'s two Cycle-1 lung biopsies), `100%` symbol presence with `0` duplicates across all `10` frozen panels (`LICENSE_4, CYT_8, ISG_IFN_12, MHCI_APM_6, MHCII_6, STROMA_6, WNT_9, CTA_DEMETH_8, HDAC_PD_8, CHECKPOINT_5`).
- **Rule.** `protocol/NSCLC-PEMBRO-VORINOSTAT-RCT-REPLAY-PREREG.md` (sha256 `010acf648cfaa841645a14cafd60a2fe2cf8c27c15b6f6ec65a3c431f9ec31bb`): `10` pre-registered claims (`V0, V1a, V1b, V2a, V2b, V3, V4a, V4b, V5, V6`), dual-nulls (exact `2^10`/`2^11` sign-flips or `10,000` patient permutations + `2,000` expression-decile-matched random panels), plain `CD274` baseline (`max(0.50, AUROC_CD274)` via `10,000`-draw paired bootstrap), same-site sensitivity (`n = 17`), and library-complexity audit.
- **Script.** `sim/nsclc_pembro_vorinostat_rct_replay.py` (sha256 `48d5ca561deb4fa960da4c2cdd06c7d85fdf271d60fbb397ab970d32aaeb04ce`), `--selftest` `51/51` checks (`10/10` claim IDs, `4/4` verdict words under `IM-03`).
- **Command.** `PYTHONHASHSEED=0 uv run --project aureliadb python -I -B sim/nsclc_pembro_vorinostat_rct_replay.py --run /tmp/loop13_gse343570 --out results/nsclc_pembro_vorinostat_rct_20261220_result.json --facts results/nsclc_pembro_vorinostat_rct_20261220_facts.md`. One run, one analysis.

## 2026-12-20 — Loop 13: Randomized Phase 2 Metastatic NSCLC Trial of Pembrolizumab +/- Vorinostat (`GSE343570` / `NCT02638090`), after the run

*Written by a language model (Antigravity / Gemini). Not human-checked. Research only.* Run once from the frozen script committed at `1877b1f0f74516376e237933ba9b2a2ee39630a3` (`sim/nsclc_pembro_vorinostat_rct_replay.py`, sha256 `48d5ca561deb4fa960da4c2cdd06c7d85fdf271d60fbb397ab970d32aaeb04ce` unchanged, `67/67` libraries, `45` unique patients, `21` paired [`10` Arm A, `11` Arm B; `17` same-site pairs], `0` bad rows, runtime `70.26 s`, `VERIFY_FACTS: PASS` byte-for-byte parity). **Independent Goldfish-audit disclosures (`10/10` verdicts verified, `87/87` scalar values matched, `0` hygiene issues; locked script/outputs preserved intact):** (1) **Panel-definition drift vs prior `sim/*.py` loops (frozen pre-run before any `GSE343570` read, so zero data peeking, but NOT verbatim identical):** only `LICENSE_4` (`1/7`) is verbatim identical to prior loops; `6/7` panels had pre-run gene substitutions relative to prior loops: `CYT_8` (`3/8`: `GZMA, CXCL9, CXCL10` in place of Loops 5–10 `CD3E, CD247, FASLG`), `ISG_IFN_12` (`3/12`, part of CONFIRMED `V1b`: `IRF7, STAT1, STAT2` in place of Loop 11 `IFNB1, MX2, OAS2`), `MHCI_APM_6` (`1/6`, part of CONFIRMED `V1b` and `V2b` 1/5 hit: `TAP2` in place of Loop 11 `PSMB9`), `WNT_9` (`2/9` vs Loops 5–7 / `3/9` vs Loop 9: `RNF43, ZNRF3` in place of `ASCL2, SP5`), `CTA_DEMETH_8` (`4/8`: `MAGEC2, PRAME, SSX1, PAGE2` in place of Loop 11 `DAZL, DDX4, MAEL, SYCP1` — cross-loop contrast with Loop 11 `+1.836` is therefore across partially overlapping CTA panels, not identical gene lists), and `STROMA_6` (`1/6`: `COL1A2` in place of Loops 6–11 `VIM`); (2) in `summarize_panel_null_auroc` (`replay.py:569-571`), `p_panel_two` centers around `null_med` rather than `0.50` as stated in `PREREG.md:66` (verified zero verdict impact because every `V4a`/`V4b`/`V6` cell independently fails `p_perm_two < 0.05` and `V4a`/`V4b` also fail `delta_vs_max05_cd274_ci95[0] > 0`); (3) `facts.md:96` section heading lists 6 panels while the table reports 8 (including `MHCI_APM_6` and `MHCII_6`). Verdicts (`2/10 CONFIRMED`, `8/10 NOT CONFIRMED`, `0 REFUTED`, `0 INCONCLUSIVE`): **V0 CONFIRMED** (`67/67` exact match, `0` bad rows, `100%` panels); **V1b CONFIRMED** (pooled Cycle-1 on-treatment induction of `ISG_IFN_12 +0.5306` [`p_perm=0.0106`, `p_panel=0.0005`, same-site `+0.6185`] and `MHCI_APM_6 +0.3274` [`p_perm=0.0427`, `p_panel=0.0005`, same-site `+0.4184`]; `MHCII_6 +0.6101` `p_perm=0.0641`); **V1a NOT CONFIRMED** (`CYT_8 +0.9783` passes both nulls `p=0.0005/0.0005`, same-site `+0.9545`, alongside `CHECKPOINT_5 +0.6358`, but `LICENSE_4 +0.3766` [`p_panel=0.0035`, same-site `+0.2037`] misses `p_perm < 0.05` at `0.0970`); **V2a NOT CONFIRMED** (`HDAC_PD_8` Arm B − Arm A `+0.3058`, `p_perm=0.1196`, `p_panel=0.5757`); **V2b NOT CONFIRMED** (`1/5` hit vs `>= 2/5` gate: `MHCI_APM_6` is the sole panel passing both dual nulls at `+0.6292`, 95% CI `[+0.146, +1.176]`, `p_perm=0.0258`, `p_panel=0.0395`, Arm A `-0.0022` vs Arm B `+0.6270` `p_exact=0.0020`, but attenuates to `+0.4634` `p_perm=0.0760` in `n=17` same-site pairs with `+52.6%` matched-null share; `CYT_8` interaction `+0.3065` `p=0.557` vanishes to `-0.0745` `p=0.859` in same-site pairs, and `CD8A` is identical `+0.9714` vs `+0.9701`); **V3 NOT CONFIRMED** (`CTA_DEMETH_8` Arm B `-0.2023`, `p=0.408`, int `-0.0566`, `p=0.943`, contrasting with Loop 11 DNMT1i `GSK-3484862 +1.836` with the 4/8 CTA panel difference noted above); **V4a/V4b NOT CONFIRMED** (plain `CD274` baseline achieves Pre `0.6704` / On `0.6174`; `CYT_8`/`LICENSE_4` do not beat `max(0.50, CD274)` with CI > 0; exploratory Pre `MHCI_APM_6` `0.7222` `p=0.0304/0.0025`, `PR vs PD 0.8500`, and On `CYT_8` `PR vs PD 0.8455` `p=0.0059`); **V5 NOT CONFIRMED** (3 pre-registered `V5` panels `CYT_8 / LICENSE_4 / ISG_IFN_12` have `p_perm = 0.6014 / 0.8973 / 0.8298`, all `>= 0.60`; exploratory `WNT_9` `p_perm = 0.2037`); **V6 NOT CONFIRMED** (`STROMA_6` & `WNT_9` Pre `0.444/0.496`, On `0.361/0.483`, all `p >= 0.22`; apparent `STROMA_6` Arm B − Arm A `+1.1078` collapses to `+0.0661` in `n=17` same-site pairs — biopsy-site artifact caught). Exploratory single-gene Arm B − Arm A shifts: `CDKN1A +1.1238` (`p=0.0127`), `TMEM173/STING1 +0.8880` (`p=0.0201`), `UHRF1 +1.5651` (`p=0.0093`). `B2M`-low tertile check null (`p = 0.7987` `CYT_8`, `0.8272` `LICENSE_4`, all `>= 0.79`); library-complexity audit clean (`all p >= 0.135`, min `0.1358`). Results commit: `2fa79c5`. Facts: `results/nsclc_pembro_vorinostat_rct_20261220_facts.md`.
