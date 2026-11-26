#!/usr/bin/env python3
"""G-T7 mechanism "convert" (M-d + M-c): the exposure also acts on the conversion of a clone cell to a malignant cell (rho), and the lag from the first
malignant cell to death is Gamma distributed (mean 5 years, shape kappa) instead of fixed.

    python3 -P sim/gt7_convert.py --selftest
    python3 -P sim/gt7_convert.py > results/gt7_convert_log.txt

Deterministic model calculation; no data are read, no outcome. Hypothesis generation only; not a statement about any person, no dose, no use.

Model. C2 of sim/cell_level_model.py, closed form, with two extra numbers.
  * u in [0,1]: share of the exposure effect carried by conversion. Smoking: multiplier on g exp(0.219 (1-u)) ; multiplier on rho exp(b_s), b_s solved
    (u > 0) so that the rate ratio of a current smoker at 60 (smoking from 20) equals the value of C2 with a fixed 5-year lag (constraint, not a free number);
    a = b_s / u is the "exp(a u)" of the specification. At u = 0 there is no conversion effect (b_s = 0) and the constraint is not enforced (the lag spread alone
    moves that rate ratio; reported).
    Aspirin (one lever c as in G-T3, calibrated on the incidence OR 0.76 from year 3, window 8, at u = 0): multiplier on g exp(-c (1-u)) ; on rho exp(-b_a),
    b_a solved so that the incidence OR from year 3 is again 0.76 (a' = b_a / u).
  * kappa in [1,40]: death time = first malignant cell + Gamma lag, mean 5, shape kappa. Cumulative death hazard Hd(T) = E_L[H0(T - L)], H0 the lag-0 closed form
    (integration by parts of int H0'(s) F(T-s) ds, with F the lag distribution function). kappa = infinity is the fixed lag of C2 (exact).
  Gamma expectation by the midpoint rule on N quantiles (rescaled so that the mean is exactly 5), deterministic.

Calibration targets (fitted): share of the smoking excess remaining 1, 5, 10, 15 years after stopping at 50 (81.4, 57.2, 36.9, 26.7 %; intervals 64.1-98.2,
45.7-67.3, 28.3-47.9, 20.2-34.3; PMID 32603182); aspirin incidence OR 0.76 from year 3 (hit exactly by b_a) and cancer-death OR 0.85 (0.76-0.96) over the 8-year window
(PMID 22440946). Loss = sum of squared standardised errors, s.e. = interval width / 3.92 (log scale for the OR). Held-out (computed once, after the frozen fit is printed):
half-life of the excess for stop 40 and 70 (6.98 and 12.99 years, PMID 23764305; no interval available) and aspirin death OR from year 5 (0.63, 0.49-0.82).
"""
import sys
import re
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize
from scipy.stats import gamma as gamma_dist

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TH0 = P.truth(0.088)
E2 = float(TH0[9])                    # 0.219
START_AGE, STOP_AGE = 20.0, 50.0
KS = (1, 5, 10, 15)
PUB_SHARE = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
SE_SHARE = {k: (v[2] - v[1]) / 3.92 for k, v in PUB_SHARE.items()}
PUB_ASP = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
SE_DEATH = (np.log(0.96) - np.log(0.76)) / 3.92
HALF = {40.0: 6.98, 70.0: 12.99}
AGES = np.arange(50.0, 70.5, 1.0)
W = 8
NN = 160
KAPPA_LO, KAPPA_HI = 1.0, 40.0
CHI1 = 3.84


# ------------------------------------------------------------------ lag and hazards
def nodes_for(kappa, N=NN):
    """Lag nodes (equal weight): fixed 5 years for kappa = inf/None, else Gamma(mean 5, shape kappa) quantile midpoints rescaled to mean 5."""
    if kappa is None or not np.isfinite(kappa):
        return np.array([C.LAG])
    L = gamma_dist.ppf((np.arange(N) + 0.5) / N, kappa, scale=C.LAG / kappa)
    return L * (C.LAG / L.mean())


