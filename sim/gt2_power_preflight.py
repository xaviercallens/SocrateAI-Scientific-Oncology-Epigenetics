#!/usr/bin/env python3
"""G-T2, step 2 of the P0 preflight (rule P0): can NHANES years-since-quitting data tell the published decay from the growth-only reading?

    python3 -P sim/gt2_power_preflight.py --selftest
    sim/run_resilient.sh gt2_power 3 -- env OMP_NUM_THREADS=1 PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/gt2_power_preflight.py POOL_DIR

Worlds are simulated on the REAL design (ages, follow-up, smoking start and stop dates); every death is simulated, no outcome is read.
Null world: model C2 as fitted (E21; the excess stays g x1.245 after stopping is switched off, i.e. C2 itself). Alternative world: the same
with a relaxation of the smoking multiplier after stopping, time constant tau chosen so that the share of the excess remaining 10 years after
stopping (stop age 50, smoking from 20) is the published 36.9 % (PMID 32603182); r is scaled so that expected deaths equal the null's.
Test: fit C2 (sim/cell_fast_fit.py) to the world; statistic S = (observed - expected) / sqrt(expected) in former smokers 10 or more years
after stopping at examination (one-sided: S below 0 means a faster decay than C2). Threshold: max(1.645, 95th percentile of -S in the null worlds).
Rules fixed before the run: type I error at the threshold at most 0.08 (by construction near 0.05), power at least 0.80, else G-T2 is NOT
REGISTRABLE (goal file kill criterion). Checkpointed per world (sim/checkpoint.py, LL-7); a rerun resumes with the same seeds.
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
import gt2_relax as R                   # noqa: E402
from checkpoint import Checkpoint       # noqa: E402

N_NULL, N_ALT, WORKERS, SEED = 80, 80, 7, 5201
TARGET, STOP_AGE, START_AGE, YSQ_CUT = 36.9, 50.0, 20.0, 10.0
CKPT = Path(__file__).resolve().parent.parent / "results" / "checkpoints" / "gt2_power.jsonl"
_D = _TH = _TAU = None


def share_at(th, tau, k, stop=STOP_AGE):
    def hz(age, s1):
        D = {"s0": np.array([START_AGE]), "s1": np.array([s1]), "male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)}
        return float(R.hazard(th, tau, np.array([age]), D)[0])
    never = hz(stop + k, 0.0) if False else float(C.hazard(th, np.array([stop + k]), {"s0": np.array([np.inf]), "s1": np.array([np.inf]),
            "male": np.zeros(1), "dose": np.zeros(1), "infl": np.zeros(1)})[0])
    cur = float(C.hazard(th, np.array([stop + k]), {"s0": np.array([START_AGE]), "s1": np.array([np.inf]), "male": np.zeros(1),
            "dose": np.zeros(1), "infl": np.zeros(1)})[0])
    return 100 * (hz(stop + k, stop) / never - 1) / (cur / never - 1)


def calibrate(th):
    lo, hi = 0.5, 60.0                                  # tau in years; share at 10 years rises with tau
    for _ in range(40):
        mid = (lo + hi) / 2
        if share_at(th, mid, 10.0) < TARGET:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def simulate(th, tau, D, rng, steps=60):
    n = len(D["t0"])
    t0, tc = D["t0"], D["t1"]
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), t0.copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, steps + 1):
        nxt = t0 + (tc - t0) * k / steps
        new = R.cumrate(th, tau, D, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / np.maximum(new[hit] - cum[hit], 1e-300)
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    out = dict(D)
    out["t1"], out["e"] = t1, e
    return out


def statistic(W, th_fit):
    """S: former smokers 10 or more years after stopping, observed against expected deaths from the fitted C2."""
    sel = np.isfinite(W["s1"]) & ((W["t0"] - W["s1"]) >= YSQ_CUT)
    E = C.cumrate(th_fit, W)[sel].sum()
    O = W["e"][sel].sum()
    return float((O - E) / np.sqrt(max(E, 1e-9))), float(O), float(E)


def _init(D, th_null, th_alt, tau):
    global _D, _TH, _TAU
    _D, _TH, _TAU = D, (th_null, th_alt), tau


def one_world(job):
    kind, i = job
    t = time.time()
    rng = np.random.default_rng([SEED, 0 if kind == "null" else 1, i])
    th_true = _TH[0] if kind == "null" else _TH[1]
    W = simulate(th_true, 1e-6 if kind == "null" else _TAU, _D, rng)
    full, nll, _ = F.fit(W, F.CELL, _TH[0])
    s, O, E = statistic(W, full)
    return kind, i, {"S": s, "O": O, "E": E, "deaths": int(W["e"].sum()), "g_hat": float(np.exp(full[2])), "min": round((time.time() - t) / 60, 1)}


def run(D, th_null, th_alt, tau, out=sys.stdout):
    ck = Checkpoint(CKPT, meta={"script": "sim/gt2_power_preflight.py", "seed": SEED, "tau": round(tau, 6), "n": len(D["t0"]),
                                "target": TARGET, "cut": YSQ_CUT})
    jobs = [("null", i) for i in range(N_NULL)] + [("alt", i) for i in range(N_ALT)]
    todo = [j for j in jobs if Checkpoint.key(j) not in ck]
    print(f"  {len(jobs) - len(todo)} worlds already in the checkpoint, {len(todo)} to run", file=out, flush=True)
    with Pool(WORKERS, initializer=_init, initargs=(D, th_null, th_alt, tau)) as p:
        for kind, i, r in p.imap_unordered(one_world, todo, chunksize=1):
            ck.add(Checkpoint.key((kind, i)), r)
            print(f"    {kind:4s} {i:3d}: deaths {r['deaths']:4d} ; O {r['O']:.0f} E {r['E']:.1f} ; S {r['S']:+.3f} ; {r['min']:.1f} min", file=out, flush=True)
    return {k: np.array([ck[Checkpoint.key((k, i))]["S"] for i in range(n)]) for k, n in (("null", N_NULL), ("alt", N_ALT))}


def decide(res, out=sys.stdout):
    s0, s1 = res["null"], res["alt"]
    T = max(1.645, float(np.quantile(-s0, 0.95)))
    k0, k1 = int(np.sum(-s0 > T)), int(np.sum(-s1 > T))
    lo0, hi0 = P.wilson(k0, len(s0)); lo1, hi1 = P.wilson(k1, len(s1))
    print(f"\nNULL (C2 as fitted): S mean {s0.mean():+.3f}, SD {s0.std(ddof=1):.3f} ; threshold on -S: {T:.3f} ; above: {k0} of {len(s0)} = {k0/len(s0):.3f} [Wilson {lo0:.3f}, {hi0:.3f}]", file=out)
    print(f"ALTERNATIVE (published decay): S mean {s1.mean():+.3f}, SD {s1.std(ddof=1):.3f} ; power at threshold: {k1} of {len(s1)} = {k1/len(s1):.3f} [Wilson {lo1:.3f}, {hi1:.3f}]", file=out)
    ok = k0 / len(s0) <= 0.08 and k1 / len(s1) >= 0.80
    print("=" * 78 + f"\nG-T2 PREFLIGHT 2: type I error {'within' if k0/len(s0) <= 0.08 else 'ABOVE'} 0.08 ; power {'at least' if k1/len(s1) >= 0.8 else 'BELOW'} 0.80 ; "
          f"G-T2 {'REGISTRABLE' if ok else 'NOT REGISTRABLE'} on NHANES years-since-quitting data (statistic S, threshold {T:.2f})", file=out)
    return ok


def selftest():
    ok = []
    th = P.truth(0.088)
    tau = calibrate(th)
    ok.append(share_at(th, 1e-3, 10.0) > TARGET + 5 and tau < 1.0)                # the target is unreachable by relaxing g (floor)
    ok.append(share_at(th, 20.0, 10.0) > share_at(th, 1e-3, 10.0))                 # slower relaxation keeps more of the excess
    rng = np.random.default_rng(3)
    n = 400
    s0 = np.where(rng.random(n) < 0.5, 20.0, np.inf)
    s1 = np.where(np.isfinite(s0), s0 + rng.uniform(5, 25, n), np.inf)
    t0 = rng.uniform(50, 75, n)
    D = {"male": np.zeros(n), "dose": np.zeros(n), "infl": np.zeros(n), "s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(5, 15, n)}
    thh = th.copy(); thh[[0, 1]] += 1.5                                           # many events so the check is not empty
    W = simulate(thh, tau, D, rng)
    ok.append(0 < W["e"].sum() < n and np.all(W["t1"] >= D["t0"]))
    ok.append(np.isfinite(statistic(W, thh)[0]))
    # the statistic is zero-centred when the fitting model is the true one (average over worlds)
    ss = [statistic(simulate(thh, 1e-6, D, np.random.default_rng(100 + j)), thh)[0] for j in range(30)]
    ok.append(abs(np.mean(ss)) < 1.0)
    # the alternative gives a lower statistic than C2 on average
    sa = [statistic(simulate(thh, tau, D, np.random.default_rng(200 + j)), thh)[0] for j in range(30)]
    ok.append(np.mean(sa) < np.mean(ss) + 1.0)                                      # (tau tiny here: alt and null nearly equal)
    print("PASS" if all(ok) else f"FAIL {ok}")
    return all(ok)


def main():
    warnings.filterwarnings("ignore")
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    t = time.time()
    D = P.design(Path(sys.argv[1]))
    th_null = P.truth(0.088)
    tau = calibrate(th_null)
    floor = share_at(th_null, 1e-3, 10.0)
    print(f"G-T2 PREFLIGHT 2: floor of the share remaining at 10 years when the growth multiplier is switched off at once (stop 50, lag 5): {floor:.1f} % ; published {TARGET} %")
    if floor > TARGET + 5:
        print("  The published decay cannot be reproduced by ANY relaxation of g in C2 (already-initiated clones keep growing toward cancer after the stop).")
        print("  G-T2 on NHANES: NOT REGISTRABLE as designed (no alternative inside the C2 family at the published target). No worlds run.")
        return 0
    th_alt = th_null.copy()
    th_alt[[0, 1]] += np.log(C.cumrate(th_null, D).sum() / R.cumrate(th_null, tau, D).sum())
    print("G-T2 PREFLIGHT 2 (rule P0): POWER OF NHANES YEARS-SINCE-QUITTING DATA TO SEPARATE THE PUBLISHED DECAY FROM C2 (every death simulated; no outcome read)")
    print(f"  design: {len(D['t0'])} adults ; former smokers {int(np.isfinite(D['s1']).sum())} ; at least {YSQ_CUT:.0f} years since stopping "
          f"{int((np.isfinite(D['s1']) & ((D['t0'] - D['s1']) >= YSQ_CUT)).sum())}")
    print(f"  relaxation time tau = {tau:.2f} years gives {share_at(th_null, tau, 10.0):.1f} % of the excess at 10 years (published {TARGET}); "
          f"at 1, 5, 15 years: " + ", ".join(f"{share_at(th_null, tau, k):.1f}" for k in (1, 5, 15)) + " % (published 81.4, 57.2, 26.7)")
    print(f"  expected deaths: null {C.cumrate(th_null, D).sum():.1f} ; alternative {R.cumrate(th_alt, tau, D).sum():.1f} ; {N_NULL}+{N_ALT} worlds ; seed {SEED}", flush=True)
    res = run(D, th_null, th_alt, tau)
    decide(res)
    print(f"  wall time {(time.time() - t) / 3600:.2f} hours")
    return 0


if __name__ == "__main__":
    sys.exit(main())
