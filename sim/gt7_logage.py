#!/usr/bin/env python3
"""G-T7, mechanism "logage": exposure-attributable excess hazard relaxes with a clearance rate proportional to 1/attained age; aspirin leg = case-fatality module "aspcf".

    python3 -P sim/gt7_logage.py --selftest > results/gt7_logage_selftest.txt
    python3 -P sim/gt7_logage.py > results/gt7_logage_log.txt

Deterministic; no data and no outcome are read (closed-form model calculations). Hypothesis generation only; no clinical claim; not advice.

Model: C2 of E17 (sim/cell_level_model.py) with the E21 numbers (g 0.088, smoking multiplier 1.245 on g, latency 5 y fixed lag, as sim/gt2_prediction.py and
sim/gt3_aspirin_prediction.py; not refitted). h_n(T) = never smoker, h_c(T) = continuing smoker from age 20, both closed-form C2.

SMOKING (one extra number, beta in [0.5, 15]). A former smoker who stopped at age A has, at attained age T = A + t,
    h_f(T) = h_n(T) + w(T) * (h_c(T) - h_n(T)),   w(T) = (A / T)**beta    (exponent 1 on the age is fixed by assumption, NOT fitted and NOT a retrieved result).
This is a relaxation of the whole exposure-attributable excess hazard (clones plus latent lesions in the pipeline) with a clearance rate beta / T, i.e. beta per
unit of log-age. The former smoker can never fall below a never smoker (w in [0, 1]) and the 5-year lag no longer forces a 100 % share at 1 year. It is a
descriptive kinetic law on the excess hazard, not a clone-level clearance. Share remaining = (RR former - 1) / (RR current - 1) = w; half-life of the excess
at stop age A is A * (2**(1/beta) - 1), proportional to A.

ASPIRIN (module "aspcf", one extra number theta, shared by all proposals). Trial as sim/gt3_aspirin_prediction.py (ages 50-70 at randomisation, both sexes,
base window W = 8 y, sensitivity 6 and 10). Aspirin multiplies g by exp(-c) from randomisation on (promotion slot of C2, never stopped); c is calibrated ONLY
on the incidence OR 0.76 (lag 0, window 3 to W). theta multiplies the death hazard from malignancies arising after randomisation: for T > randomisation + 5 y
the treated-arm death hazard is multiplied by theta (earlier deaths come from malignancies already present and are untouched). theta is calibrated ONLY on the
death OR over the whole window, 0.85 (0.76-0.96). The year-5 OR is then theta times the gt3 value (not independent of theta).

Calibration targets (published, fixed in program/TREATMENT-GOAL.md section 9, never edited here): share of the smoking excess remaining 1, 5, 10, 15 y after
stopping at 50 (smoking from 20); aspirin incidence OR 0.76; aspirin death OR overall 0.85. Held out: half-life of the excess at stop 40 and 70 (and 35, 45,
75, 80 reported); aspirin death OR from year 5 (0.63, 0.49-0.82). The fit is frozen and printed before the held-out block.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import gt2_prediction as G2           # noqa: E402
import gt3_aspirin_prediction as G3   # noqa: E402

TH0 = P.truth(0.088)
LAG = 5.0
START_AGE = 20.0
CAL_STOP = 50.0
WINDOW = 8
BMIN, BMAX = 0.5, 15.0
DMIN, DMAX = 0.001, 2.0
TMIN, TMAX = 0.05, 1.0              # admissible range of theta (a multiplier on the death hazard; 1 = no effect)
KS_CAL = np.array([1.0, 5.0, 10.0, 15.0])
SHARE_PUB = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
ASP_PUB = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
HL_PUB = {"u50": 6.98, "o70": 12.99}
HL_TOL = (4.886, 9.074, 9.093, 16.887)   # +-30 % tolerance declared by the workflow (round 1), not a published interval
SD = {k: (v[2] - v[1]) / 3.92 for k, v in SHARE_PUB.items()}
SD_A = (ASP_PUB["death"][2] - ASP_PUB["death"][1]) / 3.92
BIG = 1e9


# ----------------------------------------------------------------------------- C2 hazards (closed form, fixed lag 5 y)
def _D(s0, s1, n=1):
    return {"s0": np.full(n, float(s0)), "s1": np.full(n, float(s1)), "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}


def h_c2(T, s0, s1, th=TH0, lag=LAG):
    T = np.atleast_1d(np.asarray(T, float))
    n = len(T)
    D = {"s0": np.full(n, float(s0)), "s1": np.full(n, float(s1)), "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    return C.hazard(th, T, D, lag)


def h_never(T):
    return h_c2(T, np.inf, np.inf)


def h_current(T):
    T = np.atleast_1d(np.asarray(T, float))
    return np.array([float(h_c2(t, START_AGE, t)[0]) for t in T])   # smoking from 20 up to T


def h_former_c2(T, stop):
    T = np.atleast_1d(np.asarray(T, float))
    return h_c2(T, START_AGE, stop)                                   # the C2 reading: growth multiplier switched off at the stop date


def w_logage(T, A, beta):
    return (A / np.asarray(T, float)) ** beta


def w_const(T, A, d):
    return np.exp(-d * (np.asarray(T, float) - A))


def h_former_relax(T, A, wfun, par):
    """h_f = h_n + w (h_c - h_n) for any relaxation law w(T, A, par)."""
    hn, hc = h_never(T), h_current(T)
    return hn + wfun(T, A, par) * (hc - hn)


def share_of(hf, hn, hc):
    """(RR former - 1) / (RR current - 1), in percent."""
    return 100.0 * (hf / hn - 1.0) / (hc / hn - 1.0)


def shares_model(A, ks, wfun, par):
    T = A + np.asarray(ks, float)
    hn, hc = h_never(T), h_current(T)
    hf = hn + wfun(T, A, par) * (hc - hn)
    return share_of(hf, hn, hc)


def shares_c2(A, ks):
    T = A + np.asarray(ks, float)
    return share_of(h_former_c2(T, A), h_never(T), h_current(T))


def halflife_closed(A, beta):
    return A * (2.0 ** (1.0 / beta) - 1.0)


def halflife_const(d):
    return np.log(2.0) / d


def halflife_cross(shfun, hi=80.0):
    """Time to 50 % of the excess from a function share(k) in percent, by a fine scan and brentq."""
    ks = np.arange(0.0, hi + 0.05, 0.05)
    sh = np.array([shfun(k) for k in ks])
    below = np.where(sh <= 50.0)[0]
    if len(below) == 0:
        return float("nan")
    i = below[0]
    if i == 0:
        return 0.0
    return float(brentq(lambda k: shfun(k) - 50.0, ks[i - 1], ks[i], xtol=1e-12))


# ----------------------------------------------------------------------------- loss on the four smoking shares
def smoking_loss(sh, targets=None):
    tg = {k: SHARE_PUB[k][0] for k in (1, 5, 10, 15)} if targets is None else targets
    return float(sum(((sh[i] - tg[k]) / SD[k]) ** 2 for i, k in enumerate((1, 5, 10, 15))))


def loss_beta(beta, targets=None):
    return smoking_loss(100.0 * w_logage(CAL_STOP + KS_CAL, CAL_STOP, beta), targets)


def loss_const(d):
    return smoking_loss(100.0 * w_const(CAL_STOP + KS_CAL, CAL_STOP, d))


def fit_1d(lossf, lo, hi, n=3000):
    grid = np.linspace(lo, hi, n)
    ls = np.array([lossf(x) for x in grid])
    j = int(np.argmin(ls))
    a, b = grid[max(j - 1, 0)], grid[min(j + 1, n - 1)]
    r = minimize_scalar(lossf, bounds=(a, b), method="bounded", options={"xatol": 1e-12})
    x, v = (r.x, r.fun) if r.fun < ls[j] else (grid[j], ls[j])
    return float(x), float(v)


# ----------------------------------------------------------------------------- aspirin, module aspcf
def asp_parts(c, t0, t1):
    """Sum over sexes and ages of treated and control cumulative death-malignancy hazard (fixed lag 5) in [t0, t1] years after randomisation."""
    num = den = 0.0
    for male in (0.0, 1.0):
        for tr in (True, False):
            v = G3.cum(c, male, G3.AGES, t1, LAG, tr) - G3.cum(c, male, G3.AGES, t0, LAG, tr)
            if tr:
                num += float(v.sum())
            else:
                den += float(v.sum())
    return num, den


def c_of_window(W, target=0.76):
    return G3.calibrate(target, LAG, W)


def asp_death_or(c, theta, t0, t1):
    """Death OR over [t0, t1]: treated deaths from malignancies after randomisation (T > 5 y) multiplied by theta; earlier deaths untouched."""
    cut = LAG
    num = den = 0.0
    segs = []
    if t0 < min(cut, t1):
        segs.append((t0, min(cut, t1), 1.0))
    if t1 > max(cut, t0):
        segs.append((max(cut, t0), t1, theta))
    for a, b, mult in segs:
        n_, d_ = asp_parts(c, a, b)
        num += mult * n_
        den += d_
    return num / den


def theta_of_window(c, W, target=0.85):
    f = lambda th: asp_death_or(c, th, 0.0, float(W)) - target
    if f(TMAX) < 0 or f(1e-9) > 0:
        return float("nan")
    return brentq(f, 1e-9, TMAX, xtol=1e-14)


def asp_loss(theta, c, W):
    d = asp_death_or(c, theta, 0.0, float(W))
    return ((d - ASP_PUB["death"][0]) / SD_A) ** 2


# ----------------------------------------------------------------------------- self-test
def _ode_H(th, T, s0, s1):
    """Independent check of C.Hcum at lag 0: backward ODE integration period by period (before smoking, smoking, after)."""
    from scipy.integrate import solve_ivp
    g, rho = np.exp(th[2]), np.exp(th[3])
    pq0, pqs = C.roots(g, rho), C.roots(g * np.exp(th[9]), rho * np.exp(th[10]))
    a = min(s0, T)
    b = max(min(s1, T), a)
    per = [(T - b, pq0, 1.0), (b - a, pqs, np.exp(th[8])), (a, pq0, 1.0)]
    z = tot = 0.0
    for L, (p, q), r in per:
        if L > 0:
            s = solve_ivp(lambda u, y: [(y[0] - p) * (y[0] - q), -r * y[0]], (0, L), [z, 0.0], rtol=1e-12, atol=1e-15, method="DOP853")
            z, tot = s.y[0, -1], tot + s.y[1, -1]
    return tot


def selftest():
    ok = {}
    T = np.array([45.0, 55.0, 62.0, 70.0, 80.0, 90.0])
    # (a) extra numbers off reproduce C2 exactly: wrapper hazards against direct C.hazard, C2 shares against gt2_prediction
    n = len(T)
    Dn = {"s0": np.full(n, np.inf), "s1": np.full(n, np.inf), "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    Dc = {"s0": np.full(n, START_AGE), "s1": T.copy(), "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    e = max(np.max(np.abs(h_never(T) / C.hazard(TH0, T, Dn, LAG) - 1)), np.max(np.abs(h_current(T) / C.hazard(TH0, T, Dc, LAG) - 1)))
    e2 = 0.0
    for k in (1, 5, 10, 15):
        f_, c_ = G2.rr(TH0, 50.0 + k, 50.0, LAG)
        e2 = max(e2, abs(shares_c2(50.0, [k])[0] - 100 * (f_ - 1) / (c_ - 1)))
    ok["a_off_equals_C2"] = bool(e < 1e-9 and e2 < 1e-7)
    print(f"selftest (a): C2 hazards (never, continuing smoker) against C.hazard: max relative difference {e:.2e} (limit 1e-9); C2 former-smoker shares at stop 50 against sim/gt2_prediction.py: {e2:.2e} points (limit 1e-7)")
    # (a2) independent ODE integration of Hcum (lag 0) for never, continuing and former smokers
    eo = 0.0
    th = TH0.copy()
    th[10] = 0.15
    th[8] = 0.2
    for (T_, a_, b_) in ((70.0, 20.0, 50.0), (62.0, 20.0, 62.0), (80.0, np.inf, np.inf), (55.0, 20.0, 40.0)):
        D = {"s0": np.array([a_]), "s1": np.array([b_]), "male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)}
        cl = float(C.Hcum(th, np.array([T_]), D, 0.0)[0])
        eo = max(eo, abs(cl / _ode_H(th, T_, a_, b_) - 1))
    ok["a2_ode"] = bool(eo < 1e-8)
    print(f"selftest (a2): C.Hcum (lag 0) against independent differential-equation integration, never / current / former smokers: max relative error {eo:.2e} (limit 1e-8)")
    # (b) limits: beta -> 0 gives h_c; beta -> infinity gives h_n (for t > 0); t = 0 gives h_c for any beta
    Tf = 50.0 + np.array([1.0, 5.0, 10.0, 20.0, 40.0])
    hc, hn = h_current(Tf), h_never(Tf)
    l0 = np.max(np.abs(h_former_relax(Tf, 50.0, w_logage, 1e-12) / hc - 1))
    linf = np.max(np.abs(h_former_relax(Tf, 50.0, w_logage, 1e6) / hn - 1))
    lt0 = max(abs(float(h_former_relax(np.array([50.0]), 50.0, w_logage, b)[0] / h_current(np.array([50.0]))[0] - 1)) for b in (0.5, 4.5, 15.0))
    ok["b_limits"] = bool(l0 < 1e-9 and linf < 1e-9 and lt0 < 1e-12)
    print(f"selftest (b): beta -> 0 gives h_c: max relative difference {l0:.2e}; beta -> infinity gives h_n: {linf:.2e}; t = 0 gives h_c for beta 0.5, 4.5, 15: {lt0:.2e} (limits 1e-9, 1e-9, 1e-12)")
    # (c) the model share equals w, for both laws, and for several stop ages; share(0) = 100
    ec = 0.0
    for A in (40.0, 50.0, 60.0, 70.0):
        ks = np.array([0.0, 1.0, 5.0, 10.0, 15.0, 30.0])
        ec = max(ec, np.max(np.abs(shares_model(A, ks, w_logage, 4.5) - 100 * w_logage(A + ks, A, 4.5))),
                 np.max(np.abs(shares_model(A, ks, w_const, 0.083) - 100 * w_const(A + ks, A, 0.083))))
    ok["c_share_is_w"] = bool(ec < 1e-7)
    print(f"selftest (c): share (RR former - 1)/(RR current - 1) from the model hazards against w, logage beta 4.5 and constrelax d 0.083, stops 40-70: max difference {ec:.2e} points (limit 1e-7)")
    # (d) no never-smoker crossing, and never above the continuing smoker, over beta, stop ages, k
    worst_lo, worst_hi = np.inf, -np.inf
    for beta in (0.5, 2.0, 4.5, 8.0, 15.0):
        for A in (35.0, 40.0, 50.0, 60.0, 70.0, 80.0):
            ks = np.arange(0.0, 60.01, 2.0)
            Tk = A + ks
            hf, hn_, hc_ = h_former_relax(Tk, A, w_logage, beta), h_never(Tk), h_current(Tk)
            worst_lo = min(worst_lo, float(np.min(hf / hn_ - 1)))
            worst_hi = max(worst_hi, float(np.max(hf / hc_ - 1)))
    ok["d_no_crossing"] = bool(worst_lo > -1e-12 and worst_hi < 1e-12)
    print(f"selftest (d): smallest (h_f / h_n - 1) over beta 0.5-15, stops 35-80, k 0-60: {worst_lo:+.3e} (>= 0); largest (h_f / h_c - 1): {worst_hi:+.3e} (<= 0)")
    # (e) the C2 current-smoker excess is positive at every age used (the share is defined)
    Tg = np.arange(36.0, 141.0, 1.0)
    ex = float(np.min(h_current(Tg) / h_never(Tg) - 1))
    ok["e_excess_positive"] = bool(ex > 1e-6)
    print(f"selftest (e): smallest RR current - 1 over ages 36-140 (smoking from 20): {ex:.4f} (> 0)")
    # (f) aspirin: c at W = 8 equals gt3; theta = 1 reproduces the gt3 death ORs (overall 0.9665, from year 5 0.9253)
    c8 = c_of_window(8)
    ci = abs(G3.ratio(c8, 0.0, 3.0, 8.0) - 0.76)
    o1 = asp_death_or(c8, 1.0, 0.0, 8.0)
    y1 = asp_death_or(c8, 1.0, 5.0, 8.0)
    eg = max(abs(o1 - G3.ratio(c8, LAG, 0.0, 8.0)), abs(y1 - G3.ratio(c8, LAG, 5.0, 8.0)))
    ok["f_theta1_is_gt3"] = bool(ci < 1e-9 and eg < 1e-9 and abs(c8 - 0.8713) < 1e-4 and round(o1, 4) == 0.9665 and round(y1, 4) == 0.9253)
    print(f"selftest (f): c(W=8) {c8:.9f} (0.8713); incidence OR {G3.ratio(c8, 0.0, 3.0, 8.0):.9f}; theta = 1: death OR overall {o1:.6f} (gt3 0.9665), from year 5 {y1:.6f} (gt3 0.9253); difference to G3.ratio {eg:.2e} (limit 1e-9)")
    # (g) theta calibration: reproduces 0.85 to 1e-9; the year-5 OR is theta times the gt3 value; theta moves the death OR (planted-fault guard); theta = 1 is the end
    th8 = theta_of_window(c8, 8)
    d8 = asp_death_or(c8, th8, 0.0, 8.0)
    y8 = asp_death_or(c8, th8, 5.0, 8.0)
    prop = abs(y8 - th8 * y1)
    mono = asp_death_or(c8, 0.5, 0.0, 8.0) < asp_death_or(c8, 0.9, 0.0, 8.0) < asp_death_or(c8, 1.0, 0.0, 8.0)
    nn, dd = asp_parts(c8, 0.0, 5.0)
    n2, d2 = asp_parts(c8, 5.0, 8.0)
    n_all, d_all = asp_parts(c8, 0.0, 8.0)
    split = max(abs(nn + n2 - n_all) / n_all, abs(dd + d2 - d_all) / d_all)
    ok["g_theta_calibration"] = bool(abs(d8 - 0.85) < 1e-9 and prop < 1e-12 and mono and split < 1e-12 and 0 < th8 < 1)
    print(f"selftest (g): theta {th8:.6f} gives death OR overall {d8:.9f} (0.85); year-5 OR {y8:.6f} = theta x {y1:.6f} (difference {prop:.1e}); monotone in theta: {mono}; [0,5] + [5,8] pieces equal [0,8]: {split:.1e}")
    # (h) loss scale and recovery of a planted beta, and of a planted d
    sh_pub = {k: SHARE_PUB[k][0] for k in (1, 5, 10, 15)}
    l_pub = smoking_loss([81.4, 57.2, 36.9, 26.7])
    l_one = smoking_loss([81.4 + SD[1], 57.2, 36.9, 26.7])
    plant = {k: 100.0 * float(w_logage(CAL_STOP + k, CAL_STOP, 6.3)) for k in (1, 5, 10, 15)}
    bh, vh = fit_1d(lambda b: loss_beta(b, plant), BMIN, BMAX)
    plant2 = {k: 100.0 * float(w_const(CAL_STOP + k, CAL_STOP, 0.17)) for k in (1, 5, 10, 15)}
    dh, vd = fit_1d(lambda d: smoking_loss(100.0 * w_const(CAL_STOP + KS_CAL, CAL_STOP, d), plant2), DMIN, DMAX)
    ok["h_loss_and_recovery"] = bool(l_pub < 1e-12 and abs(l_one - 1.0) < 1e-9 and abs(bh - 6.3) < 1e-6 and vh < 1e-9 and abs(dh - 0.17) < 1e-6 and vd < 1e-9)
    print(f"selftest (h): loss at the published points {l_pub:.1e}; one sd off in one share {l_one:.6f} (1); planted beta 6.3 recovered {bh:.8f} (loss {vh:.1e}); planted d 0.17 recovered {dh:.8f} (loss {vd:.1e})")
    # (i) half-life: closed form against the model crossing; proportional to stop age
    eh = 0.0
    for A in (35.0, 40.0, 45.0, 70.0, 80.0):
        eh = max(eh, abs(halflife_cross(lambda k, A=A: float(shares_model(A, [k], w_logage, 4.5)[0])) - halflife_closed(A, 4.5)))
    ratio = halflife_closed(70.0, 4.5) / halflife_closed(40.0, 4.5)
    ec2 = abs(halflife_cross(lambda k: float(shares_model(50.0, [k], w_const, 0.083)[0])) - halflife_const(0.083))
    ok["i_halflife"] = bool(eh < 1e-6 and abs(ratio - 70.0 / 40.0) < 1e-12 and ec2 < 1e-6)
    print(f"selftest (i): half-life from the model crossing against A (2^(1/beta) - 1), beta 4.5, stops 35-80: max difference {eh:.1e} y; ratio half-life(70)/half-life(40) {ratio:.6f} (= 70/40); constrelax crossing against ln2/d: {ec2:.1e}")
    # (j) determinism
    l1, l2 = loss_beta(4.321), loss_beta(4.321)
    ok["j_deterministic"] = bool(l1 == l2 and l1 < 1e8)
    print(f"selftest (j): loss at beta 4.321 evaluated twice: {l1:.9f} and {l2:.9f}")
    allok = all(ok.values())
    print("SELFTEST", "PASS" if allok else f"FAIL {[k for k, v in ok.items() if not v]}")
    return allok


# ----------------------------------------------------------------------------- report helpers
def inside(v, lo, hi):
    return bool(np.isfinite(v) and lo <= v <= hi)


def report_shares(sh, out, tag=""):
    out(f"  {tag}share remaining at stop 50, k = 1, 5, 10, 15: {', '.join(f'{x:.1f}' for x in sh)}")
    ins = [inside(sh[i], SHARE_PUB[k][1], SHARE_PUB[k][2]) for i, k in enumerate((1, 5, 10, 15))]
    out(f"  {tag}inside the published interval: shares 1, 5, 10, 15: {', '.join(str(x) for x in ins)}")
    return ins


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    out = print
    out("G-T7 mechanism logage: exposure-attributable excess hazard relaxes with clearance rate beta / attained age; aspirin = case-fatality module aspcf")
    out("  deterministic closed-form model calculation; no data and no outcome read; hypothesis generation only, no clinical claim, no treatment advice")
    out("  C2 numbers: g 0.088, smoking multiplier on g 1.245 (e2 0.219, not refitted), latency 5 y fixed lag; smoking from age 20; aspirin window 8 y (6 and 10 sensitivity), ages 50-70, both sexes")
    out("  h_f(T) = h_n(T) + w (h_c(T) - h_n(T)), w = (A/T)^beta ; exponent 1 on age fixed by assumption (a stated assumption, not a retrieved result); share remaining = w ; half-life = A (2^(1/beta) - 1)")
    out("  aspcf: aspirin = multiplier exp(-c) on g (c from the incidence OR 0.76, year 3 to W, lag 0) and theta on the death hazard from malignancies arising after randomisation (T > randomisation + 5 y)")
    out("  CALIBRATION targets (published, PMID 32603182 and 22440946): share of the excess remaining at 1, 5, 10, 15 y: " + "; ".join(f"{k}: {v[0]} ({v[1]}-{v[2]})" for k, v in SHARE_PUB.items()))
    out("                       aspirin incidence OR 0.76 (0.66-0.88) from year 3, met by c; aspirin death OR overall 0.85 (0.76-0.96), met by theta")
    out("  loss = sum of squared standardised deviations (sd = published interval width / 3.92): 4 shares (smoking, stop age 50 only) + aspirin death OR; 2 free numbers (beta, theta)")
    out("  HELD-OUT (not computed below until the fit is frozen): half-life by stop age 40 and 70; aspirin death OR from year 5")
    out("  DISCLOSURE (design contamination): the family was chosen after a scratch calculation, not saved and not a result, that already showed model-side half-lives and an aspirin value;")
    out("    the held-out step is therefore blind to the value of beta and theta, not to the choice of family. The half-life stop-age proxies (40, 70) and the +-30 % tolerance are the workflow's, not published.")

    out("\nREFERENCE C2 (fixed lag 5 y, growth-only action; no extra number): share remaining at stop 50, k = 1, 5, 10, 15: " + ", ".join(f"{x:.1f}" for x in shares_c2(50.0, KS_CAL)))
    out(f"  never-smoker crossing guard of C2 itself is not an issue here; RR current - 1 at ages 51-65 smallest {min(h_current(np.array([50.0 + k]))[0] / h_never(np.array([50.0 + k]))[0] - 1 for k in KS_CAL):.3f}")

    # ------------------------------------------------------------------ fit on the calibration targets only
    out(f"\nFIT ON THE CALIBRATION TARGETS ONLY (beta: 3000-point grid then bounded search over [{BMIN}, {BMAX}]; theta: exact root of the death OR, range [{TMIN}, {TMAX}])")
    beta, vb = fit_1d(loss_beta, BMIN, BMAX)
    sh = 100.0 * w_logage(CAL_STOP + KS_CAL, CAL_STOP, beta)
    shm = shares_model(CAL_STOP, KS_CAL, w_logage, beta)
    d_c, v_d = fit_1d(loss_const, DMIN, DMAX)
    d_c2 = shares_c2(CAL_STOP, KS_CAL)
    v_c2 = smoking_loss(d_c2)
    W = WINDOW
    cW = c_of_window(W)
    thW = theta_of_window(cW, W)
    asp_l = asp_loss(thW, cW, W) if np.isfinite(thW) else float("inf")
    dW = asp_death_or(cW, thW, 0.0, float(W))
    incW = G3.ratio(cW, 0.0, 3.0, float(W))
    total = vb + asp_l
    at_bound = (beta - BMIN) < 0.02 * (BMAX - BMIN) or (BMAX - beta) < 0.02 * (BMAX - BMIN)
    out(f"FROZEN FIT: beta = {beta:.4f} ; theta = {thW:.4f} ; c = {cW:.4f} (multiplier on g exp(-c) {np.exp(-cW):.4f}) ; loss {total:.3f} (smoking {vb:.3f}, aspirin death {asp_l:.3f})")
    ins = report_shares(shm, out)
    out(f"  aspirin (window {W}): incidence OR (year 3 to {W}, lag 0) {incW:.3f} (0.76); death OR overall (0 to {W}) {dW:.4f} (0.85; interval 0.76-0.96)")
    reach_s = all(ins)
    reach_a = bool(np.isfinite(thW) and TMIN <= thW <= TMAX and inside(dW, *ASP_PUB["death"][1:]) and abs(incW - 0.76) < 1e-6)
    reach = reach_s and reach_a
    out(f"  beta at a bound (within 2 % of [{BMIN}, {BMAX}]): {at_bound}; theta inside [{TMIN}, {TMAX}]: {bool(np.isfinite(thW) and TMIN <= thW <= TMAX)}")
    out(f"  CALIBRATION REACHABLE: {reach} (shares inside: {reach_s}; aspirin inside: {reach_a}); model share equals w to {np.max(np.abs(shm - sh)):.1e} points")
    gh_lo = np.inf
    for A in (40.0, 50.0, 60.0, 70.0):
        ks = np.arange(0.0, 60.01, 1.0)
        Tk = A + ks
        gh_lo = min(gh_lo, float(np.min(h_former_relax(Tk, A, w_logage, beta) / h_never(Tk) - 1)))
    out(f"  GUARD smallest (h_f / h_n - 1) over stops 40-70, k 0-60: {gh_lo:+.4f} (>= 0: no never-smoker crossing); NEGATIVE SHARE FLAG: {gh_lo < -1e-12}")

    # rivals fitted on the calibration targets only, frozen before any held-out read
    out("\nRIVAL constrelax: w = exp(-d t), one smoking number d, same aspcf (theta, c identical)")
    out(f"  best d = {d_c:.4f} per year (bounds {DMIN}-{DMAX}); smoking loss {v_d:.3f}; total loss with the same aspirin term {v_d + asp_l:.3f}; logage total {total:.3f}; difference {v_d - vb:.3f} (bar 3.84)")
    shc = shares_model(CAL_STOP, KS_CAL, w_const, d_c)
    insc = report_shares(shc, out, "constrelax: ")
    out("RIVAL C2 plus aspcf only (0 smoking numbers): fixed-lag growth-only C2")
    out(f"  smoking loss {v_c2:.3f}; difference to logage {v_c2 - vb:.3f} (bar 3.84)")
    insc2 = report_shares(d_c2, out, "C2 only: ")
    out("  all fits above are frozen; the held-out block follows")

    out("\nSAME FROZEN FIT AT THE OTHER STOP AGES (share remaining %, k = 1, 5, 10, 15; smoking from 20; the pooled intervals belong to stop 50 only):")
    for stop in (40.0, 60.0):
        out(f"  stop {stop:.0f}: {', '.join(f'{x:.1f}' for x in shares_model(stop, KS_CAL, w_logage, beta))}")

    # ------------------------------------------------------------------ held-out, once
    out("\nHELD-OUT QUANTITIES, computed once from the frozen fit")
    h40 = halflife_cross(lambda k: float(shares_model(40.0, [k], w_logage, beta)[0]))
    h70 = halflife_cross(lambda k: float(shares_model(70.0, [k], w_logage, beta)[0]))
    y5 = asp_death_or(cW, thW, 5.0, float(W))
    out(f"  half-life of the excess, stop age 40 (the under-50 group): {h40:.2f} years  (published under 50: 6.98; declared tolerance 4.886-9.074, not a published interval)")
    out(f"  half-life of the excess, stop age 70 (the 70-and-over group): {h70:.2f} years  (published 70 and over: 12.99; declared tolerance 9.093-16.887, not a published interval)")
    out(f"  aspirin death OR from year 5 (5 to {W} years): {y5:.3f}  (published 0.63, 0.49-0.82) ; inside: {inside(y5, 0.49, 0.82)}")
    out(f"  ordering check (published: shorter half-life for earlier stop): half-life(40) < half-life(70): {h40 < h70}; ratio 70/40 {h70 / h40:.2f} (published 12.99/6.98 = {12.99 / 6.98:.2f})")
    ho = [inside(h40, HL_TOL[0], HL_TOL[1]), inside(h70, HL_TOL[2], HL_TOL[3]), inside(y5, 0.49, 0.82)]
    out(f"  inside the declared tolerance: halflife_u50 {ho[0]}; halflife_o70 {ho[1]}; asp_death_y5 {ho[2]}")
    out("  other stop ages (information): " + "; ".join(f"stop {int(A)}: {halflife_cross(lambda k, A=A: float(shares_model(A, [k], w_logage, beta)[0])):.2f} y" for A in (35.0, 45.0, 75.0, 80.0)))
    hr40 = halflife_cross(lambda k: float(shares_model(40.0, [k], w_const, d_c)[0]))
    hr70 = halflife_cross(lambda k: float(shares_model(70.0, [k], w_const, d_c)[0]))
    out(f"  held-out of rival constrelax (d {d_c:.4f}): half-life 40 {hr40:.2f}; 70 {hr70:.2f}; aspirin death OR from year 5 {y5:.3f} (same aspcf); inside tolerance u50 {inside(hr40, HL_TOL[0], HL_TOL[1])}, o70 {inside(hr70, HL_TOL[2], HL_TOL[3])}")
    hc40 = halflife_cross(lambda k: float(shares_c2(40.0, [k])[0]))
    hc70 = halflife_cross(lambda k: float(shares_c2(70.0, [k])[0]))
    out(f"  held-out of rival C2 only: half-life 40 {hc40:.2f}; 70 {hc70:.2f}; aspirin death OR from year 5 {y5:.3f} (same aspcf)")
    out(f"  the aspirin year-5 OR is theta x the gt3 value ({asp_death_or(cW, 1.0, 5.0, float(W)):.4f}) and theta was fixed by the overall death OR, so it is not an independent test of the family; it shares trials with the calibration")

    out("\n  SENSITIVITY of the aspirin leg to the window (c recalibrated on the incidence OR 0.76 and theta on the death OR 0.85 at each window; for information, not the base case)")
    sens = {}
    for Wx in (6, 8, 10):
        cx = c_of_window(Wx)
        if not np.isfinite(cx):
            out(f"    W {Wx}: incidence OR 0.76 not reachable by any multiplier on g")
            continue
        tx = theta_of_window(cx, Wx)
        if not np.isfinite(tx):
            out(f"    W {Wx}: c {cx:.4f}; no theta in [{TMIN}, {TMAX}] gives death OR 0.85")
            continue
        yx = asp_death_or(cx, tx, 5.0, float(Wx))
        sens[Wx] = (cx, tx, yx)
        out(f"    W {Wx}: c {cx:.4f}; theta {tx:.4f}; gt3 (theta 1) death OR overall {asp_death_or(cx, 1.0, 0.0, float(Wx)):.4f}, from year 5 {asp_death_or(cx, 1.0, 5.0, float(Wx)):.4f}; with theta: from year 5 {yx:.4f}; inside 0.49-0.82: {inside(yx, 0.49, 0.82)}")

    # ------------------------------------------------------------------ identifiability
    out("\nIDENTIFIABILITY: profile of the loss in each extra number (calibration targets only; 20 grid points each; the two numbers are separable: beta is fixed by the four shares, theta by the death OR)")
    gb = np.linspace(BMIN, BMAX, 20)
    pb = [(b, loss_beta(b) - vb) for b in gb]
    out("  profile in beta, beta in [0.5, 15]: beta, loss - min")
    for b, v in pb:
        out(f"     beta {b:7.3f}  loss - min {v:10.3f}")
    gt = np.linspace(TMIN, TMAX, 20)
    pt = [(t, asp_loss(t, cW, W) - asp_l) for t in gt]
    out(f"  profile in theta, theta in [{TMIN}, {TMAX}] (window {W}): theta, loss - min")
    for t, v in pt:
        out(f"     theta {t:7.3f}  loss - min {v:10.3f}")
    nb = sum(1 for _, v in pb if v <= 3.84)
    nt = sum(1 for _, v in pt if v <= 3.84)
    flat_b, flat_t = nb >= 10, nt >= 10
    out(f"  points within 3.84 of the minimum: beta {nb} of 20; theta {nt} of 20; rule: flat in a number when at least half of its 20 grid points are within 3.84. flat in beta: {flat_b}; flat in theta: {flat_t}")
    fine = np.linspace(BMIN, BMAX, 14501)
    lf = np.array([loss_beta(b) for b in fine])
    band = fine[lf - vb <= 3.84]
    out(f"  beta with loss within 3.84 of the minimum (fine grid, step 0.001): {band.min():.3f} to {band.max():.3f}")
    tf = np.linspace(TMIN, TMAX, 19001)
    tl = np.array([asp_loss(t, cW, W) for t in tf])
    tband = tf[tl - asp_l <= 3.84]
    out(f"  theta with loss within 3.84 of the minimum (fine grid): {tband.min():.3f} to {tband.max():.3f} (the death OR overall interval 0.76-0.96 is the only constraint on theta)")
    out("  propagation of the 3.84 bands to the held-out values (information, after the held-out read; not a new fit):")
    out(f"     half-life stop 40: {halflife_closed(40.0, band.max()):.2f} to {halflife_closed(40.0, band.min()):.2f} y; stop 70: {halflife_closed(70.0, band.max()):.2f} to {halflife_closed(70.0, band.min()):.2f} y")
    out(f"     year-5 OR: {tband.min() * asp_death_or(cW, 1.0, 5.0, float(W)):.3f} to {tband.max() * asp_death_or(cW, 1.0, 5.0, float(W)):.3f} (theta band times the gt3 value)")
    prof_flat = flat_b or flat_t
    out(f"  PROFILE FLAT: {prof_flat}")

    rival_equal = (v_d - vb < 3.84) or (v_c2 - vb < 3.84)
    out(f"\nRIVALS: constrelax loss - logage loss {v_d - vb:.3f}; C2-only loss - logage loss {v_c2 - vb:.3f}; a rival fits equally well (a difference below 3.84): {rival_equal}")
    out(f"  constrelax reaches all four calibration intervals: {all(insc)}; C2 only: {all(insc2)}")
    out(f"  held-out comparison: logage inside the tolerance (u50, o70): {ho[0]}, {ho[1]}; constrelax: {inside(hr40, HL_TOL[0], HL_TOL[1])}, {inside(hr70, HL_TOL[2], HL_TOL[3])}; the age slope of the half-life is the only thing separating them (logage 70/40 ratio {h70 / h40:.2f}, constrelax {hr70 / hr40:.2f})")

    out("\n" + "=" * 78)
    out(f"SUMMARY: calibration reachable {reach}; held-out inside (u50, o70 under the declared tolerance, y5): {ho}; profile flat {prof_flat}; rival fits equally {rival_equal}; negative-share flag {gh_lo < -1e-12}")
    if not reach:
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
