#!/usr/bin/env python3
"""Unit U2 (plan and rule: results/unitval_plan.md, frozen in commit 16809a4 before any data was retrieved).
The birth-death clone equation of cellmodel/clones.py against the prevalence of clonal haematopoiesis by age band.

    python3 -P sim/unitval_chip.py --selftest
    python3 -P sim/unitval_chip.py            # reads results/unitval_chip_inputs.json, prints the log

Implementation notes written before the data were read (not in the plan, listed as forking paths): a band with zero observed prevalence cannot enter a
log error and is listed and left out; bands with age_lo under 18 are left out (adult bands); midpoint = (age_lo + age_hi) / 2.
"""
import json, math, sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "cellmodel"))
import clones

MEASURED = (0.069, 0.040)          # C-042
MEAS_INTERVAL = (0.033, 0.076)
TOL = 0.69
SGRID = np.round(np.arange(0.02, 0.4001, 0.005), 3)


def integral(age, s, alpha, n_min):
    """expected clones per unit theta"""
    return float(clones.expected_clones(np.asarray(age, float), 1.0, alpha, alpha - s, min_cells=n_min, points=4000))


def pred(ages, theta, s, alpha, n_min):
    return np.array([1.0 - math.exp(-theta * integral(a, s, alpha, n_min)) for a in ages])


def logerr(p, obs):
    return np.log(np.maximum(p, 1e-300)) - np.log(obs)


def test_a(ages, obs, s, alpha, n_min):
    k = int(np.argmin(np.abs(ages - 65.0))) if not any(lo <= 65 <= hi for lo, hi in BANDS) else next(i for i, (lo, hi) in enumerate(BANDS) if lo <= 65 <= hi)
    I = integral(ages[k], s, alpha, n_min)
    if I <= 0:
        return k, float("nan"), np.full(len(ages), -np.inf)
    theta = -math.log(1 - obs[k]) / I
    return k, theta, logerr(pred(ages, theta, s, alpha, n_min), obs)


def best_theta(ages, obs, s, alpha, n_min):
    Is = np.array([integral(a, s, alpha, n_min) for a in ages])
    if np.any(Is <= 0):
        return float("nan"), float("inf")
    f = lambda lt: float(np.max(np.abs(logerr(1.0 - np.exp(-math.exp(lt) * Is), obs))))
    r = minimize_scalar(f, bounds=(-40.0, 15.0), method="bounded", options={"xatol": 1e-7})
    return math.exp(r.x), float(r.fun)


def test_b(ages, obs, alpha, n_min):
    rows = [(s,) + best_theta(ages, obs, s, alpha, n_min) for s in SGRID]
    acc = [s for s, th, e in rows if e < TOL]
    sb = min(rows, key=lambda r: r[2])
    return rows, acc, sb


BANDS = []


def bands_of(cohort):
    global BANDS
    keep, dropped = [], []
    for b in cohort["bands"]:
        hi = b["age_hi"] if b["age_hi"] is not None else b["age_lo"] + 10
        mid = (b["age_lo"] + b["age_hi"]) / 2 if b["age_hi"] is not None else b["age_lo"] + 5
        if b["age_lo"] < 18 or not b["prevalence"] or b["prevalence"] <= 0:
            dropped.append(b)
            continue
        keep.append((b["age_lo"], hi, mid, b["prevalence"]))
    keep.sort()
    BANDS = [(k[0], k[1]) for k in keep]
    return np.array([k[2] for k in keep]), np.array([k[3] for k in keep]), dropped


def run(cohort, N, alpha, vaf, label, verbose=True):
    ages, obs, dropped = bands_of(cohort)
    n_min = int(math.ceil(2 * vaf * N))
    out = {}
    a_pass = False
    for s in MEASURED:
        k, theta, le = test_a(ages, obs, s, alpha, n_min)
        hold = np.delete(le, k)
        ok = bool(np.all(np.abs(hold) < TOL))
        a_pass |= ok
        if verbose:
            print(f"  [{label}] Test A s {s:.3f}: calibrated on band {BANDS[k]} theta {theta:.3g}; hold-out log errors " + ", ".join(f"{BANDS[i][0]}-{BANDS[i][1]}: {le[i]:+.2f}" for i in range(len(ages)) if i != k) + f" -> {'passes' if ok else 'fails'}")
    rows, acc, sb = test_b(ages, obs, alpha, n_min)
    meets = any(MEAS_INTERVAL[0] <= s <= MEAS_INTERVAL[1] for s in acc)
    if verbose:
        print(f"  [{label}] Test B: best s {sb[0]:.3f} (theta {sb[1]:.3g}, max |log error| {sb[2]:.2f}); acceptable set " + (f"{min(acc):.3f} to {max(acc):.3f} ({len(acc)} grid values)" if acc else "empty") + f"; meets measured 0.033-0.076: {meets}")
    verdict = "PASS" if a_pass else ("FAIL (form holds, parameter differs)" if acc else "FAIL (form)")
    return dict(a_pass=a_pass, acc=acc, best=sb, verdict=verdict, n_bands=len(ages), dropped=dropped)