def Hd(th, T, D, nodes):
    """Cumulative death hazard (no sex or covariates) at age T: mean over the lag nodes of the lag-0 closed form at T - L."""
    T = np.atleast_1d(np.asarray(T, float))
    n = len(T)
    Tm = T[:, None] - nodes[None, :]
    Dm = {k: np.broadcast_to(np.asarray(D[k], float), (n,))[:, None] for k in ("s0", "s1")}
    return C.Hcum(th, Tm, Dm, 0.0).mean(axis=1)


def D_of(s0, s1):
    return {"s0": np.array([s0], float), "s1": np.array([s1], float)}


def haz(th, age, s0, s1, nodes):
    """Death rate at `age` (no entry effect, no covariates): central difference as in C.hazard."""
    D = D_of(s0, s1)
    return float((Hd(th, [age + C.EPS], D, nodes) - Hd(th, [age - C.EPS], D, nodes))[0] / (2 * C.EPS))


def rr(th, age, stop, nodes):
    never = haz(th, age, 0.0, 0.0, nodes)
    return haz(th, age, START_AGE, stop, nodes) / never, haz(th, age, START_AGE, age, nodes) / never


def share(th, stop, k, nodes):
    f, c = rr(th, stop + k, stop, nodes)
    return (f - 1) / (c - 1)


# ------------------------------------------------------------------ the mechanism: smoking
def th_smoke(u, b):
    th = TH0.copy()
    th[9], th[10] = E2 * (1 - u), b
    return th


RR_TARGET = rr(TH0, 60.0, 60.0, nodes_for(None))[1]          # current smoker at 60, C2, fixed lag (about 2.05)


def solve_b_smoke(u, nodes):
    """Log multiplier on rho such that the current-smoker rate ratio at 60 equals the C2 value. u = 0: no conversion effect (b = 0). nan if unreachable."""
    if u <= 1e-12:
        return 0.0
    f = lambda b: rr(th_smoke(u, b), 60.0, 60.0, nodes)[1] - RR_TARGET
    lo, hi = -6.0, 12.0
    if f(lo) > 0 or f(hi) < 0:
        return float("nan")
    return brentq(f, lo, hi, xtol=1e-13, rtol=1e-13)


# ------------------------------------------------------------------ the mechanism: aspirin (population as in sim/gt3_aspirin_prediction.py)
def asp_cum(th_t, male, t, nodes, treated):
    th = th_t.copy() if treated else TH0.copy()
    if not treated:
        th[9] = th[10] = 0.0
    n = len(AGES)
    D = {"s0": AGES if treated else np.full(n, np.inf), "s1": np.full(n, np.inf)}
    Dfull = dict(D, male=np.full(n, male), dose=np.zeros(n), infl=np.zeros(n))
    H1, H0 = Hd(th, AGES + t, D, nodes), Hd(th, AGES, D, nodes)
    return np.exp(C.eta(th, Dfull)) * (H1 - H0)


def asp_ratio(th_t, nodes, t_from, t_to):
    num = den = 0.0
    for male in (0.0, 1.0):
        for tr in (True, False):
            v = asp_cum(th_t, male, t_to, nodes, tr) - asp_cum(th_t, male, t_from, nodes, tr)
            if tr:
                num += v.sum()
            else:
                den += v.sum()
    return num / den


def th_asp(u, c, b):
    th = TH0.copy()
    th[9], th[10] = -c * (1 - u), -b
    return th


NODES_INC = np.array([0.0])


def calibrate_c():
    """G-T3 lever: multiplier on g only (u = 0), incidence OR 0.76 from year 3 over the 8-year window (lag 0)."""
    return brentq(lambda c: asp_ratio(th_asp(0.0, c, 0.0), NODES_INC, 3.0, W) - 0.76, 1e-6, 4.5, xtol=1e-13, rtol=1e-13)


_C0 = {}
_BA = {}


def c0():
    if "c" not in _C0:
        _C0["c"] = calibrate_c()
    return _C0["c"]


