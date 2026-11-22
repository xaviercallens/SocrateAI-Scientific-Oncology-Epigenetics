"""Checks of the dual-model tools. Run from this folder: python3 -m pytest -q   (needs numpy, pytest)"""
import numpy as np
import pytest

import dual


def test_spline_is_linear_beyond_the_outer_knots_and_has_the_right_size():
    k = [45, 60, 70, 80]
    B = dual.rcs(np.array([20.0, 30.0, 40.0, 90.0, 100.0, 110.0]), k)
    assert B.shape == (6, 3)
    assert np.allclose(B[:3, 1:], 0.0)                                   # below the first knot the extra terms are zero
    assert np.allclose(np.diff(B[3:, 1:], n=2, axis=0), 0.0, atol=1e-9)  # above the last knot they are straight lines
    with pytest.raises(ValueError):
        dual.rcs(np.array([1.0]), [1, 2])


def test_poisson_fit_recovers_planted_coefficients_with_and_without_offset():
    rng = np.random.default_rng(1)
    n = 200000
    X = np.column_stack([np.ones(n), rng.normal(0, 1, n), (rng.random(n) < 0.3).astype(float)])
    off = np.log(rng.uniform(0.2, 1.0, n))
    beta = np.array([-2.0, 0.4, -0.5])
    y = rng.poisson(np.exp(X @ beta + off))
    b, ll = dual.poisson_fit(X, y, off)
    assert np.allclose(b, beta, atol=0.03)
    assert ll >= dual.poisson_loglik(y, dual.poisson_mean(X, beta, off)) - 1e-6     # the fit is at least as likely as the truth
    b0, _ = dual.poisson_fit(X[:, :1], y, off)
    assert abs(np.exp(b0[0]) - y.sum() / np.exp(off).sum()) < 1e-8                  # intercept alone: observed over expected
    br, _ = dual.poisson_fit(X, y, off, ridge=1e6)
    assert abs(br[1]) < 0.01 and abs(br[2]) < 0.01                                  # a heavy penalty leaves only the level


def test_intervals_add_up():
    follow = np.array([0.5, 2.0, 3.7, 1.0])
    event = np.array([1.0, 0.0, 1.0, 1.0])
    p, a, b, e = dual.intervals(follow, event)
    assert np.allclose(np.bincount(p, b - a), follow) and np.allclose(np.bincount(p, e), event)
    assert e[(p == 2)].tolist() == [0.0, 0.0, 0.0, 1.0] and e[p == 3].tolist() == [1.0]
    assert (b - a).min() > 0


def test_self_adjustment_is_shrunk_and_safe():
    assert dual.shrunk_factor(0, 10) == 1.0 and dual.shrunk_factor(5, 0) == 1.0
    assert np.isclose(dual.shrunk_factor(50, 100), np.exp(np.log(0.5) * 0.5))
    assert abs(dual.shrunk_factor(5000, 10000) - 0.5) < 0.01                         # many deaths: almost the full correction
    assert abs(dual.shrunk_factor(2, 4) - 1.0) < 0.03                                # few deaths: almost none
    r, lo, hi = dual.observed_expected(100, 110)
    assert lo < r < hi and np.isclose(r, 100 / 110)


def test_age_at_threshold():
    ages = np.array([40.0, 50.0, 60.0, 70.0])
    risk = np.array([0.01, 0.02, 0.04, 0.08])
    assert np.isclose(dual.age_at_threshold(ages, risk, 0.03), 55.0)
    assert dual.age_at_threshold(ages, risk, 0.005) == 40.0
    assert np.isnan(dual.age_at_threshold(ages, risk, 0.5))
