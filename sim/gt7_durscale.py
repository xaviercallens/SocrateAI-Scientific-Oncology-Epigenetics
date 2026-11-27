#!/usr/bin/env python3
"""G-T7, mechanism "durscale": the excess left after smoking stops relaxes on the scale of the YEARS SMOKED, not of attained age.

    python3 -P sim/gt7_durscale.py --selftest > results/gt7_durscale_selftest.txt
    python3 -P sim/gt7_durscale.py > results/gt7_durscale_log.txt

Deterministic closed-form model calculation; no data and no outcome are read. Hypothesis generation only; no clinical claim; not advice.

Model: C2 of E17 (sim/cell_level_model.py) with the E21 numbers (e47_threshold_preflight.truth(0.088): g 0.088, smoking multiplier 1.245 on g, latency 5 y,
not refitted), smoking from age 20 as in gt2_prediction.py. Two extra numbers.

SMOKING (1 number, beta in [0.5, 15]).  For a former smoker who stopped at age A and is observed at T = A + t:
    h_f(T) = h_n(T) + w (h_c(T) - h_n(T)),   w = (D / (D + t))^beta,   D = A - 20 (years smoked),
with h_n the never-smoker hazard and h_c the hazard of a continuing smoker, both exactly C2 (C.hazard). The half-life of the excess is D (2^(1/beta) - 1),
proportional to the years smoked. Reading: a long exposure builds a larger, slower-turning altered field (field cancerisation); the excess relaxes on the
scale of how long the exposure lasted. This replaces the fixed-lag former-smoker hazard of C2 (which is not a member of this family: beta -> 0 gives h_c,
beta -> infinity gives h_n). Never smokers and continuing smokers are C2 unchanged.

ASPIRIN (1 number, theta in (0, 1], module "aspcf" as stated here; sim/gt7_logage.py did not exist when this file was written, so the definition is this file's
own reading: aspirin as case-fatality factor). Aspirin multiplies g by exp(-c) from randomisation (gt3_aspirin_prediction: ages 50-70, both sexes, window 8 y,
incidence = the model malignancy rate at lag 0, death = same rate with the fixed lag 5 y) AND multiplies the lethality of the malignancies by theta, constant in
time from randomisation: death ratio = theta * (growth-only death ratio of gt3). theta = 1 reproduces gt3. c is solved on the incidence OR 0.76 (year 3 to 8),
theta on the cancer-death OR 0.85 (whole 8 years); the leg is decoupled from the smoking leg (the duration of exposure D does not enter).

RIVALS (same fit, calibration only): "logage-like" (w = (A/(A+t))^beta, scale = stop age; this file's reading of the age-scale rival, 1 smoking number) and
"constrelax" (w = 2^(-t/H), flat half-life H, 1 smoking number). Both share the aspirin leg. Loss = sum of squared standardised deviations
(sd = published interval width / 3.92), smoking at stop age 50 only; 4 shares + aspirin death OR = 5 terms, 2 free numbers; bar 3.84 on loss differences.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C          # noqa: E402
import e47_threshold_preflight as P   # noqa: E402
import gt3_aspirin_prediction as G3   # noqa: E402

START = 20.0
LAG = C.LAG
TH = P.truth(0.088)
KS = (1.0, 5.0, 10.0, 15.0)
STOP_CAL = 50.0
BMIN, BMAX = 0.5, 15.0
BAR = 3.84
W_ASP, T_FROM = 8, 3.0

# published targets: (point, low, high)
PUB_SHARE = {1.0: (81.4, 64.1, 98.2), 5.0: (57.2, 45.7, 67.3), 10.0: (36.9, 28.3, 47.9), 15.0: (26.7, 20.2, 34.3)}
PUB_INC = (0.76, 0.66, 0.88)
PUB_DEATH = (0.85, 0.76, 0.96)
HOLD = {"u50": (6.98, 4.886, 9.074), "o70": (12.99, 9.093, 16.887), "y5": (0.63, 0.49, 0.82)}   # half-life intervals = declared +-30 %, not published
STOP_U50, STOP_O70 = 40.0, 70.0


# ----------------------------------------------------------------------------- C2 hazards
def _D(s0, s1, n):
    return {"s0": np.full(n, s0, float), "s1": np.full(n, s1, float), "male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n)}


def haz_never(T):
    T = np.atleast_1d(np.asarray(T, float))
    return C.hazard(TH, T, _D(0.0, 0.0, len(T)), LAG)


def haz_current(T):
    """Continuing smoker from age 20 up to T (as gt2_prediction.haz(th, age, 20, age))."""
    T = np.atleast_1d(np.asarray(T, float))
    D = {"s0": np.full(len(T), START), "s1": T.copy(), "male": np.zeros(len(T)), "dose": np.zeros(len(T)), "infl": np.zeros(len(T))}
    return C.hazard(TH, T, D, LAG)


def haz_former_c2(A, T):
    """C2's own former-smoker hazard (stopped at A, fixed lag) - the mechanism switched off."""
    T = np.atleast_1d(np.asarray(T, float))
    return C.hazard(TH, T, _D(START, A, len(T)), LAG)