def solve_b_asp(u):
    """Log-reduction of rho such that, with g reduced by exp(-c0 (1-u)), the incidence OR from year 3 is 0.76. nan if the share left to conversion cannot reach it."""
    key = round(float(u), 12)
    if key in _BA:
        return _BA[key]
    f = lambda b: asp_ratio(th_asp(u, c0(), b), NODES_INC, 3.0, W) - 0.76
    if abs(f(0.0)) < 1e-10:
        out = 0.0
    elif f(0.0) < 0 or f(12.0) > 0:
        out = float("nan")
    else:
        out = brentq(f, 0.0, 12.0, xtol=1e-13, rtol=1e-13)
    _BA[key] = out
    return out


# ------------------------------------------------------------------ calibration loss
def calib(u, kappa):
    """Calibration quantities for (u, kappa): shares (%), death OR over the window, constraint values. All deterministic."""
    nodes = nodes_for(kappa)
    bs, ba = solve_b_smoke(u, nodes), solve_b_asp(u)
    out = {"u": u, "kappa": kappa, "b_s": bs, "b_a": ba}
    if np.isnan(bs) or np.isnan(ba):
        out["loss"] = float("inf")
        return out
    ths = th_smoke(u, bs)
    out["shares"] = {k: 100 * share(ths, STOP_AGE, k, nodes) for k in KS}
    out["rr60"] = rr(ths, 60.0, 60.0, nodes)[1]
    tha = th_asp(u, c0(), ba)
    out["inc3"] = asp_ratio(tha, NODES_INC, 3.0, W)
    out["death"] = asp_ratio(tha, nodes, 0.0, W)
    out["loss"] = float(sum(((out["shares"][k] - PUB_SHARE[k][0]) / SE_SHARE[k]) ** 2 for k in KS)
                        + ((np.log(out["death"]) - np.log(PUB_ASP["death"][0])) / SE_DEATH) ** 2)
    return out


def in_interval(out):
    ok = {k: PUB_SHARE[k][1] <= out["shares"][k] <= PUB_SHARE[k][2] for k in KS}
    ok["death"] = PUB_ASP["death"][1] <= out["death"] <= PUB_ASP["death"][2]
    ok["inc3"] = abs(out["inc3"] - 0.76) < 1e-6
    return ok


def loss_vec(x, free_u=True):
    u = float(np.clip(x[0], 0.0, 1.0)) if free_u else 0.0
    kap = float(np.exp(np.clip(x[-1], np.log(KAPPA_LO), np.log(KAPPA_HI))))
    pen = 0.0
    if free_u:
        pen += 1e3 * (x[0] - u) ** 2
    pen += 1e3 * (x[-1] - np.log(kap)) ** 2
    return calib(u, kap)["loss"] + pen


# ------------------------------------------------------------------ held-out quantities
def halflife(stop, th, nodes, kmax=80.0):
    f = lambda k: share(th, stop, k, nodes) - 0.5
    ks = np.arange(0.5, kmax + 1e-9, 0.5)
    prev_k, prev_v = 0.0, 0.5
    for k in ks:
        v = f(k)
        if v <= 0:
            return brentq(f, prev_k, k, xtol=1e-9) if prev_v > 0 else float("nan")
        prev_k, prev_v = k, v
    return float("nan")


