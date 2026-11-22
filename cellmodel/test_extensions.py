"""Checks of the extensions. Run from this folder: python3 -m pytest -q   (needs numpy, pytest)"""
import numpy as np
import pytest

import clonal_expansion as two
import clones
import exposures
import multistage
import tissues
from clonal_expansion import Period

R, G, RHO = 0.2, 0.09, 4e-6


# ---- multistage ---------------------------------------------------------------------------

def test_one_stage_is_the_exact_two_stage_model_with_periods():
    ages = np.array([40.0, 60.0, 80.0])
    per = [Period(18, 45, "g", 0.3), Period(30, np.inf, "r", 0.5), Period(50, 60, "rho", 0.4)]
    exact = two.cumulative_hazard(ages, R, G, RHO, per, lag=5.0)
    numeric = multistage.cumulative_hazard(ages, [R], G, RHO, per, lag=5.0, steps_per_year=40)
    assert np.allclose(numeric, exact, rtol=2e-3)


def test_without_growth_the_rate_rises_as_a_power_of_age():
    # Armitage-Doll: m events before the clone, no growth, one conversion: rate ~ age ** m
    for m, rates in ((1, [1e-3]), (2, [1e-3, 1e-3]), (3, [1e-3, 1e-3, 1e-3])):
        h = multistage.hazard(np.array([40.0, 80.0]), rates, 0.0, 1e-9)
        assert abs(np.log(h[1] / h[0]) / np.log(2.0) - m) < 0.02


def test_two_stages_without_growth_match_the_small_rate_formula():
    nu, kappa, rho, T = 2e-3, 3e-3, 1e-8, 70.0     # H = nu * kappa * rho * T**3 / 6 when everything is rare
    H = float(multistage.cumulative_hazard(T, [nu, kappa], 0.0, rho))
    assert abs(H / (nu * kappa * rho * T ** 3 / 6) - 1) < 1e-3


def test_more_stages_delay_onset_and_arrays_of_people_work():
    ages = np.array([50.0, 70.0, 90.0])
    one = multistage.survival(ages, [R], G, RHO)
    two_stage = multistage.survival(ages, [0.5, R], G, RHO)
    assert one.shape == (3,) and np.all(np.diff(one) < 0) and np.all(np.diff(two_stage) < 0)
    start = np.array([18.0, np.inf, 30.0])
    H = multistage.cumulative_hazard(np.full(3, 70.0), [0.5, R], G, RHO, [Period(start, np.inf, "g", 0.25)])
    assert H[0] > H[2] > H[1] > 0


def test_likelihood_of_the_multistage_engine_agrees_with_the_exact_one():
    age = np.array([55.0, 68.0, 80.0]); event = np.array([1.0, 0.0, 1.0]); entry = np.array([40.0, 50.0, 60.0])
    a = two.log_likelihood(age, event, R, G, RHO, entry_age=entry)
    b = multistage.log_likelihood(age, event, [R], G, RHO, entry_age=entry, steps_per_year=40)
    assert np.allclose(a, b, atol=5e-3)


# ---- clones -------------------------------------------------------------------------------

def test_clone_formulas_agree_with_simulated_clones():
    rng = np.random.default_rng(3)
    alpha, beta, t = 0.5, 0.4, 10.0
    size = clones.simulate_clone(rng, t, alpha, beta, 40000)
    alive = size > 0
    assert abs(alive.mean() - float(clones.survival_probability(t, alpha, beta))) < 0.01
    assert abs(size[alive].mean() / float(clones.mean_size_if_alive(t, alpha, beta)) - 1) < 0.05
    assert abs((size >= 5).mean() - float(clones.prob_size_at_least(5, t, alpha, beta))) < 0.01
    assert abs(size.mean() / np.exp((alpha - beta) * t) - 1) < 0.06            # mean over all clones is exp(g t)


