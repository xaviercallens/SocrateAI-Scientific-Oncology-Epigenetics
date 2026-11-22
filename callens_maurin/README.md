# callens_maurin — the Callens–Maurin dual model

A cell-level model of how a cancer arises, a statistical model built beside it on the same
information, a dual layer that learns only what the cell model misses, and a shrunk rule to
reset the level over time. numpy only.

**Research tool.** Not validated for a patient. No diagnostic, screening or therapeutic use.
Written by a language model (Claude, Anthropic) under the direction of X. Callens; one
co-author, a physician, commented orally on summary memos; no person has read this code.
Code under the [MIT licence](../LICENSE-CODE.txt).

The name is the owner's choice for this assembly. The bricks are other people's work:
the two-stage model with clonal expansion (Moolgavkar, Venzon and Knudson), the flexible
parametric form written as a Poisson regression (Crowther et al. 2014), the updating steps
(Binuya et al. 2022). What is particular here is how they are put together and tested; see
[`docs/MODELE-DUAL.md`](../docs/MODELE-DUAL.md).

## Install and try

```
git clone https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics
cd SocrateAI-Scientific-Oncology-Epigenetics
python3 -m pip install -e .            # or use it in place: PYTHONPATH=. python3 -m callens_maurin
python3 -m callens_maurin              # a simulated world: M, S and D side by side
python3 -m pytest -q callens_maurin cellmodel
```

## Three parts

| Module | What it is | Main functions |
|---|---|---|
| `kal` | the cell model **M**: initiation `r`, clonal growth `g` per year, conversion `rho`, a fixed `lag`; exposures as periods of life | `hazard`, `cumulative_hazard`, `survival`, `expected`, `risk`, `log_likelihood`, `simulate_onset`, `Period`, `reference` |
| `xav` | the statistical model **S** and the dual layer **D**, the same Poisson model with two different offsets | `fit_statistical`, `fit_dual`, `predict`, `likelihood_ratio`, `rcs`, `intervals` |
| `lia` | the adjustment of the level, shrunk | `factor`, `weight`, `follow`, `observed_expected` |

```python
import numpy as np
from callens_maurin import kal, xav, lia

ref = kal.reference()                                   # a registered parameter set, with its source
smoked = [kal.Period(start=18, stop=40, site="g", log_effect=np.log(1.25))]
kal.risk(60, 70, ref.r, ref.g, ref.rho, periods=smoked, lag=ref.lag)     # an INVENTED profile, not a forecast

m = kal.expected(age, age + years, ref.r, ref.g, ref.rho, lag=ref.lag)   # what M expects, per person
X = np.column_stack([np.ones(len(age)), factor_1, factor_2])
c, _ = xav.fit_dual(X, events, m)                       # exp(c[1:]) = the alterations asked of M
lr, df = xav.likelihood_ratio(X, events, m)             # does the layer see something missing?
lia.factor(observed=466, expected=497)                  # 0.943: the level would be lowered by 6 %
```

## What was kept, and what was not

Every number below comes from one pre-registered run on public data (tier C: computed, not
reviewed by a person). Sources and levels of evidence travel with the numbers in
[`cellmodel/tissues.json`](../cellmodel/tissues.json); verdicts are in
[`program/CLAIMS.psv`](../program/CLAIMS.psv).

| Kept in the model | Test |
|---|---|
| Three numbers for death from any cancer, US adults: `r` 0.164, `g` 0.088 per year, `rho` 4.38e-06, lag 5 years | E17, E21 |
| Tobacco as clonal growth a quarter faster during the years smoked; the amount smoked | E16, E17 |
| A detection factor from 1990 for cancers told by the person (prostate 4.6) | E20, E24-b |
| Clonal growth differs by organ: 0.048 (melanoma) to 0.198 per year (prostate), seven organs | E24-b |
| The cell model and the statistical model agree on unseen people (observed/expected 0.937 and 0.929) | E26 |

| Tried and not kept | Test |
|---|---|
| Thymic decline, lymphocyte count, neutrophil-to-lymphocyte ratio, clones slowing after 70, telomere length, a methylation counter of divisions | E25 |
| Duration of obesity, weight at 25, waist (not replicated), height, pulse, calories | E18, E19, E23 |
| Late action of tobacco, a sex-specific age curve, an unobserved inherited susceptibility | E16 |
| Measured endocrine disruptors and pesticides, epigenetic clocks beyond declared tobacco | E6, E11, E12, E18 |
| Any alteration of M by the dual layer; any drift for the self-adjustment to correct | E26 |
| A link between stem-cell divisions and risk by organ; one more stage before the clone (no answer) | E24-b |

"Not kept" means not shown with these data. It is not a refutation in biology.

## What is checked, and how far

- **Formulas** (`lean/DualModel.lean`, kernel-checked): the adjustment goes the right way and
  never overshoots; ages see only the product `r × rho`; the dual layer changes nothing when
  its coefficients are zero. These are properties of formulas, not of data.
- **Verdict arithmetic** (`lean/VerdictArithmetic.lean`, generated from the logs and
  kernel-checked): each listed verdict follows from the logged numbers and the registered bar.
- **Numbers** (tier C): computed once by scripts with a self-test on simulated data. Not
  checked by a person.
- **Reproduction**: [`REPRODUCE.md`](../REPRODUCE.md).

## Limits

One survey (NHANES, United States), one blood sample per person, death rather than
diagnosis, all cancers together for the reference set. A model that fits is not a model
that is true: the statistical model fits as well with no cell in it. The self-adjustment
has been shown to help only on a simulated drift.

## Citing

Callens X., Callens A., Maurin H. (2026). *Epigenetic Memory as a Switch* and *Can One
Predict One's Own Cancer Risk?*, version 1.0. Zenodo. https://doi.org/10.5281/zenodo.24307467
