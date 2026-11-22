# Pre-registration — E34, disruptor dose shape: does an effect that need not follow the dose, or a mixture, go with later death from cancer?

**Registered 2026-11-22, before any class of dose, any curve and any
mixture measure was set against death.** Loop iteration 60.
Written by a language model; not reviewed by a human. Script:
`sim/disruptor_dose_shape.py`; log:
`results/disruptor_dose_shape_log.txt`.

The question comes from an oral remark of the physician co-author
(remarks 3 and 4: the effect of endocrine disruptors need not follow
the dose; products may potentiate one another), recorded in
`docs/RELECTURE-Dr-Maurin-2026-11-22.md`. That record has not been
re-read or signed by him. His remarks are expert opinion, not sources.

**What this test can and cannot do, said first.**

- It asks one thing: in the people of E11, with the outcome and the
  adjustment of E11, do four classes of dose fit later death from
  cancer better than no effect, and better than a straight line?
- The outcome is **death from any cancer**. The test cannot establish
  that disruptors cause, or do not cause, hormone-dependent cancers.
  It shows no cause in any case.
- **Everyone is exposed.** There is no unexposed group. Class 1 is the
  lowest dose, not no dose.
- **The data are thin, and this is known before the run.** From the
  design alone (section 4), four of the nine disruptors or pesticides
  can be read, and the mixture cannot (power 0.54). So D1 can end
  CONFIRMED or UNINFORMATIVE, not REFUTED, and D2 will print
  UNINFORMATIVE. For the mixture this pre-registration is close to a
  refusal: these data cannot test it soundly.

## 0. What has been seen

- **The straight-line results of E11, chemical by chemical** (seen;
  `results/disruptors_epigenome_models_log.txt`, Part A; hazard ratio
  of death from cancer per standard deviation of the logarithm, 95 %
  interval): bisphenol A 1.144 [0.994, 1.317]; MnBP 1.207
  [1.035, 1.408]; MEHHP 1.039 [0.876, 1.233]; DMTP 0.911
  [0.753, 1.103]; the variable printed as "TCPy" 1.096 [0.931, 1.290];
  3-PBA 1.037 [0.872, 1.234]; 2,4-D 1.145 [0.966, 1.358]; PFOS 0.987
  [0.819, 1.189]; PFOA 1.018 [0.846, 1.223]; lead 1.071
  [0.960, 1.194]. None passed the correction for ten (A1 REFUTED).
  Cotinine control 1.288 [1.009, 1.643]. Adults and cancer deaths per
  chemical: 7,548 and 176 (bisphenol A, MnBP, MEHHP); 4,327 and 118
  (DMTP); 6,080 and 125; 6,087 and 127 (3-PBA); 6,179 and 127 (2,4-D);
  6,024 and 155 (PFOS, PFOA); 20,948 and 510 (lead).
- **E12** (seen; `results/phthalate_replication_log.txt`): MnBP in the
  1999–2004 waves 1.041 [0.906, 1.195], R1 REFUTED; MnBP in all eight
  waves 1.117 [1.005, 1.242]; bisphenol A 2003–2004 1.072
  [0.863, 1.332]; and the post-hoc checks listed in
  `protocol/PREREG-E12-phthalate-replication.md`.
- **A labelling error found today.** E3 and E11 print the variable
  `URXTCC` as "TCPy, chlorpyrifos". The survey documentation for
  2007–2014 gives it as trans-3-(2,2-dichlorovinyl)-2,2-
  dimethylcyclopropane carboxylic acid (trans-DCCA), a pyrethroid
  metabolite. TCPy is another variable (`URXCPM`), which no test of
  ours has read. Read today in
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/UPHOPM_E.htm
  and the pages `2009/DataFiles/UPHOPM_F.htm`,
  `2011/DataFiles/UPHOPM_G.htm`, `2013/DataFiles/UPHOPM_H.htm` of the
  same site. E34 keeps the same variable, so that the ten are those of
  E11, and prints its right name. The E3 and E11 texts are not changed
  here.
