"""Checks of the engine. Run: python3 -m pytest cellmodel -q   (needs numpy, scipy, pytest)"""
import numpy as np
from scipy.integrate import solve_ivp

from clonal_expansion import Period, cumulative_hazard, hazard, hazard_constant, log_likelihood, simulate_onset, survival

R, G, RHO = 0.2, 0.09, 4e-6


def test_constant_parameters_match_the_published_closed_form():
    ages = np.array([30.0, 50.0, 70.0, 90.0])
    assert np.allclose(hazard(ages, R, G, RHO), hazard_constant(ages, R, G, RHO), rtol=1e-5)


def test_periods_match_the_differential_equation():
    stretches = [(70 - 5 - 45, 0.0, 0.0, 0.0), (45 - 18, 0.3, 0.4, 0.2), (18.0, 0.0, 0.0, 0.0)]   # read backwards from age 70, lag 5
    z, total = 0.0, 0.0
    for length, dr, dg, drho in stretches:
        g, rho = G * np.exp(dg), RHO * np.exp(drho)
        d = np.sqrt(g * g + 4 * rho)
        p, q = (-g - d) / 2, (-g + d) / 2
        s = solve_ivp(lambda u, y: [(y[0] - p) * (y[0] - q), -R * np.exp(dr) * y[0]], (0, length), [z, 0.0], rtol=1e-11, atol=1e-14)
        z, total = s.y[0, -1], total + s.y[1, -1]
    per = [Period(18, 45, "r", 0.3), Period(18, 45, "g", 0.4), Period(18, 45, "rho", 0.2)]
    assert abs(cumulative_hazard(70.0, R, G, RHO, per, lag=5.0) / total - 1) < 1e-6


def test_an_empty_or_null_period_changes_nothing():
    base = cumulative_hazard(65.0, R, G, RHO)
    assert np.isclose(base, cumulative_hazard(65.0, R, G, RHO, [Period(20, 20, "g", 1.0)]))
    assert np.isclose(base, cumulative_hazard(65.0, R, G, RHO, [Period(20, 40, "g", 0.0)]))
    assert np.isclose(base, cumulative_hazard(65.0, R, G, RHO, [Period(np.inf, np.inf, "r", 1.0)]))


def test_overlapping_periods_and_people_in_arrays():
    start = np.array([18.0, np.inf, 25.0])
    stop = np.array([40.0, np.inf, np.inf])
    per = [Period(start, stop, "g", 0.25), Period(30.0, 60.0, "r", 0.5)]
    H = cumulative_hazard(np.array([70.0, 70.0, 70.0]), R, G, RHO, per)
    assert H.shape == (3,) and H[2] > H[0] > H[1] > 0
    assert np.all(np.diff(survival(np.array([40.0, 60.0, 80.0]), R, G, RHO)) < 0)


def test_simulation_agrees_with_the_survival_curve():
    rng = np.random.default_rng(1)
    n = 200000
    onset = simulate_onset(rng, np.full(n, 2.0), G, RHO)
    for a in (60.0, 75.0):
        assert abs((onset > a).mean() - float(survival(a, 2.0, G, RHO))) < 0.005


def test_likelihood_prefers_the_site_that_generated_the_data():
    rng = np.random.default_rng(2)
    n = 60000
    start = np.where(rng.random(n) < 0.5, 18.0, np.inf)
    truth = [Period(start, np.inf, "g", 0.3)]
    onset = simulate_onset(rng, np.full(n, 2.0), G, RHO, truth, max_age=85.0)
    event = np.isfinite(onset)
    age = np.where(event, onset, 85.0)
    def best(site, grid):
        return max(log_likelihood(age, event, 2.0, G, RHO, [Period(start, np.inf, site, a)]).sum() for a in grid)
    assert best("g", np.linspace(0.1, 0.5, 9)) > best("r", np.linspace(0.2, 3.0, 15))
