"""Two-stage clonal expansion model of carcinogenesis, exact, with exposures that change over life.

Standalone: numpy only. No data, no fitting recipe tied to a study. MIT licence (see LICENSE-CODE.txt).

The model (Moolgavkar, Venzon, Knudson). In a tissue:
    normal cells  --r-->  initiated cells  --grow at net rate g-->  clone  --rho-->  first malignant cell
Only three combinations can be learnt from ages at onset:
    r   = X / alpha     initiation (X initiated cells per year, alpha divisions per year)
    g   = alpha - beta - mu   net growth of an initiated clone, per year
    rho = alpha * mu    malignant conversion
With p, q = (-g -/+ sqrt(g^2 + 4 rho)) / 2 and dz/ds = -(z - p)(z - q), z(T) = 0,
    cumulative hazard  H(T) = integral over 0..T of r(s) * (-z(s)) ds
which has a closed form on every stretch of life where r, g, rho are constant.

An exposure is a Period: between two ages it multiplies one of the three numbers ("site").
Everything is vectorised over people: scalars or arrays of the same length.

This is a description of a model, not of a person. A site that fits better is not a mechanism shown.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

SITES = ("r", "g", "rho")


@dataclass
class Period:
    """Between ages `start` and `stop`, the number `site` is multiplied by exp(log_effect)."""
    start: object
    stop: object
    site: str
    log_effect: object

    def __post_init__(self):
        if self.site not in SITES:
            raise ValueError(f"site must be one of {SITES}")


def _roots(g, rho):
    d = np.sqrt(g * g + 4 * rho)
    return (-g - d) / 2, (-g + d) / 2


def _piece(z, length, p, q):
    """One stretch read backwards from its end value z: integral of (-z), and z at its start."""
    c = q - p
    we = (z - p) / (z - q)
    w = we * np.exp(-c * length)
    return -p * length + np.log((1 - w) / (1 - we)), (p - q * w) / (1 - w)


def cumulative_hazard(age, r, g, rho, periods=(), lag=0.0):
    """H(age): expected number of onsets by `age`. `lag` years separate the first malignant cell from onset."""
    age, r, g, rho = np.broadcast_arrays(*(np.asarray(v, float) for v in (age, r, g, rho)))
    t = np.maximum(age - lag, 0.0)
    per = [(np.broadcast_to(np.asarray(p.start, float), t.shape), np.broadcast_to(np.asarray(p.stop, float), t.shape),
            p.site, np.broadcast_to(np.asarray(p.log_effect, float), t.shape)) for p in periods]
    cols = [np.zeros_like(t), t]
    for on, off, _, _ in per:
        cols += [np.minimum(on, t), np.minimum(off, t)]
    edges = np.sort(np.stack(cols, axis=-1), axis=-1)
    z, total = np.zeros_like(t), np.zeros_like(t)
    for j in range(edges.shape[-1] - 2, -1, -1):
        lo, hi = edges[..., j], edges[..., j + 1]
        mid = (lo + hi) / 2
        shift = {s: 0.0 for s in SITES}
        for on, off, site, eff in per:
            shift[site] = shift[site] + eff * ((on <= mid) & (mid < off))
        p, q = _roots(g * np.exp(shift["g"]), rho * np.exp(shift["rho"]))
        integral, z = _piece(z, hi - lo, p, q)
        total = total + r * np.exp(shift["r"]) * integral
    return total


def hazard(age, r, g, rho, periods=(), lag=0.0, eps=0.01):
    """Rate of onset per year at `age` (numerical derivative of the exact cumulative hazard)."""
    age = np.asarray(age, float)
    return (cumulative_hazard(age + eps, r, g, rho, periods, lag) - cumulative_hazard(age - eps, r, g, rho, periods, lag)) / (2 * eps)


def survival(age, r, g, rho, periods=(), lag=0.0):
    """Probability of no onset by `age`."""
    return np.exp(-cumulative_hazard(age, r, g, rho, periods, lag))


def hazard_constant(age, r, g, rho):
    """Closed-form rate when nothing changes over life (Heidenreich, Luebeck, Moolgavkar 1997). Used as a check."""
    p, q = _roots(np.asarray(g, float), np.asarray(rho, float))
    t = np.asarray(age, float)
    return r * p * q * (np.exp(-q * t) - np.exp(-p * t)) / (q * np.exp(-p * t) - p * np.exp(-q * t))


def doubling_time(g):
    """Years for an initiated clone to double."""
    return np.log(2) / np.asarray(g, float)


def simulate_onset(rng, r, g, rho, periods=(), lag=0.0, max_age=100.0, step=0.5):
    """Draw one age at onset per person (np.inf if none before max_age), by inversion on a grid of ages."""
    grid = np.arange(step, max_age + step / 2, step)
    n = np.broadcast(*(np.asarray(v) for v in (r, g, rho))).size
    for p in periods:
        n = max(n, np.broadcast(np.asarray(p.start), np.asarray(p.stop), np.asarray(p.log_effect)).size)
    H = np.stack([cumulative_hazard(np.full(n, a), r, g, rho, periods, lag) for a in grid], axis=-1)
    u = -np.log(rng.random(n))
    idx = (H < u[:, None]).sum(axis=1)
    out = np.full(n, np.inf)
    hit = idx < len(grid)
    i = idx[hit]
    rows = np.flatnonzero(hit)
    h0 = np.where(i > 0, H[rows, np.maximum(i - 1, 0)], 0.0)
    a0 = np.where(i > 0, grid[np.maximum(i - 1, 0)], 0.0)
    out[hit] = a0 + step * (u[hit] - h0) / np.maximum(H[rows, i] - h0, 1e-300)
    return out


def log_likelihood(onset_age, event, r, g, rho, periods=(), lag=0.0, entry_age=None):
    """Log-likelihood of ages at onset (event = 1) or at end of follow-up (event = 0), per person.
    With `entry_age`, people are followed from that age (delayed entry); without it, from birth."""
    h = np.maximum(hazard(onset_age, r, g, rho, periods, lag), 1e-300)
    H = cumulative_hazard(onset_age, r, g, rho, periods, lag)
    if entry_age is not None:
        H = H - cumulative_hazard(entry_age, r, g, rho, periods, lag)
    return np.asarray(event, float) * np.log(h) - H
