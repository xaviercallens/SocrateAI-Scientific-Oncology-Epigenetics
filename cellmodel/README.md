# cellmodel — a cell-level model of how a clone arises, grows and converts, with exposures that change over life

Written by a language model; not reviewed by a human. Code under the [MIT licence](../LICENSE-CODE.txt).
This is a research tool. It is not a tool for a person, and nothing here is medical advice.

## What it is

One file, [`clonal_expansion.py`](clonal_expansion.py), numpy only. It computes, exactly and
without simulation, the risk by age in the classical cell-level model of how a cancer arises
(Moolgavkar, Venzon, Knudson):

    normal cell  →  initiated cell  →  clone that grows slowly  →  first malignant cell

Three numbers: **initiation** `r`, **net clonal growth** `g` per year, **conversion** `rho`.
An exposure is a `Period`: between two ages it multiplies one of the three numbers. Any
number of periods, overlapping or not, different for each person.

```python
import numpy as np
from clonal_expansion import Period, hazard, survival, log_likelihood, simulate_onset

exposed = [Period(start=18, stop=40, site="g", log_effect=np.log(1.25))]
hazard(np.array([50., 60., 70.]), r=0.17, g=0.087, rho=4.4e-6, periods=exposed, lag=5)
```

| Function | What it gives |
|---|---|
| `cumulative_hazard`, `hazard`, `survival` | risk by age, for scalars or arrays of people |
| `log_likelihood` | per-person log-likelihood of ages at onset, from birth or from an age of entry |
| `simulate_onset` | invented lives drawn from the model, to test a method before touching data |
| `hazard_constant` | the published closed form when nothing changes over life (a check) |
| `doubling_time` | years for an initiated clone to double |

## What was added (22 November 2026), and from whose work

The first file is unchanged. Four small files were added around it, each drawn from
published work of other groups, so that the model can grow without being rewritten.

| File | What it adds | After whose work |
|---|---|---|
| [`multistage.py`](multistage.py) | Several rare events before the clone starts to grow. With one event it is the two-stage model; without growth it is the Armitage–Doll model | The R package `msce` (CRAN) and Little, Vineis, Li 2008 for the method; Luebeck and Moolgavkar 2002 for the idea |
| [`clones.py`](clones.py) | The clone itself: chance of dying out, size if alive, number of clones visible at an age (polyps counted, share of people with a blood clone) | Kendall 1948; Dewanji, Venzon, Moolgavkar 1989; Watson, Blundell et al. 2020 for blood |
| [`exposures.py`](exposures.py) | A dose that changes with age, an effect that fades after stopping, the passage from four biological rates to the three numbers the model can learn | Heidenreich et al. 1997 and Brouwer, Meza, Eisenberg 2017 (what can and cannot be identified); Tomasetti and Vogelstein 2015 (stem-cell divisions) |
| [`tissues.py`](tissues.py), [`tissues.json`](tissues.json) | A registry of parameter sets. Each carries a source and a level of evidence (`measured`, `fitted`, `cited`, `assumed`); a number without a source is refused | our own tests E17 to E22 for the four sets shipped |
| [`dual.py`](dual.py) | A statistical layer beside the cell model or on top of it: a Poisson model on intervals of follow-up with a spline of age (absolute risks), the same model with the cell model as offset (it learns only what the cell model misses), a shrunk self-adjustment of the level from observed and expected counts, and the age at which a profile reaches a reference risk. Tried in our test E26: the statistical model agrees with the cell model and finds nothing missing. Not validated for a patient | Crowther et al. 2014 (flexible parametric survival); Binuya et al. 2022 (updating: recalibration, revision, extension); He et al. 2024 and Wang et al. 2024 (risk-adapted starting age), read as abstracts |

```python
import multistage, clones, exposures, tissues

t = tissues.get("all_cancer_death_us_adults")            # fitted, with its source
r, g, rho = t.parameters()
multistage.hazard(70.0, [20.0, r / 400], g, rho)          # one more rare event before the clone
exposures.steps([18, 30, 45], [10, 20, 0], "g", 0.011)    # 10 then 20 units a day, stopped at 45
clones.prevalence(70.0, 0.2, alpha=1.0, beta=1.0 - g, min_cells=2000)   # people with a visible clone
```

What the reading of that work imposes:

- **Only three combinations can be learnt from ages at onset.** Two different biologies give
  the same risk at every age (shown in `example_extensions.py`). To go further a number must
  come from outside: a division rate, a count of clones, a measured growth.
- **A model with more stages always fits at least as well.** `multistage.py` is there to ask
  the question, not to answer it by a better fit.
