# Pre-registration — E17, a model written at the level of the cell

**Registered 2026-11-21, before any of the quantities below was
computed.** Loop iteration 42. Written by a language model; not
reviewed by a human.

Request from the owner: continue with more mathematical modelling of
cell biology, and look at the latest work of Anthropic, of
bioinformatics researchers and of Google DeepMind on modelling cells.

## 0. What has been seen, and what the literature says

Seen (E13 to E16, same people): the reference model v4 counts k ≈ 5.7
abstract "events" on the age scale; years smoked count as added age;
the later waves have been read four times (observed/expected 0.961,
0.873–1.047; concordance 0.856). The answers on age at starting and
stopping smoking have been used only through their difference (years
smoked).

Literature (abstracts and announcements only, tier L, not re-run):

- Hazelton, Clements, Moolgavkar 2005 (doi 10.1158/1055-9965.EPI-04-0756):
  with the two-stage clonal expansion model on three cohorts, for lung
  cancer death, promotion is the dominant mechanism of smoking;
  initiation is less important.
- "Virtual cell" models (2025–2026) learn from single-cell measurements
  how a cell's gene activity responds to a perturbation: Arc
  Institute's State and the Virtual Cell Challenge 2026 (Cell,
  S0092-8674(26)00931-1); Google's C2S-Scale (cells written as
  sentences of genes) and Google DeepMind's AlphaGenome and AlphaGenome
  2 (from DNA sequence to gene regulation by cell type, November 2026).
  Ahlmann-Eltze, Huber, Anders (Nature Methods 2025): for predicting
  the effect of a gene perturbation, deep models did not beat a simple
  linear baseline; later comparisons depend on the metric.
- Anthropic (2026): a general model used as a research agent (Claude
  Science, a novel enzyme system found by agents, antibody design with
  partners); no cell simulator was found in the announcements.

**What follows from it for this programme.** These models work at the
scale of molecules inside one cell, over hours or days. Our data are
one blood sample and one death certificate per person, over twenty
years. None of them can be fitted or tested here. What can be done
here is the classical mathematical model of the cell population that
becomes a cancer, in which each number is a property of cells.

## 1. The model (fixed here)

Two-stage clonal expansion (Moolgavkar, Venzon, Knudson). In a tissue:

1. normal stem cells become **initiated** cells (first event), X per year;
2. an initiated cell divides (α per year) or dies or differentiates
   (β per year): its clone grows at the net rate g = α − β − μ;
3. at each division an initiated cell may become **malignant** (μ);
4. death from cancer follows the first malignant cell after a fixed
   **lag of 5 years**.

Only three combinations can be learnt from ages at death: r = X/α
(initiation), g (net clonal growth per year), ρ = αμ (conversion). The
cumulative hazard is exact (no simulation): with z solving
dz/ds = −(z − p)(z − q), z(T) = 0, where p, q = ½(−g ∓ √(g² + 4ρ)),

    H(T) = ∫₀ᵀ r(s) · (−z(s)) ds        (closed form on each period)

Each person's life is cut in three periods: before smoking, while
smoking (age started to age stopped), after stopping. **Current smokers
at the examination are assumed to go on smoking.** While smoking, one
cell property is multiplied:

- C0: none. C1: initiation r × e^(e1). C2: promotion g × e^(e2).
  C3: conversion ρ × e^(e3). C4: C2 + C1.

As in v4, sex, cadmium ((1 + Cd/Cd0)^m) and the inflammation index
(exp(p·I)) multiply the whole rate (they multiply r), and the entry
effect g(τ) = 1 − b·exp(−τ/s) multiplies the rate after the
examination. Intensity of smoking is not used. Same people as E14–E16.
Fitted by maximum likelihood on **waves 1999–2004 only**.

**Selection rule.** The cell model kept ("TSCE*") is C2 if S1 passes,
with C1 added if S3 passes. If S1 fails, it is the single-site model
(C1, C2, C3) with the highest likelihood, or C0 if none beats C0 by a
likelihood ratio of 3.84.

## 2. Predictions

- S1: promotion is supported: C2 against C0, likelihood ratio above
  3.84 and e2 > 0.
- S2: among C1, C2, C3, promotion has the highest likelihood (as in
  Hazelton 2005 for lung). Called decisive only if it leads both others
  by at least 2 units of log-likelihood. **The model expects the lead
  to be under 2 units** (all cancers together, about 550 deaths).
- S3: initiation adds to promotion: C4 against C2, likelihood ratio
  above 3.84 and e1 > 0. **Expected to fail.**
- S4 (back-test, 2005–2014): observed/expected of TSCE* between 0.90
  and 1.10, bootstrap interval containing 1.
- S5: TSCE* predicts the later waves better than v4 (log-likelihood
  difference per person, 500 bootstraps, lower bound above 0).
  **Expected to fail**: sixteen tests found nothing that predicts
  better than age and tobacco.
- S6: the cell-level form costs nothing for ranking: concordance of
  TSCE* minus that of v4 on 2005–2014, lower bound above −0.005.
- S7 (what v4 cannot represent: time since stopping): on 2005–2014,
  among former smokers split by years since stopping at the examination
  (under 10, 10 to 25, 25 or more), the observed/expected ratio of
  TSCE* lies between 0.75 and 1.33 in each group with at least 20
  expected deaths. The same ratios are printed for v4, and for never
  and current smokers, without prediction.

Reported without prediction (tier X, model output): doubling time of an
initiated clone (ln 2 / g) without and with smoking; the rate of a
60-year-old who smoked from 18, still smoking or stopped at 40 or 50,
against a never smoker; the rate at 85 against 75 compared with 65
against 55 (does the curve bend at old ages), for TSCE* and v4.
Sensitivity, log-likelihood on 1999–2004 and observed/expected only,
for TSCE*: lag 0 and 10 years; current smokers assumed to stop at the
examination.

## 3. Controls

- K1: self-test. (a) The closed form of H agrees with a numerical
  solution of the differential equation for a three-period life
  (relative error under 1e-6). (b) On synthetic lives generated from C2,
  the fit recovers g within 0.03 per year and e2 within 0.3, and C2 has
  a higher likelihood than C1 and C3.
- K2: v4 refitted on the same sample reproduces E16 (k 5.65, theta
  0.273, observed/expected 0.961). If not, the run is UNINFORMATIVE.
- K3: every person with years smoked above 0 has a known age at
  starting; if more than 2 % do not, the run is UNINFORMATIVE.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| K2 or K3 fails | UNINFORMATIVE |
| S4 and S5 confirmed | the cell-level model predicts the later waves better than the event-count model |
| S4 confirmed, S5 refuted | the cell-level model is compatible with the data and predicts no better; it is kept beside v4 as a second reading, not as a replacement |
| S4 refuted | the cell-level model is worse calibrated; v4 stays alone |

One run of `sim/cell_level_model.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- That cancers arise this way. Two stages with clonal growth and five
  or six stages without it give nearly the same curve of risk with age;
  ages at death cannot tell them apart.
- That tobacco "is" a promoter: with all cancers together, and one
  smoking history per person told from memory, which cell property
  moves is weakly constrained. A site with the highest likelihood is
  not a mechanism shown.
- That g, r, ρ are measured properties of real cells: they are numbers
  fitted to ages at death. Nothing here was measured in a cell.
- Anything for a person; anything about children. United States,
  unweighted. The later waves are read for the fifth time. Nothing here
  is advice.

Kill criterion: four hours.
