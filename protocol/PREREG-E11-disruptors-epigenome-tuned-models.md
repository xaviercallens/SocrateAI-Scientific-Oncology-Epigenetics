# Pre-registration — E11, measured disruptors and later cancer death; all epigenetic biomarkers together; properly tuned models

**Registered 2026-11-21, before any chemical level was related to
mortality, before any epigenetic biomarker other than those of E5–E8
was related to anything, and before any tuned model was fitted.** Loop
iteration 36. Written by a language model; not reviewed by a human.

Question from the owner: extend to more of the parameters studied
earlier and to more innovative models, with recent research; check
genetics, epigenetics and the biological disruptors.

## 0. What cannot be checked here, said first

**Genetics.** The public files of the survey contain no genetic data
(to the model's knowledge they are restricted; unverified). Nothing in
this programme can test a gene. What the literature says, abstract only
(tier L): in 203,691 Nordic twins followed for a median of 32 years,
the heritability of cancer overall was 33 % (30–37), higher for
melanoma (58 %) and prostate (57 %) (Mucci et al. 2016, doi
10.1001/jama.2015.17703). So about a third of the variation in cancer
risk between people is attributed to inherited differences — a part our
models cannot see at all.

**The newest models.** Recent preprints (titles and first lines only,
via alphaXiv; tier X) report that tabular foundation models now
outperform gradient-boosted trees on classification benchmarks and are
being adapted to survival analysis (for example arXiv 2602.11139,
2610.22242, 2601.22259). None of them is installed here and none is
tested. This file tests properly tuned versions of the classical
families instead.

## 1. What has already been seen

- E2, E3: who carries which chemical (work, income, organic food). The
  relation of any chemical to **death** was never computed.
- E5–E8: GrimAge2, its ten components, Horvath, Hannum, PhenoAge,
  DunedinPoAm against cancer death. Horvath at fixed tobacco,
  body-mass index and waist: 1.153 (0.991–1.341). The other biomarkers
  of the file (SkinBlood, Zhang, Lin, Weidner, Vidal-Bralo, Yang,
  telomere estimate, six cell proportions) were never looked at.
- E10-b, same sample and variables as Part C below: formula with age,
  sex, tobacco 0.824; formula with 34 variables 0.819; boosted trees
  0.812; an untuned neural network 0.553, on one locked 40 %. **Part C
  re-uses these people**; it replaces the single split by five-fold
  cross-validation with all tuning done inside each fold.

## 2. Part A — measured disruptors and later death from cancer

Adults without a past cancer, waves 2005–2014 (the chemical subsamples,
about one person in three). Ten measurements: urinary bisphenol A, two
phthalate metabolites (MnBP, MEHHP), DMTP, TCPy, 3-PBA, 2,4-D, each
divided by creatinine; serum PFOS and PFOA; blood lead. Cox model with
age, age squared, sex, wave, smoking status and log cotinine; hazard
ratio per standard deviation of the logarithm. Intervals at 95 % and
Bonferroni for ten (99.5 %).

- Control KA: in the same model without cotinine, cotinine has a hazard
  ratio above 1 with 95 % lower bound above 1 on the bisphenol
  subsample. If not, Part A is UNINFORMATIVE.
- A chemical with fewer than 80 cancer deaths is UNINFORMATIVE alone.
- A1 (**the owner's first hypothesis, in adults**): at least one of the
  nine disruptors or pesticides has a hazard ratio above 1 with a
  Bonferroni lower bound above 1.
- The model expects A1 to fail for lack of deaths: with about 150 to 200
  deaths per chemical, only a hazard ratio above about 1.25 per standard
  deviation could be seen. The script prints, for each chemical, the
  smallest effect it could have detected.

## 3. Part B — all epigenetic biomarkers together

NHANES 1999–2002, adults with epigenetic biomarkers and without a past
cancer. Base model: age, age squared, sex, cycle, smoking status, log
cotinine. Epigenetic set: the 24 biomarkers of the file (clocks,
GrimAge components, telomere estimate, pace) and six cell proportions.

- B1: base plus the whole set, ridge-penalised Cox with the penalty
  chosen inside each training fold, beats the base model in concordance
  (5 folds repeated 10 times; lower bound of the gain above 0).
- B2: with smoking status, cotinine **and the methylation estimate of
  pack-years** in the model, at least one of the other 29 biomarkers has
  a hazard ratio whose Bonferroni interval (for 29) excludes 1.
- The model expects both to fail.

## 4. Part C — properly tuned models

Same sample, outcome and 34 variables as E10 Part B (death from cancer
within ten years, waves 1999–2008). Five outer folds, stratified, seed
2026; every choice of setting is made inside the training folds.

- Base: logistic regression on age, age squared, sex, smoking status,
  cotinine.
- L: ridge logistic regression on all variables, penalty tuned.
- S: the same with spline terms for the continuous variables (a
  formula that allows curves).
- G: gradient-boosted trees, tuned over learning rate, tree size and
  penalty.
- N: a neural network trained with a loss weighted for the rare
  outcome, stopped on an inner validation sample, weight decay and size
  tuned, three random starts averaged.
- K: the average of the ranks given by L, G and N.

Metric: area under the ROC curve of the pooled out-of-fold predictions;
differences by 500 bootstraps of people.

- Control KC: N reaches at least 0.75. Otherwise its lines are
  UNINFORMATIVE (the network did not learn, as in E10).
- C1: G beats L. C2: N beats L. C3: K beats L. C4: S beats L (curves
  matter). C5: the best of L, S, G, N, K beats the base model. Each:
  lower bound of the difference above 0.
- The model expects C1 to C3 to fail and does not know for C4 and C5.

## 5. Verdict

| Outcome | Verdict |
|---|---|
| A1 confirmed | a measured disruptor goes with later death from cancer at fixed tobacco |
| A1 refuted | no measured disruptor is shown to; the test could only see large effects |
| B1 or B2 confirmed | blood methylation adds to tobacco for cancer death in this cohort |
| B1, B2 refuted | it does not, with 200 deaths |
| any of C1–C3 confirmed | a properly tuned elaborate model ranks better than a tuned formula |
| C1–C3 refuted | it does not, on these measurements |

No control here blocks the whole run except a failed positive control
within its own part: the two previous tests were stopped by bars set
without knowing the counts, and the bars below are tied to what each
line needs.

One run of `sim/disruptors_epigenome_models.py`. No change after seeing
the output; any change goes to `protocol/AMENDMENTS.md` with its
direction.

## 6. What a pass would not mean

Not a cause; death from cancer, all types together; one sample of blood
or urine, which for bisphenol A, phthalates and most pesticides
reflects a few days; United States, unweighted; no marker detects a
cancer; nothing here is advice.

Kill criterion: four hours.
