#!/usr/bin/env python3
"""E27 — specificity: does each factor of the statistical model S go with death from cancer only, or with other deaths too?

Pre-registration: protocol/PREREG-E27-specificity.md

The Poisson layer of the dual model (cellmodel/dual.py: one-year intervals, age spline, poisson_fit) is refitted
once per cause of death, the other causes being censored. The cell model M is neither used nor changed.
Only the people examined in 1999-2004 are read: no file of the 2005-2014 waves is opened.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/specificity.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/specificity.py POOL        (one run)
"""
from __future__ import annotations

import re
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.stats import binom, norm

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import dual  # noqa: E402
import dual_model as e26  # noqa: E402
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT = []
SEED, N_BOOT, N_NULL = 27, 500, 200
Z80 = float(norm.isf(0.025) + norm.isf(0.2))                 # 2.80: an effect of 2.80 standard errors is seen with power 0.80 at two-sided 5 %
NULL_RATE, GATE_EFFECT, GATE_POWER = 0.05, 0.25, 0.80
# NCHS public-use linked mortality files, follow-up to 31 December 2019, variable UCOD_LEADING (columns 17-19).
# Source read on 2026-11-22: https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/R_ReadInProgramAllSurveys.R
CAUSES = {1: "diseases of heart", 2: "malignant neoplasms", 3: "chronic lower respiratory diseases", 4: "accidents (unintentional injuries)",
          5: "cerebrovascular diseases", 6: "Alzheimer's disease", 7: "diabetes mellitus", 8: "influenza and pneumonia",
          9: "nephritis, nephrotic syndrome and nephrosis", 10: "all other causes (residual)", 99: "dead, no cause given"}
DEV_WAVES = ("1999_2000", "2001_2002", "2003_2004")
LATER = re.compile(r"_(D|E|F|G|H)\.(xpt|XPT)$|NHANES_20(05|07|09|11|13)_")
# what E26 printed for S on death from cancer, fitting waves (results/dual_model_log.txt), in the order of dual_model.NAMES
E26_S = [-11.871, 0.819, 0.145, -1.345, 0.527, 0.011, 0.172, 0.445, 0.111, 0.293, -1.083, -0.285]
SCORE = {"former": 0.011, "cur": 0.172, "dose": 0.445, "dur": 0.111}       # the tobacco score: the four tobacco terms of S with the E26 weights
N_E26, CANCER_E26 = 11490, 569
# sizes given to the simulated people of the self-test (deaths by outcome); the real run must have at least 90 % of the first two (K5)
SIM_DEATHS = {"C": 569, "O1": 2232, "O2": 101, "O3": 149}
COL = {"former": 5, "cur": 6, "dose": 7, "dur": 8, "infl": 9}               # columns of dual_model.features
ENTRY = (10, 11)                                                            # first year, years 1 to 5 after the examination
# (tag, printed name, key, how it enters)
FACTORS = [("F1", "current smoker", "cur", "joint"), ("F2", "former smoker", "former", "joint"), ("F3", "years smoked", "dur", "joint"),
           ("F4", "inflammation composite", "infl", "joint"), ("F5", "income ratio", "pir", "added"),
           ("F6", "red cell distribution width", "rdw", "in place of the composite"), ("F7", "albumin", "alb", "in place of the composite"),
           ("F8", "lactate dehydrogenase (log)", "ldh", "added"), ("F9", "waist", "waist", "added"),
           ("F10", "tobacco dose (blood cadmium)", "dose", "joint"), ("T", "tobacco score (four terms, E26 weights)", "tob", "in place of the four tobacco terms")]
TEN = [f[2] for f in FACTORS[:10]]
ALL = [f[2] for f in FACTORS]
NAME = {f[2]: f"{f[0]} {f[1]}" for f in FACTORS}
OUTCOME = {"C": "death from cancer (code 002)", "O1": "death from any other cause", "O2": "death from accidents (code 004)",
           "O3": "death from chronic lower respiratory disease (code 003)", "R": "death from neither cancer nor chronic lower respiratory disease"}
UNINF, SHARED, STRONGER, NOTSHOWN = "UNINFORMATIVE", "SHARED", "STRONGER FOR CANCER", "NOT SHOWN TO BE SHARED"


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- the people, the intervals, the designs
def later_files(names):
    """names of opened files that belong to the 2005-2014 waves (must be empty)."""
    return sorted({Path(n).name for n in names if LATER.search(Path(n).name)})


def outcomes(P):
    c = P["cause"]
    return {"C": (c == 2).astype(float), "O1": ((c > 0) & (c != 2)).astype(float), "O2": (c == 4).astype(float), "O3": (c == 3).astype(float),
            "R": ((c > 0) & (c != 2) & (c != 3)).astype(float)}


def table(P):
    """one-year intervals since the examination; `last` marks the interval in which a person dies (any cause)."""
    p, a, b, last = dual.intervals(P["follow"], (P["cause"] > 0).astype(float))
    return {"p": p, "a": a, "b": b, "last": last, "X": e26.features(P, p, a, b)}


def scales(P):
    """the tobacco score and the standard deviation of every factor among the people read."""
    P = dict(P)
    P["tob"] = sum(w * P[k] for k, w in SCORE.items())
    return P, {k: float(np.nanstd(P[k])) for k in ALL}