# ----------------------------------------------------------------------------- relaxation weights
def w_dur(A, t, beta):
    D = A - START
    return (D / (D + np.asarray(t, float))) ** beta


def w_age(A, t, beta):            # rival "logage-like": scale = stop age
    return (A / (A + np.asarray(t, float))) ** beta


def w_const(A, t, H):             # rival "constrelax": flat half-life H
    return 2.0 ** (-np.asarray(t, float) / H)


def hazard_former(A, t, wfun, par):
    """h_f = h_n + w (h_c - h_n) at T = A + t."""
    t = np.atleast_1d(np.asarray(t, float))
    T = A + t
    hn, hc = haz_never(T), haz_current(T)
    return hn + wfun(A, t, par) * (hc - hn)


def share(A, t, wfun, par):
    """(RR former - 1) / (RR current - 1), from the hazards (same covariates, they cancel)."""
    t = np.atleast_1d(np.asarray(t, float))
    T = A + t
    hn, hc = haz_never(T), haz_current(T)
    hf = hn + wfun(A, t, par) * (hc - hn)
    return (hf / hn - 1.0) / (hc / hn - 1.0)


def halflife(A, wfun, par, tmax=400.0):
    """Time (years after stopping) at which the share of the excess falls to 50 %, by root finding on the hazard-based share."""
    f = lambda t: float(share(A, [t], wfun, par)[0]) - 0.5
    return brentq(f, 1e-6, tmax, xtol=1e-10)


# ----------------------------------------------------------------------------- aspirin leg (aspcf)
_C_CACHE = {}


def asp_c(W=W_ASP):
    """c solving incidence OR (year 3 to W, lag 0) = 0.76: multiplier on g exp(-c) (gt3)."""
    if W not in _C_CACHE:
        _C_CACHE[W] = G3.calibrate(PUB_INC[0], 0.0, W)
    return _C_CACHE[W]


def asp_inc(c, W=W_ASP):
    return G3.ratio(c, 0.0, T_FROM, W)


def asp_death(c, theta, t0, t1):
    return theta * G3.ratio(c, LAG, t0, t1)


def asp_theta(c, W=W_ASP):
    """theta solving death OR over the whole window = 0.85 (exact; may be above 1 = unreachable by a lethality reduction)."""
    return PUB_DEATH[0] / G3.ratio(c, LAG, 0.0, W)


# ----------------------------------------------------------------------------- loss
def sd(t):
    return (t[2] - t[1]) / 3.92


def loss_smoking(wfun, par, A=STOP_CAL):
    sh = 100 * share(A, KS, wfun, par)
    return float(sum(((s - PUB_SHARE[k][0]) / sd(PUB_SHARE[k])) ** 2 for s, k in zip(sh, KS)))


