#!/usr/bin/env python3
"""G-T7 mechanism "regrate": regression of initiated clones when the promoter level falls (M-a) + a Gamma spread of lags (M-c).

    python3 -P sim/gt7_regrate.py --selftest              > results/gt7_regrate_selftest.txt
    python3 -P sim/gt7_regrate.py --calib-only            (development: calibration only, held-out never computed)
    python3 -P sim/gt7_regrate.py                         > results/gt7_regrate_log.txt

Deterministic model calculation; no data, no outcome (NHANES is never opened). Hypothesis generation only; no clinical claim.

Model. C2 of E17 with the fitted numbers of E21 (g 0.088, smoking multiplier on g 1.245 = exp(0.219), lag mean 5 y). Two extra free numbers:
  d in [0,1] per year : in a period where the promoter multiplier falls from m_old to m_new, net growth is
        g_eff = g0 * m_new - d * (m_old - m_new)_+ , constant in the period.
        former smoker after stopping: m_old 1.245, m_new 1 -> g_eff = 0.088 - 0.245 d ; aspirin: m_old 1, m_new exp(-c) ->
        g_eff = 0.088 exp(-c) - d (1 - exp(-c)).
  kappa in [1,40]     : lag from the first malignant cell to death ~ Gamma(shape kappa, mean 5 y); kappa = inf is the fixed lag of C2.
Two readings of "held constant in the period for the clones present" are coded:
  mode "period"  (PRIMARY, the literal use of piece() with roots(g_eff, rho) on the period): every clone alive in the period, including
                 clones initiated inside it, grows at g_eff;
  mode "present" (sensitivity, calibration only): only clones present at the start of the period get g_eff for that period; clones
                 initiated inside it grow at g0 * m_new; at the next period start they are "present" again.
The cumulative malignancy hazard H(x) is C2's closed form (cell_level_model.piece / roots) at lag 0; the death hazard is
Hd(T) = E_lag[ H(T - lag) ]; with kappa = inf this is exactly C2's Hcum(T, lag 5). Gamma lag by quadrature on N equal-probability nodes.
Share of the smoking excess = (RR former - 1) / (RR current - 1), same sex and covariates (they cancel), smoking from age 20.
Aspirin as in gt3_aspirin_prediction.py (ages 50-70 at randomisation, both sexes, window 8 y, incidence = lag 0).
"""
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize
from scipy.stats import gamma as gamma_dist

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402

TH0 = P.truth(0.088)
G0, RHO, GM_SMK = float(np.exp(TH0[2])), float(np.exp(TH0[3])), float(np.exp(TH0[9]))
LAG0, EPS, NQ = 5.0, 0.01, 400
START_AGE = 20.0
AGES = np.arange(50.0, 70.5, 1.0)
W = 8.0
PUB_SHARE = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
PUB_ASP = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
PUB_HALF = {"u50": 6.98, "o70": 12.99}
STOP_U50, STOP_O70 = 40.0, 70.0
D_START, KAPPA_START = 0.15, 3.0
D_RANGE, K_RANGE = (0.0, 1.0), (1.0, 40.0)
SIGMA_ASP_DEATH = (0.96 - 0.76) / 2 / 1.96


# ---------------------------------------------------------------- the model
def _nodes(kappa):
    """Lag nodes (equal probability) for Gamma(shape kappa, mean LAG0); kappa None or inf: one node at the fixed lag."""
    if kappa is None or not np.isfinite(kappa):
        return np.array([LAG0])
    return gamma_dist.ppf((np.arange(NQ) + 0.5) / NQ, a=kappa, scale=LAG0 / kappa)


def _pq(g):
    return C.roots(g, RHO)


