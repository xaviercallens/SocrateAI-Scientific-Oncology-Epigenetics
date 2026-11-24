"""kal - Knudson-type Age Likelihood: the cell model M.

normal cell -> initiated cell (rate r) -> clone growing at g per year -> first malignant cell (rate rho) -> onset after `lag` years.
Exact risk by age, exposures as periods of life that multiply one of the three numbers. Engine: cellmodel/clonal_expansion.py.

Since 1.3.0 (no new data) two parts of the published fit that are not cell biology can be switched on, both off by default:
  entry effect  g(tau) = 1 - b exp(-tau/s): cancer deaths missing in the first years after an examination (E15);
  frailty       a person's multiplier on the whole rate: sex, cadmium term m, inflammation score p.
`expected(..., entry=(b, s), frailty=log_multiplier)` applies them; `reference_expected()` applies the registered ones.
With both off the results are those of 1.2.0, bit for bit. A model that fits is not a model that is true.
"""
import numpy as np
from clonal_expansion import (Period, cumulative_hazard, doubling_time, hazard, hazard_constant, log_likelihood,  # noqa: F401
                              simulate_onset, survival)
import tissues as _tissues

__all__ = ["Period", "cumulative_hazard", "hazard", "survival", "hazard_constant", "doubling_time", "log_likelihood",
           "simulate_onset", "expected", "risk", "reference", "entry_factor", "frailty_log", "reference_expected",
           "reference_hazard"]

_GX, _GW = np.polynomial.legendre.leggauss(8)


def entry_factor(tau, b, s):
    """Entry effect g(tau) = 1 - b exp(-tau/s): share of the expected rate present `tau` years after an examination."""
    if not (0.0 <= b <= 1.0 and s > 0):
        raise ValueError("entry effect needs 0 <= b <= 1 and s > 0")
    return 1.0 - b * np.exp(-np.asarray(tau, float) / s)


def frailty_log(sex_ratio=1.0, male=0, dose_effect=0.0, dose=0.0, inflammation_effect=0.0, infl=0.0):
    """Log of a person's multiplier on the rate: male * ln(sex ratio) + m * dose + p * infl.
    `dose` is ln(1 + Cd/Cd0) and `infl` the inflammation score, as in the fitted model (cellmodel/tissues.json)."""
    return np.asarray(male, float) * np.log(sex_ratio) + dose_effect * np.asarray(dose, float) + inflammation_effect * np.asarray(infl, float)


def expected(age_start, age_stop, r, g, rho, periods=(), lag=0.0, entry=None, frailty=None):
    """Expected number of onsets between two ages for a person free of the event at `age_start`: H(stop) - H(start).

    entry=(b, s): the person is examined at `age_start`; the rate is multiplied by g(tau) = 1 - b exp(-tau/s), tau being
    the years since then (E15; the integral is closed by parts and an 8-point Gauss-Legendre rule on 0-1, 1-5, 5-end years).
    frailty: log of a multiplier on the rate of the person (see `frailty_log`). Both None: the 1.2.0 result, unchanged."""
    H0 = cumulative_hazard(age_start, r, g, rho, periods, lag)
    dH = cumulative_hazard(age_stop, r, g, rho, periods, lag) - H0
    if entry is None and frailty is None:
        return dH
    if entry is not None:
        b, sc = entry
        entry_factor(0.0, b, sc)                                    # validates b and s
        F = np.asarray(age_stop, float) - np.asarray(age_start, float)
        J = dH * np.exp(-F / sc)
        c1, c2 = np.minimum(1.0, F), np.minimum(5.0, F)
        for lo, hi in ((0 * F, c1), (c1, c2), (c2, F)):
            half, mid = (hi - lo) / 2, (hi + lo) / 2
            for x, w in zip(_GX, _GW):
                tau = mid + half * x
                J = J + w * half * (cumulative_hazard(np.asarray(age_start, float) + tau, r, g, rho, periods, lag) - H0) * np.exp(-tau / sc) / sc
        dH = dH - b * J
    if frailty is not None:
        dH = dH * np.exp(np.asarray(frailty, float))
    return dH


def risk(age_start, age_stop, r, g, rho, periods=(), lag=0.0, entry=None, frailty=None):
    """Probability of onset between two ages, given none before `age_start`: 1 - exp(-expected)."""
    return 1.0 - np.exp(-expected(age_start, age_stop, r, g, rho, periods, lag, entry, frailty))


def reference(name="all_cancer_death_us_adults"):
    """A registered parameter set with its source and level of evidence (cellmodel/tissues.json)."""
    return _tissues.get(name)


def _smoking_periods(ref, smoked_from, smoked_to):
    if smoked_from is None:
        return ()
    if ref.smoking_log_effect is None:
        raise ValueError(f"{ref.name}: no registered effect of smoking on g")
    return [Period(smoked_from, np.inf if smoked_to is None else smoked_to, "g", ref.smoking_log_effect)]


def _reference_parts(ref, male, dose, infl, smoked_from, smoked_to, entry, frailty):
    r = ref.parameters()[0]
    per = _smoking_periods(ref, smoked_from, smoked_to)
    en = None
    if entry:
        if not ref.has_entry():
            raise ValueError(f"{ref.name}: no registered entry effect")
        en = (ref.entry_b, ref.entry_s)
    fr = None
    if frailty:
        if not ref.has_frailty():
            raise ValueError(f"{ref.name}: no registered frailty term")
        r = r * np.where(np.asarray(male) == 1, ref.sex_ratio, 1.0)
        fr = frailty_log(1.0, 0, ref.dose_effect, dose, ref.inflammation_effect, infl)
    return r, per, en, fr


def reference_expected(age_start, age_stop, name="all_cancer_death_us_adults", male=0, dose=0.0, infl=0.0,
                       smoked_from=None, smoked_to=None, entry=True, frailty=True):
    """Expected cancer deaths of a person examined at `age_start`, followed to `age_stop`, under the registered fit
    (E17 as corrected in E21): sex ratio on r, cadmium and inflammation terms, entry effect, smoking from `smoked_from`
    to `smoked_to` (None = still smoking) multiplying g. entry=False, frailty=False give the bare engine.
    An INVENTED profile is not a forecast. Numbers are the rounded printed ones."""
    ref = _tissues.get(name)
    r, per, en, fr = _reference_parts(ref, male, dose, infl, smoked_from, smoked_to, entry, frailty)
    return expected(age_start, age_stop, r, ref.g, ref.rho, per, ref.lag, en, fr)


def reference_hazard(age, name="all_cancer_death_us_adults", male=0, dose=0.0, infl=0.0, smoked_from=None, smoked_to=None,
                     frailty=True):
    """Rate per year at `age` under the registered fit, without the entry effect (which depends on the examination)."""
    ref = _tissues.get(name)
    r, per, _, fr = _reference_parts(ref, male, dose, infl, smoked_from, smoked_to, False, frailty)
    h = hazard(age, r, ref.g, ref.rho, per, ref.lag)
    return h if fr is None else h * np.exp(fr)
