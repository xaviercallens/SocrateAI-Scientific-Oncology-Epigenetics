#!/usr/bin/env python3
"""G-T7, mechanism "recolonise": after the exposure stops, healthy cells slowly replace exposure-expanded clones (graded clone-level clearance).

    python3 -P sim/gt7_recolonise.py --selftest > results/gt7_recolonise_selftest.txt
    python3 -P sim/gt7_recolonise.py            > results/gt7_recolonise_log.txt

Deterministic; no data and no outcome are read (model calculations). Hypothesis generation only; no clinical claim; not advice.
That clones of healthy epithelium can replace damaged ones after quitting is a reading to be sourced: no reference has been retrieved for it and none is claimed.

Model: C2 of E17 (sim/cell_level_model.py) with the E21 numbers (g 0.088, smoking multiplier 1.245 on g, latency mean 5 y), plus two extra numbers.
  psi    in [0.05, 0.95]  : fraction of the clones present at withdrawal that can eventually be cleared.
  lambda in [0.02, 2] /y  : clearance rate; the removed fraction of the clones present at withdrawal is psi (1 - exp(-lambda t)) at time t after withdrawal.
Clone level (not cell thinning): in the Poisson cluster form of C2, H(T) = integral of r(s) P(s,T) ds, P(s,T) = probability that a clone started at s has produced a
malignant cell by T (closed form, C.piece). Split the initiations at the withdrawal age w: OLD(T) = part from clones started before w, NEW(T) = part started after w.
Each OLD clone carries a Bernoulli(psi) 'clearable' mark; a clearable clone vanishes at w + Exp(lambda) and then produces nothing more. Hence
    Hm(T) = NEW(T) + (1 - psi) OLD(T) + psi * E_tau[ OLD(min(T, w + tau)) ]            (T > w; unchanged for T <= w)
          = NEW(T) + (1 - psi) OLD(T) + psi * ( OLD(w) + integral_w^T exp(-lambda (u - w)) dOLD(u) ),
the second line being the 'extra factor exp(-lambda t) on the contribution to the malignancy hazard' of the clearable part. Clones started after w are never cleared; never
smokers, continuing smokers and untreated controls are not touched (w = infinity). lambda = infinity is instant removal (clone-level 'depfrac-lite').
Lag from the first malignant cell to death: exponential, mean 5 y, fixed (not a free number) -> Hd(T) = E_U[Hm(T - U)], computed with the exact first-order filter
dHd/dT = mu (Hm - Hd), mu = 1/5, so the death rate is mu (Hm - Hd). lag = 'fixed' (5 y, exactly C2 when psi = 0) is kept for the self-test.
Numerics: Hm on a 0.05 y grid of horizons (OLD and NEW closed form at every grid point; Stieltjes integral with exact cell averages of exp(-lambda x));
checked against independent quadrature (scipy quad, derivative-free form with the clone-level expectation) in --selftest.
Aspirin: exp(-c) on g from randomisation (th[9] = -c, period start = randomisation age) AND the same psi and lambda applied to the clones present at randomisation;
c is solved on the incidence OR 0.76 (lag 0, window year 3 to 8) for every (psi, lambda), c >= 0.

Targets fixed in program/TREATMENT-GOAL.md section 9 (never edited here). Calibration: share of the smoking excess remaining 1, 5, 10, 15 y after stopping (stop age 50,
smoking from 20), aspirin incidence OR 0.76 (by construction through c) and aspirin cancer-death OR 0.85 over 8 y. Held out: half-life of the excess for stop 40 and 70,
aspirin death OR from year 5. Fit frozen and printed before the held-out block.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import gt3_aspirin_prediction as G3   # noqa: E402

TH0 = P.truth(0.088)
LAGMEAN = C.LAG                       # 5 years
MU = 1.0 / LAGMEAN
EPS = C.EPS
START_AGE = 20.0
H = 0.05
PSI_LO, PSI_HI = 0.05, 0.95
LAM_LO, LAM_HI = 0.02, 2.0
WINDOW = 8
CAL_STOP = 50.0
INF = float("inf")
AGES = G3.AGES                        # 50..70, as gt3

SHARE_PUB = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
ASP_PUB = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
HL_PUB = {"u50": 6.98, "o70": 12.99}
HL_BAND = {"u50": (4.886, 9.074), "o70": (9.093, 16.887)}   # +-30 % declared by the workflow (not published intervals; not part of the fixed pass rule)
SD = {k: (v[2] - v[1]) / 3.92 for k, v in SHARE_PUB.items()}
SD_A = (ASP_PUB["death"][2] - ASP_PUB["death"][1]) / 3.92


# ----------------------------------------------------------------------------- closed-form pieces
def old_new(th, v, s0, s1, mode):
    """OLD and NEW parts of the cumulative malignancy hazard (lag 0) at horizons v (1-d) for persons (s0, s1) (1-d), shape (n, len(v)).
    mode 'stop': withdrawal at s1, OLD = clones started before s1; mode 'start': withdrawal at s0, OLD = clones started before s0."""
    g, rho = np.exp(th[2]), np.exp(th[3])
    p0, q0 = C.roots(g, rho)
    ps, qs = C.roots(g * np.exp(th[9]), rho * np.exp(th[10]))
    T = np.asarray(v, float)[None, :]
    a = np.minimum(np.asarray(s0, float)[:, None], T)
    b = np.maximum(np.minimum(np.asarray(s1, float)[:, None], T), a)
    i3, z = C.piece(np.zeros_like(T + a), T - b, p0, q0)
    i2, z = C.piece(z, b - a, ps, qs)
    i1, z = C.piece(z, a, p0, q0)
    e1 = np.exp(th[8])
    if mode == "stop":
        return i1 + e1 * i2, i3
    return i1, e1 * i2 + i3


def weights(lam, jw, J, h=H):
    """Cell averages of exp(-lam x), x = time since withdrawal, for the cells k = jw .. J-1 (cell k spans grid points k, k+1)."""
    k = np.arange(jw, J)
    if lam == INF:
        return np.zeros(len(k))
    x0 = (k - jw) * h
    return (np.exp(-lam * x0) - np.exp(-lam * (x0 + h))) / (lam * h)


def hm_grid(th, s0, s1, mode, psi, lam, Tmax, h=H):
    """Cumulative malignancy hazard with the clone clearance, at horizons 0, h, 2h .. (Tmax): shape (n, J+1). psi = 0 or no finite withdrawal: plain C2."""
    s0 = np.atleast_1d(np.asarray(s0, float))
    s1 = np.atleast_1d(np.asarray(s1, float))
    J = int(round(Tmax / h))
    v = np.arange(J + 1) * h
    old, new = old_new(th, v, s0, s1, mode)
    out = old + new
    if psi <= 0:
        return out
    wv = s1 if mode == "stop" else s0
    for i in range(len(wv)):
        if not np.isfinite(wv[i]):
            continue
        jw = int(round(wv[i] / h))
        assert abs(jw * h - wv[i]) < 1e-9, "withdrawal age must sit on the grid"
        if jw >= J:
            continue
        dO = np.diff(old[i])                                  # length J
        wk = weights(lam, jw, J, h)
        K = old[i, jw] + np.concatenate(([0.0], np.cumsum(wk * dO[jw:])))   # K at grid points jw .. J
        out[i, jw + 1:] = new[i, jw + 1:] + (1.0 - psi) * old[i, jw + 1:] + psi * K[1:]
    return out


def hd_grid(Hm, lag, h=H):
    """Cumulative death hazard on the grid. lag 'exp': exact filter for piecewise-linear Hm; lag 'fixed': Hm shifted by 5 y (exactly C2)."""
    if lag == "fixed":
        L = int(round(LAGMEAN / h))
        out = np.zeros_like(Hm)
        out[:, L:] = Hm[:, :-L]
        return out
    e = np.exp(-MU * h)
    c1 = h - (1.0 - e) / MU
    out = np.zeros_like(Hm)
    slope = np.diff(Hm, axis=1) / h
    for j in range(Hm.shape[1] - 1):
        out[:, j + 1] = e * out[:, j] + Hm[:, j] * (1.0 - e) + slope[:, j] * c1
    return out


def death_rate(Hm, Hd, lag, h=H):
    """Death rate on the grid (without sex and covariates). exp lag: mu (Hm - Hd) (exact); fixed lag: central difference over +-h (end points nan)."""
    if lag == "exp":
        return MU * (Hm - Hd)
    r = np.full_like(Hd, np.nan)
    r[:, 1:-1] = (Hd[:, 2:] - Hd[:, :-2]) / (2 * h)
    return r


# ----------------------------------------------------------------------------- smoking
def share_curve(psi, lam, stop, ks, lag="exp", h=H, th=TH0):
    """Share of the excess remaining (percent) = (RR former - 1) / (RR current - 1) at stop + k, smoking from 20."""
    ks = np.atleast_1d(np.asarray(ks, float))
    Tmax = stop + float(ks.max()) + 2 * h
    s0 = np.array([INF, START_AGE, START_AGE])
    s1 = np.array([INF, INF, stop])
    Hm = hm_grid(th, s0, s1, "stop", psi, lam, Tmax, h)
    Hd = hd_grid(Hm, lag, h)
    r = death_rate(Hm, Hd, lag, h)
    idx = np.rint((stop + ks) / h).astype(int)
    assert np.all(np.abs(idx * h - (stop + ks)) < 1e-9)
    never, cur, form = r[0, idx], r[1, idx], r[2, idx]
    with np.errstate(divide="ignore", invalid="ignore"):
        return 100.0 * (form / never - 1.0) / (cur / never - 1.0)


def halflife(psi, lam, stop, kmax=50.0, step=0.25, lag="exp", h=H):
    """Years after stopping at which the share first falls to 50 %; nan if not within kmax years."""
    ks = np.arange(0.0, kmax + step / 2, step)
    sh = share_curve(psi, lam, stop, ks, lag, h)
    below = np.where(sh <= 50.0)[0]
    if len(below) == 0:
        return float("nan")
    i = below[0]
    if i == 0:
        return 0.0
    return float(ks[i - 1] + step * (sh[i - 1] - 50.0) / (sh[i - 1] - sh[i]))


# ----------------------------------------------------------------------------- aspirin
_CTRL = {}


def asp_grids(c, psi, lam, lag="exp", h=H, th0=TH0):
    """Hm and Hd on the grid for the 21 randomisation ages, treated (g x exp(-c) and clearance from randomisation) and control."""
    Tmax = float(AGES[-1]) + WINDOW + 2 * h
    key = (lag, h)
    if key not in _CTRL:
        Hm = hm_grid(th0, np.full(len(AGES), INF), np.full(len(AGES), INF), "start", 0.0, 1.0, Tmax, h)
        _CTRL[key] = (Hm, hd_grid(Hm, lag, h))
    th = th0.copy()
    th[9] = -c
    Hmt = hm_grid(th, AGES, np.full(len(AGES), INF), "start", psi, lam, Tmax, h)
    return (Hmt, hd_grid(Hmt, lag, h)), _CTRL[key]


def asp_ratio(c, psi, lam, t_from, t_to, kind, lag="exp", h=H):
    """Treated / control expected events between t_from and t_to years after randomisation, kind 'inc' (lag 0) or 'death'; both sexes, ages 50-70."""
    (Hmt, Hdt), (Hmc, Hdc) = asp_grids(c, psi, lam, lag, h)
    X, Y = (Hmt, Hmc) if kind == "inc" else (Hdt, Hdc)
    i0 = np.rint((AGES + t_from) / h).astype(int)
    i1 = np.rint((AGES + t_to) / h).astype(int)
    r = np.arange(len(AGES))
    num = den = 0.0
    for male in (0.0, 1.0):
        w = np.exp(TH0[1] if male == 1.0 else TH0[0])
        num += w * np.sum(X[r, i1] - X[r, i0])
        den += w * np.sum(Y[r, i1] - Y[r, i0])
    return num / den


def calibrate_c(psi, lam, target=0.76, lag="exp", h=H):
    """c >= 0 such that the incidence OR (lag 0, year 3 to 8) equals target. Returns (c, or_at_c0): c is nan when c = 0 already gives an OR below target."""
    f = lambda c: asp_ratio(c, psi, lam, 3.0, float(WINDOW), "inc", lag, h) - target
    f0 = f(1e-9)
    if f0 < 0:
        return float("nan"), f0 + target
    return (brentq(f, 1e-9, 4.5, xtol=1e-12) if f(4.5) < 0 else float("nan")), f0 + target


_CC = {}


def c_of(psi, lam):
    k = (round(float(psi), 10), round(float(lam), 10) if lam != INF else INF)
    if k not in _CC:
        _CC[k] = calibrate_c(psi, lam)
    return _CC[k]


# ----------------------------------------------------------------------------- loss on the calibration targets
KS_FIT = np.array([1.0, 5.0, 10.0, 15.0])
KS_GUARD = np.arange(0.0, 31.0, 1.0)


def cal_values(psi, lam):
    sh = share_curve(psi, lam, CAL_STOP, KS_FIT)
    c, or0 = c_of(psi, lam)
    d = asp_ratio(c, psi, lam, 0.0, float(WINDOW), "death") if np.isfinite(c) else float("nan")
    return sh, c, d, or0


def loss_parts(psi, lam):
    sh, c, d, or0 = cal_values(psi, lam)
    ls = sum(((sh[i] - SHARE_PUB[k][0]) / SD[k]) ** 2 for i, k in enumerate((1, 5, 10, 15)))
    la = ((d - ASP_PUB["death"][0]) / SD_A) ** 2 if np.isfinite(d) else float("nan")
    return ls, la, or0


def guard_ok(psi, lam, stop=CAL_STOP):
    return bool(np.min(share_curve(psi, lam, stop, KS_GUARD)) >= -1e-6)


def loss(psi, lam, aspirin=True):
    """Calibration loss: squared standardised deviations (sd = published interval width / 3.92) on the 4 shares and the aspirin death OR.
    Infeasible points (no c >= 0 reaches incidence OR 0.76, or a share below 0) get a large graded penalty so that the search can find its way back."""
    if not (np.isfinite(psi) and 0.0 <= psi <= 1.0 and (lam == INF or lam > 0)):
        return 1e9
    if not aspirin:
        ls = sum(((v_ - SHARE_PUB[k][0]) / SD[k]) ** 2 for v_, k in zip(share_curve(psi, lam, CAL_STOP, KS_FIT), (1, 5, 10, 15)))
        mn = float(np.min(share_curve(psi, lam, CAL_STOP, KS_GUARD)))
        return ls if mn >= -1e-6 else 1e4 + 1e3 * (-mn)
    ls, la, or0 = loss_parts(psi, lam)
    if not np.isfinite(la):
        return 1e4 + 1e5 * max(ASP_PUB["inc3"][0] - or0, 0.0)
    mn = float(np.min(share_curve(psi, lam, CAL_STOP, KS_GUARD)))
    if mn < -1e-6:
        return 1e4 + 1e3 * (-mn)
    return ls + la


# ----------------------------------------------------------------------------- independent quadrature (self-test only; scalar, no grid)
def old_new_scalar(th, T, s0, s1, mode):
    o, n = old_new(th, np.array([T], float), np.array([s0], float), np.array([s1], float), mode)
    return float(o[0, 0]), float(n[0, 0])


def hm_quad(th, T, s0, s1, mode, psi, lam):
    """Hm(T) from the clone-level definition: E_tau[OLD(min(T, w + tau))] by quadrature over tau (derivative-free; no grid, no integration by parts)."""
    o, n = old_new_scalar(th, T, s0, s1, mode)
    w = s1 if mode == "stop" else s0
    if psi <= 0 or not np.isfinite(w) or T <= w:
        return o + n
    if lam == INF:
        E = old_new_scalar(th, w, s0, s1, mode)[0]
    else:
        f = lambda u: lam * np.exp(-lam * (u - w)) * old_new_scalar(th, u, s0, s1, mode)[0]
        E = quad(f, w, T, epsabs=1e-13, epsrel=1e-11, limit=200)[0] + np.exp(-lam * (T - w)) * o
    return n + (1 - psi) * o + psi * E


def hm_quantile(th, T, s0, s1, mode, psi, lam, nq=4000):
    """Same by the deterministic midpoint rule on the exponential quantiles of tau (the clone-level definition, sampled)."""
    o, n = old_new_scalar(th, T, s0, s1, mode)
    w = s1 if mode == "stop" else s0
    if psi <= 0 or not np.isfinite(w) or T <= w:
        return o + n
    tau = -np.log(1.0 - (np.arange(nq) + 0.5) / nq) / lam
    u = np.minimum(T, w + tau)
    oo, _ = old_new(th, u, np.array([s0], float), np.array([s1], float), mode)
    return n + (1 - psi) * o + psi * float(oo[0].mean())


def hd_quad(th, T, s0, s1, mode, psi, lam):
    """Death cumulative hazard = integral of mu exp(-mu u) Hm(T - u) du, by nested quadrature."""
    w = s1 if mode == "stop" else s0
    pts = [T - w] if (np.isfinite(w) and 0 < T - w < T) else None
    f = lambda u: MU * np.exp(-MU * u) * hm_quad(th, T - u, s0, s1, mode, psi, lam)
    return quad(f, 0.0, T, points=pts, epsabs=1e-12, epsrel=1e-9, limit=200)[0]


# ----------------------------------------------------------------------------- self-test
def selftest():
    ok = {}
    pr = lambda s: print(s, flush=True)
    th = TH0.copy()
    th[10] = 0.15
    th[8] = 0.2
    s0 = np.array([20.0, 20.0, 18.0, INF, 30.0, 25.0])
    s1 = np.array([40.0, INF, 50.0, INF, 55.0, 60.0])
    Tmax = 95.0
    v = np.arange(int(round(Tmax / H)) + 1) * H
    # (a) psi = 0, fixed lag: exactly C2 (cumulative, to 1e-9)
    n = len(s0)
    D = {"s0": s0, "s1": s1, "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    e = 0.0
    for mode in ("stop", "start"):
        Hm = hm_grid(th, s0, s1, mode, 0.0, 0.5, Tmax)
        Hd = hd_grid(Hm, "fixed")
        for j in (150, 400, 900, 1300, 1700, 1900):
            Dj = D
            ref = C.Hcum(th, np.full(n, v[j]), Dj, 5.0)
            m = ref > 0
            e = max(e, np.max(np.abs(Hd[m, j] / ref[m] - 1)))
    ok["a_psi0_equals_C2"] = bool(e < 1e-9)
    pr(f"selftest (a): psi = 0, fixed lag: max relative difference of the grid cumulative death hazard to C.Hcum (6 profiles, both modes, 6 ages) = {e:.2e}   (limit 1e-9)")
    # (a2) psi = 0, fixed lag: share at stop 50 against gt2_prediction (C2 itself)
    import gt2_prediction as G2
    e2 = 0.0
    for k in (1, 5, 10, 15):
        f_, c_ = G2.rr(TH0, 50.0 + k, 50.0, 5.0)
        e2 = max(e2, abs(share_curve(0.0, 1.0, 50.0, [k], "fixed")[0] - 100 * (f_ - 1) / (c_ - 1)))
    ok["a2_share_equals_gt2"] = bool(e2 < 1e-1)
    pr(f"selftest (a2): share remaining at stop 50, psi = 0, fixed lag, against sim/gt2_prediction.py rr(): max difference {e2:.2e} percentage points (limit 1e-1: the grid central difference over +-0.05 y against C2's +-0.01 y; this fixed-lag rate path is a reference path only, the model uses the exact filter rate)")
    # (a3) aspirin psi = 0 fixed lag against gt3
    cc = G3.calibrate(0.76, 5.0, 8)
    c_me, _ = calibrate_c(0.0, 1.0, 0.76, "fixed")
    e3 = max(abs(asp_ratio(cc, 0.0, 1.0, 0.0, 8.0, "death", "fixed") - G3.ratio(cc, 5.0, 0.0, 8.0)),
             abs(asp_ratio(cc, 0.0, 1.0, 5.0, 8.0, "death", "fixed") - G3.ratio(cc, 5.0, 5.0, 8.0)),
             abs(asp_ratio(cc, 0.0, 1.0, 3.0, 8.0, "inc", "fixed") - G3.ratio(cc, 0.0, 3.0, 8.0)))
    ok["a3_aspirin_equals_gt3"] = bool(e3 < 1e-9 and abs(c_me - cc) < 1e-9)
    pr(f"selftest (a3): aspirin ratios, psi = 0, fixed lag, against sim/gt3_aspirin_prediction.py: max difference {e3:.2e}; c {c_me:.9f} against gt3 {cc:.9f}")
    # (b) exponential lag, psi = 0: grid filter against nested quadrature of the closed form
    eb = 0.0
    for (T, a_, b_, mode) in ((62.0, 20.0, 50.0, "stop"), (70.0, 20.0, INF, "stop"), (65.0, INF, INF, "stop"), (66.0, 55.0, INF, "start")):
        Hm = hm_grid(TH0, [a_], [b_], mode, 0.0, 1.0, Tmax)
        Hd = hd_grid(Hm, "exp")
        j = int(round(T / H))
        q = hd_quad(TH0, T, a_, b_, mode, 0.0, 1.0)
        eb = max(eb, abs(Hd[0, j] / q - 1))
    ok["b_explag_psi0_vs_quad"] = bool(eb < 1e-5)
    pr(f"selftest (b): exponential lag, psi = 0: grid filter against nested quadrature of C2, 4 cases (smoker, former, never, treated): max relative difference {eb:.2e}   (limit 1e-5)")
    # (c) the clearance: closed-form grid (integration by parts, exact cell weights) against the clone-level definition by quadrature over tau and by quantiles
    ec = eq = 0.0
    cases = [(60.0, 20.0, 50.0, "stop", 0.7, 0.3), (75.0, 20.0, 50.0, "stop", 0.9, 1.7), (58.0, 20.0, 40.0, "stop", 0.4, 0.05),
             (70.0, 60.0, INF, "start", 0.8, 0.5), (66.0, 55.0, INF, "start", 0.5, 2.0), (64.0, 20.0, 50.0, "stop", 0.6, INF)]
    for (T, a_, b_, mode, psi, lam) in cases:
        thc = TH0.copy()
        if mode == "start":
            thc[9] = -0.3
        Hm = hm_grid(thc, [a_], [b_], mode, psi, lam, Tmax)
        j = int(round(T / H))
        q = hm_quad(thc, T, a_, b_, mode, psi, lam)
        ec = max(ec, abs(Hm[0, j] / q - 1))
        if lam != INF:
            eq = max(eq, abs(hm_quantile(thc, T, a_, b_, mode, psi, lam) / q - 1))
    ok["c_clearance_vs_quad"] = bool(ec < 1e-5 and eq < 1e-4)
    pr(f"selftest (c): clearance, 6 cases (smoker and aspirin, psi 0.4 to 0.9, lambda 0.05 to 2 and infinity): grid against quadrature over tau: max relative difference {ec:.2e} (limit 1e-5); "
       f"quadrature against the midpoint rule on 4000 exponential quantiles of tau: {eq:.2e} (limit 1e-4)")
    # (c2) death cumulative hazard with clearance and exp lag: grid against nested quadrature (including the aspirin path)
    ed = 0.0
    for (T, a_, b_, mode, psi, lam, cadd) in ((63.0, 20.0, 50.0, "stop", 0.7, 0.3, 0.0), (74.0, 20.0, 50.0, "stop", 0.9, 1.5, 0.0), (72.0, 60.0, INF, "start", 0.6, 0.4, 0.4),
                                              (68.0, 55.0, INF, "start", 0.5, 2.0, 0.2)):
        thc = TH0.copy()
        thc[9] = -cadd if mode == "start" else TH0[9]
        Hm = hm_grid(thc, [a_], [b_], mode, psi, lam, Tmax)
        Hd = hd_grid(Hm, "exp")
        j = int(round(T / H))
        q = hd_quad(thc, T, a_, b_, mode, psi, lam)
        ed = max(ed, abs(Hd[0, j] / q - 1))
    ok["c2_death_with_clearance_vs_quad"] = bool(ed < 1e-4)
    pr(f"selftest (c2): cumulative death hazard with clearance and exponential lag, smoking and aspirin paths, grid against nested quadrature: max relative difference {ed:.2e}   (limit 1e-4)")
    # (c3) grid refinement: shares and aspirin OR at h = 0.05 against h = 0.025
    a = share_curve(0.7, 0.3, 50.0, [1, 5, 10, 15], "exp", 0.05)
    b = share_curve(0.7, 0.3, 50.0, [1, 5, 10, 15], "exp", 0.025)
    cT = 0.4
    ra = asp_ratio(cT, 0.7, 0.3, 5.0, 8.0, "death", "exp", 0.05)
    rb = asp_ratio(cT, 0.7, 0.3, 5.0, 8.0, "death", "exp", 0.025)
    ok["c3_grid_converged"] = bool(np.max(np.abs(a - b)) < 0.02 and abs(ra - rb) < 2e-5)
    pr(f"selftest (c3): grid 0.05 against 0.025 (psi 0.7, lambda 0.3): shares differ by at most {np.max(np.abs(a - b)):.1e} points (limit 0.02); aspirin death OR from year 5 differs by {abs(ra - rb):.1e} (limit 2e-5)")
    # (d) limits: lambda -> infinity with psi = 1 freezes the old clones' hazard at withdrawal; lambda -> 0 and psi = 0 give C2; fixed-lag form of the same
    Hm_inf = hm_grid(TH0, [20.0], [50.0], "stop", 1.0, INF, 80.0)
    o50, _ = old_new_scalar(TH0, 50.0, 20.0, 50.0, "stop")
    jj = [int(round(T / H)) for T in (55.0, 65.0, 78.0)]
    nn = [old_new_scalar(TH0, T, 20.0, 50.0, "stop")[1] for T in (55.0, 65.0, 78.0)]
    d1 = max(abs(Hm_inf[0, j] - (n_ + o50)) / (n_ + o50) for j, n_ in zip(jj, nn))
    Hm_0 = hm_grid(TH0, [20.0], [50.0], "stop", 0.9, 1e-9, 80.0)
    Hm_c2 = hm_grid(TH0, [20.0], [50.0], "stop", 0.0, 1.0, 80.0)
    d2 = np.max(np.abs(Hm_0[0, 1000:] / Hm_c2[0, 1000:] - 1))
    ok["d_limits"] = bool(d1 < 1e-12 and d2 < 1e-6)
    pr(f"selftest (d): psi = 1, lambda = infinity: Hm(T) = NEW(T) + OLD(w), relative error {d1:.1e} (limit 1e-12); lambda = 1e-9 equals C2: {d2:.1e} (limit 1e-6)")
    # (e) never smokers, continuing smokers and untreated controls are untouched by (psi, lambda); share at k = 0 is 100 %; share falls with psi; share >= 0
    s0e = np.array([INF, START_AGE])
    s1e = np.array([INF, INF])
    A = hm_grid(TH0, s0e, s1e, "stop", 0.0, 1.0, 80.0)
    Bm = hm_grid(TH0, s0e, s1e, "stop", 0.9, 0.2, 80.0)
    Cm = hm_grid(TH0, s0e, s1e, "start", 0.9, 0.2, 80.0)
    de = max(np.max(np.abs(A[0] - Bm[0])), np.max(np.abs(A[0] - Cm[0])), np.max(np.abs(A[1] - Bm[1])))
    ok["e_untouched"] = bool(de == 0.0)
    pr(f"selftest (e): never smokers / controls / continuing smokers, psi 0.9 and lambda 0.2 against psi 0: max absolute difference {de:.1e} (must be 0)")
    sk0 = share_curve(0.6, 0.3, 50.0, [0.0])[0]
    s_lo = share_curve(0.2, 0.3, 50.0, [10.0])[0]
    s_hi = share_curve(0.8, 0.3, 50.0, [10.0])[0]
    s_l1 = share_curve(0.6, 0.1, 50.0, [10.0])[0]
    s_l2 = share_curve(0.6, 1.0, 50.0, [10.0])[0]
    ok["e2_limits"] = bool(abs(sk0 - 100.0) < 1e-6 and s_hi < s_lo and s_l2 < s_l1)
    pr(f"selftest (e2): share at k = 0 {sk0:.6f} % (must be 100); share at 10 y: psi 0.2 {s_lo:.1f}, psi 0.8 {s_hi:.1f} (must fall with psi); lambda 0.1 {s_l1:.1f}, lambda 1 {s_l2:.1f} (must fall with lambda)")
    sg = [(p_, l_, float(np.min(share_curve(p_, l_, 50.0, KS_GUARD))), guard_ok(p_, l_)) for p_, l_ in ((0.2, 0.3), (0.2, 2.0), (0.5, 0.5), (0.9, 2.0))]
    ok["e3_guard_detects_negative"] = bool(sg[0][3] and sg[1][3] and (not sg[2][3]) and (not sg[3][3]) and sg[2][2] < 0 and sg[3][2] < 0)
    pr("selftest (e3): smallest share over 0 to 30 y (stop 50) and guard flag at (psi, lambda): " + ", ".join(f"({p_}, {l_}): {m:.1f} {g}" for p_, l_, m, g in sg)
       + "  (clone-level clearance also removes the baseline clones present at withdrawal, so large psi pushes the former below the never smoker; the guard must flag exactly those)")
    # (f) aspirin: incidence OR calibration reproduced; psi = 0 reproduces the multiplier-only reading; c falls as psi grows
    cs = [(p_, l_, c_of(p_, l_)[0]) for p_, l_ in ((0.0, 1.0), (0.1, 0.3), (0.2, 0.3))]
    inc = [abs(asp_ratio(c_, p_, l_, 3.0, 8.0, "inc") - 0.76) for p_, l_, c_ in cs if np.isfinite(c_)]
    ok["f_incidence_calibration"] = bool(max(inc) < 1e-9 and cs[0][2] > cs[1][2] > cs[2][2])
    pr("selftest (f): c calibrated on the incidence OR 0.76 (year 3 to 8): " + ", ".join(f"psi {p_:.1f} lambda {l_:.1f}: c {c_:.4f}" for p_, l_, c_ in cs)
       + f"; incidence OR reproduced to {max(inc):.1e} (limit 1e-9); c falls as the clearance grows")
    # (g) loss deterministic, calibration targets reproducible
    l1, l2 = loss(0.2, 0.5), loss(0.2, 0.5)
    ok["g_deterministic"] = bool(l1 == l2 and l1 < 1e3)
    pr(f"selftest (g): loss at psi 0.2, lambda 0.5 evaluated twice: {l1:.9f} and {l2:.9f}")
    # (h) planted faults must be caught by the checks above (the mechanism code is perturbed in memory and the quadrature test repeated)
    thc = TH0.copy()
    Hm = hm_grid(thc, [20.0], [50.0], "stop", 0.7, 0.3, 80.0)
    j = int(round(60.0 / H))
    q = hm_quad(thc, 60.0, 20.0, 50.0, "stop", 0.7, 0.3)
    wrong1 = Hm[0, j] - 0.7 * (old_new_scalar(thc, 60.0, 20.0, 50.0, "stop")[0] - old_new_scalar(thc, 50.0, 20.0, 50.0, "stop")[0]) * 0.1   # a 10 % mis-weighting of the cleared part
    Hm_wrong = hm_grid(thc, [20.0], [50.0], "stop", 0.7, 0.33, 80.0)       # lambda off by 10 %
    caught = abs(wrong1 / q - 1) > 1e-5 and abs(Hm_wrong[0, j] / q - 1) > 1e-5
    ok["h_planted_faults_caught"] = bool(caught)
    pr(f"selftest (h): planted faults (cleared part mis-weighted by 10 %: relative error {abs(wrong1 / q - 1):.1e}; lambda 10 % off: {abs(Hm_wrong[0, j] / q - 1):.1e}) exceed the 1e-5 tolerance of check (c): {caught}")
    allok = all(ok.values())
    pr("SELFTEST " + ("PASS" if allok else f"FAIL {[k for k, v in ok.items() if not v]}"))
    return allok


# ----------------------------------------------------------------------------- main
def interval_ok(v, lo, hi):
    return bool(np.isfinite(v) and lo <= v <= hi)


def fit2(fixed_psi=None, fixed_lam=None, aspirin=True):
    """Grid then bounded Nelder-Mead in (psi, ln lambda). Rival 'instant' passes fixed_lam = INF; rival 'psi1' passes fixed_psi = 1. Returns (psi, lam, loss)."""
    psis = np.linspace(PSI_LO, PSI_HI, 19) if fixed_psi is None else np.array([fixed_psi])
    lams = np.exp(np.linspace(np.log(LAM_LO), np.log(LAM_HI), 16)) if fixed_lam is None else np.array([fixed_lam])
    grid = np.array([[loss(p, l, aspirin) for l in lams] for p in psis])
    order = np.dstack(np.unravel_index(np.argsort(grid, axis=None)[:4], grid.shape))[0]
    best = (None, None, np.inf)
    for i, j in order:
        free = []
        x0 = []
        if fixed_psi is None:
            free.append("p"); x0.append(psis[i])
        if fixed_lam is None:
            free.append("l"); x0.append(np.log(lams[j]))

        def fn(x):
            p = x[free.index("p")] if "p" in free else fixed_psi
            lg = x[free.index("l")] if "l" in free else None
            lm = np.exp(lg) if lg is not None else fixed_lam
            if fixed_psi is None and not (PSI_LO <= p <= PSI_HI):
                return 1e9
            if fixed_lam is None and not (LAM_LO <= lm <= LAM_HI):
                return 1e9
            return loss(p, lm, aspirin)
        res = minimize(fn, np.array(x0), method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-8, "maxfev": 500})
        p = res.x[free.index("p")] if "p" in free else fixed_psi
        lm = float(np.exp(res.x[free.index("l")])) if "l" in free else fixed_lam
        if res.fun < best[2]:
            best = (float(p), lm, float(res.fun))
    return best


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    out = lambda s="": print(s, flush=True)
    out("G-T7 mechanism recolonise: after the exposure stops, a fraction psi of the clones present can be cleared, at rate lambda (clone level, graded); exponential lag mean 5 y")
    out("  deterministic model calculation (0.05 y grid, checked against independent quadrature in the self-test); no data and no outcome read; hypothesis generation only, no clinical claim")
    out("  the reading that healthy epithelium can replace damaged clones after quitting is a reading to be sourced; no reference has been retrieved for it here and none is claimed")
    out(f"  C2 numbers: g 0.088, smoking multiplier on g {np.exp(TH0[9]):.3f}, latency mean {LAGMEAN:.0f} y (EXPONENTIAL lag here, not the fixed 5 y of C2; the other C2 numbers are not refitted); smoking from age {START_AGE:.0f}; "
        f"aspirin window {WINDOW} y, ages {AGES[0]:.0f}-{AGES[-1]:.0f}, both sexes")
    out("  CALIBRATION targets (PMID 32603182 and 22440946): share of the excess remaining at 1, 5, 10, 15 y: " + ", ".join(f"{k}: {v[0]} ({v[1]}-{v[2]})" for k, v in SHARE_PUB.items()))
    out(f"                       aspirin incidence OR {ASP_PUB['inc3'][0]} from year 3 ({ASP_PUB['inc3'][1]}-{ASP_PUB['inc3'][2]}), met by c(psi, lambda), c >= 0; aspirin death OR overall {ASP_PUB['death'][0]} ({ASP_PUB['death'][1]}-{ASP_PUB['death'][2]})")
    out(f"  loss = sum of squared standardised deviations (sd = interval width / 3.92) on the 4 shares (stop age {CAL_STOP:.0f} only) and the aspirin death OR; guard: share not below 0")
    out("  HELD-OUT (not computed until the fit is frozen): half-life by stop age 40 and 70; aspirin death OR from year 5")

    # references
    sh_c2 = share_curve(0.0, 1.0, CAL_STOP, KS_FIT, "fixed")
    out("\nREFERENCES (no extra number)")
    out("  C2, fixed lag: share remaining at 1, 5, 10, 15 y: " + ", ".join(f"{x:.1f}" for x in sh_c2))
    sh_e = share_curve(0.0, 1.0, CAL_STOP, KS_FIT)
    c_e, _ = c_of(0.0, 1.0)
    d_e = asp_ratio(c_e, 0.0, 1.0, 0.0, 8.0, "death")
    d5_e = asp_ratio(c_e, 0.0, 1.0, 5.0, 8.0, "death")
    out("  C2 with the exponential lag (psi = 0): shares " + ", ".join(f"{x:.1f}" for x in sh_e) + f" ; aspirin multiplier exp(-c) {np.exp(-c_e):.4f}, death OR overall {d_e:.3f}, from year 5 {d5_e:.3f} ; loss {loss(0.0, 1.0):.3f}"
        f" (this loss line is a reference value of the loss function at psi = 0, outside the allowed range)")

    # ------------------------------------------------------------------ step 2: fit on calibration targets only
    psi_h, lam_h, L_h = fit2()
    ls, la, _ = loss_parts(psi_h, lam_h)
    sh, c_h, d_h, or0 = cal_values(psi_h, lam_h)
    inc_h = asp_ratio(c_h, psi_h, lam_h, 3.0, 8.0, "inc") if np.isfinite(c_h) else float("nan")
    out("\nFIT ON THE CALIBRATION TARGETS ONLY (grid 19 x 16, then Nelder-Mead from the 4 best grid points in (psi, ln lambda))")
    out(f"FROZEN FIT: psi = {psi_h:.4f} ; lambda = {lam_h:.4f} per year ; aspirin multiplier on g exp(-c) = {np.exp(-c_h):.4f} (c {c_h:.4f}) ; loss {ls + la:.3f} (smoking {ls:.3f}, aspirin death {la:.3f})")
    out("  share remaining at stop 50, k = 1, 5, 10, 15: " + ", ".join(f"{x:.1f}" for x in sh))
    out(f"  aspirin incidence OR (year 3 to 8) {inc_h:.3f} ; aspirin death OR overall (0 to 8) {d_h:.3f}")
    cal_in = [interval_ok(sh[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))] + \
             [interval_ok(inc_h, *ASP_PUB["inc3"][1:]), interval_ok(d_h, *ASP_PUB["death"][1:])]
    reachable = all(cal_in)
    interior = bool(LAM_LO * 1.02 < lam_h < LAM_HI / 1.02)
    out("  inside the published interval: shares 1, 5, 10, 15: " + ", ".join(str(x) for x in cal_in[:4]) + f" ; incidence OR: {cal_in[4]} ; death OR overall: {cal_in[5]}")
    out(f"  CALIBRATION REACHABLE: {reachable} ; guard (share not below 0 over 0 to 30 y): {guard_ok(psi_h, lam_h)} ; lambda interior (more than 2 % from 0.02 and 2): {interior} ; psi bounds {PSI_LO}-{PSI_HI}: psi {psi_h:.4f}")
    out("  the fit above is now frozen; no held-out quantity has been computed before this line")

    out("\nSAME FROZEN FIT AT THE OTHER STOP AGES (share remaining %, smoking from 20; not held-out quantities):")
    for stop in (40.0, 60.0):
        s_ = share_curve(psi_h, lam_h, stop, KS_FIT)
        out(f"  stop {stop:.0f}: " + ", ".join(f"{x:.1f}" for x in s_) + "   inside the pooled intervals: " + str([interval_ok(s_[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))]))

    # ------------------------------------------------------------------ step 3: held-out, once
    out("\nHELD-OUT QUANTITIES, computed once from the frozen fit")
    hl40 = halflife(psi_h, lam_h, 40.0)
    hl70 = halflife(psi_h, lam_h, 70.0)
    d5 = asp_ratio(c_h, psi_h, lam_h, 5.0, 8.0, "death")
    fmt = lambda v: f"{v:.2f}" if np.isfinite(v) else "> 50 (not reached)"
    in40 = interval_ok(hl40, *HL_BAND["u50"])
    in70 = interval_ok(hl70, *HL_BAND["o70"])
    in5 = interval_ok(d5, *ASP_PUB["death5"][1:])
    out(f"  half-life of the excess, stop age 40 (under-50 group): {fmt(hl40)} years (published {HL_PUB['u50']}; declared +-30 % band {HL_BAND['u50'][0]}-{HL_BAND['u50'][1]}, not a published interval) ; inside: {in40}")
    out(f"  half-life of the excess, stop age 70 (70-and-over group): {fmt(hl70)} years (published {HL_PUB['o70']}; declared +-30 % band {HL_BAND['o70'][0]}-{HL_BAND['o70'][1]}) ; inside: {in70}")
    out(f"  aspirin death OR from year 5 (5 to 8 years): {d5:.3f} (published {ASP_PUB['death5'][0]}, {ASP_PUB['death5'][1]}-{ASP_PUB['death5'][2]}) ; inside: {in5}")
    out(f"  half-life ratio 70 / 40: {hl70 / hl40:.2f} (published {HL_PUB['o70'] / HL_PUB['u50']:.2f})" if np.isfinite(hl40) and np.isfinite(hl70) and hl40 > 0 else "  half-life ratio: not computable")

    # ------------------------------------------------------------------ step 4a: identifiability
    out("\nIDENTIFIABILITY: profile of the loss in each extra number (the other number and c re-optimised at every point; calibration targets only)")
    prof_p = []
    for p in np.linspace(PSI_LO, PSI_HI, 20):
        res = minimize_scalar(lambda x: loss(p, float(np.exp(x))), bounds=(np.log(LAM_LO), np.log(LAM_HI)), method="bounded", options={"xatol": 1e-4})
        # bounded scalar search can miss the optimum of a non-convex slice: start also from a coarse scan
        scan = [(loss(p, l), l) for l in np.exp(np.linspace(np.log(LAM_LO), np.log(LAM_HI), 12))]
        v0 = min(scan)
        if v0[0] < res.fun:
            res2 = minimize_scalar(lambda x: loss(p, float(np.exp(x))), bounds=(np.log(v0[1]) - 0.4, min(np.log(v0[1]) + 0.4, np.log(LAM_HI))), method="bounded", options={"xatol": 1e-4})
            prof_p.append((p, float(np.exp(res2.x)), float(min(res2.fun, v0[0]))))
        else:
            prof_p.append((p, float(np.exp(res.x)), float(res.fun)))
    prof_l = []
    for lg in np.linspace(np.log(LAM_LO), np.log(LAM_HI), 20):
        lm = float(np.exp(lg))
        scan = [(loss(p, lm), p) for p in np.linspace(PSI_LO, PSI_HI, 19)]
        v0 = min(scan)
        res = minimize_scalar(lambda x: loss(x, lm), bounds=(max(PSI_LO, v0[1] - 0.06), min(PSI_HI, v0[1] + 0.06)), method="bounded", options={"xatol": 1e-5})
        prof_l.append((lm, float(res.x), float(min(res.fun, v0[0]))))
    Lmin = min([p[2] for p in prof_p] + [p[2] for p in prof_l] + [L_h])
    out("  profile in psi (lambda re-optimised): psi, lambda*, loss - min")
    for p, l, v in prof_p:
        out(f"     psi {p:.3f}  lambda* {l:7.4f}  loss - min " + (f"{v - Lmin:12.3f}" if v < 1e3 else "  not feasible (aspirin incidence OR 0.76 needs c < 0, or a share below 0)"))
    out("  profile in lambda (psi re-optimised): lambda, psi*, loss - min")
    for l, p, v in prof_l:
        out(f"     lambda {l:7.4f}  psi* {p:.3f}  loss - min " + (f"{v - Lmin:12.3f}" if v < 1e3 else "  not feasible"))
    thr = 3.84
    okp = [p for p in prof_p if p[2] - Lmin <= thr]
    okl = [p for p in prof_l if p[2] - Lmin <= thr]
    rng = lambda L, i: (f"[{min(q[i] for q in L):.3f}, {max(q[i] for q in L):.3f}] ({len(L)} of 20)" if L else "none")
    out(f"  points within {thr} of the minimum: psi {rng(okp, 0)} ; lambda {rng(okl, 0)}")
    flat_p, flat_l = len(okp) >= 10, len(okl) >= 10
    out(f"  rule: profile called flat in a number when at least half of its 20 grid points are within {thr} of the minimum. flat in psi: {flat_p}; flat in lambda: {flat_l}")
    profile_flat = bool(flat_p or flat_l)

    # ------------------------------------------------------------------ step 4b: rivals
    out("\nRIVALS (one number each, same calibration loss, same exponential lag, aspirin c on the incidence OR as above)")
    L_full = ls + la
    rivals = {}
    for name, kw, desc in (("instant", {"fixed_lam": INF}, "depfrac-lite: instant removal (lambda = infinity), psi only"),
                           ("psi1", {"fixed_psi": 1.0}, "all clones clearable (psi = 1), lambda only (lambda in [0.02, 2])")):
        pr_, lr_, Lr_ = fit2(**kw)
        lr_txt = "infinity" if lr_ == INF else f"{lr_:.4f}"
        if Lr_ >= 1e3:
            shr = share_curve(pr_, lr_, CAL_STOP, KS_FIT)
            mn = float(np.min(share_curve(pr_, lr_, CAL_STOP, KS_GUARD)))
            rivals[name] = (Lr_, float("inf"), [False] * 5, pr_, lr_)
            out(f"  {name} ({desc}): INFEASIBLE at every lambda tried (best attempt psi {pr_:.4f}, lambda {lr_txt}: shares " + ", ".join(f"{x:.1f}" for x in shr)
                + f", smallest share over 0 to 30 y {mn:.1f}; the guard 'share not below 0' or the aspirin incidence OR 0.76 with c >= 0 fails). It does not reach the calibration targets; margin counted as infinite.")
            continue
        shr, cr, dr, orr = cal_values(pr_, lr_)
        lsr, lar, _ = loss_parts(pr_, lr_)
        incr = asp_ratio(cr, pr_, lr_, 3.0, 8.0, "inc") if np.isfinite(cr) else float("nan")
        rin = [interval_ok(shr[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))] + [interval_ok(dr, *ASP_PUB["death"][1:])]
        d5r = asp_ratio(cr, pr_, lr_, 5.0, 8.0, "death") if np.isfinite(cr) else float("nan")
        rivals[name] = (Lr_, lsr + lar, rin, pr_, lr_)
        out(f"  {name} ({desc}): psi {pr_:.4f}, lambda {lr_txt}; loss {lsr + lar:.3f}; shares " + ", ".join(f"{x:.1f}" for x in shr)
            + f"; aspirin multiplier exp(-c) {np.exp(-cr):.4f}, incidence OR {incr:.3f}, death OR {dr:.3f}; inside intervals (4 shares, aspirin death OR): {rin}")
        out(f"       held-out values for comparison only (no choice is made from them): half-life stop 40 {fmt(halflife(pr_, lr_, 40.0))}, stop 70 {fmt(halflife(pr_, lr_, 70.0))}, aspirin death OR from year 5 {d5r:.3f}")
        out(f"       loss difference rival minus recolonise {lsr + lar - L_full:.3f} (bar 3.84)")
    margin = {k: v[1] - L_full for k, v in rivals.items()}
    beats_both = all(m > 3.84 for m in margin.values())
    rival_equal = not beats_both
    out(f"  RIVAL FITS EQUALLY WELL (any rival within 3.84 of recolonise, or better): {rival_equal} (margins rival minus recolonise: instant {margin['instant']:.3f}, psi1 {margin['psi1']:.3f})")
    out(f"  lambda interior: {interior}")

    out("\nCHECK: does smoking alone want a larger psi than aspirin allows? (smoking shares only, same guard; aspirin dropped from the loss; no held-out quantity computed)")
    ps_, ls_, Lsm = fit2(aspirin=False)
    shs = share_curve(ps_, ls_, CAL_STOP, KS_FIT)
    c_s, or0_s = c_of(ps_, ls_)
    out(f"  smoking alone: psi {ps_:.4f}, lambda {ls_:.4f}; loss {Lsm:.3f}; shares " + ", ".join(f"{x:.1f}" for x in shs)
        + f"; aspirin incidence OR with c = 0 at this (psi, lambda): {or0_s:.3f} (target 0.76; below it means no c >= 0 can reach it)")

    out("\nSUMMARY")
    out(f"  fitted: psi {psi_h:.4f}, lambda {lam_h:.4f}; aspirin multiplier on g {np.exp(-c_h):.4f}; loss {L_full:.3f}")
    out(f"  calibration: shares {', '.join(f'{x:.1f}' for x in sh)}; incidence OR {inc_h:.3f}; death OR overall {d_h:.3f}; reachable {reachable}")
    out(f"  held-out: half-life stop 40 {fmt(hl40)}; stop 70 {fmt(hl70)}; aspirin death OR from year 5 {d5:.3f}")
    out(f"  profile flat: {profile_flat}; rival fits equally: {rival_equal}; lambda interior: {interior}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
