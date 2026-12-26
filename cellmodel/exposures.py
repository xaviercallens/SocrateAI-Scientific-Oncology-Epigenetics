"""Building exposures: from a dated history to the `Period` objects the engines read.

Standalone: numpy only. MIT licence (see LICENSE-CODE.txt).

A `Period` multiplies one cell property between two ages. Real histories are richer: a dose
that changes several times, an effect that fades after stopping, a property of the cells
known from the laboratory. The helpers below turn each into periods, so that a new kind of
exposure does not require touching the engines.
"""
from __future__ import annotations

import numpy as np

from clonal_expansion import SITES, Period


def window(start, stop, site, log_effect):
    """One exposure between two ages. The same as Period, with a readable name."""
    return Period(start, stop, site, log_effect)


def steps(ages, levels, site, slope, shape="log-linear"):
    """A dose that changes at given ages. `levels[i]` holds from ages[i] to ages[i+1] (the last one for life).

    shape "log-linear": the property is multiplied by exp(slope * level)
    shape "power":      by (1 + level) ** slope        (a doubling of the dose adds less and less)
    """
    if len(ages) != len(levels):
        raise ValueError("ages and levels must have the same length")
    if shape not in ("log-linear", "power"):
        raise ValueError("shape must be 'log-linear' or 'power'")
    for earlier, later in zip(ages, ages[1:]):
        if np.any(np.asarray(later, float) < np.asarray(earlier, float)):
            raise ValueError("ages must not decrease")
    out = []
    for i, (a, level) in enumerate(zip(ages, levels)):
        stop = ages[i + 1] if i + 1 < len(ages) else np.inf
        level = np.asarray(level, float)
        effect = slope * level if shape == "log-linear" else slope * np.log1p(level)
        out.append(Period(a, stop, site, effect))
    return out


def fading(start, stop, site, log_effect, half_life, pieces=6, horizon=None):
    """An effect that holds from `start` to `stop`, then fades by half every `half_life` years.

    The fading is cut into `pieces` steps over `horizon` years (default: five half-lives), each
    at the mean level of its step, because the engines read constant stretches."""
    if np.any(np.asarray(half_life, float) <= 0):
        raise ValueError("half_life must be positive")
    if pieces < 1:
        raise ValueError("pieces must be at least 1")
    horizon = 5.0 * half_life if horizon is None else horizon
    out = [Period(start, stop, site, log_effect)]
    edges = np.linspace(0.0, horizon, pieces + 1)
    k = np.log(2.0) / half_life
    for lo, hi in zip(edges[:-1], edges[1:]):
        mean_level = (np.exp(-k * lo) - np.exp(-k * hi)) / (k * (hi - lo))
        out.append(Period(np.asarray(stop, float) + lo, np.asarray(stop, float) + hi, site, np.asarray(log_effect, float) * mean_level))
    return out


def from_biology(new_cells_per_year, division_rate, death_rate, mutation_rate):
    """The three numbers the model can learn, from four that biology measures.

    new_cells_per_year  initiated cells arising in the tissue per year (X)
    division_rate       divisions per initiated cell per year (alpha)
    death_rate          death or differentiation per initiated cell per year (beta)
    mutation_rate       malignant conversions per initiated cell per year (mu)
    Returns (r, g, rho). The way back does not exist: many biologies give the same three numbers."""
    x, a, b, m = (np.asarray(v, float) for v in (new_cells_per_year, division_rate, death_rate, mutation_rate))
    return x / a, a - b - m, a * m


def initiation_from_tissue(stem_cells, divisions_per_year, initiating_events_per_division):
    """Initiated cells arising per year, if they arise at division of the tissue's stem cells.

    The idea that risk follows the number of stem-cell divisions is Tomasetti and Vogelstein's
    (Science 2015); the values to put here are theirs or yours, none is shipped with this file."""
    return np.asarray(stem_cells, float) * np.asarray(divisions_per_year, float) * np.asarray(initiating_events_per_division, float)


__all__ = ["SITES", "Period", "window", "steps", "fading", "from_biology", "initiation_from_tissue"]
