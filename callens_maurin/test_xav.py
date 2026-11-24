"""Checks of S with R's factor as a fixed offset (1.3.0). From the repository root: python3 -m pytest -q callens_maurin

Every world below is invented. The three claims: S with the offset recovers a planted R effect; S with E = 1 is the
current S to the last bit; D asks for nothing when the world is exactly M x R (or exactly S x R)."""
import numpy as np
import pytest

from callens_maurin import kal, res, xav

GAMMA = 1.097                                                      # the registered generic margin, written out


def _world(n=200000, seed=3, hidden_x=1.3):
    """Rate = exp(a0 + 0.07 (age - 60)) x hidden_x^x x R's factor; the deficit is commoner when x = 1 (so that ignoring R
    biases the coefficient of x). Counts are Poisson over 5 years at risk."""
    rng = np.random.default_rng(seed)
    age = rng.uniform(40, 75, n)
    x = (rng.random(n) < 0.4).astype(float)
    deficit = rng.random(n) < np.where(x == 1, 0.5, 0.15)
    E = np.where(deficit, 0.4, 1.0)
    years = np.full(n, 5.0)
    f = res.modifier(E, GAMMA)
    rate = 0.004 * np.exp(0.07 * (age - 60)) * hidden_x ** x * f
    events = rng.poisson(rate * years).astype(float)
    X = np.column_stack([np.ones(n), (age - 60) / 10, x])
    return dict(age=age, x=x, E=E, deficit=deficit.astype(float), years=years, f=f, events=events, X=X, n=n)


def test_S_with_R_offset_recovers_a_planted_R_effect_and_without_it_is_biased():
    w = _world()
    b, _ = xav.fit_statistical(w["X"], w["events"], w["years"], r_factor=w["f"])
    assert abs(b[2] - np.log(1.3)) < 0.05                          # the factor M x R does not know: found
    assert abs(b[1] - 0.7) < 0.05                                  # the age slope, per ten years
    assert abs(b[0] - np.log(0.004)) < 0.08                        # the level
    b0, _ = xav.fit_statistical(w["X"], w["events"], w["years"])
    assert b0[2] - np.log(1.3) > 0.08                              # without the offset, x takes the deficit's effect
    # with the deficit as a free column, S with the offset asks R for nothing (as D does), up to noise
    Xd = np.column_stack([w["X"], w["deficit"]])
    bd, _ = xav.fit_statistical(Xd, w["events"], w["years"], r_factor=w["f"])
    assert abs(bd[3]) < 0.06
    bf, _ = xav.fit_statistical(Xd, w["events"], w["years"])       # no offset: the free column has to find R itself
    assert abs(np.exp(bf[3]) - (1 + GAMMA * 0.6)) < 0.12


def test_E_equal_to_one_changes_nothing_bit_for_bit():
    w = _world(n=60000, seed=8)
    ref_b, ref_ll = xav.fit_statistical(w["X"], w["events"], w["years"])
    for factor in (None, res.modifier(np.ones(w["n"]), GAMMA), res.modifier(1.0, GAMMA), np.ones(w["n"])):
        b, ll = xav.fit_statistical(w["X"], w["events"], w["years"], r_factor=factor)
        assert np.array_equal(b, ref_b) and ll == ref_ll           # identical, not close
    for ridge in (0.0, 0.5):
        a = xav.fit_statistical(w["X"], w["events"], w["years"], ridge=ridge)
        c = xav.fit_statistical(w["X"], w["events"], w["years"], ridge=ridge, r_factor=np.ones(w["n"]))
        assert np.array_equal(a[0], c[0]) and a[1] == c[1]
    assert xav.exposure(w["years"]) is w["years"]                  # no factor: the very same array
    p0 = xav.predict(w["X"], ref_b, w["years"])
    p1 = xav.predict(w["X"], ref_b, xav.exposure(w["years"], np.ones(w["n"])))
    assert np.array_equal(p0, p1)
    # and the E26 form of the call (positional ridge, no factor) is unchanged
    assert np.array_equal(xav.fit_statistical(w["X"], w["events"], w["years"], 0.0)[0], ref_b)


def test_D_asks_for_nothing_when_the_world_is_exactly_M_x_R():
    rng = np.random.default_rng(41)
    ref = kal.reference()
    n = 120000
    age = rng.uniform(40, 75, n)
    deficit = rng.random(n) < 0.3
    E = np.where(deficit, 0.4, 1.0)
    m = kal.expected(age, age + 10, ref.r, ref.g, ref.rho, lag=ref.lag)
    events = rng.poisson(res.offset(m, E, GAMMA)).astype(float)    # exactly M x R
    X = np.column_stack([np.ones(n), deficit.astype(float), (age - 60) / 10])
    c, _ = xav.fit_dual(X, events, res.offset(m, E, GAMMA))
    assert np.all(np.abs(c) < 0.07)                                # nothing to alter: level, deficit, age
    lr, df = xav.likelihood_ratio(X, events, res.offset(m, E, GAMMA))
    assert df == 2 and lr < 13.8                                   # chi-square, 2 degrees of freedom, 1 in 1000
    cM, _ = xav.fit_dual(X, events, m)                             # without R, D has to ask for the deficit
    assert abs(np.exp(cM[1]) - (1 + GAMMA * 0.6)) < 0.1


