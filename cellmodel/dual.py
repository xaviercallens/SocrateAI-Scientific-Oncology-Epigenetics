"""The dual model: a statistical layer beside the cell model (S) or on top of it (D), and self-adjustment.

numpy only. Nothing here is validated for a patient; it is a research tool.

S  a Poisson model on intervals of follow-up (a flexible parametric survival model): absolute risks from the top.
D  the same model with the expectation of a mechanistic model as offset: it learns only what that model misses.
Self-adjustment: a shrunk recalibration of the level from observed and expected counts (updating "in the large").
Timing: the age at which a profile reaches a reference risk ("equal management of equal risk").

References: Crowther and Lambert 2014 (flexible parametric models); Binuya et al. 2022 (updating: recalibration,
revision, extension); He et al. 2024 and Wang et al. 2024 (risk-adapted starting age). See docs/MODELE-DUAL.md.
"""
from __future__ import annotations

import numpy as np


def rcs(x, knots):
    """Restricted cubic spline basis: x and len(knots) - 2 non-linear terms, linear beyond the outer knots."""
    x = np.asarray(x, float)
    k = np.asarray(knots, float)
    if len(k) < 3 or np.any(np.diff(k) <= 0):
        raise ValueError("at least three increasing knots")
    scale = (k[-1] - k[0]) ** 2
    cube = lambda u: np.maximum(u, 0.0) ** 3
    cols = [x]
    for j in range(len(k) - 2):
        cols.append((cube(x - k[j]) - cube(x - k[-2]) * (k[-1] - k[j]) / (k[-1] - k[-2])
                     + cube(x - k[-1]) * (k[-2] - k[j]) / (k[-1] - k[-2])) / scale)
    return np.column_stack(cols)


def poisson_mean(X, beta, offset=0.0):
    return np.exp(np.clip(X @ beta + offset, -700, 700))


def poisson_loglik(y, mu):
    """Sum of y ln(mu) - mu (the constant in y is left out)."""
    mu = np.maximum(mu, 1e-300)
    return float(np.sum(y * np.log(mu) - mu))


def poisson_fit(X, y, offset=0.0, ridge=0.0, iters=100, tol=1e-10):
    """Newton iterations for a log-linear Poisson model. -> (coefficients, log-likelihood). `ridge` penalises all but column 0."""
    X = np.asarray(X, float)
    y = np.asarray(y, float)
    off = np.broadcast_to(np.asarray(offset, float), y.shape)
    beta = np.zeros(X.shape[1])
    beta[0] = np.log(max(y.sum(), 0.5) / np.exp(off).sum()) if np.allclose(X[:, 0], 1.0) else 0.0
    pen = np.full(X.shape[1], ridge)
    pen[0] = 0.0
    last = -np.inf
    for _ in range(iters):
        mu = poisson_mean(X, beta, off)
        grad = X.T @ (y - mu) - pen * beta
        hess = (X * mu[:, None]).T @ X + np.diag(pen)
        step = np.linalg.solve(hess, grad)
        f = 1.0
        while f > 1e-6:                                          # step halving if the likelihood goes down
            cand = beta + f * step
            ll = poisson_loglik(y, poisson_mean(X, cand, off)) - 0.5 * float(pen @ cand ** 2)
            if ll >= last - 1e-12 or not np.isfinite(last):
                break
            f /= 2
        beta = cand
        if abs(ll - last) < tol * (1 + abs(ll)):
            break
        last = ll
    return beta, poisson_loglik(y, poisson_mean(X, beta, off))


def intervals(follow, event, width=1.0):
    """Cut each person's follow-up into intervals. -> (person index, start, stop, event in the interval)."""
    follow = np.asarray(follow, float)
    event = np.asarray(event, float)
    person, start, stop, ev = [], [], [], []
    j = 0
    while True:
        lo = j * width
        k = np.flatnonzero(follow > lo + 1e-12)
        if len(k) == 0:
            break
        hi = np.minimum(lo + width, follow[k])
        person.append(k)
        start.append(np.full(len(k), lo))
        stop.append(hi)
        ev.append(event[k] * (follow[k] <= lo + width + 1e-12))
        j += 1
    return np.concatenate(person), np.concatenate(start), np.concatenate(stop), np.concatenate(ev)


def shrunk_factor(observed, expected, strength=50.0):
    """Self-adjustment of the level: exp(ln(O/E) * O/(O + strength)). With no event, or no expectation, the model is left alone."""
    if observed <= 0 or expected <= 0:
        return 1.0
    return float(np.exp(np.log(observed / expected) * observed / (observed + strength)))


def age_at_threshold(ages, risks, threshold):
    """First age at which the risk reaches the threshold (linear between the ages given); nan if it never does."""
    ages = np.asarray(ages, float)
    risks = np.asarray(risks, float)
    above = np.flatnonzero(risks >= threshold)
    if len(above) == 0:
        return float("nan")
    i = above[0]
    if i == 0:
        return float(ages[0])
    return float(ages[i - 1] + (threshold - risks[i - 1]) * (ages[i] - ages[i - 1]) / (risks[i] - risks[i - 1]))


def observed_expected(observed, expected):
    """O/E with a Poisson interval on O. -> (ratio, low, high)."""
    if expected <= 0:
        return float("nan"), float("nan"), float("nan")
    half = 1.96 * np.sqrt(max(observed, 0.0))
    return observed / expected, max(observed - half, 0.0) / expected, (observed + half) / expected