def designs(P, T, sd):
    """-> {design: (X, rows, {factor: column}, columns of the two entry terms)}; every factor is divided by its standard deviation."""
    p = T["p"]
    X0 = T["X"].copy()
    for k, j in COL.items():
        X0[:, j] = X0[:, j] / sd[k]
    every = np.ones(len(p), bool)
    out = {"joint": (X0, every, dict(COL), ENTRY)}
    for key in ("pir", "ldh", "waist"):
        v = P[key][p] / sd[key]
        rows = ~np.isnan(v)
        out[key] = (np.column_stack([X0[rows], v[rows]]), rows, {key: X0.shape[1]}, ENTRY)
    for key in ("rdw", "alb"):
        v = P[key][p] / sd[key]
        rows = ~np.isnan(v)
        X = X0[rows].copy()
        X[:, COL["infl"]] = v[rows]
        out[key] = (X, rows, {key: COL["infl"]}, ENTRY)
    keep = [j for j in range(X0.shape[1]) if j not in (COL["former"], COL["cur"], COL["dose"], COL["dur"])]
    out["tob"] = (np.column_stack([X0[:, keep], P["tob"][p] / sd["tob"]]), every, {"tob": len(keep)}, tuple(keep.index(j) for j in ENTRY))
    return out


def fit_one(X, y, expo, w=None, cov=False):
    """Poisson fit by cellmodel/dual.py. Person weights w (resampling) enter as y*w with offset ln(exposure*w): the same likelihood."""
    if w is not None:
        k = w > 0
        X, y, expo = X[k], y[k] * w[k], expo[k] * w[k]
    off = np.log(expo)
    try:
        beta, _ = dual.poisson_fit(X, y, off)
        if not cov:
            return beta, None
        mu = dual.poisson_mean(X, beta, off)
        se = np.sqrt(np.diag(np.linalg.inv((X * mu[:, None]).T @ X)))
        return beta, se
    except np.linalg.LinAlgError:
        nan = np.full(X.shape[1], np.nan)
        return nan, nan


def estimate(Ds, T, ind, w=None, cov=False, names=None, late=False):
    """-> {factor: (coefficient per standard deviation, model-based standard error or nan)} for one outcome (person indicator `ind`)."""
    y_all, expo_all = T["last"] * ind[T["p"]], T["b"] - T["a"]
    w_all = None if w is None else w[T["p"]]
    out = {}
    for name, (X, rows, cols, entry) in Ds.items():
        if names is not None and name not in names:
            continue
        y, expo = y_all[rows], expo_all[rows]
        ww = None if w_all is None else w_all[rows]
        shift = {c: j for c, j in cols.items()}
        if late:                                             # the first five years after the examination left out: the two entry terms go
            k = T["a"][rows] >= 5 - 1e-9
            keep = [j for j in range(X.shape[1]) if j not in entry]
            X, y, expo = X[k][:, keep], y[k], expo[k]
            shift = {c: keep.index(j) for c, j in cols.items()}
        beta, se = fit_one(X, y, expo, ww, cov)
        for c, j in shift.items():
            out[c] = (float(beta[j]), float(se[j]) if cov else float("nan"))
    return out


def bootstrap(Ds, T, inds, n, B, rng, keys=("C", "O1", "O2")):
    """people resampled with replacement, B times. -> {outcome: {factor: array of B coefficients}}"""
    res = {o: {c: np.full(B, np.nan) for c in ALL} for o in keys}
    for i in range(B):
        w = rng.multinomial(n, np.full(n, 1.0 / n)).astype(float)
        for o in keys:
            for c, (b, _) in estimate(Ds, T, inds[o], w=w).items():
                res[o][c][i] = b
    return res


# ---------------------------------------------------------------- the registered rule
def label(bc, bo, ci_o, ci_d, se_d):
    """One ordered rule, first match wins (pre-registration, section 2)."""
    if not np.all(np.isfinite([bc, bo, ci_o[0], ci_o[1], ci_d[0], ci_d[1], se_d])):
        return UNINF
    if (ci_o[1] - ci_o[0]) / 2 > abs(bc) or abs(bc) < Z80 * se_d:
        return UNINF
    d_out = ci_d[0] > 0 or ci_d[1] < 0
    o_same = (ci_o[0] > 0 and bc > 0) or (ci_o[1] < 0 and bc < 0)
    if o_same and (not d_out or abs(bo) >= abs(bc)):
        return SHARED
    if d_out and abs(bc) > abs(bo):
        return STRONGER
    return NOTSHOWN


def power_of(bc, se_d):
    """power to see a difference as large as the coefficient on cancer death, two-sided 5 %."""
    return float(norm.cdf(abs(bc) / se_d - norm.isf(0.025))) if se_d > 0 and np.isfinite(se_d) else float("nan")


def pct(v):
    v = v[np.isfinite(v)]
    return (float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))) if len(v) >= 20 else (float("nan"), float("nan"))


def rows_boot(est_c, est_o, boot_c, boot_o, names=ALL):
    """-> {factor: dict} from the point estimates and the resampled coefficients."""
    out = {}
    for c in names:
        bc, bo = est_c[c][0], est_o[c][0]
        d = boot_c[c] - boot_o[c]
        ok = np.isfinite(d)
        se_d = float(np.std(d[ok])) if ok.sum() >= 20 else float("nan")
        r = {"bc": bc, "bo": bo, "ci_c": pct(boot_c[c]), "ci_o": pct(boot_o[c]), "ci_d": pct(d), "se_d": se_d, "lost": int((~ok).sum()),
             "wald": float(np.hypot(est_c[c][1], est_o[c][1]))}
        r["label"] = label(bc, bo, r["ci_o"], r["ci_d"], se_d)
        r["plain"] = bool(r["ci_c"][0] > 0 or r["ci_c"][1] < 0)
        out[c] = r
    return out


def rows_wald(est_c, est_o, names=ALL):
    """the same rule with model-based intervals (null loops, power in the self-test, read-outs)."""
    out = {}
    for c in names:
        (bc, sc), (bo, so) = est_c[c], est_o[c]
        se_d = float(np.hypot(sc, so))
        q = norm.isf(0.025)
        r = {"bc": bc, "bo": bo, "ci_c": (bc - q * sc, bc + q * sc), "ci_o": (bo - q * so, bo + q * so), "ci_d": (bc - bo - q * se_d, bc - bo + q * se_d),
             "se_d": se_d, "lost": 0, "wald": se_d}
        r["label"] = label(bc, bo, r["ci_o"], r["ci_d"], se_d)
        r["plain"] = bool(r["ci_c"][0] > 0 or r["ci_c"][1] < 0)
        out[c] = r
    return out


