#!/usr/bin/env python3
"""Preflight (rule P0) for a registered test of the "logage" form on NHANES: can the pooled sample tell it from C2?

    python3 -P sim/logage_preflight.py --selftest
    OMP_NUM_THREADS=1 PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/logage_preflight.py POOL_DIR > results/logage_preflight_log.txt

What is read: the design only (ages, follow-up, sex, dose, inflammation score, smoking start and stop ages), by
e47_threshold_preflight.design. The outcome column is never read: every death below is simulated.

Null world: model C2 with the registered E21 numbers (e47_threshold_preflight.truth(0.088)).
Alternative world: the same for never and current smokers; a former smoker who stopped at age A has, at attained age T,
    h_f(T) = h_n(T) + (A / T)**BETA * (h_c(T) - h_n(T)),   BETA = 5.3334
(h_n: same person never smoking; h_c: same person never stopping). BETA is the frozen value of results/gt7_logage_log.txt
(claim C-072), fitted on published curves (PMID 32603182), not on NHANES. r is scaled so that expected deaths equal the null's.
Test in every world: fit C2 (cell_fast_fit) and compute
    S = (observed - expected) / sqrt(expected) among former smokers 10 or more years after stopping at examination
(one-sided: the logage world has fewer deaths there than C2 expects). Read-out, not a gate: the same statistic for those who
stopped before 50 and at 50 or later (the logage signature is a slower decay for a later stop).
Rules fixed before the run (protocol/AMENDMENTS.md): threshold on -S = max(1.645, 95th percentile of -S in null worlds);
type I error at the threshold at most 0.08; power at least 0.80; otherwise NOT REGISTRABLE on this sample.
Checkpointed per world (sim/checkpoint.py, LL-7): a rerun resumes with the same seeds.
Not a result about cancer. No clinical claim.
"""
import os, sys, time, warnings
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np                      # noqa: E402
import cell_fast_fit as F               # noqa: E402
import cell_level_model as C            # noqa: E402
import e47_threshold_preflight as P     # noqa: E402
from checkpoint import Checkpoint       # noqa: E402

N_NULL, N_ALT, WORKERS, SEED = 100, 100, 7, 5301
BETA, YSQ_CUT, STOP_SPLIT, STEPS = 5.3334, 10.0, 50.0, 80
CKPT = Path(__file__).resolve().parent.parent / "results" / "checkpoints" / "logage_preflight.jsonl"
_D = _TH = None


def _sub(D, sel):
    return {k: (v[sel] if isinstance(v, np.ndarray) else v) for k, v in D.items()}


def former_grid(th, beta, D, steps=STEPS):
    """Former smokers only (D already restricted): cumulated logage rate with the entry effect on a grid from t0 to t1.
    Returns (grid ages [steps+1, n], cumulated rate [steps+1, n])."""
    n = len(D["t0"])
    Dn, Dc = dict(D), dict(D)
    Dn["s0"], Dn["s1"] = np.full(n, np.inf), np.full(n, np.inf)
    Dc["s1"] = np.full(n, np.inf)
    b, s = C.expit(th[6]), np.exp(th[7])
    T = np.array([D["t0"] + (D["t1"] - D["t0"]) * k / steps for k in range(steps + 1)])
    h = np.empty_like(T)
    for k in range(steps + 1):
        hn, hc = C.hazard(th, T[k], Dn), C.hazard(th, T[k], Dc)
        w = np.minimum(1.0, D["s1"] / T[k]) ** beta
        h[k] = (hn + w * (hc - hn)) * (1 - b * np.exp(-(T[k] - D["t0"]) / s))
    cum = np.zeros_like(T)
    cum[1:] = np.cumsum((h[1:] + h[:-1]) / 2 * np.diff(T, axis=0), axis=0)
    return T, cum


def expected_alt(th, beta, D):
    """Expected deaths per person in the logage world."""
    out = C.cumrate(th, D)
    f = np.isfinite(D["s1"])
    if f.any():
        out = out.copy()
        out[f] = former_grid(th, beta, _sub(D, f))[1][-1]
    return out