def Hmal(x, s0, s1, gm, d, mode="period"):
    """Cumulative malignancy hazard at age x (lag 0; no sex or covariates). Periods read backwards: after s1, between s0 and s1 (promoter
    multiplier gm on g), before s0. Everything broadcasts."""
    x, s0, s1 = np.broadcast_arrays(np.asarray(x, float), np.asarray(s0, float), np.asarray(s1, float))
    Tl = np.maximum(x, 0.0)
    a = np.minimum(s0, Tl)
    b = np.maximum(np.minimum(s1, Tl), a)
    g_on_new = G0 * gm
    g_on_eff = G0 * gm - d * max(1.0 - gm, 0.0)       # fall at the start of the on-period (aspirin); none for smoking (gm > 1)
    g_post_new = G0
    g_post_eff = G0 - d * max(gm - 1.0, 0.0)          # fall at the end of the on-period (stopping); none if gm < 1
    if mode == "period":
        g_on_new, g_post_new = g_on_eff, g_post_eff
    tot = 0.0
    # post period (last in time): chain starts at z = 0
    i, _ = C.piece(np.zeros_like(Tl), Tl - b, *_pq(g_post_new))
    _, z = C.piece(np.zeros_like(Tl), Tl - b, *_pq(g_post_eff))
    tot = tot + i
    i, _ = C.piece(z, b - a, *_pq(g_on_new))
    _, z = C.piece(z, b - a, *_pq(g_on_eff))
    tot = tot + i
    i, _ = C.piece(z, a, *_pq(G0))
    return tot + i


def Hdeath(T, s0, s1, gm, d, kappa, mode="period"):
    """Cumulative death hazard at age T: Hmal averaged over the lag distribution (kappa inf: C2's fixed lag)."""
    T = np.asarray(T, float)
    l = _nodes(kappa)
    s0b, s1b = np.broadcast_arrays(np.asarray(s0, float), np.asarray(s1, float), T)[:2]
    return Hmal(T[..., None] - l, s0b[..., None], s1b[..., None], gm, d, mode).mean(axis=-1)


def death_hazard(T, s0, s1, gm, d, kappa, mode="period"):
    T = np.asarray(T, float)
    return (Hdeath(T + EPS, s0, s1, gm, d, kappa, mode) - Hdeath(T - EPS, s0, s1, gm, d, kappa, mode)) / (2 * EPS)


# ---------------------------------------------------------------- smoking: share of the excess remaining
def shares(stop, ks, d, kappa, mode="period"):
    """Share of the smoking excess remaining k years after stopping at `stop` (smoking from START_AGE); nan where RR current <= 1."""
    ks = np.asarray(ks, float)
    A = stop + ks
    never = death_hazard(A, np.inf, np.inf, GM_SMK, d, kappa, mode)
    cur = death_hazard(A, START_AGE, np.inf, GM_SMK, d, kappa, mode)
    form = death_hazard(A, START_AGE, stop, GM_SMK, d, kappa, mode)
    rc, rf = cur / never, form / never
    return np.where(rc > 1 + 1e-12, 100 * (rf - 1) / (rc - 1), np.nan)


GUARD_STOPS, GUARD_KS = (40.0, 50.0, 60.0, 70.0), np.arange(0.0, 30.5, 1.0)


def guard_min(d, kappa, mode="period"):
    """Smallest share (percent) over stop ages 40-70 and 0-30 years after stopping: below 0 means former below never smoker."""
    return min(float(np.nanmin(shares(s, GUARD_KS, d, kappa, mode))) for s in GUARD_STOPS)


def halflife(stop, d, kappa, mode="period", kmax=60.0):
    """Time (years after stopping) at which the share of the excess falls to 50 %; nan if it never does within kmax."""
    ks = np.arange(0.0, kmax + 0.01, 0.25)
    s = shares(stop, ks, d, kappa, mode) - 50.0
    idx = np.where((s[:-1] > 0) & (s[1:] <= 0))[0]
    if len(idx) == 0:
        return float("nan")
    i = idx[0]
    f = lambda k: float(shares(stop, np.array([k]), d, kappa, mode)[0]) - 50.0
    return brentq(f, ks[i], ks[i + 1], xtol=1e-10)


