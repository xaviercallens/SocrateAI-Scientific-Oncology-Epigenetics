# Pre-registration — E3, pesticides, and does buying organic food go with lower exposure?

**Registered 2026-11-21, before any pesticide value or any answer to the
organic-food question was read.** Loop iteration 28. Written by a
language model; not reviewed by a human.

Questions from the owner, after E2: (a) add pesticides to the comparison
by work; (b) hypothesis: higher incomes buy more organic food and so
carry fewer endocrine disruptors; find a proxy for that.

## 0. What has already been seen

- E2 (`results/exposure_work_income_log.txt`): in the same survey,
  bisphenol A and MnBP are higher at low income, PFOS and PFOA higher at
  high income; manual work goes with more lead but not with more of the
  five disruptors. **Hypothesis (b) is therefore already contradicted
  for PFOS and PFOA by income alone**; what is new here is the
  organic-food answer itself and the pesticides.
- From the model's memory, not checked: published work reports lower
  urinary organophosphate metabolites in people who eat organic produce.
- Files downloaded; **only column names, row counts and the codebook
  text of the organic questions were printed** (the codebook shows the
  overall counts of answers: 1,553 yes and 3,107 no in 2007–08; 1,833
  and 3,227 in 2009–10). No value was related to anything.

## 1. Data and definitions

- NHANES public files as in E2, plus: OPD (cycles D, E, G), UPHOPM
  (E to H), CBQPFA (E, F).
- Pesticide measures, urine, divided by creatinine: DMTP (URXOP3,
  organophosphate insecticides), TCPy (URXTCC, chlorpyrifos), 3-PBA
  (URXOPM, pyrethroid insecticides), 2,4-D (URX24D, a herbicide).
- **Organic buyer**: CBD740 = 1 ("in the past 30 days, did you buy any
  food labeled organic"); non-buyer: CBD740 = 2. Cycles 2007–08 and
  2009–10 only. Adults aged 20 or more.
- Work and income groups, strata, stratified AUC, bootstrap: as E2
  (`sim/exposure_work_income.py`). Income classes: below 1.3; 1.3 to
  3.5; 3.5 and above.
- For buyers against non-buyers the strata are cycle × sex × age band ×
  **income class**, so that the comparison is made at similar income.
- Unweighted, as E2.

## 2. Controls

- K1: lead, manual against office, AUC ≥ 0.55 with lower bound > 0.5
  (as E2).
- K2: at least 3,000 adults with CBD740 equal to 1 or 2.
- K3: buyer labels shuffled within strata, DMTP: AUC between 0.46 and
  0.54.
- K4: at least 300 people in each group of a contrast; otherwise that
  contrast is UNINFORMATIVE alone.

## 3. Predictions

Work and pesticides:
- X1: manual against office, AUC > 0.5 with lower bound > 0.5 for at
  least two of the four pesticide measures.
- Farm work (occupation group 18 or industry group 1) against office:
  reported; expected too small (fewer than 300), then UNINFORMATIVE.

The owner's hypothesis, in three steps:
- O1 (income → organic): the share of organic buyers is higher at high
  than at low income by at least 10 points, lower bound of the
  difference > 0 (strata: cycle × sex × age band).
- O2 (organic → fewer pesticides): buyers against non-buyers at similar
  income, AUC < 0.5 with upper bound < 0.5 for DMTP (main) — and
  reported for the three other pesticide measures.
- O3 (organic → fewer disruptors): the same, AUC < 0.5 with upper bound
  < 0.5 for at least two of bisphenol A, MnBP, DEHP metabolite, PFOS,
  PFOA. **The model expects O3 to fail.**
- I1 (income → fewer pesticides): low against high income, AUC > 0.5
  with lower bound > 0.5 for at least two of the four pesticide
  measures.

Descriptive, tier X: share of adults reporting a past cancer by income
class within strata; buyers against non-buyers without the income
strata.

## 4. Verdict

| Outcome | Verdict |
|---|---|
| K1, K2 or K3 fails | UNINFORMATIVE |
| O1, O2, O3 confirmed | the chain "income → organic → fewer disruptors" holds in this sample |
| O1 and O2 confirmed, O3 refuted | buying organic goes with fewer of some pesticides, not with fewer disruptors in general |
| O1 confirmed, O2 refuted | higher incomes buy more organic, without a visible difference in pesticide levels |
| O1 refuted | the proxy does not follow income |

X1 and I1 are reported each on its own. One run of
`sim/pesticides_organic.py`. No change after seeing the output; any
change goes to `protocol/AMENDMENTS.md` with its direction.

## 5. What a pass would not mean

- Nothing causal. People who buy organic differ in many other ways
  (diet, smoking, housing, health care).
- "Bought any organic food in the past 30 days" says nothing of how much.
- One urine sample; these metabolites reflect the last days.
- Nothing about cancer. The descriptive cancer line counts **survivors
  who report a diagnosis**; higher incomes are screened more and survive
  longer, which alone raises that share.
- United States, 2007–2010 for the organic question. Not France.

Kill criterion: three hours.
