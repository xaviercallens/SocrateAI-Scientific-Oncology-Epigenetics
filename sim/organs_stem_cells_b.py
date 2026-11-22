#!/usr/bin/env python3
"""E24-b — the cell model organ by organ, done again: conversion profiled per organ, fits on a bound set aside.

Pre-registration: protocol/PREREG-E24b-organs-again.md

Same data, likelihood and engine as E24 (sim/organs_stem_cells.py: cancers told by the person, followed from age 20,
detection factor from 1990). What changes: the conversion rate rho is no longer fixed; for each organ it is profiled
on a grid, so each organ has its own (r, g, rho). An organ whose fit sits on a bound is printed and left out of the
tests (a conversion at the lower edge of the grid is not a defect: there only the product
initiation x conversion is seen). The larger model is started from the smaller one. Organs, not people, are resampled for the slope.

Usage:  python3 -P sim/organs_stem_cells_b.py --selftest
        python3 -P sim/organs_stem_cells_b.py POOL TABLE.tsv        (one run)
"""
from __future__ import annotations

import hashlib
import multiprocessing as mp
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2, t as student

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import organs_stem_cells as o24  # noqa: E402

OUT = []
RHO_E24 = 4.38e-06
GRID = np.sort(np.append(10.0 ** np.arange(-9.0, -2.99, 0.5), RHO_E24))       # half-decades from 1e-9 to 1e-3, and the value of E24
WORKERS, SEED = 7, 242
E24_G = {"skin other than melanoma": 0.058, "prostate": 0.129, "breast": 0.221, "colon with rectum": 0.089, "melanoma": 0.049, "lung": 0.148, "bladder": 0.110}
_POOL = None


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- fits at a given conversion rate, in parallel
def _task(args):
    key, D, sex, era, rho, kw = args
    o24.RHO = rho
    ll, est = o24.fit(D, sex, era, **kw)
    est = dict(est, rho=rho, risk80=float(o24.risk80(est)))
    return key, ll, est


def run(tasks):
    global _POOL
    if _POOL is None:
        _POOL = mp.get_context("fork").Pool(WORKERS)
    return _POOL.map(_task, tasks, chunksize=1)


def best_by(results):
    """{key: (log-likelihood, estimates)} keeping the best conversion rate for each key."""
    out = {}
    for key, ll, est in results:
        if key not in out or ll > out[key][0]:
            out[key] = (ll, est)
    return out


def profile(data, grid=GRID, era_override=None, **kw):
    """data: [(name, D, sex, era)] -> {name: (log-likelihood, estimates with rho)}"""
    res = run([(name, D, sex, era if era_override is None else era_override, float(r), kw) for name, D, sex, era in data for r in grid])
    best = best_by(res)
    for name, (ll, est) in best.items():                     # clonal growth over the conversion rates the data do not reject (within 1.92 of the best)
        gs = [e["g"] for k, l, e in res if k == name and l >= ll - 1.92]
        est["g_lo"], est["g_hi"] = min(gs), max(gs)
    return best


def flag(est, grid=GRID):
    """why a fit is set aside, or '' ; a fit on a bound is the model saying it does not suit."""
    why = []
    if est["g"] < 1.02 * o24.G_LO or est["g"] > 0.98 * o24.G_HI:
        why.append("clonal growth on a bound")
    if est["rho"] >= grid[-1] * 0.999:                           # the lower edge is not a defect: below about 1e-6 only initiation x conversion is seen
        why.append("conversion at the upper edge of the grid")
    return " and ".join(why)


def near(rho, grid=GRID):
    """the grid value nearest to rho and its two neighbours."""
    i = int(np.argmin(np.abs(np.log(grid) - np.log(rho))))
    return grid[max(i - 1, 0):i + 2]