# ---------------------------------------------------------------- aspirin
def asp_cum(c, d, kappa, male, t, death, mode="period"):
    """Expected events up to t years after randomisation (treated: promoter multiplier exp(-c) from randomisation; control: none)."""
    out = {}
    for tr in (True, False):
        s0 = AGES if tr else np.full(len(AGES), np.inf)
        s1 = np.full(len(AGES), np.inf)
        gm = np.exp(-c) if tr else 1.0
        if death:
            H1, H0 = Hdeath(AGES + t, s0, s1, gm, d, kappa, mode), Hdeath(AGES, s0, s1, gm, d, kappa, mode)
        else:
            H1, H0 = Hmal(AGES + t, s0, s1, gm, d, mode), Hmal(AGES, s0, s1, gm, d, mode)
        w = np.exp(TH0[1] if male else TH0[0])
        out[tr] = w * (H1 - H0)
    return out


def asp_ratio(c, d, kappa, t_from, t_to, death, mode="period"):
    num = den = 0.0
    for male in (0, 1):
        a, b = asp_cum(c, d, kappa, male, t_to, death, mode), asp_cum(c, d, kappa, male, t_from, death, mode)
        num += (a[True] - b[True]).sum()
        den += (a[False] - b[False]).sum()
    return num / den


@lru_cache(maxsize=None)
def asp_calibrate(d, mode="period", target=0.76, cmax=4.5):
    """c such that the incidence OR from year 3 over the 8-year window equals `target`; nan if not reachable by c in (0, cmax]."""
    f = lambda c: asp_ratio(c, d, None, 3.0, W, False, mode) - target
    if f(1e-9) < 0 or f(cmax) > 0:
        return float("nan")
    return brentq(f, 1e-9, cmax, xtol=1e-12)


# ---------------------------------------------------------------- calibration loss
def calib_numbers(d, kappa, mode="period"):
    """Everything the calibration targets need, for given (d, kappa)."""
    sh = shares(50.0, [1, 5, 10, 15], d, kappa, mode)
    c = asp_calibrate(d, mode)
    if np.isnan(c):
        return {"share": sh, "c": c, "inc": float("nan"), "death": float("nan")}
    return {"share": sh, "c": c, "inc": asp_ratio(c, d, kappa, 3.0, W, False, mode),
            "death": asp_ratio(c, d, kappa, 0.0, W, True, mode)}


def loss_of(d, kappa, mode="period", guard=True):
    return _loss_cached(round(float(d), 12), None if kappa is None else round(float(kappa), 12), mode, guard)


@lru_cache(maxsize=None)
def _loss_cached(d, kappa, mode, guard):
    """Sum of squared standardised misses on the 4 shares and the aspirin death OR (sigma = half-width of the published interval / 1.96);
    the incidence OR is matched exactly by c. A share below 0 anywhere on the guard grid (biology failure) or an unreachable incidence
    OR makes the point infeasible (1e6)."""
    if not (D_RANGE[0] <= d <= D_RANGE[1]) or (kappa is not None and not (K_RANGE[0] <= kappa <= K_RANGE[1])):
        return 1e6
    r = calib_numbers(d, kappa, mode)
    if np.isnan(r["c"]) or np.any(np.isnan(r["share"])):
        return 1e6
    if guard:
        gmin = guard_min(d, kappa, mode)
        if gmin < 0:
            return 1e4 - 100.0 * gmin              # graded, so the optimiser can leave the infeasible side; always >= 1e4 = infeasible
    L = 0.0
    for v, (m, lo, hi) in zip(r["share"], PUB_SHARE.values()):
        L += ((v - m) / ((hi - lo) / 2 / 1.96)) ** 2
    L += ((r["death"] - PUB_ASP["death"][0]) / SIGMA_ASP_DEATH) ** 2
    return float(L)


def inside(r):
    ok = [lo <= v <= hi for v, (m, lo, hi) in zip(r["share"], PUB_SHARE.values())]
    ok.append(PUB_ASP["death"][1] <= r["death"] <= PUB_ASP["death"][2])
    ok.append(abs(r["inc"] - 0.76) < 1e-6)
    return ok


KGRID = np.array([1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 14, 20, 30, 40.0])
DGRID = np.round(np.arange(0.0, 1.0001, 0.025), 4)