def test_clone_limits():
    assert np.isclose(clones.survival_probability(0.0, 0.5, 0.4), 1.0)
    assert np.isclose(clones.survival_probability(1e4, 0.5, 0.4), 0.2)          # g / alpha in the long run
    assert np.isclose(clones.survival_probability(10.0, 0.5, 0.5), 1 / 6)       # critical case
    assert np.isclose(clones.mean_size_if_alive(10.0, 0.5, 0.5), 6.0)
    assert np.isclose(clones.prob_size_at_least(1, 7.0, 0.5, 0.4), clones.survival_probability(7.0, 0.5, 0.4))


def test_visible_clones_rise_with_age_and_fall_with_the_size_asked():
    ages = np.array([40.0, 60.0, 80.0])
    n = clones.expected_clones(ages, 2.0, 1.0, 0.9, min_cells=100)
    assert np.all(np.diff(n) > 0)
    assert clones.expected_clones(60.0, 2.0, 1.0, 0.9, min_cells=1000) < clones.expected_clones(60.0, 2.0, 1.0, 0.9, min_cells=100)
    p = clones.prevalence(ages, 2.0, 1.0, 0.9, min_cells=100)
    assert np.all((p > 0) & (p < 1)) and np.all(np.diff(p) > 0)
    assert clones.cells_for_fraction(0.02, 1e5) == 2000


def test_expected_clones_agrees_with_a_direct_count():
    rng = np.random.default_rng(4)
    alpha, beta, age, rate, people = 0.6, 0.45, 30.0, 0.2, 4000
    births = rng.uniform(0, age, rng.poisson(rate * age * people))
    count = 0
    for lo in range(0, 30, 5):                                     # clones grouped by time since their start
        sel = births[(births >= lo) & (births < lo + 5)]
        for t in (lo + 2.5,):
            count += (clones.simulate_clone(rng, t, alpha, beta, len(sel), dt=0.02) >= 3).sum()
    assert abs(count / people / float(clones.expected_clones(age, rate, alpha, beta, min_cells=3)) - 1) < 0.12


# ---- exposures ----------------------------------------------------------------------------

def test_steps_reproduce_hand_written_periods():
    by_hand = [Period(18, 30, "g", 0.01 * 10), Period(30, 45, "g", 0.01 * 20), Period(45, np.inf, "g", 0.0)]
    built = exposures.steps([18, 30, 45], [10, 20, 0], "g", 0.01)
    assert np.isclose(two.cumulative_hazard(70.0, R, G, RHO, by_hand), two.cumulative_hazard(70.0, R, G, RHO, built))
    power = exposures.steps([18], [3.0], "r", 2.0, shape="power")
    assert np.isclose(power[0].log_effect, 2.0 * np.log(4.0))
    with pytest.raises(ValueError):
        exposures.steps([18, 30], [1.0], "g", 0.1)


def test_a_fading_effect_lies_between_stopping_at_once_and_never_stopping():
    stop_now = two.cumulative_hazard(75.0, R, G, RHO, [Period(18, 40, "g", 0.3)])
    never_stop = two.cumulative_hazard(75.0, R, G, RHO, [Period(18, np.inf, "g", 0.3)])
    fade = two.cumulative_hazard(75.0, R, G, RHO, exposures.fading(18, 40, "g", 0.3, half_life=5.0))
    assert stop_now < fade < never_stop
    short = two.cumulative_hazard(75.0, R, G, RHO, exposures.fading(18, 40, "g", 0.3, half_life=0.01))
    assert abs(short / stop_now - 1) < 1e-3


def test_from_biology_gives_the_three_identifiable_numbers():
    r, g, rho = exposures.from_biology(new_cells_per_year=2.0, division_rate=10.0, death_rate=9.9, mutation_rate=4e-7)
    assert np.isclose(r, 0.2) and np.isclose(g, 0.1 - 4e-7) and np.isclose(rho, 4e-6)
    # two different biologies, the same three numbers, the same risk at every age: not identifiable
    r2, g2, rho2 = exposures.from_biology(4.0, 20.0, 19.9 + 2e-7, 2e-7)
    assert np.allclose([r, g, rho], [r2, g2, rho2])
    assert np.isclose(exposures.initiation_from_tissue(1e6, 12.0, 1e-7), 1.2)