def test_D_on_the_S_x_R_offset_asks_for_nothing_when_the_world_is_exactly_S_x_R():
    w = _world(n=80000, seed=5)
    b, _ = xav.fit_statistical(w["X"], w["events"], w["years"], r_factor=w["f"])
    s_pred = xav.predict(w["X"], b, xav.exposure(w["years"], w["f"]))     # what S x R expects, per person
    c, _ = xav.fit_dual(w["X"], w["events"], s_pred)               # D started from S x R, on the columns S used
    assert np.all(np.abs(c) < 1e-6)                                # the Poisson score equations of S: exactly nothing
    lr, df = xav.likelihood_ratio(w["X"], w["events"], s_pred)
    assert lr < 1e-6 and df == 2
    bn, _ = xav.fit_dual(np.column_stack([w["X"], w["deficit"]]), w["events"], s_pred)
    assert abs(bn[3]) < 0.06                                       # a column S did not use: nothing either, noise aside


def test_S_and_D_start_from_the_same_immune_information():
    """The only difference between the two offsets is M's expectation per year at risk: R's factor cancels."""
    rng = np.random.default_rng(2)
    ref = kal.reference()
    n = 5000
    age = rng.uniform(40, 75, n)
    E = rng.uniform(0.2, 1.2, n)
    years = rng.uniform(1, 10, n)
    m = kal.expected(age, age + years, ref.r, ref.g, ref.rho, lag=ref.lag)
    d_off = res.offset(m, E)
    s_off = xav.exposure(years, res.modifier(E))
    assert np.allclose(d_off / s_off, m / years, rtol=1e-12)
    assert np.allclose(res.offset(years, E), s_off, rtol=1e-15)    # res.offset(time, E) is the same product
    # S still holds no cell mechanism: the offset depends on E and Gamma only, not on r, g, rho or the exposures
    assert np.array_equal(s_off, xav.exposure(years, res.modifier(E)))


def test_the_offset_is_refused_when_it_cannot_be_one():
    t = np.full(10, 5.0)
    X = np.ones((10, 1))
    y = np.ones(10)
    for bad in (np.r_[np.zeros(1), np.ones(9)], np.r_[np.nan, np.ones(9)], -np.ones(10), np.ones(7)):
        with pytest.raises(ValueError):
            xav.fit_statistical(X, y, t, r_factor=bad)
    with pytest.raises(ValueError):                                # E far above 1 floors R's factor at 0
        xav.exposure(t, res.modifier(np.full(10, 3.0), GAMMA))
    assert np.allclose(xav.exposure(t, 2.0), 10.0)                 # a scalar factor is fine


def test_a_factor_that_would_broadcast_to_a_matrix_is_refused():
    t = np.full(10, 5.0)
    with pytest.raises(ValueError):                                # (n, 1) against (n,) would silently make (n, n)
        xav.exposure(t, np.ones((10, 1)))
    with pytest.raises(ValueError):
        xav.fit_statistical(np.ones((10, 1)), np.ones(10), t, r_factor=np.ones((10, 1)))
    with pytest.raises(ValueError):
        xav.exposure(t, np.full(10, np.inf))
    assert xav.exposure(t, np.ones(10)).shape == (10,)


def test_the_factor_is_the_same_as_multiplying_the_time_and_a_constant_only_moves_the_level():
    w = _world(n=40000, seed=6)
    a = xav.fit_statistical(w["X"], w["events"], w["years"], r_factor=w["f"])
    b = xav.fit_statistical(w["X"], w["events"], w["years"] * w["f"])
    assert np.array_equal(a[0], b[0]) and a[1] == b[1]            # offset = log(time x factor), exactly
    c = xav.fit_statistical(w["X"], w["events"], w["years"], r_factor=np.full(w["n"], 2.0))
    r = xav.fit_statistical(w["X"], w["events"], w["years"])
    assert np.allclose(c[0][1:], r[0][1:], atol=1e-6) and abs((r[0][0] - c[0][0]) - np.log(2.0)) < 1e-6
    g = xav.fit_statistical(w["X"], w["events"], w["years"], r_factor=1 / w["f"])   # wrong direction: must differ
    assert g[0][2] > a[0][2] + 0.1


def test_ridge_still_acts_with_a_factor_and_the_new_name_is_public():
    w = _world(n=20000, seed=9)
    r0 = xav.fit_statistical(w["X"], w["events"], w["years"], 0.0, r_factor=w["f"])
    r5 = xav.fit_statistical(w["X"], w["events"], w["years"], 50.0, r_factor=w["f"])
    m5 = xav.fit_statistical(w["X"], w["events"], w["years"] * w["f"], 50.0)
    assert np.array_equal(r5[0], m5[0]) and not np.array_equal(r5[0], r0[0])     # the penalty is passed through
    assert "exposure" in xav.__all__ and "fit_statistical" in xav.__all__