- **How values under the detection limit are coded** (documentation
  read today, same site). "In cases, where the result was below the
  limit of detection, the value for that variable is the detection
  limit divided by the square root of two" (`2005/DataFiles/PHTHTE_D.htm`,
  `2005/DataFiles/PBCD_D.htm`, `2011/DataFiles/PBCD_G.htm`; the same
  statement in other words in `2007/DataFiles/OPD_E.htm`,
  `2011/DataFiles/OPD_G.htm`, the four `UPHOPM` pages,
  `2013/DataFiles/EPHPP_H.htm`, `2011/DataFiles/PFC_G.htm`). A comment
  code (`URD…LC`, `LBD…L`) is 1 for such a result and 0 otherwise. In
  `2005/DataFiles/EPH_D.htm` and `2005/DataFiles/PFC_D.htm` the comment
  code is described; the sentence on the square root of two was not
  found there by a text search. The other pages of the 26 files used
  were not opened.
- **File headers and marginal counts, read today** (exposure files
  only, all ages): column names; rows; for each chemical and file, the
  number of results with comment code 1 and the number of results
  equal to the smallest value of the file. The two numbers are equal
  in every file. No comment code for lead in the 2005–2006 and
  2007–2008 files.
- **Who has which measurement, read today** (adults aged 20 or more,
  exposure files only, no mortality file opened): the three phenol and
  phthalate measures are on the same 8,735 adults; **no adult has
  both these and any of the four pesticide measures** (two disjoint
  thirds of the survey); no adult has all ten.
- **A dry run of the loader on the real files, today.** Printed, and
  nothing else: 24,832 adults without a past cancer in 2005–2014, 586
  cancer deaths; the adults and deaths per chemical (those of E11);
  the share of adults under the detection limit (bisphenol A 8.4 %;
  MnBP 2.0 %; MEHHP 0.5 %; DMTP 20.3 %; trans-DCCA 84.4 %; 3-PBA
  18.6 %; 2,4-D 36.5 %; PFOS 0.3 %; PFOA 0.4 %; lead 0.2 %); people
  per class; the mixture sample (13,465 adults, 301 cancer deaths;
  7,099, 4,412, 1,594 and 360 people with 0, 1, 2 and 3 chemicals in
  the top class); safeguards K1, K5 and K2, which reproduce numbers
  already printed by E11; and the power of the gates, which uses the
  covariates, the classes, the times and who died, but never the
  class of the person who died (section 4). **No class, no curve and
  no mixture count was set against death. K3 and the null loops were
  not run on real data.**
- **Literature (tier L).** Vandenberg et al. 2012, "Hormones and
  Endocrine-Disrupting Chemicals: Low-Dose Effects and Nonmonotonic
  Dose Responses", Endocrine Reviews (doi 10.1210/er.2011-1050; title,
  journal, year and abstract read on Crossref today; full text not
  read): a non-monotonic curve is one whose slope "changes sign
  somewhere within the range of doses examined"; the review reports
  such curves as common in studies of hormones and of these
  chemicals. Carrico et al. 2015, "Characterization of Weighted
  Quantile Sum Regression for Highly Correlated Data in a Risk
  Analysis Setting" (doi 10.1007/s13253-014-0180-3; title and journal
  checked on Crossref today; content **from memory, unverified**): a
  mixture index with fitted weights. It is not used here: it needs a
  split of the people that 301 deaths cannot bear.
- **From memory, unverified:** which of the ten chemicals are held to
  be endocrine disruptors, and by whom; that one urine sample reflects
  a day or two of exposure for the urinary measures.

## 1. Harness (fixed)

**People, outcome, adjustment: those of E11 Part A**, built by the
same code. NHANES 2005–2014, adults aged 20 or more without a reported
past cancer; public-use mortality to 2019; unweighted. Cox model with
age, age squared, sex, wave, former smoker, current smoker and log
cotinine. Outcome: death from cancer (cause group 2). Seed 34.

**The ten chemicals**, as E11: urinary bisphenol A, MnBP, MEHHP, DMTP,
trans-DCCA, 3-PBA, 2,4-D, each divided by urinary creatinine; serum
PFOS and PFOA; blood lead. Nine are counted in D1; lead is read with
the same rule and is not counted, as in E11.

**Four classes of dose (the verdict form).** Within each wave, among
the adults analysed for the chemical:

1. The results are put in order: those under the detection limit
   first, then by value. Equal values stay together.
2. Class 1 is the lowest quarter in that order. If more than a quarter
   of the results are under the limit, class 1 is exactly the results
   under the limit.
3. The other people are cut into three equal groups by value: classes
   2, 3 and 4.