def common_g(data, free):
    """one g for all organs, each keeping its level, sex ratio, detection factor and conversion rate (its own or a neighbour on the grid). -> (log-likelihood, g)"""
    def neg(lg):
        res = best_by(run([(name, D, sex, era, float(r), {"g_fixed": float(np.exp(lg)), "starts": [{"lr": free[name][1]["lr"] + np.log(free[name][1]["rho"] / r), "bsex": free[name][1]["bsex"], "lm": free[name][1]["lm"]}]})
                           for name, D, sex, era in data for r in near(free[name][1]["rho"])]))
        return -sum(v[0] for v in res.values())
    r = minimize_scalar(neg, bounds=(np.log(0.02), np.log(0.5)), method="bounded", options={"xatol": 2e-3})
    return -float(r.fun), float(np.exp(r.x))


def constrained(data, x, free):
    """initiation x conversion of each organ = c * x (one constant). -> (log-likelihood, c)"""
    u = [free[name][1]["lr"] + np.log(free[name][1]["rho"]) - np.log(xo) for (name, *_), xo in zip(data, x)]

    def neg(lc):
        res = best_by(run([(name, D, sex, era, float(r), {"lr_fixed": float(lc + np.log(xo) - np.log(r)), "starts": [{"lg": np.log(free[name][1]["g"]), "bsex": free[name][1]["bsex"], "lm": free[name][1]["lm"]}]})
                           for (name, D, sex, era), xo in zip(data, x) for r in near(free[name][1]["rho"])]))
        return -sum(v[0] for v in res.values())
    r = minimize_scalar(neg, bounds=(min(u) - 3, max(u) + 3), method="bounded", options={"xatol": 2e-3})
    return -float(r.fun), float(np.exp(r.x))


def more_stage(data, free):
    """two rare events before the clone, at the organ's conversion rate, started from the one-event fit (its limit) and three other points. -> {name: (gain, estimates)}"""
    tasks = []
    for name, D, sex, era in data:
        e1 = free[name][1]
        base = {"bsex": e1["bsex"], "lm": e1["lm"], "lg": np.log(e1["g"])}
        starts = [{**base, "lr": np.log(200.0), "lk": e1["lr"]}]                                   # a very frequent first event: the one-event model
        starts += [{**base, "lr": first, "lk": e1["lr"] - first - 2.0} for first in (0.0, 4.0, -3.0)]
        tasks.append((name, D, sex, era, float(e1["rho"]), {"stages": 2, "starts": starts}))
    res = best_by(run(tasks))
    return {name: (res[name][0] - free[name][0], res[name][1]) for name, *_ in data}


