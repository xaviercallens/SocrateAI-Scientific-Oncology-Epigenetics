#!/usr/bin/env python3
"""E33 — smoking-threshold: does the amount smoked act through a threshold at 15 cigarettes a day rather than through a graded effect?

Pre-registration: protocol/PREREG-E33-smoking-threshold.md

The model, the data path and the likelihood are those of E16 (sim/mechanistic_model_v4.py), with one more number:

    rate(a) = c_sex * (a + theta * D * (c/20)^gamma * exp(-delta * [c < 15]))^(k-1) * (1 + Cd/Cd0)^m * exp(p*I) * g(tau)

    v3      gamma = 0, delta = 0        (the reference of E15)
    graded  gamma free                  (v4, kept by E16)
    step    delta free                  (below 15 cigarettes a day the added time is multiplied by exp(-delta))
    both    gamma and delta free

Fitted on the waves 1999-2004. The files of 2005-2014 are opened (covariates, follow-up windows, count of deaths), but their deaths
are set against a model only if a new model is retained and its power gate passes.
Unweighted. Death from cancer, all types. Compatibility is not proof. Not a tool for a person.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/smoking_threshold.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/smoking_threshold.py POOL        (one run)
"""
from __future__ import annotations

import os
import sys
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):       # one core only
    os.environ[_v] = "1"

import numpy as np  # noqa: E402
from scipy.optimize import minimize  # noqa: E402
from scipy.special import expit  # noqa: E402
from scipy.stats import binom  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT = []
LOG = "smoking_threshold_log.txt"
SEED, N_BOOT, N_WORLDS, N_READ, N_PERM = 33, 500, 200, 100, 100
THRESHOLD = 15.0                              # registered, from the remark; not fitted
SENSITIVITY = (10.0, 20.0)                    # read-outs without verdict
GRAD_TOL = 1e-3                               # largest slope of the log-likelihood accepted at a fitted point
BAR = 3.84                                    # likelihood ratio, one added number, 5 %
GATE_DELTA = 5.0                              # registered planted step: a complete threshold (below 15 a day, added time x 0.007; the edge of the search)
READ_DELTAS = (0.431, 0.862)                  # read-outs: 0.311 * ln 4, the contrast "40 against 10" of E16 (x 1.54), and twice that (x 2.37)
TOTAL = GATE_DELTA
GATE_POWER, NULL_RATE = 0.80, 0.05
NAMES = ["cf", "cm", "k", "m", "p", "theta", "lb", "ls", "gamma", "delta"]
START = np.array([-10.0, -10.0, 5.5, 0.5, 0.3, 0.2, 0.0, np.log(3.0), 0.0, 0.0])
LO = np.array([-40.0, -40.0, 1.2, -10.0, -10.0, 0.0, -12.0, np.log(0.2), -5.0, -5.0])
HI = np.array([10.0, 10.0, 15.0, 10.0, 10.0, 20.0, 12.0, np.log(30.0), 5.0, 5.0])
V3 = list(range(8))
FREE = {"v3": V3, "graded": V3 + [8], "step": V3 + [9], "both": V3 + [8, 9]}
NQ, NQ_WORLD = 8, 4                           # Gauss nodes per piece of the integral: 8 as in E16 ; 4 in the simulated worlds (checked in the self-test)
GAUSS = {n: np.polynomial.legendre.leggauss(n) for n in (NQ, NQ_WORLD)}
# what the corrected run of E16 printed (results/zero_fix/mechanistic_model_v4_log.txt)
E16 = {"n_dev": 11490, "d_dev": 569, "n_lock": 19785, "d_lock": 466, "median": 15.0, "k3": 5.69, "theta3": 0.239, "lr": 5.36, "gamma": 0.311, "oe4": 0.951}
TOL = {"k3": 0.01, "theta3": 0.002, "lr": 0.02, "gamma": 0.003, "oe4": 0.002}
THR, GRA, BOTH, NEI = "THRESHOLD", "GRADED", "BOTH", "NEITHER"
T1 = "T1 (the amount smoked acts through a threshold at 15 cigarettes a day rather than through a graded effect)"
T2 = "T2 (the model retained predicts the 2005-2014 waves better than the graded model v4)"


def say(s=""):
    OUT.append(s)
    print(s, flush=True)


def tag(ok):
    return "PASS" if ok else "FAIL"


def null_limit(n):
    """Largest count compatible with a true rate of 5 %: the 99th percentile of a binomial count."""
    return int(binom.ppf(0.99, n, NULL_RATE))


# ------------------------------------------------------------------ the model (E16 with one more number)

def prep(D, thr=THRESHOLD):
    """Adds the terms of the amount smoked and the quadrature nodes. D: male, dose, infl, dur, cpd, x0, x1, e (ages in decades)."""
    P = dict(D)
    smoker = D["dur"] > 0
    P["lc"] = np.where(smoker, np.log(np.where(smoker, D["cpd"], 20.0) / 20.0), 0.0)
    P["below"] = (smoker & (D["cpd"] < thr)).astype(float)
    P["X"], P["W"] = quad(D["x0"], D["x0"], D["x1"])
    return P


def quad(x0, xa, xb, nq=NQ):
    """Nodes and weights of the integral from xa to xb, cut five years after the examination as in E16."""
    xm = np.clip(x0 + 0.5, xa, xb)
    X, W = [], []
    for lo, hi in ((xa, xm), (xm, xb)):
        half, mid = (hi - lo) / 2, (hi + lo) / 2
        for g, w in zip(*GAUSS[nq]):
            X.append(mid + half * g)
            W.append(w * half)
    return np.array(X), np.array(W)


def shift_of(th, P):
    return th[5] * P["dur"] * np.exp(th[8] * P["lc"] - th[9] * P["below"])


def eta_of(th, P):
    return np.where(P["male"] == 1, th[1], th[0]) + th[3] * P["dose"] + th[4] * P["infl"]


def rate(th, P, x):
    eff = np.maximum(x + shift_of(th, P), 1e-3)
    g = 1 - expit(th[6]) * np.exp(-10 * (x - P["x0"]) / np.exp(th[7]))
    return np.exp(eta_of(th, P)) * eff ** (th[2] - 1) * g


def cumhaz(th, P, xa, xb):
    X, W = quad(P["x0"], xa, xb)
    return sum(W[j] * rate(th, P, X[j]) for j in range(len(X)))


def contrib(th, P):
    """Log-likelihood of each person (the formula of E16 with r = 0, k the same for both sexes, v = 0)."""
    return P["e"] * np.log(np.maximum(rate(th, P, P["x1"]), 1e-300)) - cumhaz(th, P, P["x0"], P["x1"])


def nll_grad(th, P):
    """Minus the log-likelihood and its gradient over the ten numbers."""
    k, b, s = th[2], expit(th[6]), np.exp(th[7])
    eta = eta_of(th, P)
    w = P["dur"] * np.exp(th[8] * P["lc"] - th[9] * P["below"])
    S = th[5] * w
    X, W, x0, e = P["X"], P["W"], P["x0"], P["e"]
    eff = np.maximum(X + S, 1e-3)
    leff = np.log(eff)
    u = 10 * (X - x0) / s
    El = np.exp(-u)
    core = np.exp(eta + (k - 1) * leff) * W
    r = core * (1 - b * El)
    cum = r.sum(0)
    eff1 = np.maximum(P["x1"] + S, 1e-3)
    u1 = 10 * (P["x1"] - x0) / s
    El1 = np.exp(-u1)
    g1 = np.maximum(1 - b * El1, 1e-300)
    ll = e * (eta + (k - 1) * np.log(eff1) + np.log(g1)) - cum
    res = e - cum
    A = e * (k - 1) / eff1 - (r * (k - 1) / eff).sum(0)
    gr = np.empty(10)
    gr[0] = np.sum(res * (P["male"] != 1))
    gr[1] = np.sum(res * (P["male"] == 1))
    gr[2] = np.sum(e * np.log(eff1) - (r * leff).sum(0))
    gr[3] = np.sum(res * P["dose"])
    gr[4] = np.sum(res * P["infl"])
    gr[5] = np.sum(A * w)
    gr[6] = np.sum(e * (-b * (1 - b) * El1 / g1) + (core * b * (1 - b) * El).sum(0))
    gr[7] = np.sum(e * (-b * El1 * u1 / g1) + (core * b * El * u).sum(0))
    gr[8] = np.sum(A * S * P["lc"])
    gr[9] = -np.sum(A * S * P["below"])
    return -float(ll.sum()), -gr


