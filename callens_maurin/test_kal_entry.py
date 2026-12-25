"""Checks of the entry effect and the frailty term in kal (1.3.0). The printed numbers are those of the E21 log
(results/zero_fix/cell_level_model_log.txt, 'MODEL OUTPUT' and 'THE CELL MODEL KEPT') and of the E15 log for g(tau)
(results/zero_fix/entry_effect_model_log.txt). The log prints g to 3 decimals, so the numbers that depend on g are checked
(a) with the printed g inside a tolerance that the rounding explains, and (b) by asking whether SOME g inside the rounding
interval gives all of them at once. No number is fitted here."""
import numpy as np
import pytest

from callens_maurin import kal

REF = kal.reference()
_trapz = getattr(np, "trapezoid", None) or np.trapz
G_LO, G_HI = 0.0875, 0.0885                                    # what '0.088' can stand for
E2 = REF.smoking_log_effect                                    # 0.219, printed as 'e = +0.219' (x 1.25)


def _outputs(g, r=REF.r, rho=REF.rho):
    def h(a, per=()):
        return float(kal.hazard(np.array([a]), r, g, rho, per, REF.lag)[0])
    def smoke(stop):
        return [kal.Period(18, stop, "g", E2)]
    return np.array([float(kal.doubling_time(g)), float(kal.doubling_time(g * np.exp(E2))),
                     h(60, smoke(np.inf)) / h(60), h(60, smoke(50)) / h(60), h(60, smoke(40)) / h(60),
                     h(65) / h(55), h(85) / h(75)])


PRINTED = np.array([7.8, 6.3, 2.05, 1.84, 1.51, 2.29, 1.86])   # E21 log, MODEL OUTPUT
HALF = np.array([0.05, 0.05, 0.005, 0.005, 0.005, 0.005, 0.005])


def test_registry_holds_the_printed_numbers_of_the_fit():
    assert (REF.r, REF.g, REF.rho, REF.lag) == (0.164, 0.088, 4.38e-6, 5.0)
    assert (REF.sex_ratio, REF.dose_effect, REF.inflammation_effect, REF.entry_b, REF.entry_s, REF.smoking_log_effect) == \
        (1.67, 0.396, 0.291, 0.79, 2.2, 0.219)
    assert REF.has_entry() and REF.has_frailty()
    other = kal.reference("prostate_diagnosis_us_men")
    assert not other.has_entry() and not other.has_frailty() and other.smoking_log_effect is None


def test_model_output_of_E21_is_reproduced_within_the_logs_rounding_at_the_printed_g():
    # printed g = 0.088 is itself rounded (0.0875 to 0.0885): that moves the doubling times by up to 0.1 year and the ratios by up to 0.01
    assert np.all(np.abs(_outputs(REF.g) - PRINTED) <= HALF + np.array([0.1, 0.1, 0.01, 0.01, 0.01, 0.01, 0.01]))


def test_model_output_of_E21_is_reproduced_by_one_g_inside_the_rounding_of_0_088():
    ok = [g for g in np.linspace(G_LO, G_HI, 401) if np.all(np.abs(_outputs(g) - PRINTED) <= HALF)]
    assert len(ok) > 20 and G_LO <= min(ok) and max(ok) <= G_HI


def test_model_output_disagrees_when_g_is_outside_the_rounding():
    # negative control of the comparison itself: g 10 % off cannot give the printed numbers
    for g in (0.080, 0.097):
        assert not np.all(np.abs(_outputs(g) - PRINTED) <= HALF)


