# Pre-registration — E14, the decline over the years, and the biological model continued

**Registered 2026-11-21, before any of the quantities below was
computed, and before any answer on years smoked was read** (column
names read only). Loop iteration 39. Written by a language model; not
reviewed by a human.

Request from the owner: look at the decline of cancer over the years,
and continue the bottom-up biological model.

## 0. What has been seen, said first

E13, on the same people: the model fitted on 1999–2004 expects 553
cancer deaths in 2005–2014 and 502 occurred (ratio 0.908, 0.832–0.984);
by fifth of risk 0.51, 0.80, 0.85, 0.86, 0.95; concordance 0.853. **The
back-test waves have therefore been looked at once.** What is new here
is tested as stated in each line; the model's new terms are still
fitted on 1999–2004 only.

What the literature says (abstract only, tier L): in the United States
the cancer death rate rose until 1991 and then fell continuously to
2017, by 29 % overall, which is about 1.3 % a year, with a faster fall
for lung cancer (Siegel, Miller, Jemal 2020, doi 10.3322/caac.21590).

Two different explanations of the 9 % over-prediction are possible, and
they are separated below:

- **Calendar time.** Deaths from cancer fall year after year (fewer
  smokers, earlier detection, better treatment). The model ignores it.
- **Time since the examination.** The people kept have no past cancer
  and were well enough to be examined; in the first years after the
  examination they die less of cancer than their age predicts. The later
  waves have a shorter follow-up, so this weighs more on them.

## 1. The model, version 2 (fixed here)

Age a in decades; calendar year y(a) = examination year (middle of the
two-year wave) + years since examination.

    rate(a) = c_s · (a + θ·D)^(k−1) · (1 + Cd/Cd0)^m · exp(p·I + q·M)
              · exp(−δ·(y − 2010)) · h^[first two years after examination]

New biological terms:

1. **Years smoked as added biological time** (θ). Each year smoked
   advances the count of events as θ extra years of age would: the
   "effective age" is a + θ·D, with D the years of regular smoking up
   to the examination (current smokers: age minus age started; former:
   age stopped minus age started; never: 0; held fixed after the
   examination). This is the multistage reading of the dependence of
   risk on duration of smoking, and the counterpart of E7 (tobacco
   advances the epigenetic clock).
2. **Metabolic promotion** (q). M is the mean of the standardised
   waist circumference, log gamma-GT and glycated haemoglobin
   (standardised on the fitting waves).
3. **Calendar decline** (δ, per year) and **entry effect** (h).

Nested models, each fitted by maximum likelihood on **waves 1999–2004
only** (their follow-up runs to 2019, so calendar time varies inside
them), on the people with all inputs known:

- M0: the E13 model. M1: M0 + δ. M2: M1 + h. M3: M2 + θ. M4: M3 + q.

Intervals of fitted numbers: from the numerical curvature of the
likelihood (95 %).

## 2. Part A — the decline

- A1: in M2 fitted on 1999–2004, δ > 0 with lower bound above 0.
  **The model expects this to be UNINFORMATIVE**: with about 600 deaths
  a fall of 1.3 % a year is close to what can be seen.
- A2: h < 1 with upper bound below 1 (entry effect), same fit.
- A3 (the back-test): on 2005–2014, the observed/expected ratio of M2
  is closer to 1 than that of M0, and its bootstrap interval contains 1.
- A4 (description, all eight waves together, not a back-test): M2
  refitted on 1999–2014 gives δ > 0 with lower bound above 0.
- A5: that δ lies between 0.5 % and 3 % a year (compatible with the
  national figure).
- Reported without prediction: observed/expected of M0 by calendar
  period (to 2009, 2010–2014, 2015–2019) and by time since examination
  (0–2, 2–5, 5–10, more than 10 years), all waves.

## 3. Part B — the model continued

- B1: θ > 0 with lower bound above 0 (fit of M3 on 1999–2004).
- B2: on 2005–2014, M3 has a higher log-likelihood than M2 (difference
  per person, 500 bootstraps, lower bound above 0).
- B3: q > 0 with lower bound above 0 (fit of M4).
- B4: on 2005–2014, M4 has a higher log-likelihood than M3 (same).
- B5: on 2005–2014 the concordance of M4 is higher than that of M0
  (lower bound of the difference above 0). **The model expects this to
  fail**: twelve tests so far found nothing that ranks better than age
  and tobacco.
- B6: the biological form costs nothing: a free Cox model given the
  same inputs (age, age squared, sex, cadmium, inflammation index,
  years smoked, metabolic index), fitted on the same early waves, does
  not exceed M4 in concordance by more than 0.010 (upper bound).
- B7: for M4 the observed/expected ratio stays between 0.7 and 1.4 in
  each fifth of predicted risk with at least 20 expected deaths.

Model output, tier X, no prediction: θ read as "years of effective age
per year smoked"; rate ratios for 30 years smoked at age 60, for the
metabolic index at the 90th against the 10th percentile, and for ten
calendar years.

## 4. Controls

- K1: self-test: on synthetic data generated from M4 with delayed
  entry, the fit recovers k within 0.5, θ within 0.15, δ within 0.010
  a year, m, p, q within 0.1.
- K2: M0 fitted on the E13 sample reproduces E13 (k 5.72, ratio 0.908,
  to the printed digits). If not, the run is UNINFORMATIVE.
- K3: at least 400 cancer deaths in each period on the common sample.
  If not, the run is UNINFORMATIVE.
- A fitted number whose curvature cannot be computed makes its own line
  UNINFORMATIVE only.

## 5. Verdict

| Outcome | Verdict |
|---|---|
| K2 or K3 fails | UNINFORMATIVE |
| A3 confirmed | the over-prediction of E13 is accounted for by calendar time and time since examination, learnt on the early waves alone |
| A3 refuted | it is not; the log says which of the two the data point to |
| B2 or B4 confirmed | the added biological term improves prediction of later waves |
| B2, B4 refuted | the added terms are compatible with the data but predict nothing more |

One run of `sim/mechanistic_model_v2.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 6. What a pass would not mean

- That fewer cancers occur: the outcome is **death** from cancer; a
  fall can come from fewer cancers, earlier detection or better
  treatment, and these data cannot separate them. Nothing here speaks
  about cancers in children.
- In the early waves alone, calendar time and time since examination
  move together (examinations span six years only); δ and h are
  separated by their shape, which is a weak separation. The all-wave
  fit (A4) separates them better but is not a back-test.
- That the model is true; that years smoked, cadmium, inflammation or
  the metabolic index are causes; anything for a person. United States,
  unweighted, all cancers together. Nothing here is advice.

Kill criterion: four hours.
