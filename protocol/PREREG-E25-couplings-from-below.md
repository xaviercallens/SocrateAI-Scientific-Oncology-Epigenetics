# Pre-registration — E25, coupling the cell model with models built from below: an autoresearch-style loop on six hypotheses

**Registered 2026-11-22, before any of the variables below was set
against an outcome.** Loop iteration 50. Written by a language model;
not reviewed by a human. E24 (organs, stem cells) is still computing
and is independent of this test; the organ model and the stem-cell
numbers will be joined afterwards, as asked by the owner.

Request from the owner: find what the cell model can be coupled with —
existing models built from the bottom up — search the literature and
the public code, and, with the autoresearch-style loop of E4, propose
several hypotheses and test them.

## 0. What has been seen

- **Literature and code (tier L)**, read on 22 November 2026:
  Palmer et al. 2018 (PNAS, doi 10.1073/pnas.1714478115): the output of
  the thymus falls as exp(−0.044 t) per year, and a risk rising as
  exp(+0.044 t) fits many cancers; Watson et al. 2020 (Science, doi
  10.1126/science.aay9333) and the code of the Blundell laboratory:
  fitness of blood clones 11 to 19 % per year by variant; Fabre et al.
  2022: clones slow down in old age; Cox 2019 (doi
  10.1080/10408444.2019.1692779): inflammation driving the two-stage
  model; Zhu et al. 2024 (doi 10.1038/s41467-024-48649-8) and the
  package `EpiMitClocks`: methylation counters of stem-cell divisions;
  Brouwer et al. 2017 (doi 10.1371/journal.pcbi.1005431): what ages
  cannot identify; the R package `msce` (Simonetto), whose published
  test values for the exact two-stage model our engine reproduces to
  ten digits (seen; the package's numerical multi-stage test has a
  different structure and is not comparable).
- **Our data.** Seen: the numbers of non-missing values (lymphocyte and
  neutrophil counts: 67,102 over 1999–2014; measured telomere length:
  7,827 over 1999–2002; methylation counter of divisions `YangCell`:
  2,532). **None of these variables was set against age, sex, smoking
  or death.** Known from earlier tests: the base model (E17, corrected
  in E21: g = 0.088 per year; observed/expected 0.937 on 2005–2014);
  E11 (the whole epigenetic set adds nothing to ranking); E13/E18
  (a composite of white cells, red-cell width and albumin sits in the
  base model on initiation; sites could not be told apart); E23
  (lactate dehydrogenase passes, weakening not established).

## 1. Harness (fixed)

The sample, the base model and the code of E23 Part A (death from
cancer, NHANES 1999–2014, corrected sample of E21, unweighted). Base
parameters fixed at their E17 values; in every comparison the level,
country of birth, ethnic group **and g** are fitted in both models.
**Metric:** the likelihood ratio of the model with the hypothesis
against the model without.

People are split once at random, 60 % development and 40 % locked
control, stratified by wave and by death from cancer (seed 25). The
loop runs on development. **Rule:** a hypothesis is KEPT if its
likelihood ratio is above 6.24 (0.05 over four) with the registered
sign; a kept term stays in the model for the hypotheses that follow.
The locked control is read once, after the loop: a kept hypothesis is
REPLICATED if, fitted there alone, it has the same sign and a
likelihood ratio above 3.84.

## 2. The hypotheses, in the order they are tried

**Part A — development and locked control.**

| | Coupled model | Change in the cell model | Sign | Predicted |
|---|---|---|---|---|
| H1 | Immune surveillance falling with the thymus (Palmer 2018) | conversion ρ multiplied by exp(a × age), in ten-year steps | a > 0 | not kept |
| H2 | Immune surveillance, person by person | lymphocyte count (log, per standard deviation) on ρ | a < 0 | not kept |
| H3 | Inflammation as promoter (Cox 2019) | neutrophil-to-lymphocyte ratio (log, per SD) on g | a > 0 | **kept and replicated** |
| H4 | Clones slow down in old age (Fabre 2022; competition, Mon Père 2026) | g multiplied by exp(c) after age 70 | c < 0 | not kept |

Verdicts: **A1** H1 kept (predicted REFUTED: a rise of ρ with age and
g cannot be told apart from ages alone). **A2** the thymic rate:
CONFIRMED if a = 0 is rejected (likelihood ratio above 3.84) and
a = 0.044 is not; REFUTED if a = 0.044 is rejected; UNINFORMATIVE if
neither is rejected (predicted UNINFORMATIVE). **A3** H2 kept
(predicted REFUTED). **A4** H3 kept (predicted CONFIRMED). **A5** H3
replicated on the locked control (predicted CONFIRMED). **A6** H4 kept
(predicted REFUTED).

**Part B — replicative history, 1999–2002 only (no locked control
possible; bar 5.02, 0.05 over two; the Part A terms are not carried).**

| | Coupled model | Change | Predicted |
|---|---|---|---|
| H5 | Telomeres as a count of divisions left | measured telomere length (log, residual on age and sex, per SD) on g; two-sided | does not pass |
| H6 | Methylation counter of stem-cell divisions (Yang 2016; `YangCell`) | residual on age and sex, per SD, on initiation r; a > 0 | does not pass |

Verdicts: **B1** telomere length passes (predicted REFUTED). **B2**
the division counter passes with a > 0 (predicted REFUTED: too few
deaths, lesson of E11 and E18).

**Read-outs without verdict:** g when a is fixed at 0.044, beside the
growth of blood clones measured in E22 (0.069 and 0.040 per year);
every Part A hypothesis on the locked control; H2 and H3 with the
first five years of follow-up left out (an undiagnosed cancer changes
the blood count); H2 and H3 on the other two sites; numbers of people
and deaths.

## 3. Null loops

The lymphocyte count and the ratio are shuffled together between
people of the same sex and ten-year age band, and H2 and H3 are
replayed on development, 20 times. Safeguard **K3**: at most 3 of the
20 shuffled loops keep a hypothesis. H1 and H4 have no personal
measure to shuffle; they are calibrated in the self-test on simulated
people with no such effect.

## 4. Limits stated beforehand

One blood count on one day. The white-cell count is already in the
base model through a composite, so H2 and H3 ask what the split
between cell types adds. A low lymphocyte count or a high ratio may be
the trace of a cancer not yet diagnosed, or of age, tobacco or
illness: an association, not surveillance shown. A site with the
higher likelihood is not a mechanism (E18). H1 is a shape: nothing
measures the thymus here. Part B has few deaths. Death from all
cancers mixed. The six hypotheses were chosen by a language model
from a literature search of one day; other couplings (mutation
counts per tissue, crypt dynamics, tumour size at detection, adenoma
data) need data we do not hold and are listed in
`docs/COUPLAGES-MODELES-ASCENDANTS.md` as untested.

## 5. Safeguards

- `--selftest` on simulated people: a planted effect of a personal
  factor on ρ is kept, replicated and recovered; null factors and the
  two shape hypotheses are not kept where nothing was planted; a
  planted rise of ρ with age is run and what the method can see of it
  is reported before the real run; the stepwise coding of the rise is
  checked against the open engine of `cellmodel/`; every printed line
  comes from a function exercised in the self-test.
- **K1** the engine reproduces the published test values of the R
  package `msce` for the exact two-stage model. **K2** the base model
  reproduces E21 (g 0.088; observed/expected 0.937). **K3** above.
- One run. The log is not edited. No clinical statement. Tier C;
  literature and external code tier L. Downloaded files are not
  redistributed.
