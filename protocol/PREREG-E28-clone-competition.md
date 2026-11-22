# Pre-registration — E28, do blood clones in one person slow each other down by the amount a well-mixed pool predicts?

**Registered 2026-11-22, before any growth rate was set against any
load.** Loop iteration 54. Written by a language model; not
reviewed by a human. Rank 2 (`clone-competition`) of
`docs/PLAN-BOUCLE-DUAL.md`. Script: `sim/clone_competition.py`. Log:
`results/clone_competition_log.txt`.

This is a check of one ingredient of the cell model M (clonal growth
g), in blood only. Nothing enters the statistical model S or the dual
model D: the survey has no clone measurement. Calling the competition
term a "rebalancing" is an analogy made by the language model; it is
not a result of the owner's deposits. The replicator equation used
here does not need the isothermal theorem.

## 0. What has been seen

- **Literature (tier L), read on 22 November 2026.**
  Fabre et al. 2022 (Nature, doi 10.1038/s41586-022-04785-z), article
  page read: 697 clones in 385 people aged 55 to 93 years at entry;
  2 to 5 visits (median 4) over 3.2 to 16 years (median 12.9); mean
  sequencing coverage 1,065 reads; 92.4 % of clones grew at a stable
  exponential rate; growth about 5 % per year for DNMT3A and TP53,
  about 10 % per year for TET2, ASXL1, PPM1D and SF3B1, 15 to 20 % per
  year for SRSF2, PTPN11 and U2AF1; clones with the same mutation
  differ by about ±5 % per year; slower growth of DNMT3A clones in old
  age "in the context of an increasingly competitive oligoclonal
  landscape". Mon Père et al. 2026 (Cancer Discovery, doi
  10.1158/2159-8290.CD-25-0990), abstract read: a model of polyclonal
  competition explains such trajectories; about 3 fit clones enter the
  stem-cell pool per year. Lee-Six et al. 2018 (Nature, doi
  10.1038/s41586-018-0497-0), abstract read: 50,000 to 200,000 stem
  cells making white blood cells at any one time. **This test is
  expected to agree with these papers; it is not an independent
  replication.** The data probably overlap those the published
  competition model was fitted to.
