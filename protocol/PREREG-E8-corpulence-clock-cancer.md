# Pre-registration — E8, corpulence and the epigenetic clock; and the clock without tobacco as a predictor of cancer death

**Registered 2026-11-21, before any look at waist, weight history, body-mass
classes, or the clock by corpulence beyond the single figure of E6.**
Loop iteration 33. Written by a language model; not reviewed by a human.

Question from the owner: look deeper at "corpulence accelerates the
clock" and at "acceleration of the clock can induce more cancer".

**On the second part.** No analysis of this cohort can show that the
clock *induces* anything: it is read once, in blood, and it is a summary
trained to predict death. What can be tested is whether the part of the
clock that is **not tobacco** goes with later death from cancer. E6
already answered for GrimAge2 (1.068, 0.847 to 1.345: no). This file
registers the remaining ways to ask.

## 0. What has already been seen

- E6: body-mass index and GrimAge2 acceleration at fixed tobacco and
  income, +0.218 (+0.176 to +0.259). **F1 and F2 below are expected.**
- E6: none of the components of GrimAge (leptin, CRP, PAI-1, HbA1c
  among them) predicts cancer death at fixed tobacco.
- E5 and post-hoc: the Horvath clock, not built on smoking, predicts
  cancer death with declared tobacco in the model: 1.227; 1.194 (1.030
  to 1.384) without people who had a past cancer; 1.185 (1.016 to 1.383)
  leaving out the first two years. **G3 is therefore partly seen**; what
  is new in G3 is the methylation estimate of smoking and corpulence in
  the model, and G4.
- E7: Horvath is slightly higher in current smokers (0.545).
- Not seen: waist; body-mass classes; weight history; body-mass index as
  a predictor of cancer death; anything by obesity.
- The weight-history files were downloaded; column names only.

## 1. Data and definitions

- As E5–E7. "Fixed tobacco" = declared status, log cotinine and the
  methylation estimate of pack-years. People who report a past cancer
  are left out of the cancer-death analyses.
- Measured: body-mass index (BMXBMI), waist (BMXWAIST), height.
  Reported: weight ten years ago (WHD110), weight at 25 (WHD120),
  greatest weight (WHD140), current (WHD020), one year ago (WHD050);
  pounds; refusals and "don't know" codes dropped. Past body-mass index
  = reported weight / measured height squared.
- Body-mass classes: under 18.5; 18.5–25; 25–30; 30–35; 35 and above.
- Intervals 95 % (1,000 bootstraps, seed 2026; model-based for hazard
  ratios), except F5 where four components are tested: 98.75 %.

## 2. Controls

- K1: reported current weight against measured weight, Spearman ≥ 0.90.
- K2: at least 150 cancer deaths without a past cancer.
- K3: at least 800 never smokers with a body-mass index.

## 3. Predictions

Part F — corpulence and the clock:
- F1: waist and GrimAge2 acceleration at fixed tobacco: Spearman > 0,
  lower bound > 0.
- F2: body-mass index and acceleration **in never smokers**: > 0, lower
  bound > 0.
- F3 (dose): in never smokers, the median acceleration rises at each
  step across the four classes from 18.5–25 to 35 and above.
- F4 (**memory of past weight**): at fixed tobacco and fixed **current**
  body-mass index, the body-mass index of ten years earlier still goes
  with more acceleration: partial Spearman > 0, lower bound > 0.
- F5 (which parts of the clock): at fixed tobacco, at least three of the
  methylation estimates of leptin, CRP, PAI-1 and HbA1c go with
  body-mass index (> 0, 98.75 % lower bound > 0).
- F6 (other clocks): at fixed tobacco, body-mass index goes with more
  acceleration for at least two of Horvath, Hannum, PhenoAge,
  DunedinPoAm.

Part G — the clock without tobacco, and death from cancer:
- G1: body-mass index predicts death from cancer at fixed tobacco:
  hazard ratio per standard deviation > 1, lower bound > 1. **The model
  does not expect this to pass** in adults over 50, where illness
  lowers weight.
- G2: among people with a body-mass index of 30 or more, GrimAge2
  acceleration at fixed tobacco predicts cancer death (lower bound > 1).
- G3 (a clock not built on tobacco): Horvath acceleration predicts
  cancer death at fixed tobacco, body-mass index and waist (lower bound
  > 1).
- G4: G3 for deaths five years or more after the blood sample.
- G5: G3 in never smokers alone.

Descriptive, tier X: acceleration by class of weight at 25 and of
greatest weight; people who lost 5 % of their weight or more in the last
year, and their cancer deaths; G3 for Hannum, PhenoAge, DunedinPoAm;
G2 below 30.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| F2, F3 confirmed | corpulence goes with a faster clock, without tobacco and with dose |
| F4 confirmed | the clock keeps a trace of past weight beyond present weight |
| G3 and G4 confirmed | a clock not built on tobacco goes with later cancer death beyond measured tobacco and corpulence; a marker, not a cause |
| G1, G2, G3 refuted | no path from corpulence or from a tobacco-free clock to cancer death is seen here |

One run of `sim/corpulence_clock.py`. No change after seeing the output;
any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Not causal in either direction: corpulence may speed the clock, or
  illness may change both; the clock is a marker.
- One blood sample; past weights are recalled, not measured.
- Death from cancer, all cancers together: cancers linked to obesity
  cannot be separated in the public file.
- Adults aged 50 or more, 1999–2002, United States, unweighted.
- Not a test, not advice about weight.

Kill criterion: three hours.