def fit(P, free, starts, polish=False):
    """Maximum likelihood over the numbers in `free`, from each start (exact gradient). With `polish`, a search that has
    not reached a flat point is continued with the Nelder-Mead pass of E16."""
    free = list(free)
    lo, hi = LO[free], HI[free]

    def fg(v, base):
        th = base.copy()
        th[free] = v
        with np.errstate(all="ignore"):
            f, g = nll_grad(th, P)
        if not (np.isfinite(f) and np.all(np.isfinite(g))):
            return 1e12, np.zeros(len(free))
        return f, g[free]

    def f_only(v, base):
        if np.any(v < lo) or np.any(v > hi):
            return 1e12
        return fg(v, base)[0]

    def descend(v0, base):
        r = minimize(fg, v0, args=(base,), jac=True, method="BFGS", options={"gtol": 1e-5, "maxiter": 1000})
        if not (np.all(np.isfinite(r.x)) and np.all(r.x >= lo) and np.all(r.x <= hi) and r.fun < 1e11):        # outside the search box: bounded search
            r = minimize(fg, np.clip(v0, lo, hi), args=(base,), jac=True, method="L-BFGS-B", bounds=list(zip(lo, hi)),
                         options={"maxiter": 2000, "ftol": 1e-14, "gtol": 1e-7})
        return r.x, float(r.fun)

    best_th, best = None, np.inf
    for s0 in starts:
        base = np.array(s0, float)
        x, f = descend(np.clip(base[free], lo, hi), base)
        inside = (x > lo + 1e-9) & (x < hi - 1e-9)
        if polish and np.max(np.abs(fg(x, base)[1][inside]), initial=0.0) > GRAD_TOL:       # not at a flat point: the Nelder-Mead pass of E16, then again
            r2 = minimize(f_only, x, args=(base,), method="Nelder-Mead", options={"maxfev": 500 * len(free), "xatol": 1e-6, "fatol": 1e-8})
            if r2.fun < f:
                x, f = descend(r2.x, base)
                if r2.fun < f:
                    x, f = r2.x, float(r2.fun)
        if f < best:
            best = f
            best_th = base.copy()
            best_th[free] = x
    return best_th, float(best)


def with_value(th, idx, val):
    s = np.array(th, float).copy()
    s[idx] = val
    return s


def fit_four(P, have=None, th0=None, polish=False):
    """v3, graded, step, both. Each larger model is started from the best fitted smaller one, so it can never end below it.
    `have`: models already fitted on these people. `th0`: where the search for v3 starts. `polish` (the real deaths): more
    starts and the Nelder-Mead pass of E16."""
    out = dict(have or {})
    if "v3" not in out:
        out["v3"] = fit(P, FREE["v3"], [START if th0 is None else th0], polish)
    th3 = out["v3"][0]
    if "graded" not in out:
        out["graded"] = fit(P, FREE["graded"], [th3] + ([with_value(th3, 8, 0.3)] if polish else []), polish)
    out["step"] = fit(P, FREE["step"], [th3] + ([with_value(th3, 9, 0.3), with_value(th3, 9, 1.5)] if polish else []), polish)
    thg, ths = out["graded"][0], out["step"][0]
    first = [thg, ths] if out["graded"][1] <= out["step"][1] else [ths, thg]
    out["both"] = fit(P, FREE["both"], first + [with_value(thg, 9, 0.3), with_value(ths, 8, 0.3)] if polish else first[:1], polish)
    return out


def nested(f, tol=0.01):
    """True if no larger model ended below a smaller one."""
    return bool(f["both"][1] <= min(f["graded"][1], f["step"][1]) + tol and max(f["graded"][1], f["step"][1]) <= f["v3"][1] + tol)


# ------------------------------------------------------------------ the registered rule

def decide(fits):
    """The label of section 2 of the pre-registration, from the three fits graded, step, both."""
    thb = fits["both"][0]
    lr_step = 2 * (fits["graded"][1] - fits["both"][1])          # does the step add to the graded effect?
    lr_grad = 2 * (fits["step"][1] - fits["both"][1])            # does the graded effect add to the step?
    return label_of(lr_step, thb[9], lr_grad, thb[8]), lr_step, lr_grad


def label_of(lr_step, delta, lr_grad, gamma):
    step_adds = lr_step > BAR and delta > 0
    grad_adds = lr_grad > BAR and gamma > 0
    return {(True, False): THR, (False, True): GRA, (True, True): BOTH, (False, False): NEI}[(step_adds, grad_adds)]


def verdict_t1(label):
    return {THR: "CONFIRMED", GRA: "REFUTED", BOTH: "REFUTED", NEI: "UNINFORMATIVE"}[label]


def retained(label):
    return {THR: "step", BOTH: "both"}.get(label)


def verdict_t2(lo):
    """T2 from the lower end of the 95 % interval of the gain on the later waves (section 2)."""
    return "CONFIRMED" if lo > 0 else "REFUTED"


def gates(n_threshold, n_better, n_worlds):
    """G1 and G2 of section 4: shares of the planted worlds, and whether each reaches the floor."""
    p1, p2 = n_threshold / n_worlds, n_better / n_worlds
    return p1, p2, p1 >= GATE_POWER, p2 >= GATE_POWER


def false_signals(c_null, c_grad, c_step):
    """The four counts of K4: a signal said where the world does not hold it."""
    return [c_null[THR] + c_null[BOTH], c_null[GRA] + c_null[BOTH], c_grad[THR] + c_grad[BOTH], c_step[GRA] + c_step[BOTH]]


def within(counts, limit):
    """K4 and K5: every count at most the limit."""
    return max(counts) <= limit