def simulate_alt(th, beta, D, rng):
    """C2 for never and current smokers (same inversion as the null), logage for former smokers."""
    W = P.simulate(th, D, rng)                        # draws for everybody; former smokers are redrawn below
    f = np.isfinite(D["s1"])
    if f.any():
        Df = _sub(D, f)
        T, cum = former_grid(th, beta, Df)
        u = -np.log(rng.random(int(f.sum())))
        t1, e = Df["t1"].copy(), np.zeros(int(f.sum()))
        hit_any = cum[-1] >= u
        k = np.argmax(cum >= u[None, :], axis=0)       # first grid index at or above u (>= 1 when hit)
        idx = np.where(hit_any)[0]
        kk = k[idx]
        c0, c1 = cum[kk - 1, idx], cum[kk, idx]
        a0, a1 = T[kk - 1, idx], T[kk, idx]
        t1[idx] = a0 + (a1 - a0) * (u[idx] - c0) / np.maximum(c1 - c0, 1e-300)
        e[idx] = 1
        W["t1"], W["e"] = W["t1"].copy(), W["e"].copy()
        W["t1"][f], W["e"][f] = t1, e
    return W


def statistic(W, th_fit):
    exp_ = C.cumrate(th_fit, W)
    former = np.isfinite(W["s1"]) & ((W["t0"] - W["s1"]) >= YSQ_CUT)
    out = {}
    for name, sel in (("S", former), ("S_early", former & (W["s1"] < STOP_SPLIT)), ("S_late", former & (W["s1"] >= STOP_SPLIT))):
        E, O = float(exp_[sel].sum()), float(W["e"][sel].sum())
        out[name] = (O - E) / np.sqrt(max(E, 1e-9))
        if name == "S":
            out["O"], out["E"] = O, E
    return out


def _init(D, th_null, th_alt):
    global _D, _TH
    _D, _TH = D, (th_null, th_alt)


def one_world(job):
    kind, i = job
    t = time.time()
    rng = np.random.default_rng([SEED, 0 if kind == "null" else 1, i])
    W = P.simulate(_TH[0], _D, rng) if kind == "null" else simulate_alt(_TH[1], BETA, _D, rng)
    full, _, _ = F.fit(W, F.CELL, _TH[0])
    r = statistic(W, full)
    r.update(deaths=int(W["e"].sum()), g_hat=float(np.exp(full[2])), e2=float(full[9]), min=round((time.time() - t) / 60, 1))
    return kind, i, r


def run(D, th_null, th_alt, out=sys.stdout):
    ck = Checkpoint(CKPT, meta={"script": "sim/logage_preflight.py", "seed": SEED, "beta": BETA, "n": len(D["t0"]), "cut": YSQ_CUT})
    jobs = [("null", i) for i in range(N_NULL)] + [("alt", i) for i in range(N_ALT)]
    todo = [j for j in jobs if Checkpoint.key(j) not in ck]
    print(f"  {len(jobs) - len(todo)} worlds already in the checkpoint, {len(todo)} to run", file=out, flush=True)
    with Pool(WORKERS, initializer=_init, initargs=(D, th_null, th_alt)) as p:
        for kind, i, r in p.imap_unordered(one_world, todo, chunksize=1):
            ck.add(Checkpoint.key((kind, i)), r)
            print(f"    {kind:4s} {i:3d}: deaths {r['deaths']:4d} ; O {r['O']:.0f} E {r['E']:.1f} ; S {r['S']:+.3f} (stop <50 {r['S_early']:+.2f}, >=50 {r['S_late']:+.2f}) ; "
                  f"g {r['g_hat']:.4f} e2 {r['e2']:+.3f} ; {r['min']:.1f} min", file=out, flush=True)
    return {k: {f: np.array([ck[Checkpoint.key((k, i))][f] for i in range(n)]) for f in ("S", "S_early", "S_late", "e2", "g_hat")}
            for k, n in (("null", N_NULL), ("alt", N_ALT))}