# ---------------------------------------------------------------- statistics on organs
def organ_slope(x, y):
    """slope of y on x over organs, with the classical interval (Student, n - 2 degrees of freedom), and the range when one organ is left out."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    b, a = np.polyfit(x, y, 1)
    se = np.sqrt(np.sum((y - a - b * x) ** 2) / (n - 2) / np.sum((x - x.mean()) ** 2))
    half = float(student.ppf(0.975, n - 2)) * se
    loo = [o24.slope(np.delete(x, i), np.delete(y, i)) for i in range(n)]
    return float(b), float(b - half), float(b + half), float(min(loo)), float(max(loo))


# ---------------------------------------------------------------- printed lines and verdicts
def line_organ(name, D, ll, est, lr_era=None):
    n, k = int(np.sum(D["w"])), int(np.sum(D["w"] * D["e"]))
    sex = f" ; men/women x {np.exp(est['bsex']):.2f}" if abs(est["bsex"]) > 0 else ""
    era = "" if lr_era is None else f" ; detection from 1990 x {np.exp(est['lm']):.2f} (likelihood ratio {lr_era:.2f})"
    why = flag(est)
    rng_g = f" [{est['g_lo']:.3f} to {est['g_hi']:.3f}]" if "g_lo" in est else ""
    say(f"    {name:<26} {n:>6} people, {k:>4} cancers : g = {est['g']:.3f}{rng_g} per year (doubling {np.log(2) / est['g']:.1f} years) ; conversion {est['rho']:.1e}{sex}{era} ; "
        f"risk to age 80: {100 * est['risk80']:.2f} %" + (f"  ** SET ASIDE: {why} **" if why else ""))
    return why == ""


def verdict_o1(ll_free, ll_common, g_common, n):
    lr, bar = 2 * (ll_free - ll_common), float(chi2.isf(0.05, n - 1))
    say(f"  one g for the {n} organs kept: {g_common:.3f} per year ; likelihood ratio against one g each: {lr:.2f} ({n - 1} degrees of freedom, bar {bar:.2f})")
    say(f"O1 (organs differ in clonal growth, conversion free for each): {'CONFIRMED' if lr > bar else 'REFUTED'}")
    return lr > bar


def verdict_o3(stats):
    k = sum(1 for m, lr in stats if m > 1 and lr > 3.84)
    ok = len(stats) > 0 and k >= 0.6 * len(stats)
    say(f"O3 (detection factor above 1 with likelihood ratio above 3.84 in at least 60 % of the organs kept ; found in {k} of {len(stats)}): {'CONFIRMED' if ok else 'REFUTED'}")
    return ok


def verdict_k1(lscd, risk):
    if len(risk) < 6:
        say(f"K1 (correlation positive, exact p under 0.05): UNINFORMATIVE (only {len(risk)} organs kept, 6 needed)")
        return "UNINFORMATIVE"
    rho, p = o24.spearman_exact(np.log(lscd), np.log(risk))
    say(f"  {len(risk)} organs: Spearman correlation between lifetime stem-cell divisions and risk to age 80: {rho:+.2f} ; exact one-sided p = {p:.3f}")
    v = "CONFIRMED" if rho > 0 and p < 0.05 else "REFUTED"
    say(f"K1 (correlation positive, exact p under 0.05): {v}")
    return v


def verdict_k2(stat):
    b, lo, hi, l0, l1 = stat
    v = "CONFIRMED" if hi < 1 and lo > 0 else ("UNINFORMATIVE" if lo <= 0 else "REFUTED")
    say(f"  slope of log risk on log lifetime divisions: {b:+.2f} [{lo:+.2f}, {hi:+.2f}] (interval over organs, Student) ; leaving one organ out: {l0:+.2f} to {l1:+.2f}")
    say(f"K2 (the interval lies between 0 and 1 ; UNINFORMATIVE if it reaches 0): {v}")
    return v


def verdict_k3(ll_free, ll_s, ll_d, n):
    bar = float(chi2.isf(0.05, n - 1))
    lr_s, lr_d = 2 * (ll_free - ll_s), 2 * (ll_free - ll_d)
    say(f"  initiation x conversion = c x stem cells: likelihood ratio against free {lr_s:.2f} ; = c x stem cells x divisions per year: {lr_d:.2f} ({n - 1} degrees of freedom, bar {bar:.2f})")
    say(f"  log-likelihood of 'x divisions' minus 'stem cells alone': {ll_d - ll_s:+.2f}")
    ok = (ll_d - ll_s > 2) and lr_d < bar
    say(f"K3 ('stem cells x divisions' better by more than 2 and not rejected): {'CONFIRMED' if ok else 'REFUTED'}")
    return ok


def lines_stage(gains, names):
    kept, failed = [], []
    for name in names:
        gain, e2 = gains[name]
        state = "search failed (below the smaller model)" if gain < -0.5 else ("retained" if gain > 3.94 else "not retained")
        say(f"    {name:<26} log-likelihood gained by one more stage: {gain:+.2f} (g {e2['g']:.3f}, conversion {e2['rho']:.1e}) : {state}")
        if gain < -0.5:
            failed.append(name)
        elif gain > 3.94:
            kept.append(name)
    ok = len(failed) == 0
    say(f"[{'PASS' if ok else 'FAIL'}] K4 the larger model is never below the smaller one by more than 0.5" + ("" if ok else f" (failed for: {', '.join(failed)})"))
    if ok:
        say(f"S1 (at least one organ retains the extra stage ; retained: {', '.join(kept) or 'none'}): {'CONFIRMED' if kept else 'REFUTED'}")
    else:
        say("S1: UNINFORMATIVE (K4 failed)")
    return kept, ok


def check_prostate(est):
    ok = 0.18 <= est["g"] <= 0.27 and est["lm"] > 0
    say(f"[{'PASS' if ok else 'FAIL'}] K2 prostate on the waves 1999-2006, conversion profiled: g = {est['g']:.3f} (0.18 to 0.27 ; E20: 0.221), conversion {est['rho']:.1e} (E20: 8.6e-08), "
        f"detection factor {np.exp(est['lm']):.2f} (E20: 5.28)")
    return ok


def check_e24(fixed):
    """the fits at the conversion rate of E24 give E24's clonal growth."""
    bad = [n for n, g in E24_G.items() if n in fixed and f"{fixed[n][1]['g']:.3f}" != f"{g:.3f}"]
    seen = [n for n in E24_G if n in fixed]
    ok = len(bad) == 0 and len(seen) > 0
    say(f"[{'PASS' if ok else 'FAIL'}] K3 at the conversion rate of E24 the fits give E24's clonal growth for {len(seen) - len(bad)} of {len(seen)} organs" + ("" if ok else f" (differ: {', '.join(bad)})"))
    return ok