- **The growth of visible clones is not `g`.** Most clones die out by chance and the survivors
  are larger than `exp(g t)`; `clones.py` gives both numbers.
- No tissue values from the literature are shipped: we did not find a verified table, and a
  transcription from memory would be a fabricated source.

## Other subjects the same engine describes

The engine knows nothing of cancer. It describes any process of the form *rare event → a
lineage that grows on its own → second rare event*. None of the lines below was tested by us.

| Subject | Rare event | Lineage that grows | What can be observed |
|---|---|---|---|
| Clonal haematopoiesis | driver mutation in a blood stem cell | mutant clone in the marrow | share of people with a clone at each age (`clones.prevalence`); leukaemia as the second event |
| Colon | loss of both copies of APC (two events: `multistage`) | adenoma | number and size of polyps at endoscopy (`clones.expected_clones`) |
| Barrett's oesophagus | metaplasia, then a mutant clone | dysplastic clone | biopsies repeated over years |
| Skin, oesophagus (normal tissue) | driver mutation | clone in the epithelium | clone sizes in sequenced samples |
| Infection in one host | resistance or escape mutation | resistant lineage | time to treatment failure |
| Epigenetics | a switch flipped in one cell (see the switch model of this repository) | cells that inherit the state | the methylated fraction over time |

## How to extend it

- **A new tissue or data set**: one entry in `tissues.json`, with `source` and `evidence`.
- **A new kind of exposure**: a function in `exposures.py` that returns a list of `Period`;
  the engines need no change.
- **A new stage or a new observation**: a new file beside the others, checked against the
  two-stage file on the case where they must agree (as `multistage.py` is).
- **A new engine** keeps the same call: `hazard(age, ..., periods, lag)`, people in arrays.

Try it: `python3 example.py`, then `python3 example_extensions.py`. Check it: `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q`
(twenty-six tests; the exact engine reproduces the published test values of the R package `msce` to ten digits, and periods on each
site agree with a direct integration of the backward equation; also: against the published closed form, against the differential equation, on
overlapping periods, on simulated lives and simulated clones; the multi-stage engine against
the exact two-stage one and against the Armitage–Doll power law).

## Why share it: where other fields of biology can plug in

Each of the three numbers is a property of cells that somebody, somewhere, measures. In our
own study they were only fitted to ages at death. The model becomes useful when one of them
is fixed from outside.

