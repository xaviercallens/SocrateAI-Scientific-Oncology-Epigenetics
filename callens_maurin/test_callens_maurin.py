"""Checks of the package. From the repository root: python3 -m pytest -q callens_maurin   (numpy, pytest)"""
import numpy as np

import callens_maurin as cm
from callens_maurin import kal, lia, res, xav


def test_the_three_parts_are_there_and_documented():
    assert [m.__name__.split(".")[-1] for m in (kal, lia, res, xav)] == ["kal", "lia", "res", "xav"]
    assert all(m.__doc__ for m in (cm, kal, lia, res, xav))


def test_kal_expected_and_risk_agree_with_the_engine():
    ref = kal.reference()
    e = kal.expected(60.0, 70.0, ref.r, ref.g, ref.rho, lag=ref.lag)
    assert 0 < e < 0.1 and abs(kal.risk(60.0, 70.0, ref.r, ref.g, ref.rho, lag=ref.lag) - (1 - np.exp(-e))) < 1e-12
    assert abs(float(kal.doubling_time(ref.g)) - np.log(2) / ref.g) < 1e-12


def test_lia_goes_the_right_way_and_never_overshoots():
    for O, E in ((10, 5), (1000, 500), (5, 10), (500, 1000)):
        f = lia.factor(O, E)
        assert min(1, O / E) < f < max(1, O / E)
    assert lia.factor(0, 5) == 1.0 and lia.factor(7, 7) == 1.0
    assert lia.weight(10) < lia.weight(1000) < 1
    without, with_, levels = lia.follow([440, 460, 480], [400, 400, 400])
    assert levels[0] == 1.0 and abs(with_[-1] - 1) < abs(without[-1] - 1)


def test_the_dual_layer_finds_a_planted_factor_and_nothing_else():
    out = cm.demo(n=60000, hidden=1.5, show=False)
    assert abs(out["alteration_hidden_factor"] - 1.5) < 0.2
    assert abs(out["alteration_smoker"] - 1.0) < 0.2
    assert out["likelihood_ratio"] > 5.99
    assert out["OE_M"][0] > 1.05 and abs(out["OE_D"][0] - 1) < 0.1 and abs(out["OE_S"][0] - 1) < 0.1


def test_the_dual_layer_asks_nothing_when_M_is_right():
    out = cm.demo(n=60000, hidden=1.0, show=False)
    assert out["likelihood_ratio"] < 13.8                        # chi-square, 2 degrees of freedom, 1 in 1000
    assert abs(out["OE_M"][0] - 1) < 0.1


def test_the_demo_is_reproducible():
    a, b = cm.demo(n=20000, show=False), cm.demo(n=20000, show=False)
    assert a == b
