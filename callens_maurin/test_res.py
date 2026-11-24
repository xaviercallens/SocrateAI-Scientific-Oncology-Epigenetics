"""Checks of the network model R (res). From the repository root: python3 -m pytest -q callens_maurin"""
import pathlib

import numpy as np
import pytest

from callens_maurin import kal, res, xav

ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_R_changes_nothing_for_the_immunocompetent_reference():
    ref = kal.reference()
    ages = np.linspace(40, 80, 9)
    assert np.allclose(res.hazard(ages, ref.r, ref.g, ref.rho, E=1.0, lag=ref.lag),
                       kal.hazard(ages, ref.r, ref.g, ref.rho, lag=ref.lag))
    assert np.allclose(res.offset([0.1, 0.2], E=1.0), [0.1, 0.2])


def test_sensitivity_and_sir_are_inverse_and_match_the_proposal():
    assert abs(float(res.sensitivity(2.10)) - 0.524) < 1e-3          # docs/MODELE-RESEAU.md: s about 0.52
    for S in (1.2, 2.1, 7.54):
        for Ed in (0.0, 0.3, 0.5):
            assert abs(float(res.sir(res.sensitivity(S, Ed), Ed)) - S) < 1e-12
            assert abs(float(res.site_modifier(Ed, res.sensitivity(S, Ed))) - S) < 1e-12


def test_the_margin_form_is_the_exact_site_form_for_one_organ():
    S = 1.97
    E = np.linspace(0, 1, 11)
    assert np.allclose(res.modifier(E, res.gamma([S])), res.site_modifier(E, res.sensitivity(S)))


def test_the_registered_generic_margin_is_the_all_cancer_transplant_SIR():
    c = res.get("pop_gamma_generic_transplant")
    assert c.low <= res.gamma([2.10]) <= c.high


def test_lowering_E_raises_the_hazard_and_more_so_with_a_larger_margin():
    m = res.modifier([1.0, 0.8, 0.5, 0.0], 1.0)
    assert np.all(np.diff(m) > 0) and m[-1] == 2.0
    assert res.modifier(0.5, 1.097) > res.modifier(0.5, 0.536)


def test_only_kept_or_surviving_components_are_used():
    for n in res.names():
        c = res.get(n)
        if c.usable:
            assert res.use(n) is c
        else:
            with pytest.raises(ValueError):
                res.use(n)
            assert res.use(n, explicit=True) is c
    with pytest.raises(ValueError):
        res.modifier(0.5, "link_lymphocytes_linear")


def test_every_component_points_to_a_log_and_a_claim_of_the_ledger():
    claims = (ROOT / "program" / "CLAIMS.psv").read_text(encoding="utf-8")
    for n in res.names():
        c = res.get(n)
        for cid in c.claim.replace(" ", "").split(","):
            assert ("\n" + cid + "|") in claims, (n, cid)
        first = c.source.split()[0].rstrip(";")
        if first.startswith("results/") and first.endswith(".txt"):
            assert (ROOT / first).exists(), (n, first)


def test_each_stage_has_its_registered_standing():
    assert res.names(stage="tissue", status="untested") == []          # E50 tested the only tissue entry
    assert res.names(stage="tissue", status="refuted") == ["tissue_ring_score_T_cells"]
    assert "pop_one_lambda_per_site" in res.names(status="refuted")
    assert res.order() == ["desert", "excluded", "inflamed"]
    assert abs(res.response_shares()["inflamed"] - 19 / 62) < 1e-12


def test_expected_with_E_as_a_function_agrees_with_a_constant():
    ref = kal.reference()
    a = res.expected(60.0, 70.0, ref.r, ref.g, ref.rho, E=0.7, lag=ref.lag)
    b = res.expected(60.0, 70.0, ref.r, ref.g, ref.rho, E=lambda age: np.full_like(age, 0.7), lag=ref.lag)
    assert abs(float(a) / float(b) - 1) < 1e-3


def test_the_chain_M_R_D_absorbs_an_immune_deficit_that_M_alone_misses():
    rng = np.random.default_rng(38)
    ref = kal.reference()
    n = 60000
    age = rng.uniform(40, 75, n)
    deficit = rng.random(n) < 0.3
    E = np.where(deficit, 0.4, 1.0)                                  # an invented deficit in three people in ten
    m = kal.expected(age, age + 10, ref.r, ref.g, ref.rho, lag=ref.lag)
    truth = res.offset(m, E, 1.097)
    events = (rng.random(n) < 1 - np.exp(-truth)).astype(float)
    X = np.column_stack([np.ones(n), deficit.astype(float)])
    bM, _ = xav.fit_dual(X, events, m)                                  # D on M alone: asks for the deficit
    bR, _ = xav.fit_dual(X, events, res.offset(m, E, 1.097))            # D on M x R: asks for nothing
    assert abs(np.exp(bM[1]) - (1 + 1.097 * 0.6)) < 0.2
    assert abs(np.exp(bR[1]) - 1.0) < 0.12


def test_the_margin_interval_is_carried_to_the_predictions():
    lo, mid, hi = res.interval("pop_gamma_generic_transplant")
    assert lo < mid < hi
    a, b, c = res.modifier_band([1.0, 0.5, 0.0])
    assert np.allclose(b, res.modifier([1.0, 0.5, 0.0]))
    assert np.allclose([a[0], b[0], c[0]], 1.0)                      # no deficit: no band
    assert np.all(a[1:] < b[1:]) and np.all(b[1:] < c[1:])           # a lower E widens the band
    ref = kal.reference()
    elo, emid, ehi = res.expected_band(40, 70, ref.r, ref.g, ref.rho, E=0.5, lag=ref.lag)
    assert elo < emid < ehi
    assert abs(emid / kal.expected(40, 70, ref.r, ref.g, ref.rho, lag=ref.lag) - float(res.modifier(0.5))) < 1e-12


def test_a_larger_assumed_deficit_doubles_the_margin_it_infers():
    for S in (1.5, 2.10, 7.54):
        assert abs(res.gamma([S], E_d=0.5) - 2 * res.gamma([S], E_d=0.0)) < 1e-12   # Gamma = sum w (SIR - 1)/(1 - E_d)
    s0, s5 = float(res.sensitivity(2.10, 0.0)), float(res.sensitivity(2.10, 0.5))
    assert s0 < s5 < 1                                                  # the same SIR with a milder deficit needs a more sensitive organ
    assert abs(float(res.sir(s5, 0.5)) - 2.10) < 1e-12


def test_registered_sites_give_the_sensitivity_that_returns_their_sir():
    assert res.get("sites_virus_unrelated_sir").status == "untested"
    with pytest.raises(ValueError):
        res.use("sites_virus_unrelated_sir")                            # untested: refused unless explicit
    sirs = res.site_sirs("sites_virus_unrelated_sir")
    assert len(sirs) == 26 and sirs["lung"] == (1.83, 1.97) and len(res.site_sirs("sites_virus_driven_sir")) == 10
    s = res.site_sensitivities("sites_virus_unrelated_sir")
    for site, (sir_t, _) in sirs.items():
        assert abs(float(res.sir(s[site], 0.0)) - sir_t) < 1e-12
    assert s["prostate"] < 0 < s["lung"]                                # SIR under 1 gives a negative sensitivity

