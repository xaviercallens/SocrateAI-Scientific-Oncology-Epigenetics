"""xav - eXpectation As offset, Verified: the statistical model S, and the dual layer D that starts from M.

S   expected = exp(b0 + f(age) + b.x) x time at risk [x R's factor]   learns everything from the data
D   expected = (expected by M) [x R's factor] x exp(c0 + c.x)         learns only what M (and R) misses
Both are log-linear Poisson models; only the offset differs. Engine: cellmodel/dual.py.

R's factor (res.modifier(E)) can enter S as a FIXED offset, as it enters D (res.offset), so that S and D start from the
same immune information. S then still has no cell mechanism: no initiation, clonal growth or conversion, no M. What it
is given is one external multiplier per person, computed from E and a margin Gamma that was not fitted on these data.
With R's factor equal to 1 everywhere (E = 1), S is the same model, to the last bit.
"""
import numpy as np
import dual as _dual
from dual import intervals, poisson_fit, poisson_loglik, poisson_mean, rcs  # noqa: F401

__all__ = ["rcs", "intervals", "poisson_fit", "poisson_mean", "poisson_loglik", "fit_statistical", "fit_dual", "predict",
           "likelihood_ratio", "exposure"]


def _design(X):
    X = np.asarray(X, float)
    return X if X.ndim == 2 else X[:, None]


def exposure(time_at_risk, r_factor=None):
    """S's offset quantity: time at risk, times R's factor when one is given (`res.modifier(E)`; `res.offset(time, E)` is
    the same product). With no factor, `time_at_risk` itself comes back unchanged. Use it with `predict` for S.
    Refuses a factor that is not strictly positive and finite (R floors its factor at 0 for E far above 1: log 0 has no
    meaning as an offset) or whose shape does not match."""
    if r_factor is None:
        return time_at_risk
    t = np.asarray(time_at_risk, float)
    f = np.asarray(r_factor, float)
    if not np.all(np.isfinite(f)) or np.any(f <= 0.0):
        raise ValueError("r_factor must be finite and strictly positive for every person (E far above 1 gives 0)")
    try:
        same = np.broadcast_shapes(t.shape, f.shape) == t.shape     # a (n, 1) factor against (n,) would make (n, n)
    except ValueError:
        same = False
    if not same:
        raise ValueError(f"r_factor shape {f.shape} does not match time at risk {t.shape}")
    return t * f


def fit_statistical(X, events, time_at_risk, ridge=0.0, r_factor=None):
    """S. `X` has a column of ones first. `r_factor` (optional): R's factor per person, a FIXED offset next to time at
    risk, so that S starts from the same immune information as D; the coefficients are then deviations from R, and S
    still has no cell model. Without it, nothing changes. -> (coefficients, log-likelihood)."""
    return poisson_fit(_design(X), events, np.log(exposure(time_at_risk, r_factor)), ridge)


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
