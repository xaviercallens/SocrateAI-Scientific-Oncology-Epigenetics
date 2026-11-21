# Pre-registration — E18, each factor placed on a cell property

**Registered 2026-11-21, before any of the quantities below was
computed.** Loop iteration 43. Written by a language model; not
reviewed by a human.

Request from the owner: keep the same (cell-level) model and improve it
with the other data and the research on obesity, inflammation,
disruptors, epigenetics and heredity.

## 0. What has been seen, and what the literature says

Seen (E11–E17, same people): no measured disruptor is associated with
cancer death after correction, and the one suggestive phthalate did not
replicate; the epigenetic biomarkers add nothing to ranking beyond
tobacco; a metabolic index (waist, gamma-GT, glycated haemoglobin) was
not shown in the event-count model (0.08, −0.05 to 0.22); family
history of prostate cancer goes with one's own prostate cancer (odds
ratio 1.96) but was uninformative for cancer death; in the cell model
of E17, smoking is best placed on clonal growth (promotion). The later
waves have been read five times.

Literature (abstracts only, tier L): chronic inflammation written as a
promoter in a two-stage clonal expansion model (Cox 2019, doi
10.1080/10408444.2019.1692779); an agent acting on proliferation and
on mutation with opposite consequences depending on age (Luebeck et
al. 2008, doi 10.1158/1055-9965.EPI-07-2878); Knudson's reading of
heredity as a first event already present in every cell.

## 1. The question, and the model

Base: the cell model kept in E17 (C2): initiation r, net clonal growth
g, conversion ρ, lag 5 years, smoking multiplying g while smoking,
entry effect; cadmium and the inflammation index multiplying r.

A factor Z (standardised) can be placed on one of three **sites**, for
the whole life: r × exp(a·Z), g × exp(a·Z) or ρ × exp(a·Z). The sites
differ in what they predict: a factor on r multiplies the rate by the
same amount at every age; a factor on g weighs more and more with age,
then less at very old ages.

The limit is stated now: each factor is measured **once**, in
adulthood, and is applied to the whole life. This is a strong
assumption, most of all for waist and for urine measurements.

## 2. Part A — the three factors measured in everyone (fitted on 1999–2004)

Inflammation index I (white cells, red cell distribution width,
albumin); cadmium dose; waist circumference (standardised within sex on
the fitting waves).

- For I and for cadmium: the model is refitted with the factor on g,
  then on ρ, instead of r (same number of fitted numbers). **Rule: the
  factor is moved if another site leads its present site by at least 2
  units of log-likelihood.**
- For waist: added on r, on g, on ρ (one more number). **Rule: kept on
  its best site if the likelihood ratio against the base exceeds 3.84
  and a > 0.**

Predictions:

- F1: inflammation fits better on clonal growth than on initiation
  (higher likelihood). Called decisive, and moved, only at 2 units.
  **Expected not to be decisive.**
- F2: cadmium stays on initiation (no other site leads by 2 units).
- F3: waist is kept by the rule. **Expected to fail** (E14).
- If the rule changes anything, the evolved model is refitted with all
  changes together and read on 2005–2014:
  F4: observed/expected between 0.90 and 1.10, bootstrap interval
  containing 1. F5: higher log-likelihood than the base on 2005–2014
  (500 bootstraps, lower bound above 0); **expected to fail**. The
  concordances are printed. If nothing changes, F4 and F5 are not
  applicable.

## 3. Part B — factors measured in a part of the people

The numbers of the model kept in Part A are **held fixed**. On the
people in whom a factor is measured (all waves where it exists; this is
not a back-test), two numbers are fitted: a level correction, and a for
the factor on one site. Likelihood ratio of a, for each of the three
sites.

- Disruptors and pesticides (nine, as in E11: bisphenol A, MnBP, MEHHP,
  DMTP, TCPy, 3-PBA, 2,4-D, PFOS, PFOA; logarithm, standardised).
- Epigenetics, 1999–2002: Horvath age and GrimAge2 as residuals on age,
  and the DunedinPoAm pace.
- Heredity: prostate cancer in a male blood relative (men aged 40 or
  more, 2003–2008), as 0/1.

A factor with fewer than 80 cancer deaths among the people measured
(for heredity: fewer than 10 among those with a family history) is
UNINFORMATIVE. Thirteen factors, three sites: a site "passes" if its
likelihood ratio exceeds the bar for 39 tests (chi-square, 1 degree of
freedom, 0.05/39: 10.4). The uncorrected figures are printed.

- F6: at least one disruptor passes on some site. **Expected to fail.**
- F7: at least one epigenetic measure passes on some site. **Expected
  to fail** for death from cancer (E6, E7, E11).
- F8: heredity passes on initiation. **Expected UNINFORMATIVE.**
- Lead (blood) is printed as a non-disruptor comparison, outside the 39.

## 4. Controls

- K1: self-test on synthetic lives: a factor planted on g (a = 0.06) is
  recovered within 0.03 and has a higher likelihood on g than on r or
  ρ; the two-number fit of Part B recovers a planted factor on r (0.3)
  within 0.1.
- K2: the base model reproduces E17 (g 0.087; observed/expected 0.946).
  If not, UNINFORMATIVE.

## 5. Verdict

| Outcome | Verdict |
|---|---|
| K2 fails | UNINFORMATIVE |
| The rule changes nothing in Part A, nothing passes in Part B | the cell model stays as in E17; the data do not say where these factors act |
| The rule moves or adds a factor, F4 confirmed | the cell model evolves; F5 says whether it predicts better |
| F6, F7 or F8 confirmed | reported as a candidate to replicate, not as an effect |

One run of `sim/cell_factors_model.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.
Time scales are per year throughout (the unit defect of E17 is not
repeated: no comparison with v4 is made here).

## 6. What a pass would not mean

- That the factor acts on that cell property. The site is read from how
  the association changes with age, in people measured once; reverse
  causation (an undiagnosed cancer raising inflammation), confounding
  and the mixing of all cancers can produce the same pattern.
- That a disruptor, obesity, or an epigenetic mark causes cancer, or
  does not: with these numbers of deaths, modest effects are invisible.
- Anything about heredity beyond one question on prostate cancer.
- Anything for a person; anything about children. United States,
  unweighted. Nothing here is advice.

Kill criterion: four hours.