Where under a quarter of the results are under the limit, the classes
are quartiles. Where no comment code exists (lead, two waves), results
are counted as detected.

**The test of one chemical.** Two likelihood-ratio tests, both on 3
degrees of freedom:

- classes against no effect (the model without the chemical), bar
  **0.005**, that is 0.05 divided by ten chemicals, as E11;
- classes added to the straight line of E11 (the standardised log
  value), bar 0.05.

A chemical **passes** if both bars are met. The second bar is there
because a straight-line effect also makes classes differ, and a
straight line is not what the remark is about.

**Second fixed form, read-out only:** a restricted cubic spline of the
standardised log value with 3 knots at its 10th, 50th and 90th
percentiles (2 degrees of freedom), against no effect.

**The mixture measure (one, fixed).** The urinary measures form two
panels on disjoint people: A = bisphenol A, MnBP, MEHHP; B =
trans-DCCA, 3-PBA, 2,4-D. For a person with all three of a panel:
M = the number of these three chemicals in their class 4 (0 to 3).
Model: the adjustment of E11, the panel, **the straight-line term of
each of the person's three chemicals**, and M as a number. One
likelihood-ratio test on 1 degree of freedom, bar 0.05. DMTP, PFOS,
PFOA and lead are not in M: they are not measured with a full panel.

Why the straight-line terms are in the model: without them M would
largely restate what E11 printed for these same people (MnBP 1.207,
bisphenol A 1.144). With them, D2 asks whether being in the top class
of several chemicals adds to that.

## 2. Power gate, verdicts and predictions

**G — power gate, binding, computed in the run before any fit of a
chemical against death.** Registered effects:

- shape: a U in which classes 1 and 4 carry **2.0 times** the death
  rate of classes 2 and 3;
- mixture: a rate ratio of **1.25** per additional chemical in its
  top class.

For each chemical and for the mixture the script computes, from the
design alone, the power of the registered test for the registered
effect (section 4). Under **0.80** the chemical, or the mixture, is
UNINFORMATIVE: it is not fitted and not read. It also takes no part in
the null loops.

**D1 — shape.** At least one of the nine disruptors or pesticides is
readable and passes.

- CONFIRMED if so.
- REFUTED if none passes and at least **five** of the nine are
  readable.
- UNINFORMATIVE otherwise.

REFUTED would mean: no U as strong as a doubling, in the readable
chemicals. It would not mean no effect.

**D2 — mixture.** CONFIRMED if the mixture is readable, the
coefficient of M is positive and its test is under 0.05. REFUTED if
readable and not so. UNINFORMATIVE if not readable.

**Lead** is printed with "passes" or "does not pass". No verdict.

**Predictions.**

- G: readable are bisphenol A, MnBP, MEHHP, PFOA and lead; not
  readable are DMTP, trans-DCCA, 3-PBA, 2,4-D, PFOS and the mixture.
  (This is not a guess: section 4.)
- D1: UNINFORMATIVE. No readable chemical is expected to pass.
- D2: UNINFORMATIVE, by the gate.
- Lead: does not pass.

**Read-outs without verdict**, for readable chemicals only: deaths per
class; rate ratios of classes 2, 3 and 4 against class 1 with 95 %
intervals; a word for the pattern (U, inverted U, rising, falling,
irregular); the spline test; the straight line. For the mixture, if
readable: M in classes; M without the straight-line terms; and a
potentiation read-out (two or more chemicals in the top class, beyond
what each chemical in its top class carries alone). For every
chemical: the smallest U its design could read.

## 3. Null loops, and why there is no locked control

**No locked control inside this test.** E11 used all the 2005–2014
people for the ten chemicals; none is left unread. The 1999–2004
waves are not opened for any chemical here. E12 used them for the
straight line of MnBP only. Files of those waves are held for
phthalates, for bisphenol A (2003–2004) and for lead (seen in the
file list). If a chemical passes, the honest next step is a new
registered test of its shape in those waves, not a conclusion.

**Null loops instead.** Time and death are permuted together among
the people of the same wave, sex, age band (under 40, 40–49, 50–59,
60–69, 70–79, 80 or more) and smoking status. The chemicals stay on
their people, so the ties between chemicals are kept. 200 loops; the
registered rules are replayed on the readable chemicals. Safeguard
**K4**: D1 would be CONFIRMED in at most 18 of 200 loops; lead would
pass in at most 18; D2 would be CONFIRMED in at most 18 (18 is the
99th percentile of a count at a rate of 5 %).

