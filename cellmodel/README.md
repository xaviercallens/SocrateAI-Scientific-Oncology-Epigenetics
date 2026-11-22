# cellmodel — an exact two-stage clonal expansion model, with exposures that change over life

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

Try it: `python3 example.py`. Check it: `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python3 -m pytest -q`
(six tests: against the published closed form, against the differential equation, on
overlapping periods, on simulated lives).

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

From [our tests E17–E23](../docs/MODELE-BIOLOGIQUE.md), on public US survey data:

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

Un seul fichier, sans dépendance à nos données : il calcule exactement le risque selon
l'âge dans le modèle « cellule initiée → clone qui grandit → cellule maligne », avec des
expositions datées qui multiplient l'une des trois propriétés. Il est partagé pour que
d'autres domaines y branchent leurs mesures : vitesse de croissance des clones, effet d'un
produit sur la division des cellules, périodes d'inflammation, hérédité. Notre leçon
principale : sans dates d'exposition, le modèle ne dit pas où un facteur agit.

## References

- Moolgavkar SH, Knudson AG. Mutation and cancer: a model for human carcinogenesis. J Natl Cancer Inst 1981.
- Heidenreich WF, Luebeck EG, Moolgavkar SH. Some properties of the hazard function of the two-mutation clonal expansion model. Risk Anal 1997.
- Hazelton WD, Clements MS, Moolgavkar SH. Cancer Epidemiol Biomarkers Prev 2005. doi 10.1158/1055-9965.EPI-04-0756.

The first two are cited from memory of the field and were not re-read for this file; the
third was read as an abstract.
