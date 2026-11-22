"""Multi-stage clonal expansion: several rare events before the clone starts to grow.

Standalone: numpy only. MIT licence (see LICENSE-CODE.txt).

The two-stage model of `clonal_expansion.py` has one event before the clone. Here a cell line
needs m events before it becomes an initiated cell whose descendants grow:

    tissue --rates[0]--> stage 1 --rates[1]--> ... --rates[m-1]--> initiated --g--> clone --rho--> malignant

`rates` has m numbers:
    rates[0]     cell lines entering stage 1, per year, in the whole tissue        (if m > 1)
    rates[1..]   per year, per cell line, for each further step
    rates[-1]    the last step, into the growing clone, divided by the division rate alpha of
                 initiated cells: the same combination as `r` of the two-stage model
With m = 1 this is the two-stage model exactly, rates = [r].
With g = 0 and small rates it is the Armitage-Doll model: the rate rises as age to the power m.

Why only these combinations: ages at onset do not fix the biological rates one by one, only
products of them (Heidenreich, Luebeck, Moolgavkar 1997; Brouwer, Meza, Eisenberg 2017).

Method: the backward (characteristic) equations, as in the R package `msce` (which follows
Little, Vineis, Li 2008), integrated here with a fixed-step Runge-Kutta scheme. For a person
aged T, with u the time before T:
    dz/du   = z^2 + g z - rho            z(0) = 0      (z = alpha * (survival of one initiated cell - 1))
    dw_j/du = rate_j * (1 - w_j) * w_j+1  w_j(0) = 0    (w = 1 - survival of one stage-j cell line),
              the last one fed by -z in place of w
    dH/du   = rates[0] * w_1             (or r * (-z) when m = 1)
A `Period` multiplies r (the last step), g or rho between two ages, as in the two-stage model.

A model with more stages always fits at least as well. That is not evidence for more stages.
"""
from __future__ import annotations

import numpy as np

from clonal_expansion import SITES


def _multipliers(age_now, per):
    shift = {s: 0.0 for s in SITES}
    for on, off, site, eff in per:
        shift[site] = shift[site] + eff * ((on <= age_now) & (age_now < off))
    return {s: np.exp(v) for s, v in shift.items()}


def cumulative_hazard(age, rates, g, rho, periods=(), lag=0.0, steps_per_year=12):
    """H(age) with m = len(rates) events before clonal growth. Scalars or arrays of people."""
    rates = [np.asarray(v, float) for v in rates]
    if not rates:
        raise ValueError("rates needs at least one number")
    age, g, rho, *rates = np.broadcast_arrays(np.asarray(age, float), np.asarray(g, float), np.asarray(rho, float), *rates)
    t = np.maximum(age - lag, 0.0)
    per = [(np.broadcast_to(np.asarray(p.start, float), t.shape), np.broadcast_to(np.asarray(p.stop, float), t.shape),
            p.site, np.broadcast_to(np.asarray(p.log_effect, float), t.shape)) for p in periods]
    m = len(rates)
    n = int(max(200, np.ceil(float(np.max(t)) * steps_per_year))) if t.size else 200
    h = t / n

    def slope(u, y):
        mult = _multipliers(t - u, per)
        z, w, _ = y
        dz = z * z + g * mult["g"] * z - rho * mult["rho"]
        feed = -z
        dw = [None] * (m - 1)
        for j in range(m - 2, -1, -1):
            rate = rates[j + 1] * (mult["r"] if j + 1 == m - 1 else 1.0)
            dw[j] = rate * (1.0 - w[j]) * feed
            feed = w[j]
        dH = rates[0] * (mult["r"] if m == 1 else 1.0) * feed
        return dz, dw, dH

    def step(y, k, f):
        return (y[0] + f * k[0], [a + f * b for a, b in zip(y[1], k[1])], y[2] + f * k[2])

    y = (np.zeros_like(t), [np.zeros_like(t) for _ in range(m - 1)], np.zeros_like(t))
    for i in range(n):
        u = i * h
        k1 = slope(u, y)
        k2 = slope(u + h / 2, step(y, k1, h / 2))
        k3 = slope(u + h / 2, step(y, k2, h / 2))
        k4 = slope(u + h, step(y, k3, h))
        y = (y[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
             [a + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4) for a, b1, b2, b3, b4 in zip(y[1], k1[1], k2[1], k3[1], k4[1])],
             y[2] + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]))
    return y[2]


def hazard(age, rates, g, rho, periods=(), lag=0.0, eps=0.05, steps_per_year=12):
    """Rate of onset per year at `age` (numerical derivative of the cumulative hazard)."""
    age = np.asarray(age, float)
    up = cumulative_hazard(age + eps, rates, g, rho, periods, lag, steps_per_year)
    down = cumulative_hazard(age - eps, rates, g, rho, periods, lag, steps_per_year)
    return (up - down) / (2 * eps)


def survival(age, rates, g, rho, periods=(), lag=0.0, steps_per_year=12):
    """Probability of no onset by `age`."""
    return np.exp(-cumulative_hazard(age, rates, g, rho, periods, lag, steps_per_year))


def log_likelihood(onset_age, event, rates, g, rho, periods=(), lag=0.0, entry_age=None, steps_per_year=12):
    """Per-person log-likelihood, from birth or from `entry_age` (same convention as the two-stage file)."""
    h = np.maximum(hazard(onset_age, rates, g, rho, periods, lag, steps_per_year=steps_per_year), 1e-300)
    H = cumulative_hazard(onset_age, rates, g, rho, periods, lag, steps_per_year)
    if entry_age is not None:
        H = H - cumulative_hazard(entry_age, rates, g, rho, periods, lag, steps_per_year)
    return np.asarray(event, float) * np.log(h) - H
