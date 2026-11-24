# callens_maurin — the Callens–Maurin dual model

A cell-level model of how a cancer arises, a network model of the immune control that lets part
of its clones escape, a statistical model built beside them on the same information, a dual
layer that learns only what the first two miss, and a shrunk rule to reset the level over time.
numpy only.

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

## Four parts

| Module | What it is | Main functions |
|---|---|---|
| `kal` | the cell model **M**: initiation `r`, clonal growth `g` per year, conversion `rho`, a fixed `lag`; exposures as periods of life | `hazard`, `cumulative_hazard`, `survival`, `expected`, `risk`, `log_likelihood`, `simulate_onset`, `Period`, `reference`; since 1.3.0 `entry_factor`, `frailty_log`, `reference_expected`, `reference_hazard`, and `entry=` / `frailty=` on `expected` and `risk` |
| `res` | the network model **R**: the organ as a network of cells, the immune control E (1 for the immunocompetent reference); M's hazard times 1 + Γ(1 − E); its components in `immunity.json`, each with test and status | `modifier`, `site_modifier`, `sensitivity`, `sir`, `gamma`, `hazard`, `expected`, `offset`, `use`, `names`, `register`, `order`, `response_shares` |
| `xav` | the statistical model **S** and the dual layer **D**, the same Poisson model with two different offsets | `fit_statistical` (optional `r_factor`), `fit_dual`, `exposure`, `predict`, `likelihood_ratio`, `rcs`, `intervals` |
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

from callens_maurin import res
E = np.where(deficit, 0.4, 1.0)                         # an INVENTED immune control, 1 = reference
c, _ = xav.fit_dual(X, events, res.offset(m, E))        # D now starts from M x R: it learns what both miss
b, _ = xav.fit_statistical(X, events, years, r_factor=res.modifier(E))   # S too can start from R (fixed offset, no M)
xav.predict(X, b, xav.exposure(years, res.modifier(E)))  # S's expectation: exp(X.b) x time x R's factor
res.use("tissue_ring_score_T_cells")                    # refused: refuted (E50)
```

## How the models fit together, and how R can grow

```
  M (kal)  cells: initiation, clonal growth, conversion          h_M(a)
     |
  R (res)  network: the immune control lets clones escape        h_M(a) x [1 + Γ(1 − E(a))]
     |        population  Γ from published SIRs (no free parameter)
     |        tissue      shape of the immune network (Betti numbers): refuted at HR 1.25 per SD (E50)
     |        therapy     E -> E (1 + μ): only the order inflamed > excluded > desert is kept
  D (xav)  dual layer: what M x R still misses                    x exp(c·x)
     |
  lia      the level, adjusted over time with shrinkage
  S (xav)  beside them: the same data with no cell mechanism, as a check; R's factor can be its fixed offset