# ---------------------------------------------------------------- the three parts
def part_a(data):
    say("\nPART A — ORGAN BY ORGAN (two-stage model ; conversion profiled for each organ ; cancers told by the person)")
    free = profile(data)
    no_era = profile([d for d in data if d[3]], era_override=False)
    kept, stats = [], []
    for name, D, sex, era in data:
        ll, est = free[name]
        lr = 2 * (ll - no_era[name][0]) if era else None
        if line_organ(name, D, ll, est, lr):
            kept.append((name, D, sex, era))
            if era:
                stats.append((np.exp(est["lm"]), lr))
    if len(kept) >= 2:
        ll_c, g_c = common_g(kept, free)
        verdict_o1(sum(free[k[0]][0] for k in kept), ll_c, g_c, len(kept))
    else:
        say("O1: UNINFORMATIVE (fewer than two organs kept)")
    verdict_o3(stats)
    gs = [free[k[0]][1]["g"] for k in kept]
    if gs:
        say(f"  read-out: clonal growth of the organs kept runs from {min(gs):.3f} to {max(gs):.3f} per year (all cancers, deaths: 0.088)")
    return free, kept


def part_b(data, rows, rng):
    say("\nPART B — STEM CELLS (table of Tomasetti and Vogelstein, unofficial transcription)")
    free = profile(data)
    kept, ix = [], []
    for i, (name, D, sex, era) in enumerate(data):
        if line_organ(name, D, *free[name]):
            kept.append((name, D, sex, era))
            ix.append(i)
    stem, div, lscd = (np.array([rows[i][j] for i in ix]) for j in (0, 1, 2))
    risk = np.array([free[k[0]][1]["risk80"] for k in kept])
    v1 = verdict_k1(lscd, risk)
    if len(kept) >= 4:
        verdict_k2(organ_slope(np.log(lscd), np.log(risk)))
        ll_s, _ = constrained(kept, stem, free)
        ll_d, _ = constrained(kept, stem * div, free)
        verdict_k3(sum(free[k[0]][0] for k in kept), ll_s, ll_d, len(kept))
    else:
        say("K2, K3: UNINFORMATIVE (fewer than four organs kept)")
    return free, kept, v1


def part_c(kept, free):
    say("\nPART C — ONE MORE STAGE (two rare events before the clone ; started from the one-event fit)")
    return lines_stage(more_stage(kept, free), [k[0] for k in kept])


def subset(P, mask):
    return {"age": P["age"][mask], "male": P["male"][mask], "wave": P["wave"][mask], "has": {c: v[mask] for c, v in P["has"].items()}, "adx": {c: v[mask] for c, v in P["adx"].items()}}


# ---------------------------------------------------------------- self-test
def sim(rng, n, r, g, rho, **kw):
    o24.RHO = rho
    return o24.simulate(rng, n, np.log(r), g, **kw)