def null_loops(Ds, T, P, n_loops, rng):
    """cause codes permuted among the dead; the labelling replayed with model-based intervals. -> ({factor: loops labelled STRONGER}, loops with any)."""
    count = {c: 0 for c in ALL}
    any_ = 0
    dead = np.flatnonzero(P["cause"] > 0)
    for _ in range(n_loops):
        Q = {"cause": P["cause"].copy()}
        Q["cause"][dead] = P["cause"][rng.permutation(dead)]
        ind = outcomes(Q)
        R = rows_wald(estimate(Ds, T, ind["C"], cov=True), estimate(Ds, T, ind["O1"], cov=True))
        hit = [c for c in ALL if R[c]["label"] == STRONGER]
        for c in hit:
            count[c] += 1
        any_ += bool(hit)
    return count, any_


def null_limit(n_loops):
    """largest count of loops compatible with a rate of 5 % (99th percentile of the binomial count)."""
    return int(binom.ppf(0.99, n_loops, NULL_RATE))


# ---------------------------------------------------------------- safeguards
def line_k1(n, cancer, g, same, opened):
    bad = later_files(opened)
    ok = RERUN and n == N_E26 and cancer == CANCER_E26 and (g is None or f"{g:.3f}" == "0.088") and same and not bad
    say(f"[{'PASS' if ok else 'FAIL'}] K1 zero-fix flag {'set' if RERUN else 'NOT set'} ; {n} adults ({N_E26}), {cancer} cancer deaths ({CANCER_E26}) ; "
        f"g {'not computed' if g is None else f'{g:.3f}'} (0.088) ; cancer deaths of the cause field {'agree' if same else 'DISAGREE'} with those of E26 ; "
        f"{len(set(opened))} data files opened, {len(bad)} of the 2005-2014 waves" + (f" ({', '.join(bad[:5])})" if bad else ""))
    return bool(ok)


def line_k2(b_nat, ref):
    diff = float(np.max(np.abs(np.asarray(b_nat) - np.asarray(ref))))
    ok = diff <= 0.0006
    say(f"[{'PASS' if ok else 'FAIL'}] K2 the coefficients of S on death from cancer reproduce those printed by E26 on the fitting waves: "
        f"largest difference {diff:.4f} over {len(ref)} coefficients (allowed 0.0006)")
    return bool(ok)


def line_k3(e3, er):
    (b3, s3), (br, sr) = e3["tob"], er["tob"]
    d, se = b3 - br, float(np.hypot(s3, sr))
    ok = np.isfinite(d) and d - norm.isf(0.025) * se > 0
    say(f"[{'PASS' if ok else 'FAIL'}] K3 the cause field does its job (positive control): tobacco score on {OUTCOME['O3']} {b3:+.3f}, "
        f"on {OUTCOME['R']} {br:+.3f} ; difference {d:+.3f} [{d - 1.96 * se:+.3f}, {d + 1.96 * se:+.3f}] must be above 0")
    return bool(ok)


def line_k4(count, any_, n_loops):
    lim = null_limit(n_loops)
    worst = max(count, key=lambda c: count[c])
    ok = count[worst] <= lim
    say(f"[{'PASS' if ok else 'FAIL'}] K4 null loops (cause codes permuted among the dead, {n_loops} loops): a factor is labelled {STRONGER} in at most "
        f"{count[worst]} loops ({NAME[worst]}), limit {lim} (a rate of 5 %) ; any factor in {any_} loops ({100 * any_ / n_loops:.1f} %)")
    return bool(ok)


def line_k5(deaths):
    ok = all(deaths[o] >= 0.9 * SIM_DEATHS[o] for o in ("C", "O1"))
    say(f"[{'PASS' if ok else 'FAIL'}] K5 the power of the self-test applies: deaths C {deaths['C']} and O1 {deaths['O1']} "
        f"for {SIM_DEATHS['C']} and {SIM_DEATHS['O1']} simulated (at least 90 % needed) ; O2 {deaths['O2']} ({SIM_DEATHS['O2']}), O3 {deaths['O3']} ({SIM_DEATHS['O3']})")
    return bool(ok)


# ---------------------------------------------------------------- printed lines and verdicts
def lines_counts(P, sd):
    n = len(P["cause"])
    ind = outcomes(P)
    deaths = {o: int(v.sum()) for o, v in ind.items()}
    dead = int((P["cause"] > 0).sum())
    say(f"  {n} adults examined in 1999-2004, {P['follow'].sum():.0f} person-years, {dead} deaths ; " + " ; ".join(f"{o} {deaths[o]}" for o in ("C", "O1", "O2", "O3")))
    say("  deaths by cause group (NCHS recode UCOD_LEADING ; share of the deaths): " +
        " ; ".join(f"{k:03d} {CAUSES[k]} {int((P['cause'] == k).sum())} ({100 * (P['cause'] == k).sum() / max(dead, 1):.1f} %)" for k in CAUSES))
    say("  people with the factor measured: " + " ; ".join(f"{NAME[c]} {int((~np.isnan(P[c])).sum())}" for c in ALL))
    return deaths


def fmt(ci):
    return f"[{ci[0]:+.3f}, {ci[1]:+.3f}]"


