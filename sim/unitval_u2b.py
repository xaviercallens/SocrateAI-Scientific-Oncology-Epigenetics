#!/usr/bin/env python3
"""Unit U2b (plan and rule: results/unitval_u2b_plan.md, frozen in commit 7db0265 before the search for age bands under 60 returned anything).
Age-dependent growth of blood clones: s(a) = s_late + (s_early - s_late) / (1 + exp((a - A0) / 5)); calibration on the U2 primary cohort, shape read on a
held-out cohort with bands under 60, constant-growth rival.

    python3 -P sim/unitval_u2b.py --selftest
    python3 -P sim/unitval_u2b.py       # reads results/unitval_chip_inputs.json and results/unitval_chip_inputs_young.json

Implementation notes written before the new data were read (forking paths): a band is "under 60" if its midpoint is under 60 and "at 60 or over" if
age_lo >= 60; zero-prevalence and under-18 bands are left out as in U2; a cohort listed twice with two thresholds is two candidates.
"""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "cellmodel"))
import clones

TOL, ALPHA, NSTEM = 0.69, 1.0, 100000
S_LATE, A0S, A0_PRIMARY = 0.069, (40.0, 50.0, 60.0), 50.0
SE_GRID = np.round(np.arange(0.07, 0.6001, 0.005), 3)
SC_GRID = np.round(np.arange(0.02, 0.4001, 0.005), 3)


def sfun(a, s_early, s_late, A0):
    return s_late + (s_early - s_late) / (1.0 + np.exp(np.clip((np.asarray(a, float) - A0) / 5.0, -700.0, 700.0)))


def integral(T, growth, n_min, alpha=ALPHA, step=0.05):
    """integral over start age u of P(size >= n_min at T | started at u); growth(a) = net growth at attained age a"""
    a = np.linspace(0.0, T, int(round(T / step)) + 1)
    s = growth(a)
    da = np.diff(a)
    S = np.concatenate([[0.0], np.cumsum(0.5 * (s[1:] + s[:-1]) * da)])
    f = (alpha - s) * np.exp(-S)
    C = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * da)])
    Iu = np.exp(S) * (C[-1] - C)                      # integral_u^T beta e^{rho(u,t)} dt
    W = np.exp(S[-1] - S) * (1.0 + Iu)
    with np.errstate(divide="ignore", invalid="ignore"):
        P = np.where(W > 1.0, np.exp((n_min - 1.0) * np.log1p(-1.0 / np.maximum(W, 1.0 + 1e-15))) / (1.0 + Iu), 0.0 if n_min > 1 else 1.0)
    return float(np.sum(0.5 * (P[1:] + P[:-1]) * da))


def prob_one(u, T, growth, n_min, alpha=ALPHA, step=0.01):
    a = np.linspace(u, T, int(round((T - u) / step)) + 1)
    s = growth(a); da = np.diff(a)
    S = np.concatenate([[0.0], np.cumsum(0.5 * (s[1:] + s[:-1]) * da)])
    f = (alpha - s) * np.exp(-S)
    I = float(np.sum(0.5 * (f[1:] + f[:-1]) * da))
    W = math.exp(S[-1]) * (1.0 + I)
    return (1.0 - 1.0 / W) ** (n_min - 1) / (1.0 + I)


def logerr(p, obs):
    return np.log(np.maximum(p, 1e-300)) - np.log(obs)


def fit_theta(Is, obs):
    if np.any(Is <= 0):
        return float("nan"), float("inf")
    f = lambda lt: float(np.max(np.abs(logerr(1.0 - np.exp(-math.exp(lt) * Is), obs))))
    r = minimize_scalar(f, bounds=(-40.0, 15.0), method="bounded", options={"xatol": 1e-7})
    return math.exp(r.x), float(r.fun)


def calibrate(ages, obs, n_min, make_growth, grid):
    rows = []
    for v in grid:
        Is = np.array([integral(T, make_growth(v), n_min) for T in ages])
        th, e = fit_theta(Is, obs)
        rows.append((float(v), th, e))
    best = min(rows, key=lambda r: r[2])
    acc = [r[0] for r in rows if r[2] < TOL]
    return best, acc


def bands(c):
    out = []
    for b in c["bands"]:
        if b["age_lo"] < 18 or not b.get("prevalence") or b["prevalence"] <= 0:
            continue
        mid = (b["age_lo"] + b["age_hi"]) / 2 if b["age_hi"] is not None else b["age_lo"] + 5
        out.append((b["age_lo"], b["age_hi"], mid, b["prevalence"]))
    return sorted(out, key=lambda x: x[2])


