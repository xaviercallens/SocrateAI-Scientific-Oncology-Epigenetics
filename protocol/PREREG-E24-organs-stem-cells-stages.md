# Pre-registration — E24, the cell model organ by organ; stem-cell numbers of Tomasetti and Vogelstein; one more stage

**Registered 2026-11-22, before any fit, any age at diagnosis or any
quantity below was computed.** Loop iteration 49. Written by a
language model; not reviewed by a human.

Request from the owner: fit the extended model on our data, use the
table of Tomasetti and Vogelstein (2015) in its unofficial
transcription, and work organ by organ.

## 0. What has been seen

- **Our data.** The survey asks each adult whether a doctor ever told
  them they had cancer, which kind (up to four), and at what age. Seen:
  the names of the age columns, and the number of reports per kind
  (types only): 43,740 adults answered, 4,029 said yes; skin other than
  melanoma 664, prostate 655, breast 639, skin of unknown kind 351,
  colon 308, cervix 291, melanoma 247, uterus 192, lung 119, bladder
  107, ovary 106, lymphoma 92, thyroid 81, kidney 79, leukaemia 39,
  bone 39, stomach 38, liver 30, larynx 29, rectum 27, mouth 26,
  testis 25, oesophagus 24. No age at diagnosis was read and nothing
  was fitted, except prostate, known from E19 and E20 (g = 0.221 per
  year, detection factor 5.28 from 1990, on the 1999–2006 waves).
- **The table.** Tomasetti and Vogelstein, Science 2015 (doi
  10.1126/science.1260825), Table S1, **in a community transcription**
  (GitHub gist `lmmx/4ab13755925e068d2999`, version `2116ab99`, file
  sha256 `fbcd0cc0…58455e98b5`): 31 cancer types with lifetime risk,
  number of stem cells, divisions per stem cell per year, and lifetime
  stem-cell divisions. It is **not the official supplement** and was
  not checked against it. The whole table was read. An internal check
  (lifetime divisions recomputed from the other columns) holds for 30
  rows of 31 (not for medullary thyroid, which is not used). Breast and
  prostate are not in that table.
- **Literature (tier L).** Tomasetti and Vogelstein report a
  correlation of 0.81 between lifetime risk and lifetime stem-cell
  divisions over 31 tissues, on logarithms. The R package `msce` and
  Brouwer, Meza and Eisenberg (2017) show that ages at onset fix only
  a few combinations of the biological rates.

## 1. Data and model

Adults of 20 and over, all waves 1999–2014. For one organ, a person
either reported that cancer with an age at diagnosis of 20 or more and
not above their age (event at that age), or did not (followed from
birth to the examination). People reporting that cancer without a
usable age are left out for that organ. Sex-specific organs use one
sex. This is the likelihood "read backwards from birth" of E19.

Model: the two-stage engine of `cellmodel/` (initiation r, clonal
growth g, conversion ρ), five years between the first malignant cell
and diagnosis, ρ fixed at its E17 value (4.38e-06) because only the
product r·ρ and g can be learnt from ages. Per organ: r, g, a
coefficient for sex on r (organs of both sexes), and the detection
factor of E20 (rate multiplied by M for diagnoses from 1990 on).
Organs with fewer than 100 reports: M fixed at 1.

Organs: **Part A and C** — the ten kinds with at least 100 reports
(skin other than melanoma, prostate, breast, colon with rectum,
cervix, melanoma, uterus, lung, bladder, ovary). **Part B** — the
kinds with at least 30 reports that have a row in the table, matched
as: colon with rectum → colorectal; melanoma → melanoma; skin other
than melanoma → basal cell carcinoma; lung → lung adenocarcinoma;
thyroid → papillary or follicular thyroid; mouth with larynx → head
and neck; leukaemia → the leukaemia rows (same stem-cell numbers);
liver → hepatocellular. Eight organs.

## 2. Predictions