def lines_table(title, R, names, show, other):
    say(f"  {title}")
    say(f"    coefficients are logarithms of the rate ratio per standard deviation of the factor ; Delta = cancer - {other}")
    for c in names:
        r = R[c]
        d = r["bc"] - r["bo"]
        say(f"    {NAME[c].ljust(46)} cancer {r['bc']:+.3f} {fmt(r['ci_c'])} ; {other} {r['bo']:+.3f} {fmt(r['ci_o'])} ; Delta {d:+.3f} {fmt(r['ci_d'])} ; "
            f"power to see Delta = cancer coefficient {power_of(r['bc'], r['se_d']):.2f} ; " + (f"label {r['label']}" if show else "label withheld (safeguard failed)"))


def line_spread(R):
    ratio = {c: R[c]["se_d"] / R[c]["wald"] for c in ALL if R[c]["wald"] > 0 and np.isfinite(R[c]["se_d"])}
    lost = sum(R[c]["lost"] for c in ALL)
    say(f"  spread of Delta, resampling over model-based: " + " ; ".join(f"{NAME[c].split()[0]} {v:.2f}" for c, v in ratio.items()) + f" ; resampled fits lost {lost}")
    return ratio


def lines_readout(title, est, names=ALL):
    say(f"  {title}")
    for c in names:
        b, s = est[c]
        say(f"    {NAME[c].ljust(46)} {b:+.3f} [{b - 1.96 * s:+.3f}, {b + 1.96 * s:+.3f}]")


def verdicts(R1, R2):
    """the five registered verdict lines. R1: against any other death ; R2: against accidents."""
    lab = {c: R1[c]["label"] for c in ALL}
    v = {}

    def one(tag, text, keys):
        ls = [lab[k] for k in keys]
        state = "CONFIRMED" if all(x == SHARED for x in ls) else ("REFUTED" if any(x in (STRONGER, NOTSHOWN) for x in ls) else "UNINFORMATIVE")
        say(f"{tag} ({text}: {' ; '.join(f'{NAME[k]} {lab[k]}' for k in keys)}): {state}")
        v[tag] = state

    one("S1", "income is labelled SHARED", ["pir"])
    one("S2", "red cell distribution width and albumin are both labelled SHARED", ["rdw", "alb"])
    one("S3", "the tobacco score is labelled SHARED", ["tob"])
    passing = [c for c in TEN if R1[c]["plain"]]
    changed = [c for c in passing if lab[c] == SHARED]
    readable = [c for c in passing if lab[c] != UNINF]
    v["S4"] = "CONFIRMED" if changed else ("REFUTED" if readable else "UNINFORMATIVE")
    say(f"S4 (the gate: at least one of the ten factors passes the plain reading on cancer death and is labelled SHARED ; plain reading passed by "
        f"{len(passing)}, of which labelled SHARED {len(changed)}, readable {len(readable)}): {v['S4']}")
    inf = [c for c in TEN if R2[c]["label"] != UNINF]
    v["S5"] = "CONFIRMED" if inf else "REFUTED"
    say(f"S5 (against death from accidents at least one of the ten factors is not UNINFORMATIVE: {len(inf)} of 10): {v['S5']}")
    return v


# ---------------------------------------------------------------- the whole analysis (real data and self-test)
def analyse(P, rng, B, n_loops, ref_s, k1=True):
    """everything after the people are loaded. -> dict (verdicts under "v", None if a safeguard failed)."""
    P, sd = scales(P)
    deaths = lines_counts(P, sd)
    res = {"deaths": deaths, "v": None, "k": {"K1": k1}}
    if not k1:
        say("E27: UNINFORMATIVE (K1 failed)")
        return res
    k5 = res["k"]["K5"] = line_k5(deaths)
    T = table(P)
    Ds = designs(P, T, sd)
    ind = outcomes(P)
    say(f"  {len(T['p'])} one-year intervals ; standard deviations: " + " ; ".join(f"{NAME[c].split()[0]} {sd[c]:.3f}" for c in ALL))
    est = {"C": estimate(Ds, T, ind["C"], cov=True)}
    b_nat, _ = fit_one(T["X"], T["last"] * ind["C"][T["p"]], T["b"] - T["a"])
    res["b_nat"] = b_nat
    k2 = res["k"]["K2"] = line_k2(b_nat, b_nat if ref_s is None else ref_s)
    for o in ("O3", "R"):
        est[o] = estimate(Ds, T, ind[o], cov=True)
    k3 = res["k"]["K3"] = line_k3(est["O3"], est["R"])
    if not (k5 and k2 and k3):
        say(f"E27: UNINFORMATIVE ({', '.join(k for k, ok in res['k'].items() if not ok)} failed)")
        return res
    for o in ("O1", "O2"):
        est[o] = estimate(Ds, T, ind[o], cov=True)
    count, any_ = null_loops(Ds, T, P, n_loops, rng)
    k4 = res["k"]["K4"] = line_k4(count, any_, n_loops)
    boot = bootstrap(Ds, T, ind, len(P["cause"]), B, rng)
    R1 = rows_boot(est["C"], est["O1"], boot["C"], boot["O1"])
    R2 = rows_boot(est["C"], est["O2"], boot["C"], boot["O2"])
    res.update(R1=R1, R2=R2, est=est, null=count)
    lines_table(f"cancer against any other death (O1), {B} resamples of the people, 2.5th and 97.5th percentiles", R1, ALL, k4, "other")
    res["ratio"] = line_spread(R1)
    lines_table("cancer against death from accidents (O2), same resamples", R2, ALL, k4, "accidents")
    say("  read-outs, no verdict (model-based intervals):")
    lines_readout(f"  {OUTCOME['O3']}", est["O3"])
    late = {o: estimate(Ds, T, ind[o], cov=True, late=True) for o in ("C", "O1")}
    Rl = rows_wald(late["C"], late["O1"])
    lines_table("  first five years after the examination left out, cancer against any other death (labels here are read-outs)", Rl, ALL, k4, "other")
    res["late"] = Rl
    if not k4:
        say("E27: UNINFORMATIVE (K4 failed)")
        return res
    res["v"] = verdicts(R1, R2)
    return res