- **Licence.** The article page states: open access, Creative Commons
  Attribution 4.0 International (http://creativecommons.org/licenses/by/4.0/).
  The supplementary tables carry no separate licence statement on the
  page; the statement covers material "included in the article's
  Creative Commons licence unless indicated otherwise". Crossref
  records the same licence for the DOI. The files are not
  redistributed by us in any case.
- **Read depth.** No supplementary table gives the number of reads
  per mutation (the headers of the twelve tables were read). The
  article names a separate deposit (doi 10.6084/m9.figshare.15029118,
  CC BY 4.0 by its metadata) that we do not hold and did not open.
  Supplementary Table 12a gives 76 mutations each sequenced three
  times; it is used as a safeguard (K5), and its values have not been
  looked at.
- **Our data, design counts only.** `clones/fabre/MOESM5.xlsx`
  (Supplementary Table 2): 4,292 observations, 1,046 mutations in 349
  people; visits per mutation 2 (41), 3 (237), 4 (341), 5 (427); 717
  observations have a fraction of 0 (the last three numbers are those
  of the draft, not recounted). `MOESM11.xlsx` (Supplementary Table
  8): 621 clones in 287 people; 176 people have 2 to 8 clones (87, 47,
  27, 8, 4, 1 and 2 people with 2, 3, 4, 5, 6, 7 and 8 clones; 510
  clones), and they have 2 (7), 3 (42), 4 (66) or 5 (61) visits. Each
  of the 621 clones is matched to exactly one mutation of the table of
  visits (570 by the label, 51 by the same residues under another
  numbering of the protein: TP53 +39, U2AF1 +73, PTPN11 +4, BRCC3 +1).
  12 clones are on the X chromosome (7 in women, 5 in men). 319
  mutations of these people are not listed clones (74 synonymous).
  One person has clones seen at different visits. With the exclusions
  of section 1, counted without computing any growth: 2 people pass
  the cap, 3 have two mutations that may be one clone, **170 people
  with 488 listed clones remain.** From the draft: summed 2 × largest
  fraction within a person, median 0.109, 90th centile 0.520, maximum
  1.899.
- **Known from E22** (log read): 791 clones, median growth 0.069 per
  year, a quarter of clones shrink.
- **No growth rate was set against any load, and no growth rate of
  this test was computed on the real data.**

## 1. Harness (fixed)

**Unit.** A clone is one (person, site) entry of MOESM11. Its
fractions over time are those of the matching mutation of MOESM5.
The other mutations are left out of the summed fraction; their number
is printed.

**Fraction of cells.** x = 2 × the fraction of mutated reads; on the
X chromosome of a man, x = that fraction itself. X(t) = sum of x over
the person's clones at a visit; X_-i = X − x_i. A zero counts as 0 in
X.

**Exclusions, fixed before any slope.** A person is left out if (a)
fewer than two listed clones; (b) the listed clones were not seen at
the same visits; (c) X exceeds 0.90 at any visit; (d) two of the
person's mutations have fractions whose ratio stays between 0.80 and
1.25 at every visit where both are detected, at least three visits
(possibly one clone). A clone with fewer than two detected visits has
no growth; it stays in X. The numbers are printed.

**Zeros.** Main run: slopes are fitted on the visits where the clone
is detected, as in E22. Sensitivity read-out: zeros replaced by half
the smallest non-zero fraction of the table.

**The regressor, derived again.** In a well-mixed pool with wild-type
fitness 0, d ln x_i/dt = s_i − W(t) and d ln(1 − X)/dt = −W(t). So
ln(x_i/(1 − X)) is a straight line in age with slope s_i, for any
visits. Hence, with least-squares slopes on age over the clone's
detected visits:

    y_i = slope of ln( x_i (1 − X_-i) / (1 − X) )     corrected growth
    L_i = − slope of ln( 1 − X_-i )                   leave-one-out load
    y_i = s_i − L_i                                   exactly

**Model.** y_i = a_gene + b × L_i + noise; genes with fewer than 5
clones are pooled. One run on all eligible people. **Metric:** b,
with an interval from 2,000 resamples of people (2.5th and 97.5th
centiles).

**What b is, said plainly.** y_i + L_i is the slope of
ln(x_i/(1 − X)) by construction, in any world. The test asks whether
the plain growth of a clone falls when the other clones grow. b is
−1.000 only if all clones of a gene group have the same advantage.
With a spread of advantages a pool gives a steeper slope, because a
fast clone slows the others and so carries a smaller load; clones
blind to each other give a positive slope. The self-test measured
both without reading error: −1.24 for the pool, +0.25 for blind
clones (medians of 30 simulated cohorts). **So the verdict compares b
with b\*, the slope a simulated pool returns through the same
pipeline and the same defects, not with −1.**

**No locked control.** The load is carried by a few people with large
clones; 40 % of 170 people cannot confirm anything. This departs from
the loop rule and is declared (plan, section 3, point 6). It is
replaced by cross-validation by person (C3) and by null loops.

## 2. Predictions and verdicts

- **C1 (power gate, read first, binding).** A competition world is
  simulated with the defects of section 5 at three assumed depths
  (500, 1,000 and 2,000 reads), 500 cohorts each, (a) on the
  simulated design of the self-test and (b) on the design of the
  cohort itself: its eligible people, visits, genes and middle-visit
  fractions, no growth being read. Power = the share of cohorts whose
  interval of b lies wholly below 0. CONFIRMED if the power is at
  least 0.80 at 500 and at 1,000 reads, in (a) and in (b); otherwise
  REFUTED, the test is **UNINFORMATIVE and the real slope is not
  computed.** 2,000 reads is above the article's mean coverage and is
  shown only. Predicted: REFUTED, hence E28 UNINFORMATIVE. The
  self-test already gives 0.547 at 500 reads and 0.783 at 1,000 reads
  on the simulated design (300 cohorts).
- **C2 (the slope).** The b\* band runs from the smallest to the
  largest of the three median slopes of (b). REFUTED if the interval
  of b does not overlap the band; CONFIRMED if it overlaps the band
  and lies wholly below 0; UNINFORMATIVE otherwise. Predicted, if
  read: negative sign, UNINFORMATIVE.
- **C3 (the gate of Part I).** Ten-fold cross-validation by person,
  Gaussian log-likelihood out of fold, same model. CONFIRMED if the
  load beats by more than 2 units each plain competitor: (i) the
  number of other clones, (ii) the summed fraction of the other clones
  at the middle visit, (iii) age at entry. REFUTED otherwise. If this
  gate passes in fewer than 0.80 of the simulated competition cohorts
  of (b) at 500 or 1,000 reads, C3 is UNINFORMATIVE. Predicted:
  UNINFORMATIVE (it passed in 0.22 to 0.64 of the self-test cohorts).
  A pass on C2 without C3 is reported as "a re-description of the
  count".
- **Loop rule.** The term is KEPT only if C2 and C3 are CONFIRMED and
  fewer than 5 % of the null loops give a slope at or below the
  observed one. Predicted: NOT KEPT. "Kept" would allow one line in
  the claims register and no entry into M.

**Read-outs without verdict:** b + 1 (the same slope read on the
growth against the wild type); the share of clones whose fraction
falls, by gene group; the number of clones with a zero; b with zeros
replaced; b in people whose largest clone reaches a cell fraction of
0.10; b when every non-synonymous mutation of the person is counted
in X; the slope that clones blind to each other give on the design of
the cohort; the numbers of people and clones at each step.

**Dropped from the proposals:** the second cohort (no person
identifier); a verdict on "shrinkage is not noise".

## 3. Null loops

The loads are dealt again at random among the clones of the same gene
group, 2,000 times, y being kept; the regression is replayed.
Safeguard **K4**: the mean null slope lies within three of its
standard errors of 0. Reported: the share of null loops with a slope
at or below the observed one, and the 5th centile of the null slopes.
The draft dealt clones to other people; with the exact regressor a
clone cannot be moved to a person with other visits, so the load is
moved instead. These loops ignore that clones of one person share a
load; the interval over people is the one that counts.

## 4. Limits stated beforehand

It cannot show that competition causes slowing: ageing of the niche,
noise at low fractions and clones below the detection limit give the
same sign. Clones are in the table because they were detected, so
early slopes are biased upward. The load is built from noisy
fractions, which pulls b towards 0; the spread of advantages pulls it
below −1; b\* carries both only as far as the simulation is right.
The simulation rests on assumptions: binomial reading noise at three
depths, a detection limit at a read fraction of 0.002, on average one
unlisted clone per person, one clone listed twice in 5 % of people,
advantages by gene taken from the article with a spread of 0.05 per
year. 319 mutations of these people are not in the load. The summed
fraction assumes clones that do not contain each other and carry the
mutation on one copy; no table flags a mutation on both copies, and
a clone inside another is counted twice. The replicate table measures
the noise of sequencing, not the change of blood between two days. A
falling fraction is "clone decline, cause unknown": it is not a
return to a normal cell state. Older people of one cohort, one
targeted panel, blood only: nothing about solid tissue, tumours, a
person's risk, diagnosis or treatment.

## 5. Safeguards

- `--selftest`, on simulated people only, with the real numbers of
  clones per person and visits (176 people, 510 clones) and log-normal
  sizes (summed fraction at the middle visit: median 0.076, 90th
  centile 0.400):
  **W0** a competition world seen without error, one advantage per
  gene group, returns b = −1.000 (the draft's regressor returns
  −0.928 on the same world);
  **W0b, W0c** the effect of a spread of advantages, and a planted
  pool recovered at 20,000 reads;
  **W1** clones blind to each other, each logistic on its own, with
  noise and defects: interval wholly below 0 in at most 10 % of
  cohorts (found: 0.000 to 0.003), and never CONFIRMED in the report;
  **W2** a competition world with the defects planted — reading noise
  at 500, 1,000 and 2,000 reads, a detection limit, unlisted clones,
  one clone listed twice — gives the power of C1;
  **W3** W1 with one clone listed twice in 30 % of people does not
  give a negative slope (found: +0.40);
  the report of the real run is exercised on simulated cohorts,
  including the refusal to compute the slope when the floor is not
  met and the stop on K5. Every line printed in the real run comes
  from a function exercised in the self-test.
- **K1** checksums (sha256): MOESM5 `302e01e3…84e1ba` as registered in
  E22; MOESM11 `c7d05031…a4fedc`; MOESM15 `3995946b…f3bedb`.
  **K2** the E22 median growth (0.069 per year on 791 clones) is
  reproduced with the E22 rule. **K3** the MOESM11 counts are
  reproduced (621 clones, 287 people, 176 with at least two, 510
  clones) and each clone matches exactly one mutation. **K4** above.
  **K5** the 76 mutations sequenced three times have a spread no
  larger than a binomial draw of 500 reads, the smallest depth
  assumed. If a safeguard fails: E28 UNINFORMATIVE, no verdict.
- One run, one core (about 15 to 25 minutes). The log is not edited.
  No clinical statement. Tier C; literature tier L. The supplementary
  files are not redistributed.

## 6. Changes from the draft, all made before any real slope

1. **The regressor.** The draft's algebra is right at one instant but
   it mixed a growth fitted over all visits with fractions at the
   middle visit; on a noiseless competition world it returns −0.928.
   It is replaced by slopes of logarithms, which return −1.000.
2. **The reference value.** −1 is not what a pool with a spread of
   advantages returns (−1.24 without noise), and 0 is not what blind
   clones return (+0.25). The verdict already used b\*; the text now
   says why.
3. **"One clone" rule.** The draft excluded two mutations whose
   log-fractions correlate above 0.98. Two distinct clones that both
   grow steadily correlate at 1.000 (shown in the self-test). Replaced
   by the ratio rule (d).
4. **Cap.** ln(1 − X) is not finite at X = 1: the cap is 0.90, not 1.
5. **X chromosome.** Not excluded (leaving a clone out makes the load
   of the others wrong); a man's X-linked clone counts once.
   "Flagged homozygous" is dropped: no table has such a flag.
6. **Power gate.** Computed on the simulated design and on the design
   of the cohort; binding at 500 and 1,000 reads. C3 gets its own
   power condition.
7. **Null loops** move the load, not the clone (section 3). K4 is
   given a number.
8. **New safeguard K5** from the replicate table; K1 and K3 extended.
9. **Read-outs:** the count "46 people" of the draft was not
   recounted and is not cited; one read-out added (all non-synonymous
   mutations in X).
10. **Run time:** minutes, not 1.5 to 2 hours.
