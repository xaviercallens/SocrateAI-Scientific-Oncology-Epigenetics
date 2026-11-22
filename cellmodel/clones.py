"""The clone itself: does it survive, how large is it, how many are visible at a given age.

Standalone: numpy only. MIT licence (see LICENSE-CODE.txt).

Ages at onset fix only g = alpha - beta - mu and rho = alpha * mu. To speak of the size of a
clone one more number is needed from outside: the division rate `alpha` of its cells (per
year). Then `beta = alpha - g` is the rate at which a cell dies or differentiates. That number
comes from cell biology, not from this file.

Each initiated cell starts a linear birth-death process (classical results; Kendall 1948).
With g = alpha - beta, one cell at time 0:
    still alive at t           S(t) = g / (alpha - beta * exp(-g t))          (1 / (1 + alpha t) if g = 0)
    size if alive: geometric with mean  M(t) = exp(g t) / S(t)
    P(size >= n | alive)       (1 - 1/M(t)) ** (n - 1)
Most clones die out early by chance; the survivors are larger than exp(g t). A measured
average growth of visible clones is therefore not g itself (see test E22 of the programme).

With initiated cells arising at X per year, the number of clones of at least n cells at a
given age is Poisson, with mean  integral of X * S(age - s) * P(size >= n) ds
(Dewanji, Venzon, Moolgavkar 1989). This is what a count of polyps at endoscopy, or the share
of people with a detectable blood clone at each age, can be compared with: an intermediate
observation, years before any cancer. The same counting describes any lineage that starts
rarely and then grows on its own (a resistant bacterial or viral lineage in a host, for
instance); nothing here was tested on such data.

Not included: the loss of clones that became malignant (rho is tiny), competition between
clones, a limit to growth, changes of alpha or beta with age.
"""
from __future__ import annotations

import numpy as np


def _g(alpha, beta):
    return np.asarray(alpha, float) - np.asarray(beta, float)


def survival_probability(t, alpha, beta):
    """Probability that a clone started by one cell still has at least one cell after t years."""
    t, alpha, beta = (np.asarray(v, float) for v in (t, alpha, beta))
    g = alpha - beta
    safe = np.where(np.abs(g) < 1e-12, 1.0, g)
    with np.errstate(over="ignore", invalid="ignore"):
        general = safe / (alpha - beta * np.exp(-safe * t))
    return np.where(np.abs(g) < 1e-12, 1.0 / (1.0 + alpha * t), general)


def mean_size_if_alive(t, alpha, beta):
    """Mean number of cells of a clone that is still alive after t years."""
    return np.exp(_g(alpha, beta) * np.asarray(t, float)) / survival_probability(t, alpha, beta)


def prob_size_at_least(n, t, alpha, beta):
    """Probability that a clone started by one cell has at least n cells after t years (n >= 1)."""
    m = mean_size_if_alive(t, alpha, beta)
    return survival_probability(t, alpha, beta) * (1.0 - 1.0 / m) ** (np.asarray(n, float) - 1.0)


def expected_clones(age, initiation_per_year, alpha, beta, min_cells=1, points=2000):
    """Mean number of clones of at least `min_cells` cells at `age`, initiated cells arising at a constant rate."""
    age = np.asarray(age, float)
    s = np.linspace(0.0, 1.0, points)
    tau = age[..., None] * s                                   # time since the clone started
    f = prob_size_at_least(min_cells, tau, alpha, beta)
    integral = np.sum((f[..., 1:] + f[..., :-1]) / 2, axis=-1) * age / (points - 1)
    return np.asarray(initiation_per_year, float) * integral


def prevalence(age, initiation_per_year, alpha, beta, min_cells=1, points=2000):
    """Share of people with at least one clone of at least `min_cells` cells at `age`."""
    return 1.0 - np.exp(-expected_clones(age, initiation_per_year, alpha, beta, min_cells, points))


def cells_for_fraction(fraction, tissue_cells):
    """Number of cells a clone needs to reach a given fraction of a tissue of `tissue_cells` cells."""
    return np.maximum(1.0, np.ceil(np.asarray(fraction, float) * np.asarray(tissue_cells, float)))


def simulate_clone(rng, t, alpha, beta, n_clones, dt=0.01):
    """Sizes after t years of `n_clones` clones started by one cell each (small time steps; for checks)."""
    size = np.ones(n_clones, dtype=np.int64)
    for _ in range(int(round(t / dt))):
        size = size + rng.binomial(size, alpha * dt) - rng.binomial(size, beta * dt)
        size = np.maximum(size, 0)
    return size