def test_entry_effect_reproduces_the_printed_g_of_tau_of_E15():
    # E21 log of E15: b = 0.78, s = 2.6 -> 'g at 1, 2, 5, 10 years: 0.47 ; 0.64 ; 0.89 ; 0.98'
    got = kal.entry_factor(np.array([1.0, 2.0, 5.0, 10.0]), 0.78, 2.6)
    assert np.all(np.abs(got - np.array([0.47, 0.64, 0.89, 0.98])) <= 0.005)
    # negative control: s = 6 years does not give the printed numbers
    assert not np.all(np.abs(kal.entry_factor(np.array([1.0, 2.0, 5.0, 10.0]), 0.78, 6.0) - np.array([0.47, 0.64, 0.89, 0.98])) <= 0.005)
    assert abs(float(kal.entry_factor(0.0, REF.entry_b, REF.entry_s)) - (1 - REF.entry_b)) < 1e-15


def test_entry_integral_matches_a_direct_integration():
    a0, a1 = np.array([45.0, 62.0, 70.0]), np.array([45.5, 70.0, 88.0])
    for periods in ((), [kal.Period(18, 40, "g", E2)]):
        got = kal.expected(a0, a1, REF.r, REF.g, REF.rho, periods, REF.lag, entry=(0.79, 2.2))
        for i in range(3):
            a = np.linspace(a0[i], a1[i], 20001)
            h = kal.hazard(a, REF.r, REF.g, REF.rho, periods, REF.lag) * kal.entry_factor(a - a0[i], 0.79, 2.2)
            assert abs(got[i] / _trapz(h, a) - 1) < 1e-4


def test_entry_effect_lowers_the_early_expected_and_vanishes_with_b_zero_or_long_follow_up():
    plain = kal.expected(60.0, 61.0, REF.r, REF.g, REF.rho, lag=REF.lag)
    assert kal.expected(60.0, 61.0, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2)) < 0.8 * plain
    assert np.isclose(kal.expected(60.0, 70.0, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.0, 2.2)), kal.expected(60.0, 70.0, REF.r, REF.g, REF.rho, lag=REF.lag), rtol=1e-12)
    long_ = kal.expected(40.0, 90.0, REF.r, REF.g, REF.rho, lag=REF.lag)
    assert 0.97 < kal.expected(40.0, 90.0, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2)) / long_ < 1.0
    for bad in ((1.2, 2.0), (-0.1, 2.0), (0.5, 0.0)):
        with pytest.raises(ValueError):
            kal.expected(60.0, 70.0, REF.r, REF.g, REF.rho, entry=bad)


def test_frailty_multiplies_the_rate_of_the_person():
    f = kal.frailty_log(1.67, 1, 0.396, 0.5, 0.291, -1.0)
    assert abs(f - (np.log(1.67) + 0.396 * 0.5 - 0.291)) < 1e-15
    e0 = kal.reference_expected(60.0, 70.0, entry=False, frailty=False)
    em = kal.reference_expected(60.0, 70.0, male=1, dose=0.5, infl=-1.0, entry=False)
    assert abs(em / e0 - np.exp(f)) < 1e-12
    assert abs(kal.reference_expected(60.0, 70.0, male=1, entry=False) / e0 - 1.67) < 1e-12


def test_reference_expected_refuses_what_is_not_registered():
    with pytest.raises(ValueError):
        kal.reference_expected(60.0, 70.0, "prostate_diagnosis_us_men")
    with pytest.raises(ValueError):
        kal.reference_expected(60.0, 70.0, smoked_from=18.0, name="blood_clones_sardinia", entry=False, frailty=False)


# ---- negative controls: switched off, the old results are unchanged bit for bit --------------------------------

