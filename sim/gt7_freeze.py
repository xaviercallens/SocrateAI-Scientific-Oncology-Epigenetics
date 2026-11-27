#!/usr/bin/env python3
"""G-T7, mechanism "freeze": arrested progression of the exposure-attributable excess hazard after the exposure stops.

    python3 -P sim/gt7_freeze.py --selftest > results/gt7_freeze_selftest.txt
    python3 -P sim/gt7_freeze.py            > results/gt7_freeze_log.txt

Deterministic; no data and no outcome are read (model calculations). Hypothesis generation only; no clinical claim; not advice.
Reading (a late-stage reading in the spirit of multistage reasoning, hazard rising as a power of age; no reference has been retrieved for it and none is
claimed): once the exposure stops, the exposed lesions stop advancing, so the ABSOLUTE excess death hazard of a former smoker stays where it was at the stop
age A while the never-smoker hazard keeps rising with age. A fraction of progression resumes, controlled by epsilon:
    h_f(T) = h_n(T) + [h_c(A) - h_n(A)] * (h_n(T) / h_n(A))^epsilon,   T = A + t,
h_n and h_c = hazard of a never smoker and of a continuing smoker (smoking from age 20) in C2 of E17 (sim/cell_level_model.py, closed form, fixed latency 5 y,
E21 numbers: g 0.088, smoking multiplier on g 1.245). epsilon = 0: absolute excess frozen (0-number rival). epsilon = 1: relative excess constant.
Share of the excess remaining = (h_f - h_n) / (h_c - h_n) = (RR former - 1) / (RR current - 1), the published scale (PMID 32603182). Sex and covariates cancel.
The mechanism acts on the whole pipeline, so the 1-year share can drop; it is an excess-hazard law, not a clone model.

ASPIRIN (shared module "aspcf", defined here because no such file exists in the repository when this was written; stated, not hidden):
  - c: ONE multiplier exp(-c) on g from randomisation (th[9] = -c, never stopped), calibrated ONLY on the incidence OR 0.76 (lag 0, year 3 to W, W = 8 base,
    6 and 10 sensitivity; ages 50-70 at randomisation, both sexes; exactly gt3_aspirin_prediction.py).
  - theta: ONE case-fatality factor on the treated deaths from malignancies arising after randomisation (fixed lag: deaths from year 5 on), calibrated ONLY so that
    the cancer-death OR over the whole window 0 to W equals 0.85. theta = 1 is gt3 (C2, growth-only). Held out: the death OR from year 5 = theta * n2 / d2.
  Note on what that held-out number is: with a fixed lag the first 5 years of deaths are untouched, so the year-5 OR follows by arithmetic from theta and the share of
  early deaths; it tests the published time pattern (0.85 overall, 0.63 from year 5) against this arithmetic, not the freeze mechanism, which does not act on aspirin.

Targets fixed in program/TREATMENT-GOAL.md section 9 (never edited here). Calibration: share remaining 1, 5, 10, 15 y after stopping (stop age 50, smoking from 20),
aspirin incidence OR 0.76 and death OR over the window 0.85. Held out: half-life of the excess for stop age 40 (under 50 group) and 70 (70 and over), aspirin death OR
from year 5. Half-life intervals are +-30 % of the point values, a tolerance declared by the workflow (not published, not part of the fixed pass rule).
The fit is frozen and printed before the held-out block.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import gt2_prediction as G2           # noqa: E402
import gt3_aspirin_prediction as G3   # noqa: E402

TH0 = P.truth(0.088)
LAG = C.LAG                            # 5 years, fixed
START_AGE = 20.0
CAL_STOP = 50.0
KS_FIT = (1.0, 5.0, 10.0, 15.0)
KMAX, KSTEP = 60.0, 0.05
AGES = G3.AGES
W_BASE = 8

SHARE_PUB = {1: (81.4, 64.1, 98.2), 5: (57.2, 45.7, 67.3), 10: (36.9, 28.3, 47.9), 15: (26.7, 20.2, 34.3)}
ASP_PUB = {"inc3": (0.76, 0.66, 0.88), "death": (0.85, 0.76, 0.96), "death5": (0.63, 0.49, 0.82)}
HL_PUB = {"u50": 6.98, "o70": 12.99}
HL_BAND = {"u50": (4.886, 9.074), "o70": (9.093, 16.887)}     # +-30 %, declared by the workflow
SD = {k: (v[2] - v[1]) / 3.92 for k, v in SHARE_PUB.items()}
SD_A = (ASP_PUB["death"][2] - ASP_PUB["death"][1]) / 3.92
HL_STOP = {"u50": 40.0, "o70": 70.0}


# ----------------------------------------------------------------------------- C2 hazards (closed form, fixed lag)
def _hz(T, s0, s1):
    T = np.atleast_1d(np.asarray(T, float))
    n = len(T)
    D = {"s0": np.full(n, s0, float), "s1": np.broadcast_to(np.asarray(s1, float), (n,)).copy(),
         "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    return C.hazard(TH0, T, D, LAG)


def h_never(T):
    return _hz(T, 0.0, 0.0)


def h_cur(T):
    T = np.atleast_1d(np.asarray(T, float))
    return _hz(T, START_AGE, T)                                   # smoking from 20 up to T


def h_form_c2(T, A):
    return _hz(T, START_AGE, A)                                   # C2 as it stands: growth-only action, switched off at A


def h_form(T, A, eps):
    """Freeze law: h_f(T) = h_n(T) + [h_c(A) - h_n(A)] (h_n(T)/h_n(A))^eps  (T >= A)."""
    hnA, hcA = float(h_never(A)[0]), float(h_cur(A)[0])
    hn = h_never(T)
    return hn + (hcA - hnA) * (hn / hnA) ** eps


def share_eps(eps, A, ks):
    """Share of the excess remaining in percent at A + k; eps = None gives C2 itself (growth-only, fixed lag)."""
    T = A + np.atleast_1d(np.asarray(ks, float))
    hn, hc = h_never(T), h_cur(T)
    hf = h_form_c2(T, A) if eps is None else h_form(T, A, eps)
    return 100.0 * (hf - hn) / (hc - hn)


def halflife(eps, A, kmax=KMAX, step=KSTEP):
    """Years after stopping at which the share first falls to 50 % (linear interpolation on a 0.05 y grid); inf if not within kmax years."""
    ks = np.arange(0.0, kmax + step / 2, step)
    sh = share_eps(eps, A, ks)
    below = np.where(sh <= 50.0)[0]
    if len(below) == 0:
        return float("inf")
    i = below[0]
    if i == 0:
        return 0.0
    return float(ks[i - 1] + step * (sh[i - 1] - 50.0) / (sh[i - 1] - sh[i]))


# ----------------------------------------------------------------------------- aspirin module aspcf
def asp_sums(c, t1, t2, lag=LAG):
    """Treated and control expected events (both sexes, ages 50-70) between t1 and t2 years after randomisation (lag 0 = incidence)."""
    num = den = 0.0
    for male in (0.0, 1.0):
        for tr in (True, False):
            v = G3.cum(c, male, AGES, t2, lag, tr) - G3.cum(c, male, AGES, t1, lag, tr)
            if tr:
                num += v.sum()
            else:
                den += v.sum()
    return num, den


def asp_module(W, target_inc=0.76, target_death=0.85):
    """c on the incidence OR only; theta on the death OR over 0..W only. Returns dict with c, theta and the event sums."""
    c = G3.calibrate(target_inc, LAG, W)                           # incidence: lag 0, year 3 to W
    if not np.isfinite(c):
        return {"c": float("nan")}
    n1, d1 = asp_sums(c, 0.0, LAG)
    n2, d2 = asp_sums(c, LAG, W)
    theta = (target_death * (d1 + d2) - n1) / n2
    return {"c": c, "theta": theta, "n1": n1, "d1": d1, "n2": n2, "d2": d2, "W": W}


def asp_or_all(m, theta):
    return (m["n1"] + theta * m["n2"]) / (m["d1"] + m["d2"])


def asp_or_y5(m, theta):
    return theta * m["n2"] / m["d2"]


def asp_inc(c, W):
    n, d = asp_sums(c, 3.0, float(W), 0.0)
    return n / d


# ----------------------------------------------------------------------------- loss on the calibration targets
def smoking_loss(eps):
    """Squared standardised deviations (sd = published interval width / 3.92) of the four shares at stop 50. Aspirin terms are zero by construction
    (c matches the incidence OR, theta the death OR exactly), identical for the mechanism and its rival, and so left out of differences."""
    sh = share_eps(eps, CAL_STOP, KS_FIT)
    return float(sum(((v - SHARE_PUB[k][0]) / SD[k]) ** 2 for v, k in zip(sh, (1, 5, 10, 15))))


def fit_eps():
    """One number in [0, 1]: coarse grid 0.005, then bounded Brent refinement around the best grid point. Deterministic."""
    grid = np.arange(0.0, 1.0 + 1e-9, 0.005)
    ls = np.array([smoking_loss(e) for e in grid])
    i = int(np.argmin(ls))
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    r = minimize_scalar(smoking_loss, bounds=(lo, hi), method="bounded", options={"xatol": 1e-10})
    e = float(r.x)
    best = min((smoking_loss(e), e), (float(ls[i]), float(grid[i])))
    return best[1], best[0]


def inside(v, lohi):
    return lohi[0] <= v <= lohi[1]


# ----------------------------------------------------------------------------- self-test
def _checks(share_fn, hform_fn, asp_fn):
    """The checks proper, parametrised by the implementation so that planted faults can be passed through the same code."""
    out = {}
    A_list, ks = (40.0, 50.0, 60.0, 70.0), np.array([0.0, 1.0, 5.0, 10.0, 15.0, 20.0, 40.0])
    # eps = 0: constant absolute excess
    e0 = 0.0
    for A in A_list:
        T = A + np.arange(0.0, 41.0, 5.0)
        ex = hform_fn(T, A, 0.0) - h_never(T)
        e0 = max(e0, np.max(np.abs(ex / (float(h_cur(A)[0]) - float(h_never(A)[0])) - 1)))
    out["eps0_constant_absolute_excess"] = (e0 < 1e-12, f"max relative deviation of h_f - h_n from the frozen excess {e0:.1e} (limit 1e-12)")
    # eps = 1: relative excess constant: share = (RRc(A) - 1) / (RRc(T) - 1)
    e1 = 0.0
    for A in A_list:
        T = A + ks[1:]
        rr_A = float(h_cur(A)[0] / h_never(A)[0])
        want = 100 * (rr_A - 1) / (h_cur(T) / h_never(T) - 1)
        e1 = max(e1, np.max(np.abs(share_fn(1.0, A, ks[1:]) - want)))
    out["eps1_relative_excess_constant"] = (e1 < 1e-9, f"max difference of the eps = 1 share to (RRc(A) - 1)/(RRc(T) - 1): {e1:.1e} points (limit 1e-9)")
    # share at k = 0 is 100 and never below never smokers (share >= 0)
    mn, mx, s0 = 1e9, -1e9, 0.0
    for eps in (0.0, 0.1, 0.3, 0.6, 1.0):
        for A in A_list:
            sh = share_fn(eps, A, np.arange(0.0, 60.01, 0.5))
            mn, mx = min(mn, sh.min()), max(mx, sh.max())
            s0 = max(s0, abs(sh[0] - 100.0))
    out["never_below_never_smokers"] = (mn >= 0.0 and s0 < 1e-9,
                                        f"over eps 0-1, stop 40-70, k 0-60: min share {mn:.3f} (must be >= 0), |share(k=0) - 100| {s0:.1e}; max share {mx:.1f} (informational: above 100 only at ages where C2's current-smoker excess has fallen, past about 85)")
    # monotone in eps (more progression resumed = more excess left)
    ok = True
    for A in A_list:
        sh = np.array([share_fn(e, A, [10.0])[0] for e in (0.0, 0.25, 0.5, 0.75, 1.0)])
        ok &= bool(np.all(np.diff(sh) > 0))
    out["monotone_in_eps"] = (ok, "share at 10 y after stopping increases with eps at every stop age")
    # aspirin: theta = 1 reproduces gt3
    m = asp_fn(W_BASE)
    cc = G3.calibrate(0.76, 5.0, W_BASE)
    d_all = abs(asp_or_all(m, 1.0) - G3.ratio(cc, 5.0, 0.0, W_BASE))
    d_y5 = abs(asp_or_y5(m, 1.0) - G3.ratio(cc, 5.0, 5.0, W_BASE))
    d_c = abs(m["c"] - cc)
    out["theta1_equals_gt3"] = (max(d_all, d_y5, d_c) < 1e-9, f"theta = 1: death OR overall differs from gt3 by {d_all:.1e}, from year 5 by {d_y5:.1e}, c by {d_c:.1e} (limit 1e-9)")
    d_t = abs(asp_or_all(m, m["theta"]) - 0.85)
    out["theta_hits_death_or"] = (d_t < 1e-12, f"theta {m['theta']:.6f}: death OR over 0..{W_BASE} = {asp_or_all(m, m['theta']):.9f} (target 0.85)")
    return out


def _first_root(f, A, step=0.5, span=60.0):
    """First sign change of f on A, A + step, ... (f(A) < 0), then Brent on that bracket; None if there is none within span years."""
    from scipy.optimize import brentq
    ts = np.arange(A, A + span + step / 2, step)
    v = [f(t) for t in ts]
    for i in range(len(ts) - 1):
        if v[i] < 0 <= v[i + 1]:
            return brentq(f, ts[i], ts[i + 1], xtol=1e-10)
    return None


def selftest():
    ok = {}
    pr = lambda s: print(s, flush=True)
    # (a) C2 reproduced: tabulated hazards equal C.hazard directly, and the growth-only share equals gt2_prediction's
    n = 6
    ages = np.array([35.0, 45.0, 55.0, 65.0, 75.0, 90.0])
    D = {"s0": np.full(n, START_AGE), "s1": np.full(n, 50.0), "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}
    e_a = float(np.max(np.abs(h_form_c2(ages, 50.0) / C.hazard(TH0, ages, D, LAG) - 1)))
    e_a2 = 0.0
    for A in G2.STOPS:
        for k in (1, 5, 10, 15, 20):
            f_, c_ = G2.rr(TH0, A + k, A, 5.0)
            e_a2 = max(e_a2, abs(share_eps(None, A, [k])[0] - 100 * (f_ - 1) / (c_ - 1)))
    ok["a_c2_reproduced"] = e_a < 1e-9 and e_a2 < 1e-9
    pr(f"selftest (a): C2 growth-only path: hazard against C.hazard max relative difference {e_a:.1e}; share against sim/gt2_prediction.py rr() at stop 40/50/60, k = 1..20: max difference {e_a2:.1e} points (limit 1e-9 for both)")
    # (b) eps = 1 is related to, but not equal to, C2 (relative-excess persistence vs growth-only action with a 5 y lag: C2 holds the share at 100 for 5 years,
    #     eps = 1 does not); tolerance stated, reported by k, and the difference must be nonzero
    e_b, where, per_k = 0.0, None, {}
    for A in G2.STOPS:
        for k in (1, 5, 10, 15, 20):
            f_, c_ = G2.rr(TH0, A + k, A, 5.0)
            d_ = abs(share_eps(1.0, A, [k])[0] - 100 * (f_ - 1) / (c_ - 1))
            per_k[k] = max(per_k.get(k, 0.0), d_)
            if d_ > e_b:
                e_b, where = d_, (A, k)
    ok["b_eps1_near_gt2"] = TOL_B_LO < e_b < TOL_B
    pr(f"selftest (b): eps = 1 (relative excess constant) against sim/gt2_prediction.py shares (stop 40/50/60, k = 1..20): max difference {e_b:.2f} points at stop {where[0]:.0f}, k = {where[1]} "
       f"(by k: {', '.join(f'{k}: {v:.1f}' for k, v in per_k.items())}); stated tolerance {TOL_B:g} points (a loose bound: C2 keeps the share at 100 for the 5 y latency, eps = 1 does not); not equal to C2 by construction, so > {TOL_B_LO:g} is required")
    # (c)-(h) the mechanism checks
    res = _checks(share_eps, h_form, asp_module)
    for k, (good, msg) in res.items():
        ok[k] = bool(good)
        pr(f"selftest ({k}): {'ok' if good else 'FAIL'}: {msg}")
    # (i) half-life against an independent root-solve
    hl_err = 0.0
    for A in (40.0, 50.0, 70.0):
        f0 = lambda T: (float(h_cur(T)[0]) - float(h_never(T)[0])) - 2.0 * (float(h_cur(A)[0]) - float(h_never(A)[0]))       # eps = 0: E_c(T) = 2 E_c(A)
        Tstar = _first_root(f0, A)
        hl_err = max(hl_err, abs(halflife(0.0, A) - (Tstar - A)))
        f1 = lambda T: float(h_cur(T)[0] / h_never(T)[0]) - 1.0 - 2.0 * (float(h_cur(A)[0] / h_never(A)[0]) - 1.0)           # eps = 1: RRc(T) - 1 = 2 (RRc(A) - 1)
        Tstar1 = _first_root(f1, A)
        hl_err = max(hl_err, (abs(halflife(1.0, A) - (Tstar1 - A)) if Tstar1 is not None else (0.0 if np.isinf(halflife(1.0, A)) else 99.0)))
    ok["i_halflife_vs_root"] = hl_err < 0.01
    pr(f"selftest (i): half-life on the 0.05 y grid against an independent root-solve of the 50 % condition, eps 0 and 1, stop 40/50/70: max difference {hl_err:.1e} y (limit 0.01; the grid interpolates linearly)")
    ok["i2_halflife_inf"] = bool(np.isinf(halflife(1.0, 70.0, kmax=1.0)))
    pr(f"selftest (i2): a share that has not reached 50 % within the horizon gives inf (here eps = 1, stop 70, horizon 1 y): {halflife(1.0, 70.0, kmax=1.0)}")
    # (j) calibration targets reproducible: two fits identical; frozen values reproduced
    e_a_, l_a = fit_eps()
    e_b_, l_b = fit_eps()
    ok["j_fit_deterministic"] = e_a_ == e_b_ and l_a == l_b and 0.0 <= e_a_ <= 1.0
    sh = share_eps(e_a_, CAL_STOP, KS_FIT)
    ok["j2_loss_consistent"] = abs(smoking_loss(e_a_) - l_a) < 1e-12 and abs(sum(((v - SHARE_PUB[k][0]) / SD[k]) ** 2 for v, k in zip(sh, (1, 5, 10, 15))) - l_a) < 1e-12
    pr(f"selftest (j): fit twice: eps {e_a_:.9f} and {e_b_:.9f}, loss {l_a:.9f} and {l_b:.9f}; loss recomputed from the shares agrees: {ok['j2_loss_consistent']}")
    # (j3) fit recovery: plant eps = 0.37 as a world, fit it back (loss against its own shares, same optimiser)
    tgt = share_eps(0.37, CAL_STOP, KS_FIT)
    f_rec = lambda e: float(np.sum((share_eps(e, CAL_STOP, KS_FIT) - tgt) ** 2))
    r = minimize_scalar(f_rec, bounds=(0.0, 1.0), method="bounded", options={"xatol": 1e-10})
    ok["j3_recovery"] = abs(r.x - 0.37) < 1e-5
    pr(f"selftest (j3): planted eps 0.37 recovered as {r.x:.7f} (limit 1e-5)")

    # (k) planted faults must be caught by the same checks
    def sh_swapped(eps, A, ks):          # exponent inverted: (h_n(A)/h_n(T))^eps
        T = A + np.atleast_1d(np.asarray(ks, float))
        hnA, hcA = float(h_never(A)[0]), float(h_cur(A)[0])
        hn, hc = h_never(T), h_cur(T)
        return 100 * (hcA - hnA) * (hnA / hn) ** eps / (hc - hn)

    def hf_swapped(T, A, eps):
        hnA, hcA = float(h_never(A)[0]), float(h_cur(A)[0])
        return h_never(T) + (hcA - hnA) * (hnA / h_never(T)) ** eps

    def hf_excessT(T, A, eps):           # excess taken at T instead of A
        hn = h_never(T)
        return hn + (h_cur(T) - hn) * (hn / float(h_never(A)[0])) ** eps

    def sh_excessT(eps, A, ks):
        T = A + np.atleast_1d(np.asarray(ks, float))
        hn, hc = h_never(T), h_cur(T)
        return 100 * (hf_excessT(T, A, eps) - hn) / (hc - hn)

    def asp_wrong(W):                     # event sums of treated and control swapped in the second period
        m = dict(asp_module(W))
        m["d2"], m["n2"] = m["n2"], m["d2"]
        return m

    caught = []
    for name, fs, fh, fa in (("exponent inverted", sh_swapped, hf_swapped, asp_module), ("excess taken at T", sh_excessT, hf_excessT, asp_module),
                             ("aspirin parts swapped", share_eps, h_form, asp_wrong)):
        r_ = _checks(fs, fh, fa)
        failed = [k for k, (g, _) in r_.items() if not g]
        caught.append(bool(failed))
        pr(f"selftest (k): planted fault '{name}': failing checks {failed if failed else 'NONE (not caught)'}")
    ok["k_faults_caught"] = all(caught)
    allok = all(ok.values())
    pr("SELFTEST " + ("PASS" if allok else "FAIL " + str([k for k, v in ok.items() if not v])))
    return allok


TOL_B, TOL_B_LO = 30.0, 1e-6


# ----------------------------------------------------------------------------- main
def fmt(v, d=1):
    return "inf" if np.isinf(v) else f"{v:.{d}f}"


def first_eps(pred):
    for e in np.arange(0.0, 1.0001, 0.001):
        if pred(e):
            return f"{e:.3f}"
    return "never"


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    out = lambda s="": print(s, flush=True)
    out("G-T7 MECHANISM freeze: ARRESTED PROGRESSION OF THE EXPOSURE-ATTRIBUTABLE EXCESS (epsilon) + aspirin module aspcf (c on incidence, theta on death overall)")
    out("  deterministic model calculation; no data, no outcome; hypothesis generation only; no clinical claim, no advice")
    out(f"  base: g 0.0880, smoking multiplier on g {np.exp(TH0[9]):.4f}, rho {np.exp(TH0[3]):.3g}, fixed lag {LAG:.0f} y, smoking from {START_AGE:.0f}, stop age {CAL_STOP:.0f} for the calibration shares")
    out("  h_f(T) = h_n(T) + [h_c(A) - h_n(A)] (h_n(T)/h_n(A))^epsilon ; share = (h_f - h_n)/(h_c - h_n) ; epsilon in [0, 1] (extra number 1 of 2); theta in (0, 1] (extra number 2 of 2)")
    out("  loss = sum of squared misses on the 4 shares, sd = published interval width / 3.92 (as the other G-T7 scripts); the aspirin terms are zero by construction (c exact on the incidence OR, theta exact on the death OR)")
    out("  guard: share >= 0 (never below never smokers) holds by construction for any epsilon (checked in the self-test)")
    out()
    out("CALIBRATION FIT (calibration targets only; the held-out quantities are not computed at this point)")
    sh_c2 = share_eps(None, CAL_STOP, KS_FIT)
    out(f"  C2 as it stands (growth-only, fixed lag): shares at 1, 5, 10, 15 y {[round(float(v), 1) for v in sh_c2]} (published 81.4, 57.2, 36.9, 26.7) ; loss {sum(((v - SHARE_PUB[k][0]) / SD[k]) ** 2 for v, k in zip(sh_c2, (1, 5, 10, 15))):.3f}")
    eps, L = fit_eps()
    sh = share_eps(eps, CAL_STOP, KS_FIT)
    asp = {W: asp_module(W) for W in (6, 8, 10)}
    a = asp[W_BASE]
    out(f"  freeze: epsilon = {eps:.4f}  [loss {L:.3f}]")
    out(f"    shares at 1, 5, 10, 15 y {[round(float(v), 1) for v in sh]} (published 81.4, 57.2, 36.9, 26.7)")
    out(f"    aspirin (W = {W_BASE}): c {a['c']:.4f}, multiplier on g exp(-c) {np.exp(-a['c']):.4f}, incidence OR from year 3 {asp_inc(a['c'], W_BASE):.4f} (0.76) ; theta {a['theta']:.4f} ; death OR over 8 y {asp_or_all(a, a['theta']):.4f} (0.85, interval 0.76-0.96)")
    ins = [inside(float(v), (SHARE_PUB[k][1], SHARE_PUB[k][2])) for v, k in zip(sh, (1, 5, 10, 15))]
    out(f"    inside the published interval: share 1 y {ins[0]}, 5 y {ins[1]}, 10 y {ins[2]}, 15 y {ins[3]} ; aspirin incidence OR True (matched) ; aspirin death OR True (matched)")
    out(f"    theta in (0, 1]: {0 < a['theta'] <= 1.0}")
    cal_ok = all(ins) and 0 < a["theta"] <= 1.0
    out()
    out("RIVALS (same calibration targets)")
    sh0 = share_eps(0.0, CAL_STOP, KS_FIT)
    L0 = smoking_loss(0.0)
    out(f"  rival 1 pure freeze (epsilon = 0, no smoking number): shares at 1, 5, 10, 15 y {[round(float(v), 1) for v in sh0]} ; loss {L0:.3f} ; inside intervals {[inside(float(v), (SHARE_PUB[k][1], SHARE_PUB[k][2])) for v, k in zip(sh0, (1, 5, 10, 15))]}")
    out(f"    aspirin identical (same module): c {a['c']:.4f}, theta {a['theta']:.4f}")
    out(f"    loss gain of epsilon over the pure freeze: {L0 - L:.3f} against the bar 3.84 -> the pure freeze {'does NOT match' if L0 - L > 3.84 else 'MATCHES'} the calibration as well as epsilon")
    sh1 = share_eps(1.0, CAL_STOP, KS_FIT)
    out(f"  reference epsilon = 1 (relative excess constant): shares {[round(float(v), 1) for v in sh1]} ; loss {smoking_loss(1.0):.3f}")
    out("  rival 2 logage (same count, different age scaling): not built here (a different mechanism in this round); its own log is the place for that comparison")
    out()
    out("IDENTIFIABILITY (profile of the loss; flat = the set within +3.84 of the minimum covers at least half of the allowed range of that number)")
    grid = np.arange(0.0, 1.0 + 1e-9, 0.05)
    out("  profile in epsilon: " + " ; ".join(f"{e:.2f}: {smoking_loss(e):.2f}" for e in grid))
    fine = np.arange(0.0, 1.0 + 1e-9, 0.001)
    lf = np.array([smoking_loss(e) for e in fine])
    within = fine[lf <= L + 3.84]
    span_eps = float(within.max() - within.min())
    flat_eps = span_eps >= 0.5
    out(f"    minimum {L:.3f}; set within +3.84 spans {within.min():.3f} to {within.max():.3f} = {span_eps:.2f} of the allowed range [0, 1] of epsilon -> {'flat' if flat_eps else 'not flat'}")
    th_grid = np.arange(0.0, 1.0 + 1e-9, 0.001)
    la = np.array([((asp_or_all(a, t) - 0.85) / SD_A) ** 2 for t in th_grid])
    wi = th_grid[la <= 3.84]
    span_th = float(wi.max() - wi.min())
    flat_th = span_th >= 0.5
    out(f"  profile in theta (aspirin death-OR term alone; the smoking shares do not depend on theta): set within +3.84 spans theta {wi.min():.3f} to {wi.max():.3f} = {span_th:.2f} of the allowed range (0, 1] -> {'flat' if flat_th else 'not flat'}")
    out(f"    theta is fixed by the one target 0.85 (OR {asp_or_all(a, wi.min()):.3f} to {asp_or_all(a, wi.max()):.3f} at the edges of that set)")
    out("  aspirin window sensitivity (calibration only): " + " ; ".join(f"W {W}: c {asp[W]['c']:.4f}, theta {asp[W]['theta']:.4f}" for W in (6, 8, 10)))
    out()
    out("=" * 100)
    out(f"FROZEN FIT (written before any held-out quantity is computed): epsilon = {eps:.4f}, theta = {a['theta']:.4f} (W = 8), c = {a['c']:.4f}")
    out(f"FROZEN CALIBRATION VALUES: share 1 y {sh[0]:.1f}, 5 y {sh[1]:.1f}, 10 y {sh[2]:.1f}, 15 y {sh[3]:.1f} ; incidence OR 0.7600 ; death OR over 8 y {asp_or_all(a, a['theta']):.4f}")
    out("=" * 100)
    out()
    out("HELD-OUT QUANTITIES (computed once, with the frozen fit)")
    hl_u50, hl_o70 = halflife(eps, HL_STOP["u50"]), halflife(eps, HL_STOP["o70"])
    y5 = asp_or_y5(a, a["theta"])
    out(f"  half-life of the excess, stop age 40 (under 50 group; proxy stop age): {fmt(hl_u50, 2)} y  (published 6.98; declared band 4.886-9.074) -> {'inside' if inside(hl_u50, HL_BAND['u50']) else 'OUTSIDE'}")
    out(f"  half-life of the excess, stop age 70 (70 and over; proxy stop age): {fmt(hl_o70, 2)} y  (published 12.99; declared band 9.093-16.887; inf = not reached within {KMAX:.0f} y) -> {'inside' if inside(hl_o70, HL_BAND['o70']) else 'OUTSIDE'}")
    ratio = hl_o70 / hl_u50 if np.isfinite(hl_o70) else float("inf")
    out(f"  ratio of half-lives, stop 70 over stop 40: {fmt(ratio, 2)} (published 12.99 / 6.98 = {12.99 / 6.98:.2f})")
    out(f"  aspirin death OR from year 5 (W = 8): {y5:.4f}  (published 0.63; interval 0.49-0.82) -> {'inside' if inside(y5, ASP_PUB['death5'][1:]) else 'OUTSIDE'}")
    out("    arithmetic note: year-5 OR = theta x n2/d2 with n2/d2 = %.4f (the gt3 growth-only value, theta = 1); the first 5 years of deaths are untouched by a fixed lag" % (a["n2"] / a["d2"]))
    out()
    out("SENSITIVITY (descriptive; not used to choose anything)")
    out("  aspirin window: " + " ; ".join(f"W {W}: theta {asp[W]['theta']:.4f}, death OR from year 5 {asp_or_y5(asp[W], asp[W]['theta']):.4f}" for W in (6, 8, 10)))
    out("  proxy stop ages (half-life, y), frozen epsilon: " + " ; ".join(f"{int(A)}: {fmt(halflife(eps, A), 2)}" for A in (35.0, 40.0, 45.0, 50.0, 60.0, 70.0, 75.0, 80.0)))
    out("  half-life by epsilon (scan, stop 40 / stop 70): " + " ; ".join(f"{e:.2f}: {fmt(halflife(e, 40.0), 2)} / {fmt(halflife(e, 70.0), 2)}" for e in (0.0, 0.1, 0.17, 0.2, 0.3, 0.5, 1.0)))
    out("  window in epsilon, calibration aside: the stop-40 half-life passes its lower edge (4.886) from epsilon "
        + first_eps(lambda e: halflife(e, 40.0) > HL_BAND["u50"][0]) + " ; the stop-70 half-life passes its upper edge (16.887) from epsilon "
        + first_eps(lambda e: halflife(e, 70.0) > HL_BAND["o70"][1]) + " (grid 0.001; an epsilon satisfying both needs the first number to be below the second; calibration needs epsilon in %.3f to %.3f)" % (within.min(), within.max()))
    out()
    out("MECHANICAL VERDICT (pass rule of section 9, applied as written)")
    ho_in = [inside(hl_u50, HL_BAND["u50"]), inside(hl_o70, HL_BAND["o70"]), inside(y5, ASP_PUB["death5"][1:])]
    matched = (L0 - L) <= 3.84
    out(f"  calibration targets all inside: {cal_ok} ; held-out inside: u50 {ho_in[0]}, o70 {ho_in[1]}, aspirin year 5 {ho_in[2]} ; extra numbers 2 ; epsilon flat: {flat_eps} ; pure-freeze rival matches calibration: {matched}")
    if not cal_ok:
        v = "UNREACHABLE (calibration not reached)"
    elif not all(ho_in):
        v = "REFUTED AS A DESCRIPTION (calibrates, fails a held-out target)"
    elif flat_eps or matched:
        v = "UNIDENTIFIABLE or equal to its rival"
    else:
        v = "SURVIVES (candidate, not a conclusion)"
    out(f"  verdict: {v}")
    out("  limits: the half-life bands are the workflow's +-30 % tolerance (a point value is published, not an interval); proxy stop ages 40 and 70; the aspirin held-out number follows by arithmetic from theta;")
    out("  the same trials supply the aspirin calibration and held-out targets; an excess-hazard law, not a clone model; no clinical claim.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