def decide(res, out=sys.stdout):
    s0, s1 = res["null"]["S"], res["alt"]["S"]
    T = max(1.645, float(np.quantile(-s0, 0.95)))
    k0, k1 = int(np.sum(-s0 > T)), int(np.sum(-s1 > T))
    lo0, hi0 = P.wilson(k0, len(s0))
    lo1, hi1 = P.wilson(k1, len(s1))
    print(f"\nNULL (C2 as fitted): S mean {s0.mean():+.3f}, SD {s0.std(ddof=1):.3f} ; threshold on -S: {T:.3f} ; above: {k0} of {len(s0)} = {k0 / len(s0):.3f} "
          f"[Wilson {lo0:.3f}, {hi0:.3f}]", file=out)
    print(f"ALTERNATIVE (logage, beta {BETA}): S mean {s1.mean():+.3f}, SD {s1.std(ddof=1):.3f} ; power at threshold: {k1} of {len(s1)} = {k1 / len(s1):.3f} "
          f"[Wilson {lo1:.3f}, {hi1:.3f}]", file=out)
    for k, lab in (("null", "null"), ("alt", "logage")):
        print(f"  read-out {lab}: S stop <50 mean {res[k]['S_early'].mean():+.3f} ; stop >=50 mean {res[k]['S_late'].mean():+.3f} ; "
              f"fitted g mean {res[k]['g_hat'].mean():.4f} ; fitted e2 mean {res[k]['e2'].mean():+.3f}", file=out)
    ok0, ok1 = k0 / len(s0) <= 0.08, k1 / len(s1) >= 0.80
    print("=" * 78 + f"\nLOGAGE PREFLIGHT: type I error {'within' if ok0 else 'ABOVE'} 0.08 ; power {'at least' if ok1 else 'BELOW'} 0.80 ; "
          f"{'REGISTRABLE' if ok0 and ok1 else 'NOT REGISTRABLE'} on the pooled NHANES sample (statistic S, threshold {T:.2f})", file=out)
    return T, ok0 and ok1


