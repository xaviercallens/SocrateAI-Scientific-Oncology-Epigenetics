"""xav - eXpectation As offset, Verified: the statistical model S, and the dual layer D that starts from M.

S   expected = exp(b0 + f(age) + b.x) x time at risk          learns everything from the data
D   expected = (expected by M) x exp(c0 + c.x)                learns only what M misses
Both are log-linear Poisson models; only the offset differs. Engine: cellmodel/dual.py.
"""
import numpy as np
import dual as _dual
from dual import intervals, poisson_fit, poisson_loglik, poisson_mean, rcs  # noqa: F401

__all__ = ["rcs", "intervals", "poisson_fit", "poisson_mean", "poisson_loglik", "fit_statistical", "fit_dual", "predict",
           "likelihood_ratio"]


def _design(X):
    X = np.asarray(X, float)
    return X if X.ndim == 2 else X[:, None]


def fit_statistical(X, events, time_at_risk, ridge=0.0):
    """S. `X` has a column of ones first. -> (coefficients, log-likelihood)."""
    return poisson_fit(_design(X), events, np.log(time_at_risk), ridge)


def fit_dual(X, events, expected_by_M, ridge=0.0):
    """D. `X` has a column of ones first; its coefficients are the alterations asked of M (all zero if M is right).
    -> (coefficients, log-likelihood)."""
    return poisson_fit(_design(X), events, np.log(expected_by_M), ridge)


def predict(X, coefficients, offset_quantity):
    """Expected events: exp(X.b) x offset_quantity (time at risk for S, M's expectation for D)."""
    return poisson_mean(_design(X), coefficients, np.log(offset_quantity))


def likelihood_ratio(X, events, expected_by_M):
    """Does the statistical layer see something missing in M? Twice the gain in log-likelihood of D over M with a free
    level only. Compare with a chi-square bar on (columns of X - 1) degrees of freedom. -> (ratio, degrees of freedom)."""
    X = _design(X)
    _, full = fit_dual(X, events, expected_by_M)
    _, level = fit_dual(X[:, :1], events, expected_by_M)
    return float(2 * (full - level)), X.shape[1] - 1
