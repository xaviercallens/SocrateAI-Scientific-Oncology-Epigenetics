#!/usr/bin/env python3
"""E26 — a dual model: a statistical model from the top beside the cell model from below, and self-adjustment.

Pre-registration: protocol/PREREG-E26-dual-model.md

M  the cell model of E17, frozen (expected deaths per one-year interval since the examination, entry effect included)
S  a Poisson model on the same intervals (flexible parametric survival model), same information
D  the Poisson model with the expectation of M as offset: the statistical layer learns only what M misses
Fitted on the people examined in 1999-2004; read on those examined in 2005-2014.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/dual_model.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/dual_model.py POOL        (one run)
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import cell_size_energy as e23  # noqa: E402
import cell_weight_prostate as cw  # noqa: E402
import dual  # noqa: E402
from autoresearch_income_diet import concordance  # noqa: E402
from cell_weight_prostate import BASE_A, sub  # noqa: E402
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT = []
KNOTS = np.array([45.0, 60.0, 70.0, 80.0])
NAMES = ["level", "age (per 10 years)", "age, curve 1", "age, curve 2", "man", "former smoker", "current smoker", "tobacco dose", "years smoked (per 10)",
         "inflammation composite", "first year after the examination", "years 1 to 5 after the examination"]
BAR_V3 = float(chi2.isf(0.05, len(NAMES) - 1))
YEAR0 = [1999 + 2 * w for w in range(8)]                 # first year of each wave ; examinations dated at the middle (year + 1)
FIRST_LATE, STRENGTH = 3, 50.0
MODELS = ("M", "S", "D")
LABEL = {"M": "M cell model, frozen", "S": "S statistical model", "D": "D dual model"}


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- intervals and the three models
def table(th, P, D):
    """one-year intervals since the examination, with the expectation of the cell model in each."""
    p, a, b, ev = dual.intervals(P["follow"], P["e"])
    J = int(np.ceil(P["follow"].max())) + 1
    C = np.column_stack([cw.cumrate(th, D, BASE_A, t1=D["t0"] + np.minimum(float(j), P["follow"])) for j in range(J + 1)])
    j = np.rint(a).astype(int)
    m = np.maximum(C[p, j + 1] - C[p, j], 1e-300)
    return {"p": p, "a": a, "b": b, "e": ev, "m": m, "X": features(P, p, a, b)}


def features(P, p, a, b):
    age = P["age"][p] + (a + b) / 2
    return np.column_stack([np.ones(len(p)), dual.rcs(age / 10, KNOTS / 10), P["male"][p], P["former"][p], P["cur"][p], P["dose"][p], P["dur"][p], P["infl"][p],
                            (a < 1 - 1e-9).astype(float), ((a >= 1 - 1e-9) & (a < 5 - 1e-9)).astype(float)])


def rows_of(T, mask_people):
    k = mask_people[T["p"]]
    return {key: v[k] for key, v in T.items()}


def fit_models(T):
    """-> coefficients of S, of D, of M with a free level, and the likelihood ratio of D against M with a free level."""
    bS, _ = dual.poisson_fit(T["X"], T["e"], np.log(T["b"] - T["a"]))
    bD, llD = dual.poisson_fit(T["X"], T["e"], np.log(T["m"]))
    b0, ll0 = dual.poisson_fit(T["X"][:, :1], T["e"], np.log(T["m"]))
    return bS, bD, float(b0[0]), float(2 * (llD - ll0))


def predict(T, bS, bD):
    return {"M": T["m"], "S": dual.poisson_mean(T["X"], bS, np.log(T["b"] - T["a"])), "D": dual.poisson_mean(T["X"], bD, np.log(T["m"]))}


def score(P, T, mu, people):
    """-> {model: (deaths, expected, log-likelihood, concordance)} on the people of the mask."""
    k = people[T["p"]]
    n = len(P["e"])
    out = {}
    for name in MODELS:
        E = np.bincount(T["p"][k], mu[name][k], minlength=n)[people]
        f, e = P["follow"][people], P["e"][people]
        out[name] = (float(e.sum()), float(E.sum()), dual.poisson_loglik(T["e"][k], mu[name][k]), float(concordance(E / f, f, e.astype(bool))))
    return out


def adjust(P, T, mu):
    """self-adjustment wave by wave: -> {model: [(wave, factor, O known, E known, O, E)]} for the waves after the first late one."""
    out = {name: [] for name in MODELS}
    w = P["wave"][T["p"]]
    for k in range(FIRST_LATE + 1, len(YEAR0)):
        known = np.zeros(len(w), bool)
        for j in range(FIRST_LATE, k):
            known |= (w == j) & (T["b"] <= YEAR0[k] - (YEAR0[j] + 1.0) + 1e-9)
        target = w == k
        for name in MODELS:
            o, e = float(T["e"][known].sum()), float(mu[name][known].sum())
            out[name].append((k, dual.shrunk_factor(o, e, STRENGTH), o, e, float(T["e"][target].sum()), float(mu[name][target].sum())))
    return out


def pooled(adj):
    """-> {model: (O/E frozen, O/E adjusted)} over the adjusted waves."""
    res = {}
    for name, rows in adj.items():
        O = sum(r[4] for r in rows)
        res[name] = (O / sum(r[5] for r in rows), O / sum(r[1] * r[5] for r in rows))
    return res


# ---------------------------------------------------------------- printed lines and verdicts
def line_model(name, s):
    r, lo, hi = dual.observed_expected(s[0], s[1])
    say(f"    {LABEL[name].ljust(22)} {int(s[0]):>5} deaths, {s[1]:8.1f} expected : observed/expected {r:.3f} [{lo:.3f}, {hi:.3f}] ; "
        f"log-likelihood {s[2]:.2f} ; concordance {s[3]:.4f}")


def verdicts_123(sc, lr):
    v1 = sc["D"][2] > sc["M"][2] + 2 and sc["D"][2] > sc["S"][2] + 2
    say(f"V1 (the dual model beats both M and S out of sample by more than 2: {sc['D'][2] - sc['M'][2]:+.2f} over M, {sc['D'][2] - sc['S'][2]:+.2f} over S): "
        f"{'CONFIRMED' if v1 else 'REFUTED'}")
    d = abs(sc["M"][3] - sc["S"][3])
    say(f"V2 (the two constructions agree: concordances of M and S differ by {d:.4f}, under 0.005): {'CONFIRMED' if d < 0.005 else 'REFUTED'}")
    say(f"V3 (the statistical layer sees something the cell model misses: likelihood ratio {lr:.2f}, bar {BAR_V3:.2f}): {'CONFIRMED' if lr > BAR_V3 else 'REFUTED'}")
    return v1, d < 0.005, lr > BAR_V3


def lines_adjust(adj, wave_labels):
    for name in MODELS:
        say(f"    {LABEL[name]}")
        for k, f, o, e, O, E in adj[name]:
            say(f"       {wave_labels[k]}: known when the wave began {int(o):>4} deaths for {e:7.1f} expected -> factor {f:.3f} ; "
                f"in the wave {int(O):>4} deaths, {E:7.1f} expected : observed/expected {O / E:.3f} frozen, {O / (f * E):.3f} adjusted")


def verdicts_45(po):
    closer = {n: abs(po[n][1] - 1) < abs(po[n][0] - 1) for n in MODELS}
    say("  pooled over the adjusted waves: " + " ; ".join(f"{n} {po[n][0]:.3f} frozen, {po[n][1]:.3f} adjusted" for n in MODELS))
    v4 = all(closer.values())
    say(f"V4 (self-adjustment brings observed/expected closer to 1 for all three models: {', '.join(n for n in MODELS if closer[n]) or 'none'}): "
        f"{'CONFIRMED' if v4 else 'REFUTED'}")
    v5 = all(0.90 <= po[n][1] <= 1.10 for n in MODELS)
    say(f"V5 (after self-adjustment each model lies within 0.90 to 1.10): {'CONFIRMED' if v5 else 'REFUTED'}")
    return v4, v5


def line_coefficients(bS, bD):
    say("  coefficients (S: logarithm of the rate ; D: correction to the cell model, zero means nothing to correct):")
    for i, nm in enumerate(NAMES):
        say(f"       {nm.ljust(36)} S {bS[i]:+.3f}   D {bD[i]:+.3f}")


def lines_calibration(P, T, mu, people):
    n = len(P["e"])
    k = people[T["p"]]
    E = np.bincount(T["p"][k], mu["D"][k], minlength=n)[people]
    e = P["e"][people]
    first = k & (T["a"] < 1e-9)                                   # ranked by the rate predicted for the first interval: it does not depend on the outcome
    rate = np.bincount(T["p"][first], mu["D"][first] / (T["b"][first] - T["a"][first]), minlength=n)[people]
    order = np.argsort(rate)
    say("  calibration of D by tenth of the rate predicted at the examination (deaths observed / expected over the follow-up):")
    groups = [(float(e[g].sum()), float(E[g].sum())) for g in np.array_split(order, 10)]
    say("       " + " ; ".join(f"{int(o)}/{x:.0f}" for o, x in groups))
    return groups


# ---------------------------------------------------------------- looking ahead for a profile (invented people)
def risk_ahead(th, bS, prof, ages, horizon=10):
    """ten-year risk of death from cancer by age, under M (no entry effect) and under S (beyond five years after an examination)."""
    ages = np.asarray(ages, float)
    n = len(ages)
    start, stop = prof["start"], prof["stop"]
    D = {"male": np.full(n, prof["male"]), "Z_dose": np.full(n, prof["dose"]), "Z_infl": np.full(n, prof["infl"]),
         "smk_on": np.full(n, start), "smk_off": np.full(n, stop), "t0": ages}
    rm = 1 - np.exp(-(cw.Hcum(th, ages + horizon, D, BASE_A) - cw.Hcum(th, ages, D, BASE_A)))
    smoker = np.isfinite(start) & (start < ages)
    P = {"age": ages, "male": D["male"], "former": (smoker & (stop <= ages)).astype(float), "cur": (smoker & (stop > ages)).astype(float),
         "dose": D["Z_dose"], "dur": np.where(smoker, (np.minimum(stop, ages) - start) / 10, 0.0), "infl": D["Z_infl"]}
    tot = np.zeros(n)
    for j in range(horizon):
        X = features(P, np.arange(n), np.full(n, 5.0 + j), np.full(n, 6.0 + j))
        X[:, 1:4] = dual.rcs((ages + j + 0.5) / 10, KNOTS / 10)
        tot += dual.poisson_mean(X, bS)
    return rm, 1 - np.exp(-tot)


def lines_profiles(th, bS, profiles):
    ages = np.arange(40.0, 81.0, 1.0)
    ref_m, ref_s = risk_ahead(th, bS, profiles[0][1], np.array([60.0]))
    say(f"  looking ahead, invented profiles (ten-year risk of death from any cancer ; reference: {profiles[0][0]} at 60: M {100 * ref_m[0]:.2f} %, S {100 * ref_s[0]:.2f} %)")
    out = []
    for name, prof in profiles:
        rm, rs = risk_ahead(th, bS, prof, ages)
        am, as_ = dual.age_at_threshold(ages, rm, ref_m[0]), dual.age_at_threshold(ages, rs, ref_s[0])
        at = lambda r: " / ".join(f"{100 * r[int(a - 40)]:.2f}" for a in (50, 60, 70))
        say(f"       {name.ljust(44)} at 50 / 60 / 70: M {at(rm)} % ; S {at(rs)} % ; reaches the reference risk at age M {am:.0f}, S {as_:.0f}")
        out.append((am, as_))
    return out


# ---------------------------------------------------------------- the whole analysis (real data and self-test)
def analyse(th, P, D, wave_labels, profiles):
    T = table(th, P, D)
    n = len(P["e"])
    whole = cw.cumrate(th, D, BASE_A)
    add = float(np.max(np.abs(np.bincount(T["p"], T["m"], minlength=n) / whole - 1)))
    early, late = P["wave"] < FIRST_LATE, P["wave"] >= FIRST_LATE
    bS, bD, lvl, lr = fit_models(rows_of(T, early))
    mu = predict(T, bS, bD)
    sc = score(P, T, mu, late)
    oe_m = sc["M"][0] / sc["M"][1]
    say(f"  {n} adults, {int(P['e'].sum())} cancer deaths ; fitted on {int(early.sum())} examined in the first three waves ({int(P['e'][early].sum())} deaths) ; "
        f"read on {int(late.sum())} examined later ({int(P['e'][late].sum())} deaths) ; {len(T['p'])} one-year intervals")
    say(f"  intervals add up to the person-level expectation of M: largest relative difference {add:.1e} ; M on the later waves: observed/expected {oe_m:.3f}")
    say(f"  on the fitting waves, M with a free level: level x {np.exp(lvl):.3f}")
    line_coefficients(bS, bD)
    say("  out of sample (later waves, models frozen):")
    for name in MODELS:
        line_model(name, sc[name])
    v123 = verdicts_123(sc, lr)
    say("  self-adjustment, wave by wave (level only ; what was knowable when the wave began):")
    adj = adjust(P, T, mu)
    lines_adjust(adj, wave_labels)
    po = pooled(adj)
    v45 = verdicts_45(po)
    cal = lines_calibration(P, T, mu, late)
    ages = lines_profiles(th, bS, profiles)
    return {"add": add, "oe_m": oe_m, "bS": bS, "bD": bD, "lr": lr, "sc": sc, "po": po, "v": v123 + v45, "ages": ages, "cal": cal}


def profiles_from(P):
    never = (P["former"] == 0) & (P["cur"] == 0)
    d0, d1 = float(np.median(P["dose"][never])), float(np.median(P["dose"][P["cur"] == 1]))
    return [("woman, never smoked", {"male": 0.0, "start": np.inf, "stop": np.inf, "dose": d0, "infl": 0.0}),
            ("man, never smoked", {"male": 1.0, "start": np.inf, "stop": np.inf, "dose": d0, "infl": 0.0}),
            ("man, smoking since 18", {"male": 1.0, "start": 18.0, "stop": np.inf, "dose": d1, "infl": 0.0}),
            ("man, smoked from 18 to 40", {"male": 1.0, "start": 18.0, "stop": 40.0, "dose": d0, "infl": 0.0})]


# ---------------------------------------------------------------- self-test
def world(rng, n, th, drift, former_effect):
    import coupling_loop as c25
    t0 = rng.uniform(30, 80, n)
    smk = rng.random(n) < 0.45
    start = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 6), np.inf)
    quit_ = smk & (rng.random(n) < 0.5)
    stop = np.where(quit_, start + 5 + rng.random(n) * np.maximum(t0 - start - 5.5, 0.1), np.inf)
    wave = rng.integers(0, 8, n)
    D = {"male": (rng.random(n) < 0.5).astype(float), "Z_dose": np.abs(rng.normal(0.7, 0.4, n)) + 0.4 * smk, "Z_infl": rng.normal(0, 1, n),
         "smk_on": start, "smk_off": stop, "t0": t0, "Z_late": (wave >= FIRST_LATE).astype(float), "Z_former": quit_.astype(float)}
    spec = BASE_A + [("Z", "late", "r"), ("Z", "former", "r")]
    t1, e = c25.simulate(np.concatenate([th, [drift, former_effect]]), D, spec, rng)
    fmax = 20.0 - 2.0 * wave                                         # follow-up ends at the same calendar date for everyone
    e = np.where(t1 - t0 > fmax, 0.0, e)
    t1 = np.minimum(t1, t0 + fmax)
    D["t1"], D["e"] = t1, e
    P = {"age": t0, "male": D["male"], "former": quit_.astype(float), "cur": (smk & ~quit_).astype(float), "dose": D["Z_dose"],
         "dur": np.where(smk, (np.minimum(stop, t0) - start) / 10, 0.0), "infl": D["Z_infl"], "follow": t1 - t0, "e": e, "wave": wave}
    return P, D


def selftest() -> int:
    rng = np.random.default_rng(26)
    th = np.array([-2.6, -2.1, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.35, 0.5, 0.3])
    labels = [f"{y}-{y + 1}" for y in YEAR0]
    ok = [len(NAMES) == 12, abs(BAR_V3 - 19.675) < 0.01]
    i = NAMES.index("former smoker")
    say("SELFTEST (simulated people)\n  world A: former smokers at rate x exp(+0.35), which the frozen cell model does not know ; no drift")
    P, D = world(rng, 40000, th, 0.0, 0.35)
    A = analyse(th, P, D, labels, profiles_from(P))
    top = sum(o for o, _ in A["cal"][7:]) / sum(x for _, x in A["cal"][7:])
    ok += [A["add"] < 1e-6, abs(A["bD"][i] - 0.35) < 0.15, A["v"][2], A["sc"]["D"][2] > A["sc"]["M"][2] + 2, abs(top - 1) < 0.15,
           A["ages"][2][0] < 60, abs(A["ages"][0][0] - 60) < 1e-6, abs(A["ages"][0][1] - 60) < 1e-6]
    say("  world B: later waves at rate x exp(-0.25) ; nothing missing from the cell model")
    P, D = world(rng, 40000, th, -0.25, 0.0)
    B = analyse(th, P, D, labels, profiles_from(P))
    ok += [B["v"][3], all(B["po"][n][0] < 0.9 for n in MODELS), all(B["po"][n][1] > B["po"][n][0] + 0.03 for n in MODELS)]
    say("  world C: no drift, nothing missing from the cell model")
    P, D = world(rng, 40000, th, 0.0, 0.0)
    C = analyse(th, P, D, labels, profiles_from(P))
    ok += [not C["v"][2], not C["v"][0], all(abs(C["po"][n][1] - C["po"][n][0]) < 0.05 for n in MODELS), abs(C["oe_m"] - 1) < 0.07, all(0.85 < C["po"][n][1] < 1.15 for n in MODELS),
           abs(sum(o for o, _ in C["cal"][7:]) / sum(x for _, x in C["cal"][7:]) - 1) < 0.12]
    # the adjustment uses only what was knowable: hand-made case
    Pm = {"wave": np.array([3, 3, 4, 5]), "e": np.array([1.0, 0.0, 1.0, 0.0]), "follow": np.array([0.5, 3.0, 2.0, 1.0])}
    p, a, b, ev = dual.intervals(Pm["follow"], Pm["e"])
    Tm = {"p": p, "a": a, "b": b, "e": ev}
    adj = adjust(Pm, Tm, {n: np.full(len(p), 0.5) for n in MODELS})
    k4, k5 = adj["M"][0], adj["M"][1]
    ok += [k4[0] == 4 and k4[2] == 1.0 and abs(k4[3] - 1.0) < 1e-12,            # for 2007: wave 2005 followed one year (two intervals of expectation 0.5)
           k5[0] == 5 and k5[2] == 1.0 and abs(k5[3] - 2.5) < 1e-12,            # for 2009: wave 2005 three years (4 intervals), wave 2007 one year (1 interval)
           abs(k4[1] - dual.shrunk_factor(1.0, 1.0, STRENGTH)) < 1e-12]
    po = pooled({"M": [(4, 0.5, 0, 0, 10.0, 20.0), (5, 1.0, 0, 0, 5.0, 5.0)]})
    ok += [abs(po["M"][0] - 15 / 25) < 1e-12, abs(po["M"][1] - 15 / 15) < 1e-12]
    print("SELFTEST", "PASS" if all(ok) else "FAIL", ok)
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    d = Path(sys.argv[1])
    say("E26 — A DUAL MODEL: STATISTICAL FROM THE TOP, CELL MODEL FROM BELOW, AND SELF-ADJUSTMENT (death from cancer; NHANES 1999-2014; unweighted; corrected sample of E21)")
    df, D, th, oe = e23.base(d)
    k1 = f"{np.exp(th[2]):.3f}" == "0.088" and f"{oe:.3f}" == "0.937"
    say(f"[{'PASS' if k1 else 'FAIL'}] K1 the base model reproduces the corrected run of E21: g {np.exp(th[2]):.3f} (0.088), observed/expected on 2005-2014 {oe:.3f} (0.937)")
    labels = sorted(set(df["wave"]))
    wave = df["wave"].map({w: i for i, w in enumerate(labels)}).to_numpy()
    P = {"age": D["t0"], "male": D["male"], "former": df["former"].to_numpy(float), "cur": df["cur"].to_numpy(float), "dose": D["Z_dose"],
         "dur": df["dur"].to_numpy(float), "infl": D["Z_infl"], "follow": D["t1"] - D["t0"], "e": D["e"], "wave": wave}
    keep = P["follow"] > 0
    if not keep.all():
        say(f"  {int((~keep).sum())} people with no follow-up left out")
        P, D = {k: v[keep] for k, v in P.items()}, sub(D, keep)
    if k1:
        A = analyse(th, P, D, labels, profiles_from(P))
        k2 = A["add"] < 1e-6 and f"{A['oe_m']:.3f}" == "0.937"
        say(f"[{'PASS' if k2 else 'FAIL'}] K2 the intervals add up (largest relative difference {A['add']:.1e}) and M gives observed/expected {A['oe_m']:.3f} (0.937) on the later waves")
        if not k2:
            say("E26: UNINFORMATIVE (K2 failed)")
    else:
        say("E26: UNINFORMATIVE (K1 failed)")
    (HERE.parent / "results" / "dual_model_log.txt").write_text("\n".join(OUT) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