def selftest():
    ok = []
    th = P.truth(0.088)
    rng = np.random.default_rng(3)
    n = 3000
    smk = rng.random(n) < 0.6
    t0 = rng.uniform(50, 78, n)
    s0 = np.where(smk, 20.0, np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.7), np.minimum(s0 + rng.uniform(5, 45, n), t0 - 0.5), np.inf)
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(5, 15, n)}
    f = np.isfinite(s1)
    Df = _sub(D, f)
    # (a) the grid integration reproduces the closed form: beta = 0 is "never stopped", a huge beta is "never smoked"
    Dc, Dn = dict(Df), dict(Df)
    Dc["s1"] = np.full(int(f.sum()), np.inf)
    Dn["s0"], Dn["s1"] = np.full(int(f.sum()), np.inf), np.full(int(f.sum()), np.inf)
    a = former_grid(th, 0.0, Df)[1][-1] / C.cumrate(th, Dc)
    b = former_grid(th, 1e4, Df)[1][-1] / C.cumrate(th, Dn)
    ok.append(np.max(np.abs(a - 1)) < 2e-3 and np.max(np.abs(b - 1)) < 2e-3)
    print(f"selftest (a) grid against closed form: beta 0 = current smoker, largest error {np.max(np.abs(a - 1)):.1e} ; beta huge = never smoker, {np.max(np.abs(b - 1)):.1e}: {ok[-1]}")
    # (b) logage lies between never and current, and falls with beta
    m = [former_grid(th, be, Df)[1][-1].sum() for be in (0.0, 2.0, BETA, 20.0)]
    ok.append(m[0] > m[1] > m[2] > m[3] > C.cumrate(th, Dn).sum() * 0.999)
    print(f"selftest (b) expected deaths of former smokers fall with beta: {np.round(m, 2)} ; never {C.cumrate(th, Dn).sum():.2f}: {ok[-1]}")
    # (c) simulated deaths match the expectation, former and others; times inside follow-up; same seed, same world
    thh = th.copy()
    thh[[0, 1]] += 1.2
    Ws = [simulate_alt(thh, BETA, D, np.random.default_rng(50 + j)) for j in range(40)]
    exp_ = expected_alt(thh, BETA, D)
    of, onf = np.mean([w["e"][f].sum() for w in Ws]), np.mean([w["e"][~f].sum() for w in Ws])
    ef, enf = (1 - np.exp(-exp_[f])).sum(), (1 - np.exp(-exp_[~f])).sum()
    ok.append(abs(of / ef - 1) < 0.04 and abs(onf / enf - 1) < 0.04)
    ok.append(all(np.all((w["t1"] >= D["t0"]) & (w["t1"] <= D["t1"] + 1e-9)) for w in Ws))
    W2 = simulate_alt(thh, BETA, D, np.random.default_rng(50))
    ok.append(np.array_equal(W2["e"], Ws[0]["e"]) and np.allclose(W2["t1"], Ws[0]["t1"]))
    print(f"selftest (c) 40 worlds: former smokers' deaths {of:.1f} against {ef:.1f} expected ; others {onf:.1f} against {enf:.1f} ; times inside follow-up ; reproducible: {all(ok[-3:])}")
    # (d) the statistic is centred on zero in C2 worlds and negative in logage worlds (true numbers used as the fit: no refit here)
    sn = np.mean([statistic(P.simulate(thh, D, np.random.default_rng(300 + j)), thh)["S"] for j in range(40)])
    sa = np.mean([statistic(w, thh)["S"] for w in Ws])
    ok.append(abs(sn) < 0.6 and sa < sn - 1.0)
    print(f"selftest (d) mean S: C2 worlds {sn:+.2f} (near 0) ; logage worlds {sa:+.2f} (clearly below): {ok[-1]}")
    # (e) decision rule on made-up numbers
    import io
    z = np.zeros(100)
    fake = lambda s0_, s1_: {"null": {"S": s0_, "S_early": z, "S_late": z, "e2": z, "g_hat": z}, "alt": {"S": s1_, "S_early": z, "S_late": z, "e2": z, "g_hat": z}}
    base = np.r_[np.full(96, 0.0), np.full(4, -3.0)]
    T, reg = decide(fake(base, np.r_[np.full(85, -3.0), np.full(15, 0.0)]), out=io.StringIO())
    ok.append(abs(T - 1.645) < 1e-9 and reg)
    ok.append(not decide(fake(base, np.r_[np.full(70, -3.0), np.full(30, 0.0)]), out=io.StringIO())[1])
    T3, reg3 = decide(fake(np.r_[np.full(80, 0.0), np.full(20, -3.0)], np.full(100, -2.9)), out=io.StringIO())
    ok.append(T3 > 2.9 and not reg3)                                               # heavy null tail raises the threshold; power lost
    print(f"selftest (e) decision rule: passes at power 0.85 ; fails at 0.70 ; a heavy null tail raises the threshold to {T3:.2f} and fails: {all(ok[-3:])}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def main():
    warnings.filterwarnings("ignore")
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    t = time.time()
    D = P.design(Path(sys.argv[1]))
    th_null = P.truth(0.088)
    th_alt = th_null.copy()
    th_alt[[0, 1]] += np.log(C.cumrate(th_null, D).sum() / expected_alt(th_null, BETA, D).sum())
    f = np.isfinite(D["s1"])
    late = f & ((D["t0"] - D["s1"]) >= YSQ_CUT)
    e0, e1 = C.cumrate(th_null, D), expected_alt(th_alt, BETA, D)
    print("LOGAGE PREFLIGHT (rule P0): POWER OF THE POOLED NHANES SAMPLE TO SEPARATE THE LOGAGE FORM FROM C2 (every death simulated; no outcome read)")
    print(f"  design: {len(D['t0'])} adults ; former smokers {int(f.sum())} ; 10 or more years since stopping {int(late.sum())} "
          f"(stopped before {STOP_SPLIT:.0f}: {int((late & (D['s1'] < STOP_SPLIT)).sum())} ; at {STOP_SPLIT:.0f} or later: {int((late & (D['s1'] >= STOP_SPLIT)).sum())})")
    print(f"  expected deaths, all: null {e0.sum():.1f} ; logage {e1.sum():.1f} (r scaled by {np.exp(th_alt[0] - th_null[0]):.4f})")
    print(f"  expected deaths, former smokers 10 or more years after stopping: null {e0[late].sum():.1f} ; logage {e1[late].sum():.1f} (ratio {e1[late].sum() / e0[late].sum():.3f})")
    print(f"  beta {BETA} (results/gt7_logage_log.txt, frozen fit on published curves) ; {N_NULL}+{N_ALT} worlds ; seed {SEED} ; {WORKERS} processes", flush=True)
    res = run(D, th_null, th_alt)
    decide(res)
    print(f"  wall time {(time.time() - t) / 3600:.2f} hours")
    return 0


if __name__ == "__main__":
    sys.exit(main())
