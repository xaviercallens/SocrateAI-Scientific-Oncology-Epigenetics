"""G-T2: model C2 with a relaxation after stopping (the alternative reading of the published decay).

Same as E17's C2 while smoking (growth g multiplied by exp(e2)); after the stop date the multiplier relaxes to 1 with time constant tau:
g(t) = g exp(e2 exp(-(t - s1)/tau)), approximated by K = 40 yearly steps (closed form on each step, as E17), then g. Conversion and
initiation as in C2. tau -> 0 gives C2 with the excess switched off at once; tau -> infinity keeps smoking-level growth for K years.
Used only in the preflight (simulated deaths); never fitted to the real data in this module.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as C  # noqa: E402

K = 40


def Hrelax(th, tau, T, D, lag=C.LAG, K=K):
    g, rho = np.exp(th[2]), np.exp(th[3])
    p0, q0 = C.roots(g, rho)
    ps, qs = C.roots(g * np.exp(th[9]), rho * np.exp(th[10]))
    Tl = np.maximum(T - lag, 0.0)
    a = np.minimum(D["s0"], Tl)
    b = np.maximum(np.minimum(D["s1"], Tl), a)
    start_tail = np.minimum(b + K, Tl)
    tot, z = C.piece(np.zeros_like(Tl), Tl - start_tail, p0, q0)
    for k in range(K - 1, -1, -1):
        L = np.minimum(b + k + 1, Tl) - np.minimum(b + k, Tl)
        pk, qk = C.roots(g * np.exp(th[9] * np.exp(-(k + 0.5) / tau)), rho * np.exp(th[10] * np.exp(-(k + 0.5) / tau)))
        i, z = C.piece(z, L, pk, qk)
        tot = tot + i
    i2, z = C.piece(z, b - a, ps, qs)
    i1, z = C.piece(z, a, p0, q0)
    return tot + i1 + np.exp(th[8]) * i2


def _swap(fn_name, tau):
    """Context: replace C.Hcum by the relaxing version for the persons in the current call."""
    class Ctx:
        def __enter__(s):
            s.old = C.Hcum
            C.Hcum = lambda th, T, D, lag=C.LAG: Hrelax(th, tau, T, D, lag)
        def __exit__(s, *a):
            C.Hcum = s.old
    return Ctx()


def cumrate(th, tau, D, t1=None):
    """C.cumrate with the relaxing hazard for former smokers (finite s1); everyone else is unchanged (identical formula)."""
    out = C.cumrate(th, D, t1)
    f = np.isfinite(D["s1"])
    if not f.any():
        return out
    sub = {k: (v[f] if hasattr(v, "__len__") and len(v) == len(f) else v) for k, v in D.items()}
    t1s = None if t1 is None else t1[f]
    with _swap("cumrate", tau):
        out[f] = C.cumrate(th, sub, t1s)
    return out


def hazard(th, tau, T, D):
    with _swap("hazard", tau):
        return C.hazard(th, T, D)