def fit(mode="period", free=("d", "kappa"), fixed=None):
    """Deterministic grid + Nelder-Mead fit of the calibration loss. free: subset of ('d','kappa'); fixed: values for the others
    (kappa None = fixed lag). Returns (d, kappa, loss)."""
    fixed = fixed or {}
    def unpack(v):
        i, d, k = 0, fixed.get("d", 0.0), fixed.get("kappa", None)
        if "d" in free:
            d, i = v[i], i + 1
        if "kappa" in free:
            k = v[i]
        return float(d), (None if k is None else float(k))
    f = lambda v: loss_of(*unpack(v), mode=mode)
    dg = DGRID if "d" in free else [None]
    kg = KGRID if "kappa" in free else [None]
    cands = []
    for dd in dg:
        for kk in kg:
            v = [x for x, fl in ((dd, "d" in free), (kk, "kappa" in free)) if fl]
            cands.append((f(v), v))
    cands.sort(key=lambda t: t[0])
    starts = [cands[0][1], [x for x, fl in ((D_START, "d" in free), (KAPPA_START, "kappa" in free)) if fl]]
    best = None
    for s in starts:
        r = minimize(f, np.array(s, float), method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-9, "maxfev": 600})
        if best is None or r.fun < best.fun:
            best = r
    d, k = unpack(best.x)
    return d, k, float(best.fun)