def loss_asp(c, theta, W=W_ASP):
    return ((asp_death(c, theta, 0.0, W) - PUB_DEATH[0]) / sd(PUB_DEATH)) ** 2


def fit_smoking(wfun, lo, hi, ngrid=300):
    """Grid then bounded refinement over the single smoking number."""
    xs = np.exp(np.linspace(np.log(lo), np.log(hi), ngrid))
    ls = np.array([loss_smoking(wfun, x) for x in xs])
    i = int(np.argmin(ls))
    a, b = xs[max(i - 1, 0)], xs[min(i + 1, ngrid - 1)]
    r = minimize_scalar(lambda x: loss_smoking(wfun, x), bounds=(a, b), method="bounded", options={"xatol": 1e-10})
    return float(r.x), float(r.fun)


# ----------------------------------------------------------------------------- selftest
def selftest():
    ok, names = [], []

    def chk(name, cond, detail=""):
        ok.append(bool(cond)); names.append(name)
        print(f"selftest ({len(ok)}) {name}: {'PASS' if cond else 'FAIL'} {detail}")

    Ts = np.array([55.0, 60.0, 65.0, 75.0])
    # (a) switched off = C2 to 1e-9: never smokers and continuing smokers are C.hazard itself; the off mode of the former hazard is C2's
    th0 = TH.copy(); th0[9] = 0.0
    e1 = np.max(np.abs(haz_never(Ts) / C.hazard(TH, Ts, _D(0.0, 0.0, 4), LAG) - 1))
    e2 = np.max(np.abs(haz_current(Ts) / C.hazard(TH, Ts, {"s0": np.full(4, 20.0), "s1": Ts, "male": np.zeros(4), "dose": np.zeros(4), "infl": np.zeros(4)}, LAG) - 1))
    e3 = np.max(np.abs(haz_former_c2(50.0, Ts) / C.hazard(TH, Ts, _D(20.0, 50.0, 4), LAG) - 1))
    chk("never / current / former(off) hazards equal C2", max(e1, e2, e3) < 1e-9, f"max rel diff {max(e1, e2, e3):.1e}")
    # smoking effect off (e2 = 0): current = never, share undefined but hazards equal
    hn0 = C.hazard(th0, Ts, _D(0.0, 0.0, 4), LAG); hc0 = C.hazard(th0, Ts, {"s0": np.full(4, 20.0), "s1": Ts, "male": np.zeros(4), "dose": np.zeros(4), "infl": np.zeros(4)}, LAG)
    chk("smoking multiplier 1 gives current = never", np.max(np.abs(hc0 / hn0 - 1)) < 1e-9, f"{np.max(np.abs(hc0 / hn0 - 1)):.1e}")
    # (b) limits
    t = np.array([1.0, 5.0, 10.0, 15.0])
    hlow = hazard_former(50.0, t, w_dur, 1e-9); hc = haz_current(50.0 + t)
    hhigh = hazard_former(50.0, t, w_dur, 1e7); hn = haz_never(50.0 + t)
    chk("beta -> 0 gives h_c", np.max(np.abs(hlow / hc - 1)) < 1e-6, f"{np.max(np.abs(hlow / hc - 1)):.1e}")
    chk("beta -> infinity gives h_n", np.max(np.abs(hhigh / hn - 1)) < 1e-6, f"{np.max(np.abs(hhigh / hn - 1)):.1e}")
    # (c) D = A - 20
    chk("D = A - 20 (stop 50: 30, 40: 20, 70: 50); w at t = D equals 2^-beta", abs(float(w_dur(50.0, 30.0, 2.0)) - 0.25) < 1e-15 and abs(float(w_dur(40.0, 20.0, 3.0)) - 0.125) < 1e-15
        and abs(float(w_dur(70.0, 50.0, 1.0)) - 0.5) < 1e-15 and abs(float(w_dur(50.0, 0.0, 7.0)) - 1.0) < 1e-15)
    # planted fault: a code that used D = A instead of A - 20 would give a different w; the test above would fail on it
    faulty = lambda A, t, b: (A / (A + np.asarray(t, float))) ** b      # D = A instead of A - 20
    chk("planted fault (D = A) fails the D test", not (abs(float(faulty(50.0, 30.0, 2.0)) - 0.25) < 1e-15 and abs(float(faulty(40.0, 20.0, 3.0)) - 0.125) < 1e-15))
    # (d) the hazard-based share equals w, and the root-found half-life equals the closed form, for both stop ages
    sh_err = max(abs(float(share(A, [k], w_dur, 3.2)[0]) - float(w_dur(A, k, 3.2))) for A in (40.0, 50.0, 70.0) for k in (1.0, 7.0, 20.0))
    chk("share from hazards equals w", sh_err < 1e-7, f"max abs diff {sh_err:.1e}")
    hl_err = max(abs(halflife(A, w_dur, b) - (A - START) * (2 ** (1 / b) - 1)) for A in (40.0, 70.0) for b in (1.5, 3.2, 9.0))
    chk("half-life (root finder) equals D (2^(1/beta) - 1)", hl_err < 1e-6, f"max abs diff {hl_err:.1e}")
    chk("halflife() recovers a planted flat half-life (rival form)", abs(halflife(50.0, w_const, 7.3) - 7.3) < 1e-6)
    chk("halflife() on a planted age-scale law", abs(halflife(70.0, w_age, 2.0) - 70.0 * (2 ** 0.5 - 1)) < 1e-6)
    # (e) share monotone in t, in [0, 1], 1 at t = 0
    tt = np.linspace(0, 40, 41)
    s = share(50.0, tt, w_dur, 3.2)
    chk("share monotone decreasing, in [0, 1], 100 % at t = 0", abs(s[0] - 1) < 1e-9 and np.all(np.diff(s) <= 1e-12) and s.min() >= 0)
    # (f) aspirin leg: theta = 1 reproduces gt3
    c = asp_c()
    chk("theta = 1 reproduces gt3 (death ratio, base window)", abs(asp_death(c, 1.0, 5.0, 8.0) - G3.ratio(c, 5.0, 5.0, 8.0)) < 1e-12 and abs(asp_death(c, 1.0, 0.0, 8.0) - G3.ratio(c, 5.0, 0.0, 8.0)) < 1e-12)
    chk("gt3 base value: growth-only death OR from year 5 = 0.925 (rounded)", abs(round(G3.ratio(c, 5.0, 5.0, 8.0), 3) - 0.925) < 1.5e-3, f"{G3.ratio(c, 5.0, 5.0, 8.0):.4f}")
    chk("incidence OR 0.76 reproduced by c", abs(asp_inc(c) - 0.76) < 1e-6, f"{asp_inc(c):.8f}")
    th_ = asp_theta(c)
    chk("theta reproduces the death OR 0.85 over 8 years exactly", abs(asp_death(c, th_, 0.0, 8.0) - 0.85) < 1e-12 and th_ <= 1.0, f"theta {th_:.4f}")
    # (g) fit recovers a planted beta from synthetic shares, and the fit is reproducible
    global PUB_SHARE
    saved = dict(PUB_SHARE)
    try:
        for k in KS:
            pt = 100 * float(w_dur(50.0, k, 4.0))
            PUB_SHARE[k] = (pt, pt - 8.0, pt + 8.0)
        b_rec, l_rec = fit_smoking(w_dur, BMIN, BMAX)
    finally:
        PUB_SHARE.clear(); PUB_SHARE.update(saved)
    chk("fit recovers planted beta = 4 from synthetic shares", abs(b_rec - 4.0) < 1e-4 and l_rec < 1e-8, f"beta {b_rec:.6f} loss {l_rec:.1e}")
    b1, l1 = fit_smoking(w_dur, BMIN, BMAX); b2, l2 = fit_smoking(w_dur, BMIN, BMAX)
    chk("calibration fit reproducible (two runs identical)", b1 == b2 and l1 == l2, f"beta {b1:.9f} loss {l1:.9f}")
    # (h) the loss scale: a planted deviation of exactly one sd on one share gives loss 1
    saved = dict(PUB_SHARE)
    try:
        for k in KS:
            pt = 100 * float(w_dur(50.0, k, 4.0))
            PUB_SHARE[k] = (pt, pt - 8.0, pt + 8.0)
        PUB_SHARE[10.0] = (100 * float(w_dur(50.0, 10.0, 4.0)) + sd(PUB_SHARE[10.0]), PUB_SHARE[10.0][1], PUB_SHARE[10.0][2])
        l_sd = loss_smoking(w_dur, 4.0)
    finally:
        PUB_SHARE.clear(); PUB_SHARE.update(saved)
    chk("loss scale: a target one sd away from the model on one share gives loss 1.0", abs(l_sd - 1.0) < 1e-9, f"{l_sd:.9f}")
    print("SELFTEST", "PASS" if all(ok) else f"FAIL {[n for n, o in zip(names, ok) if not o]}")
    return all(ok)


