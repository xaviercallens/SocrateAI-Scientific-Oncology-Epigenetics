# Pre-registration — E13, a biological model written first, then back-tested

**Registered 2026-11-21, before the model below was fitted to anything,
and before any family-history answer was read.** Loop iteration 38.
Written by a language model; not reviewed by a human.

Request from the owner: instead of looking for the proof in the data,
reverse the approach: write a biological model of how cancer arises,
with a hereditary base (cancers of parents, grandparents, uncles and
aunts), perturbed by cadmium, inflammation and possibly disruptors, and
back-test it on the data we have.

## 0. What the data allow, said first

- **Heredity.** The survey does not ask about cancers of parents,
  grandparents, uncles or aunts. The only family history of cancer it
  records is **prostate cancer in male blood relatives**, asked of men
  aged 40 or more in 2003–2008 (column names read; no answer read).
  That is the only measured hereditary base available. For everyone
  else heredity stays unobserved.
- **What has been seen** (E9–E12), on the same people: tobacco 2.88;
  cadmium accounts for 42 % of the smoking link; red cell distribution
  width, albumin and CRP go with cancer death; a formula with age, sex
  and tobacco ranks at 0.82 and nothing has beaten it; no disruptor is
  shown. **The model below is therefore written knowing these
  results.** What is new is its fixed form, and a test in time: fitted
  on early waves, read on later ones.

## 1. The model (fixed here)

A multistage model of the Armitage–Doll kind: a cell line becomes a
cancer after k successive rare events; each event has a rate; the rate
of cancer at age a is then proportional to a^(k−1) times the product of
the rates. Three biological ideas are built in:

1. **Accumulated damage.** A mutagen raises the rate of the early
   events. Its measure here is blood cadmium, which accumulates over
   decades (and is, as said in E10, also a marker of the amount
   smoked): factor (1 + Cd/Cd0)^m, with Cd0 the median cadmium of never
   smokers in the fitting waves.
2. **Promotion.** Inflammation speeds the multiplication of cells that
   already carry events: factor exp(p · I), with I the mean of the
   standardised log white cells, red cell distribution width and minus
   albumin.
3. **Hereditary base.** An inherited susceptibility multiplies the
   rate: factor φ for a man who reports prostate cancer in a male blood
   relative; 1 otherwise or when not asked.

So, for a person of sex s with constant exposures:

    rate(a) = c_s · a^(k−1) · (1 + Cd/Cd0)^m · exp(p·I) · φ^G

Five numbers are fitted (c for each sex, k, m, p), by maximum
likelihood on the age scale with entry at the age of examination, on
the **waves 1999–2004 only**. φ is fitted on the men of 2003–2004 who
were asked. Nothing is fitted on 2005–2014.

## 2. The back-test (waves 2005–2014, never used to fit this model)

- T1 (shape): the fitted k lies between 4 and 8 (the classical range
  for the rise of cancer mortality with age).
- T2 (calibration in time): the number of cancer deaths the model
  expects in 2005–2014, given each person's age and follow-up, is
  within 20 % of the number observed (ratio observed/expected between
  0.80 and 1.25).
- T3 (calibration by level): across the five fifths of predicted risk,
  the observed/expected ratio stays between 0.6 and 1.6 in each fifth
  with at least 20 expected deaths.
- T4 (ranking): on 2005–2014 the concordance of the model is not lower
  than that of a free Cox model with age, age squared, sex, smoking
  status and cotinine fitted on the same early waves, by more than
  0.010 (upper bound of "free minus model" below 0.010, 500
  bootstraps).
- T5 (the biological form costs nothing): the same against a free Cox
  model given the same three inputs (cadmium, inflammation index, sex)
  and a free age curve.
- T6 (heredity, where it is measured): among men aged 40 or more asked
  in 2003–2008, reporting prostate cancer in a male blood relative goes
  with reporting one's own prostate cancer: odds ratio above 1, 95 %
  lower bound above 1 (adjusted for age). This is cross-sectional.
- T7: the same family history and later death from **any** cancer:
  reported; expected to be UNINFORMATIVE (few deaths, and prostate
  cancer is a small part of cancer deaths).

Perturbations of the model (tier X, model output, no prediction): the
rate ratio the fitted model gives for cadmium at the 90th against the
10th percentile, for the inflammation index likewise, for heredity, and
for their combinations; and the gain in concordance when each of the
nine disruptors of E11 is added as a further promotion factor on the
people who have it.

## 3. Controls

- K1: self-test: on synthetic data generated from the model with
  delayed entry, the fit recovers k within 0.5 and m, p within 0.1.
- K2: the optimiser converges on the fitting waves.
- K3: at least 400 cancer deaths in each period.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| K2 or K3 fails | UNINFORMATIVE |
| T2, T3, T4 confirmed | a biological model with five fitted numbers, written in advance, predicts later waves as well as a free statistical model |
| T2 or T3 refuted | the model does not hold in time; the log says where |
| T4 refuted | the biological form loses information that a free model keeps |

One run of `sim/mechanistic_backtest.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- **That the model is true.** Many different mechanisms give the same
  power law in age; a good back-test shows the model is compatible with
  the data, not that cells behave this way.
- That cadmium or inflammation are causes: they enter as measurements
  taken once.
- Anything about heredity beyond one cancer in men.
- Death from cancer, all types together; United States; unweighted.
- Not a tool for a person; nothing here is advice.

Kill criterion: four hours.