# ---------------------------------------------------------------- self-test
def selftest():
    from scipy.integrate import solve_ivp
    import gt3_aspirin_prediction as G3
    ok = []

    def rep(name, passed, text):
        ok.append(bool(passed))
        print(f"selftest ({name}): {'PASS' if passed else 'FAIL'} ; {text}")

    # (a) extra numbers off (d = 0, kappa = inf) reproduce C2 to 1e-9, both modes
    rng_ages = np.array([35.0, 50.0, 62.5, 70.0, 83.0])
    worst = 0.0
    for mode in ("period", "present"):
        for s0, s1, one in ((np.inf, np.inf, 1.0), (20.0, np.inf, GM_SMK), (20.0, 50.0, GM_SMK), (55.0, np.inf, np.exp(-0.5)), (18.0, 41.0, GM_SMK)):
            th = TH0.copy()
            th[9] = np.log(one)
            D = {"s0": np.full(5, s0), "s1": np.full(5, s1), "male": np.zeros(5), "dose": np.zeros(5), "infl": np.zeros(5)}
            ref = C.Hcum(th, rng_ages, D, LAG0)
            mine = Hdeath(rng_ages, np.full(5, s0), np.full(5, s1), one, 0.0, None, mode)
            worst = max(worst, float(np.max(np.abs(mine / np.maximum(ref, 1e-300) - 1))))
            refh = C.hazard(th, rng_ages, D, LAG0) / np.exp(th[0])      # C.hazard carries exp(eta); here sex and covariates are dropped
            minh = death_hazard(rng_ages, np.full(5, s0), np.full(5, s1), one, 0.0, None, mode)
            worst = max(worst, float(np.max(np.abs(minh / refh - 1))))
    rep("a: d = 0, fixed lag = C2", worst < 1e-9, f"largest relative difference in Hcum and hazard over 5 histories x 5 ages x 2 modes {worst:.1e}")

    # (b) closed form with a NEGATIVE net growth period against the differential equation
    d_, gm_ = 0.4, GM_SMK
    s0_, s1_, x_ = 20.0, 50.0, 62.0
    geff = G0 - d_ * (gm_ - 1)
    per = [(x_ - s1_, _pq(geff)), (s1_ - s0_, _pq(G0 * gm_)), (s0_, _pq(G0))]
    z, tot = 0.0, 0.0
    for L, (p, q) in per:
        s = solve_ivp(lambda u, y: [(y[0] - p) * (y[0] - q), -y[0]], (0, L), [z, 0.0], rtol=1e-11, atol=1e-14)
        z, tot = s.y[0, -1], tot + s.y[1, -1]
    closed = float(Hmal(np.array([x_]), s0_, s1_, gm_, d_, "period")[0])
    rep("b: negative g_eff closed form = ODE", geff < 0 and abs(closed / tot - 1) < 1e-6, f"g_eff {geff:+.4f} ; closed {closed:.9e} ; ODE {tot:.9e} ; relative error {abs(closed / tot - 1):.1e}")

    # (c) mode "present" equals "period" for people with no fall (never, current, aspirin only has the on-period fall) and differs for former smokers
    n1 = np.max(np.abs(Hmal(rng_ages, np.inf, np.inf, 1.0, 0.3, "present") / Hmal(rng_ages, np.inf, np.inf, 1.0, 0.3, "period") - 1))
    n2 = np.max(np.abs(Hmal(rng_ages, 20.0, np.inf, GM_SMK, 0.3, "present") / Hmal(rng_ages, 20.0, np.inf, GM_SMK, 0.3, "period") - 1))
    n3 = np.max(np.abs(Hmal(np.array([70.0]), 20.0, 50.0, GM_SMK, 0.3, "present") / Hmal(np.array([70.0]), 20.0, 50.0, GM_SMK, 0.3, "period") - 1))
    rep("c: modes agree where no fall acts", n1 < 1e-12 and n2 < 1e-12 and n3 > 1e-3, f"never {n1:.1e} ; current {n2:.1e} ; former differs by {n3:.3f} (must be > 0.001)")

    # (d) limits
    s0 = shares(50.0, [0], 0.3, 3.0)[0]
    big = np.nanmax(np.abs(Hdeath(rng_ages, 20.0, 50.0, GM_SMK, 0.2, 1e6) / Hdeath(rng_ages, 20.0, 50.0, GM_SMK, 0.2, None) - 1))
    nodes = _nodes(3.0)
    qerr = abs(Hdeath(np.array([66.0]), 20.0, 50.0, GM_SMK, 0.1, 1.0)[0] / np.mean(Hmal(66.0 - gamma_dist.ppf((np.arange(8000) + 0.5) / 8000, a=1.0, scale=LAG0), 20.0, 50.0, GM_SMK, 0.1)) - 1)
    mono_d = [float(shares(50.0, [10], d, None)[0]) for d in (0.0, 0.05, 0.1, 0.2)]
    rep("d: limits", abs(s0 - 100) < 1e-9 and big < 1e-3 and abs(nodes.mean() / LAG0 - 1) < 2e-3 and qerr < 2e-3 and all(a > b for a, b in zip(mono_d, mono_d[1:])),
        f"share at k = 0 is {s0:.9f} (must be 100) ; kappa 1e6 vs fixed lag {big:.1e} ; node mean/5 - 1 {nodes.mean() / LAG0 - 1:+.1e} ; "
        f"quadrature N {NQ} vs 8000 at kappa 1 {qerr:.1e} ; share at 10 y falls with d: {[round(v, 1) for v in mono_d]}")

    # (e) calibration targets reproducible and equal to the gt3 script when the extra numbers are off
    c0 = asp_calibrate(0.0)
    c3 = G3.calibrate(0.76, 5.0, 8)
    inc = asp_ratio(c0, 0.0, None, 3.0, W, False)
    d5 = asp_ratio(c0, 0.0, None, 5.0, W, True)
    dall = asp_ratio(c0, 0.0, None, 0.0, W, True)
    g5, gall = G3.ratio(c3, 5.0, 5.0, 8.0), G3.ratio(c3, 5.0, 0.0, 8.0)
    rep("e: aspirin calibration = gt3 at d = 0", abs(c0 - c3) < 1e-6 and abs(inc - 0.76) < 1e-9 and abs(d5 - g5) < 1e-6 and abs(dall - gall) < 1e-6,
        f"c {c0:.6f} (gt3 {c3:.6f}) ; incidence OR {inc:.9f} ; death OR from year 5 {d5:.6f} (gt3 {g5:.6f}) ; overall {dall:.6f} (gt3 {gall:.6f})")
    c1 = asp_calibrate(0.15)
    inc1 = asp_ratio(c1, 0.15, 3.0, 3.0, W, False) if False else asp_ratio(c1, 0.15, None, 3.0, W, False)
    rep("e2: calibration at d = 0.15 reproduces the target", abs(inc1 - 0.76) < 1e-9, f"c {c1:.6f}, multiplier {np.exp(-c1):.4f}, incidence OR {inc1:.9f}")
    r0 = calib_numbers(0.0, None)
    sh_c2 = shares(50.0, [1, 5, 10, 15], 0.0, None)
    rep("f: smoking shares at d = 0, fixed lag = C2 values", abs(r0["share"][2] - 79.8) < 0.05 and abs(r0["share"][0] - 100) < 1e-9,
        f"shares at 1, 5, 10, 15 y {np.round(sh_c2, 1).tolist()} (G-T2 log: 100 at 1 y, 79.8 at 10 y)")
    r15 = calib_numbers(0.15, None)
    rep("g: loss is deterministic", loss_of(0.15, 3.0) == loss_of(0.15, 3.0), f"loss(0.15, 3) = {loss_of(0.15, 3.0):.4f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


# ---------------------------------------------------------------- main
def fmt_cal(r):
    return (f"shares at 1, 5, 10, 15 y {np.round(r['share'], 1).tolist()} (published 81.4, 57.2, 36.9, 26.7) ; aspirin multiplier exp(-c) {np.exp(-r['c']):.4f} (c {r['c']:.4f}) ; "
            f"incidence OR from year 3 {r['inc']:.4f} (0.76) ; death OR over 8 y {r['death']:.4f} (0.85, interval 0.76-0.96)")


def profile(d_free_fn, grid, which):
    """Profile of the calibration loss in one extra number (min over the other on a grid + refine)."""
    out = []
    for v in grid:
        if which == "d":
            f = lambda lk: loss_of(v, float(np.exp(lk)))
            lk = np.log(KGRID)
        else:
            f = lambda dd: loss_of(float(dd), v)
        if which == "d":
            vals = [f(x) for x in lk]
            i = int(np.argmin(vals))
            lo, hi = lk[max(i - 1, 0)], lk[min(i + 1, len(lk) - 1)]
            from scipy.optimize import minimize_scalar
            r = minimize_scalar(f, bounds=(lo, hi), method="bounded", options={"xatol": 1e-4})
            out.append(min(r.fun, min(vals)))
        else:
            vals = [f(x) for x in DGRID]
            i = int(np.argmin(vals))
            lo, hi = DGRID[max(i - 1, 0)], DGRID[min(i + 1, len(DGRID) - 1)]
            from scipy.optimize import minimize_scalar
            r = minimize_scalar(f, bounds=(lo, hi), method="bounded", options={"xatol": 1e-5})
            out.append(min(r.fun, min(vals)))
    return np.array(out)


def main(calib_only=False):
    print("G-T7 MECHANISM regrate — REGRESSION OF INITIATED CLONES AFTER A FALL OF THE PROMOTER (M-a) + A GAMMA SPREAD OF LAGS (M-c)")
    print("  deterministic model calculation; no data, no outcome; hypothesis generation only; no clinical claim, no advice")
    print(f"  base: g {G0:.4f}, smoking multiplier on g {GM_SMK:.4f}, rho {RHO:.3g}, lag mean {LAG0:.0f} y, smoking from {START_AGE:.0f}, stop age 50 for the calibration shares")
    print("  extra numbers: d in [0,1] (regression per year), kappa in [1,40] (Gamma shape of the lag); start d 0.15, kappa 3")
    print("  loss = sum of squared misses on the 4 shares and the aspirin death OR (sigma = published half-width / 1.96); aspirin incidence OR 0.76 from year 3 is matched exactly by c")
    print("  guard: a share below 0 (former below never smoker) at any stop age 40-70, 0-30 years after stopping makes the point infeasible")

    print("\nCALIBRATION FIT (calibration targets only; the held-out quantities are not computed at this point)")
    print(f"  C2 as it stands (d 0, fixed lag): {fmt_cal(calib_numbers(0.0, None))}")
    d, k, L = fit("period")
    fz = (d, k)
    r = calib_numbers(d, k)
    ok = inside(r)
    print(f"  regrate (mode period, PRIMARY): d = {d:.4f} per year, kappa = {k:.3f}  [loss {L:.3f}]")
    print(f"    {fmt_cal(r)}")
    print(f"    inside the published interval: share 1 y {ok[0]}, 5 y {ok[1]}, 10 y {ok[2]}, 15 y {ok[3]} ; aspirin death OR {ok[4]} ; incidence OR (matched) {ok[5]}")
    print(f"    guard: smallest share on the guard grid {guard_min(d, k):.2f} % ; g_eff after stopping {G0 - d * (GM_SMK - 1):+.4f} ; g_eff on aspirin {G0 * np.exp(-r['c']) - d * (1 - np.exp(-r['c'])):+.4f} (never smoker g {G0:.4f})")
    reachable = all(ok) and L < 1e4
    # unconstrained (guard off) for the record
    dg, kg = None, None
    try:
        dgl, kgl, Lg = fit_noguard()
        rg = calib_numbers(dgl, kgl)
        print(f"  for the record, guard switched off: d = {dgl:.4f}, kappa = {kgl:.3f}, loss {Lg:.3f}, smallest share {guard_min(dgl, kgl):.2f} % ; {fmt_cal(rg)}")
    except Exception as e:  # pragma: no cover
        print(f"  guard-off fit failed: {e}")

    print("\nRIVALS (same loss, same calibration targets)")
    dl, kl, Ll = fit("period", free=("kappa",), fixed={"d": 0.0})
    rl = calib_numbers(0.0, kl)
    okl = inside(rl)
    print(f"  rival 1 lagdist (kappa only, d 0): kappa = {kl:.3f} [loss {Ll:.3f}] ; {fmt_cal(rl)}")
    print(f"    inside intervals: {okl[:5]} (aspirin incidence matched by c)")
    dp, _, Lp = fit("period", free=("d",), fixed={"kappa": None})
    rp = calib_numbers(dp, None)
    okp = inside(rp)
    print(f"  rival 2 post-stop growth drop, fixed lag (g_post = g0 - {dp * (GM_SMK - 1):.4f}, i.e. d {dp:.4f} in the d x 0.245 scaling): [loss {Lp:.3f}] ; {fmt_cal(rp)}")
    print(f"    inside intervals: {okp[:5]}")
    bar = 3.84
    eq1, eq2 = Ll <= L + bar, Lp <= L + bar
    print(f"  rule: a rival matches equally if its loss is within {bar} of regrate's loss (regrate has one number more) ; lagdist {'matches' if eq1 else 'does NOT match'} (excess {Ll - L:+.2f}) ; "
          f"post-stop drop {'matches' if eq2 else 'does NOT match'} (excess {Lp - L:+.2f})")
    rival_equal = bool(eq1 or eq2)

    print("\nSENSITIVITY, calibration only (mode present: only clones present at the fall regress; its held-out numbers are not computed)")
    dB, kB, LB = fit("present")
    rB = calib_numbers(dB, kB, "present")
    print(f"  d = {dB:.4f}, kappa = {kB:.3f} [loss {LB:.3f}] ; {fmt_cal(rB)}")
    print(f"    inside the published interval: {inside(rB)} ; smallest share on the guard grid {guard_min(dB, kB, 'present'):.2f} %")

    print("\nIDENTIFIABILITY (profile of the loss; flat = the set within +3.84 of the minimum covers at least half of the allowed range of that number)")
    dgr = np.round(np.arange(0.0, 1.0001, 0.05), 3)
    kgr = np.array([1, 1.5, 2, 3, 4, 6, 8, 12, 20, 30, 40.0])
    pd_ = profile(None, dgr, "d")
    pk_ = profile(None, kgr, "kappa")
    flat = {}
    for name, grid, pr, rng in (("d", dgr, pd_, D_RANGE), ("kappa", kgr, pk_, K_RANGE)):
        mn = np.nanmin(np.where(pr < 1e4, pr, np.nan))
        inside_set = grid[(pr < 1e4) & (pr <= mn + 3.84)]
        span = (inside_set.max() - inside_set.min()) / (rng[1] - rng[0]) if len(inside_set) else 0.0
        flat[name] = bool(span >= 0.5)
        print(f"  profile in {name}: " + " ; ".join(f"{g:g}: {('infeasible' if v >= 1e4 else f'{v:.1f}')}" for g, v in zip(grid, pr)))
        print(f"    minimum {mn:.2f}; set within +3.84 spans {span:.2f} of the allowed range of {name} -> {'FLAT' if flat[name] else 'not flat'}")
    # d and c correlation for aspirin
    print("  aspirin: calibrated c against d (the incidence OR 0.76 held): " + " ; ".join(f"d {dd:.2f}: c {asp_calibrate(dd):.3f}" for dd in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.5)))
    profile_flat = bool(flat["d"] or flat["kappa"])

    print("\n" + "=" * 100)
    print(f"FROZEN FIT (written before any held-out quantity is computed): d = {fz[0]:.4f}, kappa = {fz[1]:.3f}, calibrated aspirin multiplier exp(-c) = {np.exp(-r['c']):.4f}")
    print(f"FROZEN CALIBRATION VALUES: share 1 y {r['share'][0]:.1f}, 5 y {r['share'][1]:.1f}, 10 y {r['share'][2]:.1f}, 15 y {r['share'][3]:.1f} ; incidence OR {r['inc']:.4f} ; death OR over 8 y {r['death']:.4f}")
    print("=" * 100)
    sys.stdout.flush()
    result = {"fit": fz, "cal": r, "reachable": reachable, "profile_flat": profile_flat, "rival_equal": rival_equal}
    if calib_only:
        print("(calibration only: held-out quantities not computed)")
        return result

    print("\nHELD-OUT QUANTITIES (computed once, with the frozen fit)")
    h50, h70 = halflife(STOP_U50, d, k), halflife(STOP_O70, d, k)
    c = r["c"]
    d5 = asp_ratio(c, d, k, 5.0, W, True)
    lo, hi = PUB_ASP["death5"][1:]
    print(f"  half-life of the excess (time to 50 % of the excess, smoking from 20): stop age 40 (under 50 group) {h50:.2f} y (published 6.98) ; stop age 70 (70 and over) {h70:.2f} y (published 12.99)")
    print("    (published half-life intervals for the two age groups: not found in this repository; a pass uses 'inside the published interval' where one exists, otherwise the model value is reported and the pass is UNDECIDED on that target)")
    print(f"  aspirin cancer-death OR from year 5 over the 8-year window: {d5:.4f} (published 0.63, interval {lo}-{hi}) -> {'inside' if lo <= d5 <= hi else 'OUTSIDE'}")
    print(f"  ratio of the model half-lives o70 / u50: {h70 / h50 if h50 == h50 and h70 == h70 else float('nan'):.2f} (published 12.99 / 6.98 = 1.86)")
    print("  half-life at the other stop ages, for the record: " + " ; ".join(f"stop {s:.0f}: {halflife(s, d, k):.2f} y" for s in (50.0, 60.0)))
    gm = guard_min(d, k)
    print(f"  guard on the frozen fit: smallest share {gm:.2f} % (stop ages 40-70, 0-30 y) -> {'no failure of the biology' if gm >= 0 else 'FAILURE OF THE BIOLOGY (former below never smoker)'}")
    result.update(h50=h50, h70=h70, d5=d5)
    print("\nREADING (model structure only): the held-out comparison above is arithmetic against published numbers; the pass rule is applied by the judge, not here.")
    return result


def fit_noguard():
    f = lambda v: loss_of(float(v[0]), float(v[1]), guard=False)
    best = None
    for dd in DGRID:
        for kk in KGRID:
            val = f([dd, kk])
            if best is None or val < best[0]:
                best = (val, [dd, kk])
    r = minimize(f, np.array(best[1], float), method="Nelder-Mead", options={"xatol": 1e-6, "fatol": 1e-9, "maxfev": 600})
    return float(r.x[0]), float(r.x[1]), float(r.fun)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    main(calib_only="--calib-only" in sys.argv)
