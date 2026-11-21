# Pre-registration — E6, which part of the epigenetic clock links income to death from cancer?

**Registered 2026-11-21, before any component of the clock other than the
pack-years estimate was read or related to anything.** Loop iteration 31.
Written by a language model; not reviewed by a human.

## 0. What has already been seen (E5 and its post-hoc checks)

- GrimAge2 acceleration goes with lower income (−0.199; −0.143 at fixed
  tobacco) and with later death from cancer (1.482; 1.337 at fixed
  tobacco; 1.245 without people who had a past cancer; 1.316 in never
  smokers, 75 deaths).
- **The methylation estimate of pack-years has been seen**: 1.481 alone,
  1.351 beyond declared tobacco; income −0.125, −0.045 beyond tobacco;
  1.143 (through 1) in never smokers. Anything below about that
  component is therefore not new.
- The nine other components (GDF15, B2M, cystatin C, TIMP1,
  adrenomedullin, PAI-1, leptin, CRP, log HbA1c) have **not** been
  looked at. Column names only.
- Learned from E5 and applied here from the start: people who report a
  past cancer at examination are **left out** of every analysis of
  cancer death.

## 1. Data and definitions

- As E5 (`sim/epigenetic_clocks.py`): NHANES 1999–2002 epigenetic
  biomarkers, public-use mortality to 2019, unweighted.
- The ten methylation components of GrimAge: GDF15Mort, B2MMort,
  CystatinCMort, TIMP1Mort, ADMMort, PAI1Mort, LeptinMort, PACKYRSMort,
  CRPMort, logA1CMort. Each is residualised on age, age squared, sex and
  cycle, then standardised.
- "At fixed tobacco": declared status (never / former / current), log
  cotinine **and the methylation estimate of pack-years**.
- Ten components are tested: intervals are **99.5 %** (Bonferroni for
  ten), from 2,000 bootstraps for correlations and from the model for
  hazard ratios (±2.81 standard errors).
- Measured in blood in the same people: C-reactive protein (LBXCRP),
  glycated haemoglobin (LBXGH), lead (LBXBPB), body-mass index.

## 2. Controls

- K1: the methylation estimate of CRP goes with measured CRP: Spearman
  ≥ 0.20.
- K2: the methylation estimate of HbA1c goes with measured HbA1c:
  Spearman ≥ 0.20.
- K3: at least 150 cancer deaths among people without a past cancer.
- K4: self-test of the code on synthetic data.

## 3. Predictions

- N1 (tobacco dominates): among the ten, the pack-years estimate gives
  the largest shrinkage of the income coefficient for cancer death when
  added alone to age, sex, cycle and income.
- N2 (**something other than tobacco**): at least one of the nine other
  components satisfies both (a) Spearman with income below 0 at fixed
  tobacco, 99.5 % upper bound below 0; (b) hazard ratio for cancer death
  above 1 at fixed tobacco, 99.5 % lower bound above 1. The model
  expects the inflammation component (CRP) if any.
- N3: GrimAge2 acceleration still predicts cancer death at fixed tobacco
  (as defined above, with the pack-years estimate): hazard ratio above 1,
  95 % lower bound above 1.
- N4 (what goes with acceleration): at fixed tobacco and income, blood
  lead goes with more GrimAge2 acceleration (Spearman > 0, 95 % lower
  bound > 0), and so does body-mass index.

Descriptive, tier X: each component in never smokers; measured CRP and
measured HbA1c as predictors of cancer death; each component in the
low-income and the high-income half.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| K1, K2 or K3 fails | UNINFORMATIVE |
| N2 confirmed | a part of the clock other than tobacco links income and cancer death (named in the log) |
| N1 confirmed, N2 and N3 refuted | the link seen in E5 is tobacco, recorded by methylation |
| N2 refuted, N3 confirmed | something beyond tobacco remains in the clock, but no single component carries it |

One run of `sim/grimage_components.py`. No change after seeing the
output; any change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Not causal. Each component is a methylation **estimate** of a blood
  protein, trained elsewhere; it is not the protein.
- The components are correlated with each other; "which one" is a
  statistical attribution, not a mechanism.
- Blood; adults aged 50 or more; death, not incidence; United States.
- Nothing about endocrine disruptors or children.

Kill criterion: three hours.
