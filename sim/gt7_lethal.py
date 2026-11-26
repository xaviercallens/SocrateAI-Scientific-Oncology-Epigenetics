#!/usr/bin/env python3
"""G-T7, mechanism "lethal": the exposure changes how lethal a malignant cell is when it arises, and death follows after a Gamma-distributed lag.

    python3 -P sim/gt7_lethal.py --selftest > results/gt7_lethal_selftest.txt
    python3 -P sim/gt7_lethal.py            > results/gt7_lethal_log.txt

Deterministic; no data, no NHANES outcome. Hypothesis generation only, no clinical claim, no advice.

Model. C2 of sim/cell_level_model.py (closed form) gives the rate of first malignant cells at age s, I(s) = Hcum'(s) with lag 0, from the person's own
exposure history. Here the death rate at age T is

    d(T) = integral over lag l of  Gamma(l; mean 5, shape kappa) * I(T - l) * m(T - l)^lambda ,

m(s) = the multiplier of g in force when the cell arose (smoking: exp(e2) between start and stop; aspirin: exp(-c) from randomisation; otherwise 1).
kappa -> infinity is the fixed 5-year lag of C2; lambda = 0 switches the lethality off. Two extra numbers: lambda in [0, 6], kappa in [1, 40].
Frozen from E21: g 0.088, rho, M, s, latency mean 5 (P.truth). Constraint, not a free number: for every (lambda, kappa) the smoking multiplier e2 on g
is re-solved so that the current-smoker rate ratio at age 60 (smoking from 20) equals the value of C2 at lambda = 0 and a fixed lag (computed here).

Numerics: integral over s = T - l on a 0.05-year grid, trapezoid within each exposure region (m is constant in a region, so the step of m^lambda sits on
a region boundary); I from C.hazard (lag 0). kappa = infinity uses the exact C2 call (selftest limit).

Calibration targets (fitted): share of the smoking excess remaining 1, 5, 10, 15 years after stopping at 50 (81.4, 57.2, 36.9, 26.7 %), aspirin cancer-death
OR 0.85 over 8 years; the aspirin multiplier is calibrated on the incidence OR 0.76 (window year 3 to 8) exactly as in gt3_aspirin_prediction.py
(lag 0, incidence does not depend on the two extra numbers). Aspirin reading of this mechanism: g multiplied by exp(-c) AND lethality of arising cells
multiplied by exp(-c)^lambda. Loss = sum of squared logs of model/published over the 5 targets (equal weights).
Held out (computed once, after the fit is written to the log): half-life of the excess for stop age 40 and 70 (smoking from 20) and the aspirin death
OR from year 5. Sensitivity (declared before running): the same fit on stop ages 40, 50, 60 (12 share points + aspirin).
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize, minimize_scalar
from scipy.special import gammaln, gammainc

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import gt2_prediction as G2           # noqa: E402
import gt3_aspirin_prediction as G3   # noqa: E402

DS = 0.05
MEAN_LAG = 5.0
TH_BASE = P.truth(0.088)
INF = np.inf
START_SMOKING = 20.0
PUB_SHARE = {1: 81.4, 5: 57.2, 10: 36.9, 15: 26.7}
PUB_SHARE_INT = {1: (64.1, 98.2), 5: (45.7, 67.3), 10: (28.3, 47.9), 15: (20.2, 34.3)}
PUB_ASP = {"inc3": 0.76, "death": 0.85, "death_int": (0.76, 0.96), "death5": 0.63, "death5_int": (0.49, 0.82)}
PUB_HALF = {"u50": 6.98, "o70": 12.99}
LAM_BOX, KAP_BOX = (0.0, 6.0), (1.0, 40.0)
FLAT_TOL = 0.05                       # = five targets each off by 10 % in the log: the whole box must move the loss by more than this
KS = (1, 5, 10, 15)
RR60_TARGET = float(G2.rr(TH_BASE, 60.0, 60.0, C.LAG)[1])    # current smoker at 60 against never, C2, fixed lag 5 (about 1.98)


def th_with(e2):
    th = TH_BASE.copy()
    th[9] = e2
    return th


def Ifun(th, s, s0, s1, male=0.0):
    """Rate of first malignant cells (lag 0) at ages s, for a person with the exposure period [s0, s1)."""
    s = np.asarray(s, float)
    n = len(s)
    D = {"s0": np.full(n, s0, float), "s1": np.full(n, s1, float), "male": np.full(n, male), "dose": np.zeros(n), "infl": np.zeros(n)}
    out = np.asarray(C.hazard(th, s, D, 0.0), float)
    return np.where(s <= 2 * C.EPS, 0.0, out)


def gpdf(x, kappa):
    th = MEAN_LAG / kappa
    x = np.asarray(x, float)
    out = np.zeros_like(x)
    pos = x > 0
    out[pos] = np.exp((kappa - 1) * np.log(x[pos]) - x[pos] / th - gammaln(kappa) - kappa * np.log(th))
    if kappa == 1.0:
        out[x == 0] = 1.0 / th
    return out


def gcdf(x, kappa):
    x = np.asarray(x, float)
    return np.where(x > 0, gammainc(kappa, np.maximum(x, 0.0) * kappa / MEAN_LAG), 0.0)


class Hist:
    """Malignancy-rate curve on the grid for one exposure history, with the lethality multiplier M = exp(th[9]) inside [s0, s1)."""

    def __init__(self, th, s0, s1, smax, male=0.0):
        self.n = int(round(smax / DS)) + 1
        self.s = np.arange(self.n) * DS
        self.I = Ifun(th, self.s, s0, s1, male)
        self.M = float(np.exp(th[9]))
        for b in (s0, s1):
            if np.isfinite(b):
                assert abs(b / DS - round(b / DS)) < 1e-9, "exposure dates must sit on the grid"
        self.i0 = int(round(s0 / DS)) if np.isfinite(s0) else None
        self.i1 = int(round(s1 / DS)) if np.isfinite(s1) else None

    def weights(self, jT, lam):
        """Trapezoid weights on grid points 0..jT, each exposure region weighted with its own m^lambda."""
        if self.i0 is None:
            regs = [(0, jT, 1.0)]
        else:
            i1 = self.i1 if self.i1 is not None else 10 ** 9
            regs = [(0, self.i0, 1.0), (self.i0, i1, self.M ** lam), (i1, jT, 1.0)]
        w = np.zeros(jT + 1)
        for ia, ib, mv in regs:
            ia, ib = min(ia, jT), min(ib, jT)
            if ib > ia:
                tw = np.full(ib - ia + 1, DS)
                tw[0] *= 0.5
                tw[-1] *= 0.5
                w[ia:ib + 1] += mv * tw
        return w

    def rate(self, T, lam, kappa):
        jT = int(round(T / DS))
        assert jT < self.n and abs(T / DS - jT) < 1e-9
        w = self.weights(jT, lam) * self.I[:jT + 1]
        return float(np.dot(w, gpdf(T - self.s[:jT + 1], kappa)))

    def cum_inc(self, T):
        """Cumulative malignancy count with no lag (incidence)."""
        jT = int(round(T / DS))
        return float(np.dot(self.weights(jT, 0.0), self.I[:jT + 1]))

    def cum(self, T, lam, kappa):
        jT = int(round(T / DS))
        assert jT < self.n and abs(T / DS - jT) < 1e-9
        w = self.weights(jT, lam) * self.I[:jT + 1]
        return float(np.dot(w, gcdf(T - self.s[:jT + 1], kappa)))


def exact_rate(th, T, s0, s1):
    """C2 with the fixed lag (the kappa = infinity limit, lambda = 0)."""
    D = {"s0": np.array([s0], float), "s1": np.array([s1], float), "male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)}
    return float(C.hazard(th, np.array([T], float), D, C.LAG)[0])


# --------------------------------------------------------------------------------------------- smoking part
def rr_pair(e2, lam, kappa, stop, ks, start=START_SMOKING):
    """(RR former, RR current) at ages stop + k, k in ks, against a never smoker of the same sex."""
    th = th_with(e2)
    if np.isinf(kappa):
        assert lam == 0.0
        out = []
        for k in ks:
            T = stop + k
            n = exact_rate(th, T, INF, INF)
            out.append((exact_rate(th, T, start, stop) / n, exact_rate(th, T, start, INF) / n))
        return out
    smax = stop + max(ks)
    nev, cur, frm = Hist(th, INF, INF, smax), Hist(th, start, INF, smax), Hist(th, start, stop, smax)
    out = []
    for k in ks:
        T = stop + k
        n = nev.rate(T, lam, kappa)
        out.append((frm.rate(T, lam, kappa) / n, cur.rate(T, lam, kappa) / n))
    return out


def rr60(e2, lam, kappa):
    return rr_pair(e2, lam, kappa, 60.0, (0,))[0][1]


def solve_e2(lam, kappa):
    """Smoking multiplier (log) on g so that the current-smoker rate ratio at 60 equals RR60_TARGET; nan if it cannot be reached."""
    f = lambda e: rr60(e, lam, kappa) - RR60_TARGET
    lo, hi = 1e-9, 2.5
    if f(lo) > 0 or f(hi) < 0:
        return float("nan")
    return float(brentq(f, lo, hi, xtol=1e-12, rtol=1e-12))


def shares(e2, lam, kappa, stop, ks):
    return [100.0 * (f - 1.0) / (c - 1.0) for f, c in rr_pair(e2, lam, kappa, stop, ks)]


def halflife(e2, lam, kappa, stop, kmax=50.0, step=0.25):
    ks = np.arange(0.0, kmax + 1e-9, step)
    sh = np.array(shares(e2, lam, kappa, stop, tuple(ks)))
    below = np.where(sh < 50.0)[0]
    if len(below) == 0:
        return float("inf")
    j = below[0]
    if j == 0:
        return 0.0
    return float(ks[j - 1] + step * (sh[j - 1] - 50.0) / (sh[j - 1] - sh[j]))


# --------------------------------------------------------------------------------------------- aspirin part
class Asp:
    """Aspirin curves for ages 50..70 at randomisation and both sexes; c from the incidence OR 0.76 (window 3..8), as gt3 (lag 0)."""
    c = None
    cache = {}

    @classmethod
    def setup(cls):
        if cls.c is None:
            cls.c = float(G3.calibrate(0.76, 5.0, 8))
        return cls.c

    @classmethod
    def curves(cls):
        c = cls.setup()
        if "ctrl" in cls.cache:
            return cls.cache
        th = TH_BASE.copy()
        th[9] = -c
        fac = {0.0: 1.0, 1.0: float(np.exp(th[1] - th[0]))}
        cls.cache["ctrl"] = {m: Hist(th, INF, INF, 78.0, 0.0) for m in (0.0,)}
        cls.cache["tr"] = {a: Hist(th, a, INF, a + 8.0, 0.0) for a in G3.AGES}
        cls.cache["fac"] = fac
        return cls.cache

    @classmethod
    def or_window(cls, lam, kappa, t_from, t_to, what="death"):
        """Treated / control ratio of expected events in [t_from, t_to] after randomisation (sum over persons, both sexes)."""
        cc = cls.curves()
        ctrl = cc["ctrl"][0.0]
        num = den = 0.0
        for male, f in cc["fac"].items():
            for a in G3.AGES:
                tr = cc["tr"][a]
                for hist, sign_arm in ((tr, "tr"), (ctrl, "co")):
                    if what == "death":
                        v = hist.cum(a + t_to, lam if sign_arm == "tr" else 0.0, kappa) - hist.cum(a + t_from, lam if sign_arm == "tr" else 0.0, kappa)
                    else:
                        v = hist.cum_inc(a + t_to) - hist.cum_inc(a + t_from)
                    if sign_arm == "tr":
                        num += f * v
                    else:
                        den += f * v
        return num / den


def asp_death_or_exact(t_from, t_to):
    """kappa = infinity, lambda = 0: the gt3 calculation itself (fixed lag 5)."""
    return float(G3.ratio(Asp.setup(), C.LAG, t_from, t_to))


# --------------------------------------------------------------------------------------------- loss
def loss_terms(lam, kappa, stops=(50.0,)):
    e2 = solve_e2(lam, kappa)
    if not np.isfinite(e2):
        return None, e2
    t = []
    for stop in stops:
        for k, sh in zip(KS, shares(e2, lam, kappa, stop, KS)):
            t.append(np.log(max(sh, 1e-6) / PUB_SHARE[k]))
    asp = Asp.or_window(lam, kappa, 0.0, 8.0) if not np.isinf(kappa) else asp_death_or_exact(0.0, 8.0)
    t.append(np.log(asp / PUB_ASP["death"]))
    return np.array(t), e2


def loss(lam, kappa, stops=(50.0,)):
    t, e2 = loss_terms(lam, kappa, stops)
    return 1e3 if t is None else float(np.sum(t * t))


def fit(stops=(50.0,), starts=((1.5, 3.0),)):
    """Grid, then bounded Nelder-Mead from the best grid cells and the declared start (lambda 1.5, kappa 3); parametrised in (lambda, log kappa)."""
    lams = np.linspace(LAM_BOX[0], LAM_BOX[1], 25)
    kaps = np.geomspace(KAP_BOX[0], KAP_BOX[1], 15)
    G = np.array([[loss(l, k, stops) for k in kaps] for l in lams])
    order = np.dstack(np.unravel_index(np.argsort(G, axis=None), G.shape))[0][:3]
    st = [(lams[i], kaps[j]) for i, j in order] + list(starts)
    best = None
    for l0, k0 in st:
        f = lambda v: loss(v[0], float(np.exp(v[1])), stops)
        r = minimize(f, [l0, np.log(k0)], method="Nelder-Mead", bounds=[LAM_BOX, (0.0, np.log(KAP_BOX[1]))],
                     options={"xatol": 1e-6, "fatol": 1e-10, "maxfev": 600})
        if best is None or r.fun < best.fun:
            best = r
    return float(best.x[0]), float(np.exp(best.x[1])), float(best.fun), (lams, kaps, G)


def fit_rival(stops=(50.0,)):
    """lagdist: lambda = 0, kappa only (1 number)."""
    ks = np.geomspace(KAP_BOX[0], KAP_BOX[1], 25)
    L = [loss(0.0, k, stops) for k in ks]
    j = int(np.argmin(L))
    lo, hi = np.log(ks[max(j - 1, 0)]), np.log(ks[min(j + 1, len(ks) - 1)])
    r = minimize_scalar(lambda v: loss(0.0, float(np.exp(v)), stops), bounds=(lo, hi), method="bounded", options={"xatol": 1e-9})
    return float(np.exp(r.x)), float(r.fun)


def inside(x, iv):
    return iv[0] <= x <= iv[1]


# --------------------------------------------------------------------------------------------- selftest
def selftest():
    ok = []

    def chk(name, cond, msg=""):
        ok.append(bool(cond))
        print(f"  [{'PASS' if cond else 'FAIL'}] {name} {msg}")

    print("G-T7 lethal: selftest")
    # (a) extra numbers off (lambda = 0, kappa = infinity) reproduce C2, gt2 and gt3 to 1e-9
    th = TH_BASE.copy()
    d = 0.0
    for T, s0, s1 in ((60.0, INF, INF), (60.0, 20.0, 60.0), (65.0, 20.0, 50.0), (80.0, 20.0, 40.0), (70.0, 55.0, INF)):
        D = {"s0": np.array([s0]), "s1": np.array([s1]), "male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)}
        d = max(d, abs(exact_rate(th, T, s0, s1) / float(C.hazard(th, np.array([T]), D, C.LAG)[0]) - 1))
    chk("(a1) exact path = C.hazard with lag 5", d < 1e-9, f"max relative difference {d:.1e}")
    d = 0.0
    for stop in (40.0, 50.0, 60.0):
        for k in G2.KS:
            f, c = rr_pair(0.219, 0.0, INF, stop, (k,))[0]
            f2, c2 = G2.rr(th, stop + k, stop, C.LAG)
            d = max(d, abs(f - f2), abs(c - c2))
    chk("(a2) rate ratios = gt2_prediction.rr", d < 1e-9, f"max absolute difference {d:.1e}")
    e2 = solve_e2(0.0, INF)
    chk("(a3) the constraint returns e2 = 0.219 at lambda 0, kappa infinity", abs(e2 - 0.219) < 1e-9, f"e2 {e2:.9f}")
    c = Asp.setup()
    d = abs(asp_death_or_exact(0.0, 8.0) - G3.ratio(c, 5.0, 0.0, 8.0)) + abs(asp_death_or_exact(5.0, 8.0) - G3.ratio(c, 5.0, 5.0, 8.0))
    chk("(a4) aspirin death OR (kappa infinity) = gt3 ratio", d < 1e-9, f"difference {d:.1e}; death OR overall {asp_death_or_exact(0.0, 8.0):.4f}, from year 5 {asp_death_or_exact(5.0, 8.0):.4f}")
    chk("(a5) aspirin incidence OR from year 3 over 8 years = 0.76", abs(G3.ratio(c, 0.0, 3.0, 8.0) - 0.76) < 1e-6, f"c {c:.5f}, multiplier {np.exp(-c):.3f}")
    inc_grid = Asp.or_window(0.0, 1.0, 3.0, 8.0, what="inc")
    chk("(a6) grid incidence OR (lag 0, trapezoid) = gt3 exact", abs(inc_grid - 0.76) < 1e-4, f"grid {inc_grid:.6f}")

    # (b) large kappa approaches the fixed lag (lambda = 0)
    kk = 2000.0
    th2 = th_with(0.219)
    d = 0.0
    dk = 0.0
    for stop, k in ((50.0, 1), (50.0, 10), (50.0, 15), (60.0, 10), (40.0, 5), (50.0, 5)):
        f, cc = rr_pair(0.219, 0.0, kk, stop, (k,))[0]
        f2, c2 = G2.rr(th2, stop + k, stop, C.LAG)
        (dk := max(dk, abs(f - f2), abs(cc - c2))) if k == 5 else None
        if k != 5:
            d = max(d, abs(f - f2), abs(cc - c2))
    chk("(b1) kappa 2000, lambda 0: rate ratios within 1e-3 of C2 away from k = lag", d < 1e-3, f"max absolute difference {d:.1e}; at k = 5 = the lag itself (kink of the fixed-lag former-smoker curve, smoothed by the lag spread sd 0.11): {dk:.1e}")
    d = abs(Asp.or_window(0.0, kk, 0.0, 8.0) - asp_death_or_exact(0.0, 8.0)) + abs(Asp.or_window(0.0, kk, 5.0, 8.0) - asp_death_or_exact(5.0, 8.0))
    chk("(b2) kappa 2000, lambda 0: aspirin death ORs within 1e-3 of gt3", d < 1e-3, f"sum of differences {d:.1e}")
    d40 = max(abs(rr_pair(0.219, 0.0, 40.0, 50.0, (k,))[0][1] - G2.rr(th2, 50.0 + k, 50.0, C.LAG)[1]) for k in (1, 10))
    d40a = abs(Asp.or_window(0.0, 40.0, 0.0, 8.0) - asp_death_or_exact(0.0, 8.0))
    chk("(b3) kappa 40, lambda 0 (the spec's limit): current-smoker RR and aspirin overall OR within 5e-3 (1e-3 is not reachable at kappa 40: the lag sd is 0.79 y; the difference is the smoothing itself, grid-converged)", d40 < 5e-3 and d40a < 5e-3, f"differences {d40:.1e} and {d40a:.1e}")

    # (c) the grid integral equals an independent adaptive quadrature of the definition
    from scipy.integrate import quad
    th3 = th_with(0.3)
    lam, kap, T, s0, s1 = 2.0, 3.0, 58.0, 20.0, 50.0
    M = float(np.exp(th3[9]))
    f = lambda l: float(gpdf(np.array([l]), kap)[0] * Ifun(th3, [T - l], s0, s1)[0] * (M if s0 <= T - l < s1 else 1.0) ** lam)
    pts = [T - s1, T - s0]
    qv = sum(quad(f, a, b, limit=400, epsabs=1e-13, epsrel=1e-11)[0] for a, b in ((0.0, pts[0]), (pts[0], pts[1]), (pts[1], T)))
    gv = Hist(th3, s0, s1, 60.0).rate(T, lam, kap)
    chk("(c1) grid integral = adaptive quadrature of the definition", abs(gv / qv - 1) < 2e-4, f"relative difference {abs(gv / qv - 1):.1e}")
    cv = Hist(th3, s0, s1, 60.0).cum(T, lam, kap)
    Hh = Hist(th3, s0, s1, 60.0)
    grid_T = np.arange(0.0, T + 1e-9, 0.05)
    rr_ = np.array([Hh.rate(t, lam, kap) for t in grid_T])
    cn = float(np.trapz(rr_, grid_T))
    chk("(c2) cumulative death hazard = integral of the rate", abs(cv / cn - 1) < 2e-3, f"relative difference {abs(cv / cn - 1):.1e}")

    # (d) limits and monotone shares
    mono = True
    worst = ""
    for lam_, kap_ in ((0.0, INF), (0.0, 3.0), (1.5, 3.0), (3.0, 2.0), (6.0, 1.0), (2.0, 40.0), (0.5, 10.0)):
        e = solve_e2(lam_, kap_)
        ks_ = tuple(range(0, 31))
        sh = shares(e, lam_, kap_, 50.0, ks_) if np.isfinite(e) else None
        if sh is None:
            continue
        m = abs(sh[0] - 100) < 1e-4 and all(a >= b - 1e-9 for a, b in zip(sh, sh[1:])) and sh[-1] >= 0
        if not m:
            mono, worst = False, f"lambda {lam_} kappa {kap_}"
    chk("(d1) shares monotone in k, equal to 100 % at k = 0, for 7 settings", mono, worst)
    e0 = solve_e2(0.0, 3.0)
    chk("(d2) the constraint holds at an interior setting", abs(rr60(solve_e2(1.5, 3.0), 1.5, 3.0) - RR60_TARGET) < 1e-9, f"target {RR60_TARGET:.4f}")
    big = shares(solve_e2(6.0, 1.0), 6.0, 1.0, 50.0, (1, 5, 10, 15))
    small = shares(solve_e2(0.0, 40.0), 0.0, 40.0, 50.0, (1, 5, 10, 15))
    chk("(d3) strong lethality with a wide lag spread decays faster than none", all(b < s for b, s in zip(big, small)), f"{[round(x, 1) for x in big]} vs {[round(x, 1) for x in small]}")
    chk("(d4) lambda raises the aspirin effect (death OR falls as lambda rises), kappa 3", Asp.or_window(2.0, 3.0, 0.0, 8.0) < Asp.or_window(0.0, 3.0, 0.0, 8.0))
    # (e) reproducibility of the calibration targets: the loss is a pure function
    chk("(e) loss is deterministic", loss(1.5, 3.0) == loss(1.5, 3.0), f"loss(1.5, 3) = {loss(1.5, 3.0):.6f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


# --------------------------------------------------------------------------------------------- main
def main():
    out = print
    out("G-T7 MECHANISM LETHAL: exposure changes the lethality of a malignant cell when it arises; death after a Gamma-distributed lag (mean 5 years, shape kappa)")
    out("  deterministic, no data, no outcome read; hypothesis generation only, no clinical claim; E21 numbers frozen (g 0.088, r, rho, M, s, latency 5), smoking from age 20")
    c = Asp.setup()
    out(f"\nCONTROLS AND FIXED QUANTITIES")
    out(f"  current-smoker rate ratio at 60 (C2, lambda 0, fixed lag 5) = {RR60_TARGET:.4f}  [the constraint target; gt2_prediction prints x1.98, the task text said about 2.05: the model's own value is used]")
    out(f"  aspirin: incidence OR 0.76 from year 3 over 8 years gives c = {c:.5f}, multiplier on g exp(-c) = {np.exp(-c):.3f}; lethality of arising cells multiplied by exp(-c)^lambda")
    out(f"  C2 baseline (lambda 0, kappa infinity): shares at stop 50, k = 1, 5, 10, 15: " + ", ".join(f"{x:.1f}" for x in shares(0.219, 0.0, INF, 50.0, KS))
        + f" % ; aspirin death OR overall {asp_death_or_exact(0.0, 8.0):.3f}, from year 5 {asp_death_or_exact(5.0, 8.0):.3f}")
    out(f"  published calibration: shares {PUB_SHARE} % ; aspirin death OR overall {PUB_ASP['death']} {PUB_ASP['death_int']}; held out: half-life under 50 {PUB_HALF['u50']} y, 70 and over {PUB_HALF['o70']} y, aspirin death OR from year 5 {PUB_ASP['death5']} {PUB_ASP['death5_int']}")

    out("\nSTEP 2: FIT ON THE CALIBRATION TARGETS ONLY (stop age 50: shares at 1, 5, 10, 15 years; aspirin death OR overall 0.85); loss = sum of squared logs of model/published")
    lam, kap, L, (lams, kaps, G) = fit()
    e2 = solve_e2(lam, kap)
    t, _ = loss_terms(lam, kap)
    sh = shares(e2, lam, kap, 50.0, KS)
    asp_all = Asp.or_window(lam, kap, 0.0, 8.0)
    asp_inc = Asp.or_window(lam, kap, 3.0, 8.0, what="inc")
    out(f"  MECHANISM lethal: lambda = {lam:.4f} ; kappa = {kap:.4f} ; re-solved e2 = {e2:.4f} (smoking multiplier on g {np.exp(e2):.4f}, against 1.2450 in C2) ; loss {L:.5f}")
    out(f"  calibration fitted: shares at 1, 5, 10, 15 = " + ", ".join(f"{x:.1f}" for x in sh) + f" % ; aspirin incidence OR from year 3 {asp_inc:.3f} ; aspirin death OR overall {asp_all:.3f}")
    rk, rL = fit_rival()
    re2 = solve_e2(0.0, rk)
    rsh = shares(re2, 0.0, rk, 50.0, KS)
    rasp = Asp.or_window(0.0, rk, 0.0, 8.0)
    out(f"  RIVAL lagdist (lambda 0, kappa only): kappa = {rk:.4f} ; re-solved e2 = {re2:.4f} ; loss {rL:.5f} ; shares " + ", ".join(f"{x:.1f}" for x in rsh) + f" % ; aspirin death OR overall {rasp:.3f}")
    stB = (40.0, 50.0, 60.0)
    lB, kB, LB, _ = fit(stB)
    out(f"  SENSITIVITY (declared beforehand): fit on stop ages 40, 50, 60 (12 share points + aspirin): lambda {lB:.4f}, kappa {kB:.4f}, loss {LB:.5f}")
    inside_cal = all(inside(s, PUB_SHARE_INT[k]) for s, k in zip(sh, KS)) and inside(asp_all, PUB_ASP["death_int"])
    out("  every calibration target inside its published interval: " + ("YES" if inside_cal else "NO") + "  (" + "; ".join(
        f"k={k}: {s:.1f} in {PUB_SHARE_INT[k]}: {'in' if inside(s, PUB_SHARE_INT[k]) else 'OUT'}" for s, k in zip(sh, KS)) + f"; aspirin overall {asp_all:.3f} in {PUB_ASP['death_int']}: {'in' if inside(asp_all, PUB_ASP['death_int']) else 'OUT'})")
    out("\nFROZEN: " + f"lambda {lam:.4f}, kappa {kap:.4f}, e2 {e2:.4f} ; rival kappa {rk:.4f}.  Nothing below is used to change these numbers.")

    out("\nSTEP 3: HELD-OUT QUANTITIES (computed once, after the freeze)")
    h_u50, h_o70 = halflife(e2, lam, kap, 40.0), halflife(e2, lam, kap, 70.0)
    d5 = Asp.or_window(lam, kap, 5.0, 8.0)
    r_u50, r_o70 = halflife(re2, 0.0, rk, 40.0), halflife(re2, 0.0, rk, 70.0)
    rd5 = Asp.or_window(0.0, rk, 5.0, 8.0)
    c2_u50, c2_o70 = halflife(0.219, 0.0, INF, 40.0), halflife(0.219, 0.0, INF, 70.0)
    c2_d5 = asp_death_or_exact(5.0, 8.0)
    out(f"  half-life of the excess, stop at 40 (under 50 group): mechanism {h_u50:.2f} y ; rival {r_u50:.2f} y ; C2 {c2_u50:.2f} y ; published {PUB_HALF['u50']} y")
    out(f"  half-life of the excess, stop at 70 (70 and over):     mechanism {h_o70:.2f} y ; rival {r_o70:.2f} y ; C2 {c2_o70:.2f} y ; published {PUB_HALF['o70']} y")
    out(f"  aspirin death OR from year 5 (window 5 to 8):          mechanism {d5:.3f} ; rival {rd5:.3f} ; C2 {c2_d5:.3f} ; published {PUB_ASP['death5']} {PUB_ASP['death5_int']}")
    flat_age = abs(h_o70 - h_u50) < 1.0
    out(f"  half-life by age: mechanism ratio (70 / 40) = {h_o70 / h_u50:.2f} against published {PUB_HALF['o70'] / PUB_HALF['u50']:.2f}; flat (difference under 1 year): {'YES' if flat_age else 'no'}")
    out("  per-age shares of the mechanism at k = 1, 5, 10, 15 (stop 40, 50, 60, 70):")
    for stop in (40.0, 50.0, 60.0, 70.0):
        out(f"    stop {stop:.0f}: " + ", ".join(f"{x:.1f}" for x in shares(e2, lam, kap, stop, KS)))
    ho_pass = {
        "half-life under 50 within 25 % of 6.98": abs(h_u50 / PUB_HALF["u50"] - 1) <= 0.25,
        "half-life 70 and over within 25 % of 12.99": abs(h_o70 / PUB_HALF["o70"] - 1) <= 0.25,
        "aspirin death OR from year 5 inside 0.49-0.82": inside(d5, PUB_ASP["death5_int"]),
    }
    out("  held-out rows (the half-life intervals by age are not in the source notes, so a +/-25 % band is used here and labelled as such): " + "; ".join(f"{k}: {'met' if v else 'NOT met'}" for k, v in ho_pass.items()))

    out("\nSTEP 4: IDENTIFIABILITY AND RIVAL")
    prof_l, prof_k = [], []
    for l0 in np.linspace(0, 6, 13):
        r = minimize_scalar(lambda v: loss(l0, float(np.exp(v))), bounds=(0.0, np.log(KAP_BOX[1])), method="bounded", options={"xatol": 1e-4})
        prof_l.append((l0, float(np.exp(r.x)), float(r.fun)))
    for k0 in np.geomspace(1, 40, 11):
        r = minimize_scalar(lambda v: loss(v, k0), bounds=(0.0, 6.0), method="bounded", options={"xatol": 1e-4})
        prof_k.append((k0, float(r.x), float(r.fun)))
    out("  profile loss in lambda (kappa re-optimised): lambda, best kappa, loss")
    for l0, kb, lv in prof_l:
        out(f"    {l0:5.2f}  {kb:7.3f}  {lv:.5f}")
    out("  profile loss in kappa (lambda re-optimised): kappa, best lambda, loss")
    for k0, lb, lv in prof_k:
        out(f"    {k0:7.3f}  {lb:6.3f}  {lv:.5f}")
    pl = np.array([x[2] for x in prof_l])
    pk = np.array([x[2] for x in prof_k])
    lmin = min(L, pl.min(), pk.min())
    flat_l = (pl.max() - lmin) < FLAT_TOL
    flat_k = (pk.max() - lmin) < FLAT_TOL
    wl = np.mean(pl - lmin <= FLAT_TOL)
    wk = np.mean(pk - lmin <= FLAT_TOL)
    out(f"  loss range across the box: lambda profile {pl.min():.5f} to {pl.max():.5f} ; kappa profile {pk.min():.5f} to {pk.max():.5f} (flat if the range above the minimum is under {FLAT_TOL})")
    out(f"  share of the profile grid within {FLAT_TOL} of the minimum: lambda {100 * wl:.0f} % ; kappa {100 * wk:.0f} %")
    out(f"  lambda profile flat: {'YES' if flat_l else 'no'} ; kappa profile flat: {'YES' if flat_k else 'no'}")
    at_bound = []
    if lam > LAM_BOX[1] - 1e-3 or lam < 1e-3:
        at_bound.append("lambda at a bound")
    if kap > KAP_BOX[1] - 1e-3 or kap < 1 + 1e-3:
        at_bound.append("kappa at a bound")
    out(f"  optimum at a bound of the box: {', '.join(at_bound) if at_bound else 'no'}")
    prof_flat = bool(flat_l or flat_k)
    gain = rL - L
    out(f"  rival lagdist loss {rL:.5f} against mechanism {L:.5f}: difference {gain:+.5f} (equal if under {FLAT_TOL})")
    rival_equal = gain < FLAT_TOL
    rb10 = inside(rsh[2], PUB_SHARE_INT[10]); rb15 = inside(rsh[3], PUB_SHARE_INT[15])
    mb10 = inside(sh[2], PUB_SHARE_INT[10]); mb15 = inside(sh[3], PUB_SHARE_INT[15])
    out(f"  10- and 15-year points inside the published intervals: mechanism {mb10}, {mb15} ; rival {rb10}, {rb15}")
    out(f"  held-out half-life by age: mechanism ratio {h_o70 / h_u50:.2f} ; rival ratio {r_o70 / r_u50:.2f} ; published {PUB_HALF['o70'] / PUB_HALF['u50']:.2f}")
    out(f"  rival fits the calibration equally well: {'YES' if rival_equal else 'no'}")

    out("\nDIAGNOSTIC (calibration targets only; does not change the frozen fit): why the calibration is or is not reached")
    out("  log residuals at the frozen fit (shares k = 1, 5, 10, 15 ; aspirin overall): " + ", ".join(f"{x:+.3f}" for x in t))

    def sub_loss(v, idx):
        tt, _ = loss_terms(v[0], float(np.exp(v[1])))
        return 1e3 if tt is None else float(np.sum(tt[idx] ** 2))

    for label, idx in (("shares only (4 points)", [0, 1, 2, 3]), ("aspirin only (1 point)", [4])):
        best = None
        for l0 in (0.5, 1.5, 3.0, 5.0):
            for k0 in (1.5, 4.0, 15.0):
                r = minimize(sub_loss, [l0, np.log(k0)], args=(idx,), method="Nelder-Mead", bounds=[LAM_BOX, (0.0, np.log(KAP_BOX[1]))],
                             options={"xatol": 1e-6, "fatol": 1e-12, "maxfev": 400})
                if best is None or r.fun < best.fun:
                    best = r
        l1, k1 = float(best.x[0]), float(np.exp(best.x[1]))
        e1 = solve_e2(l1, k1)
        s1 = shares(e1, l1, k1, 50.0, KS)
        out(f"  best for {label}: lambda {l1:.3f}, kappa {k1:.3f}, loss {best.fun:.5f} ; shares " + ", ".join(f"{x:.1f}" for x in s1) + f" % ; aspirin death OR overall {Asp.or_window(l1, k1, 0.0, 8.0):.3f}")
    for k1 in (3.0, 22.0):
        f = lambda l: Asp.or_window(l, k1, 0.0, 8.0) - PUB_ASP["death"]
        if f(0.0) > 0 > f(6.0):
            lz = brentq(f, 0.0, 6.0, xtol=1e-10)
            e1 = solve_e2(lz, k1)
            out(f"  aspirin death OR overall = 0.85 exactly at kappa {k1:.0f}: lambda {lz:.3f} ; shares " + ", ".join(f"{x:.1f}" for x in shares(e1, lz, k1, 50.0, KS)) + " %")
    out("  reading: the smoking shares and the aspirin overall OR pull lambda to different values when they share one lambda (see the lines above)")

    out("\nJUDGEMENT (pass rule of TREATMENT-GOAL.md section 9, applied mechanically)")
    reachable = inside_cal
    out(f"  calibration reachable (all calibration targets inside their published intervals at the optimum): {reachable}")
    ho_all = all(ho_pass.values())
    out(f"  held-out rows all met: {ho_all}")
    out(f"  identifiable (neither profile flat, optimum not at a bound): {not prof_flat and not at_bound}")
    out(f"  not matched equally well by the 1-number rival: {not rival_equal}")
    if not reachable:
        verdict = "UNREACHABLE (calibration not inside the published intervals)"
    elif not ho_all:
        verdict = "REFUTED as a description (calibration reached, a held-out target missed)"
    elif prof_flat or at_bound:
        verdict = "UNIDENTIFIABLE (flat profile or optimum at a bound)"
    elif rival_equal:
        verdict = "NOT BETTER THAN THE RIVAL"
    else:
        verdict = "SURVIVES (a candidate, not a validated mechanism)"
    out(f"  VERDICT: {verdict}")
    print("\nSUMMARY_FOR_RETURN", {
        "lambda": round(lam, 4), "kappa": round(kap, 4), "e2": round(e2, 4), "loss": round(L, 5), "rival_kappa": round(rk, 4), "rival_loss": round(rL, 5),
        "shares": [round(x, 1) for x in sh], "asp_inc3": round(asp_inc, 3), "asp_death_all": round(asp_all, 3),
        "halflife_u50": round(h_u50, 2), "halflife_o70": round(h_o70, 2), "asp_death_y5": round(d5, 3),
        "profile_flat": prof_flat, "rival_equal": rival_equal, "reachable": reachable})
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    sys.exit(main())
