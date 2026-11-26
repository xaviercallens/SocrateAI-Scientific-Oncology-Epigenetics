#!/usr/bin/env python3
"""G-T7 mechanism "memory": the exposure leaves a conversion-competence state in cells (an epigenetic priming, a label only) that raises the rate
of malignant conversion rho of clone cells and relaxes back to baseline gradually after the exposure ends, at rate xi. The rest of the exposure effect
stays on clonal growth g and ends with the exposure as in C2. The lag from the first malignant cell to death is exponential, mean 5 years (fixed).

    python3 -P sim/gt7_memory.py --selftest > results/gt7_memory_selftest.txt
    python3 -P sim/gt7_memory.py            > results/gt7_memory_log.txt

Deterministic model calculation; no data are read, no outcome. Hypothesis generation only; not a statement about any person, no dose, no use.

Model. C2 of sim/cell_level_model.py (E21 numbers, g 0.088, P.truth). Two extra numbers:
  * u in [0,1]: share of the exposure effect carried by the conversion state (definition of gt7_convert).
      smoking: g multiplier exp(E2 (1-u)) while smoking (back to 1 at stop, as C2); rho multiplier exp(b_s M(t)), M = 1 while smoking, M = exp(-xi (t - stop)) after.
               b_s is SOLVED (a constraint, not a free number) so that the current-smoker rate ratio at 60 (smoking from 20) equals the C2 value with the fixed
               5-year lag (1.9753). u = 0: b_s = 0 (no conversion effect; xi has no role).
      aspirin: g multiplier exp(-c0 (1-u)) from randomisation on (c0 = the G-T3 lever, calibrated at u = 0 on the incidence OR 0.76 from year 3, window 8 y);
               rho multiplier exp(-b_a M(t)), M = 1 - exp(-xi (t - randomisation)) (the same state relaxing in the opposite direction, from 0 to 1).
               b_a is SOLVED so that the incidence OR from year 3 over the window is again 0.76 (as in gt7_convert), for each (u, xi).
  * xi in [0.03, 2] per year: relaxation rate. xi -> infinity is the instant step of gt7_convert (rival); smaller xi keeps the state longer.
  Lag: exponential, mean 5 y, FIXED (the Gamma shape is not free). Death cumulative hazard Hd(T) = E[H0(T - L)] = (1/5) int_0^T H0(s) exp(-(T-s)/5) ds,
  death rate Hd'(T) = (H0(T) - Hd(T))/5 (exact for the exponential lag), H0 the lag-0 cumulative malignancy hazard.

Numerics (declared here). rho depends on time while M changes, so the closed form is lost. H0 is built from PIECE-WISE CONSTANT steps of h = 0.25 y on
the age axis; each step uses the C2 piece() with that step's g and rho (M taken at the middle of the step); the steps are read backwards from each end age
(vectorised over end ages). All exposure start and stop ages and the randomisation ages are multiples of 0.25, so the steps of exposure are exact. With
constant parameters this is exact (the C2 closed form). The convergence check against a fine ODE integration of the Riccati equation with the continuous
M(t) (scipy solve_ivp, rtol 1e-10) and against h = 0.0625 is in the self-test and in the log. The death integral uses H0 linear on each step (exact
exponential weights). Nothing is refitted: g, rho, M, s and the sex terms are the E21 values; the exponential lag moves the never-smoker baseline by
1 to 8 % at ages 30 to 90 (depfrac critic) and this is NOT refitted. Sexes cancel in the aspirin OR (same weights on both arms): equal weight on
randomisation ages 50..70 (integers), as in gt3_aspirin_prediction.py.

Calibration targets (fitted): share of the smoking excess remaining 1, 5, 10, 15 years after stopping at 50 (81.4, 57.2, 36.9, 26.7 %; intervals 64.1-98.2,
45.7-67.3, 28.3-47.9, 20.2-34.3; PMID 32603182); aspirin incidence OR 0.76 from year 3 (hit exactly by b_a) and cancer-death OR 0.85 (0.76-0.96) over the
8-year window (PMID 22440946). Loss = sum of squared standardised errors, s.e. = interval width / 3.92 (log scale for the OR): the loss of gt7_convert, so the
numbers are comparable (convert with kappa 1 was 3.88). Held out (computed once, after the frozen fit is printed): half-life of the excess for stop 40 and
70 (6.98 and 12.99 years, PMID 23764305; the +-30 % band is a tolerance chosen by the workflow, not a published interval) and the aspirin death OR from year 5
(0.63, 0.49-0.82). Guard (as regrate): the share must stay at or above 0 (former smoker not below a never smoker) for stop ages 40-70, 0-30 y after stopping.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402

TH0 = P.truth(0.088)
E2 = float(TH0[9])                    # 0.219
G0, RHO0 = float(np.exp(TH0[2])), float(np.exp(TH0[3]))
LAGM = 5.0
START_AGE, STOP_AGE = 20.0, 50.0
KS = (1, 5, 10, 15)
PUB_SHARE = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
SE_SHARE = {k: (v[2] - v[1]) / 3.92 for k, v in PUB_SHARE.items()}
PUB_ASP = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
SE_DEATH = (np.log(0.96) - np.log(0.76)) / 3.92
HALF = {40.0: 6.98, 70.0: 12.99}
HALF_BAND = 0.30
RA = np.arange(50.0, 70.5, 1.0)       # randomisation ages
W = 8
H = 0.25
AGE_MAX = 130.0
XI_LO, XI_HI = 0.03, 2.0
CHI1 = 3.84


# ------------------------------------------------------------------ H0 on piece-wise constant steps
def h0_at(Gs, Rs, h, idx):
    """Lag-0 cumulative malignancy hazard (no sex, no initiation covariates) at the end steps idx (B,K), from step parameters Gs, Rs (B,I).
    Reads the steps backwards from each end with the C2 piece(); a step after the end has length 0 (no change)."""
    Gs, Rs = np.atleast_2d(Gs), np.atleast_2d(Rs)
    p, q = C.roots(Gs, Rs)
    idx = np.atleast_2d(idx)
    z = np.zeros(idx.shape)
    tot = np.zeros(idx.shape)
    for i in range(Gs.shape[1] - 1, -1, -1):
        act = idx > i
        if not act.any():
            continue
        L = np.where(act, h, 0.0)
        pi, qi = p[:, i:i + 1], q[:, i:i + 1]
        t, z = C.piece(z, L, pi, qi)
        tot += t
    return tot


def steps_age(n_steps, h):
    return (np.arange(n_steps) + 0.5) * h          # step middles


def smoke_steps(u, b, xi, s0, s1, n_steps, h, e2=E2):
    """g and rho on the steps for smoking [s0, s1) (arrays broadcast to (B,)); s0 = inf gives a never smoker. M = 1 while smoking, exp(-xi (t - s1)) after."""
    s0, s1 = np.atleast_1d(np.asarray(s0, float))[:, None], np.atleast_1d(np.asarray(s1, float))[:, None]
    mid = steps_age(n_steps, h)[None, :]
    on = (mid >= s0) & (mid < s1)
    after = (mid >= s1) & (mid >= s0)
    with np.errstate(over="ignore", invalid="ignore"):
        M = np.where(on, 1.0, np.where(after, np.exp(-xi * (mid - s1)), 0.0))
    g = G0 * np.exp(np.where(on, e2 * (1 - u), 0.0))
    rho = RHO0 * np.exp(b * M)
    return g, rho


def asp_steps(u, c, b, xi, a, n_steps, h):
    """Treated: from randomisation age a (array (B,)): g x exp(-c (1-u)), rho x exp(-b M), M = 1 - exp(-xi (t - a))."""
    a = np.atleast_1d(np.asarray(a, float))[:, None]
    mid = steps_age(n_steps, h)[None, :]
    on = mid >= a
    with np.errstate(over="ignore", invalid="ignore"):
        M = np.where(on, 1.0 - np.exp(-xi * (mid - a)), 0.0)
    g = G0 * np.exp(np.where(on, -c * (1 - u), 0.0))
    rho = RHO0 * np.exp(-b * M)
    return g, rho


def h0_grid(Gs, Rs, h):
    n = Gs.shape[1] if np.ndim(Gs) > 1 else len(Gs)
    B = np.atleast_2d(Gs).shape[0]
    idx = np.tile(np.arange(n + 1), (B, 1))
    return h0_at(Gs, Rs, h, idx)                   # (B, n+1), column j = age j*h


def hd_grid(H0, h, lag):
    """Death cumulative hazard on the grid from H0 on the grid. lag 'exp': exponential mean 5 (H0 linear on each step); lag 'fixed': H0(T - 5)."""
    B, J = H0.shape
    if lag == "fixed":
        sh = int(round(LAGM / h))
        out = np.zeros_like(H0)
        out[:, sh:] = H0[:, :J - sh]
        return out
    E = np.exp(-h / LAGM)
    I1 = LAGM * (1 - E)
    I2 = LAGM * h - LAGM ** 2 * (1 - E)
    out = np.zeros_like(H0)
    for j in range(J - 1):
        A, Bs = H0[:, j], (H0[:, j + 1] - H0[:, j]) / h
        out[:, j + 1] = out[:, j] * E + (A * I1 + Bs * I2) / LAGM
    return out


def death_rate_grid(H0, Hd, h, lag):
    if lag == "fixed":
        d = np.zeros_like(H0)
        d[:, 1:-1] = (Hd[:, 2:] - Hd[:, :-2]) / (2 * h)
        return d
    return (H0 - Hd) / LAGM


# ------------------------------------------------------------------ smoking quantities
class Smoke:
    """Rate ratios for a smoking history family on the grid, for one (u, b, xi, lag)."""

    def __init__(self, u, b, xi, lag="exp", h=H, age_max=AGE_MAX, stops=(STOP_AGE,)):
        n = int(round(age_max / h))
        s0 = np.array([np.inf, START_AGE] + [START_AGE] * len(stops))
        s1 = np.array([np.inf, np.inf] + list(stops))
        g, r = smoke_steps(u, b, xi, s0, s1, n, h)
        H0 = h0_grid(g, r, h)
        Hd = hd_grid(H0, h, lag)
        self.d = death_rate_grid(H0, Hd, h, lag)
        self.h, self.stops, self.age_max = h, list(stops), age_max
        self.H0, self.Hd = H0, Hd

    def rr(self, age, stop):
        j = int(round(age / self.h))
        k = 2 + self.stops.index(stop)
        return self.d[k, j] / self.d[0, j], self.d[1, j] / self.d[0, j]

    def share(self, stop, k):
        f, c = self.rr(stop + k, stop)
        return (f - 1) / (c - 1)


def rr_current(u, b, xi, age, lag="exp", h=H):
    """Current-smoker rate ratio at `age` (smoking from 20): independent of xi (M = 1 throughout)."""
    n = int(round((age + h) / h))
    s0 = np.array([np.inf, START_AGE])
    g, r = smoke_steps(u, b, xi, s0, np.array([np.inf, np.inf]), n, h)
    H0 = h0_grid(g, r, h)
    Hd = hd_grid(H0, h, lag)
    d = death_rate_grid(H0, Hd, h, lag)
    j = int(round(age / h))
    return d[1, j] / d[0, j]


def rr_target():
    """C2 current-smoker RR at 60, fixed 5-year lag, by the closed-form gt2 function (EPS 0.01); the grid version is cross-checked in the self-test."""
    import gt2_prediction as G2
    return float(G2.rr(TH0, 60.0, 60.0, C.LAG)[1])


RR_TARGET = None
_BS = {}


def solve_b_smoke(u):
    """Log multiplier on rho such that the current-smoker RR at 60 equals RR_TARGET (exponential lag). u = 0: 0. nan if unreachable."""
    global RR_TARGET
    if RR_TARGET is None:
        RR_TARGET = rr_target()
    if u <= 1e-12:
        return 0.0
    key = round(float(u), 12)
    if key in _BS:
        return _BS[key]
    f = lambda b: rr_current(u, b, 1.0, 60.0) - RR_TARGET
    lo, hi = -6.0, 12.0
    out = float("nan") if (f(lo) > 0 or f(hi) < 0) else brentq(f, lo, hi, xtol=1e-12, rtol=1e-12)
    _BS[key] = out
    return out


# ------------------------------------------------------------------ aspirin quantities
_NA = int(round((RA.max() + W + 2) / H))           # steps up to age 72 + margin


def asp_X(u, c, b, xi, lag, t_from, t_to, h=H, kind="death"):
    """Sum over randomisation ages of the treated expected events between t_from and t_to years after randomisation (up to the common sex factor).
    kind 'inc': lag 0 (malignancy), 'death': with the lag."""
    n = int(round((RA.max() + t_to + 1) / h))
    g, r = asp_steps(u, c, b, xi, RA, n, h)
    ij = lambda t: np.round((RA + t) / h).astype(int)
    if kind == "inc":
        H1 = h0_at(g, r, h, np.stack([ij(t_to), ij(t_from)], axis=1))
        return float((H1[:, 0] - H1[:, 1]).sum())
    H0 = h0_grid(g, r, h)
    Hd = hd_grid(H0, h, lag)
    rows = np.arange(len(RA))
    return float((Hd[rows, ij(t_to)] - Hd[rows, ij(t_from)]).sum())


_CTL = {}


def asp_ctl(lag, t_from, t_to, h=H, kind="death"):
    key = (lag, t_from, t_to, h, kind)
    if key not in _CTL:
        n = int(round((RA.max() + t_to + 1) / h))
        g, r = smoke_steps(0.0, 0.0, 1.0, np.array([np.inf]), np.array([np.inf]), n, h)
        H0 = h0_grid(g, r, h)
        if kind == "death":
            Hd = hd_grid(H0, h, lag)
        else:
            Hd = H0
        ij = lambda t: np.round((RA + t) / h).astype(int)
        _CTL[key] = float((Hd[0, ij(t_to)] - Hd[0, ij(t_from)]).sum())
    return _CTL[key]


def asp_or(u, c, b, xi, lag, t_from, t_to, h=H, kind="death"):
    return asp_X(u, c, b, xi, lag, t_from, t_to, h, kind) / asp_ctl(lag, t_from, t_to, h, kind)


_C0 = {}


def c0():
    """G-T3 lever: multiplier on g only (u = 0), incidence OR 0.76 from year 3 over the 8-year window."""
    if "c" not in _C0:
        _C0["c"] = brentq(lambda c: asp_or(0.0, c, 0.0, 1.0, "exp", 3.0, W, kind="inc") - 0.76, 1e-6, 4.5, xtol=1e-13, rtol=1e-13)
    return _C0["c"]


_BA = {}


def solve_b_asp(u, xi):
    """Log-reduction of rho (times M(t)) such that, with g reduced by exp(-c0 (1-u)), the incidence OR from year 3 is 0.76. nan if unreachable."""
    key = (round(float(u), 12), round(float(xi), 12))
    if key in _BA:
        return _BA[key]
    f = lambda b: asp_or(u, c0(), b, xi, "exp", 3.0, W, kind="inc") - 0.76
    if abs(f(0.0)) < 1e-10:
        out = 0.0
    elif f(0.0) < 0 or f(20.0) > 0:
        out = float("nan")
    else:
        out = brentq(f, 0.0, 20.0, xtol=1e-12, rtol=1e-12)
    _BA[key] = out
    return out


# ------------------------------------------------------------------ calibration
def calib(u, xi, h=H):
    """Calibration quantities for (u, xi). xi = inf is the instant step (rival convert with an exponential lag)."""
    bs, ba = solve_b_smoke(u), solve_b_asp(u, xi)
    out = {"u": u, "xi": xi, "b_s": bs, "b_a": ba}
    if np.isnan(bs) or np.isnan(ba):
        out["loss"] = float("inf")
        return out
    S = Smoke(u, bs, xi, "exp", h, age_max=70.0)
    out["shares"] = {k: 100 * S.share(STOP_AGE, k) for k in KS}
    out["rr60"] = S.rr(60.0, STOP_AGE)[1]
    out["inc3"] = asp_or(u, c0(), ba, xi, "exp", 3.0, W, h, kind="inc")
    out["death"] = asp_or(u, c0(), ba, xi, "exp", 0.0, W, h)
    out["loss"] = float(sum(((out["shares"][k] - PUB_SHARE[k][0]) / SE_SHARE[k]) ** 2 for k in KS)
                        + ((np.log(out["death"]) - np.log(PUB_ASP["death"][0])) / SE_DEATH) ** 2)
    return out


def in_interval(o):
    ok = {k: PUB_SHARE[k][1] <= o["shares"][k] <= PUB_SHARE[k][2] for k in KS}
    ok["death"] = PUB_ASP["death"][1] <= o["death"] <= PUB_ASP["death"][2]
    ok["inc3"] = abs(o["inc3"] - 0.76) < 1e-6
    return ok


def to_xi(x):
    return float(np.exp(np.clip(x, np.log(XI_LO), np.log(XI_HI))))


def loss_x(x, free_u=True, u_fixed=1.0):
    u = float(np.clip(x[0], 0.0, 1.0)) if free_u else u_fixed
    lx = x[-1]
    pen = (1e3 * (x[0] - u) ** 2 if free_u else 0.0) + 1e3 * (lx - np.log(to_xi(lx))) ** 2
    return calib(u, to_xi(lx))["loss"] + pen


# ------------------------------------------------------------------ held-out
def halflife(stop, u, b, xi, kmax=None):
    """Time after stopping at which the share of the excess falls to 50 % (smoking from 20); nan if not within the grid (age 130)."""
    S = Smoke(u, b, xi, "exp", H, AGE_MAX, stops=(stop,))
    ks = np.arange(H, AGE_MAX - stop + 1e-9, H)
    sh = np.array([S.share(stop, k) for k in ks])
    below = np.where(sh <= 0.5)[0]
    if len(below) == 0:
        return float("nan"), sh
    i = below[0]
    k0, k1 = (0.0, ks[0]) if i == 0 else (ks[i - 1], ks[i])
    s0, s1 = (1.0, sh[0]) if i == 0 else (sh[i - 1], sh[i])
    return float(k0 + (0.5 - s0) * (k1 - k0) / (s1 - s0)), sh


def guard_min(u, b, xi):
    stops = (40.0, 50.0, 60.0, 70.0)
    S = Smoke(u, b, xi, "exp", H, 100.0, stops=stops)
    return min(100 * S.share(s, k) for s in stops for k in np.arange(1.0, 30.5, 1.0))


# ------------------------------------------------------------------ ODE reference for the convergence check
def h0_ode(T, gfun, rfun):
    """Lag-0 cumulative hazard at age T with continuous g(t), rho(t): the Riccati equation read backwards, as in the self-test of cell_level_model.py."""
    from scipy.integrate import solve_ivp

    def rhs(tau, y):
        s = T - tau
        g, rho = gfun(s), rfun(s)
        z = y[0]
        return [z * z + g * z - rho, -z]
    s = solve_ivp(rhs, (0.0, T), [0.0, 0.0], rtol=1e-10, atol=1e-14, method="DOP853", max_step=0.5)
    return float(s.y[1, -1])


# ------------------------------------------------------------------ self-test
def selftest():
    ok, msgs = [], []

    def chk(name, cond, detail=""):
        ok.append(bool(cond))
        msgs.append(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")

    rng = np.random.default_rng(11)
    # (1) extra numbers off reproduce C2 (closed form), fixed lag, on random histories aligned to the step grid
    n = 120
    Tg = np.round(rng.uniform(42, 90, n) / H) * H
    s0 = np.round(rng.uniform(15, 30, n) / H) * H
    s1 = s0 + np.round(rng.uniform(0, 40, n) / H) * H
    D = {"s0": s0, "s1": s1}
    th = TH0.copy()                                  # growth multiplier E2 (the C2 slot th[9]); u = 0 -> b = 0
    ng = int(round(95 / H))
    g, r = smoke_steps(0.0, 0.0, 0.7, s0, s1, ng, H)
    H0 = h0_grid(g, r, H)
    Hdf = hd_grid(H0, H, "fixed")
    jj = np.round(Tg / H).astype(int)
    mine = Hdf[np.arange(n), jj]
    ref = C.Hcum(th, Tg, D, C.LAG)
    chk("(1a) u = 0, b = 0, fixed lag: cumulative death hazard equals C2 closed form (any xi)", np.max(np.abs(mine / ref - 1)) < 1e-9, f"max relative difference {np.max(np.abs(mine / ref - 1)):.1e}")
    ref0 = C.Hcum(th, Tg + C.LAG, D, C.LAG)
    chk("(1b) lag-0 H0 equals C.Hcum(T + 5, lag 5)", np.max(np.abs(H0[np.arange(n), jj] / ref0 - 1)) < 1e-9, f"{np.max(np.abs(H0[np.arange(n), jj] / ref0 - 1)):.1e}")
    # (1c) instant-step limit (xi = inf) with both slots equals C2-with-C3-slot closed form
    th2 = TH0.copy()
    th2[10] = 0.37
    g, r = smoke_steps(0.0, 0.37, np.inf, s0, s1, ng, H)
    H0b = h0_grid(g, r, H)
    ref2 = C.Hcum(th2, Tg + C.LAG, D, C.LAG)
    chk("(1c) xi = inf (instant step), both slots: equals the closed form with th[9] and th[10]", np.max(np.abs(H0b[np.arange(n), jj] / ref2 - 1)) < 1e-9, f"{np.max(np.abs(H0b[np.arange(n), jj] / ref2 - 1)):.1e}")
    # (1d) u = 1, xi -> 0 (state never relaxes): rho multiplier permanent from the start of smoking = closed form with s1 = inf for the rho slot only
    th3 = TH0.copy()
    th3[9], th3[10] = 0.0, 0.37
    g, r = smoke_steps(1.0, 0.37, 1e-12, s0, s1, ng, H)
    H0c = h0_grid(g, r, H)
    ref3 = C.Hcum(th3, Tg + C.LAG, {"s0": s0, "s1": np.full(n, np.inf)}, C.LAG)
    chk("(1d) u = 1, xi -> 0: conversion state permanent = closed form with rho x exp(0.37) from the start for ever", np.max(np.abs(H0c[np.arange(n), jj] / ref3 - 1)) < 1e-9, f"{np.max(np.abs(H0c[np.arange(n), jj] / ref3 - 1)):.1e}")
    # (1e) b = 0 : xi has no role
    g1, r1 = smoke_steps(0.4, 0.0, 0.05, s0[:5], s1[:5], ng, H)
    g2, r2 = smoke_steps(0.4, 0.0, 1.9, s0[:5], s1[:5], ng, H)
    chk("(1e) b = 0: xi has no effect on H0", np.max(np.abs(h0_grid(g1, r1, H) - h0_grid(g2, r2, H))) == 0.0)
    # (1f) fixed-lag hazard from the grid equals the same centred difference of C.Hcum (h = 0.25), and the share table equals gt2_prediction (EPS 0.01) within 3e-3
    S = Smoke(0.0, 0.0, 1.0, "fixed", H, 80.0)
    import gt2_prediction as G2
    dif = []
    for k in KS:
        f, c = G2.rr(TH0, 50.0 + k, 50.0, 5.0)
        a, bb = S.rr(50.0 + k, 50.0)
        dif += [abs(a / f - 1), abs(bb / c - 1)]
    chk("(1f) fixed lag, u = 0: rate ratios equal sim/gt2_prediction.py (centred difference 0.25 vs 0.01 y)", max(dif) < 3e-3, f"max relative difference {max(dif):.1e}")
    c2s = [100 * S.share(50.0, k) for k in (10, 15)]
    chk("(1g) C2 shares at 10 and 15 years about 79.8 and 65.3 % (G-T2, gt7 logs)", abs(c2s[0] - 79.8) < 0.3 and abs(c2s[1] - 65.3) < 0.3, f"{c2s[0]:.1f}, {c2s[1]:.1f}")
    chk("(1h) RR target (current smoker at 60, C2 fixed lag) equals the gt7 value 1.9753 and the grid version within 3e-3", abs(rr_target() - 1.9753) < 5e-5 and abs(rr_current(0.0, 0.0, 1.0, 60.0, lag="fixed") / rr_target() - 1) < 3e-3,
        f"{rr_target():.4f} ; grid {rr_current(0.0, 0.0, 1.0, 60.0, lag='fixed'):.4f}")

    # (2) exponential lag against an independent quadrature of the C2 closed form (constant parameters, instant step)
    th4 = TH0.copy()
    th4[10] = 0.3
    Dd = {"s0": np.array([20.0]), "s1": np.array([50.0])}
    errs = []
    for T in (45.0, 55.0, 65.0, 80.0):
        lsc = np.linspace(0, 80, 4001)
        vals = np.array([float(C.Hcum(th4, np.array([T - l + C.LAG]), Dd, C.LAG)[0]) if T - l > 0 else 0.0 for l in lsc])
        ref = np.trapezoid(vals * np.exp(-lsc / LAGM) / LAGM, lsc) if hasattr(np, "trapezoid") else np.trapz(vals * np.exp(-lsc / LAGM) / LAGM, lsc)
        gg, rr_ = smoke_steps(0.0, 0.3, np.inf, np.array([20.0]), np.array([50.0]), int(round(90 / H)), H)
        H0x = h0_grid(gg, rr_, H)
        Hdx = hd_grid(H0x, H, "exp")
        errs.append(abs(Hdx[0, int(round(T / H))] / ref - 1))
    chk("(2a) exponential-lag death hazard equals the quadrature E[H0(T - L)] of the closed form (T 45, 55, 65, 80)", max(errs) < 2e-4, f"max relative difference {max(errs):.1e}")
    # rate formula: Hd' = (H0 - Hd)/5 against a centred difference of Hd on the grid
    Hdx = hd_grid(H0x, H, "exp")
    dd = death_rate_grid(H0x, Hdx, H, "exp")
    cen = (Hdx[0, 2:] - Hdx[0, :-2]) / (2 * H)
    sel = slice(int(60 / H), int(75 / H))
    chk("(2b) death rate (H0 - Hd)/5 equals the numerical derivative of Hd (ages 60-75, away from the kinks at 20 and 50; centred difference of step 0.25)", np.max(np.abs(dd[0, 1:-1][sel] / cen[sel] - 1)) < 1e-3, f"{np.max(np.abs(dd[0, 1:-1][sel] / cen[sel] - 1)):.1e}")

    # (3) time-dependent rho against a fine ODE integration, and h convergence
    xi, bq = 0.3, 0.6
    gfun = lambda s: G0 * np.exp(E2 * 0.5) if 20 <= s < 50 else G0
    rfun = lambda s: RHO0 * np.exp(bq * (1.0 if 20 <= s < 50 else (np.exp(-xi * (s - 50)) if s >= 50 else 0.0)))
    res = {}
    for h_ in (0.25, 0.0625):
        n_ = int(round(70 / h_))
        g_, r_ = smoke_steps(0.5, bq, xi, np.array([20.0]), np.array([50.0]), n_, h_)
        H0_ = h0_grid(g_, r_, h_)
        res[h_] = [H0_[0, int(round(T / h_))] for T in (55.0, 65.0)]
    ode = [h0_ode(T, gfun, rfun) for T in (55.0, 65.0)]
    e25 = max(abs(res[0.25][i] / ode[i] - 1) for i in range(2))
    e06 = max(abs(res[0.0625][i] / ode[i] - 1) for i in range(2))
    chk("(3a) memory schedule (smoking 20-50, xi 0.3): H0 on steps h = 0.25 equals the ODE integration within 1e-3 (stated: midpoint M)", e25 < 1e-3, f"h 0.25: {e25:.1e} ; h 0.0625: {e06:.1e}")
    chk("(3b) the error falls with h (second order): h 0.0625 at least 8 times smaller than h 0.25", e06 < e25 / 8, f"ratio {e25 / max(e06, 1e-300):.1f}")
    # aspirin rising M against the ODE
    xi2, ba2, c2_ = 0.4, 0.5, 0.3
    ga = lambda s: G0 * np.exp(-c2_ * 0.5) if s >= 60 else G0
    ra = lambda s: RHO0 * np.exp(-ba2 * (1 - np.exp(-xi2 * (s - 60)))) if s >= 60 else RHO0
    resa = {}
    for h_ in (0.25, 0.0625):
        n_ = int(round(80 / h_))
        g_, r_ = asp_steps(0.5, c2_, ba2, xi2, np.array([60.0]), n_, h_)
        resa[h_] = [h0_grid(g_, r_, h_)[0, int(round(T / h_))] for T in (64.0, 68.0)]
    odea = [h0_ode(T, ga, ra) for T in (64.0, 68.0)]
    ea25 = max(abs(resa[0.25][i] / odea[i] - 1) for i in range(2))
    ea06 = max(abs(resa[0.0625][i] / odea[i] - 1) for i in range(2))
    chk("(3c) aspirin schedule (rising M, randomisation 60): h = 0.25 equals the ODE within 1e-3", ea25 < 1e-3, f"h 0.25: {ea25:.1e} ; h 0.0625: {ea06:.1e}")

    # (4) conversion constraints and calibration reproducible; links to G-T3 and to gt7_convert
    import gt3_aspirin_prediction as G3
    c3 = G3.calibrate(0.76, 5.0, 8)
    chk("(4a) G-T3 lever c0 equals gt3_aspirin_prediction.calibrate (0.871246)", abs(c0() - c3) < 1e-6, f"{c0():.6f} vs {c3:.6f}")
    chk("(4b) u = 0 aspirin, fixed lag: death OR overall 0.9665 and from year 5 0.9253 (G-T3, C-070)",
        abs(asp_or(0.0, c0(), 0.0, 1.0, "fixed", 0.0, W) - 0.9665) < 1e-3 and abs(asp_or(0.0, c0(), 0.0, 1.0, "fixed", 5.0, W) - 0.9253) < 1e-3,
        f"{asp_or(0.0, c0(), 0.0, 1.0, 'fixed', 0.0, W):.4f}, {asp_or(0.0, c0(), 0.0, 1.0, 'fixed', 5.0, W):.4f}")
    for u in (0.2, 0.5, 1.0):
        bs = solve_b_smoke(u)
        chk(f"(4c) smoking rate ratio at 60 preserved at u {u}", abs(rr_current(u, bs, 0.5, 60.0) - RR_TARGET) < 1e-9, f"b_s {bs:.4f}, target {RR_TARGET:.4f}")
    for u, xi_ in ((0.2, 0.1), (0.5, 0.5), (1.0, 2.0), (0.5, np.inf)):
        ba = solve_b_asp(u, xi_)
        chk(f"(4d) aspirin incidence OR from year 3 = 0.76 at u {u}, xi {xi_}", np.isfinite(ba) and abs(asp_or(u, c0(), ba, xi_, "exp", 3.0, W, kind="inc") - 0.76) < 1e-9, f"b_a {ba:.4f}")
    a = calib(0.45, 0.5), calib(0.45, 0.5)
    chk("(4e) calibration deterministic", a[0]["loss"] == a[1]["loss"])
    try:
        import gt7_convert as CV
        cv = CV.calib(0.4604, 1.0)
        me = calib(0.4604, np.inf)
        dsh = max(abs(cv["shares"][k] - me["shares"][k]) for k in KS)
        chk("(4f) xi = inf with the exponential lag reproduces gt7_convert at kappa 1 (shares within 0.3 points, death OR within 3e-3; convert uses a 160-node quadrature)",
            dsh < 0.3 and abs(cv["death"] - me["death"]) < 3e-3, f"shares max diff {dsh:.3f} points ; death OR {cv['death']:.4f} vs {me['death']:.4f} ; loss {cv['loss']:.3f} vs {me['loss']:.3f}")
    except Exception as e:  # noqa: BLE001
        chk("(4f) cross-check with gt7_convert", False, repr(e))

    # (5) limits and monotonicities
    chk("(5a) u = 0: xi has no role (loss identical for xi 0.1 and 2)", calib(0.0, 0.1)["loss"] == calib(0.0, 2.0)["loss"])
    b_ = solve_b_smoke(0.5)
    sh = [Smoke(0.5, b_, x, "exp", H, 90.0).share(50.0, 10) for x in (0.05, 0.2, 1.0, 5.0, np.inf)]
    chk("(5b) a slower relaxation keeps more of the excess (share at 10 y falls as xi rises)", all(sh[i] > sh[i + 1] - 1e-12 for i in range(len(sh) - 1)), " ".join(f"{100 * s:.1f}" for s in sh))
    S5 = Smoke(0.5, b_, 0.3, "exp", H, 90.0)
    shs = [S5.share(50.0, k) for k in (0.25, 1, 5, 10, 15, 30)]
    chk("(5c) share starts near 1 and falls monotonically", shs[0] > 0.98 and all(x >= y - 1e-9 for x, y in zip(shs, shs[1:])), " ".join(f"{100 * s:.1f}" for s in shs))
    chk("(5d) no exposure effect on either lever (u = 1 removes the growth multiplier, b = 0 the conversion one): rate ratio 1",
        abs(Smoke(1.0, 0.0, 0.5, "exp", H, 70.0).rr(55.0, 50.0)[1] - 1) < 1e-9)
    chk("(5e) a slower aspirin onset gives a weaker early incidence effect (OR year 0-3 closer to 1 for smaller xi, b_a re-solved)",
        asp_or(0.5, c0(), solve_b_asp(0.5, 0.1), 0.1, "exp", 0.0, 3.0, kind="inc") > asp_or(0.5, c0(), solve_b_asp(0.5, 2.0), 2.0, "exp", 0.0, 3.0, kind="inc"))
    print("\n".join(msgs))
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


# ------------------------------------------------------------------ main
def fmt_cal(o):
    sh = ", ".join(f"{k}y {o['shares'][k]:.1f}" for k in KS)
    return (f"shares % ({sh}) ; aspirin incidence OR {o['inc3']:.4f} ; death OR over {W} y {o['death']:.4f} ; current-smoker RR at 60 {o['rr60']:.4f} "
            f"(C2 {RR_TARGET:.4f}) ; loss {o['loss']:.3f}")


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    p = lambda *a: print(*a, flush=True)
    solve_b_smoke(0.5)
    p("G-T7 MECHANISM memory (conversion-competence state with gradual relaxation, rate xi) — deterministic model calculation; no data, no outcome; hypothesis generation only, no clinical claim")
    p(f"  smoking: g x exp({E2:.3f} (1-u)) while smoking; rho x exp(b_s M), M = 1 while smoking, exp(-xi (t - stop)) after; b_s solved so that the current-smoker rate ratio at 60 (smoking from 20) stays at the C2 value {RR_TARGET:.4f}")
    p(f"  aspirin: G-T3 lever c0 = {c0():.4f} (g x {np.exp(-c0()):.3f} at u = 0); g x exp(-c0 (1-u)), rho x exp(-b_a M), M = 1 - exp(-xi t); b_a solved so that the incidence OR from year 3 (window {W} y) = 0.76")
    p(f"  lag: exponential, mean 5 y, fixed. Extra free numbers: u in [0,1], xi in [{XI_LO}, {XI_HI}] per year. Steps h = {H} y, piece-wise constant rho (middle-of-step M); convergence checked in the self-test (results/gt7_memory_selftest.txt)")
    p(f"  loss = sum of squared standardised errors on shares at 1, 5, 10, 15 years (s.e. {', '.join(f'{SE_SHARE[k]:.2f}' for k in KS)} points) and ln death OR over {W} y (s.e. {SE_DEATH:.4f}) (the loss of gt7_convert)")
    p("  rivals: (R1) convert with the fixed exponential lag: u only, xi = infinity (instant step) ; (R2) conversion alone: u = 1, xi only")

    c2 = calib(0.0, 1.0)
    p("\nREFERENCE u = 0 (growth only, exponential lag): " + fmt_cal(c2))
    S2 = Smoke(0.0, 0.0, 1.0, "fixed", H, 80.0)
    p(f"REFERENCE C2 (growth only, fixed lag): shares % (1y {100 * S2.share(50.0, 1):.1f}, 5y {100 * S2.share(50.0, 5):.1f}, 10y {100 * S2.share(50.0, 10):.1f}, 15y {100 * S2.share(50.0, 15):.1f}) ; "
      f"aspirin death OR overall {asp_or(0.0, c0(), 0.0, 1.0, 'fixed', 0.0, W):.4f}, from year 5 {asp_or(0.0, c0(), 0.0, 1.0, 'fixed', 5.0, W):.4f}")

    # ---- fit on calibration only
    p("\nFIT ON THE CALIBRATION TARGETS ONLY (no held-out quantity has been computed yet)")
    uG = np.round(np.arange(0.0, 1.0001, 0.05), 10)
    xG = np.exp(np.linspace(np.log(XI_LO), np.log(XI_HI), 13))
    grid = np.array([[calib(u, x)["loss"] for x in xG] for u in uG])
    i, j = np.unravel_index(np.argmin(grid), grid.shape)
    p(f"  coarse grid ({len(uG)} u x {len(xG)} xi): best cell u {uG[i]:.2f}, xi {xG[j]:.3f}: loss {grid[i, j]:.3f}")
    best = None
    for x0 in ([uG[i], np.log(xG[j])], [0.5, np.log(0.3)], [0.8, np.log(0.1)]):
        r = minimize(loss_x, np.array(x0, float), method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-10, "maxiter": 500})
        if best is None or r.fun < best.fun:
            best = r
    uF = float(np.clip(best.x[0], 0, 1))
    xF = to_xi(best.x[1])
    mech = calib(uF, xF)
    # rival R1: u only, xi = inf
    from scipy.optimize import minimize_scalar
    r1 = minimize_scalar(lambda uu: calib(uu, np.inf)["loss"], bounds=(0.0, 1.0), method="bounded", options={"xatol": 1e-9})
    uR1 = float(r1.x)
    riv1 = calib(uR1, np.inf)
    # rival R2: u = 1, xi only
    xg = np.exp(np.linspace(np.log(XI_LO), np.log(XI_HI), 49))
    l2 = [calib(1.0, x)["loss"] for x in xg]
    r2 = minimize_scalar(lambda lx: calib(1.0, to_xi(lx))["loss"], bounds=(np.log(XI_LO), np.log(XI_HI)), method="bounded", options={"xatol": 1e-9})
    xR2 = to_xi(r2.x)
    riv2 = calib(1.0, xR2)
    p(f"FROZEN FIT mechanism memory: u = {uF:.4f} ; xi = {xF:.4f} per year (relaxation half-time ln2/xi = {np.log(2) / xF:.2f} y) ; b_s = {mech['b_s']:.4f} (rho x {np.exp(mech['b_s']):.3f}) ; "
      f"g x {np.exp(E2 * (1 - uF)):.3f} ; aspirin: g x {np.exp(-c0() * (1 - uF)):.3f}, rho x exp(-{mech['b_a']:.4f} M) (full state rho x {np.exp(-mech['b_a']):.3f})")
    p("  calibration at the frozen fit: " + fmt_cal(mech))
    okm = in_interval(mech)
    p("  inside published interval: " + " ; ".join(f"{k}: {'yes' if v else 'NO'}" for k, v in okm.items()))
    p(f"  xi interior of its box [{XI_LO}, {XI_HI}] (not within a factor 1.05 of a bound): {'yes' if XI_LO * 1.05 < xF < XI_HI / 1.05 else 'NO'}")
    p(f"FROZEN FIT rival R1 convert (u only, instant step, exponential lag): u = {uR1:.4f}")
    p("  calibration at the rival fit: " + fmt_cal(riv1))
    okr1 = in_interval(riv1)
    p("  inside published interval: " + " ; ".join(f"{k}: {'yes' if v else 'NO'}" for k, v in okr1.items()))
    p(f"FROZEN FIT rival R2 conversion alone (u = 1, xi only): xi = {xR2:.4f}")
    p("  calibration at the rival fit: " + fmt_cal(riv2))
    okr2 = in_interval(riv2)
    p("  inside published interval: " + " ; ".join(f"{k}: {'yes' if v else 'NO'}" for k, v in okr2.items()))
    p(f"  loss: mechanism {mech['loss']:.3f} ; R1 {riv1['loss']:.3f} ; R2 {riv2['loss']:.3f} ; u = 0 growth only (exponential lag) {c2['loss']:.3f}")
    reachable = all(okm.values())
    p(f"CALIBRATION REACHED (every calibration target inside its published interval): {'yes' if reachable else 'NO'}")
    p("=== FIT FROZEN AND WRITTEN; the held-out quantities are computed below, once ===")

    # ---- identifiability (calibration loss only)
    p(f"\nIDENTIFIABILITY (calibration loss only; 2-D grid u step 0.05 x {len(xG)} log-spaced xi; profile = minimum over the other number)")
    pu, pk = grid.min(axis=1), grid.min(axis=0)
    lo_all = min(mech["loss"], grid.min())
    p("  profile in u:  " + " ".join(f"{u:.2f}:{v - lo_all:.1f}" for u, v in zip(uG[::2], pu[::2])))
    p("  profile in xi: " + " ".join(f"{x:.3f}:{v - lo_all:.1f}" for x, v in zip(xG, pk)))
    rng_u, rng_x = pu.max() - lo_all, pk.max() - lo_all
    wu, wx = uG[(pu - lo_all) < CHI1], xG[(pk - lo_all) < CHI1]
    p(f"  range of the profile in u {rng_u:.2f} ; values of u within {CHI1} of the minimum: {wu.min():.2f} to {wu.max():.2f}")
    p(f"  range of the profile in xi {rng_x:.2f} ; values of xi within {CHI1} of the minimum: {wx.min():.3f} to {wx.max():.3f} (of {XI_LO} to {XI_HI})")
    flat_u, flat_x = rng_u < CHI1, rng_x < CHI1
    p(f"  flat (range below {CHI1}) in u: {'YES' if flat_u else 'no'} ; in xi: {'YES' if flat_x else 'no'}")
    n_ok = int((grid - lo_all < CHI1).sum())
    p(f"  cells of the grid within {CHI1} of the minimum: {n_ok} of {grid.size} (a ridge shows as a connected strip of u and xi)")
    ridge = [(uG[a_], xG[int(np.argmin(grid[a_]))], grid[a_].min() - lo_all) for a_ in range(len(uG)) if grid[a_].min() - lo_all < CHI1]
    p("  ridge (u, best xi, loss above the minimum): " + " ; ".join(f"({a_:.2f}, {b_:.3f}, {c_:.2f})" for a_, b_, c_ in ridge))
    d1, d2 = riv1["loss"] - mech["loss"], riv2["loss"] - mech["loss"]
    p(f"RIVAL R1 (convert, exponential lag, one number): loss difference rival minus mechanism {d1:.3f} (bar {CHI1}) ; rival reaches calibration: {'yes' if all(okr1.values()) else 'NO'} ; "
      f"rival fits equally well: {'YES' if d1 < CHI1 else 'no'}")
    p(f"RIVAL R2 (conversion alone, one number): loss difference {d2:.3f} ; reaches calibration: {'yes' if all(okr2.values()) else 'NO'} ; fits equally well: {'YES' if d2 < CHI1 else 'no'}")
    p("  (the rival R1 loss of gt7_convert at kappa 1 was 3.88; the difference needed for memory to add something is more than 3.84 with xi interior)")

    # ---- held-out, once
    p("\nHELD-OUT QUANTITIES (computed once, from the frozen fit; never used to choose a value)")
    hl = {s: halflife(s, uF, mech["b_s"], xF)[0] for s in HALF}
    d5 = asp_or(uF, c0(), mech["b_a"], xF, "exp", 5.0, W)
    p(f"  half-life of the excess, smoking from 20, stop age 40: {hl[40.0]:.2f} years (published under 50: {HALF[40.0]}; band +-30 %: {HALF[40.0] * 0.7:.3f} to {HALF[40.0] * 1.3:.3f})")
    p(f"  half-life of the excess, smoking from 20, stop age 70: {hl[70.0]:.2f} years (published 70 and over: {HALF[70.0]}; band +-30 %: {HALF[70.0] * 0.7:.3f} to {HALF[70.0] * 1.3:.3f})")
    p(f"  aspirin cancer-death OR from year 5 over the {W}-year window: {d5:.4f} (published 0.63, 0.49-0.82; C2 growth-only 0.925)")
    ok5 = PUB_ASP["death5"][1] <= d5 <= PUB_ASP["death5"][2]
    p(f"  inside the published interval: aspirin year-5 OR {'yes' if ok5 else 'NO'}")
    inb = {s: (HALF[s] * (1 - HALF_BAND) <= hl[s] <= HALF[s] * (1 + HALF_BAND)) if np.isfinite(hl[s]) else False for s in HALF}   # arithmetic band 0.7 to 1.3 x the published point, as declared in round 1
    for s in HALF:
        p(f"  half-life stop {s:.0f}: ratio to published {hl[s] / HALF[s]:.2f} ; inside the declared +-30 % band: {'yes' if inb[s] else 'NO'}")
    order = hl[40.0] < hl[70.0]
    p(f"  order (shorter half-life for the earlier stop, as published): {'yes' if order else 'NO'} ; ratio 70/40 {hl[70.0] / hl[40.0]:.2f} (published 1.86)")
    p(f"  aspirin death OR by onset year (same fit): from year 3 {asp_or(uF, c0(), mech['b_a'], xF, 'exp', 3.0, W):.4f} ; from year 5 {d5:.4f} ; overall {mech['death']:.4f}")
    gm = guard_min(uF, mech["b_s"], xF)
    p(f"  guard: smallest share on stops 40-70, 1-30 y after stopping {gm:.2f} % -> {'no failure of the biology' if gm >= 0 else 'FAILURE OF THE BIOLOGY (former below never smoker)'}")
    p("\nSCALE (not used for selection): same held-out quantities for the rivals")
    for name, (uu, xx, o) in (("R1 convert", (uR1, np.inf, riv1)), ("R2 conversion alone", (1.0, xR2, riv2)), ("growth only, exponential lag", (0.0, 1.0, c2))):
        hh = {s: halflife(s, uu, o["b_s"], xx)[0] for s in HALF}
        p(f"  {name}: half-life 40 / 70 = {hh[40.0]:.2f} / {hh[70.0]:.2f} y ; aspirin OR from year 5 {asp_or(uu, c0(), o['b_a'], xx, 'exp', 5.0, W):.4f}")
    p("  C2 (fixed lag): half-life 40 / 70 = 18.31 / 26.04 years (gt7_convert log) ; OR from year 5 0.9253")

    # ---- convergence at the frozen fit
    p("\nCONVERGENCE OF THE STEPS AT THE FROZEN FIT (check only; the fit is not redone)")
    mf = calib(uF, xF, h=0.125)
    sh_f = ", ".join(f"{mf['shares'][k]:.2f}" for k in KS)
    sh_c = ", ".join(f"{mech['shares'][k]:.2f}" for k in KS)
    p(f"  h = 0.125: shares {sh_f} (h = 0.25: {sh_c}) ; death OR {mf['death']:.5f} (h = 0.25: {mech['death']:.5f}) ; inc3 {mf['inc3']:.6f}")
    p("  fine ODE integration of H0 under the frozen schedule is in the self-test (3a, 3c)")

    # ---- verdict
    p("\n" + "=" * 78)
    ident = not (flat_u or flat_x)
    held_ok = ok5 and order and inb[40.0] and inb[70.0]
    interior = XI_LO * 1.05 < xF < XI_HI / 1.05
    adds = (d1 > CHI1) and interior
    p(f"CALIBRATION {'reached' if reachable else 'NOT reached'} ; HELD-OUT {'inside (half-lives within 30 % of the published, year-5 OR inside interval)' if held_ok else 'NOT all inside'} ; "
      f"IDENTIFIABLE {'yes' if ident else 'NO (flat profile)'} ; ADDS TO R1 (loss gain above {CHI1} with xi interior) {'yes' if adds else 'NO'}")
    if not reachable:
        v = "UNREACHABLE (calibration not inside every published interval)"
    elif not held_ok:
        v = "REFUTED AS A DESCRIPTION (fits calibration, fails a held-out target)"
    elif not ident:
        v = "UNIDENTIFIABLE (flat profile)"
    elif not adds:
        v = "NOT SUPERIOR TO THE 1-NUMBER RIVAL (convert with an instant step fits calibration equally well)"
    else:
        v = "SURVIVES (a candidate, never a conclusion)"
    p("VERDICT (rule of section 9, applied mechanically): " + v)
    p("RESULT JSON " + repr({"u": uF, "xi": xF, "loss": mech["loss"], "R1_loss": riv1["loss"], "R2_loss": riv2["loss"], "hl40": hl[40.0], "hl70": hl[70.0], "asp_or5": d5,
                              "flat_u": bool(flat_u), "flat_xi": bool(flat_x), "reachable": bool(reachable), "equal_R1": bool(d1 < CHI1)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
