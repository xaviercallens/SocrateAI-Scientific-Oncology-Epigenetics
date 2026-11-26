#!/usr/bin/env python3
"""G-T7, mechanism "depfrac" (M-b with M-c): a fraction f of the initiated clones is promotion-dependent, and death follows a spread of lags.

    python3 -P sim/gt7_depfrac.py --selftest > results/gt7_depfrac_selftest.txt
    python3 -P sim/gt7_depfrac.py > results/gt7_depfrac_log.txt

Deterministic; no data and no outcome are read (closed-form model calculations). Hypothesis generation only; no clinical claim; not advice.

Model: C2 of E17 (sim/cell_level_model.py) with the E21 numbers (g 0.088, smoking multiplier 1.245 on g, latency 5 years), plus two extra numbers.
  f in [0, 0.95]   : when the promoter is withdrawn (smoker: stop age; aspirin: randomisation age) a fraction f of the initiated clones present
                     is removed at once. In the closed form the backward value z entering the earlier period is multiplied by (1 - f) at the
                     boundary (z_before = (1 - f) z_after), between the calls of piece(). Never smokers and untreated controls are not touched.
  kappa in [1, 40] : the lag between the first malignant cell and death is Gamma(shape kappa, mean 5 years) instead of the fixed 5 years.
                     Cumulative death hazard Hd(T) = E_U[ Hm(T - U) ], Hm the cumulative malignancy hazard (lag 0), U the lag. The expectation is a
                     midpoint rule on N quantile levels of the Gamma. kappa = None means the fixed 5-year lag of C2 (exactly C2 when f = 0).
Aspirin reading: one multiplier exp(-c) on g from randomisation on (as sim/gt3_aspirin_prediction.py), with the removal of the fraction f of clones present at
randomisation (the baseline promoter signal is withdrawn). c is re-calibrated on the incidence OR 0.76 (lag 0, year 3 to 8) for every f.

Targets fixed in program/TREATMENT-GOAL.md section 9 (never edited here). Calibration: share of the smoking excess remaining at 1, 5, 10, 15 years
(stop age 50, smoking from 20), aspirin incidence OR 0.76 from year 3 (met by construction through c) and aspirin cancer-death OR 0.85 over 8 years.
Held out: half-life of the excess by stop age (40 and 70), aspirin death OR from year 5. The fit is frozen and printed before the held-out block.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.stats import gamma as gamma_dist

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import gt3_aspirin_prediction as G3   # noqa: E402

TH0 = P.truth(0.088)
LAGMEAN = C.LAG                       # 5 years
EPS = C.EPS
START_AGE = 20.0
NQ_FIT, NQ_FINAL = 800, 3000          # quantile levels in the fit and in the final check
FMAX, KMIN, KMAX = 0.95, 1.0, 40.0

# published targets (PMID 32603182 for the shares; PMID 22440946 for aspirin); intervals as quoted in program/TREATMENT-G-T1.md
SHARE_PUB = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
ASP_PUB = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
HL_PUB = {"u50": 6.98, "o70": 12.99}  # PMID 23764305; intervals by age group were not retrieved (G-T1), so no pass/fail is stated for these two
WINDOW = 8
CAL_STOP = 50.0


# ----------------------------------------------------------------------------- closed form with the removal step
def Hm_f(th, T, s0, s1, f, mode, lag=0.0):
    """Cumulative malignancy hazard (without sex and covariates) at age T, C2 closed form with z multiplied by (1 - f) at the boundary of the promoted period.
    mode 'stop': boundary = end of the promoted period (b); mode 'start': boundary = its start (a). T, s0, s1 are broadcastable arrays."""
    g, rho = np.exp(th[2]), np.exp(th[3])
    p0, q0 = C.roots(g, rho)
    ps, qs = C.roots(g * np.exp(th[9]), rho * np.exp(th[10]))
    Tl = np.maximum(T - lag, 0.0)
    a = np.minimum(s0, Tl)
    b = np.maximum(np.minimum(s1, Tl), a)
    i3, z = C.piece(np.zeros_like(Tl), Tl - b, p0, q0)
    if mode == "stop":
        z = (1.0 - f) * z
    i2, z = C.piece(z, b - a, ps, qs)
    if mode == "start":
        z = (1.0 - f) * z
    i1, z = C.piece(z, a, p0, q0)
    return i3 + i1 + np.exp(th[8]) * i2


_Q = {}


def quantile_lags(kappa, nq):
    key = (round(float(kappa), 12), nq)
    if key not in _Q:
        _Q[key] = gamma_dist.ppf((np.arange(nq) + 0.5) / nq, a=kappa, scale=LAGMEAN / kappa)
    return _Q[key]


def Hd(th, T, s0, s1, f, mode, kappa, nq=NQ_FIT):
    """Cumulative death hazard: fixed 5-year lag when kappa is None, else the mean over a Gamma(kappa) lag. T, s0, s1: 1-d arrays of the same length."""
    if kappa is None:
        return Hm_f(th, T, s0, s1, f, mode, LAGMEAN)
    u = quantile_lags(kappa, nq)[None, :]
    return Hm_f(th, T[:, None] - u, s0[:, None], s1[:, None], f, mode, 0.0).mean(axis=1)


def hazard_d(th, T, s0, s1, f, mode, kappa, nq=NQ_FIT):
    """Death rate at age T (without sex and covariates; the factor exp(eta) cancels in every ratio used below)."""
    return (Hd(th, T + EPS, s0, s1, f, mode, kappa, nq) - Hd(th, T - EPS, s0, s1, f, mode, kappa, nq)) / (2 * EPS)


# ----------------------------------------------------------------------------- smoking
def shares(f, kappa, stop, ks, nq=NQ_FIT, th=TH0):
    """Share of the excess remaining (percent) = (RR former - 1) / (RR current - 1), at stop + k for k in ks. Smoking from age 20."""
    ks = np.atleast_1d(np.asarray(ks, float))
    ages = stop + ks
    n = len(ks)
    inf = np.full(n, np.inf)
    never = hazard_d(th, ages, inf, inf, f, "stop", kappa, nq)
    cur = hazard_d(th, ages, np.full(n, START_AGE), inf, f, "stop", kappa, nq)
    form = hazard_d(th, ages, np.full(n, START_AGE), np.full(n, stop), f, "stop", kappa, nq)
    rr_f, rr_c = form / never, cur / never
    with np.errstate(divide="ignore", invalid="ignore"):
        return 100.0 * (rr_f - 1.0) / (rr_c - 1.0)


def halflife(f, kappa, stop, kmax=50.0, step=0.25, nq=NQ_FIT):
    """Years after stopping at which the share of the excess first falls to 50 %; nan if it does not within kmax years (the caller prints '> kmax')."""
    ks = np.arange(0.0, kmax + step / 2, step)
    sh = shares(f, kappa, stop, ks, nq)
    below = np.where(sh <= 50.0)[0]
    if len(below) == 0:
        return float("nan")
    i = below[0]
    if i == 0:
        return 0.0
    return float(ks[i - 1] + step * (sh[i - 1] - 50.0) / (sh[i - 1] - sh[i]))


# ----------------------------------------------------------------------------- aspirin
def cum_asp(c, f, kappa, male, ages, t, lag0, treated, nq=NQ_FIT, th0=TH0):
    """Expected events from randomisation to t years later (people at `ages`), treated or control. lag0 True: malignancy (incidence), else death hazard."""
    n = len(ages)
    th = th0.copy()
    th[9] = -c if treated else 0.0
    s0 = ages if treated else np.full(n, np.inf)
    s1 = np.full(n, np.inf)
    w = np.exp(C.eta(th, {"male": np.full(n, male), "dose": np.zeros(n), "infl": np.zeros(n)}))
    if lag0:
        H1, H0 = Hm_f(th, ages + t, s0, s1, f, "start", 0.0), Hm_f(th, ages, s0, s1, f, "start", 0.0)
    else:
        H1, H0 = Hd(th, ages + t, s0, s1, f, "start", kappa, nq), Hd(th, ages, s0, s1, f, "start", kappa, nq)
    return w * (H1 - H0)


def asp_ratio(c, f, kappa, t_from, t_to, lag0=False, nq=NQ_FIT):
    num = den = 0.0
    for male in (0.0, 1.0):
        for tr in (True, False):
            v = cum_asp(c, f, kappa, male, G3.AGES, t_to, lag0, tr, nq) - cum_asp(c, f, kappa, male, G3.AGES, t_from, lag0, tr, nq)
            if tr:
                num += v.sum()
            else:
                den += v.sum()
    return num / den


def calibrate_c(f, target=0.76, W=WINDOW):
    """c such that the incidence OR from year 3 to W equals target, given f; nan if no c >= 0 reaches it (the removal step alone already goes below)."""
    h = lambda c: asp_ratio(c, f, None, 3.0, W, lag0=True) - target
    if h(1e-6) < 0:
        return float("nan")
    return brentq(h, 1e-6, 4.5) if h(4.5) < 0 else float("nan")


_CC = {}


def c_of_f(f):
    k = round(float(f), 10)
    if k not in _CC:
        _CC[k] = calibrate_c(f)
    return _CC[k]


# ----------------------------------------------------------------------------- loss on the calibration targets
SD = {k: (v[2] - v[1]) / 3.92 for k, v in SHARE_PUB.items()}
SD_A = (ASP_PUB["death"][2] - ASP_PUB["death"][1]) / 3.92


def cal_values(f, kappa, nq=NQ_FIT):
    sh = shares(f, kappa, CAL_STOP, [1.0, 5.0, 10.0, 15.0], nq)
    c = c_of_f(f)
    d = asp_ratio(c, f, kappa, 0.0, WINDOW, False, nq) if np.isfinite(c) else float("nan")
    return sh, c, d


def loss_parts(f, kappa, nq=NQ_FIT, smoking=True, aspirin=True):
    sh, c, d = cal_values(f, kappa, nq)
    ls = sum(((sh[i] - SHARE_PUB[k][0]) / SD[k]) ** 2 for i, k in enumerate((1, 5, 10, 15))) if smoking else 0.0
    la = ((d - ASP_PUB["death"][0]) / SD_A) ** 2 if (aspirin and np.isfinite(d)) else (0.0 if not aspirin else float("inf"))
    return ls, la


def loss(f, kappa, nq=NQ_FIT, smoking=True, aspirin=True):
    ls, la = loss_parts(f, kappa, nq, smoking, aspirin)
    v = ls + la
    return v if np.isfinite(v) else 1e9


# ----------------------------------------------------------------------------- self-test
def selftest():
    ok = {}
    # (a) extra numbers off reproduce C2 to 1e-9: cumulative and rate, fixed lag, f = 0, both modes, smokers, former smokers, never smokers, aspirin
    n = 6
    T = np.array([45.0, 55.0, 62.0, 70.0, 80.0, 90.0])
    s0 = np.array([20.0, 20.0, 18.0, np.inf, 30.0, 25.0])
    s1 = np.array([40.0, np.inf, 50.0, np.inf, 55.0, 60.0])
    D = {"s0": s0, "s1": s1, "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    th = TH0.copy()
    th[10] = 0.15
    th[8] = 0.2
    e = 0.0
    for mode in ("stop", "start"):
        e = max(e, np.max(np.abs(Hm_f(th, T, s0, s1, 0.0, mode, 5.0) / C.Hcum(th, T, D, 5.0) - 1)))
        e = max(e, np.max(np.abs(Hd(th, T, s0, s1, 0.0, mode, None) / C.Hcum(th, T, D, 5.0) - 1)))
    hz = hazard_d(th, T, s0, s1, 0.0, "stop", None)
    e = max(e, np.max(np.abs(np.exp(th[0]) * hz / C.hazard(th, T, D, 5.0) - 1)))   # C.hazard carries exp(eta) = exp(th[0]) for the female baseline
    ok["a_off_equals_C2"] = bool(e < 1e-9)
    print(f"selftest (a): f = 0, fixed lag: max relative difference to C.Hcum / C.hazard (cumulative, rate; both modes) = {e:.2e}   (limit 1e-9)")
    # (a2) same for the share at stop 50 against gt2_prediction's table (C2 itself), fixed lag, f = 0
    import gt2_prediction as G2
    e2 = 0.0
    for k in (1, 5, 10, 15):
        f_, c_ = G2.rr(TH0, 50.0 + k, 50.0, 5.0)
        ref = 100 * (f_ - 1) / (c_ - 1)
        e2 = max(e2, abs(shares(0.0, None, 50.0, [k])[0] - ref))
    ok["a2_share_equals_gt2"] = bool(e2 < 1e-7)
    print(f"selftest (a2): share remaining at stop 50 with f = 0, fixed lag against sim/gt2_prediction.py rr(): max difference {e2:.2e} percentage points (limit 1e-7)")
    # (a3) aspirin: f = 0, fixed lag against sim/gt3_aspirin_prediction.py ratio()
    cc = G3.calibrate(0.76, 5.0, 8)
    e3 = max(abs(asp_ratio(cc, 0.0, None, 0.0, 8.0, False) - G3.ratio(cc, 5.0, 0.0, 8.0)),
             abs(asp_ratio(cc, 0.0, None, 5.0, 8.0, False) - G3.ratio(cc, 5.0, 5.0, 8.0)),
             abs(asp_ratio(cc, 0.0, None, 3.0, 8.0, True) - G3.ratio(cc, 0.0, 3.0, 8.0)))
    ok["a3_aspirin_equals_gt3"] = bool(e3 < 1e-9 and abs(c_of_f(0.0) - cc) < 1e-9)
    print(f"selftest (a3): aspirin ratios with f = 0, fixed lag against sim/gt3_aspirin_prediction.py: max difference {e3:.2e}; c(f=0) {c_of_f(0.0):.9f} against gt3 {cc:.9f}")
    # (b) kappa = 40 and f = 0 is close to C2 (not exact: a Gamma of shape 40 has sd 0.79 y)
    s40 = shares(0.0, 40.0, 50.0, [1, 5, 10, 15], NQ_FINAL)
    s_c2 = shares(0.0, None, 50.0, [1, 5, 10, 15])
    d40 = np.max(np.abs(s40 - s_c2))
    ok["b_kappa40_near_C2"] = bool(d40 < 15.0)
    print(f"selftest (b): kappa = 40, f = 0: shares {np.round(s40, 1)} against C2 {np.round(s_c2, 1)} (max difference {d40:.1f} points; close, not exact, because sd of the lag is 0.79 y)")
    # kappa -> infinity limit by quantile rule: kappa = 4000 is within 1 point of C2
    s4k = shares(0.0, 4000.0, 50.0, [1, 5, 10, 15], NQ_FINAL)
    d4k = np.max(np.abs(s4k - s_c2))
    ok["b2_kappa_large_to_C2"] = bool(d4k < 1.0)
    print(f"selftest (b2): kappa = 4000, f = 0: max difference to C2 {d4k:.2f} points (limit 1; the lag distribution tends to the fixed lag)")
    # (c) never smokers and untreated controls are unchanged by f and by the clone step
    inf = np.full(3, np.inf)
    Tn = np.array([55.0, 65.0, 75.0])
    h0 = hazard_d(TH0, Tn, inf, inf, 0.0, "stop", 3.0)
    h1 = hazard_d(TH0, Tn, inf, inf, 0.9, "stop", 3.0)
    h2 = hazard_d(TH0, Tn, inf, inf, 0.9, "start", 3.0)
    ok["c_never_unchanged"] = bool(np.max(np.abs(h1 / h0 - 1)) < 1e-12 and np.max(np.abs(h2 / h0 - 1)) < 1e-12)
    print(f"selftest (c): never smokers / controls: rate with f = 0.9 over rate with f = 0 differs by {max(np.max(np.abs(h1 / h0 - 1)), np.max(np.abs(h2 / h0 - 1))):.1e} (limit 1e-12)")
    # current smokers are unchanged too (no withdrawal) in mode stop
    cur0 = hazard_d(TH0, Tn, np.full(3, 20.0), inf, 0.0, "stop", 3.0)
    cur1 = hazard_d(TH0, Tn, np.full(3, 20.0), inf, 0.9, "stop", 3.0)
    ok["c2_current_unchanged"] = bool(np.max(np.abs(cur1 / cur0 - 1)) < 1e-12)
    print(f"selftest (c2): continuing smokers: rate with f = 0.9 over rate with f = 0 differs by {np.max(np.abs(cur1 / cur0 - 1)):.1e} (limit 1e-12)")
    # (d) limits: f raises the drop, share at k = 0 is 100 %, share falls with f, f -> 0.95 gives a lower share at 10 y; shares in [0, 100] and share(0) = 100
    s0k = shares(0.5, 3.0, 50.0, [0.0])[0]
    a = shares(0.2, 3.0, 50.0, [10.0])[0]
    b = shares(0.8, 3.0, 50.0, [10.0])[0]
    ok["d_limits"] = bool(abs(s0k - 100.0) < 1e-6 and b < a)
    print(f"selftest (d): share at k = 0 {s0k:.6f} % (must be 100); share at 10 y with f 0.2: {a:.1f} %, with f 0.8: {b:.1f} % (must fall with f)")
    # (d2) f = 1 (not in the allowed range, a limit check): a stopped smoker's old clones are all removed, excess after the lag comes only from clones started after the stop
    s_f1 = shares(1.0, None, 50.0, [20.0])[0]
    ok["d2_f1_below_f0"] = bool(s_f1 < shares(0.0, None, 50.0, [20.0])[0])
    print(f"selftest (d2): fixed lag, share at 20 y with f = 1: {s_f1:.1f} % against f = 0: {shares(0.0, None, 50.0, [20.0])[0]:.1f} %")
    # (e) aspirin: calibration reproducible; c falls... c(f) monotone; incidence OR hits 0.76 for every f where reachable; OR death between incidence-OR and 1 at f = 0
    cs = [(f_, c_of_f(f_)) for f_ in (0.0, 0.2, 0.4, 0.6)]
    inc_ok = all((not np.isfinite(c_)) or abs(asp_ratio(c_, f_, None, 3.0, 8.0, True) - 0.76) < 1e-7 for f_, c_ in cs)
    ok["e_incidence_calibration"] = bool(inc_ok)
    print("selftest (e): c calibrated on the incidence OR 0.76 (year 3 to 8): " + ", ".join(f"f {f_:.1f}: c {c_:.4f}" for f_, c_ in cs) + f"; incidence OR reproduced to 1e-7: {inc_ok}")
    # (f) quantile rule converged: shares at 800 and 3000 levels agree within 0.1 point at kappa = 3, f = 0.5
    x = shares(0.5, 3.0, 50.0, [1, 5, 10, 15], NQ_FIT)
    y = shares(0.5, 3.0, 50.0, [1, 5, 10, 15], NQ_FINAL)
    ok["f_quantile_converged"] = bool(np.max(np.abs(x - y)) < 0.1)
    print(f"selftest (f): lag quantile rule, %d against %d levels (kappa 3, f 0.5)" % (NQ_FIT, NQ_FINAL) + f": max difference {np.max(np.abs(x - y)):.3f} points (limit 0.1)")
    # (g) calibration targets reproducible: two evaluations of the loss at the same point give the same number
    l1, l2 = loss(0.2, 3.0), loss(0.2, 3.0)
    ok["g_deterministic"] = bool(l1 == l2 and l1 < 1e8)
    print(f"selftest (g): loss at f 0.2, kappa 3 evaluated twice: {l1:.9f} and {l2:.9f}")
    allok = all(ok.values())
    print("SELFTEST", "PASS" if allok else f"FAIL {[k for k, v in ok.items() if not v]}")
    return allok


# ----------------------------------------------------------------------------- main
def interval_ok(v, lo, hi):
    return bool(np.isfinite(v) and lo <= v <= hi)


def fit_grid(out, smoking=True, aspirin=True, fixed_f=None, fixed_kappa=None):
    """Grid on f (0 to 0.95) and kappa (1 to 40, log spaced), then bounded Nelder-Mead from the best grid points; returns (f, kappa, loss, grid)."""
    fs = np.linspace(0.0, FMAX, 40) if fixed_f is None else np.array([fixed_f])
    ks = np.exp(np.linspace(np.log(KMIN), np.log(KMAX), 24)) if fixed_kappa is None else np.array([fixed_kappa])
    grid = np.full((len(fs), len(ks)), np.nan)
    for i, f in enumerate(fs):
        for j, k in enumerate(ks):
            grid[i, j] = loss(f, k, NQ_FIT, smoking, aspirin)
    order = np.dstack(np.unravel_index(np.argsort(grid, axis=None)[:4], grid.shape))[0]
    best = (None, None, np.inf)
    for i, j in order:
        x0 = []
        free = []
        if fixed_f is None:
            x0.append(fs[i]); free.append("f")
        if fixed_kappa is None:
            x0.append(ks[j]); free.append("k")

        def fn(x):
            f = x[free.index("f")] if "f" in free else fixed_f
            k = x[free.index("k")] if "k" in free else fixed_kappa
            if not (0.0 <= f <= FMAX) or not (KMIN <= k <= KMAX):
                return 1e9
            return loss(f, k, NQ_FIT, smoking, aspirin)
        if len(x0) == 1:
            res = minimize(fn, np.array(x0), method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-8, "maxfev": 400})
        else:
            res = minimize(fn, np.array(x0), method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-8, "maxfev": 800})
        f = res.x[free.index("f")] if "f" in free else fixed_f
        k = res.x[free.index("k")] if "k" in free else fixed_kappa
        if res.fun < best[2]:
            best = (float(np.clip(f, 0, FMAX)), float(np.clip(k, KMIN, KMAX)), float(res.fun))
    return best[0], best[1], best[2], (fs, ks, grid)


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    out = lambda s="": print(s, flush=True)
    out("G-T7 mechanism depfrac: a fraction f of initiated clones is promotion-dependent (removed when the promoter is withdrawn) + a Gamma spread of lags (kappa)")
    out("  deterministic closed-form model calculation; no data and no outcome read; hypothesis generation only, no clinical claim")
    out(f"  C2 numbers: g 0.088, smoking multiplier on g {np.exp(TH0[9]):.3f}, latency {LAGMEAN:.0f} y; smoking from age {START_AGE:.0f}; aspirin window {WINDOW} y, ages {G3.AGES[0]:.0f}-{G3.AGES[-1]:.0f}, both sexes")
    out("  CALIBRATION targets (published, PMID 32603182 and 22440946): share of the excess remaining at 1, 5, 10, 15 y after stopping: "
        + ", ".join(f"{k}: {v[0]} ({v[1]}-{v[2]})" for k, v in SHARE_PUB.items()))
    out(f"                       aspirin incidence OR {ASP_PUB['inc3'][0]} from year 3 ({ASP_PUB['inc3'][1]}-{ASP_PUB['inc3'][2]}), met by c(f); aspirin death OR overall {ASP_PUB['death'][0]} ({ASP_PUB['death'][1]}-{ASP_PUB['death'][2]})")
    out(f"  loss = sum of squared standardised deviations (sd = published interval width / 3.92), smoking stop age {CAL_STOP:.0f} only (40 and 60 are kept out of the fit: stop 40 is a held-out half-life)")
    out("  HELD-OUT (not touched below until the fit is frozen): half-life by stop age 40 and 70; aspirin death OR from year 5")

    # reference: C2 itself
    shc2 = shares(0.0, None, CAL_STOP, [1, 5, 10, 15])
    out("\nREFERENCE C2 (f = 0, fixed lag): share remaining at 1, 5, 10, 15 y: " + ", ".join(f"{x:.1f}" for x in shc2))

    # ------------------------------------------------------------------ step 2: fit on calibration targets only
    f_hat, k_hat, L_hat, (fs, ks, grid) = fit_grid(out)
    ls, la = loss_parts(f_hat, k_hat, NQ_FINAL)
    sh, c_hat, d_hat = cal_values(f_hat, k_hat, NQ_FINAL)
    inc_hat = asp_ratio(c_hat, f_hat, None, 3.0, WINDOW, True) if np.isfinite(c_hat) else float("nan")
    out("\nFIT ON THE CALIBRATION TARGETS ONLY (grid 40 x 24 then Nelder-Mead from the 4 best grid points; quantile levels %d in the search, %d in the printed values)" % (NQ_FIT, NQ_FINAL))
    out(f"FROZEN FIT: f = {f_hat:.4f} ; kappa = {k_hat:.3f} ; aspirin multiplier on g exp(-c) = {np.exp(-c_hat):.4f} (c {c_hat:.4f}) ; loss (final quantile rule) {ls + la:.3f} (smoking {ls:.3f}, aspirin death {la:.3f})")
    out("  share remaining at stop 50, k = 1, 5, 10, 15: " + ", ".join(f"{x:.1f}" for x in sh))
    out(f"  aspirin incidence OR (year 3 to 8) {inc_hat:.3f} ; aspirin death OR overall (0 to 8) {d_hat:.3f}")
    cal_in = [interval_ok(sh[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))] + \
             [interval_ok(inc_hat, *ASP_PUB["inc3"][1:]), interval_ok(d_hat, *ASP_PUB["death"][1:])]
    reachable = all(cal_in)
    out("  inside the published interval: shares 1, 5, 10, 15: " + ", ".join(str(x) for x in cal_in[:4]) + f" ; incidence OR: {cal_in[4]} ; death OR overall: {cal_in[5]}")
    out(f"  CALIBRATION REACHABLE: {reachable}")
    out("  the fit above is now frozen; no held-out quantity has been computed before this line")

    # ------------------------------------------------------------------ extra checks on the other stop ages (not held-out quantities)
    out("\nSAME FROZEN FIT AT THE OTHER STOP AGES (share remaining %; smoking from 20; the half-lives below are the held-out quantities):")
    for stop in (40.0, 60.0):
        s_ = shares(f_hat, k_hat, stop, [1, 5, 10, 15], NQ_FINAL)
        out(f"  stop {stop:.0f}: " + ", ".join(f"{x:.1f}" for x in s_) + "   inside the intervals: " + str([interval_ok(s_[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))]))

    # ------------------------------------------------------------------ step 3: held-out, once
    out("\nHELD-OUT QUANTITIES, computed once from the frozen fit")
    hl40 = halflife(f_hat, k_hat, 40.0, 50.0, nq=NQ_FINAL)
    hl70 = halflife(f_hat, k_hat, 70.0, 50.0, nq=NQ_FINAL)
    d5 = asp_ratio(c_hat, f_hat, k_hat, 5.0, WINDOW, False, NQ_FINAL)
    fmt = lambda v: f"{v:.2f}" if np.isfinite(v) else "> 50 (not reached)"
    out(f"  half-life of the excess, stop age 40 (the under-50 group): {fmt(hl40)} years  (published under 50: {HL_PUB['u50']}; no interval retrieved)")
    out(f"  half-life of the excess, stop age 70 (the 70-and-over group): {fmt(hl70)} years  (published 70 and over: {HL_PUB['o70']}; no interval retrieved)")
    out(f"  aspirin death OR from year 5 (5 to 8 years): {d5:.3f}  (published {ASP_PUB['death5'][0]}, {ASP_PUB['death5'][1]}-{ASP_PUB['death5'][2]}) ; inside: {interval_ok(d5, *ASP_PUB['death5'][1:])}")
    out("  half-lives of C2 itself (f = 0, fixed lag), for reference only: stop 40 " + fmt(halflife(0.0, None, 40.0, 50.0)) + " ; stop 70 " + fmt(halflife(0.0, None, 70.0, 50.0)))
    out("  ordering check (published: shorter half-life for earlier stop): half-life(40) < half-life(70): " + str(bool(np.isfinite(hl70) and hl40 < hl70) if np.isfinite(hl40) else "not computable"))

    # ------------------------------------------------------------------ step 4a: identifiability
    out("\nIDENTIFIABILITY: profile of the loss in each extra number (the other number and c re-optimised at every point; calibration targets only)")
    prof_f = []
    for f in np.linspace(0.0, FMAX, 20):
        j = np.argmin(grid[np.argmin(np.abs(fs - f))])
        res = minimize(lambda x: loss(f, x[0], NQ_FIT) if KMIN <= x[0] <= KMAX else 1e9, [ks[j]], method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-7, "maxfev": 150})
        prof_f.append((f, float(res.x[0]), float(res.fun)))
    prof_k = []
    for k in np.exp(np.linspace(np.log(KMIN), np.log(KMAX), 20)):
        i = np.argmin(grid[:, np.argmin(np.abs(ks - k))])
        res = minimize(lambda x: loss(x[0], k, NQ_FIT) if 0 <= x[0] <= FMAX else 1e9, [fs[i]], method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-7, "maxfev": 150})
        prof_k.append((k, float(res.x[0]), float(res.fun)))
    Lmin = min([p[2] for p in prof_f] + [p[2] for p in prof_k] + [L_hat])
    out("  profile in f (kappa re-optimised): f, kappa*, loss - min")
    for f, k, v in prof_f:
        out(f"     f {f:.3f}  kappa* {k:7.3f}  loss - min " + (f"{v - Lmin:10.3f}" if v < 1e8 else "  not reachable (aspirin incidence OR 0.76 needs c < 0)"))
    out("  profile in kappa (f re-optimised): kappa, f*, loss - min")
    for k, f, v in prof_k:
        out(f"     kappa {k:7.3f}  f* {f:.3f}  loss - min {v - Lmin:10.3f}")
    thr = 3.84
    okf = [p for p in prof_f if p[2] - Lmin <= thr]
    okk = [p for p in prof_k if p[2] - Lmin <= thr]
    out(f"  points within {thr} of the minimum (the repository's 1-degree-of-freedom bar): f in [{min(p[0] for p in okf):.3f}, {max(p[0] for p in okf):.3f}] ({len(okf)} of 20); "
        f"kappa in [{min(p[0] for p in okk):.2f}, {max(p[0] for p in okk):.2f}] ({len(okk)} of 20)")
    flat_f, flat_k = len(okf) >= 10, len(okk) >= 10
    out(f"  rule: profile called flat in a number when at least half of its 20 grid points are within {thr} of the minimum. flat in f: {flat_f}; flat in kappa: {flat_k}")
    profile_flat = bool(flat_f or flat_k)

    # ------------------------------------------------------------------ step 4b: rival lagdist (kappa only) and the (b) check
    out("\nRIVAL lagdist (kappa only, f = 0; same calibration loss; aspirin c on the incidence OR as above)")
    fr, kr, Lr, _ = fit_grid(out, fixed_f=0.0)
    shr, cr, dr = cal_values(0.0, kr, NQ_FINAL)
    incr = asp_ratio(cr, 0.0, None, 3.0, WINDOW, True)
    Lr_final = sum(loss_parts(0.0, kr, NQ_FINAL))
    out(f"  rival best fit: kappa = {kr:.3f} ; loss {Lr_final:.3f} (depfrac {ls + la:.3f}) ; shares 1, 5, 10, 15: " + ", ".join(f"{x:.1f}" for x in shr) + f" ; aspirin multiplier exp(-c) {np.exp(-cr):.4f}, incidence OR {incr:.3f}, death OR {dr:.3f}")
    rin = [interval_ok(shr[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))] + [interval_ok(dr, *ASP_PUB["death"][1:])]
    out("  rival inside the intervals: shares 1, 5, 10, 15 and aspirin death OR: " + ", ".join(str(x) for x in rin))
    rival_equal = bool((Lr_final - (ls + la)) < 3.84) or (all(rin) and not reachable)
    out(f"  loss difference rival minus depfrac {Lr_final - (ls + la):.3f} (bar 3.84 for the one extra number f); rival reaches all calibration targets: {all(rin)}")
    out(f"  RIVAL FITS EQUALLY WELL (difference below 3.84): {rival_equal}")
    hlr40 = halflife(0.0, kr, 40.0, 50.0, nq=NQ_FINAL)
    hlr70 = halflife(0.0, kr, 70.0, 50.0, nq=NQ_FINAL)
    d5r = asp_ratio(cr, 0.0, kr, 5.0, WINDOW, False, NQ_FINAL)
    out(f"  rival held-out values, for comparison only (no choice is made from them): half-life stop 40 {fmt(hlr40)}, stop 70 {fmt(hlr70)}, aspirin death OR from year 5 {d5r:.3f}")
    out("  the second rival named in the design, lethal (kappa and a different second number), is not built in this script; whether depfrac and lethal are distinguishable on aspirin is not tested here")

    # (b) single f across smoking and aspirin
    out("\nCHECK (b): does one f serve smoking and aspirin?")
    fs_, ks_, Ls_, _ = fit_grid(out, smoking=True, aspirin=False)
    out(f"  smoking alone: best f {fs_:.4f}, kappa {ks_:.3f}, loss {Ls_:.3f}")
    rows = []
    for k in (1.0, 2.0, 3.0, 5.0, 10.0, 20.0, 40.0):
        def fa(f, k=k):
            c = c_of_f(f)
            return asp_ratio(c, f, k, 0.0, WINDOW, False) - ASP_PUB["death"][0] if np.isfinite(c) else float("nan")
        fgrid = np.linspace(0.0, FMAX, 20)
        vals = [fa(f) for f in fgrid]
        froot = float("nan")
        for a_, b_, va, vb in zip(fgrid[:-1], fgrid[1:], vals[:-1], vals[1:]):
            if np.isfinite(va) and np.isfinite(vb) and va * vb < 0:
                froot = brentq(fa, a_, b_)
                break
        rows.append((k, froot))
        out(f"  aspirin death OR overall = 0.85 at kappa {k:5.1f}: f = " + (f"{froot:.3f}" if np.isfinite(froot) else "no f in [0, 0.95] (or c not reachable)"))
    ratio_f = float("nan")
    near = [(abs(np.log(k) - np.log(ks_)), froot) for k, froot in rows if np.isfinite(froot)]
    if near:
        froot_near = min(near)[1]
        ratio_f = max(fs_, froot_near) / max(min(fs_, froot_near), 1e-9)
        out(f"  f from smoking alone {fs_:.3f}; f needed by aspirin at the nearest kappa {froot_near:.3f}; ratio {ratio_f:.2f} (a ratio above 2 means one f is unsupported)")
    else:
        out("  aspirin death OR 0.85 is not reached at any tested kappa for any f in [0, 0.95]: no common f")

    out("\nSUMMARY")
    out(f"  fitted: f {f_hat:.4f}, kappa {k_hat:.3f}; aspirin multiplier on g {np.exp(-c_hat):.4f}")
    out(f"  calibration: shares {', '.join(f'{x:.1f}' for x in sh)}; incidence OR {inc_hat:.3f}; death OR overall {d_hat:.3f}; reachable {reachable}")
    out(f"  held-out: half-life stop 40 {fmt(hl40)}; stop 70 {fmt(hl70)}; aspirin death OR from year 5 {d5:.3f}")
    out(f"  profile flat: {profile_flat}; rival (kappa only) fits equally: {rival_equal}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