**Part A — organ by organ.**

- **O1** — organs differ in clonal growth: one g for the ten organs
  against one g each, likelihood ratio above 16.92 (9 degrees of
  freedom). Predicted CONFIRMED.
- **O2** — the g fitted on deaths from all cancers (0.088 per year)
  lies between the smallest and the largest organ g. Predicted
  CONFIRMED.
- **O3** — the detection factor is above 1 with a likelihood ratio
  above 3.84 in at least six of the ten organs. Predicted CONFIRMED.

**Part B — stem cells (eight organs).**

- **K1** — the model's cumulative risk to age 80 (average of the
  sexes, with the detection factor) rises with the lifetime number of
  stem-cell divisions of the table: Spearman correlation positive with
  an exact one-sided permutation p under 0.05. With eight organs this
  needs a correlation of about 0.64. **Predicted REFUTED**: eight
  organs are too few, and the people interviewed are survivors.
- **K2** — slope of the logarithm of that risk on the logarithm of the
  lifetime divisions, with a 95 % interval from 300 resamples of
  people. CONFIRMED if the interval lies below 1 (risk rises less than
  in proportion); UNINFORMATIVE if it contains both 0 and 1. Predicted
  UNINFORMATIVE.
- **K3** — where the stem cells enter the model. Two constraints, each
  with one constant c for the eight organs, g, sex and M still free:
  (S) r = c × number of stem cells; (D) r = c × stem cells × divisions
  per year. CONFIRMED if (D) has the higher likelihood by more than 2
  and is not rejected against free r (likelihood ratio under 14.07, 7
  degrees of freedom). Predicted REFUTED: we expect both constraints
  to be rejected.

**Part C — one more stage (ten organs).** The multi-stage engine with
two rare events before the clone (one more number) against the
two-stage model. The models are not nested, so the comparison is
indicative: the extra stage is "retained" for an organ if it raises
the log-likelihood by more than 3.94 (the 0.05/10 bar of a nested
test).

- **S1** — no organ retains the extra stage. Predicted CONFIRMED (a
  prediction of nothing, after Brouwer, Meza and Eisenberg). Read-out
  without verdict: the gain for colon with rectum, where two events
  before the adenoma are the textbook case.

Read-outs without verdict: per organ, the numbers of people and of
cancers, g with its doubling time, the sex ratio, M, and the risk to
age 80; Part B with the four organs where people usually survive
(leaving out lung, liver, leukaemia, head and neck).

## 3. Limits stated beforehand

Cancers are told by the person, with an age from memory. Only people
alive and at home are interviewed: cancers that kill fast are missing
(lung, liver, pancreas, oesophagus), which lowers their level and
bends their age curve. The ages are whole years, top-coded at 80 or
85. Skin cancers of unknown kind are not counted. The table is an
unofficial transcription; its stem-cell numbers are estimates debated
since 2015; its tissue rows are narrower than our self-reported kinds
(adenocarcinoma of the lung, basal cell carcinoma). Eight organs
cannot settle a correlation (lesson of the D1 note). ρ is fixed by
convention: the fitted r has no meaning on its own. A constraint that
fits is not a mechanism shown.

## 4. Safeguards

- `--selftest` on simulated people: planted r, g, sex ratio and M are
  recovered; a planted "stem cells × divisions" world prefers (D) to
  (S); people simulated with two events retain the extra stage and
  people simulated with one do not; every printed line comes from a
  function exercised in the self-test.
- K0: the checksum of the table. K1: the age column of each kind is
  the one expected (among people reporting a single kind, the filled
  age column is the expected one in at least 95 % of cases). K2:
  prostate gives g between 0.18 and 0.27 and M above 1 (E20: 0.221
  and 5.28 on half of these waves).
- One run. The log is not edited. No clinical statement: a fit on
  what people remember says nothing about a person.
- Tier C; the table and the literature tier L. The table is not
  redistributed.