## 4. Power, read before the run

**How the gate computes power.** Twice the expected gain in log
partial likelihood under the registered effect, summed over the
observed risk sets, times the share of the information left after
adjustment (taken under the registered effect); then the non-central
chi-square. It needs the covariates,
the classes, the times and who died. It never uses the class of the
person who died.

**Checked against simulation** (self-test of 2026-11-22, simulated
people at the sizes of E11, 100 worlds per configuration; "rule" is
the share of worlds in which the full registered rule passes;
"design" is the mean of the gate's number):

| Simulated, sizes of E11 | Deaths (about) | Rule | Design |
|---|---|---|---|
| bisphenol A, U of 2.0 | 197 | 0.96 | 0.91 |
| MnBP, U of 2.0 | 191 | 0.88 | 0.90 |
| MEHHP, U of 2.0 | 166 | 0.87 | 0.84 |
| DMTP, U of 2.0 | 131 | 0.74 | 0.70 |
| trans-DCCA, U of 2.0 | 152 | 0.24 | 0.22 |
| 3-PBA, U of 2.0 | 142 | 0.77 | 0.75 |
| 2,4-D, U of 2.0 | 145 | 0.74 | 0.72 |
| PFOS, U of 2.0 | 175 | 0.85 | 0.85 |
| PFOA, U of 2.0 | 159 | 0.71 | 0.80 |
| mixture, 1.25 per chemical | 321 | 0.48 | 0.54 |
| bisphenol A, U of 1.5 (read-out) | 180 | 0.31 | 0.28 |
| lead, U of 1.5 (read-out) | 502 | 0.86 | 0.86 |

A planted U raises the number of deaths of its chemical in a simulated
world; the deaths above are therefore a little over those of E11 for
some chemicals. The real gate uses the real numbers.

Over the ten registered configurations the gate's number minus the
simulated rule is 0.00 on average; the largest excess is +0.09 (PFOA),
for a sampling error of about 0.05 per configuration.

**On the real design** (dry run of today; no chemical fitted):

| | Power for the registered effect | Smallest effect readable | Read? |
|---|---|---|---|
| bisphenol A | 0.86 | U of 1.92 | yes |
| MnBP | 0.87 | U of 1.90 | yes |
| MEHHP | 0.88 | U of 1.89 | yes |
| DMTP | 0.62 | U of 2.25 | no |
| trans-DCCA | 0.10 | U of 10.23 | no |
| 3-PBA | 0.66 | U of 2.19 | no |
| 2,4-D | 0.55 | U of 2.38 | no |
| PFOS | 0.79 | U of 2.01 | no |
| PFOA | 0.81 | U of 1.99 | yes |
| lead | 1.00 | U of 1.46 | yes |
| mixture | 0.54 | 1.35 per chemical | no |

The run recomputes these numbers and they bind. PFOS (0.79) and PFOA
(0.81) fall on either side of the bar by chance of the design; the
bar is not moved. PFOA is read at the very edge: over three self-test
runs its simulated power was 0.76 on average for a gate number of
0.80.

**For a weaker U of 1.5** the simulated power is 0.31 with about 180
deaths and 0.86 for lead. Apart from lead, the test cannot see a U of
that size.

## 5. Limits stated beforehand

- Death from any cancer, not cancer by organ and not diagnosis. Too
  few deaths: 118 to 176 per chemical, 510 for lead.
- No unexposed group. Class 1 is the lowest dose. For trans-DCCA
  (84 % under the limit) and 2,4-D (37 %), class 1 is "not detected",
  and the dose inside it is unknown. For those two, and partly for
  DMTP and 3-PBA, the straight line of E11 ran through values that
  were the fill value divided by creatinine: it measured urine
  dilution as much as the chemical.
- Detection limits changed between waves. The classes are cut within
  each wave for that reason; a class is a rank within a wave, not a
  fixed dose.
- One urine or blood sample on one day. Chemicals with a short life
  in the body are poorly measured that way; this blurs any shape.
- Urinary values are divided by creatinine, which itself goes with
  age, sex, muscle and kidney function.
- The U is one registered shape among many. An effect at low dose
  only, or a peak in one middle class, has other power. The gate
  speaks for the U of 2.0 only.
- A doubling of the death rate is a large effect. A readable chemical
  that does not pass is "no U that strong seen", nothing more.
- The four classes are coarse. A shape inside a class is invisible.
- The mixture measure counts three chemicals of one panel. It is not
  "the mixture" a person carries. It cannot tell several chemicals
  acting together from one chemical acting alone in its top class: in
  a preparatory self-test, with M alone in the model, a U planted on
  bisphenol A alone was enough to confirm D2. The potentiation
  read-out is the only line that tries, and it has no verdict.
- The reverse also holds. In the self-test a planted mixture effect
  made one single chemical (3-PBA) pass D1, because a count of top
  classes raises the top class of each chemical. A CONFIRMED D1 would
  not show that the chemical acts alone.
- Panel B holds two pyrethroid metabolites of the same family and a
  chemical detected in one person in six.
- The people are those of E11, whose straight-line results are seen.
  The second bar of D1 and the straight-line terms of D2 are there for
  that reason; they do not make these people new.
- Ten chemicals chosen by a language model in E2 and E3. Unweighted.
  United States. PFOS and PFOA of 2013–2014 are in a file that E11
  did not read; it is not read here either.
- Associations, not causes: people in a dose class differ in income,
  work, food and health (E2, E3).
- Nothing here bears on prevention, diagnosis or treatment.

## 6. Safeguards

- `--selftest` on simulated people only, at the sizes of E11, with
  disjoint panels and results under a limit coded as in the survey.
  A planted U (3.0 on bisphenol A, 2.0 on lead) is found and its
  class ratios recovered. A planted straight line (1.5 per standard
  deviation) makes the classes differ and **does not pass**. A planted
  mixture effect is found in a world with three times the deaths. A
  null world is not flagged; over 100 null worlds the rule passes in
  2 and D2 in 2 (limit 11 each). Every stop is
  reached: K1, K2, K3, K4, K5, the gate, and an error in the loader.
  Every line printed in the real run comes from a function exercised
  in the self-test. The self-test writes no log.
- **K1** the people of E11: adults and cancer deaths per chemical are
  exactly those E11 printed.
- **K2** the ten straight-line hazard ratios of E11 and its cotinine
  control are reproduced, each within 0.0006.
- **K3** positive control of the classes: four classes of serum
  cotinine, with age, sex and wave and no smoking term, on the lead
  subsample: likelihood ratio under 0.005 and top class above bottom
  class. If the classes cannot see tobacco, they can see nothing.
- **K4** null loops (section 3).
- **K5** detection limits are coded as documented: in every file,
  the results with comment code 1 hold one single value and no
  detected result is at or below it.
- **G** the power gate (section 2), chemical by chemical.
- If K1 or K5 fails, or K2 or K3, the script prints
  "E34: UNINFORMATIVE" and fits no chemical. If K4 fails it prints
  "E34: UNINFORMATIVE" and reads nothing. No verdict line in either
  case. If the run stops on an error, the lines printed so far are
  written to the log with a line saying so, and no verdict follows.
- One run. The script refuses to start if its log exists. One core;
  about 10 minutes (loading took 13 seconds today; then 200 null
  loops). The self-test took 9 minutes 19 seconds of processor time.
  The log is not edited. Tier C; literature tier L. Downloaded
  files are not redistributed.

## 7. Choices and changes made in preparing this test

1. **Verdict form:** classes, not the spline. Classes need no
   assumption on the curve and handle results under the limit; the
   spline runs through fill values.
2. **Classes within wave**, and results under the limit ranked first
   rather than by fill value over creatinine. E11's variable ranked a
   diluted "not detected" above a real low value.
3. **The second bar of D1** (classes add to the straight line) was
   not in the brief. Without it a plain straight-line effect would
   confirm a "shape".
4. **Sizes of the registered effects** (U of 2.0; mixture 1.25) were
   written before the self-test was run. The preparer knew from a
   rough formula that a U of 1.5 would be unreadable with 176 deaths.
   The mixture size was not changed after its power was seen (0.54).
5. **"Five of nine" for REFUTED** was written before the gate was run
   on the real design, which reads four. It was not lowered.
6. **The mixture model was changed during preparation, before any
   mixture count was set against death.** First draft: M alone
   (power 0.89 on the real design). The preparer then saw that M
   alone would restate the seen results of E11 in the same people,
   and added the straight-line terms. Power fell to 0.54: D2 will be
   UNINFORMATIVE. The first draft would have given a verdict; it
   would not have been a blind one.
7. **A chance failure in the self-test, kept on record.** With the
   main seed, the simulated null world was flagged: PFOA passed
   (p 0.0034 and 0.011). Over 300 further null worlds the rule passed
   for at least one of five chemicals in 2.3 % of worlds, and 0.53 %
   of 1,500 class tests fell under 0.005: the test has its nominal
   size. The null world now has its own seed. That first self-test
   also failed two checks of its own making: one simulated world
   mixed a planted mixture with planted shapes, and each leaked into
   the other. The worlds were separated.
8. **The power formula of the gate was corrected during
   preparation.** The first formula took the share of information
   left after adjustment at no effect. Over 520 simulated worlds it
   gave 0.59 for the mixture where the simulated power was 0.53. The
   share is now taken under the registered effect (0.54 for 0.48 in
   the last self-test). For the U the two formulas give the same
   numbers to 0.01, and the set of readable chemicals on the real
   design did not change. The self-test check was rewritten at the
   same time: mean excess at most 0.05 over the configurations and
   largest at most 0.15, in place of "at most 0.10 each", which one
   configuration in forty fails by chance alone.
9. The brief expected 200 to 500 cancer deaths per chemical. The logs
   show 118 to 176, and 510 for lead only.
10. The self-test was run four times in full during preparation (two
    failures recorded above, two passes) and stopped once. The
    delivered `selftest.txt` is the last one, on the delivered script.

## 8. Changes made by the audit (2026-11-22, before the run)

A second language model read the pre-registration, the script, the
helper scripts and their saved outputs. It did not run the analysis.

**No registered rule, bar, seed, order or effect size was changed.**
The analysis functions of the script are untouched. Only the
self-test was extended.

1. **Two checks added to the self-test.** The audit changed lines in
   a copy of the script and looked whether the self-test noticed.
   - Second bar of D1 removed: noticed (world A2).
   - Gate computed at 0.05 instead of 0.005: noticed (world D).
   - "The coefficient of M must be positive" removed from D2: **not
     noticed**. Check added: the count of world A2 is turned round by
     hand; it gives p 1.1e-05 with a negative coefficient, and D2 must
     not be confirmed.
   - The straight-line terms removed from the mixture model: **not
     noticed**. Check added, world A3: a straight line of 1.5 per
     standard deviation on bisphenol A, MnBP and MEHHP, no mixture
     effect. The count alone gives 1.71 [1.60, 1.82]; the registered
     test gives 0.97 [0.86, 1.10], p 0.65, and D2 must not be
     confirmed.
   Both mutated copies now fail the self-test. The new checks use
   their own random stream (seed 36); every other line of the
   self-test output is identical to the one before. The delivered
   `selftest.txt` is the new one: PASS, 495 seconds of processor time.
2. **One more thing seen on the real files by the audit, no outcome
   involved.** The number of people per class of serum cotinine that
   K3 will build on the lead subsample: 5,389, 5,182, 5,192 and 5,185;
   17 % to 30 % of the results tied at the lowest value, by wave. This
   was looked at because a wave with over half of its results tied
   would have left class 1 empty and made K3 fail for a reason of
   coding. It does not. No death was read against a class.
3. **Sources re-opened by the audit.** The E11 and E12 numbers of
   section 0 against the two logs; the sentence on the square root of
   two and the name of `URXTCC` in the saved documentation pages; the
   two DOI on Crossref (titles, journals, and the quoted words of the
   abstract of Vandenberg et al.). All as written. The article of
   Carrico et al. was put online on 2014-12-24; "2015" is the volume
   year, from memory, unverified.
4. **Not changed, and to be known when reading the result.**
   - PFOA is read at a gate number of 0.81. In the self-test its
     simulated power is 0.71 for a gate number of 0.80. Its real
     power is probably a little under 0.80. This can only matter for
     reading a PFOA line that does not pass; it does not raise the
     chance of a false CONFIRMED.
   - In the self-test, 7.7 % of 300 null class tests fall under 0.05
     and 4 of 300 under 0.005 (1.5 expected). The three tests of a
     world share their people, so this is within chance, but it is
     not below it. K4 is the guard on the real data.
   - The first of the three dry runs on the real design was not
     saved; the two saved ones give the same readable set.
   - "Loop iteration 60" in the header is to be filled by the
     main session.
