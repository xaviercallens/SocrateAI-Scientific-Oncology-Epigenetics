#!/usr/bin/env python3
"""E47 preflight, second study (rule P0): more worlds with the cheaper fit, and an intermediate value of g

    python3 sim/e47_preflight_v2.py --selftest
    python3 sim/e47_preflight_v2.py POOL_DIR > results/e47_preflight_v2_log.txt

The first study (sim/e47_threshold_preflight.py: 40 null and 20 alternative worlds, 4.5 hours) left a coarse 95th
percentile [1.67, 4.50]. With sim/cell_fast_fit.py a world costs about 2.5 minutes instead of 23 to 44. This study uses
the same worlds' construction (same model C2, same registered numbers of E21, same real design, outcome never read):
  300 null worlds (true g = 0.069), 150 worlds at g = 0.088 (the fitted value), 150 worlds at g = 0.080 (in between).
Test in every world: likelihood ratio of g = 0.069 against g free, by cell_fast_fit.likelihood_ratio (restart rule inside).

Rules fixed before the run:
  threshold for a registration: T = max(3.84, empirical 95th percentile of the null ratios, mean null ratio x 3.84);
  type I error at 3.84 must be 0.08 or less (300 worlds: 0.05 has a standard error of 0.013);
  E47 stays registrable only if power at T for g = 0.088 is 0.80 or more. Power at g = 0.080 is a read-out: it says which
  departures from 0.069 the test cannot see.
Not a result about cancer. Not a tool for a person.
"""
from __future__ import annotations

import os
import sys
import time
import warnings
from multiprocessing import Pool
from pathlib import Path

os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np                      # noqa: E402
import cell_fast_fit as F               # noqa: E402  (sets one thread)
import e47_threshold_preflight as P     # noqa: E402

PLAN = (("null", 0.069, 300), ("alt88", 0.088, 150), ("alt80", 0.080, 150))
WORKERS, SEED = 7, 4748
_D = None


def world_truth(g, D):
    """Registered numbers at g = 0.088; any other g with r scaled so that expected deaths are the same."""
    alt = P.truth(P.G_FITTED)
    if abs(g - P.G_FITTED) < 1e-12:
        return alt
    th = P.with_g(alt, g)
    th[[0, 1]] += np.log(F.C.cumrate(alt, D).sum() / F.C.cumrate(th, D).sum())
    return th


def one_world(job):
    kind, g, i = job
    t = time.time()
    rng = np.random.default_rng([SEED, int(round(g * 1000)), i])
    th = world_truth(g, _D)
    W = P.simulate(th, _D, rng)
    lr, full, _ = F.likelihood_ratio(W, P.G_MEASURED, th)
    return kind, i, int(W["e"].sum()), float(np.exp(full[2])), float(lr), (time.time() - t) / 60


def _init(D):
    global _D
    _D = D


def run(D, plan, workers, out=sys.stdout):
    jobs = [(k, g, i) for k, g, n in plan for i in range(n)]
    res = {k: [] for k, _, _ in plan}
    with Pool(workers, initializer=_init, initargs=(D,)) as p:
        for kind, i, deaths, ghat, lr, mins in p.imap_unordered(one_world, jobs, chunksize=1):
            res[kind].append((i, deaths, ghat, lr, mins))
            print(f"    {kind:5s} {i:3d}: deaths {deaths:4d} ; g fitted {ghat:.4f} ; likelihood ratio {lr:7.3f} ; {mins:.1f} min", file=out, flush=True)
    return {k: np.array(sorted(v)) for k, v in res.items()}


def summary(res, out=sys.stdout):
    lr0 = res["null"][:, 3]
    c, q95 = float(lr0.mean()), float(np.quantile(lr0, 0.95))
    rng = np.random.default_rng(SEED)
    bq = [np.quantile(lr0[rng.integers(0, len(lr0), len(lr0))], 0.95) for _ in range(2000)]
    T = max(3.84, q95, c * 3.84)
    k0 = int(np.sum(lr0 > 3.84))
    lo0, hi0 = P.wilson(k0, len(lr0))
    print("\nNULL WORLDS (true g = 0.069)", file=out)
    print(f"  g fitted: mean {res['null'][:, 2].mean():.4f}, SD {res['null'][:, 2].std(ddof=1):.4f} ; smallest ratio {lr0.min():.4f} (never negative: {bool(lr0.min() >= -1e-6)})", file=out)
    print(f"  mean likelihood ratio c = {c:.3f} ; above 3.84: {k0} of {len(lr0)} = {k0 / len(lr0):.3f} [Wilson {lo0:.3f}, {hi0:.3f}]", file=out)
    print(f"  95th percentile {q95:.2f} [bootstrap {np.percentile(bq, 2.5):.2f}, {np.percentile(bq, 97.5):.2f}] ; c x 3.84 = {c * 3.84:.2f} ; threshold T = {T:.2f}", file=out)
    pw = {}
    for kind, g, _ in PLAN[1:]:
        if kind not in res:
            continue
        lr1 = res[kind][:, 3]
        k = int(np.sum(lr1 > T))
        lo, hi = P.wilson(k, len(lr1))
        pw[kind] = k / len(lr1)
        print(f"\nWORLDS AT g = {g:.3f}: g fitted mean {res[kind][:, 2].mean():.4f}, SD {res[kind][:, 2].std(ddof=1):.4f} ; "
              f"power at T = {T:.2f}: {k} of {len(lr1)} = {pw[kind]:.3f} [Wilson {lo:.3f}, {hi:.3f}]", file=out)
    typeI_ok, power_ok = k0 / len(lr0) <= 0.08, pw.get("alt88", 0.0) >= 0.80
    print("\n" + "=" * 78, file=out)
    print(f"PREFLIGHT 2: type I error at 3.84 {'within' if typeI_ok else 'ABOVE'} 0.08 ; power at g = 0.088 {'at least' if power_ok else 'BELOW'} 0.80 ; "
          f"E47 {'REGISTRABLE' if typeI_ok and power_ok else 'NOT REGISTRABLE'} with threshold {T:.2f}", file=out)
    return T, typeI_ok and power_ok


