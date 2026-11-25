#!/usr/bin/env python3
"""E47 — the cell model with the growth of clones measured instead of fitted (protocol/PREREG-E47-measured-growth.md)

    python3 sim/measured_growth.py --selftest
    python3 sim/measured_growth.py POOL_DIR            # one run only; writes results/measured_growth_log.txt

Question. The cell model M (E17, corrected in E21) fits the net growth of an initiated clone, g = 0.088 per year, to ages
at death from cancer. E22 measured the growth of blood clones directly: median 0.069 per year. Is g = 0.069 compatible
with the deaths, in model C2, on the pooled waves 1999-2014?

Order of the run (the real outcome is set against g = 0.069 only after every control and gate has passed):
  K1 counts ; K2 the cheaper fit reproduces the published E21 fit on 1999-2004 ; K3 the design equals the preflight's ;
  G1 type I error and G2 power on simulated worlds ; then M1, the likelihood ratio of g = 0.069 on the real deaths.
Unweighted. Death from cancer, all types. Compatibility is not proof. Not a tool for a person.
"""
from __future__ import annotations

import os
import sys
import time
import warnings
from pathlib import Path

os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")              # the corrected sample of E21
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np                       # noqa: E402
import cell_fast_fit as F                # noqa: E402
import e47_preflight_v2 as V             # noqa: E402
import e47_threshold_preflight as P      # noqa: E402

C = F.C
LOG = Path(__file__).resolve().parent.parent / "results" / "measured_growth_log.txt"
G0 = 0.069                               # E22, file 1 (Fabre et al. 2022), median growth of the mutated fraction
THRESHOLD = 3.84                         # registered: the larger of 3.84 and the calibrated value of the preflights
N_NULL, N_ALT, G_ALT, GATE_SEED, WORKERS = 100, 60, 0.088, 4749, 7
TYPE1_MAX, POWER_MIN = 0.10, 0.80
K1 = {"n": 31275, "deaths": 1035, "n_early": 11490, "deaths_early": 569, "n_late": 19785, "deaths_late": 466}
K2 = {"loglik": -3364.74, "tol": 0.05, "g": "0.088", "e2": "+0.219", "oe": "0.937"}
READ_G = (0.060, 0.076, 0.040)           # ends of the E22 interval of file 1, and the median of file 2
GRID = np.round(np.arange(0.050, 0.1301, 0.005), 3)
N_BOOT, BOOT_SEED = 500, 2026
START = P.truth(0.088)                   # the registered E21 numbers, rounded as printed


def k1_ok(D):
    e, early = D["e"], D["early"]
    got = {"n": len(e), "deaths": int(e.sum()), "n_early": int(early.sum()), "deaths_early": int(e[early].sum()),
           "n_late": int((~early).sum()), "deaths_late": int(e[~early].sum())}
    return got == K1, got


def k2_ok(loglik, g, e2, oe):
    return (abs(loglik - K2["loglik"]) <= K2["tol"] and f"{g:.3f}" == K2["g"] and f"{e2:+.3f}" == K2["e2"]
            and f"{oe:.3f}" == K2["oe"])


def k3_ok(D, Dp):
    keys = ("male", "dose", "infl", "s0", "s1", "t0", "t1")
    return all(len(D[k]) == len(Dp[k]) and np.array_equal(D[k], Dp[k]) for k in keys)


def gates(lr_null, lr_alt):
    """G1: share of null worlds above the threshold at most 0.10 ; G2: share of alternative worlds above it at least 0.80."""
    t1 = float(np.mean(np.asarray(lr_null) > THRESHOLD))
    pw = float(np.mean(np.asarray(lr_alt) > THRESHOLD))
    ratios_ok = bool(min(np.min(lr_null), np.min(lr_alt)) >= -1e-6)
    return t1 <= TYPE1_MAX and ratios_ok, pw >= POWER_MIN and ratios_ok, t1, pw


def verdict(controls_ok, g1, g2, lr):
    """UNINFORMATIVE if a control or gate fails (lr is then not looked at) ; REFUTED if the ratio exceeds the threshold."""
    if not (controls_ok and g1 and g2):
        return "UNINFORMATIVE"
    if not (np.isfinite(lr) and lr >= -1e-6):        # audit: a NaN or negative ratio must not read as NOT REFUTED
        return "UNINFORMATIVE"
    return "REFUTED" if lr > THRESHOLD else "NOT REFUTED"


def sub(D, mask):
    return {k: v[mask] for k, v in D.items()}


