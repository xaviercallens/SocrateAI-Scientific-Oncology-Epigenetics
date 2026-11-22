# DRAFT — not registered

# Pre-registration (draft) — do blood clones in one person slow each other down by the amount a well-mixed pool predicts?

**Draft of 2026-11-22. Not registered, not committed, no code written,
no growth rate computed.** Written by a language model from two
proposals and two sceptical reviews; not reviewed by a human. No test
number is assigned: the owner decides.

This is a check of one ingredient of the cell model M (clonal growth
g), in blood only. Nothing enters the statistical model S or the dual
model D: the survey has no clone measurement. Calling the competition
term a "rebalancing" is an analogy made by the language model; it is
not a result of the owner's deposits. The replicator equation used
here does not need the isothermal theorem.

## 0. What has been seen

- **Literature (tier L), abstracts only.** Fabre et al. 2022 (doi
  10.1038/s41586-022-04785-z): 697 clones in 385 people; 92.4 % grew
  at a stable exponential rate; slower growth of DNMT3A clones in old
  age "in the context of an increasingly competitive oligoclonal
  landscape". Mon Père et al. 2026 (doi 10.1158/2159-8290.CD-25-0990):
  a polyclonal-competition model fitted to such trajectories; about
  three fit clones enter the stem-cell pool per year. Lee-Six et al.
  2018 (doi 10.1038/s41586-018-0497-0): 50,000 to 200,000 active
  blood stem cells. **This test is expected to agree with these
  papers; it is not an independent replication.** What would be new
  for M is narrow: whether the parameter-free slope holds.
- **Our data, design counts only.** `clones/fabre/MOESM5.xlsx`:
  4,292 observations, 1,046 distinct mutations in 349 people, 277
  with at least two; visits per mutation 2 (41), 3 (237), 4 (341),
  5 (427); 717 observations have a fraction of 0, and 128 mutations
  with at least four visits end on a 0. `MOESM11.xlsx`: 621 clones in
  287 people, 176 of them with 2 to 8 clones (510 clones). Summed
  2 × largest fraction within a person: median 0.109, 90th percentile
  0.520, maximum 1.899. The table has no read depth. **No growth rate
  was set against any load.**
- **Known from E22** (seen): 791 clones, median growth 0.069 per year,
  a quarter of clones shrink.
- **Not checked:** the licence of the supplementary files; whether
  another supplementary table gives read depth.

## 1. Harness (fixed)

**Unit.** A clone is one (person, site) entry of MOESM11. Its
fractions over time are taken from MOESM5 for that site. The number
of MOESM5 mutations left out is printed.

**Exclusions, fixed before any slope.** A person is excluded if the
summed cell fraction X exceeds 1 at any visit, or if two of the
person's mutations have log-fraction trajectories with correlation
above 0.98 over at least four common visits (possibly one clone).
Clones on the X chromosome or flagged homozygous are excluded.
Persons with fewer than two remaining clones are excluded. The
numbers excluded by each rule are printed.

**Zeros.** Main run: growth is fitted on detected visits only, at
least two, as in E22; the number of clones with a zero is printed.
Sensitivity read-out: zeros replaced by half the smallest non-zero
fraction in the table.

**Quantities.** g_i: least-squares slope of ln(fraction) on age.
x_i: 2 × fraction at the person's middle visit. X = sum of x_j over
the person's clones; X_-i = X − x_i.

**The regressor, derived here (to be checked by the self-test).** In
a pool with wild-type fitness 0, d ln x_i/dt = s_i − W with
W = sum_j s_j x_j. Since g_j = s_j − W, sum_j g_j x_j = W (1 − X),
so W = sum_j g_j x_j / (1 − X), the clone itself included. Writing
L_i = sum over j ≠ i of g_j x_j / (1 − X):

    y_i = g_i × (1 − X_-i) / (1 − X) = s_i − L_i