def selftest() -> int:
    ok = []
    rng = np.random.default_rng(5)
    n = 6000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(40, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.5), s0 + rng.uniform(0, 1, n) * (t0 - s0), np.inf)
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n),
         "s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(8, 20, n)}
    for g in (0.069, 0.080):
        th = world_truth(g, D)
        ok.append(abs(np.exp(th[2]) - g) < 1e-12 and abs(F.C.cumrate(th, D).sum() / F.C.cumrate(P.truth(0.088), D).sum() - 1) < 1e-9)
    ok.append(np.array_equal(world_truth(0.088, D), P.truth(0.088)))
    print(f"selftest (a) worlds at 0.069 and 0.080 keep the expected deaths of the world at 0.088: {all(ok)}")
    import io
    buf = io.StringIO()
    res = run(D, (("null", 0.069, 4), ("alt88", 0.088, 4)), 4, out=buf)
    lr0, lr1 = res["null"][:, 3], res["alt88"][:, 3]
    ok.append(len(lr0) == 4 and len(lr1) == 4 and lr0.min() >= -1e-6 and lr1.min() >= -1e-6)
    res2 = run(D, (("null", 0.069, 2),), 2, out=io.StringIO())
    ok.append(np.allclose(res2["null"][:, 3], lr0[:2], atol=1e-6))
    print(f"selftest (b) 4 + 4 small worlds: ratios {np.round(lr0, 2)} (null), {np.round(lr1, 2)} (g 0.088) ; none negative ; same seed, same ratio: {ok[-1]}")
    fake = {"null": np.column_stack([np.arange(100), np.zeros(100), np.full(100, 0.069), np.r_[np.full(96, 1.0), np.full(4, 9.0)], np.zeros(100)]),
            "alt88": np.column_stack([np.arange(10), np.zeros(10), np.full(10, 0.088), np.r_[np.full(8, 20.0), np.full(2, 1.0)], np.zeros(10)]),
            "alt80": np.column_stack([np.arange(10), np.zeros(10), np.full(10, 0.080), np.full(10, 1.0), np.zeros(10)])}
    T, reg = summary(fake, out=buf)
    ok.append(abs(T - max(3.84, 1.32 * 3.84)) < 1e-9 and reg)                   # mean 1.32 -> T = 5.07 ; 4 % above 3.84 ; power 0.8
    fake["null"][:9, 3] = 9.0                                                     # 13 of 100 above 3.84: type I gate must fail
    ok.append(not summary(fake, out=buf)[1])
    fake["null"][:, 3] = 1.0
    fake["alt88"][:3, 3] = 1.0                                                    # power 0.7: must fail
    ok.append(not summary(fake, out=buf)[1])
    print(f"selftest (c) decision rule on made-up ratios: threshold {T:.2f} (5.07), passes ; fails on type I 0.13 ; fails on power 0.70: {all(ok[-3:])}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    warnings.filterwarnings("ignore")
    if "--selftest" in sys.argv:
        return selftest()
    t = time.time()
    D = P.design(Path(sys.argv[1]))
    print("E47 PREFLIGHT 2 (rule P0): TYPE I ERROR AND POWER OF THE TEST OF g = 0.069, CHEAPER FIT, 600 WORLDS")
    print(f"  pooled sample 1999-2014: {len(D['t0'])} adults (E17/E21: 31275) ; outcome never read: every death below is simulated")
    print("  expected deaths: " + " ; ".join(f"g {g:.3f}: {F.C.cumrate(world_truth(g, D), D).sum():.1f}" for _, g, _ in PLAN))
    print(f"  worlds: {', '.join(f'{n} at g = {g:.3f}' for _, g, n in PLAN)} ; seed {SEED} ; {WORKERS} processes", flush=True)
    res = run(D, PLAN, WORKERS)
    summary(res)
    print(f"  wall time {(time.time() - t) / 3600:.2f} hours ; mean {np.mean(np.concatenate([v[:, 4] for v in res.values()])):.1f} minutes a world")
    return 0


if __name__ == "__main__":
    sys.exit(main())