def test_switched_off_the_engine_results_are_those_of_1_2_0_bit_for_bit():
    a = np.array([30.0, 45.0, 55.0, 60.0, 65.0, 70.0, 85.0])
    per = [kal.Period(18, 50, "g", np.log(1.25))]
    for periods in ((), per):
        old = kal.cumulative_hazard(a + 5, REF.r, REF.g, REF.rho, periods, REF.lag) - kal.cumulative_hazard(a, REF.r, REF.g, REF.rho, periods, REF.lag)
        assert np.array_equal(kal.expected(a, a + 5, REF.r, REF.g, REF.rho, periods, REF.lag), old)
        assert np.array_equal(kal.expected(a, a + 5, REF.r, REF.g, REF.rho, periods, REF.lag, entry=None, frailty=None), old)
        assert np.array_equal(kal.risk(a, a + 5, REF.r, REF.g, REF.rho, periods, REF.lag), 1.0 - np.exp(-old))
    bare = kal.reference_expected(a, a + 10, entry=False, frailty=False)
    assert np.array_equal(bare, kal.expected(a, a + 10, REF.r, REF.g, REF.rho, lag=REF.lag))
    smoked = kal.reference_expected(a, a + 10, smoked_from=18.0, smoked_to=50.0, entry=False, frailty=False)
    assert np.array_equal(smoked, kal.expected(a, a + 10, REF.r, REF.g, REF.rho, [kal.Period(18.0, 50.0, "g", REF.smoking_log_effect)], REF.lag))


def test_switched_on_the_result_does_change_so_the_control_above_is_not_empty():
    a = np.array([60.0])
    assert not np.array_equal(kal.reference_expected(a, a + 5, frailty=False), kal.reference_expected(a, a + 5, entry=False, frailty=False))
    assert not np.array_equal(kal.reference_expected(a, a + 5, entry=False, male=1), kal.reference_expected(a, a + 5, entry=False, frailty=False))


def test_the_other_parameter_sets_are_unchanged():
    t = kal.reference("prostate_diagnosis_us_men")
    assert (t.r, t.g, t.rho, t.lag) == (0.0101, 0.221, 8.63e-08, 5.0)
    assert kal.reference("blood_clones_sardinia").g == 0.069


# ---- added in review: what the first version of this file left unchecked ---------------------------------------

def test_risk_carries_entry_and_frailty_and_is_one_minus_exp_of_expected():
    a0, a1 = np.array([55.0, 62.0]), np.array([58.0, 75.0])
    for kw in ({"entry": (0.79, 2.2)}, {"frailty": 0.3}, {"entry": (0.79, 2.2), "frailty": np.array([0.3, -0.2])}):
        e = kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag, **kw)
        assert np.array_equal(kal.risk(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag, **kw), 1.0 - np.exp(-e))
        assert not np.allclose(e, kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag))
    # positional order of the 1.2.0 signature is kept: (periods, lag) then the two new options
    per = [kal.Period(18, 40, "g", E2)]
    assert np.array_equal(kal.expected(55.0, 60.0, REF.r, REF.g, REF.rho, per, REF.lag, (0.79, 2.2), 0.1),
                          kal.expected(55.0, 60.0, REF.r, REF.g, REF.rho, periods=per, lag=REF.lag, entry=(0.79, 2.2), frailty=0.1))


def test_frailty_and_entry_are_neutral_at_their_neutral_values_and_commute():
    a0, a1 = np.array([50.0, 66.0]), np.array([52.0, 80.0])
    plain = kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag)
    assert np.array_equal(kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag, frailty=0.0), plain)        # E = 1 (log 0) is neutral
    assert np.array_equal(kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.0, 2.2)), plain)   # b = 0 is neutral, exactly
    en = kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2))
    assert np.allclose(kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2), frailty=0.4), en * np.exp(0.4), rtol=1e-13)
    assert kal.frailty_log() == 0.0 and kal.frailty_log(1.67, 0, 0.396, 0.0, 0.291, 0.0) == 0.0               # a woman at dose 0, score 0


def test_entry_edge_cases_zero_follow_up_scalars_and_arrays():
    assert kal.expected(60.0, 60.0, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2)) == 0.0
    s = kal.expected(60.0, 63.0, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2))
    v = kal.expected(np.array([60.0, 60.0]), np.array([63.0, 63.0]), REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2))
    assert np.ndim(s) == 0 and v.shape == (2,) and np.all(v == s)
    # follow-up of 0.5 year (inside the first Gauss piece), 3 years (second piece), 12 years (third piece) are all below the bare value
    for stop in (60.5, 63.0, 72.0):
        assert 0 < kal.expected(60.0, stop, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2)) < kal.expected(60.0, stop, REF.r, REF.g, REF.rho, lag=REF.lag)