def restricted(D, g, start):
    """Best fit of C2 with g fixed, from `start` moved to g."""
    s = np.array(start, float).copy()
    s[2] = np.log(g)
    th, val, _ = F.fit(D, [i for i in F.CELL if i != 2], s)
    return th, val


def profile_interval(grid, lr):
    """Ends of the set of g on the grid whose likelihood ratio is at most the threshold, by linear interpolation."""
    grid, lr = np.asarray(grid, float), np.asarray(lr, float)
    inside = lr <= THRESHOLD
    if not inside.any():
        return np.nan, np.nan
    i, j = np.flatnonzero(inside)[[0, -1]]
    lo = grid[i] if i == 0 else grid[i - 1] + (grid[i] - grid[i - 1]) * (lr[i - 1] - THRESHOLD) / (lr[i - 1] - lr[i])
    hi = grid[j] if j == len(grid) - 1 else grid[j] + (grid[j + 1] - grid[j]) * (THRESHOLD - lr[j]) / (lr[j + 1] - lr[j])
    return float(lo), float(hi)


def load(d: Path):
    """The pooled sample of E17/E21 with the outcome: the preflight's design (same code) plus deaths and wave."""
    import mechanistic_model_v4 as m4  # noqa: F401  (kept: same import side effects as E17)
    from mechanistic_model_v2 import years_smoked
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
    df["start"] = C.age_started(d, WAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    unknown = smoker & np.isnan(start)
    ongoing = smoker & (df["cur"].to_numpy(float) == 1)
    age = df["age"].to_numpy(float)
    return {"male": df["male"].to_numpy(float), "dose": df["dose"].to_numpy(float), "infl": df["infl"].to_numpy(float),
            "s0": np.where(smoker & ~unknown, start, np.inf),
            "s1": np.where(smoker & ~unknown & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf),
            "t0": age, "t1": age + df["t"].to_numpy(float) / 12, "e": df["cancer"].to_numpy(float),
            "early": df["wave"].isin(waves[:3]).to_numpy()}


def analysis(D, out, simulate_gates=True, gate_plan=None):
    """Everything after loading. `D` holds the outcome ; it is set against g = 0.069 only at the step marked M1."""
    say = lambda s="": print(s, file=out, flush=True)
    early = D["early"]
    De, Dl = sub(D, early), sub(D, ~early)
    design_only = {k: D[k] for k in ("male", "dose", "infl", "s0", "s1", "t0", "t1")}

    say("CONTROLS (a failed control or gate means UNINFORMATIVE: the ratio M1 is then not computed)")
    ok1, got = k1_ok(D)
    say(f"[{'PASS' if ok1 else 'FAIL'}] K1 counts: {got['n']} adults, {got['deaths']} cancer deaths ; 1999-2004 {got['n_early']}, {got['deaths_early']} ; "
        f"2005-2014 {got['n_late']}, {got['deaths_late']} (registered: {K1['n']}, {K1['deaths']} ; {K1['n_early']}, {K1['deaths_early']} ; {K1['n_late']}, {K1['deaths_late']})")
    the, ne, _ = F.fit(De, F.CELL, START)
    oe = Dl["e"].sum() / C.cumrate(the, Dl).sum()
    ok2 = k2_ok(-ne, np.exp(the[2]), the[9], oe)
    say(f"[{'PASS' if ok2 else 'FAIL'}] K2 the cheaper fit reproduces E21 on 1999-2004: log-likelihood {-ne:.2f} ({K2['loglik']:.2f}, tolerance {K2['tol']}) ; "
        f"g {np.exp(the[2]):.3f} ({K2['g']}) ; e2 {the[9]:+.3f} ({K2['e2']}) ; observed/expected 2005-2014 {oe:.3f} ({K2['oe']})")
    ok3 = True
    if simulate_gates and gate_plan is None:
        ok3 = k3_ok(D, analysis.preflight_design)
        say(f"[{'PASS' if ok3 else 'FAIL'}] K3 the design (covariates, ages, follow-up) is identical to the one the preflights simulated on")
    controls = ok1 and ok2 and ok3
    if not controls:
        say("\nVERDICT M1: UNINFORMATIVE (a control failed ; the ratio was not computed)")
        return "UNINFORMATIVE"

    plan = gate_plan or (("null", G0, N_NULL), ("alt88", G_ALT, N_ALT))
    say(f"\nGATES ON SIMULATED WORLDS (real design, simulated deaths ; {plan[0][2]} worlds at g = {G0}, {plan[1][2]} at g = {plan[1][1]} ; seed {GATE_SEED})")
    V.SEED = GATE_SEED
    res = V.run(design_only, plan, WORKERS, out=open(os.devnull, "w"))
    lr0, lr1 = res["null"][:, 3], res[plan[1][0]][:, 3]
    g1, g2, t1, pw = gates(lr0, lr1)
    say(f"[{'PASS' if g1 else 'FAIL'}] G1 type I error: {int(np.sum(lr0 > THRESHOLD))} of {len(lr0)} null worlds above {THRESHOLD} = {t1:.3f} (at most {TYPE1_MAX}) ; "
        f"mean ratio {lr0.mean():.3f} ; smallest ratio {min(lr0.min(), lr1.min()):.4f} (none negative)")
    say(f"[{'PASS' if g2 else 'FAIL'}] G2 power at g = {plan[1][1]}: {int(np.sum(lr1 > THRESHOLD))} of {len(lr1)} = {pw:.3f} (at least {POWER_MIN})")
    if not (g1 and g2):
        say("\nVERDICT M1: UNINFORMATIVE (a gate failed ; the ratio was not computed)")
        return "UNINFORMATIVE"

    say("\nM1 — IS g = 0.069 PER YEAR COMPATIBLE WITH THE DEATHS (model C2, pooled 1999-2014)")
    lr, full, restr = F.likelihood_ratio(D, G0, START)
    desc = lambda th: (f"r (women) {np.exp(th[0]):.3g} ; men/women {np.exp(th[1] - th[0]):.2f} ; g {np.exp(th[2]):.4f} ; rho {np.exp(th[3]):.3g} ; m {th[4]:.3f} ; "
                       f"p {th[5]:.3f} ; b {C.expit(th[6]):.2f} ; s {np.exp(th[7]):.1f} ; smoking x {np.exp(th[9]):.2f} on g")
    say(f"  g free : log-likelihood {-F.nll_full(full, D):.2f} ; {desc(full)}")
    say(f"  g fixed: log-likelihood {-F.nll_full(restr, D):.2f} ; {desc(restr)}")
    say(f"  likelihood ratio {lr:.2f} against the threshold {THRESHOLD}")
    v = verdict(True, g1, g2, lr)
    say(f"M1 (g = 0.069 is rejected if the ratio exceeds {THRESHOLD}): {v}")

    say("\nREAD-OUTS (no verdict ; written before the result, computed after it)")
    lrs = []
    for g in GRID:
        _, val = restricted(D, g, full)
        lrs.append(2 * (val - F.nll_full(full, D)))
    lo, hi = profile_interval(GRID, lrs)
    say(f"  R1 fitted g on the pooled waves: {np.exp(full[2]):.4f} per year ; values of g not rejected at {THRESHOLD}: {lo:.3f} to {hi:.3f} "
        f"(grid {GRID[0]:.3f} to {GRID[-1]:.3f} by 0.005 ; an end on the edge of the grid is a bound, not an estimate)")
    say("     ratio by g: " + " ; ".join(f"{g:.3f}: {x:.2f}" for g, x in zip(GRID, lrs)))
    for g in READ_G:
        _, val = restricted(D, g, full)
        say(f"  R2 likelihood ratio of g = {g:.3f}: {2 * (val - F.nll_full(full, D)):.2f}")
    for label, Dp in (("1999-2004", De), ("2005-2014", Dl)):
        x, fu, _ = F.likelihood_ratio(Dp, G0, START)
        say(f"  R3 {label} alone: fitted g {np.exp(fu[2]):.4f} ; likelihood ratio of g = 0.069: {x:.2f} (no gate ; half the deaths)")
    thr, _ = restricted(De, G0, the)
    E = C.cumrate(thr, Dl)
    rng = np.random.default_rng(BOOT_SEED)
    bs = []
    for _ in range(N_BOOT):
        i = rng.integers(0, len(E), len(E))
        bs.append(Dl["e"][i].sum() / E[i].sum())
    blo, bhi = np.percentile(bs, [2.5, 97.5])
    say(f"  R4 back-test with g fixed at 0.069, fitted on 1999-2004, read on 2005-2014: observed/expected {Dl['e'].sum() / E.sum():.3f} [{blo:.3f}, {bhi:.3f}] "
        f"({int(Dl['e'].sum())} observed, {E.sum():.1f} expected) ; with g free {oe:.3f}")
    say(f"  R5 what moves when g is fixed (pooled): r x {np.exp(restr[0] - full[0]):.2f} ; rho x {np.exp(restr[3] - full[3]):.2f} ; "
        f"smoking factor on g {np.exp(full[9]):.2f} -> {np.exp(restr[9]):.2f}")

    say("\n" + "=" * 78)
    if v == "REFUTED":
        say("VERDICT M1: REFUTED — within model C2 the deaths reject g = 0.069 per year ; the measured growth of blood clones cannot replace the fitted g")
    else:
        say("VERDICT M1: NOT REFUTED — within model C2 the deaths do not reject g = 0.069 per year (compatible is not confirmed ; see the power read on the gates)")
    return v


analysis.preflight_design = None


def selftest() -> int:
    global K1, K2, GRID, N_BOOT
    import io
    ok = {}
    # verdict table
    ok["verdict table"] = (verdict(True, True, True, 3.85) == "REFUTED" and verdict(True, True, True, 3.84) == "NOT REFUTED"
                           and verdict(True, True, True, 0.0) == "NOT REFUTED" and verdict(False, True, True, 99) == "UNINFORMATIVE"
                           and verdict(True, False, True, 99) == "UNINFORMATIVE" and verdict(True, True, False, 0) == "UNINFORMATIVE"
                           and verdict(True, True, True, float("nan")) == "UNINFORMATIVE" and verdict(True, True, True, -0.5) == "UNINFORMATIVE")
    # gates at their bounds
    n10 = np.r_[np.full(10, 4.0), np.full(90, 1.0)]
    n11 = np.r_[np.full(11, 4.0), np.full(89, 1.0)]
    a48 = np.r_[np.full(48, 9.0), np.full(12, 1.0)]
    a47 = np.r_[np.full(47, 9.0), np.full(13, 1.0)]
    ok["gates"] = (gates(n10, a48)[:2] == (True, True) and gates(n11, a48)[0] is False and gates(n10, a47)[1] is False
                   and gates(np.r_[n10[:-1], -0.01], a48)[:2] == (False, False) and abs(gates(n10, a48)[2] - 0.10) < 1e-12)
    # registered constants
    ok["constants"] = (G0 == 0.069 and THRESHOLD == 3.84 and (N_NULL, N_ALT, G_ALT) == (100, 60, 0.088) and (TYPE1_MAX, POWER_MIN) == (0.10, 0.80)
                       and K1 == {"n": 31275, "deaths": 1035, "n_early": 11490, "deaths_early": 569, "n_late": 19785, "deaths_late": 466}
                       and K2["loglik"] == -3364.74 and READ_G == (0.060, 0.076, 0.040) and len(GRID) == 17 and GRID[0] == 0.05 and GRID[-1] == 0.13
                       and F.BFGS == {"gtol": 1e-5, "maxiter": 200} and F.POLISH == {"maxfev": 120, "xatol": 1e-5, "fatol": 1e-6}
                       and F.CELL == [2, 3, 6, 7, 9] and F.LIN == [0, 1, 4, 5])
    # K2 rule
    ok["K2 rule"] = (k2_ok(-3364.74, 0.0881, 0.2188, 0.9372) and k2_ok(-3364.78, 0.088, 0.219, 0.937) and not k2_ok(-3364.80, 0.088, 0.219, 0.937)
                     and not k2_ok(-3364.74, 0.0886, 0.219, 0.937) and not k2_ok(-3364.74, 0.088, 0.2196, 0.937) and not k2_ok(-3364.74, 0.088, 0.219, 0.9376))
    # profile interval
    g = np.array([0.05, 0.06, 0.07, 0.08, 0.09])
    lo, hi = profile_interval(g, [10.0, 5.84, 1.84, 0.0, 7.68])
    ok["profile interval"] = (abs(lo - 0.065) < 1e-9 and abs(hi - 0.085) < 1e-9 and profile_interval(g, [0, 0, 0, 0, 0]) == (0.05, 0.09)
                              and np.isnan(profile_interval(g, [9, 9, 9, 9, 9])[0]))

    # a made-up world: design, deaths simulated at g = 0.088, an "early" half
    def world(g_true, seed, n=9000):
        rng = np.random.default_rng(seed)
        smk = rng.random(n) < 0.45
        t0 = rng.uniform(40, 80, n)
        s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
        s1 = np.where(smk & (rng.random(n) < 0.5), s0 + rng.uniform(0, 1, n) * (t0 - s0), np.inf)
        D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
             "s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(8, 20, n)}
        W = P.simulate(V.world_truth(g_true, D), D, rng)
        W["early"] = rng.random(n) < 0.4
        return W

    keep = (K1, K2, GRID, N_BOOT)
    GRID, N_BOOT = np.array([0.06, 0.08, 0.10, 0.12]), 50
    small = (("null", G0, 6), ("alt88", 0.12, 6))                    # a strong alternative so that a small world has power
    texts = {}
    for name, g_true in (("far", 0.12), ("null", 0.069)):
        W = world(g_true, 31 if name == "far" else 32)
        K1 = k1_ok(W)[1]
        the, ne, _ = F.fit(sub(W, W["early"]), F.CELL, START)
        Wl = sub(W, ~W["early"])
        K2 = {"loglik": round(-ne, 2), "tol": 0.05, "g": f"{np.exp(the[2]):.3f}", "e2": f"{the[9]:+.3f}",
              "oe": f"{Wl['e'].sum() / C.cumrate(the, Wl).sum():.3f}"}
        buf = io.StringIO()
        v = analysis(W, buf, gate_plan=small)
        texts[name] = (v, buf.getvalue())
        if name == "far":
            W_far, K1_far, K2_far = W, K1, K2
    ok["planted g = 0.12 is REFUTED"] = texts["far"][0] == "REFUTED" and "M1 (g = 0.069" in texts["far"][1] and "R5" in texts["far"][1]
    ok["planted g = 0.069 is NOT REFUTED"] = texts["null"][0] == "NOT REFUTED"
    # a failed control stops before M1
    K1, K2 = dict(K1_far, deaths=K1_far["deaths"] + 1), K2_far
    buf = io.StringIO()
    v = analysis(W_far, buf, gate_plan=small)
    ok["K1 alone stops the run"] = v == "UNINFORMATIVE" and "M1 —" not in buf.getvalue() and "GATES" not in buf.getvalue()
    K1, K2 = K1_far, dict(K2_far, loglik=K2_far["loglik"] + 1.0)
    buf = io.StringIO()
    v = analysis(W_far, buf, gate_plan=small)
    ok["K2 alone stops the run"] = v == "UNINFORMATIVE" and "M1 —" not in buf.getvalue() and "GATES" not in buf.getvalue()
    # a failed gate stops before M1 (alternative worlds at the null value: no power)
    K2 = K2_far
    buf = io.StringIO()
    v = analysis(W_far, buf, gate_plan=(("null", G0, 6), ("alt88", 0.070, 6)))
    ok["G2 alone stops the run"] = v == "UNINFORMATIVE" and "M1 —" not in buf.getvalue() and "[FAIL] G2" in buf.getvalue()
    # K3
    Dp = {k: W_far[k].copy() for k in ("male", "dose", "infl", "s0", "s1", "t0", "t1")}
    bad = dict(Dp, dose=Dp["dose"] + np.r_[1e-9, np.zeros(len(Dp["dose"]) - 1)])
    ok["K3 rule"] = k3_ok(W_far, Dp) and not k3_ok(W_far, bad) and not k3_ok(W_far, {k: v[:-1] for k, v in Dp.items()})
    K1, K2, GRID, N_BOOT = keep
    for k, v in ok.items():
        print(f"selftest [{'ok' if v else 'FAILED'}] {k}")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL")
    return 0 if all(ok.values()) else 1


def main() -> int:
    warnings.filterwarnings("ignore")
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) != 2:
        print("usage: measured_growth.py POOL_DIR | --selftest", file=sys.stderr)
        return 2
    if LOG.exists():
        print(f"{LOG} exists: E47 is run once only", file=sys.stderr)
        return 3
    t = time.time()
    d = Path(sys.argv[1])
    analysis.preflight_design = P.design(d)
    D = load(d)
    with open(LOG, "x") as out:                      # exclusive creation: a second launch cannot pass
        print("E47 — THE CELL MODEL WITH THE GROWTH OF CLONES MEASURED (0.069 PER YEAR, E22) INSTEAD OF FITTED (NHANES 1999-2014, deaths to 2019; unweighted)", file=out)
        print("  model C2 of E17 (smoking multiplies g), corrected sample of E21 ; fit: sim/cell_fast_fit.py ; one run", file=out)
        print(file=out)
        v = analysis(D, out)
        print(f"\n  wall time {(time.time() - t) / 60:.0f} minutes", file=out)
    print(f"E47: {v} ; log written to {LOG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