| Field | What it could bring | Where it enters |
|---|---|---|
| Somatic evolution in normal tissues (clones in skin, oesophagus, blood) | measured growth rates of mutant clones, by age | `g` |
| Clonal haematopoiesis | clone sizes followed over years in the same people | `g`, and a direct test of the growth law |
| Mutational signatures, DNA repair | mutation rates per division, by exposure | `r`, `rho` |
| Toxicology, endocrine disruption | does a compound make cells divide more, or mutate more, and at which life stage | the `site` and the `Period` of an exposure |
| Single-cell and "virtual cell" models | a predicted change in proliferation after a perturbation | a value for `log_effect` on `g`, to be tested in people |
| Epigenetics | methylation clocks read as a count of divisions | `g`; an early marker of the clone before any cancer |
| Chronic inflammation, immunology, microbiome | periods of inflammation with dates | a `Period` on `g` |
| Radiation biology | dose and dose-rate with dates (the field where this model was most used) | `r`, `g` |
| Pharmacology, prevention | an agent that slows clonal growth, and the age at which it starts | a `Period` with a negative `log_effect` |
| Heredity | a first event already present in every cell (Knudson) | `r`, or one stage fewer |
| Comparative biology | body size, lifespan and cancer across species (Peto's paradox) | `r` scales with the number of cells |
| Epidemiology | cohorts with dated exposures and the type of cancer | the fit, organ by organ |

## What we learnt using it (and what it cannot do)

From [our tests E17–E26](../docs/MODELE-BIOLOGIQUE.md), on public US survey data:

- With **dated** exposures (age at starting and stopping smoking) the data favour one site
  (clonal growth) over the others. With a factor measured **once** (waist, inflammation,
  a urine sample) the three sites fit equally well: the model cannot say where it acts.
  **Bring dates.**
- It predicted no better than a simpler model, and no better than a formula without
  biology. Its value is that its numbers mean something and can be fixed by an experiment.
- Two stages with clonal growth and five or six stages without it give nearly the same
  curve: ages at onset alone do not prove the model.
- All cancers mixed blur everything. Use it organ by organ where you can. On one organ
  (prostate, diagnoses told by the men, test E19) heredity appeared clearly and smoking did
  not, as expected; but the model learnt on early years expected too few cancers later.
  A cell model knows nothing of screening: one detection factor outside the cells, for
  diagnoses after 1990, brought the later count back in line (test E20).
- A weak result (waist, E18) did not hold on a slightly different sample (E19).
- The fitted `g` (0.088 per year) was compared with clones followed in living people: blood
  clones in two public tables grow by 0.069 and 0.040 per year at the median (test E22).
  Same size, in another tissue. They also differ by mutated gene (0.04 to 0.10) and a
  quarter shrink: one `g` for all clones is a simplification.
- Height was tried as a power on `r` (a body of the same shape has cells in proportion to
  height cubed): +0.8, from −0.7 to +2.3 (test E23). Not shown in a sample of this size.
  Serum lactate dehydrogenase passed the bar (×1.13 per standard deviation; ×1.10 with the
  first five years left out, overlapping intervals): a factor that a hidden tumour itself
  raises cannot be read as a cause.

## How to contribute

Open an issue or a pull request on the repository. Most useful: a measured value of `g`,
`r` or `rho` for a tissue, with its source; a cohort with dated exposures; a correction.
Please keep the house rules: say what was computed and what was only cited, and never
present a model output as a measured effect.

## En français, en bref

Depuis le 22 novembre 2026, quatre fichiers s'ajoutent au premier : plusieurs événements
rares avant le clone (`multistage.py`) ; le clone lui-même, sa chance de s'éteindre, sa
taille, le nombre de clones visibles à un âge donné (`clones.py`) ; des expositions qui
changent ou s'estompent (`exposures.py`) ; un registre de valeurs où chaque nombre porte
sa source et son niveau de preuve (`tissues.py`). Le même moteur décrit d'autres sujets
que le cancer : tout ce qui commence par un événement rare suivi d'une lignée qui grandit.

Le premier fichier, sans dépendance à nos données : il calcule exactement le risque selon
l'âge dans le modèle « cellule initiée → clone qui grandit → cellule maligne », avec des
expositions datées qui multiplient l'une des trois propriétés. Il est partagé pour que
d'autres domaines y branchent leurs mesures : vitesse de croissance des clones, effet d'un
produit sur la division des cellules, périodes d'inflammation, hérédité. Notre leçon
principale : sans dates d'exposition, le modèle ne dit pas où un facteur agit.

## References

- Moolgavkar SH, Knudson AG. Mutation and cancer: a model for human carcinogenesis. J Natl Cancer Inst 1981.
- Heidenreich WF, Luebeck EG, Moolgavkar SH. Some properties of the hazard function of the two-mutation clonal expansion model. Risk Anal 1997.
- Hazelton WD, Clements MS, Moolgavkar SH. Cancer Epidemiol Biomarkers Prev 2005. doi 10.1158/1055-9965.EPI-04-0756.

- R package `msce`, Hazard of Multi-Stage Clonal Expansion Models, CRAN, version 1.0.2 (2025). Description read in a search summary; no code copied.
- Little MP, Vineis P, Li G. A stochastic carcinogenesis model incorporating multiple types of genomic instability. J Theor Biol 2008. Cited through the `msce` description.
- Luebeck EG, Moolgavkar SH. Multistage carcinogenesis and the incidence of colorectal cancer. Proc Natl Acad Sci USA 2002.
- Brouwer AF, Meza R, Eisenberg MC. Parameter estimation for multistage clonal expansion models from cancer incidence data: a practical identifiability analysis. PLoS Comput Biol 2017 (pmc.ncbi.nlm.nih.gov/articles/PMC5367820); and Risk Anal 2017;37:1375-87 (structural identifiability).
- Dewanji A, Venzon DJ, Moolgavkar SH. A stochastic two-stage model for cancer risk assessment. II. The number and size of premalignant clones. Risk Anal 1989;9:179-87.
- Kendall DG. On the generalized "birth-and-death" process. Ann Math Stat 1948.
- Watson CJ, Papula AL, Poon GYP, et al. The evolutionary dynamics and fitness landscape of clonal hematopoiesis. Science 2020. doi 10.1126/science.aay9333.
- Tomasetti C, Vogelstein B. Variation in cancer risk among tissues can be explained by the number of stem cell divisions. Science 2015. doi 10.1126/science.1260825.

The first two and Luebeck 2002, Kendall 1948 are cited from memory of the field and were not
re-read for this file; the others were read as abstracts or search summaries. The authors of `msce`
are not named here because they were not checked. The formulas in `clones.py`
are textbook results and are checked against simulated clones in the tests.