# ----------------------------------------------------------------------------- main
def inside(x, t):
    return t[1] <= x <= t[2]


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    out = print
    out("G-T7 mechanism durscale: the excess left after stopping relaxes on the scale of the years smoked, w = (D / (D + t))^beta, D = stop age - 20")
    out("  deterministic closed-form model calculation; no data and no outcome read; hypothesis generation only, no clinical claim")
    out(f"  C2 numbers (e47_threshold_preflight.truth(0.088), not refitted): g 0.088, smoking multiplier on g {np.exp(TH[9]):.3f}, latency {LAG:.0f} y (fixed lag); smoking from age {START:.0f}; aspirin window {W_ASP} y, ages 50-70, both sexes")
    out("  smoking: h_f(T) = h_n(T) + w (h_c(T) - h_n(T)); half-life D (2^(1/beta) - 1); this replaces C2's fixed-lag former-smoker hazard (not a member of the family: beta -> 0 gives h_c, beta -> infinity h_n)")
    out("  aspirin (module aspcf, this file's reading, sim/gt7_logage.py not available): multiplier exp(-c) on g from randomisation plus a case-fatality factor theta on death (constant in time); theta = 1 is gt3; decoupled from the smoking leg")
    out("  CALIBRATION targets (PMID 32603182, 22440946): share of the excess remaining at 1, 5, 10, 15 y (stop 50): " + "; ".join(f"{int(k)}: {PUB_SHARE[k][0]} ({PUB_SHARE[k][1]}-{PUB_SHARE[k][2]})" for k in KS))
    out(f"                       aspirin incidence OR {PUB_INC[0]} from year 3 ({PUB_INC[1]}-{PUB_INC[2]}); cancer-death OR overall {PUB_DEATH[0]} ({PUB_DEATH[1]}-{PUB_DEATH[2]})")
    out("  loss = sum of squared standardised deviations (sd = published interval width / 3.92), smoking stop 50 only; 4 shares + aspirin death OR = 5 terms, 2 free numbers (beta, theta); bar 3.84")
    out("  HELD-OUT (not computed before the freeze line): half-life by stop age 40 and 70; aspirin death OR from year 5")

    # references
    sref = 100 * share(STOP_CAL, KS, lambda A, t, p: np.asarray(haz_former_c2(A, A + np.asarray(t)) - haz_never(A + np.asarray(t))) / (haz_current(A + np.asarray(t)) - haz_never(A + np.asarray(t))), None)
    out(f"\nREFERENCE C2 (fixed lag, no mechanism), share remaining at 1, 5, 10, 15 y (stop 50): " + ", ".join(f"{x:.1f}" for x in sref))
    c = asp_c()
    r_all, r5 = G3.ratio(c, LAG, 0.0, W_ASP), G3.ratio(c, LAG, 5.0, W_ASP)
    out(f"REFERENCE gt3 (theta = 1): c {c:.4f} (multiplier on g {np.exp(-c):.4f}); death OR overall {r_all:.4f}; from year 5 {r5:.4f}")

    # ---- fit on calibration only
    out("\nFIT ON THE CALIBRATION TARGETS ONLY (beta: 300-point log grid over [0.5, 15] then bounded refinement; theta solved exactly on the death OR 0.85)")
    beta, ls = fit_smoking(w_dur, BMIN, BMAX)
    theta = asp_theta(c)
    la = loss_asp(c, theta)
    reachable_asp = theta <= 1.0 and np.isfinite(theta) and not np.isnan(c)
    sh = 100 * share(STOP_CAL, KS, w_dur, beta)
    inc, dall = asp_inc(c), asp_death(c, theta, 0.0, W_ASP)
    cal_in = [inside(s, PUB_SHARE[k]) for s, k in zip(sh, KS)] + [inside(inc, PUB_INC), inside(dall, PUB_DEATH)]
    at_bound = beta <= BMIN * 1.0005 or beta >= BMAX * 0.9995
    out(f"FROZEN FIT: beta = {beta:.4f} ; theta = {theta:.4f} ; aspirin multiplier on g exp(-c) = {np.exp(-c):.4f} (c {c:.4f}) ; loss {ls + la:.3f} (smoking {ls:.3f}, aspirin death {la:.3f})")
    out(f"  share remaining at stop 50, k = 1, 5, 10, 15: " + ", ".join(f"{x:.1f}" for x in sh))
    out(f"  aspirin: incidence OR (year 3 to {W_ASP}) {inc:.3f}; death OR overall (0 to {W_ASP}) {dall:.4f}")
    out(f"  inside the published interval: shares 1, 5, 10, 15: {cal_in[:4]}; incidence OR: {cal_in[4]}; death OR overall: {cal_in[5]}")
    out(f"  beta at a box edge: {at_bound}; theta <= 1 (lethality reduction): {theta <= 1.0}")
    reachable = bool(all(cal_in) and reachable_asp and not at_bound)
    out(f"  CALIBRATION REACHABLE: {reachable}")
    out("  the fit above is now frozen; no held-out quantity has been computed before this line")

    # ---- rivals (calibration only, written before the held-out block)
    out("\nRIVALS (calibration fit only; the aspirin leg is shared, so its term is the same for all three)")
    b_age, l_age = fit_smoking(w_age, BMIN, BMAX)
    H_c, l_const = fit_smoking(w_const, 0.5, 60.0)
    sh_age, sh_const = 100 * share(STOP_CAL, KS, w_age, b_age), 100 * share(STOP_CAL, KS, w_const, H_c)
    out(f"  logage-like (w = (A/(A+t))^beta, scale = stop age): beta {b_age:.4f}; smoking loss {l_age:.3f}; shares " + ", ".join(f"{x:.1f}" for x in sh_age) + f"; loss - durscale {l_age - ls:+.3f} (bar {BAR})")
    out(f"  constrelax (w = 2^(-t/H), flat half-life): H {H_c:.3f} y; smoking loss {l_const:.3f}; shares " + ", ".join(f"{x:.1f}" for x in sh_const) + f"; loss - durscale {l_const - ls:+.3f} (bar {BAR})")
    eq_age, eq_const = abs(l_age - ls) < BAR, abs(l_const - ls) < BAR
    out(f"  a rival fits calibration as well as durscale (difference below {BAR}): logage-like {eq_age}; constrelax {eq_const}")
    rival_equal = bool(eq_age or eq_const)
    out("  note: at stop age 50 (D = 30, A = 50) the duration scale and the age scale differ only by D + t against A + t, i.e. a 20-year offset; calibration at one stop age cannot separate them")

    # ---- identifiability (calibration only)
    out("\nIDENTIFIABILITY: profile of the calibration loss in each extra number (the other re-optimised; calibration targets only)")
    grid = np.exp(np.linspace(np.log(BMIN), np.log(BMAX), 20))
    pb = [(b, loss_smoking(w_dur, b) + la - (ls + la)) for b in grid]
    out("  profile in beta (theta re-optimised = exact solve, aspirin term 0): beta, loss - min")
    for b, d in pb:
        out(f"     beta {b:8.4f}  loss - min {d:12.3f}")
    within = [b for b, d in pb if d < BAR]
    flat_b = len(within) > len(pb) / 2
    # edges of the region within the bar, by refining on a fine grid
    fine = np.exp(np.linspace(np.log(BMIN), np.log(BMAX), 3000))
    ok_f = np.array([loss_smoking(w_dur, b) - ls < BAR for b in fine])
    lo_b, hi_b = fine[ok_f].min(), fine[ok_f].max()
    out(f"  beta within the bar (loss - min < {BAR}): [{lo_b:.3f}, {hi_b:.3f}] of the box [{BMIN}, {BMAX}]; {len(within)} of {len(pb)} profile points; flat: {flat_b}")
    thetas = np.linspace(0.5, 1.0, 11)
    out("  profile in theta (beta re-optimised; the smoking term does not depend on theta): theta, loss - min")
    pt = [(t_, loss_asp(c, t_) - la) for t_ in thetas]
    for t_, d in pt:
        out(f"     theta {t_:.3f}  loss - min {d:9.3f}")
    ok_t = np.array([loss_asp(c, t_) - la < BAR for t_ in np.linspace(0.3, 1.2, 9001)])
    tt_ = np.linspace(0.3, 1.2, 9001)
    out(f"  theta within the bar: [{tt_[ok_t].min():.4f}, {tt_[ok_t].max():.4f}] (one target for one number: identified by the death OR overall alone, equivalent to the OR interval itself)")
    flat_t = bool(ok_t.mean() > 0.5)
    profile_flat = bool(flat_b or flat_t)
    out(f"  PROFILE FLAT (either number): {profile_flat}")

    # ---- held-out
    out("\nHELD-OUT QUANTITIES, computed once from the frozen fit")
    hl40, hl70 = halflife(STOP_U50, w_dur, beta), halflife(STOP_O70, w_dur, beta)
    y5 = asp_death(c, theta, 5.0, W_ASP)
    out(f"  half-life of the excess, stop age {STOP_U50:.0f} (D = {STOP_U50 - START:.0f}; the under-50 group): {hl40:.3f} years (published under 50: {HOLD['u50'][0]}; declared tolerance {HOLD['u50'][1]}-{HOLD['u50'][2]}, not a published interval)")
    out(f"  half-life of the excess, stop age {STOP_O70:.0f} (D = {STOP_O70 - START:.0f}; the 70-and-over group): {hl70:.3f} years (published 70 and over: {HOLD['o70'][0]}; declared tolerance {HOLD['o70'][1]}-{HOLD['o70'][2]}, not a published interval)")
    out(f"  aspirin death OR from year 5 (5 to {W_ASP} years): {y5:.4f} (published {HOLD['y5'][0]}, {HOLD['y5'][1]}-{HOLD['y5'][2]})")
    h_in = [inside(hl40, HOLD["u50"]), inside(hl70, HOLD["o70"]), inside(y5, HOLD["y5"])]
    out(f"  inside: half-life u50 {h_in[0]}; half-life o70 {h_in[1]}; aspirin death OR from year 5 {h_in[2]}")
    out(f"  ratio of half-lives, stop 70 over stop 40: {hl70 / hl40:.3f} (published {HOLD['o70'][0] / HOLD['u50'][0]:.3f}; the duration scale fixes it at 50/20 = 2.5)")
    out(f"  distance of the stop-40 half-life to the lower edge: {hl40 - HOLD['u50'][1]:+.3f} y")
    out(f"  ordering check (shorter half-life for the earlier stop): {hl40 < hl70}")

    # sensitivity: beta range reproducing the shares inside their intervals, and the half-lives along it
    out("\nSENSITIVITY (calibration intervals only, nothing re-fitted): range of beta with all four shares inside their published intervals, and the half-lives along it")
    bs = np.exp(np.linspace(np.log(BMIN), np.log(BMAX), 6000))
    okb = np.array([all(inside(100 * float(share(STOP_CAL, [k], w_dur, b)[0]), PUB_SHARE[k]) for k in KS) for b in bs])
    if okb.any():
        blo, bhi = bs[okb].min(), bs[okb].max()
        out(f"  beta with all four shares inside: [{blo:.3f}, {bhi:.3f}]; half-life at stop 40: {20 * (2 ** (1 / bhi) - 1):.2f} to {20 * (2 ** (1 / blo) - 1):.2f} y; at stop 70: {50 * (2 ** (1 / bhi) - 1):.2f} to {50 * (2 ** (1 / blo) - 1):.2f} y")
        out(f"  stop-40 half-life reaches the lower edge {HOLD['u50'][1]} only for beta <= {np.log(2) / np.log(1 + HOLD['u50'][1] / 20):.3f} (beta inside the calibration range up to {bhi:.3f})")
    else:
        out("  no beta puts all four shares inside")
    for W in (6, 10):
        cW = asp_c(W)
        thW = asp_theta(cW, W)
        out(f"  aspirin window {W} y (recalibrated, c {cW:.4f}, theta {thW:.4f}): death OR from year 5 = {asp_death(cW, thW, 5.0, W):.4f} (published {HOLD['y5'][0]}, {HOLD['y5'][1]}-{HOLD['y5'][2]})")

    # rivals, held-out comparison (after the freeze; reported only as the difference to durscale)
    out("\nRIVAL HELD-OUT VALUES (comparison only; the rivals were fitted on calibration targets before this point)")
    for nm, wf, par in (("logage-like", w_age, b_age), ("constrelax", w_const, H_c)):
        a, b_ = halflife(STOP_U50, wf, par), halflife(STOP_O70, wf, par)
        out(f"  {nm}: half-life stop 40 {a:.3f} y (inside {inside(a, HOLD['u50'])}); stop 70 {b_:.3f} y (inside {inside(b_, HOLD['o70'])}); ratio {b_ / a:.3f}")

    # ---- verdict
    out("\nMECHANICAL VERDICT (pass rule of TREATMENT-GOAL.md section 9)")
    n_extra = 2
    out(f"  every calibration target inside: {all(cal_in)}; every held-out target inside (half-life tolerance as declared): {all(h_in)} ({sum(h_in)} of 3); extra numbers {n_extra} (<= 2: {n_extra <= 2}); "
        f"identifiable (profile not flat): {not profile_flat}; matched equally by a rival: {rival_equal}")
    if not reachable:
        verdict = "UNREACHABLE (calibration not reached)"
    elif not all(h_in):
        verdict = "REFUTED AS A DESCRIPTION (calibrates, fails a held-out target)"
    elif profile_flat:
        verdict = "UNIDENTIFIABLE"
    elif rival_equal:
        verdict = "NOT IDENTIFIED BETWEEN SCALES / RIVAL (survives held-out but a rival fits as well)"
    else:
        verdict = "SURVIVES (candidate only, not a validated mechanism)"
    out(f"  VERDICT: {verdict}")
    out("  caveats: age and duration are collinear with a fixed start at 20, so a pass would not say which scale is right; the half-life tolerance is the workflow's, not published; the aspirin calibration and "
        "held-out targets come from the same trials; the aspirin leg is a constant lethality factor with no time pattern; the mechanism was designed after rounds 1 and 2 showed the half-life ordering failures")

    out("\nSUMMARY (numbers as above)")
    out(f"  beta {beta:.4f}; theta {theta:.4f}; shares {', '.join(f'{x:.1f}' for x in sh)}; incidence OR {inc:.3f}; death OR overall {dall:.4f}; half-life u50 {hl40:.3f}; o70 {hl70:.3f}; aspirin death OR from year 5 {y5:.4f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