# ---------------------------------------------------------------- real data: only the 1999-2004 files are opened
def read_causes(d, index):
    """the NCHS recode of the underlying cause, from the three linked mortality files of 1999-2004 only."""
    import pandas as pd
    rows = []
    for w in DEV_WAVES:
        for line in open(d / f"NHANES_{w}_MORT_2019_PUBLIC.dat"):
            def num(s):
                s = s.strip()
                return float(s) if s not in ("", ".") else np.nan
            rows.append((int(line[0:6]), num(line[15:16]), num(line[16:19])))
    m = pd.DataFrame(rows, columns=["SEQN", "dead", "ucod"]).set_index("SEQN").reindex(index)
    dead, ucod = m["dead"].to_numpy(float), m["ucod"].to_numpy(float)
    return np.where(dead == 1, np.where(np.isnan(ucod), 99, ucod), 0).astype(int)


def load(d):
    """the fitting sample of E26 (e23.base), built from the 1999-2004 files alone. -> (P, g, agreement of the cancer deaths, files opened)"""
    import cell_size_energy as e23
    import pooled_risk_factors as prf
    opened = []
    root = str(d.resolve())

    def hook(event, args):
        if event == "open" and isinstance(args[0], (str, bytes, Path)):
            name = args[0].decode() if isinstance(args[0], bytes) else str(args[0])
            if str(Path(name).resolve()).startswith(root):
                opened.append(name)

    sys.addaudithook(hook)
    prf.WAVES = [w for w in prf.WAVES if w[7] in DEV_WAVES]         # the 2005-2014 waves are taken out before anything is read
    df, D, th, _ = e23.base(d)
    leads, _ = e23.new_leads(d, df.index, D["male"])
    cause = read_causes(d, df.index)
    P = {"age": D["t0"], "male": D["male"], "former": df["former"].to_numpy(float), "cur": df["cur"].to_numpy(float), "dose": D["Z_dose"],
         "dur": df["dur"].to_numpy(float), "infl": D["Z_infl"], "follow": D["t1"] - D["t0"], "cause": cause,
         "pir": df["pir"].to_numpy(float), "rdw": df["rdw"].to_numpy(float), "alb": df["alb"].to_numpy(float), "ldh": leads["ldh"],
         "waist": df["waist"].to_numpy(float)}
    same = bool(np.array_equal(cause == 2, D["e"] == 1) and np.array_equal(cause > 0, df["dead"].to_numpy(bool)))
    return P, float(np.exp(th[2])), same, opened


# ---------------------------------------------------------------- self-test (simulated people only)
LEVEL0 = {"C": -6.4, "H": -5.2, "R": -8.2, "X": -8.0}
SLOPE = {"C": 0.82, "H": 0.95, "R": 0.95, "X": 0.35}          # per ten years of age
TARGET = {"C": SIM_DEATHS["C"], "H": SIM_DEATHS["O1"] - SIM_DEATHS["O2"] - SIM_DEATHS["O3"], "R": SIM_DEATHS["O3"], "X": SIM_DEATHS["O2"]}
CODE = {"C": 2, "H": 1, "R": 3, "X": 4}
TOBACCO = {"C": {"dose": 0.9, "cur": 0.2}, "H": {"dose": 0.9, "cur": 0.2}, "R": {"dose": 2.2, "cur": 0.8}, "X": {}}


def world(rng, n, level, effects, broken=False):
    """simulated people with competing causes of death; `effects`: {cause: {factor: coefficient per natural unit}}."""
    age = rng.uniform(20, 85, n)
    male = (rng.random(n) < 0.48).astype(float)
    smk = rng.random(n) < 0.47
    quit_ = smk & (rng.random(n) < 0.55)
    dur = np.where(smk, rng.uniform(0.2, 1.0, n) * np.minimum(age - 16, 45) / 10, 0.0)
    z = rng.normal(0, 1, (n, 3))
    V = {"age": age, "male": male, "former": quit_.astype(float), "cur": (smk & ~quit_).astype(float),
         "dose": np.log1p(np.exp(rng.normal(0, 0.5, n) + 1.2 * (smk & ~quit_) + 0.2 * quit_)), "dur": dur,
         "infl": (z[:, 0] + z[:, 1] - z[:, 2]) / 3, "rdw": 12.6 + 1.0 * z[:, 1], "alb": 4.3 + 0.35 * z[:, 2],
         "pir": np.where(rng.random(n) < 0.08, np.nan, rng.uniform(0, 5, n)), "ldh": np.where(rng.random(n) < 0.03, np.nan, rng.normal(0, 1, n)),
         "waist": 96 + 15 * rng.normal(0, 1, n)}
    wave = rng.integers(0, 3, n)
    fmax = 20.5 - 2.0 * wave
    lin = {}
    for k in LEVEL0:
        lin[k] = level[k] + 0.4 * male * (k != "H") + 0.3 * male * (k == "H")
        for name, coef in effects.get(k, {}).items():
            lin[k] = lin[k] + coef * np.nan_to_num(V[name] - np.nanmean(V[name]))
    follow, cause = fmax.copy(), np.zeros(n, int)
    alive = np.ones(n, bool)
    keys = list(LEVEL0)
    for j in range(21):
        idx = np.flatnonzero(alive & (fmax > j))
        if len(idx) == 0:
            break
        a = age[idx] + j + 0.5
        h = np.column_stack([np.exp(lin[k][idx] + SLOPE[k] * (a - 60) / 10 + (k == "C") * (-1.0 * (j < 1) - 0.3 * (1 <= j < 5))) for k in keys])
        tot = h.sum(1)
        t = rng.exponential(1.0, len(idx)) / tot
        die = t < np.minimum(1.0, fmax[idx] - j)
        who = idx[die]
        u = rng.random(die.sum()) * tot[die]
        pick = (u[:, None] > np.cumsum(h[die], 1)).sum(1)
        follow[who] = j + t[die]
        cause[who] = np.array([CODE[k] for k in keys])[np.minimum(pick, len(keys) - 1)]
        alive[who] = False
    if broken:
        dead = np.flatnonzero(cause > 0)
        cause[dead] = cause[rng.permutation(dead)]
    P = dict(V)
    P.update(follow=follow, cause=cause)
    return P


