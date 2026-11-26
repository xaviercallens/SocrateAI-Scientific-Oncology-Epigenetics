#!/usr/bin/env python3
"""G-T7, mechanism "lethclass": two classes of initiated clones, promoter-dependent (fraction f, always lethal) and autonomous (case-fatality eps).

    python3 -P sim/gt7_lethclass.py --selftest > results/gt7_lethclass_selftest.txt
    python3 -P sim/gt7_lethclass.py > results/gt7_lethclass_log.txt

Deterministic; no data and no outcome are read (closed-form model calculations). Hypothesis generation only; no clinical claim; not advice.

Model: C2 of E17 (sim/cell_level_model.py) with the E21 numbers (g 0.088, smoking multiplier 1.245 on g, rho and the sex / entry numbers as in
e47_threshold_preflight.truth(), not refitted), plus two extra numbers.
  f   in [0.02, 0.95]: probability that an initiated clone is promoter-dependent, independent of exposure (never smokers carry dependent clones too).
  eps in [0, 1]      : probability that a malignancy from an autonomous clone is lethal; the dependent class has probability 1.
Two independent Poisson classes of C2: initiation weight f (dependent) and 1 - f (autonomous), same g, rho, e2 (0.219). NOT cell thinning (depfrac):
at the withdrawal age (stop age for smokers, randomisation age for aspirin) every dependent clone present is removed at once (the backward value z
entering the earlier period is set to 0 for the dependent class at the boundary). Clones of the dependent class initiated after the withdrawal behave
normally (the promoter-dependence is a property of a clone, the withdrawal removes the clones present). The autonomous class is C2 itself.
  Incidence (malignancy, lag 0)   : f * H_dep + (1 - f) * H_aut
  Death (case-fatality weighted)  : f * H_dep + eps (1 - f) * H_aut, each cumulative malignancy hazard convolved with an exponential lag of mean 5 years
                                    (Gamma shape 1, declared before the fit; a fixed lag is kept as a mode only for the C2 limit tests).
Absolute level: the factor f + eps (1 - f) multiplies every never-smoker rate and cancels in every ratio used (shares, ORs); initiation r would absorb it.
Aspirin: multiplier exp(-c) on g from randomisation on (the promotion slot, as sim/gt3_aspirin_prediction.py) and the removal of the dependent class at
randomisation; c is calibrated on the incidence OR 0.76 (year 3 to 8) for each f, guard c >= 0 (else 'incidence OR unreachable').

Targets fixed in program/TREATMENT-GOAL.md section 9 (never edited here). Calibration: share of the smoking excess remaining at 1, 5, 10, 15 years after
stopping at 50 (smoking from 20), aspirin incidence OR 0.76 from year 3 (by construction through c) and aspirin cancer-death OR 0.85 over 8 years.
Held out: half-life of the excess for stop 40 and 70, aspirin death OR from year 5. The fit is frozen and printed before the held-out block.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import gt3_aspirin_prediction as G3   # noqa: E402

TH0 = P.truth(0.088)
LAGMEAN = C.LAG                       # 5 years
EPS_D = C.EPS                         # central difference step of C.hazard
START_AGE = 20.0
NQ = 3000                             # quantile levels of the exponential lag
FMIN, FMAX = 0.02, 0.95
WINDOW, CAL_STOP = 8, 50.0

SHARE_PUB = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
ASP_PUB = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
HL_PUB = {"u50": 6.98, "o70": 12.99}
HL_TOL = (4.886, 9.074, 9.093, 16.887)   # +-30 % tolerance declared by the workflow (round 1), not a published interval
SD = {k: (v[2] - v[1]) / 3.92 for k, v in SHARE_PUB.items()}
SD_A = (ASP_PUB["death"][2] - ASP_PUB["death"][1]) / 3.92
BIG = 1e9


# ----------------------------------------------------------------------------- closed form with the removal of the dependent class
def Hm(th, T, s0, s1, dep, mode, lag=0.0):
    """Cumulative malignancy hazard (no sex / covariates) at age T of one class. dep True: z set to 0 at the withdrawal boundary
    (mode 'stop': end of the promoted period; mode 'start': its start). dep False: C2 exactly. T, s0, s1 broadcastable."""
    g, rho = np.exp(th[2]), np.exp(th[3])
    p0, q0 = C.roots(g, rho)
    ps, qs = C.roots(g * np.exp(th[9]), rho * np.exp(th[10]))
    Tl = np.maximum(T - lag, 0.0)
    a = np.minimum(s0, Tl)
    b = np.maximum(np.minimum(s1, Tl), a)
    i3, z = C.piece(np.zeros_like(Tl), Tl - b, p0, q0)
    if dep and mode == "stop":
        z = 0.0 * z
    i2, z = C.piece(z, b - a, ps, qs)
    if dep and mode == "start":
        z = 0.0 * z
    i1, z = C.piece(z, a, p0, q0)
    return i3 + i1 + np.exp(th[8]) * i2


_Q = {}


def exp_lags(nq=NQ):
    if nq not in _Q:
        _Q[nq] = -LAGMEAN * np.log(1.0 - (np.arange(nq) + 0.5) / nq)
    return _Q[nq]


def Hd(th, T, s0, s1, dep, mode, lagkind="exp", nq=NQ):
    """Cumulative malignancy hazard convolved with the death lag. lagkind 'fixed': 5 y as C2; 'exp': exponential mean 5 y."""
    if lagkind == "fixed":
        return Hm(th, T, s0, s1, dep, mode, LAGMEAN)
    u = exp_lags(nq)[None, :]
    return Hm(th, T[:, None] - u, s0[:, None], s1[:, None], dep, mode, 0.0).mean(axis=1)


def rate(th, T, s0, s1, dep, mode, lagkind="exp", nq=NQ):
    return (Hd(th, T + EPS_D, s0, s1, dep, mode, lagkind, nq) - Hd(th, T - EPS_D, s0, s1, dep, mode, lagkind, nq)) / (2 * EPS_D)


# ----------------------------------------------------------------------------- smoking
def smoke_comps(stop, ks, lagkind="exp", nq=NQ, th=TH0):
    """Component death rates at age stop + k: never, current, former-dependent, former-autonomous (class weights not applied)."""
    ks = np.atleast_1d(np.asarray(ks, float))
    ages = stop + ks
    n = len(ks)
    inf = np.full(n, np.inf)
    s20 = np.full(n, START_AGE)
    return {"ks": ks,
            "never": rate(th, ages, inf, inf, False, "stop", lagkind, nq),
            "cur": rate(th, ages, s20, inf, False, "stop", lagkind, nq),
            "fd": rate(th, ages, s20, np.full(n, stop), True, "stop", lagkind, nq),
            "fa": rate(th, ages, s20, np.full(n, stop), False, "stop", lagkind, nq)}


def weights(f, eps):
    return f, eps * (1.0 - f)


def shares_rr(cm, f, eps):
    """Share of the excess remaining (percent) and RR former, RR current, for the death rate with class weights."""
    wd, wa = weights(f, eps)
    never, cur = (wd + wa) * cm["never"], (wd + wa) * cm["cur"]
    form = wd * cm["fd"] + wa * cm["fa"]
    rrf, rrc = form / never, cur / never
    with np.errstate(divide="ignore", invalid="ignore"):
        return 100.0 * (rrf - 1.0) / (rrc - 1.0), rrf, rrc


_SC = {}


def comps_cached(stop, ks, nq=NQ):
    key = (stop, tuple(np.round(ks, 6)), nq)
    if key not in _SC:
        _SC[key] = smoke_comps(stop, ks, "exp", nq)
    return _SC[key]


def shares(f, eps, stop, ks, nq=NQ):
    return shares_rr(comps_cached(stop, np.asarray(ks, float), nq), f, eps)[0]


KS_HL = np.arange(0.0, 60.0 + 0.125, 0.25)


def halflife(f, eps, stop):
    sh = shares(f, eps, stop, KS_HL)
    below = np.where(sh <= 50.0)[0]
    if len(below) == 0:
        return float("nan")
    i = below[0]
    if i == 0:
        return 0.0
    return float(KS_HL[i - 1] + 0.25 * (sh[i - 1] - 50.0) / (sh[i - 1] - sh[i]))


# ----------------------------------------------------------------------------- aspirin
_ASEX = {m: float(np.exp(C.eta(TH0, {"male": np.array([m]), "dose": np.zeros(1), "infl": np.zeros(1)}))[0]) for m in (0.0, 1.0)}


def _cum(c, dep, treated, t, measure, lagkind, nq):
    """Sum over ages and sexes of the expected events between randomisation and t years later; measure 'inc' (lag 0) or 'death'."""
    tot = 0.0
    ages = G3.AGES
    n = len(ages)
    th = TH0.copy()
    th[9] = -c if treated else 0.0
    s0 = ages if treated else np.full(n, np.inf)
    s1 = np.full(n, np.inf)
    for m in (0.0, 1.0):
        if measure == "inc":
            v = Hm(th, ages + t, s0, s1, dep, "start", 0.0) - Hm(th, ages, s0, s1, dep, "start", 0.0)
        else:
            v = Hd(th, ages + t, s0, s1, dep, "start", lagkind, nq) - Hd(th, ages, s0, s1, dep, "start", lagkind, nq)
        tot += _ASEX[m] * float(v.sum())
    return tot


_CTRL = {}


def ctrl(measure, t0, t1, lagkind="exp", nq=NQ):
    k = (measure, t0, t1, lagkind, nq)
    if k not in _CTRL:
        _CTRL[k] = _cum(0.0, False, False, t1, measure, lagkind, nq) - _cum(0.0, False, False, t0, measure, lagkind, nq)
    return _CTRL[k]


def treated_parts(c, measure, t0, t1, lagkind="exp", nq=NQ):
    """(dependent, autonomous) treated sums over the window."""
    return tuple(_cum(c, d, True, t1, measure, lagkind, nq) - _cum(c, d, True, t0, measure, lagkind, nq) for d in (True, False))


def asp_inc_ratio(c, f, t0=3.0, t1=float(WINDOW)):
    d, a = treated_parts(c, "inc", t0, t1)
    return (f * d + (1 - f) * a) / ctrl("inc", t0, t1)           # control: both classes equal C2, weights sum to 1


def asp_death_ratio(c, f, eps, t0, t1, lagkind="exp", nq=NQ):
    d, a = treated_parts(c, "death", t0, t1, lagkind, nq)
    wd, wa = weights(f, eps)
    return (wd * d + wa * a) / ((wd + wa) * ctrl("death", t0, t1, lagkind, nq))


def f_wall(target=0.76):
    """Largest f with c >= 0: the removal alone already gives incidence OR = target. Bisection on the OR at c = 0."""
    lo, hi = 0.0, FMAX
    if asp_inc_ratio(0.0, hi) >= target:
        return hi
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if asp_inc_ratio(0.0, mid) >= target:
            lo = mid
        else:
            hi = mid
    return lo


_CC = {}


def c_of_f(f, target=0.76):
    """c >= 0 giving the incidence OR = target; nan if the removal alone already goes below (incidence OR unreachable)."""
    k = round(float(f), 12)
    if k not in _CC:
        h = lambda c: asp_inc_ratio(c, f) - target
        if h(0.0) < 0:
            _CC[k] = float("nan")
        else:
            _CC[k] = brentq(h, 0.0, 4.5, xtol=1e-14) if h(4.5) < 0 else float("nan")
    return _CC[k]


_DP = {}


def death_parts(f, t0, t1):
    k = (round(float(f), 12), t0, t1)
    if k not in _DP:
        _DP[k] = treated_parts(c_of_f(f), "death", t0, t1)
    return _DP[k]


def asp_death(f, eps, t0=0.0, t1=float(WINDOW)):
    """Death OR over the window at the calibrated c (nan when c(f) unreachable); parts cached per f."""
    if not np.isfinite(c_of_f(f)):
        return float("nan")
    d, a = death_parts(f, t0, t1)
    wd, wa = weights(f, eps)
    return (wd * d + wa * a) / ((wd + wa) * ctrl("death", t0, t1))


# ----------------------------------------------------------------------------- loss
KS_CAL = np.array([1.0, 5.0, 10.0, 15.0])


def cal_values(f, eps):
    sh = shares(f, eps, CAL_STOP, KS_CAL)
    return sh, c_of_f(f), asp_death(f, eps)


def loss_parts(f, eps, smoking=True, aspirin=True):
    sh, c, d = cal_values(f, eps)
    ls = sum(((sh[i] - SHARE_PUB[k][0]) / SD[k]) ** 2 for i, k in enumerate((1, 5, 10, 15))) if smoking else 0.0
    if aspirin:
        la = ((d - ASP_PUB["death"][0]) / SD_A) ** 2 if np.isfinite(d) else float("inf")
    else:
        la = 0.0
    return ls, la


def loss(f, eps, smoking=True, aspirin=True):
    ls, la = loss_parts(f, eps, smoking, aspirin)
    v = ls + la
    return v if np.isfinite(v) else BIG


# ----------------------------------------------------------------------------- self-test
def _ode_H(th, T, s0, s1, dep, mode):
    """Independent check of Hm (lag 0): backward ODE integration with the reset, period by period."""
    from scipy.integrate import solve_ivp
    g, rho = np.exp(th[2]), np.exp(th[3])
    pq0, pqs = C.roots(g, rho), C.roots(g * np.exp(th[9]), rho * np.exp(th[10]))
    a = min(s0, T)
    b = max(min(s1, T), a)
    per = [(T - b, pq0, 1.0, "after"), (b - a, pqs, np.exp(th[8]), "mid"), (a, pq0, 1.0, "before")]
    z = tot = 0.0
    for L, (p, q), r, tag in per:
        if tag == "mid" and dep and mode == "stop":
            z = 0.0
        if tag == "before" and dep and mode == "start":
            z = 0.0
        if L > 0:
            s = solve_ivp(lambda u, y: [(y[0] - p) * (y[0] - q), -r * y[0]], (0, L), [z, 0.0], rtol=1e-12, atol=1e-15, method="DOP853")
            z, tot = s.y[0, -1], tot + s.y[1, -1]
    return tot


def selftest():
    ok = {}
    n = 6
    T = np.array([45.0, 55.0, 62.0, 70.0, 80.0, 90.0])
    s0 = np.array([20.0, 20.0, 18.0, np.inf, 30.0, 25.0])
    s1 = np.array([40.0, np.inf, 50.0, np.inf, 55.0, 60.0])
    D = {"s0": s0, "s1": s1, "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    th = TH0.copy()
    th[10] = 0.15
    th[8] = 0.2
    # (a) autonomous class and fixed lag = C2 exactly; dependent class with no withdrawal inside the horizon = C2 as well
    e = np.max(np.abs(Hd(th, T, s0, s1, False, "stop", "fixed") / C.Hcum(th, T, D, 5.0) - 1))
    e = max(e, np.max(np.abs(Hd(th, T, s0, s1, False, "start", "fixed") / C.Hcum(th, T, D, 5.0) - 1)))
    hz = rate(th, T, s0, s1, False, "stop", "fixed")
    e = max(e, np.max(np.abs(np.exp(th[0]) * hz / C.hazard(th, T, D, 5.0) - 1)))
    inf6 = np.full(n, np.inf)
    Dn = {"s0": s0, "s1": inf6, "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    e = max(e, np.max(np.abs(Hd(th, T, s0, inf6, True, "stop", "fixed") / C.Hcum(th, T, Dn, 5.0) - 1)))
    ok["a_off_equals_C2"] = bool(e < 1e-9)
    print(f"selftest (a): autonomous class, fixed lag, against C.Hcum / C.hazard (both modes) and dependent class without a withdrawal: max relative difference {e:.2e}  (limit 1e-9)")
    # (a2) f = 0 with fixed lag reproduces gt2_prediction shares for any eps (eps cancels) and the eps-weighted level for eps = 1
    import gt2_prediction as G2
    e2 = 0.0
    for k in (1, 5, 10, 15):
        f_, c_ = G2.rr(TH0, 50.0 + k, 50.0, 5.0)
        ref = 100 * (f_ - 1) / (c_ - 1)
        cm = smoke_comps(50.0, [k], "fixed")
        for eps in (1.0, 0.3):
            e2 = max(e2, abs(shares_rr(cm, 0.0, eps)[0][0] - ref))
    ok["a2_share_equals_gt2"] = bool(e2 < 1e-7)
    print(f"selftest (a2): f = 0, fixed lag, shares at stop 50 against sim/gt2_prediction.py (eps 1 and 0.3): max difference {e2:.2e} points  (limit 1e-7)")
    # (a3) aspirin f = 0, fixed lag: c and ORs against gt3
    cc = G3.calibrate(0.76, 5.0, 8)
    ci = brentq(lambda c: asp_inc_ratio(c, 0.0) - 0.76, 0.0, 4.5, xtol=1e-14)
    dr = lambda c, t0: ((_cum(c, False, True, 8.0, "death", "fixed", NQ) - _cum(c, False, True, t0, "death", "fixed", NQ)) /
                        (_cum(0.0, False, False, 8.0, "death", "fixed", NQ) - _cum(0.0, False, False, t0, "death", "fixed", NQ)))
    e3 = max(abs(ci - cc), abs(dr(cc, 0.0) - G3.ratio(cc, 5.0, 0.0, 8.0)), abs(dr(cc, 5.0) - G3.ratio(cc, 5.0, 5.0, 8.0)))
    ok["a3_aspirin_equals_gt3"] = bool(e3 < 1e-9)
    print(f"selftest (a3): aspirin with f = 0, fixed lag against sim/gt3_aspirin_prediction.py: c {ci:.9f} against {cc:.9f}; max difference of c and the death ORs {e3:.2e}  (limit 1e-9); death OR from year 5 {dr(cc, 5.0):.6f}")
    # (a4) any f, eps = 1, no withdrawal in the scenario: the mixture equals C2 (never smokers, current smokers, controls)
    nn = 3
    Tn = np.array([55.0, 65.0, 75.0])
    inf = np.full(nn, np.inf)
    d1 = Hd(TH0, Tn, np.full(nn, 20.0), inf, True, "stop", "fixed")
    a1 = Hd(TH0, Tn, np.full(nn, 20.0), inf, False, "stop", "fixed")
    h_mix = 0.37 * Hd(TH0, Tn, inf, inf, True, "stop", "fixed") + 0.63 * Hd(TH0, Tn, inf, inf, False, "stop", "fixed")
    e4 = max(np.max(np.abs(d1 / a1 - 1)), np.max(np.abs(h_mix / Hd(TH0, Tn, inf, inf, False, "stop", "fixed") - 1)))
    ok["a4_no_withdrawal_inert"] = bool(e4 < 1e-12)
    print(f"selftest (a4): current / never smokers: dependent class equals autonomous class when nobody withdraws, mixture f 0.37 equals C2: max relative difference {e4:.1e}  (limit 1e-12)")
    # (b) independent ODE integration of the dependent class with the reset, both modes, several persons
    eb = 0.0
    for (T_, a_, b_) in ((70.0, 20.0, 50.0), (62.0, 18.0, 45.0), (80.0, 30.0, 55.0), (55.0, 50.0, np.inf), (40.0, 20.0, 60.0)):
        for dep in (True, False):
            for mode in ("stop", "start"):
                cl = float(Hm(th, np.array([T_]), np.array([a_]), np.array([b_]), dep, mode)[0])
                od = _ode_H(th, T_, a_, b_, dep, mode)
                eb = max(eb, abs(cl / od - 1) if od > 0 else abs(cl))
    ok["b_ode"] = bool(eb < 1e-8)
    print(f"selftest (b): closed form of the dependent class (reset to 0 at the boundary) and of the autonomous class against differential-equation integration, both modes: max relative error {eb:.2e}  (limit 1e-8)")
    # (b2) exponential lag against independent quadrature, and normalisation of the quantile rule
    from scipy.integrate import quad
    eq = 0.0
    for (T_, a_, b_) in ((70.0, 20.0, 50.0), (60.0, 20.0, np.inf)):
        for dep in (True, False):
            q = quad(lambda u: float(Hm(TH0, np.array([T_ - u]), np.array([a_]), np.array([b_]), dep, "stop")[0]) * np.exp(-u / 5) / 5, 0, T_,
                     points=[T_ - b_] if np.isfinite(b_) and 0 < T_ - b_ < T_ else None, epsabs=1e-13, epsrel=1e-11, limit=400)[0]
            v = float(Hd(TH0, np.array([T_]), np.array([a_]), np.array([b_]), dep, "stop", "exp")[0])
            eq = max(eq, abs(v / q - 1))
    mean_u = float(exp_lags().mean())
    ok["b2_exp_lag"] = bool(eq < 2e-4 and abs(mean_u / 5 - 1) < 2e-3)
    print(f"selftest (b2): exponential lag by quantile rule ({NQ} levels) against adaptive quadrature: max relative difference {eq:.1e} (limit 2e-4); mean of the lag nodes {mean_u:.4f} (5, within 0.2 %)")
    # (b3) quantile convergence of the shares and of the aspirin death OR
    x = shares_rr(smoke_comps(50.0, KS_CAL, "exp", 800), 0.2, 0.4)[0]
    y = shares_rr(smoke_comps(50.0, KS_CAL, "exp", NQ), 0.2, 0.4)[0]
    ok["b3_converged"] = bool(np.max(np.abs(x - y)) < 0.05)
    print(f"selftest (b3): shares with 800 against {NQ} lag levels (f 0.2, eps 0.4): max difference {np.max(np.abs(x - y)):.4f} points (limit 0.05)")
    # (c) structure of the dependent class: removal lowers the former-smoker rate, share(0) = 100 %, share depends on (f, eps) through w only
    cm = comps_cached(50.0, np.array([0.5, 1.0, 5.0]))
    ok["c_removal_lowers"] = bool(np.all(cm["fd"] < cm["fa"]) and np.all(cm["fa"] < cm["cur"]))
    print(f"selftest (c): rate of a former smoker, dependent class {np.round(cm['fd'] / cm['never'], 3)} < autonomous class {np.round(cm['fa'] / cm['never'], 3)} < current {np.round(cm['cur'] / cm['never'], 3)} (ratios to never, k 0.5, 1, 5)")
    # share at k = 0 equals 100 with the fixed lag (exp lag: the central difference straddles the kink; use k = 0 only for fixed)
    s_k0 = shares_rr(smoke_comps(50.0, [0.0], "fixed"), 0.5, 0.5)[0][0]
    w = lambda f, eps: f / (f + eps * (1 - f))
    f1, e1 = 0.2, 0.5
    w1 = w(f1, e1)
    s_a = shares_rr(comps_cached(50.0, KS_CAL), f1, e1)[0]
    # eps2 giving the same w at f2 = 0.25
    f2 = 0.25
    eps2 = f2 * (1 - w1) / (w1 * (1 - f2))
    s_b = shares_rr(comps_cached(50.0, KS_CAL), f2, eps2)[0]
    ok["c2_share_depends_on_w"] = bool(abs(s_k0 - 100.0) < 1e-6 and np.max(np.abs(s_a - s_b)) < 1e-9 and 0 <= eps2 <= 1)
    print(f"selftest (c2): share at k = 0 (fixed lag) {s_k0:.6f} % (100); smoking shares depend on (f, eps) only through w = f / (f + eps (1 - f)): (0.2, 0.5) and (0.25, {eps2:.4f}) differ by {np.max(np.abs(s_a - s_b)):.1e}")
    # (c3) shares fall with f at fixed eps
    sa, sb = shares(0.1, 0.5, 50.0, [10.0])[0], shares(0.4, 0.5, 50.0, [10.0])[0]
    ok["c3_monotone_f"] = bool(sb < sa)
    print(f"selftest (c3): share at 10 y, eps 0.5: f 0.1 {sa:.1f} %, f 0.4 {sb:.1f} % (must fall with f)")
    # (c4) limit eps = 1: weights equal f and 1 - f, shares depend on f only (w = f)
    s_e1 = shares_rr(comps_cached(50.0, KS_CAL), 0.3, 1.0)[0]
    wd, wa = weights(0.3, 1.0)
    ok["c4_eps1"] = bool(abs(wd - 0.3) < 1e-15 and abs(wa - 0.7) < 1e-15 and np.all(np.isfinite(s_e1)))
    print(f"selftest (c4): eps = 1 gives death weights {wd:.1f} and {wa:.1f}; shares at stop 50, f 0.3: {np.round(s_e1, 2)}")
    # (d) aspirin: incidence OR reproduced for feasible f; unreachable above the wall; c = 0, f = 0 gives 1; removal alone lowers incidence
    fw = f_wall()
    cs = [(f_, c_of_f(f_)) for f_ in (0.0, 0.05, 0.1, 0.2)]
    inc_ok = all(np.isfinite(c_) and abs(asp_inc_ratio(c_, f_) - 0.76) < 1e-9 for f_, c_ in cs)
    unreach = (not np.isfinite(c_of_f(min(FMAX, fw + 0.05)))) and asp_inc_ratio(0.0, fw) > 0.76 - 1e-9
    one = abs(asp_inc_ratio(0.0, 0.0) - 1.0) < 1e-12
    removal = asp_inc_ratio(0.0, 0.2) < 1.0
    ok["d_aspirin"] = bool(inc_ok and unreach and one and removal and 0.0 < fw < 0.95)
    print("selftest (d): c calibrated on the incidence OR 0.76: " + ", ".join(f"f {f_:.2f}: c {c_:.5f}" for f_, c_ in cs)
          + f"; reproduced to 1e-9: {inc_ok}; wall f_wall {fw:.5f}, above it unreachable: {unreach}; c 0 and f 0 gives OR 1: {one}; removal alone lowers incidence (f 0.2, c 0: {asp_inc_ratio(0.0, 0.2):.4f}): {removal}")
    # (e) aspirin death OR responds to eps and to f (planted-fault guard: the mechanism moves the aspirin death numbers), and from year 5 is below overall
    f_t = 0.15
    d_e1, d_e0 = asp_death(f_t, 1.0), asp_death(f_t, 0.0)
    y5 = asp_death(f_t, 0.3, 5.0, 8.0)
    ok["e_aspirin_responds"] = bool(abs(d_e1 - d_e0) > 1e-3 and y5 < asp_death(f_t, 0.3, 0.0, 8.0))
    print(f"selftest (e): aspirin death OR (f 0.15) with eps 1 {d_e1:.4f}, eps 0 {d_e0:.4f}; from year 5 (eps 0.3) {y5:.4f} below overall {asp_death(f_t, 0.3):.4f}")
    # (f) independent aspirin check: the treated dependent-class malignancy sum with removal at randomisation equals ODE integration for one person
    ea = 0.0
    thc = TH0.copy()
    thc[9] = -0.2
    for age_ in (50.0, 60.0, 70.0):
        for t_ in (3.0, 8.0):
            cl = float(Hm(thc, np.array([age_ + t_]), np.array([age_]), np.array([np.inf]), True, "start")[0])
            od = _ode_H(thc, age_ + t_, age_, np.inf, True, "start")
            ea = max(ea, abs(cl / od - 1))
    ok["f_aspirin_ode"] = bool(ea < 1e-8)
    print(f"selftest (f): aspirin period with the dependent class removed at randomisation, closed form against ODE (ages 50, 60, 70; 3 and 8 y): max relative error {ea:.1e}  (limit 1e-8)")
    # (g) deterministic
    l1, l2 = loss(0.12, 0.3), loss(0.12, 0.3)
    ok["g_deterministic"] = bool(l1 == l2 and l1 < 1e8)
    print(f"selftest (g): loss at f 0.12, eps 0.3 evaluated twice: {l1:.9f} and {l2:.9f}")
    allok = all(ok.values())
    print("SELFTEST", "PASS" if allok else f"FAIL {[k for k, v in ok.items() if not v]}")
    return allok


# ----------------------------------------------------------------------------- fitting
def inside(v, lo, hi):
    return bool(np.isfinite(v) and lo <= v <= hi)


def fit(fixed_f=None, fixed_eps=None, smoking=True, aspirin=True, guard=False):
    """Grid then bounded Nelder-Mead. Free numbers f (0.02 to min(0.95, wall)) and eps (0 to 1) unless fixed. guard True: add a penalty for a negative share."""
    fw = f_wall()
    fhi = min(FMAX, fw * (1 - 1e-9))
    fs = np.linspace(FMIN, fhi, 120) if fixed_f is None else np.array([fixed_f])
    es = np.linspace(0.0, 1.0, 101) if fixed_eps is None else np.array([fixed_eps])

    def L(f, e):
        v = loss(f, e, smoking, aspirin)
        if guard and v < BIG:
            sh = shares(f, e, CAL_STOP, np.arange(1.0, 40.5, 1.0))
            if np.nanmin(sh) < 0:
                v = BIG / 2 + abs(np.nanmin(sh))
        return v

    grid = np.array([[L(f, e) for e in es] for f in fs])
    order = np.dstack(np.unravel_index(np.argsort(grid, axis=None)[:4], grid.shape))[0]
    best = (None, None, np.inf)
    for i, j in order:
        free = []
        x0 = []
        if fixed_f is None:
            free.append("f"); x0.append(fs[i])
        if fixed_eps is None:
            free.append("e"); x0.append(es[j])

        def obj(x):
            f = fixed_f if fixed_f is not None else float(np.clip(x[free.index("f")], FMIN, fhi))
            e = fixed_eps if fixed_eps is not None else float(np.clip(x[free.index("e")], 0.0, 1.0))
            return L(f, e)
        if len(free) == 0:
            f, e = fixed_f, fixed_eps
            v = L(f, e)
        else:
            r = minimize(obj, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-10, "maxfev": 800})
            f = fixed_f if fixed_f is not None else float(np.clip(r.x[free.index("f")], FMIN, fhi))
            e = fixed_eps if fixed_eps is not None else float(np.clip(r.x[free.index("e")], 0.0, 1.0))
            v = L(f, e)
        if v < best[2]:
            best = (f, e, v)
    return best[0], best[1], best[2], (fs, es, grid), fw


def report_cal(f, eps, out, tag=""):
    sh, c, d = cal_values(f, eps)
    ls, la = loss_parts(f, eps)
    out(f"  {tag}share remaining at stop 50, k = 1, 5, 10, 15: {', '.join(f'{x:.1f}' for x in sh)}")
    out(f"  {tag}aspirin: c {c:.4f} (multiplier on g exp(-c) {np.exp(-c):.4f}); incidence OR (year 3 to 8) {asp_inc_ratio(c, f):.3f}; death OR overall (0 to 8) {d:.3f}")
    ins = [inside(sh[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))]
    ia = inside(d, *ASP_PUB["death"][1:])
    out(f"  {tag}inside the published interval: shares 1, 5, 10, 15: {', '.join(str(x) for x in ins)}; incidence OR: True; death OR overall: {ia}")
    out(f"  {tag}loss {ls + la:.3f} (smoking {ls:.3f}, aspirin death {la:.3f})")
    return sh, c, d, ins, ia, ls + la


def guard_report(f, eps, out, tag=""):
    ks = np.arange(1.0, 40.01, 0.5)
    worst = (np.inf, None)
    out(f"  {tag}guard, smallest share and smallest (rate former / rate never - 1) over k = 1 to 40 y, smoking from 20:")
    flag = False
    for stop in (40.0, 50.0, 60.0, 70.0):
        sh, rrf, rrc = shares_rr(comps_cached(stop, ks), f, eps)
        i = int(np.nanargmin(sh))
        j = int(np.argmin(rrf))
        neg = bool(np.nanmin(sh) < 0)
        flag = flag or neg
        out(f"     stop {stop:.0f}: smallest share {np.nanmin(sh):7.1f} % at k {ks[i]:.1f}; former minus never {rrf[j] - 1:+.4f} (relative to never) at k {ks[j]:.1f}; negative share: {neg}")
    out(f"  {tag}NEGATIVE SHARE FLAG: {flag}")
    return flag


def profile(out, kind, f0, e0, fw):
    """Profile of the loss in one extra number, the other re-optimised (1-d bounded search) at 20 grid points; calibration targets only."""
    from scipy.optimize import minimize_scalar
    rows = []
    if kind == "f":
        grid = np.linspace(FMIN, min(FMAX, fw * (1 - 1e-9)), 20)
        for f in grid:
            es = np.linspace(0, 1, 101)
            ls = [loss(f, e) for e in es]
            j = int(np.argmin(ls))
            lo, hi = es[max(j - 1, 0)], es[min(j + 1, 100)]
            r = minimize_scalar(lambda e: loss(f, e), bounds=(lo, hi), method="bounded", options={"xatol": 1e-8})
            e = r.x if r.fun < ls[j] else es[j]
            rows.append((f, e, min(r.fun, ls[j])))
    else:
        grid = np.linspace(0.0, 1.0, 20)
        fhi = min(FMAX, fw * (1 - 1e-9))
        for e in grid:
            fs = np.linspace(FMIN, fhi, 160)
            ls = [loss(f, e) for f in fs]
            j = int(np.argmin(ls))
            lo, hi = fs[max(j - 1, 0)], fs[min(j + 1, len(fs) - 1)]
            r = minimize_scalar(lambda f: loss(f, e), bounds=(lo, hi), method="bounded", options={"xatol": 1e-9})
            f = r.x if r.fun < ls[j] else fs[j]
            rows.append((e, f, min(r.fun, ls[j])))
    return rows


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    out = print
    out("G-T7 mechanism lethclass: two classes of initiated clones, promoter-dependent (fraction f, lethal 1) and autonomous (case-fatality eps), exponential death lag")
    out("  deterministic closed-form model calculation; no data and no outcome read; hypothesis generation only, no clinical claim")
    out("  C2 numbers: g 0.088, smoking multiplier on g 1.245 (e2 0.219 not refitted), latency 5 y (exponential lag, mean 5 y, shape fixed); smoking from age 20; aspirin window 8 y, ages 50-70, both sexes")
    out("  two independent Poisson classes of C2 (initiation weights f and 1 - f); at withdrawal (stop age / randomisation age) every dependent clone present is removed at once (z = 0), later initiation is normal")
    out("  incidence = f H_dep + (1 - f) H_aut ; death = [f H_dep + eps (1 - f) H_aut] convolved with the exponential lag ; the level factor f + eps (1 - f) cancels in every ratio")
    out("  CALIBRATION targets (published, PMID 32603182 and 22440946): share of the excess remaining at 1, 5, 10, 15 y: " + "; ".join(f"{k}: {v[0]} ({v[1]}-{v[2]})" for k, v in SHARE_PUB.items()))
    out("                       aspirin incidence OR 0.76 from year 3 (0.66-0.88), met by c(f) (guard c >= 0); aspirin death OR overall 0.85 (0.76-0.96)")
    out("  loss = sum of squared standardised deviations (sd = published interval width / 3.92), smoking stop age 50 only; 4 shares + aspirin death OR = 5 terms, 2 free numbers")
    out("  HELD-OUT (not touched below until the fit is frozen): half-life by stop age 40 and 70; aspirin death OR from year 5")
    fw = f_wall()
    c2 = smoke_comps(50.0, KS_CAL, "fixed")
    ref = shares_rr(c2, 0.0, 1.0)[0]
    out(f"\nREFERENCE C2 (f = 0, fixed lag): share remaining at 1, 5, 10, 15 y: {', '.join(f'{x:.1f}' for x in ref)}")
    out(f"REFERENCE exponential lag without the mechanism (f = 0): {', '.join(f'{x:.1f}' for x in shares(0.0, 1.0, 50.0, KS_CAL))}")
    out(f"ASPIRIN WALL: the removal of the dependent class alone gives incidence OR 0.76 (year 3 to 8) at f = {fw:.5f}; above it c < 0 would be needed: incidence OR unreachable (guard c >= 0)")
    ne = np.exp(-0.0)
    th_ = TH0
    ages_n = np.array([30.0, 40.0, 50.0, 60.0, 70.0, 80.0, 90.0])
    inf = np.full(len(ages_n), np.inf)
    hn_e = rate(th_, ages_n, inf, inf, False, "stop", "exp")
    hn_f = rate(th_, ages_n, inf, inf, False, "stop", "fixed")
    out("DISCLOSURE (C2 numbers are not refitted under the exponential lag): never-smoker rate with exponential lag over fixed lag at ages 30, 40, 50, 60, 70, 80, 90: " + ", ".join(f"{x:.3f}" for x in hn_e / hn_f))

    out(f"\nFIT ON THE CALIBRATION TARGETS ONLY (grid 120 x 101 over f in [{FMIN}, {min(FMAX, fw):.4f}], eps in [0, 1]; Nelder-Mead from the 4 best grid points; {NQ} lag levels)")
    f1, e1, v1, (fs, es, grid), fw = fit()
    out(f"FROZEN FIT: f = {f1:.4f} ; eps = {e1:.4f} ; w = f / (f + eps (1 - f)) = {f1 / (f1 + e1 * (1 - f1)):.4f} ; loss {v1:.3f}")
    sh1, c1, d1, ins1, ia1, _ = report_cal(f1, e1, out)
    reach = all(ins1) and ia1
    out(f"  CALIBRATION REACHABLE: {reach}")
    flag1 = guard_report(f1, e1, out)
    out("  the fit above is now frozen; no held-out quantity has been computed before this line")

    # rivals fitted on the calibration targets only, frozen before any held-out read
    out("\nRIVAL 1, depfrac-lite: one number f, eps = 1 (same case-fatality), same instant removal, exponential lag (fit on the same loss)")
    f_r1, _, v_r1, _, _ = fit(fixed_eps=1.0)
    out(f"  best f = {f_r1:.4f} ; loss {v_r1:.3f} ; lethclass loss {v1:.3f} ; difference {v_r1 - v1:.3f} (bar 3.84)")
    report_cal(f_r1, 1.0, out, "rival 1: ")
    out("RIVAL 2, eps alone with f fixed at the smoking-share optimum (f of the smoking-only fit with eps = 1; eps then fitted on the full loss)")
    f_s, _, v_s, _, _ = fit(fixed_eps=1.0, aspirin=False)
    f_r2, e_r2, v_r2, _, _ = fit(fixed_f=f_s)
    out(f"  smoking-only optimum f = {f_s:.4f} (smoking loss {v_s:.3f}); eps alone = {e_r2:.4f} ; loss {v_r2:.3f} ; difference to lethclass {v_r2 - v1:.3f} (bar 3.84)")
    report_cal(f_r2, e_r2, out, "rival 2: ")
    # guard-constrained fit: a sensitivity only; held-out is NOT computed for it
    out("SENSITIVITY, guard-constrained fit (a negative share over k = 1 to 40 at stops 50 is penalised); held-out not computed for it")
    fg, eg, vg, _, _ = fit(guard=True)
    out(f"  f = {fg:.4f} ; eps = {eg:.4f} ; loss {vg:.3f}")
    if vg < BIG / 2:
        report_cal(fg, eg, out, "guarded: ")
    else:
        out("  no point of the grid satisfies the guard together with the calibration constraint")
    out("  all fits above are frozen; the held-out block follows")

    out("\nSAME FROZEN FIT AT THE OTHER STOP AGES (share remaining %, k = 1, 5, 10, 15; smoking from 20; pooled intervals belong to stop 50 only):")
    for stop in (40.0, 60.0):
        s = shares(f1, e1, stop, KS_CAL)
        out(f"  stop {stop:.0f}: {', '.join(f'{x:.1f}' for x in s)}")

    out("\nHELD-OUT QUANTITIES, computed once from the frozen fit")
    h40, h70 = halflife(f1, e1, 40.0), halflife(f1, e1, 70.0)
    y5 = asp_death(f1, e1, 5.0, 8.0)
    out(f"  half-life of the excess, stop age 40 (the under-50 group): {h40:.2f} years  (published under 50: 6.98; declared tolerance 4.886-9.074, not a published interval)")
    out(f"  half-life of the excess, stop age 70 (the 70-and-over group): {h70:.2f} years  (published 70 and over: 12.99; declared tolerance 9.093-16.887, not a published interval)")
    out(f"  aspirin death OR from year 5 (5 to 8 years): {y5:.3f}  (published 0.63, 0.49-0.82) ; inside: {inside(y5, 0.49, 0.82)}")
    out(f"  ordering check (published: shorter half-life for earlier stop): half-life(40) < half-life(70): {h40 < h70}")
    out(f"  inside the declared tolerance: halflife_u50 {inside(h40, HL_TOL[0], HL_TOL[1])}; halflife_o70 {inside(h70, HL_TOL[2], HL_TOL[3])}")
    hl_c2 = {s: halflife(0.0, 1.0, s) for s in (40.0, 70.0)}
    out(f"  half-lives with the exponential lag and no mechanism (f = 0), reference only: stop 40 {hl_c2[40.0]:.2f}; stop 70 {hl_c2[70.0]:.2f}")
    out(f"  held-out of rival 1 (depfrac-lite, f {f_r1:.4f}): half-life 40 {halflife(f_r1, 1.0, 40.0):.2f}; 70 {halflife(f_r1, 1.0, 70.0):.2f}; aspirin death OR from year 5 {asp_death(f_r1, 1.0, 5.0, 8.0):.3f}")
    out(f"  held-out of rival 2 (f {f_r2:.4f}, eps {e_r2:.4f}): half-life 40 {halflife(f_r2, e_r2, 40.0):.2f}; 70 {halflife(f_r2, e_r2, 70.0):.2f}; aspirin death OR from year 5 {asp_death(f_r2, e_r2, 5.0, 8.0):.3f}")
    # aspirin lag sensitivity (windows), reported for information only
    out("  sensitivity of the aspirin pair to the window, recalibrated c for the incidence OR at each window is NOT redone (base window 8 only)")

    out("\nIDENTIFIABILITY: profile of the loss in each extra number (the other re-optimised at every point; calibration targets only; 20 grid points each, over the reachable range)")
    pf = profile(out, "f", f1, e1, fw)
    out(f"  profile in f (eps re-optimised), f in [{FMIN}, {min(FMAX, fw):.4f}]: f, eps*, loss - min")
    for f, e, v in pf:
        out(f"     f {f:.4f}  eps* {e:.4f}  loss - min {v - v1:9.3f}")
    pe = profile(out, "eps", f1, e1, fw)
    out("  profile in eps (f re-optimised), eps in [0, 1]: eps, f*, loss - min")
    for e, f, v in pe:
        out(f"     eps {e:.4f}  f* {f:.4f}  loss - min {v - v1:9.3f}")
    nf = sum(1 for _, _, v in pf if v - v1 <= 3.84)
    ne_ = sum(1 for _, _, v in pe if v - v1 <= 3.84)
    flat_f, flat_e = nf >= 10, ne_ >= 10
    out(f"  points within 3.84 of the minimum: f {nf} of 20; eps {ne_} of 20; rule: flat in a number when at least half of its 20 grid points are within 3.84. flat in f: {flat_f}; flat in eps: {flat_e}")
    inside_cells = (grid - v1) <= 3.84
    fi, ei = np.where(inside_cells)
    out(f"  grid cells (120 x 101) within 3.84 of the minimum: {int(inside_cells.sum())}; f range {fs[fi].min():.3f}-{fs[fi].max():.3f}; eps range {es[ei].min():.2f}-{es[ei].max():.2f}" if len(fi) else "  no grid cell within 3.84")
    # ridge in w: smoking shares depend on w only; show w range of cells within 3.84
    wv = fs[fi] / (fs[fi] + es[ei] * (1 - fs[fi])) if len(fi) else np.array([])
    if len(wv):
        out(f"  w = f / (f + eps (1 - f)) over those cells: {wv.min():.3f}-{wv.max():.3f}")
    prof_flat = flat_f or flat_e
    out(f"  PROFILE FLAT: {prof_flat}")

    rival_equal = (v_r1 - v1 < 3.84) or (v_r2 - v1 < 3.84)
    out(f"\nRIVALS: depfrac-lite loss - lethclass loss {v_r1 - v1:.3f}; eps-alone loss - lethclass loss {v_r2 - v1:.3f}; a rival fits equally well (a difference below 3.84): {rival_equal}")
    out(f"  depfrac-lite reaches all calibration targets: {all(inside(shares(f_r1, 1.0, 50.0, KS_CAL)[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))) and inside(asp_death(f_r1, 1.0), 0.76, 0.96)}")
    out(f"  depfrac-lite death OR from year 5 {asp_death(f_r1, 1.0, 5.0, 8.0):.3f}; lethclass {y5:.3f} (inside 0.49-0.82: {inside(y5, 0.49, 0.82)})")

    out("\n" + "=" * 78)
    cal_ok = reach
    ho = [inside(h40, HL_TOL[0], HL_TOL[1]), inside(h70, HL_TOL[2], HL_TOL[3]), inside(y5, 0.49, 0.82)]
    out(f"SUMMARY: calibration reachable {cal_ok}; held-out inside (u50, o70 under the declared tolerance, y5): {ho}; profile flat {prof_flat}; rival fits equally {rival_equal}; negative-share flag {flag1}")
    if not cal_ok:
        out("MECHANICAL VERDICT: UNREACHABLE (calibration cannot be met)")
    elif not all(ho):
        out("MECHANICAL VERDICT: REFUTED AS A DESCRIPTION (calibrates, fails a held-out target)")
    elif prof_flat:
        out("MECHANICAL VERDICT: UNIDENTIFIABLE (profile flat)")
    elif rival_equal:
        out("MECHANICAL VERDICT: NOT SELECTED (a simpler rival fits equally well)")
    else:
        out("MECHANICAL VERDICT: SURVIVES (a candidate, not a conclusion)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