```

At E = 1, R changes nothing, so every earlier result of M and D stands. R's numbers are not in
the code: they are entries of `immunity.json`, each tied to a test, a log and a claim of the
ledger. `res.use()` refuses an entry whose status is `refuted`, `not_kept` or `untested` unless
`explicit=True` is given. To let R grow with more data or a better understanding of the
mechanisms:

1. write the new question as a pre-registered test (`protocol/PREREG-*.md`), run it once;
2. add or update the entry in `immunity.json` with the log as source and the verdict as status;
3. add a function to `res` only for a stage that now has a kept component (the tissue stage
   has none yet); a test in `test_res.py` checks that every entry points to a log and a claim.

Added in 1.3.1: the tissue entry of the registry is now `refuted` (E50), so every entry of `immunity.json` has been tested and none of the tissue stage enters R.

Added in 1.3.0 (no new data): `kal` can carry the two parts of the published fit (E17 as corrected in E21) that are not
cell biology. The entry effect g(tau) = 1 - b exp(-tau/s) (E15: cancer deaths missing in the first years after an
examination) is `kal.expected(..., entry=(b, s))`; the frailty term (sex ratio on r, cadmium term m, inflammation
score p) is `frailty=kal.frailty_log(...)`. `kal.reference_expected()` and `kal.reference_hazard()` apply the
registered ones (`kal.reference()` now also returns `sex_ratio`, `dose_effect`, `inflammation_effect`, `entry_b`,
`entry_s`, `smoking_log_effect`; `None` for the other sets). Both parts are off by default: without them every number
is that of 1.2.0, bit for bit. The registered numbers are the rounded ones printed in the E21 log: the model-output
lines of that log (doubling times, rate ratios) are reproduced within its rounding by a g between 0.0883 and 0.0884 (inside
the rounding of 0.088, but not by 0.088 itself: ln 2 / 0.088 is 7.88, printed 7.8), and the expected deaths of the
2005-2014 back-test (497.3) are 488 with the printed numbers (see `tests` and the note in `tissues.json`); 497.3 needs g to more digits than 0.088.
Not a tool for a person; an invented profile is not a forecast.

Added in 1.2.0 (no new data): `res.interval`, `res.modifier_band` and `res.expected_band` carry the
95 % interval of the margin Γ to the predictions, so a prediction under M × R is a band, not a line;
`res.site_sirs` and `res.site_sensitivities` give the 36 site SIRs of E38 (as printed in its log) and the
sensitivity of each site, s = (SIR − 1)/(SIR − E_d); the entries are marked `untested`, because E38 refuted
one factor for all sites and per-site values have not been tested as predictions. Assuming a deficit of
E_d = 0.5 instead of 0 doubles the margin inferred from the same SIRs (Γ = Σ w (SIR − 1)/(1 − E_d)): the
registered value assumes the larger deficit, E_d = 0, so it is the smallest margin compatible with the data.
After E42 to E46 the registry also holds, as `not_kept` or `refuted`, the links from stress, PFAS and
the genetic lymphocyte count; none of them enters R.

Added in 1.3.0 (S, no new data): `xav.fit_statistical(..., r_factor=res.modifier(E))` gives S the term of R as a
fixed offset next to the time at risk, as `res.offset` does for D, so S and D start from the same immune information
and differ only by M (the comparison of E26 stays fair when E is measured). `xav.exposure(time, r_factor)` returns the
offset quantity to give `xav.predict`. Without `r_factor`, or with R's factor equal to 1 (E = 1), S is the same
model to the last bit; the E26 numbers do not move. Three cautions: S's coefficients become deviations from R, no longer
absolute effects; Γ must come from other data than those S is fitted on (the registered Γ comes from transplant tables);
S then holds one piece of mechanism (R's), so call it "S without a cell model", not "S with no mechanism", and give
D and S the same R in any comparison. A factor of 0 (E far above 1) is refused.

Open directions, none started: measuring E itself (T-cell receptor diversity, immune cells
estimated from methylation) rather than through the blood count; a per-organ E for the organs of
E24-b; a tissue score for effects smaller than 1.25 per SD (E50 had power 0.66 to 0.70 at 1.19 to 1.21); a replication of the therapy
order in another cohort.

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

| Network model R (`immunity.json`) | Status | Test |
|---|---|---|
| Immune margin Γ from transplant SIRs: generic 1.097, specific 0.802 (0.536 without haematological deaths) | kept (the transplant table predicts the HIV table up to one factor) | E38 |
| One immune scale shared by all organs between the two deficits; a larger scale for virus-driven cancers | refuted | E38 |
| Lymphocyte count acting linearly on E | refuted | E38 |
| Lymphocyte count acting only in its low tail (about −0.03 per SD, too small for E37) | survives, fixed mostly by the algebra | E38 |
| Ring score of T cells in breast tumours (Betti 1) | untested (its positive control failed) | E39 |
| Breast-specific markers beyond generic ones; generic tissue markers beyond specific ones | kept; not kept | E39 |
| Response to atezolizumab ordered inflamed > excluded > desert; its registered size | order kept; size refuted | E40 |

"Not kept" means not shown with these data. It is not a refutation in biology.

## What is checked, and how far

- **Formulas** (`lean/DualModel.lean`, kernel-checked): the adjustment goes the right way and
  never overshoots; ages see only the product `r × rho`; the dual layer changes nothing when
  its coefficients are zero. `lean/NetworkModel.lean` adds R's factor: 1 at the reference, monotone
  in E and Γ, the SIR-to-sensitivity inverse, and the margin form equal to the one-organ form.
  These are properties of formulas, not of data.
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
