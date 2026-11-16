# Pre-registration — an autoresearch-style loop on 13 hypotheses for better personalisation

**Registered before the loop was run on any real outcome.** The code
(`sim/autoresearch_loop.py`) is committed with this file and was exercised
only on synthetic data (`--selftest`, a simulated trial with a known
interaction, which the loop recovers on development and on the locked
control). The ordering is checkable in the history.

**Registered:** 2026-11-16

---

## 1. What is borrowed from karpathy/autoresearch, and what is not

Borrowed: a **fixed** evaluation harness the loop never edits, **one** scalar
metric, a list of candidate changes tried one after the other, and the rule
*keep the change if the metric improved, otherwise discard it*.

Not borrowed: the original trains a small language model on a GPU and lets an
agent write free-form code changes overnight. Here there is no GPU, the
"changes" are 13 hypotheses fixed in advance in code, and the loop is
deterministic. This is an adaptation of the method, not a run of that
repository.

Added, because this programme's own simulations show that choosing the best of
several models after the fact manufactures signal on small samples:

1. **A locked control sample** (40 % of patients, stratified by arm and event,
   fixed seed), consulted **once**, after the loop has ended.
2. **Null loops**: the entire 13-hypothesis loop is replayed on the development
   sample with treatment labels permuted, where no differential effect can
   exist. The real loop's final metric is compared with that distribution.

## 2. Data

Hugging Face is not reachable from the execution environment (the network
policy refuses the host), and a search of the Hub found synthetic or
text-only oncology datasets, not individual patient data from randomised
trials. The data used instead are public teaching datasets bundled in the
`SurvSet` Python package:

| Dataset | Trial | Comparison used | Role |
|---|---|---|---|
| `colon` | adjuvant chemotherapy in colon cancer (Moertel) | levamisole + 5-FU vs observation | **primary** |
| `GBSG2` | German Breast Cancer Study Group 2 | hormonal therapy yes/no | secondary |
| `prostate` | Byar & Green oestrogen trial | 1.0 or 5.0 mg vs placebo or 0.2 mg | secondary |
| `e1684` | ECOG 1684, melanoma | interferon vs observation | secondary |
| `veteran` | Veterans' Administration lung cancer trial | test vs standard chemotherapy | secondary |

Seen before registration: column names, arm counts, overall event proportion
and median follow-up of each dataset. **No outcome was tabulated by arm or by
covariate.** Declared caveat for `GBSG2`: hormonal therapy was not randomised
for every patient in that study, so its treatment contrast may be confounded.
These are decades-old trials with a handful of clinical covariates and no
molecular data; whatever is found says nothing about current care.

## 3. Metric (fixed)

A candidate produces, for each patient, a predicted-benefit score (higher =
the treatment is expected to protect more). Scores are obtained **out of
fold** (5 folds × 2 repeats, stratified by arm and event; every
data-dependent step — imputation, scaling, feature choice, fitting — is inside
the fold). The metric is **minus the z statistic of the treatment × score
term** in a Cox model, averaged over repeats. Higher is better; under no
heterogeneity it is centred on 0.

## 4. The 13 hypotheses, in the order they are tried

Reference H0: one Cox model with every treatment × covariate interaction,
ridge penalty.

| | Hypothesis | Change |
|---|---|---|
| H1 | Interactions are over-fitted | penalty × 10 |
| H2 | Interactions are over-shrunk | penalty ÷ 10 |
| H3 | Only a few covariates modify the effect | L1 penalty |
| H4 | Arms have different prognostic structure | one Cox model per arm |
| H5 | Effect modification is non-linear | random survival forest per arm |
| H6 | … and additive in small trees | gradient-boosted survival per arm |
| H7 | Benefit simply follows baseline risk | score = prognostic index |
| H8 | Thresholds and curvature matter | squares and logs of continuous covariates |
| H9 | A fixed-horizon outcome is easier to learn | logistic model at the median event time |
| H10 | Main effects are a nuisance | modified-covariate method (Tian 2014) |
| H11 | Fewer covariates are better | the 3 most prognostic, chosen inside each fold |
| H12 | The estimate is unstable | bootstrap aggregation, 10 resamples |
| H13 | Treatment should be a splitting variable | single forest, treatment as a feature |

Each change is applied to the current best configuration and kept if the
development metric is strictly higher.

## 5. Prediction and verdict

Prediction, stated before the data: **the loop will not find validated
personalisation on the primary dataset.** Reasons: no covariate of this trial
is, to our knowledge, an established modifier of the chemotherapy effect; and
by note IV's own calculation the locked control (about 120 deaths) can only
detect very large heterogeneity. The prediction is therefore unsurprising if
confirmed; its interest is in what the null loops measure.

| On `colon` | Verdict |
|---|---|
| control z ≤ −1.96 **and** selection-corrected p < 0.05 | personalisation found; prediction refuted |
| exactly one of the two | ambiguous; reported as such |
| neither | **not found on this dataset** — never "does not exist" |

Reported whatever they show: the reference H0 on the locked control; the mean
final metric of the null loops (what 13 tries produce from nothing); the share
of null loops exceeding +1.96; the four secondary datasets, descriptively, with
no null loops and no verdict.

## 6. Limits accepted in advance

Permuting treatment removes the average effect along with any heterogeneity,
so the null is "no treatment effect of any kind", slightly different from "an
effect that is the same for everyone". Fifty null loops give a p-value no
finer than 0.02. Thirteen hypotheses in a fixed order is one path among many;
another order could keep different changes. None of the models is a tabular
foundation model: those could not be installed here.