def gain(dlt, rng, n_boot=N_BOOT):
    """Sum of a per-person difference of log-likelihood, with the interval over resampled people."""
    n = len(dlt)
    bs = [dlt[rng.integers(0, n, n)].sum() for _ in range(n_boot)]
    return float(dlt.sum()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def gain_normal(dlt):
    """The same sum with the normal interval of a sum of independent terms (used in the simulated worlds, where 500 resamples per world cost too much)."""
    half = 1.959964 * float(np.std(dlt, ddof=1)) * np.sqrt(len(dlt))
    return float(dlt.sum()), float(dlt.sum()) - half, float(dlt.sum()) + half


def oe_boot(e, E, rng, n_boot=N_BOOT):
    bs = []
    for _ in range(n_boot):
        i = rng.integers(0, len(E), len(E))
        bs.append(e[i].sum() / E[i].sum())
    return float(e.sum() / E.sum()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


# ------------------------------------------------------------------ simulated outcomes on given people

def simulate(th, P, rng, nq=NQ):
    """New e and x1 for the people of P, under the model th, each person keeping the follow-up window that P gives."""
    xc = P["xc"]
    cum = cumhaz(th, P, P["x0"], xc)
    u = -np.log(rng.random(len(xc)))
    hit = np.where(u < cum)[0]
    x1 = xc.copy()
    if len(hit):
        Q = {k: P[k][hit] for k in ("male", "dose", "infl", "dur", "lc", "below", "x0")}
        lo, hi = Q["x0"].copy(), xc[hit].copy()
        for _ in range(40):
            mid = (lo + hi) / 2
            less = cumhaz(th, Q, Q["x0"], mid) < u[hit]
            lo, hi = np.where(less, mid, lo), np.where(less, hi, mid)
        x1[hit] = (lo + hi) / 2
    e = np.zeros(len(xc))
    e[hit] = 1.0
    W = dict(P)
    W["e"], W["x1"] = e, x1
    W["X"], W["W"] = quad(W["x0"], W["x0"], x1, nq)
    return W


def step_world(th3, P, delta):
    """v3 with a step planted: the mean added time per year smoked, over the smokers, stays that of v3."""
    smoker = P["dur"] > 0
    th = with_value(th3, 9, delta)
    th[5] = th3[5] / float(np.mean(np.exp(-delta * P["below"][smoker])))
    return th


def worlds(name, th, dev, lock, rng, n_worlds, th3):
    """Simulated worlds on the people of the run: labels, and for a planted step the reading of the later waves.
    Returns the labels, the number of worlds read as better than v4 on the later waves, and the number of failed searches."""
    count = {THR: 0, GRA: 0, BOTH: 0, NEI: 0}
    t2 = bad = 0
    for _ in range(n_worlds):
        Wd = simulate(th, dev, rng, NQ_WORLD)
        f = fit_four(Wd, th0=th3)
        bad += not nested(f)
        lab = decide(f)[0]
        count[lab] += 1
        if lock is not None and retained(lab):
            Wl = simulate(th, lock, rng)
            t2 += verdict_t2(gain_normal(contrib(f[retained(lab)][0], Wl) - contrib(f["graded"][0], Wl))[1]) == "CONFIRMED"
    say(f"  {name.ljust(72)} {THR} {count[THR]:3d} ; {GRA} {count[GRA]:3d} ; {BOTH} {count[BOTH]:3d} ; {NEI} {count[NEI]:3d}   (of {n_worlds})"
        + (f" ; later waves read as better than v4 in {t2}" if lock is not None else ""))
    return count, t2, bad


# ------------------------------------------------------------------ the lines of the run

def line_k1(flag, n_dev, d_dev, n_lock, d_lock, median, n_smokers, n_missing, ref):
    ok = bool(flag and n_dev == ref["n_dev"] and d_dev == ref["d_dev"] and n_lock == ref["n_lock"] and d_lock == ref["d_lock"] and median == ref["median"])
    say(f"[{tag(ok)}] K1 corrected sample of E21 ({'flag set' if flag else 'FLAG NOT SET'}) ; 1999-2004: {n_dev} adults ({ref['n_dev']}), {d_dev} cancer deaths "
        f"({ref['d_dev']}) ; 2005-2014: {n_lock} adults ({ref['n_lock']}), {d_lock} cancer deaths ({ref['d_lock']}) ; median cigarettes per day among the "
        f"smokers of 1999-2004 {median:.0f} ({ref['median']:.0f})")
    say(f"  smokers (years smoked above 0) in 1999-2004: {n_smokers} ; amount not given and set to the median: {n_missing} "
        f"({100 * n_missing / max(n_smokers, 1):.1f} %) ; they count as 'at or above 15'")
    return ok


def counts_of(dev, lock):
    smoker = dev["dur"] > 0
    return dict(n_dev=len(dev["e"]), d_dev=int(dev["e"].sum()), n_lock=len(lock["e"]), d_lock=int(lock["e"].sum()),
                median=float(dev["median"]), n_smokers=int(smoker.sum()), n_missing=int(dev["miss"].sum()))


def subset(D, mask):
    return {k: (v[mask] if isinstance(v, np.ndarray) and v.ndim == 1 and len(v) == len(mask) else v) for k, v in D.items()
            if k not in ("X", "W", "lc", "below")}


def uninformative(why):
    say(f"E33: UNINFORMATIVE ({why})")
    return {"label": None, "t1": None, "t2": None, "stop": why}


def analyse(dev, lock, rng, ref=E16, k1=True, n_worlds=N_WORLDS, n_perm=N_PERM, gate_delta=GATE_DELTA, n_boot=N_BOOT, n_read=N_READ):
    """Everything after the loading. dev, lock: dicts of people (1999-2004 and 2005-2014). Returns what was decided."""
    if not k1:
        return uninformative("K1 failed")
    Pd, Pl = prep(dev), prep(lock)
    Pd["xc"], Pl["xc"] = Pd["x1"], Pl["x1"]
    smoker = Pd["dur"] > 0
    below = Pd["below"][smoker]
    say(f"  smokers below 15 cigarettes a day: {int(below.sum())} ; at or above 15: {int((1 - below).sum())} (of which exactly 15, given or set: "
        f"{int((Pd['cpd'][smoker] == 15).sum())})")

    th3, n3 = fit(Pd, FREE["v3"], [START], polish=True)
    thg, ng = fit(Pd, FREE["graded"], [with_value(th3, 8, 0.3), th3], polish=True)
    lr_g = 2 * (n3 - ng)
    k2 = (abs(th3[2] - ref["k3"]) <= TOL["k3"] and abs(th3[5] - ref["theta3"]) <= TOL["theta3"] and abs(lr_g - ref["lr"]) <= TOL["lr"]
          and abs(thg[8] - ref["gamma"]) <= TOL["gamma"])
    say(f"[{tag(k2)}] K2 v3 and the graded model reproduce E16 (corrected run): k {th3[2]:.2f} ({ref['k3']:.2f}), theta {th3[5]:.3f} ({ref['theta3']:.3f}) ; "
        f"graded against v3: likelihood ratio {lr_g:.2f} ({ref['lr']:.2f}), gamma {thg[8]:+.3f} ({ref['gamma']:+.3f})")
    if not k2:
        return uninformative("K2 failed")

    say("")
    say(f"SIMULATED WORLDS ON THE REAL PEOPLE (outcomes drawn from the model; {n_worlds} worlds each; the rule of section 2 is replayed)")
    c_null, _, b1 = worlds("no effect of the amount (v3)", th3, Pd, None, rng, n_worlds, th3)
    c_grad, _, b2 = worlds(f"graded effect as fitted (gamma {thg[8]:+.3f})", thg, Pd, None, rng, n_worlds, th3)
    c_step, t2n, b3 = worlds(f"step at 15 planted (delta {gate_delta:.3f}: below 15 a day, added time x {np.exp(-gate_delta):.3f})",
                             step_world(th3, Pd, gate_delta), Pd, Pl, rng, n_worlds, th3)
    for d in READ_DELTAS:
        worlds(f"read-out: a smaller step (delta {d:.3f}: below 15 a day, x {np.exp(-d):.2f})", step_world(th3, Pd, d), Pd, Pl, rng, n_read, th3)
    lim = null_limit(n_worlds)
    wrong = false_signals(c_null, c_grad, c_step)
    k4 = within(wrong, lim) and b1 + b2 + b3 == 0
    say(f"[{tag(k4)}] K4 false signals in the simulated worlds: step said to add with no effect {wrong[0]}, graded said to add with no effect {wrong[1]}, "
        f"step said to add in a graded world {wrong[2]}, graded said to add in a step world {wrong[3]} (each at most {lim} of {n_worlds}) ; "
        f"searches that ended with a larger model below a smaller one: {b1 + b2 + b3} (must be 0)")
    if not k4:
        return uninformative("K4 failed")
    p1, p2, g1, g2 = gates(c_step[THR], t2n, n_worlds)
    say(f"[{tag(g1)}] G1 power gate of T1: the planted threshold is labelled {THR} in {100 * p1:.1f} % of worlds (floor {100 * GATE_POWER:.0f} %)")
    say(f"[{tag(g2)}] G2 power gate of T2: the planted threshold is retained and read as better than v4 on the later waves in {100 * p2:.1f} % of worlds "
        f"(floor {100 * GATE_POWER:.0f} %)")
    say(f"  read-out: the graded effect as fitted is labelled {GRA} in {100 * c_grad[GRA] / n_worlds:.1f} % of worlds")
    if not g1:
        say("")
        say("  The planted threshold would not be told from a graded effect often enough with these deaths: the step model is not fitted")
        say("  on the real deaths, and the 2005-2014 waves are not read.")
        say(f"{T1}: UNINFORMATIVE")
        say(f"{T2}: UNINFORMATIVE")
        return {"label": None, "t1": "UNINFORMATIVE", "t2": "UNINFORMATIVE", "stop": "G1", "p1": p1, "p2": p2}

    say("")
    say(f"NULL LOOPS ON THE REAL DEATHS (cigarettes per day permuted among the smokers; {n_perm} loops; the rule is replayed)")
    count = {THR: 0, GRA: 0, BOTH: 0, NEI: 0}
    idx = np.where(smoker)[0]
    for _ in range(n_perm):
        Q = dict(dev)
        Q["cpd"] = dev["cpd"].copy()
        Q["cpd"][idx] = dev["cpd"][rng.permutation(idx)]
        count[decide(fit_four(prep(Q), have={"v3": (th3, n3)}))[0]] += 1
    limp = null_limit(n_perm)
    k5 = within([count[THR] + count[BOTH], count[GRA] + count[BOTH]], limp)
    say(f"  labels: {THR} {count[THR]} ; {GRA} {count[GRA]} ; {BOTH} {count[BOTH]} ; {NEI} {count[NEI]}")
    say(f"[{tag(k5)}] K5 with the amount permuted, the step is said to add in {count[THR] + count[BOTH]} loops and the graded effect in "
        f"{count[GRA] + count[BOTH]} (each at most {limp} of {n_perm})")
    if not k5:
        return uninformative("K5 failed")

    say("")
    say("THE THREE MODELS ON THE REAL DEATHS OF 1999-2004")
    f = fit_four(Pd, have={"v3": (th3, n3), "graded": (thg, ng)}, polish=True)
    k3 = nested(f)
    say(f"[{tag(k3)}] K3 the search converged: log-likelihood v3 {-n3:.2f} ; graded {-f['graded'][1]:.2f} ; step {-f['step'][1]:.2f} ; both {-f['both'][1]:.2f} "
        f"(a larger model never below a smaller one)")
    if not k3:
        return uninformative("K3 failed")
    label, lr_step, lr_grad = decide(f)
    ths_, thb = f["step"][0], f["both"][0]
    edge = [n for n in ("step", "both") for i in (8, 9) if i in FREE[n] and abs(abs(f[n][0][i]) - 5.0) < 1e-3]
    say(f"  graded alone against v3: likelihood ratio {lr_g:.2f} ; gamma {thg[8]:+.3f}")
    say(f"  step alone against v3:   likelihood ratio {2 * (n3 - f['step'][1]):.2f} ; delta {ths_[9]:+.3f} (below 15 a day: added time x {np.exp(-ths_[9]):.2f})")
    say(f"  both: gamma {thb[8]:+.3f} ; delta {thb[9]:+.3f}")
    say(f"  does the step add to the graded effect?  likelihood ratio {lr_step:.2f} (bar {BAR}) ; delta above 0: {'yes' if thb[9] > 0 else 'no'}")
    say(f"  does the graded effect add to the step?  likelihood ratio {lr_grad:.2f} (bar {BAR}) ; gamma above 0: {'yes' if thb[8] > 0 else 'no'}")
    if edge:
        say(f"  a fitted number sits on the edge of the search (5 in absolute value) in: {', '.join(edge)}")
    n_full = fit(Pd, FREE["v3"], [with_value(ths_, 9, TOTAL), with_value(th3, 9, TOTAL)], polish=True)[1]
    say(f"  read-out: a complete threshold (delta fixed at {TOTAL:.1f}) against the fitted step: likelihood ratio {max(2 * (n_full - f['step'][1]), 0.0):.2f} "
        f"(above {BAR}, a complete threshold fits worse than a partial one)")
    say(f"  label by the rule: {label}")
    t1 = verdict_t1(label)
    say(f"{T1}: {t1}")

    say("")
    say("READ-OUTS WITHOUT VERDICT (1999-2004)")
    for thr in SENSITIVITY:
        fs = fit_four(prep(dev, thr), have={"v3": (th3, n3), "graded": (thg, ng)})
        say(f"  step at {thr:.0f} instead of 15: step alone against v3 {2 * (n3 - fs['step'][1]):.2f} ; delta {fs['step'][0][9]:+.3f} ; "
            f"step added to graded {2 * (fs['graded'][1] - fs['both'][1]):.2f} ; graded added to step {2 * (fs['step'][1] - fs['both'][1]):.2f}")
    fc = fit_four(prep(subset(dev, ~dev["miss"])), th0=th3)
    say(f"  smokers with no amount given left out ({int(dev['miss'].sum())} people): step added to graded {2 * (fc['graded'][1] - fc['both'][1]):.2f} ; "
        f"graded added to step {2 * (fc['step'][1] - fc['both'][1]):.2f} ; label {decide(fc)[0]}")

    say("")
    say("THE 2005-2014 WAVES")
    keep = retained(label)
    if keep is None:
        say(f"  label {label}: no new model is retained. The reference stays v4 of E16, whose reading of 2005-2014 is in the log of E16.")
        say("  T2: not applicable ; the 2005-2014 waves are not read")
        return {"label": label, "t1": t1, "t2": None, "stop": None, "p1": p1, "p2": p2, "fits": f}
    if not g2:
        say(f"  the model retained is '{keep}', but the power gate G2 failed: the 2005-2014 waves are not read")
        say(f"{T2}: UNINFORMATIVE")
        return {"label": label, "t1": t1, "t2": "UNINFORMATIVE", "stop": "G2", "p1": p1, "p2": p2, "fits": f}
    oe4 = oe_boot(Pl["e"], cumhaz(thg, Pl, Pl["x0"], Pl["x1"]), rng, n_boot)
    k6 = abs(oe4[0] - ref["oe4"]) <= TOL["oe4"]
    say(f"[{tag(k6)}] K6 v4 on 2005-2014 reproduces E16: observed/expected {oe4[0]:.3f} ({ref['oe4']:.3f})")
    if not k6:
        return uninformative("K6 failed")
    thk = f[keep][0]
    oek = oe_boot(Pl["e"], cumhaz(thk, Pl, Pl["x0"], Pl["x1"]), rng, n_boot)
    g, lo, hi = gain(contrib(thk, Pl) - contrib(thg, Pl), rng, n_boot)
    say(f"  model retained: '{keep}', read once on 2005-2014 ({len(Pl['e'])} adults, {int(Pl['e'].sum())} cancer deaths)")
    say(f"  observed/expected: v4 {oe4[0]:.3f} [{oe4[1]:.3f}, {oe4[2]:.3f}] ; retained {oek[0]:.3f} [{oek[1]:.3f}, {oek[2]:.3f}]   (read-out)")
    say(f"  log-likelihood on 2005-2014, retained minus v4: {g:+.2f} [{lo:+.2f}, {hi:+.2f}]")
    t2 = verdict_t2(lo)
    say(f"{T2}: {t2}")
    return {"label": label, "t1": t1, "t2": t2, "stop": None, "p1": p1, "p2": p2, "fits": f, "gain": (g, lo, hi)}


def header():
    say("E33 — SMOKING-THRESHOLD: A THRESHOLD AT 15 CIGARETTES A DAY, OR A GRADED EFFECT OF THE AMOUNT SMOKED? "
        "(NHANES 1999-2014, deaths to 2019; unweighted; corrected sample of E21)")
    say("  rate = c_sex * (a + theta*D*(c/20)^gamma*exp(-delta*[c<15]))^(k-1) * (1 + Cd/Cd0)^m * exp(p*I) * g(tau) ; v3: gamma = delta = 0 ; "
        "graded: gamma ; step: delta ; both")
    say("  The threshold 15 comes from an oral remark of the physician co-author; it is not fitted. Model output, tier X. Not a tool for a person.")
    say("")
    say("SAFEGUARDS")


def run(get, rng, **kw):
    """The whole run. `get` returns (dev, lock, flag). An error stops the run; the lines printed so far are kept."""
    header()
    try:
        dev, lock, flag = get()
        c = counts_of(dev, lock)
        k1 = line_k1(flag, c["n_dev"], c["d_dev"], c["n_lock"], c["d_lock"], c["median"], c["n_smokers"], c["n_missing"], kw.get("ref", E16))
        return analyse(dev, lock, rng, k1=k1, **kw)
    except Exception as err:                                 # the lines printed so far are kept in the log ; no verdict line follows
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        return {"label": None, "t1": None, "t2": None, "stop": "error"}


# ------------------------------------------------------------------ the real people (the data path of E16)

def load(d: Path):
    from mechanistic_model_v2 import years_smoked
    from mechanistic_model_v4 import cigs_per_day
    from mediators_and_ml import build
    from pooled_risk_factors import WAVES
    df = build(d)
    waves = [w[0] for w in WAVES]
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    early = df["wave"].isin(waves[:3]).to_numpy()
    cd = np.exp(df["lcd"])
    cd0 = float(np.nanmedian(cd[early & df["never"].to_numpy(bool)]))
    df["dose"] = np.log1p(cd / cd0)

    def zmean(cols):
        z = []
        for c, sign in cols:
            v = df[c].to_numpy(float)
            z.append(sign * (v - np.nanmean(v[early])) / np.nanstd(v[early]))
        return np.mean(z, 0)

    df["infl"] = zmean((("lwbc", 1), ("rdw", 1), ("alb", -1)))
    df["met"] = zmean((("waist", 1), ("lggt", 1), ("a1c", 1)))
    df["dur"] = years_smoked(d, WAVES).reindex(df.index) / 10
    df["cpd"] = cigs_per_day(d, WAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]      # the E14/E15/E16 sample
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    smoker = (df["dur"] > 0).to_numpy()
    med = float(np.nanmedian(df["cpd"].to_numpy(float)[early & smoker]))
    miss = smoker & df["cpd"].isna().to_numpy()
    cpd = np.where(smoker, df["cpd"].fillna(med).to_numpy(float), 20.0)
    x0 = df["age"].to_numpy(float) / 10
    D = {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float), "dur": df["dur"].to_numpy(float),
         "cpd": cpd, "miss": miss, "x0": x0, "x1": x0 + df["t"].to_numpy(float) / 120, "e": df["cancer"].to_numpy(float)}
    dev, lock = subset(D, early), subset(D, ~early)
    dev["median"] = lock["median"] = med
    return dev, lock, RERUN


# ------------------------------------------------------------------ self-test (simulated people only)

CPD_VALUES = np.array([3, 7, 10, 12, 15, 18, 20, 30, 40], float)
CPD_SHARES = np.array([701, 559, 759, 93, 261, 45, 1245, 351, 493], float)     # the marginal counts of 1999-2004 (pre-registration, section 0)
TRUE = np.array([-10.0, -9.7, 5.68, 0.44, 0.294, 0.262, 1.27, np.log(2.6), 0.0, 0.0])   # the numbers of v4 in E16; levels set by `people`


def people(n, rng, follow, deaths, th, miss_share=0.106):
    """Simulated people with the marginal shapes of the real sample; the levels c_sex are set so that about `deaths` cancer deaths occur."""
    age = 20 + 65 * rng.beta(1.1, 1.6, n)
    smoker = rng.random(n) < 0.44
    dur = np.where(smoker, np.minimum(np.maximum(age - 16, 0.5), rng.gamma(1.6, 15.0, n)), 0.0) / 10
    cpd = rng.choice(CPD_VALUES, n, p=CPD_SHARES / CPD_SHARES.sum())
    miss = smoker & (rng.random(n) < miss_share)
    med = float(np.median(cpd[smoker & ~miss]))
    cpd = np.where(smoker, np.where(miss, med, cpd), 20.0)
    D = {"male": (rng.random(n) < 0.48).astype(float), "dose": np.abs(rng.normal(0.75 + 0.4 * smoker, 0.4, n)), "infl": rng.normal(0, 0.64, n),
         "dur": dur, "cpd": cpd, "miss": miss, "x0": age / 10, "median": med}
    other = -np.log(rng.random(n)) / (1.2e-4 * np.exp(0.085 * age))                # years to a death from another cause
    D["x1"] = D["x0"] + np.minimum(rng.uniform(*follow, n), other) / 10
    D["e"] = np.zeros(n)
    P = prep(D)
    P["xc"] = P["x1"]
    th = np.array(th, float)
    for _ in range(3 if deaths else 0):
        th[:2] += np.log(deaths / cumhaz(th, P, P["x0"], P["x1"]).sum())
    W = simulate(th, P, rng)
    D["e"], D["x1"] = W["e"], W["x1"]
    return D, th


def pair(rng, th, scale=1, lock_scale=1):
    """Early and later simulated people under the same numbers (the levels c_sex are set on the early ones)."""
    dev, th = people(11490 * scale, rng, (14.5, 20.5), 569 * scale, th)
    lock, _ = people(19785 * lock_scale, rng, (5.5, 14.5), None, th)
    return dev, lock, th


def e16_reference(dev):
    """What the code of E16 itself gives on these people: the numbers K2 must reproduce."""
    import mechanistic_model_v4 as e16
    D = {"male": dev["male"], "dose": dev["dose"], "infl": dev["infl"], "dur": dev["dur"], "cur": np.zeros(len(dev["e"])),
         "c20": np.where(dev["dur"] > 0, dev["cpd"] / 20, 1.0), "x0": dev["x0"], "x1": dev["x1"], "e": dev["e"]}
    t3, n3 = e16.fit(D, e16.V3, [e16.START])
    t4, n4 = e16.fit(D, e16.V3 + [9], e16.with_start(t3, 9))
    return {"k3": float(t3[2]), "theta3": float(t3[5]), "lr": float(2 * (n3 - n4)), "gamma": float(t4[9])}, D


def my_reference(dev, lock):
    P = prep(dev)
    t3, n3 = fit(P, FREE["v3"], [START], polish=True)
    tg, ng = fit(P, FREE["graded"], [with_value(t3, 8, 0.3), t3], polish=True)
    Pl = prep(lock)
    return {"k3": float(t3[2]), "theta3": float(t3[5]), "lr": float(2 * (n3 - ng)), "gamma": float(tg[8]),
            "oe4": float(Pl["e"].sum() / cumhaz(tg, Pl, Pl["x0"], Pl["x1"]).sum())}


def full_ref(dev, lock, ref):
    c = counts_of(dev, lock)
    return {**ref, "n_dev": c["n_dev"], "d_dev": c["d_dev"], "n_lock": c["n_lock"], "d_lock": c["d_lock"], "median": c["median"]}


def hand_checks():
    """The registered rule, bars, gates and codings on hand-made numbers (no simulation). Added to the self-test by the audit of 2026-11-22."""
    ok = {}
    ok["rule"] = (label_of(5.0, 0.4, 1.0, 0.2) == THR and label_of(5.0, -0.4, 1.0, 0.2) == NEI and label_of(1.0, 0.4, 5.0, 0.2) == GRA
                  and label_of(1.0, 0.4, 5.0, -0.2) == NEI and label_of(5.0, 0.4, 5.0, 0.2) == BOTH and label_of(3.84, 0.4, 3.84, 0.2) == NEI
                  and label_of(3.85, 0.4, 3.85, 0.2) == BOTH and label_of(5.0, 0.0, 5.0, 0.0) == NEI
                  and label_of(5.0, 0.4, 5.0, -0.2) == THR and [verdict_t1(x) for x in (THR, GRA, BOTH, NEI)] == ["CONFIRMED", "REFUTED", "REFUTED", "UNINFORMATIVE"]
                  and [retained(x) for x in (THR, GRA, BOTH, NEI)] == ["step", None, "both", None] and null_limit(200) == 18 and null_limit(100) == 11
                  and not nested({"v3": (0, 10.0), "graded": (0, 10.02), "step": (0, 9.0), "both": (0, 9.0)})
                  and not nested({"v3": (0, 10.0), "graded": (0, 9.5), "step": (0, 9.0), "both": (0, 9.02)})
                  and nested({"v3": (0, 10.0), "graded": (0, 9.5), "step": (0, 9.0), "both": (0, 8.9)}))
    # the rule reads the right pair of fits: 'both' against graded for the step, 'both' against step for the graded effect
    tb = with_value(with_value(START, 8, 0.2), 9, 0.4)
    lab, ls, lg = decide({"v3": (START, 110.0), "graded": (START, 105.0), "step": (START, 101.0), "both": (tb, 100.0)})
    ok["rule reads the right fits"] = lab == THR and abs(ls - 10.0) < 1e-12 and abs(lg - 2.0) < 1e-12
    # T2 and the gates
    ok["verdict of T2"] = (verdict_t2(0.01) == "CONFIRMED" and verdict_t2(0.0) == "REFUTED" and verdict_t2(-3.0) == "REFUTED"
                           and gain_normal(np.array([1.0, 5.0]))[0] == 6.0 and abs(gain_normal(np.array([1.0, 5.0]))[1] - (6.0 - 1.959964 * 4.0)) < 1e-9
                           and abs(gain_normal(np.array([1.0, 5.0]))[2] - (6.0 + 1.959964 * 4.0)) < 1e-9)
    g_at, g_under, g_split = gates(160, 160, 200), gates(159, 159, 200), gates(170, 40, 200)
    ok["gates"] = (g_at[2:] == (True, True) and g_under[2:] == (False, False) and g_split[2:] == (True, False) and abs(g_split[0] - 0.85) < 1e-12
                   and abs(g_split[1] - 0.20) < 1e-12 and GATE_POWER == 0.80 and BAR == 3.84 and GATE_DELTA == 5.0 and THRESHOLD == 15.0
                   and (SEED, N_BOOT, N_WORLDS, N_READ, N_PERM) == (33, 500, 200, 100, 100) and READ_DELTAS == (0.431, 0.862) and SENSITIVITY == (10.0, 20.0)
                   and E16 == {"n_dev": 11490, "d_dev": 569, "n_lock": 19785, "d_lock": 466, "median": 15.0, "k3": 5.69, "theta3": 0.239, "lr": 5.36,
                               "gamma": 0.311, "oe4": 0.951}
                   and TOL == {"k3": 0.01, "theta3": 0.002, "lr": 0.02, "gamma": 0.003, "oe4": 0.002})
    cn, cg, cs = {THR: 1, GRA: 2, BOTH: 4, NEI: 93}, {THR: 8, GRA: 50, BOTH: 16, NEI: 26}, {THR: 150, GRA: 32, BOTH: 64, NEI: 0}
    ok["false signals"] = (false_signals(cn, cg, cs) == [5, 6, 24, 96] and within([18, 3], null_limit(200)) and not within([3, 19], null_limit(200))
                           and within([11, 11], null_limit(100)) and not within([12, 0], null_limit(100)) and not within([0, 0], -1))
    # the coding of the step: exactly 15 is 'at or above'; a person with no year smoked has no amount term; other thresholds
    tiny = {"male": np.array([0.0, 1, 0, 1, 0]), "dose": np.zeros(5), "infl": np.zeros(5), "dur": np.array([2.0, 2.0, 2.0, 0.0, 2.0]),
            "cpd": np.array([14.0, 15.0, 16.0, 5.0, 40.0]), "x0": np.full(5, 5.0), "x1": np.full(5, 6.0), "e": np.zeros(5)}
    Pt = prep(tiny)
    th = with_value(with_value(START, 8, 0.5), 9, 0.7)
    want = 0.2 * 2.0 * np.array([(14 / 20) ** 0.5 * np.exp(-0.7), (15 / 20) ** 0.5, (16 / 20) ** 0.5, 0.0, 2.0 ** 0.5])
    ok["coding of the step"] = (list(Pt["below"]) == [1.0, 0.0, 0.0, 0.0, 0.0] and list(prep(tiny, 20.0)["below"]) == [1.0, 1.0, 1.0, 0.0, 0.0]
                                and list(prep(tiny, 10.0)["below"]) == [0.0] * 5 and Pt["lc"][3] == 0.0
                                and float(np.max(np.abs(shift_of(th, Pt) - want))) < 1e-12)
    # the planted step: delta set, the mean added time per year smoked over the smokers unchanged, nothing else moved
    tw = step_world(START, Pt, 5.0)
    per_year = tw[5] * np.exp(-tw[9] * Pt["below"][tiny["dur"] > 0])
    ok["planted step"] = (tw[9] == 5.0 and abs(float(per_year.mean()) - START[5]) < 1e-12 and abs(tw[5] - 0.2 / ((3 + np.exp(-5.0)) / 4)) < 1e-12
                          and all(tw[i] == START[i] for i in (0, 1, 2, 3, 4, 6, 7, 8)) and step_world(START, Pt, 0.0)[5] == START[5])
    return ok


def gate_matches_lines(res, lines, n_worlds):
    """True if the two shares of the gates are the counts printed on the line of the planted worlds (THRESHOLD alone for G1)."""
    import re
    row = [x for x in lines if x.startswith("  step at 15 planted")]
    if len(row) != 1 or res.get("p1") is None:
        return False
    m = re.search(rf"{THR}\s+(\d+) ; .* later waves read as better than v4 in (\d+)$", row[0])
    return bool(m) and abs(res["p1"] - int(m.group(1)) / n_worlds) < 1e-12 and abs(res["p2"] - int(m.group(2)) / n_worlds) < 1e-12


def selftest() -> int:
    global null_limit
    import time
    t0 = time.time()
    ok = {}
    rng = np.random.default_rng(SEED + 1000)
    print("SELF-TEST OF E33 — SIMULATED PEOPLE ONLY. No real file is opened. The verdict lines below are not results.")

    # 1. the likelihood is that of E16, and the gradient is right
    import mechanistic_model_v4 as e16
    dev, lock, th_g = pair(rng, with_value(TRUE, 8, 0.311))
    P = prep(dev)
    th = with_value(with_value(th_g, 8, 0.4), 9, 0.7)
    D16 = {"male": dev["male"], "dose": dev["dose"], "infl": dev["infl"], "dur": dev["dur"], "cur": np.zeros(len(dev["e"])),
           "c20": np.where(dev["dur"] > 0, np.exp(P["lc"] - th[9] * P["below"] / th[8]), 1.0), "x0": dev["x0"], "x1": dev["x1"], "e": dev["e"]}
    th16 = np.concatenate([th[:8], [0.0, th[8], 0.0, 0.0]])
    d1 = float(np.max(np.abs(e16.contrib(th16, D16) - contrib(th, P))))
    f0, g0 = nll_grad(th, P)
    d2 = abs(f0 + float(contrib(th, P).sum()))
    num = np.array([(nll_grad(with_value(th, i, th[i] + 1e-6), P)[0] - nll_grad(with_value(th, i, th[i] - 1e-6), P)[0]) / 2e-6 for i in range(10)])
    d3 = float(np.max(np.abs(num - g0) / (1 + np.abs(g0))))
    ok["likelihood of E16"] = d1 < 1e-9 and d2 < 1e-7
    ok["gradient"] = d3 < 1e-5
    print(f"  per-person log-likelihood against the code of E16 (step folded into c): largest gap {d1:.1e} ; sum against the gradient routine {d2:.1e} ; "
          f"gradient against finite differences, largest relative gap {d3:.1e}")
    smk = dev["dur"] > 0
    print(f"  simulated people of the real sizes: {len(dev['e'])} and {len(lock['e'])} ; cancer deaths {int(dev['e'].sum())} and {int(lock['e'].sum())} ; "
          f"smokers {int(smk.sum())} ; amount not given {int(dev['miss'].sum())} ; below 15 a day {int(P['below'].sum())}")
    f8 = fit_four(P)
    P4 = dict(P)
    P4["X"], P4["W"] = quad(P["x0"], P["x0"], P["x1"], NQ_WORLD)
    f4 = fit_four(P4)
    d4 = max(abs(decide(f8)[1] - decide(f4)[1]), abs(decide(f8)[2] - decide(f4)[2]), abs(2 * (f8["v3"][1] - f8["graded"][1]) - 2 * (f4["v3"][1] - f4["graded"][1])))
    dl = contrib(f8["step"][0], P) - contrib(f8["graded"][0], P)
    ga, gb = gain(dl, rng), gain_normal(dl)
    d5 = max(abs(ga[1] - gb[1]), abs(ga[2] - gb[2])) / (gb[2] - gb[1])
    ok["light integral in the worlds"] = d4 < 0.02
    ok["normal interval in the worlds"] = d5 < 0.10 and ga[0] == gb[0]
    print(f"  likelihood ratios with 4 nodes per piece against 8: largest gap {d4:.4f} ; normal interval of a sum against 500 resamples: largest gap "
          f"{100 * d5:.1f} % of its width")

    # 2. planted effects are recovered and labelled in large worlds (strong effects)
    print("  large worlds (three times the real size; eight times where both are planted): what is planted must be recovered and labelled")
    big = {}
    for name, scale, gam, dlt, want in (("step", 3, 0.0, 1.5, THR), ("graded", 3, 1.0, 0.0, GRA), ("both", 8, 0.8, 0.8, BOTH), ("nothing", 3, 0.0, 0.0, NEI)):
        dv, _ = people(11490 * scale, rng, (14.5, 20.5), 569 * scale, with_value(with_value(TRUE, 8, gam), 9, dlt))
        f = fit_four(prep(dv))
        lab, ls, lg = decide(f)
        tb = f["both"][0]
        close = (tb[8] > 0.3 and tb[9] > 0.3) if name == "both" else (abs(tb[8] - gam) < 0.45 and abs(tb[9] - dlt) < 0.6)
        big[name] = lab == want and close and nested(f, 1e-6)
        print(f"    planted {name.ljust(8)} gamma {gam:+.2f} delta {dlt:+.2f} -> fitted gamma {tb[8]:+.3f} delta {tb[9]:+.3f} ; step adds {ls:.2f} ; "
              f"graded adds {lg:.2f} ; label {lab} (wanted {want})")
    ok["planted effects recovered"] = all(big.values())

    # 3. the rule and the verdicts on hand-made numbers
    ok.update(hand_checks())

    # 4. the whole run at the real sizes, graded world, registered gate: this is the forecast of the power of the real run
    print("\n----- RUN A: simulated people of the real sizes, graded effect of E16 planted, registered gate (the forecast of the real run) -----")
    ref16, _ = e16_reference(dev)
    mine = my_reference(dev, lock)
    ok["same optimum as the code of E16"] = all(abs(ref16[k] - mine[k]) <= TOL[k] for k in ref16)
    print(f"  the code of E16 on these people: k {ref16['k3']:.3f}, theta {ref16['theta3']:.4f}, likelihood ratio {ref16['lr']:.3f}, gamma {ref16['gamma']:+.4f} ; "
          f"this script: {mine['k3']:.3f}, {mine['theta3']:.4f}, {mine['lr']:.3f}, {mine['gamma']:+.4f}")
    refA = full_ref(dev, lock, {**mine, **ref16})
    mark = len(OUT)
    A = run(lambda: (dev, lock, True), rng, ref=refA, n_worlds=80, n_read=20, n_perm=10)
    new = OUT[mark:]
    powA = (A.get("p1"), A.get("p2"))
    stopped = (new[-2] == f"{T1}: UNINFORMATIVE" and new[-1] == f"{T2}: UNINFORMATIVE" and not any("THE THREE MODELS" in s for s in new)
               and not any("K6" in s or "NULL LOOPS" in s for s in new) and sum(s.startswith("[PASS] K") for s in new) == 3)
    # the truth here is graded: a threshold must not be confirmed, whatever the gate says
    wired = {"A": gate_matches_lines(A, new, 80)}
    ok["run A"] = (A["stop"] == "G1" and stopped) or (A["stop"] in (None, "G2") and A["t1"] in ("REFUTED", "UNINFORMATIVE") and A["t2"] in (None, "UNINFORMATIVE"))

    print("\n----- RUN A2: the same people, gate planted at the small step 0.431 by hand: the gate must fail and nothing more may be fitted -----")
    mark = len(OUT)
    A2 = run(lambda: (dev, lock, True), rng, ref=refA, n_worlds=20, n_read=2, n_perm=4, gate_delta=0.431)
    new = OUT[mark:]
    ok["G1 stops"] = (A2["stop"] == "G1" and A2["t1"] == A2["t2"] == "UNINFORMATIVE" and new[-2] == f"{T1}: UNINFORMATIVE" and new[-1] == f"{T2}: UNINFORMATIVE"
                      and not any("THE THREE MODELS" in s or "K6" in s or "NULL LOOPS" in s for s in new) and any(s.startswith("[FAIL] G1") for s in new)
                      and sum(s.startswith("[PASS] K") for s in new) == 3)

    # 5. the whole run with a very strong step planted and the gate set at the planted size by hand: every later line is exercised
    BIG = 3.0
    print(f"\n----- RUN B: three times the real size (later people twelve times), very strong step planted (delta {BIG}), registered gate: "
          f"the lines after the gate -----")
    devB, lockB, _ = pair(rng, with_value(TRUE, 9, BIG), scale=3, lock_scale=12)
    refB = full_ref(devB, lockB, my_reference(devB, lockB))
    mark = len(OUT)
    B = run(lambda: (devB, lockB, True), rng, ref=refB, n_worlds=10, n_read=2, n_perm=10)
    new = OUT[mark:]
    wired["B"] = gate_matches_lines(B, new, 10)
    ok["run B"] = (B["stop"] is None and B["label"] == THR and B["t1"] == "CONFIRMED" and B["t2"] == "CONFIRMED" and B["gain"][1] > 0
                   and B["fits"]["step"][0][9] > 1.5 and any(s.startswith("[PASS] K6") for s in new) and new[-1] == f"{T2}: CONFIRMED"
                   and sum("instead of 15: step alone" in s for s in new) == 2 and B["p1"] >= GATE_POWER and B["p2"] >= GATE_POWER
                   and sum(s.startswith("[PASS] ") for s in new) == 8 and not any(s.startswith("[FAIL]") for s in new)
                   and sum("read-out: a complete threshold" in s for s in new) == 1)

    # 6. a graded world behind an open gate: never a threshold; no new model, the later waves are not read
    print(f"\n----- RUN C: twice the real sizes, strong graded effect planted (gamma 1.0), registered gate: no threshold, no new model, later waves "
          f"not read -----")
    devC, lockC, _ = pair(rng, with_value(TRUE, 8, 1.0), scale=2)
    refC = full_ref(devC, lockC, my_reference(devC, lockC))
    mark = len(OUT)
    C = run(lambda: (devC, lockC, True), rng, ref=refC, n_worlds=10, n_read=2, n_perm=10)
    new = OUT[mark:]
    wired["C"] = gate_matches_lines(C, new, 10)
    ok["run C"] = (C["stop"] is None and (C["label"], C["t1"]) in ((GRA, "REFUTED"), (NEI, "UNINFORMATIVE")) and C["t2"] is None
                   and f"{T1}: {C['t1']}" in new and not any("K6" in s for s in new)
                   and new[-1] == "  T2: not applicable ; the 2005-2014 waves are not read" and new[-3] == "THE 2005-2014 WAVES")

    # 7. a world with no effect of the amount behind an open gate: not flagged
    print(f"\n----- RUN D: twice the real sizes, no effect of the amount, registered gate: must not be flagged -----")
    devD, lockD, _ = pair(rng, TRUE, scale=2)
    refD = full_ref(devD, lockD, my_reference(devD, lockD))
    mark = len(OUT)
    D = run(lambda: (devD, lockD, True), rng, ref=refD, n_worlds=10, n_read=2, n_perm=10)
    wired["D"] = gate_matches_lines(D, OUT[mark:], 10)
    ok["gates read the printed counts"] = all(wired.values())
    ok["run D (null world)"] = (D["stop"] is None and D["label"] == NEI and D["t1"] == "UNINFORMATIVE" and D["t2"] is None
                                and OUT[-1] == "  T2: not applicable ; the 2005-2014 waves are not read" and f"{T1}: UNINFORMATIVE" in OUT[mark:])

    # 8. the stop paths
    print("\n----- STOP PATHS (the [FAIL] lines are wanted) -----")
    quick = dict(n_worlds=6, n_read=1, n_perm=4)
    mark = len(OUT)
    s1 = run(lambda: (devB, lockB, False), rng, ref=refB, **quick)
    ok["K1 stops"] = s1["stop"] == "K1 failed" and OUT[-1] == "E33: UNINFORMATIVE (K1 failed)" and OUT[mark + 5].startswith("[FAIL] K1") and len(OUT) - mark == 8
    mark = len(OUT)
    s1b = run(lambda: (devB, lockB, True), rng, ref={**refB, "d_dev": refB["d_dev"] + 1}, **quick)
    ok["K1 stops on a count"] = s1b["stop"] == "K1 failed" and OUT[mark + 5].startswith("[FAIL] K1") and len(OUT) - mark == 8
    mark = len(OUT)
    s2 = run(lambda: (devB, lockB, True), rng, ref={**refB, "lr": refB["lr"] + 0.5}, **quick)
    ok["K2 stops"] = s2["stop"] == "K2 failed" and OUT[-1] == "E33: UNINFORMATIVE (K2 failed)" and OUT[-2].startswith("[FAIL] K2") \
        and not any("SIMULATED WORLDS" in s for s in OUT[mark:])
    kept = null_limit
    null_limit = lambda n: -1                                            # noqa: E731
    try:
        mark = len(OUT)
        s4 = run(lambda: (devB, lockB, True), rng, ref=refB, **{**quick, "n_worlds": 3})
    finally:
        null_limit = kept
    ok["K4 stops"] = s4["stop"] == "K4 failed" and OUT[-1] == "E33: UNINFORMATIVE (K4 failed)" and OUT[-2].startswith("[FAIL] K4") \
        and not any(s.startswith(("T1 ", "T2 ", "[PASS] G", "[FAIL] G")) for s in OUT[mark:])
    calls = {"n": 0}

    def second_only(n):
        calls["n"] += 1
        return kept(n) if calls["n"] == 1 else -1

    null_limit = second_only
    try:
        mark = len(OUT)
        s5 = run(lambda: (devB, lockB, True), rng, ref=refB, **quick)
    finally:
        null_limit = kept
    ok["K5 stops"] = s5["stop"] == "K5 failed" and OUT[-1] == "E33: UNINFORMATIVE (K5 failed)" and OUT[-2].startswith("[FAIL] K5") \
        and not any("THE THREE MODELS" in s or s.startswith(("T1 ", "T2 ")) for s in OUT[mark:])
    mark = len(OUT)
    s6 = run(lambda: (devB, lockB, True), rng, ref={**refB, "oe4": refB["oe4"] + 0.05}, **quick)
    ok["K6 stops"] = s6["stop"] == "K6 failed" and OUT[-1] == "E33: UNINFORMATIVE (K6 failed)" and OUT[-2].startswith("[FAIL] K6") \
        and not any(s.startswith("T2 ") for s in OUT[mark:])
    # G2 fails while G1 passes: the later waves are not read (only 300 later people are given: nothing can be read from them)
    small = subset(lockB, np.arange(len(lockB["e"])) < 300)
    mark = len(OUT)
    s7 = run(lambda: (devB, small, True), rng, ref=full_ref(devB, small, refB), **quick)
    ok["G2 stops the later waves"] = s7["stop"] == "G2" and s7["t2"] == "UNINFORMATIVE" and OUT[-1] == f"{T2}: UNINFORMATIVE" \
        and not any("K6" in s for s in OUT[mark:]) and s7["t1"] == "CONFIRMED" and any(s.startswith("[FAIL] G2") for s in OUT[mark:])
    mark = len(OUT)
    s8 = run(lambda: (_ for _ in ()).throw(FileNotFoundError("no such file (wanted)")), rng)
    ok["error stops"] = s8["stop"] == "error" and "THE RUN STOPPED ON AN ERROR" in OUT[-1] and not any(s.startswith(("T1 ", "T2 ")) for s in OUT[mark:])
    bad = dict(devB)
    bad["dose"] = devB["dose"][:10]
    mark = len(OUT)
    s9 = run(lambda: (bad, lockB, True), rng, ref=refB, **quick)
    ok["error after K1 stops"] = s9["stop"] == "error" and "THE RUN STOPPED ON AN ERROR" in OUT[-1] and not any(s.startswith(("T1 ", "T2 ")) for s in OUT[mark:])

    print("\nFORECAST FOR THE REAL RUN (run A: simulated people of the real sizes, 80 worlds, a complete threshold planted): "
          + (f"power of T1 {100 * powA[0]:.0f} % ; power of T2 {100 * powA[1]:.0f} % ; floor 80 %" if powA[0] is not None else "the gate was not reached"))
    print(f"self-test time: {time.time() - t0:.0f} s")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    return 0 if all(ok.values()) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    if len(sys.argv) < 2:
        print("usage: ELENCHUS_ZERO_FIX=1 python3 -P sim/smoking_threshold.py POOL")
        return 2
    d = Path(sys.argv[1])
    res = run(lambda: load(d), np.random.default_rng(SEED))
    (HERE.parent / "results" / LOG).write_text("\n".join(OUT) + "\n")
    return 1 if res["stop"] == "error" else 0


if __name__ == "__main__":
    sys.exit(main())