def selftest():
    global BANDS
    ok = []
    ages = np.array([45.0, 55.0, 65.0, 75.0, 85.0])
    BANDS = [(40, 49), (50, 59), (60, 69), (70, 79), (80, 89)]
    n_min, alpha = 200, 1.0
    truth = pred(ages, 2e-3, 0.15, alpha, n_min)
    ok.append(bool(np.all(np.diff(truth) > 0)))
    rows, acc, sb = test_b(ages, truth, alpha, n_min)
    ok.append(abs(sb[0] - 0.15) < 0.0051 and abs(sb[1] / 2e-3 - 1) < 0.05 and sb[2] < 1e-3)
    k, theta, le = test_a(ages, truth, 0.15, alpha, n_min)
    ok.append(abs(theta / 2e-3 - 1) < 1e-6 and float(np.max(np.abs(le))) < 1e-6)
    ratio = lambda s: integral(85.0, s, alpha, n_min) / integral(45.0, s, alpha, n_min)
    ok.append(ratio(0.05) > ratio(0.15) > ratio(0.30))
    k, theta, le = test_a(ages, truth, 0.04, alpha, n_min)                      # wrong growth must fail the hold-out
    ok.append(not bool(np.all(np.abs(np.delete(le, k)) < TOL)))
    rng = np.random.default_rng(1)
    sizes = clones.simulate_clone(rng, 10.0, 1.0, 0.8, 20000)
    ok.append(abs(float(np.mean(sizes >= 5)) - float(clones.prob_size_at_least(5, 10.0, 1.0, 0.8))) < 0.01)
    print("selftest (monotone, planted s and theta recovered, calibration exact, flatter with larger s, wrong growth fails, formula agrees with simulation):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    d = json.loads((ROOT / "results/unitval_chip_inputs.json").read_text())
    elig = [c for c in d["cohorts"] if c.get("vaf_threshold") is not None and sum(1 for b in c["bands"] if b["age_lo"] >= 18 and b.get("prevalence")) >= 4]
    if not elig:
        print("VERDICT U2: NOT ASSESSABLE (no cohort with at least 4 adult bands and a stated threshold)")
        return 0
    prim = max(elig, key=lambda c: c.get("n_total") or 0)
    print(f"U2 primary cohort: {prim['name']} (PMID {prim.get('pmid')}, n {prim.get('n_total')}, VAF threshold {prim['vaf_threshold']}, access {prim.get('access')})")
    ages, obs, dropped = bands_of(prim)
    print("  bands (midpoint: prevalence): " + ", ".join(f"{a:g}: {p:.4f}" for a, p in zip(ages, obs)) + (f"; left out: {[(b['age_lo'], b['age_hi']) for b in dropped]}" if dropped else ""))
    res = run(prim, 100000, 1.0, prim["vaf_threshold"], "primary")
    print("\nSENSITIVITY (reported, does not change the verdict)")
    for N in (25000, 200000):
        r = run(prim, N, 1.0, prim["vaf_threshold"], f"N {N}", verbose=False); print(f"  N {N}: {r['verdict']}; best s {r['best'][0]:.3f}; acceptable {('%.3f-%.3f' % (min(r['acc']), max(r['acc']))) if r['acc'] else 'empty'}")
    for al in (0.5, 2.0):
        r = run(prim, 100000, al, prim["vaf_threshold"], f"alpha {al}", verbose=False); print(f"  alpha {al}: {r['verdict']}; best s {r['best'][0]:.3f}; acceptable {('%.3f-%.3f' % (min(r['acc']), max(r['acc']))) if r['acc'] else 'empty'}")
    for v in (0.01, 0.05):
        r = run(prim, 100000, 1.0, v, f"VAF {v}", verbose=False); print(f"  VAF {v}: {r['verdict']}; best s {r['best'][0]:.3f}; acceptable {('%.3f-%.3f' % (min(r['acc']), max(r['acc']))) if r['acc'] else 'empty'}")
    for c in d["cohorts"]:
        if c is prim or sum(1 for b in c["bands"] if b["age_lo"] >= 18 and b.get("prevalence")) < 3:
            continue
        v = c.get("vaf_threshold") or 0.02
        r = run(c, 100000, 1.0, v, c["name"], verbose=False); print(f"  cohort {c['name']} (n {c.get('n_total')}, VAF {v}{' assumed' if c.get('vaf_threshold') is None else ''}, {r['n_bands']} bands): {r['verdict']}; best s {r['best'][0]:.3f} (max |log error| {r['best'][2]:.2f}); acceptable {('%.3f-%.3f' % (min(r['acc']), max(r['acc']))) if r['acc'] else 'empty'}")
    print(f"\nVERDICT U2 (primary setting, frozen rule): {res['verdict']}" + (f"; implied s {min(res['acc']):.3f} to {max(res['acc']):.3f}, best {res['best'][0]:.3f}, against measured 0.033 to 0.076" if res['acc'] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(0 if selftest() else 1) if "--selftest" in sys.argv else sys.exit(main())