def eligible(c):
    bs = bands(c)
    return c.get("vaf_threshold") is not None and sum(1 for b in bs if b[2] < 60) >= 2 and any(b[0] >= 60 for b in bs)


def pick_holdout(young, old, primary_name):
    cand = [c for c in young if eligible(c) and c["name"] != primary_name]
    if cand:
        return max(cand, key=lambda c: c.get("n_total") or 0), "from the new search (largest sample)"
    cand = [c for c in old if eligible(c) and c["name"] != primary_name]
    if cand:
        return max(cand, key=lambda c: (sum(1 for b in bands(c) if b[2] < 60), c.get("n_total") or 0)), "FALLBACK: already retrieved, most bands under 60 (weaker)"
    return None, "none"


def holdout_read(c, growth):
    bs = bands(c)
    n_min = int(math.ceil(2 * c["vaf_threshold"] * NSTEM))
    k = next((i for i, b in enumerate(bs) if b[0] <= 65 <= (b[1] if b[1] is not None else 200)), None)
    if k is None:
        old = [i for i, b in enumerate(bs) if b[0] >= 60]
        k = min(old, key=lambda i: abs(bs[i][2] - 65))
    Is = np.array([integral(b[2], growth, n_min) for b in bs])
    if Is[k] <= 0:
        return bs, k, np.full(len(bs), -np.inf), False
    theta = -math.log(1 - bs[k][3]) / Is[k]
    le = logerr(1.0 - np.exp(-theta * Is), np.array([b[3] for b in bs]))
    young = [i for i, b in enumerate(bs) if b[2] < 60]
    return bs, k, le, bool(np.all(np.abs(le[young]) < TOL))