def test_entry_integral_is_accurate_to_1e_6_in_each_piece():
    for a0, a1 in ((60.0, 60.7), (60.0, 63.5), (60.0, 80.0)):
        a = np.linspace(a0, a1, 200001)
        h = kal.hazard(a, REF.r, REF.g, REF.rho, (), REF.lag) * kal.entry_factor(a - a0, 0.79, 2.2)
        assert abs(kal.expected(a0, a1, REF.r, REF.g, REF.rho, lag=REF.lag, entry=(0.79, 2.2)) / _trapz(h, a) - 1) < 1e-6


def test_reference_hazard_is_the_derivative_of_the_expected_without_entry():
    for kw in ({}, {"male": 1, "dose": 0.4, "infl": -0.5}, {"smoked_from": 18.0, "smoked_to": 50.0}, {"smoked_from": 18.0}):
        for age in (45.0, 62.0, 80.0):
            d = 1e-3
            num = kal.reference_expected(age - d, age + d, entry=False, **kw) / (2 * d)
            assert abs(float(kal.reference_hazard(age, **kw)) / num - 1) < 1e-5
    h0, h1 = kal.reference_hazard(62.0, frailty=False), kal.reference_hazard(62.0, male=1, dose=0.5, infl=-1.0)
    assert abs(h1 / h0 - np.exp(kal.frailty_log(1.67, 1, 0.396, 0.5, 0.291, -1.0))) < 1e-12
    assert abs(kal.reference_hazard(62.0, male=1, frailty=False) / h0 - 1) < 1e-15          # no frailty: sex is not applied either
    with pytest.raises(ValueError):
        kal.reference_hazard(60.0, "prostate_diagnosis_us_men")


def test_smoking_period_open_ended_means_still_smoking_and_raises_the_rate():
    still = kal.reference_expected(60.0, 70.0, smoked_from=18.0, entry=False, frailty=False)
    far = kal.reference_expected(60.0, 70.0, smoked_from=18.0, smoked_to=500.0, entry=False, frailty=False)
    never = kal.reference_expected(60.0, 70.0, entry=False, frailty=False)
    stopped = kal.reference_expected(60.0, 70.0, smoked_from=18.0, smoked_to=40.0, entry=False, frailty=False)
    assert np.isclose(still, far, rtol=1e-12) and still > stopped > never                     # direction: smoking raises g, so the rate
    assert abs(still / never - 1) > 0.5                                                      # and not by a trivial amount (E21: about x2 at 60)


def test_registry_optional_fields_are_all_or_nothing_where_it_matters():
    T = kal._tissues.Tissue
    part = T(name="p", label="p", evidence="fitted", source="a log", r=0.1, g=0.1, rho=1e-6, sex_ratio=1.5)
    assert not part.has_frailty() and not part.has_entry()
    assert not T(name="q", label="q", evidence="fitted", source="a log", entry_b=0.5).has_entry()
    assert not T(name="q", label="q", evidence="fitted", source="a log", entry_s=2.0).has_entry()
    assert T(name="q", label="q", evidence="fitted", source="a log", entry_b=0.5, entry_s=2.0).has_entry()
    assert T(name="q", label="q", evidence="fitted", source="a log", sex_ratio=1.5, dose_effect=0.1, inflammation_effect=0.1).has_frailty()
    assert not T(name="q", label="q", evidence="fitted", source="a log", sex_ratio=1.5, dose_effect=0.1).has_frailty()


def test_version_is_the_same_everywhere():
    import pathlib, re
    import callens_maurin
    root = pathlib.Path(callens_maurin.__file__).resolve().parent.parent
    m = re.search(r'^version = "([^"]+)"', (root / "pyproject.toml").read_text(), re.M)
    assert m and m.group(1) == callens_maurin.__version__ == "1.3.1"
    assert "1.3.0" in (root / "callens_maurin" / "README.md").read_text()
