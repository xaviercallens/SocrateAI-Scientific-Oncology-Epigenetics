#!/usr/bin/env python3
"""Preflight (rule P0) for a registered test of age-dependent clone growth in cell model C2 on NHANES: can the pooled sample tell it from C2?

    python3 -P sim/agegrowth_preflight.py --selftest
    OMP_NUM_THREADS=1 PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/agegrowth_preflight.py POOL_DIR > results/agegrowth_preflight_log.txt
    ... --time POOL_DIR      # one null and one alternative world, cost per world, nothing written to the checkpoint

What is read: the design only (ages, follow-up, sex, dose, inflammation score, smoking start and stop ages), by
e47_threshold_preflight.design. The outcome column is never read: every death below is simulated.

Mechanism: the net growth of an initiated clone is kappa x g while the person is younger than A0 (on the model's clock, age minus lag) and g after.
Null world: C2 with the registered E21 numbers (kappa = 1). Alternative world: the same numbers with kappa = 0.140 / 0.069 = 2.029 and A0 = 50,
the ratio and switch age of unit U2b on blood clones (claim C-093; an effect size from outside NHANES); r scaled so that expected deaths equal the null's.
Test in every world: likelihood ratio LR = 2 (logL with kappa free - logL with kappa = 1), A0 fixed at 50, one extra number.
Rules fixed before the run (protocol/AMENDMENTS.md): threshold T = max(95th percentile of LR in null worlds, mean null LR x 3.84); type I error at T
at most 0.08; power at least 0.80; otherwise NOT REGISTRABLE on this sample. Restart rule: the free fit starts from the restricted optimum and from the
alternative's kappa; the restricted fit is restarted from the free optimum; no ratio may be negative.
Checkpointed per world (sim/checkpoint.py, LL-7): a rerun resumes with the same seeds. Not a result about cancer. No clinical claim.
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

N_NULL, N_ALT, WORKERS, SEED = 100, 60, 7, 5501
KAPPA_ALT, A0, K = 0.140 / 0.069, 50.0, 11            # K: index of ln kappa in the extended vector
CKPT = Path(__file__).resolve().parent.parent / "results" / "checkpoints" / "agegrowth_preflight.jsonl"
_D = _TH = None
_CLAMP_COUNT = 0


def Hcum_age(th, T, D, lag=C.LAG):
    """Cumulative hazard at age T with growth kappa x g before A0 (model clock) and g after; kappa = 1 is exactly C.Hcum."""
    lk = th[K] if len(th) > K else 0.0
    if lk == 0.0:
        return _ORIG_HCUM(th, T, D, lag)
    g, rho = np.exp(th[2]), np.exp(th[3])
    Tl = np.full_like(D["s0"], max(float(T) - lag, 0.0), dtype=float) if np.ndim(T) == 0 else np.maximum(T - lag, 0.0)
    a = np.minimum(D["s0"], Tl)
    b = np.maximum(np.minimum(D["s1"], Tl), a)
    c = np.minimum(A0, Tl)
    cuts = np.sort(np.vstack([a, b, c]), axis=0)
    edges = [np.zeros_like(Tl), cuts[0], cuts[1], cuts[2], Tl]
    H, z = np.zeros_like(Tl), np.zeros_like(Tl)
    for k in (3, 2, 1, 0):
        lo, hi = edges[k], edges[k + 1]
        mid = (lo + hi) / 2
        smoking = (mid >= a) & (mid < b)
        early = mid < A0
        p, q = C.roots(g * np.exp(lk * early + th[9] * smoking), rho * np.exp(th[10] * smoking))
        i, z = C.piece(z, hi - lo, p, q)
        H = H + np.where(smoking, np.exp(th[8]), 1.0) * i
    return H


def in_bounds(th):
    if len(th) > K:
        g = np.exp(th[2])
        if abs(th[K]) > np.log(6.0) or not (0.005 < g * np.exp(th[K]) < 0.6) or not (0.005 < g * np.exp(th[K] + th[9]) < 0.9):
            return False
    return _ORIG_BOUNDS(th)


if C.Hcum is not Hcum_age:
    _ORIG_HCUM = getattr(C.Hcum, "_agegrowth_orig", C.Hcum)
    Hcum_age._agegrowth_orig = _ORIG_HCUM
    C.Hcum = Hcum_age
if F.in_bounds is not in_bounds:
    _ORIG_BOUNDS = getattr(F.in_bounds, "_agegrowth_orig", F.in_bounds)
    in_bounds._agegrowth_orig = _ORIG_BOUNDS
    F.in_bounds = in_bounds


def ext(th, lk=0.0):
    out = np.zeros(K + 1)
    out[:len(C.START)] = np.asarray(th, float)[:len(C.START)]
    out[K] = lk
    return out


def truths(D):
    th0 = ext(P.truth(0.088))
    th1 = ext(P.truth(0.088), np.log(KAPPA_ALT))
    th1[[0, 1]] += np.log(C.cumrate(th0, D).sum() / C.cumrate(th1, D).sum())
    return th0, th1


def likelihood_ratio(W, th_null, th_alt):
    """LR with the restart rule. Returns (ratio, free vector, restricted vector, evaluations)."""
    global _CLAMP_COUNT
    restr, nr, n1 = F.fit(W, F.CELL, th_null)
    s1 = restr.copy(); s1[K] = 0.05                    # from the restricted optimum (a small step off the boundary of the test)
    full, nf, n2 = F.fit(W, F.CELL + [K], s1)
    s2 = th_alt.copy(); s2[F.LIN] = restr[F.LIN]
    cand = F.fit(W, F.CELL + [K], s2)                  # from the alternative's kappa
    n = n1 + n2 + cand[2]
    if cand[1] < nf:
        full, nf = cand[0], cand[1]
    s3 = full.copy(); s3[K] = 0.0
    cand = F.fit(W, F.CELL, s3)                        # restricted fit restarted from the free optimum
    n += cand[2]
    if cand[1] < nr:
        restr, nr = cand[0], cand[1]
    if nr < nf:                                        # the free model contains the restricted one: take the better value
        _CLAMP_COUNT += 1
        full, nf = restr.copy(), nr
    return 2 * (nr - nf), full, restr, n


def world_rng(kind, i):
    """Deterministic per-world RNG stream keyed by (SEED, kind, i)."""
    return np.random.default_rng([SEED, 0 if kind == "null" else 1, i])


def _init(D, th0, th1):
    global _D, _TH
    _D, _TH = D, (th0, th1)


def one_world(job):
    kind, i = job
    t = time.time()
    rng = world_rng(kind, i)
    W = P.simulate(_TH[0] if kind == "null" else _TH[1], _D, rng)
    c0 = _CLAMP_COUNT
    lr, full, restr, n = likelihood_ratio(W, _TH[0], _TH[1])
    clamped = _CLAMP_COUNT - c0
    return kind, i, dict(lr=float(lr), deaths=int(W["e"].sum()), kappa=float(np.exp(full[K])), g_free=float(np.exp(full[2])), g_restr=float(np.exp(restr[2])),
                         evals=int(n), clamped=int(clamped), min=round((time.time() - t) / 60, 1))


def run(D, th0, th1, out=sys.stdout):
    global _CLAMP_COUNT
    ck = Checkpoint(CKPT, meta={"script": "sim/agegrowth_preflight.py", "seed": SEED, "kappa": KAPPA_ALT, "A0": A0, "n": len(D["t0"])})
    jobs = [("null", i) for i in range(N_NULL)] + [("alt", i) for i in range(N_ALT)]
    todo = [j for j in jobs if Checkpoint.key(j) not in ck]
    print(f"  {len(jobs) - len(todo)} worlds already in the checkpoint, {len(todo)} to run", file=out, flush=True)
    with Pool(WORKERS, initializer=_init, initargs=(D, th0, th1)) as p:
        for kind, i, r in p.imap_unordered(one_world, todo, chunksize=1):
            _CLAMP_COUNT += int(r.get("clamped", 0))
            ck.add(Checkpoint.key((kind, i)), r)
            note = f" ; clamp {r['clamped']}" if r.get("clamped") else ""
            print(f"    {kind:4s} {i:3d}: deaths {r['deaths']:4d} ; LR {r['lr']:7.3f} ; kappa {r['kappa']:.3f} ; g free {r['g_free']:.4f} restricted {r['g_restr']:.4f} ; "
                  f"{r['evals']} evaluations ; {r['min']:.1f} min{note}", file=out, flush=True)
    clamps = sum(int(ck[Checkpoint.key(j)].get("clamped", 0)) for j in jobs)
    print(f"  nr < nf clamp activations across all worlds: {clamps}", file=out, flush=True)
    return {k: {f: np.array([ck[Checkpoint.key((k, i))][f] for i in range(n)]) for f in ("lr", "kappa", "g_free", "g_restr")} for k, n in (("null", N_NULL), ("alt", N_ALT))}


def decide(res, out=sys.stdout):
    l0, l1 = res["null"]["lr"], res["alt"]["lr"]
    T = max(float(np.quantile(l0, 0.95)), float(l0.mean()) * 3.84)
    k0, k1 = int(np.sum(l0 > T)), int(np.sum(l1 > T))
    lo0, hi0 = P.wilson(k0, len(l0)); lo1, hi1 = P.wilson(k1, len(l1))
    neg = int(np.sum(l0 < -1e-6) + np.sum(l1 < -1e-6))
    print(f"\nNULL (C2 as fitted): LR mean {l0.mean():.3f} (1 expected for one number), 95th percentile {np.quantile(l0, 0.95):.3f} ; threshold T {T:.3f} ; above: {k0} of {len(l0)} = "
          f"{k0 / len(l0):.3f} [Wilson {lo0:.3f}, {hi0:.3f}] ; fitted kappa median {np.median(res['null']['kappa']):.3f}", file=out)
    print(f"ALTERNATIVE (kappa {KAPPA_ALT:.3f} before age {A0:g}): LR mean {l1.mean():.3f} ; power at T: {k1} of {len(l1)} = {k1 / len(l1):.3f} [Wilson {lo1:.3f}, {hi1:.3f}] ; "
          f"fitted kappa median {np.median(res['alt']['kappa']):.3f} ; constant-g fit absorbs it with g median {np.median(res['alt']['g_restr']):.4f}", file=out)
    print(f"  negative ratios: {neg} (must be 0)", file=out)
    ok0, ok1 = k0 / len(l0) <= 0.08, k1 / len(l1) >= 0.80
    print("=" * 78 + f"\nAGE-GROWTH PREFLIGHT: type I error {'within' if ok0 else 'ABOVE'} 0.08 ; power {'at least' if ok1 else 'BELOW'} 0.80 ; "
          f"{'REGISTRABLE' if ok0 and ok1 and neg == 0 else 'NOT REGISTRABLE'} on the pooled NHANES sample (likelihood ratio, threshold {T:.2f})", file=out)
    return T, ok0 and ok1 and neg == 0


def brute(th, T, s0, s1, lag=C.LAG, step=2e-4):
    """Reference by direct integration of dz/ds = -(z^2 + g z - rho) backwards from z(T - lag) = 0, H = integral of -z (one person)."""
    Tl = max(T - lag, 0.0)
    n = int(round(Tl / step))
    z, H = 0.0, 0.0
    g0, rho0, lk = np.exp(th[2]), np.exp(th[3]), th[K]
    for k in range(n, 0, -1):
        s = (k - 0.5) * Tl / n
        smoking = s0 <= s < s1
        g = g0 * np.exp(lk * (s < A0) + th[9] * smoking)
        rho = rho0 * np.exp(th[10] * smoking)
        f = lambda zz: (zz * zz + g * zz - rho)
        h = Tl / n
        k1 = f(z); k2 = f(z + h / 2 * k1); k3 = f(z + h / 2 * k2); k4 = f(z + h * k3)
        znew = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        H += (np.exp(th[8]) if smoking else 1.0) * (-(z + znew) / 2) * h
        z = znew
    return H


def selftest():
    global A0, _D, _TH, likelihood_ratio
    ok = []
    rng = np.random.default_rng(3)
    n = 3000
    smk = rng.random(n) < 0.6
    t0 = rng.uniform(40, 78, n)
    s0 = np.where(smk, rng.uniform(14, 30, n), np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.7), np.minimum(s0 + rng.uniform(5, 45, n), t0 - 0.5), np.inf)
    D = {"male": (rng.random(n) < 0.5).astype(float), "dose": np.abs(rng.normal(0.7, 0.4, n)), "infl": rng.normal(0, 1, n), "s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(5, 15, n)}
    th0 = ext(P.truth(0.088))
    # (a) kappa = 1 is exactly C2 ; kappa tiny-off-1 is continuous
    a = np.max(np.abs(Hcum_age(ext(th0, 1e-9), D["t1"], D) / _ORIG_HCUM(th0, D["t1"], D) - 1))
    ok.append(np.array_equal(Hcum_age(th0, D["t1"], D), _ORIG_HCUM(th0, D["t1"], D)) and a < 1e-6)
    print(f"selftest (a) kappa = 1 is C2 exactly ; continuity at kappa = 1: {a:.1e}: {ok[-1]}")
    # (b) limits: everyone younger than the switch = C2 with g x kappa ; switch at 0 = C2
    keep = A0
    thk = ext(th0, np.log(1.5)); thg = th0.copy(); thg[2] += np.log(1.5)
    A0 = 1e3; b1 = np.max(np.abs(Hcum_age(thk, D["t1"], D) / _ORIG_HCUM(thg, D["t1"], D) - 1))
    A0 = 0.0; b2 = np.max(np.abs(Hcum_age(thk, D["t1"], D) / _ORIG_HCUM(th0, D["t1"], D) - 1))
    A0 = keep
    ok.append(b1 < 1e-9 and b2 < 1e-9)
    print(f"selftest (b) switch age beyond life = C2 with g x kappa ({b1:.1e}) ; switch age 0 = C2 ({b2:.1e}): {ok[-1]}")
    # (c) closed form against direct integration of the differential equation, people with the switch inside every kind of period
    tha = ext(th0, np.log(KAPPA_ALT))
    worst = 0.0
    for T, a_, b_ in ((72.0, 18.0, 45.0), (72.0, 30.0, 65.0), (58.0, 52.0, np.inf), (72.0, np.inf, np.inf), (48.0, 20.0, 30.0), (66.0, 55.0, 60.0)):
        d = {"s0": np.array([a_]), "s1": np.array([b_])}
        worst = max(worst, abs(Hcum_age(tha, np.array([T]), d)[0] / brute(tha, T, a_, b_) - 1))
    ok.append(worst < 1e-4)
    print(f"selftest (c) closed form against direct integration, six smoking histories: largest relative error {worst:.1e}: {ok[-1]}")
    # (d) simulated deaths match the expectation in the alternative world ; alternative has the null's expected deaths
    t_0, t_1 = truths(D)
    e0, e1 = C.cumrate(t_0, D).sum(), C.cumrate(t_1, D).sum()
    up = t_1.copy(); up[[0, 1]] += 1.2
    obs = np.mean([P.simulate(up, D, np.random.default_rng(70 + j))["e"].sum() for j in range(30)])
    exp_ = (1 - np.exp(-C.cumrate(up, D))).sum()
    ok.append(abs(e1 / e0 - 1) < 1e-9 and abs(obs / exp_ - 1) < 0.04)
    print(f"selftest (d) expected deaths equal in both worlds ({e0:.2f}, {e1:.2f}) ; 30 simulated worlds {obs:.1f} against {exp_:.1f}: {ok[-1]}")
    # (e) the likelihood ratio: near zero in a null world, large in an alternative world, never negative, kappa recovered (rates raised: small sample)
    n0 = t_0.copy(); n0[[0, 1]] += 2.2
    n1 = t_1.copy(); n1[[0, 1]] += 2.2
    lr0, f0, r0, _ = likelihood_ratio(P.simulate(n0, D, np.random.default_rng(11)), n0, n1)
    lr1, f1, r1, _ = likelihood_ratio(P.simulate(n1, D, np.random.default_rng(12)), n0, n1)
    ok.append(lr0 >= 0 and lr1 >= 0 and lr1 > lr0 + 3 and 1.2 < np.exp(f1[K]) < 3.5)
    print(f"selftest (e) LR null world {lr0:.2f} ; alternative world {lr1:.2f} with kappa {np.exp(f1[K]):.2f} (true {KAPPA_ALT:.2f}): {ok[-1]}")
    # (f) decision rule on made-up numbers
    import ast, inspect, io, textwrap
    z = np.ones(100)
    fake = lambda a_, b_: {"null": {"lr": a_, "kappa": z, "g_free": z, "g_restr": z}, "alt": {"lr": b_, "kappa": z[:60], "g_free": z[:60], "g_restr": z[:60]}}
    chi = np.random.default_rng(5).chisquare(1, 100)
    T1, reg1 = decide(fake(chi, np.r_[np.full(52, 30.0), np.full(8, 0.1)]), out=io.StringIO())
    T2, reg2 = decide(fake(chi, np.r_[np.full(40, 30.0), np.full(20, 0.1)]), out=io.StringIO())
    T3, reg3 = decide(fake(chi * 3, np.full(60, 9.0)), out=io.StringIO())
    ok.append(reg1 and not reg2 and T3 > 9.0 and not reg3 and not decide(fake(np.r_[chi[:99], -0.5], np.full(60, 30.0)), out=io.StringIO())[1])
    print(f"selftest (f) decision rule: passes at power 0.87 ; fails at 0.67 ; an inflated null raises the threshold to {T3:.1f} and fails ; a negative ratio fails: {ok[-1]}")
    # (g) scalar-T never-smoker (s0 = s1 = inf, lk != 0) is finite and matches vector-T
    d_ns = {"s0": np.array([np.inf, 20.0]), "s1": np.array([np.inf, 60.0])}
    g_fin, g_err = True, 0.0
    for th_s in (tha, ext(th0, -0.7)):
        h_sc = Hcum_age(th_s, 72.0, d_ns)
        h_vec = Hcum_age(th_s, np.full(2, 72.0), d_ns)
        g_fin = g_fin and bool(np.all(np.isfinite(h_sc))) and h_sc.shape == h_vec.shape
        g_err = max(g_err, float(np.max(np.abs(h_sc - h_vec))))
    ok.append(g_fin and g_err < 1e-12)
    print(f"selftest (g) scalar-T never-smoker finite and matches vector-T (max abs diff {g_err:.1e}): {ok[-1]}")
    # (h) static AST check of e47_threshold_preflight.design(): zero forbidden outcome columns
    forbidden = {"e", "death", "cancer_death", "mortstat", "ucod", "ucod_leading"}
    tree = ast.parse(textwrap.dedent(inspect.getsource(P.design)))
    fn = next(node for node in tree.body if isinstance(node, ast.FunctionDef))
    body_nodes = fn.body[1:] if (fn.body and isinstance(fn.body[0], ast.Expr) and isinstance(fn.body[0].value, ast.Constant) and isinstance(fn.body[0].value.value, str)) else fn.body
    strs = {node.value.lower() for stmt in body_nodes for node in ast.walk(stmt) if isinstance(node, ast.Constant) and isinstance(node.value, str)}
    ret_keys = {k.value.lower() for stmt in body_nodes for node in ast.walk(stmt) if isinstance(node, ast.Return) and isinstance(node.value, ast.Dict)
                for k in node.value.keys if isinstance(k, ast.Constant) and isinstance(k.value, str)}
    leaked = (strs | ret_keys) & forbidden
    ok.append(bool(ret_keys) and not leaked)
    print(f"selftest (h) AST check of P.design() returned keys {sorted(ret_keys)}, forbidden hits {sorted(leaked)}: {ok[-1]}")
    # (i) RNG seed distinctness across ("null", 0), ("null", 1), ("alt", 0) and Checkpoint.key uniqueness
    probe_jobs = [("null", 0), ("null", 1), ("alt", 0)]
    rng_draws = [world_rng(k, idx).random(4).tobytes() for k, idx in probe_jobs]
    rng_det = world_rng("null", 0).random(4).tobytes() == rng_draws[0]
    keep_d, keep_th, keep_lr = _D, _TH, likelihood_ratio
    try:
        d_tiny = {k: v[:40] for k, v in D.items()}
        up_tiny = t_0.copy(); up_tiny[[0, 1]] += 3.5
        _init(d_tiny, up_tiny, up_tiny)
        sim_sigs = []
        def _lr_stub(W, a_, b_):
            sim_sigs.append((W["e"].tobytes(), W["t1"].tobytes()))
            return 0.0, a_, a_, 0
        likelihood_ratio = _lr_stub
        for job in probe_jobs:
            one_world(job)
    finally:
        _D, _TH, likelihood_ratio = keep_d, keep_th, keep_lr
    all_jobs = [("null", idx) for idx in range(N_NULL)] + [("alt", idx) for idx in range(N_ALT)]
    ck_keys = {Checkpoint.key(j) for j in all_jobs}
    ok.append(len(set(rng_draws)) == 3 and rng_det and len(set(sim_sigs)) == 3 and len(ck_keys) == N_NULL + N_ALT)
    print(f"selftest (i) distinct world RNG streams ({len(set(rng_draws))}/3 direct, {len(set(sim_sigs))}/3 via one_world) ; unique Checkpoint keys ({len(ck_keys)}/{N_NULL + N_ALT}): {ok[-1]}")
    # (j) in_bounds() accepts valid kappa = KAPPA_ALT and rejects out-of-range kappa = 50.0, 0.05
    j_ok = (F.in_bounds is in_bounds and in_bounds(th0) and in_bounds(ext(th0, np.log(KAPPA_ALT)))
            and not in_bounds(ext(th0, np.log(50.0))) and not in_bounds(ext(th0, np.log(0.05))))
    ok.append(j_ok)
    print(f"selftest (j) in_bounds() accepts kappa = 1, {KAPPA_ALT:.2f} and rejects kappa = 50.0, 0.05: {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def _configure_warnings():
    """Silence benign overflow/divide-by-zero and optimizer probe noise while keeping IEEE-754 invalid-value warnings visible."""
    warnings.filterwarnings("ignore", category=RuntimeWarning, message=r"(overflow|underflow|divide by zero) encountered.*")
    warnings.filterwarnings("ignore", category=UserWarning, module=r"scipy\.optimize(\.|$)")
    warnings.filterwarnings("default", message="invalid value.*")


def main():
    _configure_warnings()
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    t = time.time()
    D = P.design(Path(sys.argv[-1]))
    th0, th1 = truths(D)
    e0, e1 = C.cumrate(th0, D), C.cumrate(th1, D)
    young = D["t0"] < 55
    print("AGE-GROWTH PREFLIGHT (rule P0): POWER OF THE POOLED NHANES SAMPLE TO SEPARATE AGE-DEPENDENT CLONE GROWTH FROM C2 (every death simulated; no outcome read)")
    print(f"  design: {len(D['t0'])} adults ; examined before 55: {int(young.sum())}")
    print(f"  expected deaths, all: null {e0.sum():.1f} ; alternative {e1.sum():.1f} (r scaled by {np.exp(th1[0] - th0[0]):.4f})")
    print(f"  expected deaths, examined before 55: null {e0[young].sum():.1f} ; alternative {e1[young].sum():.1f} (ratio {e1[young].sum() / e0[young].sum():.3f}) ; at 55 or later: null {e0[~young].sum():.1f} ; alternative {e1[~young].sum():.1f}")
    print(f"  kappa {KAPPA_ALT:.4f} before age {A0:g} (unit U2b on blood clones, claim C-093) ; {N_NULL}+{N_ALT} worlds ; seed {SEED} ; {WORKERS} processes", flush=True)
    if "--time" in sys.argv:
        _init(D, th0, th1)
        for job in (("null", 10_000), ("alt", 10_000)):
            k, i, r = one_world(job)
            print(f"  timing world {k}: LR {r['lr']:.3f}, kappa {r['kappa']:.3f}, {r['evals']} evaluations, clamps {r['clamped']}, {r['min']:.1f} min", flush=True)
        return 0
    res = run(D, th0, th1)
    decide(res)
    print(f"  wall time {(time.time() - t) / 3600:.2f} hours")
    return 0


if __name__ == "__main__":
    sys.exit(main())