So the corrected growth y_i has slope **exactly −1** on the
leave-one-out load L_i, with s_i carried by a gene effect.

**Model.** y_i = a_gene + b × L_i + noise; genes with fewer than
5 clones pooled. One run on all eligible people. **No locked
control:** the load is carried by a few people with large clones, and
40 % of about 170 people cannot confirm anything. This departs from
the loop rule and is declared.

**Metric:** b, with a bootstrap interval over persons (2,000
resamples).

## 2. Predictions and verdicts

- **C1 (power gate, read first).** In the self-test world W2 below,
  the share of simulated cohorts whose interval of b excludes 0 is at
  least 0.8. If not, the test is **UNINFORMATIVE and no real slope is
  read.** Predicted: UNINFORMATIVE.
- **C2 (the slope).** Let b* be the median b returned by world W2,
  fixed before the real run. CONFIRMED if the interval of b excludes
  0 and contains b*; REFUTED if it excludes b*; UNINFORMATIVE
  otherwise. Predicted, if read: negative sign, UNINFORMATIVE.
- **C3 (the gate of Part I).** Ten-fold cross-validation by person.
  The load L_i is kept only if its out-of-fold log-likelihood exceeds
  by more than 2 units that of each plain competitor in the same
  model: (i) the number of other clones, (ii) the summed fraction of
  the other clones, (iii) age at entry. Predicted: REFUTED against
  (ii). A pass on C2 with a fail on C3 is reported as "a
  re-description of the count".

**Read-outs without verdict:** the share of clones with a negative
slope, by gene; b with zeros floored; b in people whose largest clone
reaches a fraction of 0.10 (46 people before exclusions); the numbers
of people and clones at each step.

**Dropped from the proposals:** the second cohort (no person
identifier); a verdict on "shrinkage is not noise" (no read depth, so
the noise scale would come from the model under test).

## 3. Null loops

Clones are reassigned to persons at random within gene, keeping the
number of clones per person, 2,000 times; the regression is replayed.
Safeguard **K4**: the null distribution of b is centred on 0 within
its own standard error. Reported: the share of null loops with b
below the observed b.

## 4. Limits stated beforehand

It cannot show that competition causes slowing: ageing of the niche,
noise at low fractions and clones below the detection limit give the
same sign. Clones are in the table because they were detected, so
early slopes are biased upward and any term that shrinks growth looks
good. The load is built from noisy growth rates, which pulls b
towards 0. A falling fraction is "clone decline, cause unknown": it
is not a return to a normal cell state. Older people of one cohort,
one targeted panel, blood only: nothing about solid tissue, tumours,
a person's risk, diagnosis or treatment. The middle-visit fraction
stands for a quantity that changes over time. The data probably
overlap those used by the published competition models.

## 5. Safeguards

- `--selftest`, run before any real slope, on simulated people with
  the real numbers of clones, sizes and visits:
  **W0** a noiseless replicator world must return b = −1.000;
  **W1** independent exponential clones with noise must return b near
  0 and must not pass C2;
  **W2** a replicator world with the real defects planted — sampling
  noise at three assumed depths (500, 1,000, 2,000 reads; the real
  depth is unknown and this is declared), a detection threshold,
  clones below it, and two mutations carried by one clone — gives b*
  and the power for C1;
  **W3** W1 with two mutations in one clone must not produce a
  negative b.
  The value b* and the power are printed and fixed before the real
  run. Every printed line comes from a function exercised in the
  self-test.
- **K1** checksum of MOESM5 as registered in E22. **K2** the E22
  median growth (0.069 per year on 791 clones) is reproduced with the
  E22 rule. **K3** the MOESM11 counts are reproduced (621 clones,
  287 people, 176 with at least two). **K4** above.
- One run, one core (estimated 1.5 to 2 hours). The log is not
  edited. No clinical statement. Tier C; literature tier L. The
  supplementary files are not redistributed.
