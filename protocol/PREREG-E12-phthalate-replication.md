# Pre-registration — E12, replication of one suggestive result in waves never used for it

**Registered 2026-11-21, before the phthalate files of 1999–2004 were
read (column names and row counts only).** Loop iteration 37. Written by
a language model; not reviewed by a human.

## 0. What has been seen, and why this file exists

E11, Part A (waves 2005–2014, ten chemicals, 176 cancer deaths): no
chemical passed the correction for ten tests (A1 REFUTED). One came
close: the phthalate metabolite MnBP, hazard ratio of death from cancer
1.207 (1.035–1.408) per standard deviation of the logarithm, at fixed
tobacco. Bisphenol A: 1.144 (0.994–1.317).

Checks made **after** seeing that output (post-hoc, tier X): MnBP with
income and education 1.259; with body-mass index 1.258; with urinary
creatinine as a covariate 1.285 (1.087–1.519); leaving out the first
two years 1.227 (1.042–1.444). Bisphenol A stays near 1.15 with an
interval that touches 1.

One result picked among ten after the fact is exactly what chance
produces. The only honest way to believe it is to predict it in data
that have not been used: the waves 1999–2000, 2001–2002 and 2003–2004
also measured MnBP in urine, in other people, and have longer follow-up.

## 1. Data and model

NHANES 1999–2004, adults aged 20 or more without a reported past
cancer, phthalate subsample; public-use mortality to 2019; unweighted.
MnBP = URXMBP / URXUCR, logarithm, standardised. Cox model exactly as
E11 Part A: age, age squared, sex, wave, smoking status, log cotinine.

Known difference of measurement (from the model's memory, unverified):
in 1999–2000 the laboratory did not separate MnBP from its isomer; the
value there is their sum.

## 2. Predictions

- R1 (**the only confirmatory test**): hazard ratio of MnBP above 1,
  95 % lower bound above 1. One test, one direction: no correction.
- R2: the same with income ratio, education, body-mass index and log
  urinary creatinine added to the model.
- R3: bisphenol A, measured in 2003–2004 only: reported; expected to
  have fewer than 80 cancer deaths and to be UNINFORMATIVE.

Controls: cotinine, in the same model without itself, has a hazard
ratio above 1 with lower bound above 1; at least 100 cancer deaths for
R1, otherwise UNINFORMATIVE.

Descriptive, tier X: two other phthalate metabolites (MEP, MBzP);
MnBP in all eight waves together; MnBP leaving out the first two years.

## 3. Verdict

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| R1 confirmed | the association of this phthalate metabolite with later cancer death is found again in independent waves |
| R1 refuted | not found again; the E11 figure is best read as chance among ten tests |

One run of `sim/phthalate_replication.py`. No change after seeing the
output.

## 4. What a pass would not mean

- Not a cause. One urine sample reflects a day or two of exposure;
  people with more of this metabolite differ in income (E2), products
  used, medicines (some coatings contain it) and health.
- Death from cancer, all types together; United States; unweighted.
- Nothing about children, about epigenetics, or about any other
  chemical. Not advice.