# ------------------------------------------------------------------ self-test
def selftest():
    ok, msgs = [], []

    def chk(name, cond, detail=""):
        ok.append(bool(cond))
        msgs.append(f"[{'PASS' if cond else 'FAIL'}] {name} {detail}")

    rng = np.random.default_rng(7)
    n = 200
    T = rng.uniform(40, 90, n)
    s0 = rng.uniform(15, 30, n)
    s1 = s0 + rng.uniform(0, 40, n)
    D = {"s0": s0, "s1": s1}
    th = TH0.copy()
    th[8] = 0.3
    ref = C.Hcum(th, T, D, C.LAG)
    mine = Hd(th, T, D, nodes_for(None))
    chk("(1) extra numbers off (u = 0, kappa = inf) reproduce C2 closed form", np.max(np.abs(mine / ref - 1)) < 1e-9, f"max relative difference {np.max(np.abs(mine / ref - 1)):.1e}")
    h_ref = float(C.hazard(th, np.array([60.0]), {"s0": np.array([20.0]), "s1": np.array([60.0]), "male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)})[0])
    h_mine = haz(th, 60.0, 20.0, 60.0, nodes_for(None)) * np.exp(C.eta(th, {"male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)}))[0]
    chk("(1b) hazard equals C.hazard", abs(h_mine / h_ref - 1) < 1e-9, f"{abs(h_mine / h_ref - 1):.1e}")
    import gt2_prediction as G2
    g2 = [G2.rr(TH0, 50.0 + k, 50.0, 5.0) for k in KS]
    mm = [rr(TH0, 50.0 + k, 50.0, nodes_for(None)) for k in KS]
    chk("(1c) rate ratios equal sim/gt2_prediction.py", max(abs(a[0] / b[0] - 1) + abs(a[1] / b[1] - 1) for a, b in zip(g2, mm)) < 1e-9)
    s_c2 = share(TH0, 50.0, 10, nodes_for(None))
    chk("(1d) C2 share remaining at 10 years about 80 % (G-T2)", 0.75 < s_c2 < 0.85, f"{100 * s_c2:.1f} %")

    # (2) kappa = 40 close to fixed lag; nodes sane
    ns = nodes_for(40.0)
    chk("(2a) Gamma nodes have mean 5 for every kappa", all(abs(nodes_for(k).mean() - 5.0) < 1e-12 for k in (1, 3, 40)))
    sd = lambda k: nodes_for(k).std()
    chk("(2b) lag spread falls with kappa (sd about 5/sqrt(kappa))", sd(1) > sd(3) > sd(40) and abs(sd(3) - 5 / np.sqrt(3)) < 0.15 and abs(sd(40) - 5 / np.sqrt(40)) < 0.05,
        f"sd kappa 1, 3, 40: {sd(1):.3f}, {sd(3):.3f}, {sd(40):.3f}")
    s40 = share(TH0, 50.0, 10, ns)
    chk("(2c) kappa = 40 near C2 (share at 10 years within 0.02)", abs(s40 - s_c2) < 0.02, f"{100 * s40:.2f} vs {100 * s_c2:.2f}")
    s_hi = share(TH0, 50.0, 10, nodes_for(3.0, 640))
    chk("(2d) quadrature converged (N 160 vs 640, kappa 3)", abs(share(TH0, 50.0, 10, nodes_for(3.0)) - s_hi) < 2e-3, f"{abs(share(TH0, 50.0, 10, nodes_for(3.0)) - s_hi):.1e}")
    chk("(2e) kappa = 1 (exponential lag) converged (N 160 vs 640)", abs(share(TH0, 50.0, 5, nodes_for(1.0)) - share(TH0, 50.0, 5, nodes_for(1.0, 640))) < 5e-3)

    # (3) u = 1 is C3 (conversion only)
    for kap in (None, 3.0):
        nd = nodes_for(kap)
        b = solve_b_smoke(1.0, nd)
        th3 = th_smoke(1.0, b)
        chk(f"(3a) u = 1 has no growth multiplier and a conversion multiplier (kappa {kap})", th3[9] == 0.0 and th3[10] == b and np.isfinite(b), f"b_s = {b:.4f}")
    th3 = C.START.copy() * 0 + TH0
    th3[9], th3[10] = 0.0, 0.5
    mine3 = Hd(th3, T, D, nodes_for(None))
    chk("(3b) u = 1 closed form equals cell_level_model C3 (th[10] slot), fixed lag", np.max(np.abs(mine3 / C.Hcum(th3, T, D, C.LAG) - 1)) < 1e-9)
    # ODE check of the conversion slot with the distributed lag: H(T) = E[H0(T - L)] with H0 from the Riccati ODE
    from scipy.integrate import solve_ivp
    th4 = TH0.copy()
    th4[9], th4[10] = 0.0, 0.5
    g, rho = np.exp(th4[2]), np.exp(th4[3])
    s0o, s1o, To = 20.0, 45.0, 70.0

    def H0_ode(Tl):
        pieces = [(Tl - min(Tl, s1o) if Tl > s1o else 0.0, C.roots(g, rho)), (min(Tl, s1o) - min(Tl, s0o), C.roots(g, rho * np.exp(0.5))), (min(Tl, s0o), C.roots(g, rho))]
        z = tot = 0.0
        for L, (p, q) in pieces:
            if L <= 0:
                continue
            s = solve_ivp(lambda uu, y: [(y[0] - p) * (y[0] - q), -y[0]], (0, L), [z, 0.0], rtol=1e-11, atol=1e-14)
            z, tot = s.y[0, -1], tot + s.y[1, -1]
        return tot
    nd = nodes_for(3.0, 24)
    ode = np.mean([H0_ode(To - L) for L in nd])
    cf = Hd(th4, [To], D_of(s0o, s1o), nd)[0]
    chk("(3c) conversion slot with Gamma lag equals ODE integration", abs(cf / ode - 1) < 1e-6, f"closed {cf:.6e} ODE {ode:.6e}")
    # (3d) the E17 log: C3 multiplier and likelihood read from the repository log; refit needs NHANES outcome data, which this track must not read
    log = (ROOT / "results" / "cell_level_model_log.txt").read_text()
    m3 = re.search(r"C3 conversion\s+x ([0-9.]+) while smoking \(e = ([+-][0-9.]+)\).*log-likelihood ([-0-9.]+)", log)
    m2 = re.search(r"C2 promotion\s+x ([0-9.]+) while smoking \(e = ([+-][0-9.]+)\).*log-likelihood ([-0-9.]+)", log)
    thE3, thE2 = TH0.copy(), TH0.copy()
    thE3[9], thE3[10] = 0.0, float(m3.group(2))
    thE2[9] = float(m2.group(2))
    r3, r2 = rr(thE3, 60.0, 60.0, nodes_for(None))[1], rr(thE2, 60.0, 60.0, nodes_for(None))[1]
    chk("(3d) E17's own C3 and C2 fits (read from results/cell_level_model_log.txt: C3 e 0.513, C2 e 0.227) imply similar smoking rate ratios at 60 in this code",
        abs(r3 / r2 - 1) < 0.25 and r3 > 1 and r2 > 1, f"C3 x{r3:.2f} ; C2 x{r2:.2f} ; E17 log-likelihood C3 {m3.group(3)} vs C2 {m2.group(3)} (not refittable here: needs NHANES outcome)")

    # (4) constraints and calibration reproducible
    for u, kap in ((0.4, 3.0), (0.2, 1.5), (0.8, 10.0), (0.4, None)):
        nd = nodes_for(kap)
        b = solve_b_smoke(u, nd)
        chk(f"(4a) smoking rate ratio at 60 preserved at u {u}, kappa {kap}", abs(rr(th_smoke(u, b), 60.0, 60.0, nd)[1] - RR_TARGET) < 1e-9, f"b_s {b:.4f}, target {RR_TARGET:.4f}")
    chk("(4b) G-T3 lever: incidence OR 0.76, and death OR from year 5 near the published C-070 value 0.925 (fixed lag)",
        abs(asp_ratio(th_asp(0.0, c0(), 0.0), NODES_INC, 3.0, W) - 0.76) < 1e-9 and abs(asp_ratio(th_asp(0.0, c0(), 0.0), nodes_for(None), 5.0, W) - 0.925) < 0.01,
        f"c = {c0():.4f}, exp(-c) = {np.exp(-c0()):.3f}, OR5 = {asp_ratio(th_asp(0.0, c0(), 0.0), nodes_for(None), 5.0, W):.3f}")
    for u in (0.2, 0.5, 1.0):
        b = solve_b_asp(u)
        chk(f"(4c) aspirin incidence OR from year 3 = 0.76 at u {u}", np.isfinite(b) and abs(asp_ratio(th_asp(u, c0(), b), NODES_INC, 3.0, W) - 0.76) < 1e-9, f"b_a {b:.4f}")
    a = calib(0.4, 3.0), calib(0.4, 3.0)
    chk("(4d) calibration deterministic", a[0]["loss"] == a[1]["loss"])
    c2 = calib(0.0, None)
    chk("(4e) u = 0, kappa = inf: aspirin death OR equals G-T3 (0.966 overall) and shares equal C2", abs(c2["death"] - 0.966) < 0.002 and abs(c2["shares"][10] - 100 * s_c2) < 1e-6, f"{c2['death']:.4f}")

    # (5) limits
    th_none = TH0.copy()
    th_none[9] = th_none[10] = 0.0
    chk("(5a) no exposure effect: rate ratio 1", abs(rr(th_none, 55.0, 50.0, nodes_for(3.0))[1] - 1) < 1e-9)
    thx = th_smoke(0.4, 0.3)
    shs = [share(thx, 50.0, k, nodes_for(3.0)) for k in (0.0, 1, 5, 10, 15, 30)]
    chk("(5b) share starts at 1 and falls monotonically", abs(shs[0] - 1) < 1e-9 and all(a >= b - 1e-9 for a, b in zip(shs, shs[1:])), " ".join(f"{100 * s:.1f}" for s in shs))
    s_k = [share(TH0, 50.0, 1, nodes_for(k)) for k in (1.0, 3.0, 10.0, None)]
    chk("(5c) with growth-only action a wider lag lowers the early share (earlier partial decay)", s_k[0] < s_k[1] < s_k[2] <= s_k[3] + 1e-12, " ".join(f"{100 * s:.1f}" for s in s_k))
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
    p("G-T7 MECHANISM convert (M-d conversion + M-c Gamma lag) — deterministic model calculation; no data, no outcome; hypothesis generation only, no clinical claim")
    p(f"  smoking: g x exp({E2:.3f} (1-u)), rho x exp(b_s), b_s solved so that the current-smoker rate ratio at 60 (smoking from 20) stays at the C2 value {RR_TARGET:.4f}")
    p(f"  aspirin: G-T3 lever c = {c0():.4f} (g x {np.exp(-c0()):.3f}, u = 0); g x exp(-c (1-u)), rho x exp(-b_a), b_a solved so that incidence OR from year 3 (window {W} y) = 0.76")
    p(f"  loss = sum of squared standardised errors on shares at 1, 5, 10, 15 years (s.e. {', '.join(f'{SE_SHARE[k]:.2f}' for k in KS)} points) and ln death OR over {W} y (s.e. {SE_DEATH:.4f})")
    p("  lag: Gamma, mean 5, shape kappa (kappa -> infinity = C2). Extra free numbers: u in [0,1], kappa in [1,40]. Rival: lagdist (u = 0, kappa only).")

    c2 = calib(0.0, None)
    p("\nREFERENCE C2 (u = 0, fixed lag): " + fmt_cal(c2))

    # ---- fit on calibration only
    p("\nFIT ON THE CALIBRATION TARGETS ONLY (no held-out quantity has been computed yet)")
    uG = np.round(np.arange(0.0, 1.0001, 0.05), 10)
    kG = np.exp(np.linspace(np.log(KAPPA_LO), np.log(KAPPA_HI), 25))
    grid = np.array([[calib(u, k)["loss"] for k in kG] for u in uG])
    i, j = np.unravel_index(np.argmin(grid), grid.shape)
    cands = [np.array([0.4, np.log(3.0)]), np.array([uG[i], np.log(kG[j])])]
    best = None
    for x0 in cands:
        r = minimize(loss_vec, x0, method="Nelder-Mead", options={"xatol": 1e-7, "fatol": 1e-10, "maxiter": 600})
        if best is None or r.fun < best.fun:
            best = r
    uF = float(np.clip(best.x[0], 0, 1))
    kF = float(np.exp(np.clip(best.x[1], np.log(KAPPA_LO), np.log(KAPPA_HI))))
    mech = calib(uF, kF)
    # rival: kappa only
    kgrid = np.exp(np.linspace(np.log(KAPPA_LO), np.log(KAPPA_HI), 81))
    rl = [calib(0.0, k)["loss"] for k in kgrid]
    rk0 = kgrid[int(np.argmin(rl))]
    rr_ = minimize(lambda x: loss_vec([x[0]], free_u=False), [np.log(rk0)], method="Nelder-Mead", options={"xatol": 1e-8, "fatol": 1e-11})
    kR = float(np.exp(np.clip(rr_.x[0], np.log(KAPPA_LO), np.log(KAPPA_HI))))
    riv = calib(0.0, kR)
    # boundary-aware: the rival may sit on the kappa = 40 boundary
    p(f"  start (u 0.4, kappa 3): loss {calib(0.4, 3.0)['loss']:.3f} ; best grid cell u {uG[i]:.2f}, kappa {kG[j]:.2f}: loss {grid[i, j]:.3f}")
    p(f"FROZEN FIT mechanism convert: u = {uF:.4f} ; kappa = {kF:.4f} ; b_s = {mech['b_s']:.4f} (rho x {np.exp(mech['b_s']):.3f}, a = {mech['b_s'] / uF if uF > 1e-9 else float('nan'):.3f}) ; "
      f"g x {np.exp(E2 * (1 - uF)):.3f} ; aspirin: g x {np.exp(-c0() * (1 - uF)):.3f}, rho x {np.exp(-mech['b_a']):.3f} (a' = {mech['b_a'] / uF if uF > 1e-9 else float('nan'):.3f})")
    p("  calibration at the frozen fit: " + fmt_cal(mech))
    okm = in_interval(mech)
    p("  inside published interval: " + " ; ".join(f"{k}: {'yes' if v else 'NO'}" for k, v in okm.items()))
    p(f"FROZEN FIT rival lagdist (u = 0): kappa = {kR:.4f}")
    p("  calibration at the rival fit: " + fmt_cal(riv))
    okr = in_interval(riv)
    p("  inside published interval: " + " ; ".join(f"{k}: {'yes' if v else 'NO'}" for k, v in okr.items()))
    from scipy.optimize import minimize_scalar
    ru = minimize_scalar(lambda uu: calib(uu, KAPPA_HI)["loss"], bounds=(0.0, 1.0), method="bounded", options={"xatol": 1e-8})
    uo = calib(float(ru.x), KAPPA_HI)
    p(f"SIDE FIT conversion only with a near-fixed lag (kappa = {KAPPA_HI:.0f}, u free): u = {ru.x:.4f} ; " + fmt_cal(uo))
    p("  inside published interval: " + " ; ".join(f"{k}: {'yes' if v else 'NO'}" for k, v in in_interval(uo).items()))
    p(f"  loss: mechanism {mech['loss']:.3f} ; rival {riv['loss']:.3f} ; C2 {c2['loss']:.3f}")
    reachable = all(okm.values())
    p(f"CALIBRATION REACHED (every calibration target inside its published interval): {'yes' if reachable else 'NO'}")
    p("=== FIT FROZEN AND WRITTEN; the held-out quantities are computed below, once ===")

    # ---- identifiability (calibration loss only)
    p("\nIDENTIFIABILITY (calibration loss only; 2-D grid u step 0.05 x 25 log-spaced kappa; profile = minimum over the other number)")
    pu = grid.min(axis=1)
    pk = grid.min(axis=0)
    lo_all = min(mech["loss"], grid.min())
    p("  profile in u:     " + " ".join(f"{u:.2f}:{v - lo_all:.1f}" for u, v in zip(uG[::2], pu[::2])))
    p("  profile in kappa: " + " ".join(f"{k:.1f}:{v - lo_all:.1f}" for k, v in zip(kG[::2], pk[::2])))
    rng_u, rng_k = pu.max() - lo_all, pk.max() - lo_all
    within_u = uG[(pu - lo_all) < CHI1]
    within_k = kG[(pk - lo_all) < CHI1]
    p(f"  range of the profile in u {rng_u:.2f} ; values of u within {CHI1} of the minimum: {within_u.min():.2f} to {within_u.max():.2f}")
    p(f"  range of the profile in kappa {rng_k:.2f} ; values of kappa within {CHI1} of the minimum: {within_k.min():.2f} to {within_k.max():.2f}")
    flat_u, flat_k = rng_u < CHI1, rng_k < CHI1
    p(f"  flat (range below {CHI1}) in u: {'YES' if flat_u else 'no'} ; in kappa: {'YES' if flat_k else 'no'}")
    dl = riv["loss"] - mech["loss"]
    equal = dl < CHI1
    p(f"RIVAL lagdist: loss difference rival minus mechanism {dl:.3f} (one extra number; bar {CHI1}) ; rival reaches calibration: {'yes' if all(okr.values()) else 'NO'} ; "
      f"rival fits equally well: {'YES' if equal else 'no'}")

    # ---- held-out, once
    p("\nHELD-OUT QUANTITIES (computed once, from the frozen fit; never used to choose a value)")
    nd = nodes_for(kF)
    ths = th_smoke(uF, mech["b_s"])
    hl = {s: halflife(s, ths, nd) for s in HALF}
    tha = th_asp(uF, c0(), mech["b_a"])
    d5 = asp_ratio(tha, nd, 5.0, W)
    p(f"  half-life of the excess, smoking from 20, stop age 40: {hl[40.0]:.2f} years (published under 50: {HALF[40.0]}; no interval retrieved)")
    p(f"  half-life of the excess, smoking from 20, stop age 70: {hl[70.0]:.2f} years (published 70 and over: {HALF[70.0]}; no interval retrieved)")
    p(f"  aspirin cancer-death OR from year 5 over the {W}-year window: {d5:.4f} (published 0.63, 0.49-0.82; C2 growth-only 0.925)")
    ok5 = PUB_ASP["death5"][1] <= d5 <= PUB_ASP["death5"][2]
    p(f"  inside the published interval: aspirin year-5 OR {'yes' if ok5 else 'NO'}")
    for s in HALF:
        p(f"  half-life stop {s:.0f}: ratio to published {hl[s] / HALF[s]:.2f} (the pass rule needs an interval; none was retrieved, so only the ratio and the order of the two are judged)")
    order = hl[40.0] < hl[70.0]
    p(f"  order (shorter half-life for the earlier stop, as published): {'yes' if order else 'NO'}")
    # reference only (C2 and rival), same functions, for scale; not a second reading of the held-out targets for selection
    p("\nSCALE (not used for selection): C2 half-life stop 40 / 70 and aspirin year-5 OR")
    c2th = th_smoke(0.0, 0.0)
    p(f"  C2: {halflife(40.0, c2th, nodes_for(None)):.2f} / {halflife(70.0, c2th, nodes_for(None)):.2f} years ; OR from year 5 {asp_ratio(th_asp(0.0, c0(), 0.0), nodes_for(None), 5.0, W):.4f}")

    # ---- verdict
    p("\n" + "=" * 78)
    ident = not (flat_u or flat_k)
    held_ok = ok5 and order and abs(np.log(hl[40.0] / HALF[40.0])) < np.log(1.3) and abs(np.log(hl[70.0] / HALF[70.0])) < np.log(1.3)
    p(f"CALIBRATION {'reached' if reachable else 'NOT reached'} ; HELD-OUT {'inside (half-lives within 30 % of the published, year-5 OR inside interval)' if held_ok else 'NOT all inside'} ; "
      f"IDENTIFIABLE {'yes' if ident else 'NO (flat profile)'} ; RIVAL equal {'YES' if equal else 'no'}")
    if not reachable:
        v = "UNREACHABLE (calibration not inside every published interval)"
    elif not held_ok:
        v = "REFUTED AS A DESCRIPTION (fits calibration, fails a held-out target)"
    elif not ident:
        v = "UNIDENTIFIABLE (flat profile)"
    elif equal:
        v = "NOT SUPERIOR TO THE 1-NUMBER RIVAL (lag only fits calibration equally well)"
    else:
        v = "SURVIVES (a candidate, never a conclusion)"
    p("VERDICT (rule of section 9, applied mechanically): " + v)
    p("RESULT JSON " + repr({"u": uF, "kappa": kF, "loss": mech["loss"], "rival_loss": riv["loss"], "hl40": hl[40.0], "hl70": hl[70.0], "asp_or5": d5,
                              "flat_u": bool(flat_u), "flat_kappa": bool(flat_k), "reachable": bool(reachable), "equal": bool(equal)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