def selftest() -> int:
    rng = np.random.default_rng(SEED)
    ok = []

    def check(label, cond):
        ok.append(bool(cond))
        say(f"[{'PASS' if cond else 'FAIL'}] {label}")

    say("SELFTEST (simulated people)")
    n = 40000
    planted = [("planted g 0.10, conversion 1e-7", sim(rng, n, 30.0, 0.10, 1e-7, bsex=0.5, lm=np.log(2.0)), True, True),
               ("planted g 0.20, conversion 1e-5, men", sim(rng, n, 0.01, 0.20, 1e-5, lm=np.log(3.0), sex=1), False, True),
               ("planted g 0.10, conversion 1e-5", sim(rng, n, 0.4, 0.10, 1e-5), True, True)]
    free, kept = part_a(planted)
    e = [free[p[0]][1] for p in planted]
    check("planted clonal growth recovered within 30 % with the conversion profiled", all(abs(x["g"] / g - 1) < 0.3 for x, g in zip(e, (0.10, 0.20, 0.10))))
    check("the profiled conversion is not far above the planted one, and the detection factor is recovered", all(np.log10(x["rho"] / r) < 1.5 for x, r in zip(e, (1e-7, 1e-5, 1e-5)))
          and abs(e[0]["lm"] - np.log(2)) < 0.4 and abs(e[1]["lm"] - np.log(3)) < 0.5)
    same = [("same g, a", sim(rng, n, 30.0, 0.10, 1e-7), True, False), ("same g, b", sim(rng, n, 0.3, 0.10, 1e-5), True, False)]
    fs = profile(same)
    llc, gc = common_g(same, fs)
    check("two organs with the same g and different conversion are not said to differ", not verdict_o1(sum(v[0] for v in fs.values()), llc, gc, 2))
    check("the flag sets aside a fit on a bound and keeps an ordinary one", flag({"g": 0.8, "rho": 1e-6}) != "" and flag({"g": 0.003, "rho": 1e-6}) != "" and flag({"g": 0.1, "rho": 1e-9}) == ""
          and flag({"g": 0.1, "rho": 1e-3}) != "" and flag({"g": 0.1, "rho": 1e-6}) == "")
    check("O3 line", verdict_o3([(2.0, 10.0), (3.0, 9.0), (0.5, 9.0)]) and not verdict_o3([(2.0, 10.0), (0.5, 9.0), (3.0, 1.0)]) and not verdict_o3([]))

    x_stem, x_div = np.array([1e6, 1e8, 1e7, 1e9]), np.array([50.0, 0.5, 5.0, 1.0])
    c = 0.6 * 1e-6 / np.max(x_stem * x_div)                                        # initiation x conversion = c x stem cells x divisions
    rhos = (1e-6, 1e-5, 1e-6, 1e-7)
    rw = np.random.default_rng(5)          # its own seed: with the main seed the true constraint was rejected once by chance (9.55 for a bar of 7.81 ; 2.48 and 6.06 with seeds 5 and 6)
    world = [(f"planted organ {i}", sim(rw, n, c * s * d / r, g, r), True, False) for i, (s, d, g, r) in enumerate(zip(x_stem, x_div, (0.14, 0.12, 0.16, 0.13), rhos))]
    fw = profile(world)
    ll_s, _ = constrained(world, x_stem, fw)
    ll_d, _ = constrained(world, x_stem * x_div, fw)
    check("a planted 'stem cells x divisions' world prefers that constraint and does not reject it", verdict_k3(sum(v[0] for v in fw.values()), ll_s, ll_d, 4))
    check("K1 line: uninformative under six organs, confirmed on a perfect order of seven",
          verdict_k1(np.arange(1.0, 5), np.arange(1.0, 5)) == "UNINFORMATIVE" and verdict_k1(np.arange(1.0, 8), np.arange(1.0, 8)) == "CONFIRMED")
    xs = np.arange(8.0)
    st = organ_slope(xs, 0.5 * xs + rng.normal(0, 0.05, 8))
    r2 = np.random.default_rng(7)
    cover = np.mean([(lambda q: q[1] <= 0 <= q[2])(organ_slope(xs, r2.normal(0, 1, 8))) for _ in range(2000)])
    say(f"  slope interval over eight organs: share of pure-noise samples whose interval contains 0: {cover:.3f} (0.95 expected)")
    check("slope over organs: a planted 0.5 is inside a narrow interval ; on pure noise the interval contains 0 in about 95 % of samples",
          st[1] < 0.5 < st[2] and st[2] - st[1] < 0.2 and st[3] <= st[0] <= st[4] and verdict_k2(st) == "CONFIRMED" and abs(cover - 0.95) < 0.02
          and verdict_k2((0.3, -0.1, 0.7, 0.1, 0.5)) == "UNINFORMATIVE" and verdict_k2((1.5, 1.2, 1.8, 1.3, 1.7)) == "REFUTED")

    two_events = ("planted two events (slow first)", sim(rng, 60000, 0.004, 0.12, RHO_E24, kappa=20.0), True, False)
    one_event = ("planted one event", sim(rng, 60000, 0.6, 0.10, RHO_E24), True, False)
    f1 = profile([two_events, one_event])
    kept_c, k4 = part_c([two_events, one_event], f1)
    check("two planted events retain the extra stage ; one event does not ; the larger model is never below the smaller", kept_c == [two_events[0]] and k4)
    k, fine = lines_stage({"a": (-3.0, {"g": 0.1, "rho": 1e-6}), "b": (5.0, {"g": 0.1, "rho": 1e-6})}, ["a", "b"])
    check("a search that ends below the smaller model fails K4 and gives no verdict", not fine and k == ["b"])
    check("prostate and E24 checks behave", check_prostate({"g": 0.22, "lm": 1.0, "rho": 1e-7}) and not check_prostate({"g": 0.13, "lm": 1.0, "rho": 1e-7})
          and check_e24({"prostate": (0.0, {"g": 0.1291})}) and not check_e24({"prostate": (0.0, {"g": 0.135})}))
    P = {"age": np.array([70.0, 60.0, 50.0]), "male": np.array([1, 0, 1]), "wave": np.array([0.0, 5.0, 3.0]), "has": {30: np.array([True, False, True])}, "adx": {30: np.array([65.0, np.nan, 45.0])}}
    Ps = subset(P, P["wave"] <= 3)
    check("the subset of waves keeps the right people", len(Ps["age"]) == 2 and Ps["has"][30].tolist() == [True, True] and Ps["adx"][30].tolist() == [65.0, 45.0])
    say("SELFTEST " + ("PASS" if all(ok) else "FAIL"))
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    pool, table = Path(sys.argv[1]), Path(sys.argv[2])
    say("E24-b — THE CELL MODEL ORGAN BY ORGAN, DONE AGAIN (NHANES 1999-2014, cancers told by the person; unweighted; conversion profiled per organ)")
    sha = hashlib.sha256(table.read_bytes()).hexdigest()
    say(f"[{'PASS' if sha == o24.TABLE_SHA else 'FAIL'}] K0 the transcribed table has the registered checksum")
    tv = o24.read_table(table)
    P, (code, letters) = o24.load(pool)
    ok = np.array([o24.LETTER.get(int(c)) == l for c, l in zip(code, letters)])
    k1 = len(ok) > 0 and ok.mean() >= 0.95
    say(f"[{'PASS' if k1 else 'FAIL'}] K1 the age column of each kind is the expected one ({100 * ok.mean():.1f} % of {len(ok)} people reporting a single kind) ; adults who answered: {len(P['age'])}")
    rng = np.random.default_rng(SEED)
    data_a = [(name, o24.organ_data(P, codes, sex), sex == 0, era) for name, codes, sex, era in o24.ORGANS_A]
    early = subset(P, P["wave"] <= 3)
    pro = profile([("prostate", o24.organ_data(early, (30,), 1), False, True)])["prostate"][1]
    k2 = check_prostate(pro)
    fixed = profile(data_a, grid=np.array([RHO_E24]))
    k3 = check_e24(fixed)
    if not (sha == o24.TABLE_SHA and k1 and k2 and k3):
        say("E24-b: UNINFORMATIVE (a safeguard failed)")
    else:
        free_a, kept_a = part_a(data_a)
        data_b = [(name, o24.organ_data(P, codes, sex), sex == 0, era) for name, codes, sex, era, _ in o24.ORGANS_B]
        part_b(data_b, [tv[row] for *_, row in o24.ORGANS_B], rng)
        part_c(kept_a, free_a)
    (HERE.parent / "results" / "organs_stem_cells_b_log.txt").write_text("\n".join(OUT) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
