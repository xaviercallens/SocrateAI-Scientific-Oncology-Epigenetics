"""kal - Knudson-type Age Likelihood: the cell model M.

normal cell -> initiated cell (rate r) -> clone growing at g per year -> first malignant cell (rate rho) -> onset after `lag` years.
Exact risk by age, exposures as periods of life that multiply one of the three numbers. Engine: cellmodel/clonal_expansion.py.
"""
import numpy as np
from clonal_expansion import (Period, cumulative_hazard, doubling_time, hazard, hazard_constant, log_likelihood,  # noqa: F401
                              simulate_onset, survival)
import tissues as _tissues

__all__ = ["Period", "cumulative_hazard", "hazard", "survival", "hazard_constant", "doubling_time", "log_likelihood",
           "simulate_onset", "expected", "risk", "reference"]


def expected(age_start, age_stop, r, g, rho, periods=(), lag=0.0):
    """Expected number of onsets between two ages for a person free of the event at `age_start`: H(stop) - H(start)."""
    return cumulative_hazard(age_stop, r, g, rho, periods, lag) - cumulative_hazard(age_start, r, g, rho, periods, lag)


def risk(age_start, age_stop, r, g, rho, periods=(), lag=0.0):
    """Probability of onset between two ages, given none before `age_start`: 1 - exp(-expected)."""
    return 1.0 - np.exp(-expected(age_start, age_stop, r, g, rho, periods, lag))


def reference(name="all_cancer_death_us_adults"):
    """A registered parameter set with its source and level of evidence (cellmodel/tissues.json)."""
    return _tissues.get(name)
