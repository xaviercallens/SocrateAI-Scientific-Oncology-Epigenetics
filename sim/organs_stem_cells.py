#!/usr/bin/env python3
"""E24 — the cell model organ by organ; stem-cell numbers of Tomasetti and Vogelstein; one more stage
(protocol/PREREG-E24-organs-stem-cells-stages.md)

    python3 -P sim/organs_stem_cells.py --selftest
    python3 -P sim/organs_stem_cells.py POOL_DIR TABLE.tsv

Cancers told by the person, read backwards (as in E19), each adult followed from age 20 to diagnosis or examination. Engines: cellmodel/clonal_expansion.py and
cellmodel/multistage.py. rho is fixed (only r * rho and g can be learnt from ages), so r has no meaning alone.
Unweighted. A constraint that fits is not a mechanism shown. Not a tool for a person.
"""
from __future__ import annotations

import hashlib
import itertools
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize, minimize_scalar

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "cellmodel"))
import clonal_expansion as two  # noqa: E402
import multistage  # noqa: E402

RHO, LAG, ENTRY, SEED, N_BOOT = 4.38e-06, 5.0, 20.0, 24, 300
TABLE_SHA = "fbcd0cc033f364656a494d03ca35f56c8e20ee98cb650a04e8049f58455e98b5"
LETTER = dict(zip(range(10, 40), list("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + ["AA", "BB", "CC", "DD"]))
# name, codes, sex (0 both, 1 men, 2 women), detection factor free
ORGANS_A = [("skin other than melanoma", (32,), 0, True), ("prostate", (30,), 1, True), ("breast", (14,), 2, True),
            ("colon with rectum", (16, 31), 0, True), ("cervix", (15,), 2, True), ("melanoma", (25,), 0, True),
            ("uterus", (38,), 2, True), ("lung", (23,), 0, True), ("bladder", (10,), 0, True), ("ovary", (28,), 2, True)]
ORGANS_B = [("colon with rectum", (16, 31), 0, True, "Colorectal"), ("melanoma", (25,), 0, True, "Melanoma"),
            ("skin other than melanoma", (32,), 0, True, "BCC"), ("lung", (23,), 0, True, "Lung_adenocarcinoma_(nonsmokers)"),
            ("thyroid", (37,), 0, False, "Thyroid_papillary/follicular_carcinoma"),
            ("mouth with larynx", (26, 20), 0, False, "Head_neck_squamous_cell_carcinoma"),
            ("leukaemia", (21,), 0, False, "ALL"), ("liver", (22,), 0, False, "Hepatocellular_carcinoma")]
SURVIVABLE = ("colon with rectum", "melanoma", "skin other than melanoma", "thyroid")
G_LO, G_HI = 0.003, 0.8


# ---------------------------------------------------------------- likelihood

def unit_curves(D, g, kappa=None):
    """Cumulative hazard and hazard for r = 1 (or first rate 1), at each person's ages; computed on distinct ages only."""
    tc = np.clip(np.minimum(D["t"], D["c90"]), 0.0, None)
    ec = np.clip(np.minimum(ENTRY, D["c90"]), 0.0, None)                 # entry at 20: diagnoses before 20 are not counted
    U, inv = np.unique(np.concatenate([D["t"], tc, ec, [ENTRY]]), return_inverse=True)
    if kappa is None:
        H = two.cumulative_hazard(U, 1.0, g, RHO, lag=LAG)
        h = two.hazard(U, 1.0, g, RHO, lag=LAG)
    else:
        H = multistage.cumulative_hazard(U, [1.0, kappa], g, RHO, lag=LAG, steps_per_year=4)
        h = multistage.hazard(U, [1.0, kappa], g, RHO, lag=LAG, steps_per_year=4)
    n = len(D["t"])
    return H[inv[:n]], H[inv[n:2 * n]], h[inv[:n]], H[inv[2 * n:3 * n]], H[inv[-1]]


def loglik(D, lr, g, bsex=0.0, lm=0.0, kappa=None):
    if not (G_LO < g < G_HI) or abs(bsex) > 5 or abs(lm) > 4 or not (-45 < lr < 15) or (kappa is not None and not (1e-12 < kappa < 1e3)):
        return -1e12
    Ht, Hc, h, Hec, He = unit_curves(D, g, kappa)
    f = np.exp(lr + bsex * (D["male"] - 0.5))
    M = np.exp(lm)
    H = f * ((Hc + M * (Ht - Hc)) - (Hec + M * (He - Hec)))              # from age 20 to diagnosis or examination
    rate = np.maximum(f * h * np.where(D["t"] >= D["c90"], M, 1.0), 1e-300)
    v = float(np.sum(D["w"] * (D["e"] * np.log(rate) - H)))
    return v if np.isfinite(v) else -1e12


def fit(D, sex=True, era=True, stages=1, lr_fixed=None, g_fixed=None, starts=None):
    """Maximum likelihood. Returns (log-likelihood, dict of estimates)."""
    names = ([] if lr_fixed is not None else ["lr"]) + ([] if g_fixed is not None else ["lg"]) + (["bsex"] if sex else []) + (["lm"] if era else []) + (["lk"] if stages == 2 else [])

    def unpack(v):
        p = dict(zip(names, v))
        return (lr_fixed if lr_fixed is not None else p["lr"], g_fixed if g_fixed is not None else np.exp(p["lg"]), p.get("bsex", 0.0), p.get("lm", 0.0),
                np.exp(p["lk"]) if stages == 2 else None)

    def f(v):
        return -loglik(D, *unpack(v))

    if starts is None:
        cases = max(float(np.sum(D["w"] * D["e"])), 1.0)
        starts = []
        for g0 in (0.08, 0.2):
            base = {"lg": np.log(g0), "bsex": 0.0, "lm": 0.0}
            u0 = unit_curves(D, g0)
            H1 = np.sum(D["w"] * (u0[0] - u0[4]))
            lr0 = np.log(cases / max(H1, 1e-300))
            if stages == 1:
                starts.append({**base, "lr": lr0})
            else:
                for first in (0.0, 4.0, -3.0):
                    starts.append({**base, "lr": first, "lk": lr0 - first - 2.0})
    best = None
    for s in starts:
        x0 = np.array([s[k] for k in names], float)
        r = minimize(f, x0, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-5, "maxiter": 4000, "maxfev": 4000})
        r = minimize(f, r.x, method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-6, "maxiter": 4000, "maxfev": 4000})
        if best is None or r.fun < best.fun:
            best = r
    lr, g, bsex, lm, kappa = unpack(best.x)
    return -best.fun, {"lr": lr, "g": g, "bsex": bsex, "lm": lm, "kappa": kappa, "start": dict(zip(names, best.x))}


def risk80(est):
    """Cumulative risk to age 80, average of the sexes, with the detection factor."""
    H = float(two.cumulative_hazard(80.0, 1.0, est["g"], RHO, lag=LAG))
    return 1.0 - np.exp(-np.exp(est["lr"] + est["lm"]) * H)


def common_g(datasets):
    """One g for all organs (level, sex and detection still free for each). Returns (log-likelihood, g)."""
    def neg(lg):
        return -sum(fit(D, sex, era, g_fixed=float(np.exp(lg)), starts=[{"lr": e["lr"], "bsex": e["bsex"], "lm": e["lm"]}])[0] for D, sex, era, e in datasets)
    r = minimize_scalar(neg, bounds=(np.log(0.02), np.log(0.5)), method="bounded", options={"xatol": 1e-3})
    return -r.fun, float(np.exp(r.x))


def constrained(datasets, x):
    """r of each organ = c * x (one constant c); g, sex and detection free. Returns (log-likelihood, c)."""
    def neg(lc):
        return -sum(fit(D, sex, era, lr_fixed=float(lc + np.log(xo)), starts=[{"lg": np.log(g0), "bsex": 0.0, "lm": 0.0} for g0 in (0.05, 0.12, 0.25)])[0]
                    for (D, sex, era, _), xo in zip(datasets, x))
    lo = min(e["lr"] - np.log(xo) for (_, _, _, e), xo in zip(datasets, x)) - 6
    hi = max(e["lr"] - np.log(xo) for (_, _, _, e), xo in zip(datasets, x)) + 6
    r = minimize_scalar(neg, bounds=(lo, hi), method="bounded", options={"xatol": 1e-2})
    return -r.fun, float(np.exp(r.x))


# ---------------------------------------------------------------- statistics

def spearman(a, b):
    ra, rb = np.argsort(np.argsort(a)).astype(float), np.argsort(np.argsort(b)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


def spearman_exact(a, b):
    """Spearman correlation and the exact one-sided share of orderings that do at least as well."""
    obs = spearman(a, b)
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    count = total = 0
    for perm in itertools.permutations(range(len(a))):
        total += 1
        count += np.corrcoef(ra, rb[list(perm)])[0, 1] >= obs - 1e-12
    return obs, count / total


def slope(x, y):
    return float(np.polyfit(x, y, 1)[0])


# ---------------------------------------------------------------- printed lines

def line_organ(name, D, ll, est, lr_era=None):
    n, k = int(np.sum(D["w"])), int(np.sum(D["w"] * D["e"]))
    sex = f" ; men/women x {np.exp(est['bsex']):.2f}" if abs(est["bsex"]) > 0 else ""
    era = "" if lr_era is None else f" ; detection from 1990 x {np.exp(est['lm']):.2f} (likelihood ratio {lr_era:.2f})"
    print(f"    {name:<26} {n:>6} people, {k:>4} cancers : g = {est['g']:.3f} per year (doubling {np.log(2) / est['g']:.1f} years){sex}{era} ; risk to age 80: {100 * risk80(est):.2f} %")


def verdict_O1(ll_free, ll_common, g_common, df):
    lr = 2 * (ll_free - ll_common)
    crit = {9: 16.92, 1: 3.84, 2: 5.99, 3: 7.81}[df]
    print(f"  one g for all organs: {g_common:.3f} per year ; likelihood ratio against one g each: {lr:.2f} ({df} degrees of freedom, bar {crit})")
    print(f"O1 (organs differ in clonal growth): {'CONFIRMED' if lr > crit else 'REFUTED'}")
    return lr > crit


def verdict_O2(gs, ref=0.088):
    lo, hi = min(gs), max(gs)
    print(f"O2 (the all-cancer g, {ref}, lies between the smallest and largest organ g, {lo:.3f} and {hi:.3f}): {'CONFIRMED' if lo <= ref <= hi else 'REFUTED'}")
    return lo <= ref <= hi


def verdict_O3(era_stats, need=6):
    k = sum(1 for m, lr in era_stats if m > 1 and lr > 3.84)
    print(f"O3 (detection factor above 1 with likelihood ratio above 3.84 in at least {need} organs; found in {k} of {len(era_stats)}): {'CONFIRMED' if k >= need else 'REFUTED'}")
    return k >= need


def verdict_K1(names, lscd, risk):
    rho, p = spearman_exact(np.log(lscd), np.log(risk))
    print(f"  {len(names)} organs: Spearman correlation between lifetime stem-cell divisions and risk to age 80: {rho:+.2f} ; exact one-sided p = {p:.3f}")
    print(f"K1 (correlation positive, p under 0.05): {'CONFIRMED' if rho > 0 and p < 0.05 else 'REFUTED'}")
    return rho, p


def verdict_K2(b, boot):
    lo, hi = np.percentile(boot, [2.5, 97.5])
    v = "CONFIRMED" if hi < 1 else ("UNINFORMATIVE" if lo <= 0 and hi >= 1 else "REFUTED")
    print(f"  slope of log risk on log lifetime divisions: {b:+.2f} [{lo:+.2f}, {hi:+.2f}] ({len(boot)} resamples of people)")
    print(f"K2 (interval below 1 ; UNINFORMATIVE if it contains 0 and 1): {v}")
    return v


def verdict_K3(ll_free, ll_S, ll_D, df):
    crit = {7: 14.07, 3: 7.81, 2: 5.99}[df]
    lrS, lrD = 2 * (ll_free - ll_S), 2 * (ll_free - ll_D)
    print(f"  r = c x stem cells: likelihood ratio against free r {lrS:.2f} ; r = c x stem cells x divisions per year: {lrD:.2f} ({df} degrees of freedom, bar {crit})")
    print(f"  log-likelihood of 'x divisions' minus 'stem cells alone': {ll_D - ll_S:+.2f}")
    ok = (ll_D - ll_S > 2) and lrD < crit
    print(f"K3 ('stem cells x divisions' better by more than 2 and not rejected): {'CONFIRMED' if ok else 'REFUTED'}")
    return ok


def line_stage(name, gain, est2):
    print(f"    {name:<26} log-likelihood gained by one more stage: {gain:+.2f} (g {est2['g']:.3f}) : {'retained' if gain > 3.94 else 'not retained'}")
    return gain > 3.94


def verdict_S1(kept):
    print(f"S1 (no organ retains the extra stage ; retained in {sum(kept)} of {len(kept)}): {'CONFIRMED' if not any(kept) else 'REFUTED'}")
    return not any(kept)


def mapping_check(single_code, filled_letter):
    """Among people reporting one kind, share whose filled age column is the expected one."""
    ok = np.array([LETTER.get(int(c)) == l for c, l in zip(single_code, filled_letter)])
    share = float(ok.mean()) if len(ok) else 0.0
    print(f"[{'PASS' if share >= 0.95 else 'FAIL'}] K1 the age column of each kind is the expected one ({100 * share:.1f} % of {len(ok)} people reporting a single kind)")
    return share >= 0.95


def check_prostate(est):
    ok = 0.18 <= est["g"] <= 0.27 and est["lm"] > 0
    print(f"[{'PASS' if ok else 'FAIL'}] K2 prostate: g = {est['g']:.3f} (0.18 to 0.27 expected), detection factor {np.exp(est['lm']):.2f} (above 1 expected)")
    return ok


# ---------------------------------------------------------------- the three parts

def part_a(data):
    print("\nPART A — ORGAN BY ORGAN (two-stage model ; rho fixed ; cancers told by the person)")
    fits, era_stats = [], []
    for name, D, sex, era in data:
        ll, est = fit(D, sex, era)
        ll0, _ = fit(D, sex, False)
        line_organ(name, D, ll, est, 2 * (ll - ll0))
        fits.append((name, D, sex, era, ll, est))
        era_stats.append((np.exp(est["lm"]), 2 * (ll - ll0)))
    ll_c, g_c = common_g([(D, sex, era, est) for _, D, sex, era, _, est in fits])
    verdict_O1(sum(f[4] for f in fits), ll_c, g_c, len(fits) - 1)
    verdict_O2([f[5]["g"] for f in fits])
    verdict_O3(era_stats, need=6 if len(fits) == 10 else max(1, len(fits) // 2))
    return fits


def part_b(data, lscd, stem, div, people_n, rng, n_boot=N_BOOT):
    print("\nPART B — STEM CELLS (table of Tomasetti and Vogelstein, unofficial transcription)")
    fits = []
    for name, D, sex, era in data:
        ll, est = fit(D, sex, era)
        line_organ(name, D, ll, est)
        fits.append((name, D, sex, era, ll, est))
    names = [f[0] for f in fits]
    risk = np.array([risk80(f[5]) for f in fits])
    verdict_K1(names, lscd, risk)
    b = slope(np.log(lscd), np.log(risk))
    boot = []
    for _ in range(n_boot):
        counts = np.bincount(rng.integers(people_n, size=people_n), minlength=people_n).astype(float)
        rb = []
        for _, D, sex, era, _, est in fits:
            Db = {**D, "w": counts[D["person"]]}
            rb.append(risk80(fit(Db, sex, era, starts=[est["start"]])[1]))
        boot.append(slope(np.log(lscd), np.log(np.maximum(rb, 1e-12))))
    verdict_K2(b, np.array(boot))
    sets = [(D, sex, era, est) for _, D, sex, era, _, est in fits]
    ll_S, _ = constrained(sets, stem)
    ll_D, _ = constrained(sets, stem * div)
    verdict_K3(sum(f[4] for f in fits), ll_S, ll_D, len(fits) - 1)
    keep = [i for i, n in enumerate(names) if n in SURVIVABLE]
    if len(keep) >= 3:
        print(f"  read-out, the {len(keep)} organs where people usually survive: Spearman {spearman(np.log(lscd[keep]), np.log(risk[keep])):+.2f} ; slope {slope(np.log(lscd[keep]), np.log(risk[keep])):+.2f}")
    return fits


def part_c(fits_a):
    print("\nPART C — ONE MORE STAGE (two rare events before the clone ; models not nested, comparison indicative)")
    kept = []
    for name, D, sex, era, ll1, est1 in fits_a:
        ll2, est2 = fit(D, sex, era, stages=2)
        kept.append(line_stage(name, ll2 - ll1, est2))
    verdict_S1(kept)
    return kept


# ---------------------------------------------------------------- data

def organ_data(P, codes, sex):
    """P: person table (dict of arrays: age, male, wave, kinds = set of codes per person, adx = dict code -> age at diagnosis)."""
    told = np.zeros(len(P["age"]), bool)
    adx = np.full(len(P["age"]), np.nan)
    for c in codes:
        has = P["has"][c]
        told |= has
        adx = np.fmin(adx, np.where(has, P["adx"][c], np.nan))
    usable = told & (adx >= 20) & (adx <= P["age"])
    keep = (~told | usable) & ((sex == 0) | (P["male"] == (1 if sex == 1 else 0)))
    age = P["age"][keep]
    e = usable[keep].astype(float)
    return {"t": np.where(e == 1, np.minimum(adx[keep] + 0.5, age + 0.5), age + 0.5), "e": e, "male": P["male"][keep].astype(float),
            "c90": age + 0.5 - (2000.0 + 2 * P["wave"][keep] - 1990.0), "w": np.ones(int(keep.sum())), "person": np.flatnonzero(keep)}


def load(pool):
    import pandas as pd
    sys.path.insert(0, str(ROOT / "sim"))
    from pooled_risk_factors import WAVES
    parts = []
    for i, (label, suf, *_) in enumerate(WAVES):
        demo = pd.read_sas(pool / f"DEMO{suf}.xpt", format="xport").set_index("SEQN")[["RIDAGEYR", "RIAGENDR"]]
        mcq = pd.read_sas(pool / f"MCQ{suf}.xpt", format="xport").set_index("SEQN")
        cols = ["MCQ220"] + [c for c in mcq.columns if c.startswith("MCQ230") or c.startswith("MCQ240")]
        x = demo.join(mcq[cols])
        x["wave"] = i
        parts.append(x)
    m = pd.concat(parts)
    m = m[~m.index.duplicated()]
    m = m[(m["RIDAGEYR"] >= 20) & m["MCQ220"].isin([1, 2])]
    kinds = [c for c in m.columns if c.startswith("MCQ230")]
    K = m[kinds].to_numpy(float)
    K[m["MCQ220"].to_numpy() != 1] = np.nan
    P = {"age": m["RIDAGEYR"].to_numpy(float), "male": (m["RIAGENDR"].to_numpy() == 1).astype(int), "wave": m["wave"].to_numpy(float), "has": {}, "adx": {}}
    for c, letter in LETTER.items():
        col = f"MCQ240{letter}"
        a = m[col].to_numpy(float) if col in m.columns else np.full(len(m), np.nan)
        P["has"][c] = (K == c).any(axis=1)
        P["adx"][c] = np.where((a >= 1) & (a <= 85), a, np.nan)
    single = np.isfinite(K).sum(axis=1) == 1
    code = np.nanmax(np.where(single[:, None], K, np.nan), axis=1)
    ages = np.column_stack([np.where((m[f"MCQ240{l}"].to_numpy(float) >= 1) & (m[f"MCQ240{l}"].to_numpy(float) <= 85), 1.0, 0.0) if f"MCQ240{l}" in m.columns
                            else np.zeros(len(m)) for l in LETTER.values()])
    sel = single & np.isin(code, list(LETTER)) & (ages.sum(axis=1) == 1)
    letters = np.array(list(LETTER.values()))[ages[sel].argmax(axis=1)]
    return P, (code[sel], letters)


def read_table(path):
    rows = [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8")]
    return {r[0]: (float(r[3]), float(r[4]), float(r[6])) for r in rows[1:]}       # stem cells, divisions per year, lifetime divisions


# ---------------------------------------------------------------- simulation, self-test

def simulate(rng, n, lr, g, bsex=0.0, lm=0.0, kappa=None, sex=0, offset=0):
    """People with exact ages and exact ages at onset, then recorded in whole years as the survey does."""
    exact_age = rng.uniform(20, 86, n)
    age = np.floor(exact_age)
    male = rng.integers(0, 2, n) if sex == 0 else np.full(n, 1 if sex == 1 else 0)
    wave = rng.integers(0, 8, n).astype(float)
    c90 = age + 0.5 - (2000.0 + 2 * wave - 1990.0)
    grid = np.arange(0.0, 88.01, 0.25)
    H1 = two.cumulative_hazard(grid, 1.0, g, RHO, lag=LAG) if kappa is None else multistage.cumulative_hazard(grid, [1.0, kappa], g, RHO, lag=LAG, steps_per_year=4)
    f = np.exp(lr + bsex * (male - 0.5))
    u = -np.log(rng.random(n))
    onset = np.full(n, np.inf)
    for i in range(0, n, 5000):
        sl = slice(i, i + 5000)
        Hc = np.interp(np.clip(np.minimum(grid[None, :], c90[sl, None]), 0, None), grid, H1)
        H = f[sl, None] * (Hc + np.exp(lm) * (H1[None, :] - Hc))
        k = (H < u[sl, None]).sum(axis=1)
        hit = k < len(grid)
        kk = np.clip(k, 1, len(grid) - 1)
        rows = np.arange(H.shape[0])
        frac = (u[sl] - H[rows, kk - 1]) / np.maximum(H[rows, kk] - H[rows, kk - 1], 1e-300)
        onset[sl] = np.where(hit, grid[kk - 1] + 0.25 * np.clip(frac, 0, 1), np.inf)
    told = onset < exact_age
    dx = np.floor(np.where(told, onset, 0.0))
    usable = told & (dx >= 20)
    keep = ~told | usable
    a = age[keep]
    e = usable[keep].astype(float)
    return {"t": np.where(e == 1, np.minimum(dx[keep] + 0.5, a + 0.5), a + 0.5), "e": e, "male": male[keep].astype(float), "c90": c90[keep],
            "w": np.ones(int(keep.sum())), "person": offset + np.flatnonzero(keep)}


def selftest():
    rng = np.random.default_rng(SEED)
    ok = []

    def check(label, cond):
        ok.append(bool(cond))
        print(f"[{'PASS' if cond else 'FAIL'}] {label}")

    n = 40000
    D1 = simulate(rng, n, np.log(0.5), 0.10, bsex=0.5, lm=np.log(2.0))
    D2 = simulate(rng, n, np.log(0.02), 0.20, lm=np.log(3.0), sex=1)
    D3 = simulate(rng, n, np.log(0.5), 0.10, lm=0.0, sex=2)
    fits = part_a([("planted g 0.10, sex 1.65, M 2", D1, True, True), ("planted g 0.20, men, M 3", D2, False, True), ("planted g 0.10, women, M 1", D3, False, True)])
    e1, e2 = fits[0][5], fits[1][5]
    check("planted clonal growth recovered (within 20 %)", abs(e1["g"] / 0.10 - 1) < 0.2 and abs(e2["g"] / 0.20 - 1) < 0.2)
    check("planted sex ratio and detection factor recovered", abs(e1["bsex"] - 0.5) < 0.2 and abs(e1["lm"] - np.log(2)) < 0.4 and abs(e2["lm"] - np.log(3)) < 0.5)
    check("check_prostate passes on the planted prostate-like organ", check_prostate({"g": 0.22, "lm": 1.0}) and not check_prostate({"g": 0.10, "lm": 1.0}))
    same = [("a", simulate(rng, n, np.log(0.8), 0.10), True, True), ("b", simulate(rng, n, np.log(0.3), 0.10), True, True)]
    fs = [fit(D, s, e) for _, D, s, e in same]
    llc, gc = common_g([(D, s, e, f[1]) for (_, D, s, e), f in zip(same, fs)])
    check("two organs with the same g are not said to differ", not verdict_O1(sum(f[0] for f in fs), llc, gc, 1))
    check("verdict lines O2 and O3 behave", verdict_O2([0.05, 0.2]) and not verdict_O2([0.1, 0.2]) and verdict_O3([(2.0, 10.0), (0.5, 9.0), (3.0, 1.0)], need=1) and not verdict_O3([(0.5, 9.0)], need=1))

    x_stem, x_div = np.array([1e6, 1e8, 1e7, 1e9]), np.array([50.0, 0.5, 5.0, 1.0])
    c = 0.6 / np.max(x_stem * x_div)
    world = [(f"planted organ {i}", simulate(rng, n, np.log(c * s * d), g, offset=0), True, False) for i, (s, d, g) in enumerate(zip(x_stem, x_div, (0.14, 0.12, 0.16, 0.13)))]
    lscd = x_stem * x_div * 80
    fb = part_b(world, lscd, x_stem, x_div, n, rng, n_boot=8)
    sets = [(D, s, e, est) for _, D, s, e, _, est in fb]
    llS, llD = constrained(sets, x_stem)[0], constrained(sets, x_stem * x_div)[0]
    check("a planted 'stem cells x divisions' world prefers that constraint and does not reject it", verdict_K3(sum(f[4] for f in fb), llS, llD, 3))
    rho, p = spearman_exact(np.array([1.0, 2, 3, 4, 5]), np.array([2.0, 1, 3, 4, 5]))
    check("Spearman and its exact p on a known case (0.9 ; 5 orderings of 120 do as well)", abs(rho - 0.9) < 1e-9 and abs(p - 5 / 120) < 1e-9)
    check("verdict lines K1 and K2 behave", verdict_K1(list("abcde"), np.array([1.0, 2, 3, 4, 5]), np.array([1.0, 2, 3, 4, 5]))[1] < 0.05
          and verdict_K2(0.5, np.array([0.3, 0.5, 0.7])) == "CONFIRMED" and verdict_K2(0.5, np.array([-0.5, 0.5, 1.5])) == "UNINFORMATIVE" and verdict_K2(1.5, np.array([1.2, 1.5, 1.8])) == "REFUTED")

    two_events = simulate(rng, 60000, np.log(0.004), 0.12, kappa=20.0)        # the first event is the slow step: the only case the method can see
    one_event = simulate(rng, 60000, np.log(0.6), 0.10)
    fa = [("planted two events (slow first)", two_events, True, False) + fit(two_events, True, False), ("planted one event", one_event, True, False) + fit(one_event, True, False)]
    kept = part_c(fa)
    check("people simulated with two events retain the extra stage ; with one event they do not", kept[0] and not kept[1])
    check("S1 line behaves", verdict_S1([False, False]) and not verdict_S1([True, False]))
    check("the age-column check accepts a right table and refuses a wrong one", mapping_check([30, 14, 16], ["U", "E", "G"]) and not mapping_check([30, 14, 16], ["U", "G", "E"]))
    P = {"age": np.array([70.0, 60.0, 50.0, 40.0]), "male": np.array([1, 0, 1, 0]), "wave": np.zeros(4),
         "has": {30: np.array([True, False, True, False]), 14: np.array([False, True, False, False])},
         "adx": {30: np.array([65.0, np.nan, 12.0, np.nan]), 14: np.array([np.nan, 55.0, np.nan, np.nan])}}
    Dp = organ_data(P, (30,), 1)
    check("organ_data keeps men, the usable diagnosis, and drops a diagnosis before 20", len(Dp["t"]) == 1 and Dp["e"][0] == 1 and Dp["t"][0] == 65.5 and Dp["person"][0] == 0)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main():
    if "--selftest" in sys.argv:
        return selftest()
    pool, table = Path(sys.argv[1]), Path(sys.argv[2])
    out = ROOT / "results" / "organs_stem_cells_log.txt"

    class Tee:
        def __init__(self, f):
            self.f = f

        def write(self, s):
            sys.__stdout__.write(s)
            self.f.write(s)

        def flush(self):
            sys.__stdout__.flush()
            self.f.flush()

    with open(out, "w", encoding="utf-8") as fh:
        sys.stdout = Tee(fh)
        print("E24 — THE CELL MODEL ORGAN BY ORGAN; STEM-CELL NUMBERS; ONE MORE STAGE (NHANES 1999-2014, cancers told by the person; unweighted)")
        sha = hashlib.sha256(table.read_bytes()).hexdigest()
        print(f"[{'PASS' if sha == TABLE_SHA else 'FAIL'}] K0 the transcribed table has the registered checksum")
        if sha != TABLE_SHA:
            return 1
        tv = read_table(table)
        P, (code, letters) = load(pool)
        print(f"  adults who answered: {len(P['age'])}")
        if not mapping_check(code, letters):
            return 1
        rng = np.random.default_rng(SEED)
        data_a = [(name, organ_data(P, codes, sex), sex == 0, era) for name, codes, sex, era in ORGANS_A]
        fits_a = part_a(data_a)
        check_prostate(next(f[5] for f in fits_a if f[0] == "prostate"))
        data_b = [(name, organ_data(P, codes, sex), sex == 0, era) for name, codes, sex, era, _ in ORGANS_B]
        rows = [tv[row] for *_, row in ORGANS_B]
        part_b(data_b, np.array([r[2] for r in rows]), np.array([r[0] for r in rows]), np.array([r[1] for r in rows]), len(P["age"]), rng)
        part_c(fits_a)
        sys.stdout = sys.__stdout__
    return 0


if __name__ == "__main__":
    sys.exit(main())