def selftest():
    ok = []
    n_min = 200
    const = lambda a: 0.15 + 0.0 * np.asarray(a, float)
    ref = float(clones.expected_clones(np.array(70.0), 1.0, 1.0, 0.85, min_cells=n_min, points=6000))
    ok.append(abs(integral(70.0, const, n_min) / ref - 1) < 1e-3)
    ok.append(abs(integral(70.0, lambda a: sfun(a, 0.15, 0.15, 50.0), n_min) / ref - 1) < 1e-3)
    ok.append(abs(integral(70.0, lambda a: sfun(a, 0.15, 0.05, 1e4), n_min) / ref - 1) < 1e-3)
    ref2 = float(clones.expected_clones(np.array(70.0), 1.0, 1.0, 0.95, min_cells=n_min, points=6000))
    ok.append(abs(integral(70.0, lambda a: sfun(a, 0.15, 0.05, -1e4), n_min) / ref2 - 1) < 1e-3)
    g = lambda a: sfun(a, 0.30, 0.05, 45.0)
    rng = np.random.default_rng(3)
    size = np.ones(20000, dtype=np.int64); dt = 0.01
    for i in range(3000):
        s = float(g(30.0 + (i + 0.5) * dt))
        size = np.maximum(size + rng.binomial(size, ALPHA * dt) - rng.binomial(size, (ALPHA - s) * dt), 0)
    ok.append(abs(float(np.mean(size >= 20)) - prob_one(30.0, 60.0, g, 20)) < 0.01)
    ages = np.array([45.0, 55.0, 65.0, 75.0, 85.0])
    truth = 1.0 - np.exp(-3e-3 * np.array([integral(T, lambda a: sfun(a, 0.25, S_LATE, 50.0), n_min) for T in ages]))
    best, acc = calibrate(ages, truth, n_min, lambda v: (lambda a: sfun(a, v, S_LATE, 50.0)), SE_GRID)
    ok.append(abs(best[0] - 0.25) < 0.0051 and abs(best[1] / 3e-3 - 1) < 0.05 and best[2] < 1e-3)
    c = dict(name="x", vaf_threshold=0.02, n_total=10, bands=[dict(age_lo=40, age_hi=49, prevalence=0.01), dict(age_lo=50, age_hi=59, prevalence=0.02), dict(age_lo=60, age_hi=69, prevalence=0.05)])
    ok.append(eligible(c) and not eligible({**c, "vaf_threshold": None}) and not eligible({**c, "bands": c["bands"][1:]}))
    ok.append(pick_holdout([c], [], "p")[0] is c and pick_holdout([], [c], "p")[1].startswith("FALLBACK") and pick_holdout([], [], "p")[0] is None)
    print("selftest (constant = clones.py x2, A0 limits x2, size law vs simulation, planted values recovered, eligibility, hold-out choice):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    old = json.loads((ROOT / "results/unitval_chip_inputs.json").read_text())["cohorts"]
    py = ROOT / "results/unitval_chip_inputs_young.json"
    young = json.loads(py.read_text())["cohorts"] if py.exists() else []
    elig = [c for c in old if c.get("vaf_threshold") is not None and len(bands(c)) >= 4]
    prim = max(elig, key=lambda c: c.get("n_total") or 0)
    pb = bands(prim)
    ages, obs = np.array([b[2] for b in pb]), np.array([b[3] for b in pb])
    n_min = int(math.ceil(2 * prim["vaf_threshold"] * NSTEM))
    print(f"CALIBRATION cohort (as U2): {prim['name'][:40]} (n {prim.get('n_total')}, threshold {prim['vaf_threshold']}); bands " + ", ".join(f"{a:g}: {p:.4f}" for a, p in zip(ages, obs)))
    rb, racc = calibrate(ages, obs, n_min, lambda v: (lambda a: v + 0.0 * np.asarray(a, float)), SC_GRID)
    print(f"  rival constant growth: s {rb[0]:.3f}, theta {rb[1]:.3g}, max |log error| {rb[2]:.2f}; acceptable {min(racc):.3f}-{max(racc):.3f}" if racc else "  rival: no acceptable s")
    fits = {}
    for sl in (S_LATE, 0.040):
        for A0 in A0S:
            b, acc = calibrate(ages, obs, n_min, lambda v: (lambda a: sfun(a, v, sl, A0)), SE_GRID)
            fits[(sl, A0)] = (b, acc)
            flag = "" if not acc else ("; NOT IDENTIFIED (range wider than a factor 3)" if max(acc) > 3 * min(acc) else "")
            print(f"  s_late {sl:.3f} A0 {A0:g}: s_early {b[0]:.3f}, theta {b[1]:.3g}, max |log error| {b[2]:.2f} ({'accepted' if b[2] < TOL else 'NOT accepted'}); acceptable s_early " + (f"{min(acc):.3f}-{max(acc):.3f}{flag}" if acc else "empty"))
    print("  FIT FROZEN ABOVE; the hold-out cohort is read only now.")
    hold, how = pick_holdout(young, old, prim["name"])
    if hold is None:
        print("VERDICT U2b: NOT ASSESSABLE (no hold-out cohort)")
        return 0
    print(f"\nHOLD-OUT cohort {how}: {hold['name'][:60]} (PMID {hold.get('pmid')}, n {hold.get('n_total')}, threshold {hold['vaf_threshold']}, access {hold.get('access')})")
    res = {}
    for key, (b, acc) in fits.items():
        sl, A0 = key
        bs, k, le, ok = holdout_read(hold, lambda a: sfun(a, b[0], sl, A0))
        res[key] = ok
        print(f"  s_late {sl:.3f} A0 {A0:g} (s_early {b[0]:.3f}): recalibrated on {bs[k][0]}-{bs[k][1]}; log errors " + ", ".join(f"{x[0]}-{x[1]} (obs {x[3]:.4f}): {e:+.2f}" for x, e in zip(bs, le)) + f" -> under-60 bands {'pass' if ok else 'fail'}")
    bs, k, le, rok = holdout_read(hold, lambda a: rb[0] + 0.0 * np.asarray(a, float))
    print(f"  rival constant s {rb[0]:.3f}: log errors " + ", ".join(f"{x[0]}-{x[1]}: {e:+.2f}" for x, e in zip(bs, le)) + f" -> under-60 bands {'pass' if rok else 'fail'}")
    b, acc = fits[(S_LATE, A0_PRIMARY)]
    cal_ok, hold_ok = b[2] < TOL, res[(S_LATE, A0_PRIMARY)]
    if not cal_ok:
        v = "FAIL (calibration, step 2)"
    elif not hold_ok:
        v = "FAIL (hold-out shape, step 4)"
    elif rok:
        v = "NOT SEPARATED (mechanism and constant-growth rival both pass)"
    else:
        v = "SUPPORTED AND SEPARATED (mechanism passes, rival fails the hold-out)"
    print(f"\nReported only: s_early at the primary setting {b[0]:.3f} per year (sources state about 0.15 early in life, a seen and model-based number).")
    print(f"VERDICT U2b (primary: s_late {S_LATE}, A0 {A0_PRIMARY:g}; frozen rule): {v}")
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