# ---- tissues ------------------------------------------------------------------------------

def test_registry_carries_sources_and_refuses_numbers_without_one():
    assert "all_cancer_death_us_adults" in tissues.names()
    for name in tissues.names():
        t = tissues.get(name)
        assert t.source and t.evidence in tissues.EVIDENCE
    r, g, rho = tissues.get("all_cancer_death_us_adults").parameters()
    assert two.survival(80.0, r, g, rho, lag=5.0) < 1
    with pytest.raises(ValueError):
        tissues.get("blood_clones_sardinia").parameters()            # a growth rate alone is not a risk model
    with pytest.raises(ValueError):
        tissues.Tissue(name="x", label="x", evidence="fitted", source=" ")
    with pytest.raises(ValueError):
        tissues.Tissue(name="x", label="x", evidence="hoped", source="somewhere")
    with pytest.raises(ValueError):
        tissues.register(tissues.get("prostate_diagnosis_us_men"))
    with pytest.raises(KeyError):
        tissues.get("unknown tissue")


# ---- agreement with another implementation, and with the equation itself ------------------

def test_two_stage_engine_reproduces_the_published_test_values_of_the_r_package_msce():
    # tests/testthat/test_tsce.R of msce 1.0.2 (C. Simonetto, GPL >= 2): constant parameters, the expected numbers only are quoted.
    # msce's gamma is alpha - beta, so our g is gamma - nu1; our model takes alpha = 1 as the unit (r is N nu0 / alpha, rho is alpha nu1).
    nnu0, alpha, gamma, nu1 = 1e-2, 1.0, 0.1, 1e-6
    assert abs(-float(two.cumulative_hazard(100.0, nnu0 / alpha, gamma - nu1, alpha * nu1)) / -0.01164061 - 1) < 1e-6
    assert abs(float(two.hazard(100.0, nnu0 / alpha, gamma - nu1, alpha * nu1)) / 0.0006881582 - 1) < 1e-6


def test_periods_on_each_site_agree_with_a_direct_integration_of_the_backward_equation():
    # x(s) = P(no malignant cell by T from one initiated cell at s) - 1 ; dx/ds = -(x^2 + g x - rho) ; ln S = integral of r x
    def direct(T, r, g, rho, n=40000):
        h, x, total, s = T / n, 0.0, 0.0, T
        for _ in range(n):
            m = s - h / 2
            f = lambda y: -(y * y + g(m) * y - rho(m))
            k1 = f(x); k2 = f(x - h / 2 * k1); k3 = f(x - h / 2 * k2); k4 = f(x - h * k3)
            new = x - h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            total += r(m) * h * (x + new) / 2
            x, s = new, s - h
        return -total

    step = lambda base, lo, hi, mult: (lambda s: base * mult if lo < s <= hi else base)
    flat = lambda v: (lambda s: v)
    for site, mult in (("r", 10.0), ("g", 3.0), ("rho", 10.0)):
        per = [Period(60, 70, site, np.log(mult))]
        exact = float(two.cumulative_hazard(100.0, 1e-2, 0.1, 1e-6, per))
        ref = direct(100.0, step(1e-2, 60, 70, mult) if site == "r" else flat(1e-2), step(0.1, 60, 70, mult) if site == "g" else flat(0.1),
                     step(1e-6, 60, 70, mult) if site == "rho" else flat(1e-6))
        assert abs(exact / ref - 1) < 1e-6
        assert abs(exact / float(two.cumulative_hazard(100.0, 1e-2, 0.1, 1e-6)) - 1) > 0.01          # the period does change the answer