def with_tobacco(extra):
    return {k: {**TOBACCO[k], **extra.get(k, {})} for k in LEVEL0}


def calibrate(rng, n):
    """levels of the four simulated causes such that the numbers of deaths are those of SIM_DEATHS."""
    level = dict(LEVEL0)
    for _ in range(4):
        got = np.zeros(4)
        for _ in range(3):
            P = world(rng, n, level, with_tobacco({}))
            got += [(P["cause"] == CODE[k]).sum() for k in LEVEL0]
        for i, k in enumerate(LEVEL0):
            level[k] += float(np.log(3 * TARGET[k] / max(got[i], 1.0)))
    return level


def power_worlds(rng, n, level, n_worlds):
    """model-based labels over many worlds. -> shares used by the power gate and the false-label rates."""
    sdp = float(np.sqrt(25 / 12))                                       # standard deviation of the simulated income ratio
    cfg = {"cancer only": {"C": {"ldh": 0.25, "waist": 0.15 / 15, "pir": 0.40 / sdp}},
           "shared or none": {k: ({"ldh": 0.25, "pir": -0.25 / sdp} if k != "X" else {}) for k in LEVEL0}}
    tally = {}
    for name, extra in cfg.items():
        for _ in range(n_worlds):
            P, sd = scales(world(rng, n, level, with_tobacco(extra)))
            T = table(P)
            Ds = designs(P, T, sd)
            ind = outcomes(P)
            use = ("pir", "ldh", "waist")
            e = {o: estimate(Ds, T, ind[o], cov=True, names=use) for o in ("C", "O1", "O2")}
            R1, R2 = rows_wald(e["C"], e["O1"], use), rows_wald(e["C"], e["O2"], use)
            for c in use:
                tally.setdefault((name, c, "O1"), []).append(R1[c]["label"])
                tally.setdefault((name, c, "O2"), []).append(R2[c]["label"])
                tally.setdefault((name, c, "se"), []).append((R1[c]["se_d"], R2[c]["se_d"]))
    return tally


def share(tally, key, lab):
    return float(np.mean([x == lab for x in tally[key]]))


def lines_power(tally, n_worlds):
    say(f"  power at the real sizes ({n_worlds} simulated worlds per configuration, model-based intervals ; share of worlds with the label):")
    out = {}
    for c, eff in (("waist", 0.15), ("ldh", 0.25), ("pir", 0.40)):
        se1, se2 = np.mean(tally[("cancer only", c, "se")], 0)
        out[eff] = (share(tally, ("cancer only", c, "O1"), STRONGER), 1 - share(tally, ("cancer only", c, "O2"), UNINF))
        say(f"    cancer-only factor of {eff:.2f} per standard deviation: against any other death {STRONGER} in {out[eff][0]:.2f} of worlds "
            f"(standard error of Delta {se1:.3f}) ; against accidents not {UNINF} in {out[eff][1]:.2f} ({STRONGER} in "
            f"{share(tally, ('cancer only', c, 'O2'), STRONGER):.2f} ; standard error of Delta {se2:.3f})")
    sh = (share(tally, ("shared or none", "ldh", "O1"), SHARED), share(tally, ("shared or none", "pir", "O1"), SHARED))
    false = max(share(tally, ("shared or none", c, "O1"), STRONGER) for c in ("ldh", "pir", "waist"))
    none = share(tally, ("shared or none", "waist", "O1"), SHARED)
    say(f"    factor of 0.25 on every cause but accidents: {SHARED} in {sh[0]:.2f} and {sh[1]:.2f} of worlds ; a factor with no effect labelled {SHARED} in {none:.2f} ; "
        f"largest share of {STRONGER} where the effect is shared or absent {false:.2f}")
    gate = out[GATE_EFFECT][0] >= GATE_POWER
    say(f"[{'PASS' if gate else 'FAIL'}] G power gate (binding, before the real run): a cancer-only factor of {GATE_EFFECT:.2f} per standard deviation is labelled "
        f"{STRONGER} in {out[GATE_EFFECT][0]:.2f} of worlds (at least {GATE_POWER:.2f} needed)")
    return out, sh, false, none, gate


def selftest() -> int:
    global OUT, null_limit
    rng = np.random.default_rng(SEED)
    n = N_E26
    ok = {}
    say("SELFTEST (simulated people only ; nothing is written to results/)")
    # the rule, by hand
    ok["rule"] = (label(0.30, 0.28, (0.20, 0.36), (-0.08, 0.12), 0.05) == SHARED and label(0.30, 0.02, (-0.03, 0.07), (0.17, 0.39), 0.055) == STRONGER
                  and label(0.30, 0.50, (0.44, 0.56), (-0.32, -0.08), 0.06) == SHARED and label(0.30, 0.12, (0.03, 0.21), (0.05, 0.31), 0.065) == STRONGER
                  and label(0.30, 0.04, (-0.10, 0.18), (-0.02, 0.54), 0.10) == NOTSHOWN and label(0.10, 0.04, (-0.10, 0.18), (-0.20, 0.32), 0.03) == UNINF
                  and label(0.10, 0.10, (0.06, 0.14), (-0.10, 0.10), 0.05) == UNINF and label(-0.30, -0.28, (-0.36, -0.20), (-0.12, 0.08), 0.05) == SHARED
                  and label(0.30, -0.28, (-0.36, -0.20), (0.40, 0.76), 0.09) == STRONGER
                  and label(0.30, -0.35, (-0.43, -0.27), (0.47, 0.83), 0.09) == NOTSHOWN and label(float("nan"), 0.1, (0, 1), (0, 1), 0.1) == UNINF
                  and abs(power_of(Z80 * 0.05, 0.05) - 0.80) < 1e-9 and abs(Z80 - 2.8016) < 1e-3 and null_limit(200) == 18 and len(TEN) == 10)
    ok["files"] = later_files(["/x/DEMO_C.xpt", "/x/LAB18.XPT", "/x/NHANES_2003_2004_MORT_2019_PUBLIC.dat"]) == [] and \
        later_files(["/x/DEMO_D.xpt", "/x/L40_C.XPT", "/x/NHANES_2005_2006_MORT_2019_PUBLIC.dat", "/x/COTNAL_E.xpt", "/x/PFAS_H.xpt"]) == \
        ["COTNAL_E.xpt", "DEMO_D.xpt", "NHANES_2005_2006_MORT_2019_PUBLIC.dat", "PFAS_H.xpt"]
    # weights are the same likelihood as repeating people
    Pm = world(rng, 400, {k: v + 2.0 for k, v in LEVEL0.items()}, with_tobacco({}))
    Pm, sdm = scales(Pm)
    Tm = table(Pm)
    Dm = designs(Pm, Tm, sdm)
    w = rng.multinomial(400, np.full(400, 1 / 400)).astype(float)
    rep = np.repeat(np.arange(400), w.astype(int))
    Pr = {k: v[rep] for k, v in Pm.items()}
    Tr = table(Pr)
    Dr = designs(Pr, Tr, sdm)
    ea, eb = estimate(Dm, Tm, outcomes(Pm)["O1"], w=w), estimate(Dr, Tr, outcomes(Pr)["O1"])
    ok["weights"] = max(abs(ea[c][0] - eb[c][0]) for c in ALL) < 1e-6
    say(f"  resampling by weights against repeating the people: largest difference of a coefficient {max(abs(ea[c][0] - eb[c][0]) for c in ALL):.1e}")
    level = calibrate(rng, n)
    say("  levels of the simulated causes set for the real numbers of deaths: " + " ; ".join(f"{k} {v:.2f}" for k, v in level.items()))

    say("  WORLD A — planted: income -0.25 on every cause but accidents (shared) ; lactate dehydrogenase +0.30 on cancer only ; composite +0.30 on every cause but accidents ; waist nothing")
    sdp = float(np.sqrt(25 / 12))
    shared = {"pir": -0.25 / sdp, "infl": 0.30 / 0.577}
    extra = {"C": {**shared, "ldh": 0.30}, "H": shared, "R": shared}
    PA = world(rng, n, level, with_tobacco(extra))
    A = analyse(PA, rng, 100, 40, None, k1=line_k1(n, CANCER_E26, 0.0881, True, ["/x/DEMO.xpt"]))
    R1 = A["R1"]
    ok["A labels"] = R1["pir"]["label"] == SHARED and R1["ldh"]["label"] == STRONGER and R1["waist"]["label"] in (UNINF, NOTSHOWN) and R1["infl"]["label"] == SHARED
    ok["A recovered"] = abs(R1["ldh"]["bc"] - 0.30) < 0.12 and abs(R1["ldh"]["bo"]) < 0.08 and abs(R1["pir"]["bc"] + 0.25) < 0.13 and abs(R1["pir"]["bo"] + 0.25) < 0.08 \
        and R1["ldh"]["ci_d"][0] > 0 and R1["pir"]["ci_d"][0] < 0 < R1["pir"]["ci_d"][1]
    ok["A safeguards"] = A["k"]["K2"] and A["k"]["K3"] and A["k"]["K4"] and A["v"] is not None and A["v"]["S1"] == "CONFIRMED" and A["v"]["S4"] == "CONFIRMED"
    ok["A spread"] = all(0.75 < v < 1.35 for v in A["ratio"].values())
    ok["A late"] = A["late"]["ldh"]["bc"] > 0.1 and all(np.isfinite(A["late"][c]["se_d"]) for c in ALL) and A["late"]["tob"]["bc"] > 0.1
    say("  the safeguards bite (the [FAIL] lines below are wanted: each is a hand-made bad case):")
    ok["K2 bites"] = not line_k2(A["b_nat"] + 0.002, A["b_nat"]) and line_k2(np.round(A["b_nat"], 3), A["b_nat"])
    ok["K5 bites"] = not line_k5({"C": 500, "O1": 2232, "O2": 90, "O3": 160}) and not line_k1(n, 568, 0.088, True, []) and not line_k1(n, 569, 0.088, True, ["/x/DEMO_F.xpt"]) \
        and not line_k1(n, 569, 0.088, False, []) and not line_k4({**{c: 0 for c in ALL}, "pir": 19}, 30, 200) and line_k4({**{c: 0 for c in ALL}, "pir": 18}, 30, 200)

    say("  WORLD B — the cause field carries nothing (codes permuted among the dead): K3 must fail ([FAIL] wanted) and no verdict may be printed")
    PB = world(rng, n, level, with_tobacco(extra), broken=True)
    mark = len(OUT)
    Bw = analyse(PB, rng, 20, 5, None)
    ok["B stops"] = Bw["v"] is None and not Bw["k"]["K3"] and "E27: UNINFORMATIVE (K3 failed)" in OUT[mark:] and not any(s.startswith(("S1 ", "S4 ")) for s in OUT[mark:])

    say("  WORLD C — null world: tobacco as before, no other factor does anything")
    PC = world(rng, n, level, with_tobacco({}))
    Cw = analyse(PC, rng, 60, 20, None)
    null = ("infl", "pir", "rdw", "alb", "ldh", "waist")
    ok["C not flagged"] = Cw["v"] is not None and all(Cw["R1"][c]["label"] in (UNINF, NOTSHOWN) for c in null) and Cw["v"]["S1"] != "CONFIRMED" and Cw["v"]["S2"] != "CONFIRMED" \
        and all(Cw["R2"][c]["label"] in (UNINF, NOTSHOWN) for c in null)

    say("  POWER")
    nw = 40
    out, sh, false, none, gate = lines_power(power_worlds(rng, n, level, nw), nw)
    ok["power"] = gate and out[0.40][0] >= out[0.25][0] >= out[0.15][0] and sh[0] >= 0.8 and false <= 0.10 and none <= 0.05
    say(f"  sizes of the simulated worlds: {n} people ; deaths in world A: " + " ; ".join(f"{o} {A['deaths'][o]}" for o in ("C", "O1", "O2", "O3")))
    ok["sizes"] = all(abs(A["deaths"][o] / SIM_DEATHS[o] - 1) < 0.25 for o in ("C", "O1", "O2", "O3"))

    # added by the audit: the call sites of the rule, every branch of the verdicts, and the two stops not reached above (K1, K4)
    z = norm.ppf((np.arange(2000) + 0.5) / 2000)
    hand_c, hand_o = {"x": (0.32, 0.02)}, {"x": (0.20, 0.106)}            # other deaths: interval includes 0 ; Delta: interval includes 0 ; power enough
    rw = rows_wald(hand_c, hand_o, ["x"])["x"]
    rb = rows_boot(hand_c, hand_o, {"x": 0.32 + 0.02 * z}, {"x": 0.20 + 0.106 * z}, ["x"])["x"]
    ok["call sites"] = rw["label"] == NOTSHOWN and rw["plain"] and rb["label"] == NOTSHOWN and rb["plain"] and abs(rb["se_d"] - 0.086) < 0.002 \
        and abs(rb["ci_o"][0] + 0.0075) < 0.003 and rb["ci_c"][0] > 0.27 and abs(rw["se_d"] - float(np.hypot(0.02, 0.106))) < 1e-12

    def fake(labels, plain=()):
        return {c: {"label": labels.get(c, UNINF), "plain": c in plain} for c in ALL}

    say("  the verdict rules on hand-made tables (the verdict lines below are not results):")
    v1 = verdicts(fake({}, plain=("pir", "infl")), fake({}))
    v2 = verdicts(fake({"pir": STRONGER, "rdw": SHARED, "alb": NOTSHOWN, "tob": NOTSHOWN}, plain=("pir",)), fake({"waist": NOTSHOWN}))
    v3 = verdicts(fake({"tob": SHARED, "rdw": SHARED, "alb": SHARED, "pir": SHARED}, plain=("tob",)), fake({"tob": SHARED}))
    v4 = verdicts(fake({"cur": SHARED, "pir": STRONGER}, plain=("cur", "pir")), fake({}))
    ok["verdict rules"] = v1 == {"S1": "UNINFORMATIVE", "S2": "UNINFORMATIVE", "S3": "UNINFORMATIVE", "S4": "UNINFORMATIVE", "S5": "REFUTED"} \
        and v2 == {"S1": "REFUTED", "S2": "REFUTED", "S3": "REFUTED", "S4": "REFUTED", "S5": "CONFIRMED"} \
        and v3 == {"S1": "CONFIRMED", "S2": "CONFIRMED", "S3": "CONFIRMED", "S4": "UNINFORMATIVE", "S5": "REFUTED"} \
        and v4["S4"] == "CONFIRMED" and v4["S1"] == "REFUTED"

    say("  K1 failed ([FAIL] not printed here: the flag is passed by hand): nothing may be fitted and no verdict may be printed")
    mark = len(OUT)
    K1w = analyse(PC, rng, 20, 2, None, k1=False)
    ok["K1 stops"] = K1w["v"] is None and OUT[-1] == "E27: UNINFORMATIVE (K1 failed)" and len(OUT) - mark == 4 and "R1" not in K1w

    say("  K4 failed (the limit is set below zero by hand, [FAIL] wanted): coefficients without labels, then no verdict")
    kept = null_limit
    null_limit = lambda n_loops: -1                                      # noqa: E731
    mark = len(OUT)
    try:
        K4w = analyse(PC, rng, 20, 2, None)
    finally:
        null_limit = kept
    new = OUT[mark:]
    ok["K4 stops"] = K4w["v"] is None and not K4w["k"]["K4"] and new[-1] == "E27: UNINFORMATIVE (K4 failed)" and null_limit(200) == 18 \
        and sum("label withheld (safeguard failed)" in s for s in new) == 3 * len(ALL) and not any(lab in s for s in new for lab in (SHARED, NOTSHOWN)) \
        and not any(s.startswith(("S1 ", "S2 ", "S3 ", "S4 ", "S5 ")) for s in new) and not any("label UNINFORMATIVE" in s for s in new)
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    return 0 if all(ok.values()) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    d = Path(sys.argv[1])
    rng = np.random.default_rng(SEED)
    say("E27 — SPECIFICITY: DOES EACH FACTOR OF THE STATISTICAL MODEL GO WITH DEATH FROM CANCER ONLY, OR WITH OTHER DEATHS TOO? "
        "(NHANES 1999-2004 only; unweighted; corrected sample of E21; the cell model is not used)")
    code = 0
    try:
        P, g, same, opened = load(d)
        k1 = line_k1(len(P["cause"]), int((P["cause"] == 2).sum()), g, same, opened)
        analyse(P, rng, N_BOOT, N_NULL, E26_S, k1=k1)
    except Exception as err:                                 # the lines printed so far are kept in the log ; no verdict line follows
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        code = 1
    (HERE.parent / "results" / "specificity_log.txt").write_text("\n".join(OUT) + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
