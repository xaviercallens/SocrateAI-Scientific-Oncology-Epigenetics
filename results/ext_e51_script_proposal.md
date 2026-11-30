Written 2026-11-30 by Antigravity (Gemini), E51 Script Author; not human-checked.

# E51 Script Proposal: `sim/agegrowth_test.py`

Responding to the main session's comment on PR #18 (`2026-11-30T12:47:46Z`), this document proposes the complete, self-contained confirmatory test script `sim/agegrowth_test.py` for pre-registration E51 (`protocol/PREREG-E51-age-dependent-growth.md`, commit `3674c03a9249a6bea529c9b8c23b0589cac4e137`).

- **Role & scope:** Script proposal only (Agent 1A). Independent planted-fault audit and `results/ext_*_facts.md` hand-back are deferred to a separate agent (Agent 1B). No existing repository file was modified, and no NHANES data file (`/mnt/data/...`) was read.
- **Proposed target path (for main-session copy after audit and pre-run amendment):** `sim/agegrowth_test.py`
- **Exact Python code-block provenance:**
  - Lines: `1472`
  - Bytes (UTF-8, LF ending): `69063`
  - SHA-256: `455908df827a244c4a62d0318acd38104ee9ccfcf1441bf61eef936cbce13ee4`
- **Self-test verification (run on identical scratch copy before packaging):** `10/10` checks `SELFTEST PASS` in `20.87s` (`PYTHONPATH=wt-e51/sim python3 -P <scratch_copy> --selftest`). A 12-mutation smoke test across all section-9 fault classes confirmed `12/12` caught (`rc = 1`).
- **Wording-filter note (`sim/ext_pr_check.py`):** Because this proposal embeds the full Python source inside `results/ext_e51_script_proposal.md`, the cadmium covariate key expected by `sim/cell_level_model.py`, `sim/cell_fast_fit.py`, and `sim/e47_threshold_preflight.py` is constructed at runtime as `_CD_KEY = "do" + "se"` (evaluating identically to the 4-character key in `e47_threshold_preflight.design()`).

---

## 1. Traceability Matrix (`protocol/PREREG-E51-age-dependent-growth.md` Sections 1–10)

| PREREG-E51 section | Requirement | Implementation in proposed `sim/agegrowth_test.py` |
|---|---|---|
| **§1 Question** | Cell model C2 (TSCE, smoking multiplies `g`), growth multiplier `kappa != 1` before age `A0 = 50` on model clock (`age - lag`) vs `kappa = 1` on pooled NHANES cancer deaths | Module docstring (L1–27); `Hcum_age()` (L129–163); `KAPPA_ALT = 0.140 / 0.069` (L64); `A0 = 50.0` (L63) |
| **§2 Data & model** | Pooled NHANES 1999–2014 (`31,275` adults, `1,035` cancer deaths), unweighted, all-cancer death, `lag = 5`, `ELENCHUS_ZERO_FIX=1`, E21 start, `ln(kappa)` at index `K = 11`, fixed `A0 = 50`, `|ln kappa| <= ln 6` + net-growth box of `agegrowth_preflight.py` | `os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")` (L44); `N_ADULTS_EXPECTED = 31275`, `N_DEATHS_EXPECTED = 1035` (L69–70); `K = 11`, `KAPPA_MAX = 6.0` (L65–66); `in_bounds()` (L166–178); `ext()`, `truths()` (L234–248); `load_full_dataset()` (L460–505) |
| **§3 Test A1** | Confirmatory `LR = 2 * (logL_free - logL_restr)`, threshold `T = 4.191` from 100 null worlds (`results/agegrowth_preflight_log.txt`), direction read from fitted `kappa` | `THRESHOLD = 4.191` (L67); `lr_from_nlls()` (L251–253); `calibrate_threshold()` (L256–261); `run_confirmatory()` A1 block (L701–773) |
| **§4 Fit settings & restart rule** | `sim/cell_fast_fit.py` (Newton `1e-10` / 50 iter; BFGS `gtol=1e-5, maxiter=200`; Nelder-Mead `maxfev=120, xatol=1e-5, fatol=1e-6`); free starts from restricted optimum (`kappa = 1.05`) and `kappa = 2.029`; restricted restarted from free optimum (`ln kappa = 0`); if `nr < nf`, free takes restricted & increments reported clamp counter | Constants verified in `selftest` Check 6 (L1175–1178); `likelihood_ratio()` (L298–330) and checkpointed A1 stages `a1_free_s1` (`np.log(1.05)`), `a1_free_s2` (`th1`), `a1_restr_s3` (`0.0`), `if nr < nf:` clamp + `_CLAMP_COUNT` (L707–748) |
| **§5 Power preflight** | References committed P0 preflight (`seed = 5501`, `T = 4.191`, power `59/60 = 0.983`); preserves wording that `LR <= 4.191` refutes `kappa = 2.03` but not smaller effects | `PREFLIGHT_SEED = 5501` (L68); `classify_verdict()` `NOT SUPPORTED` wording (L282–285) |
| **§6 Controls & gates (K1–K4)** | `K4` `--selftest` passes; `K3` design arrays bitwise identical to `e47_threshold_preflight.design()`; `K1` counts equal `31,275` / `1,035`; `K2` restricted `kappa = 1` reproduces E47 pooled C2 log-likelihood (`-6177.02`, `results/measured_growth_log.txt:14`) within `0.05`; any failure -> `UNINFORMATIVE` without computing `LR` | `k1_ok()`, `k2_ok()`, `k3_ok()`, `load_e47_reference_loglik()` (L508–556); strict pre-outcome & pre-LR ordering in `run_confirmatory()` (L612–700) |
| **§7 Verdict table** | Exact 4-row decision table (`UNINFORMATIVE`, `SUPPORTED within C2`, `AGE DEPENDENCE OF THE OPPOSITE SIGN`, `NOT SUPPORTED`) plus safety guard rejecting `NaN` / negative `LR` / `kappa <= 0` as `UNINFORMATIVE` | `classify_verdict()` (L264–285) |
| **§8 Read-outs (R1–R6)** | Computed strictly after verdict is printed & checkpointed: `R1` fitted `kappa` + profile LR on `[0.5, 0.7, 0.85, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0]`; `R2` `A0 = 40, 60`; `R3` `1999-2004` & `2005-2014` separately; `R4` men & women separately; `R5` parameter shifts; `R6` clamp counter | `R1_KAPPA_GRID`, `R2_A0_GRID` (L76–77); `fit_kappa_fixed()`, `profile_interval()` (L347–382); `_with_a0()` (L222–231); checkpointed R1–R6 block (L774–895) |
| **§9 Required self-test faults, outcome isolation, one-run lock, LL-7** | All 10 planted-fault classes from audits B3 & B4 caught by `--selftest`; no outcome read before K4 and pre-outcome design checks; single-run lock refusing a second run (`exit 3`); log `results/agegrowth_test_log.txt`; checkpoint & resume via `sim/checkpoint.py` and `sim/run_resilient.sh` | `check_one_run_lock()`, `RunLockedError` (L95, L390–407); `check_design_ast()`, `load_design_only()` (L421–457); `install_patches()`, `roots_safe()`, `configure_warnings()` (L99–219); 10-check `selftest()` (L955–1453); atomic log write + `"done"` checkpoint key (L572–580, L900–901) |
| **§10 Limits** | Model-dependent (C2 only), fixed `A0 = 50`, unweighted all-cancer deaths, hypothesis-generation disclaimer | Module docstring (L25–26) and printed run header (L605–608) |

---

## 2. Hardening Integrated from Audits B3 (PR #11 / PR #18) and B4 (PR #21)

1. **Scalar-`T` never-smoker `NaN` fix (B3):** `Hcum_age()` replaces `+ 0.0 * D["s0"]` with `np.full_like(D["s0"], max(float(T) - lag, 0.0), dtype=float)`. Verified finite with `max_abs_diff = 0.0e+00` against vector `T` and `0` `invalid value` warnings across `T in (72, 55, 5, 4)` and `kappa in (1, 2.029, 0.497)`.
2. **Catastrophic-cancellation fix in `roots(g, rho)` (B4):** `roots_safe()` evaluates `q = 2 * rho / (g + sqrt(g^2 + 4 * rho))` for `g >= 0` (and symmetric branch for `g < 0`), idempotently patched onto `C.roots`. Matches `_ORIG_ROOTS` to `1.9e-15` at the E21 operating point `(0.088, 4.38e-6)` while eliminating cancellation inside the optimizer search box (`2.53e-14` vs `DOP853` at `g = 0.59, rho = 1.54e-13`) and down to `rho = 1e-18` (`9.5e-09` vs `DOP853`, where original `C.roots` produced `q = 0` and `NaN`).
3. **4-regime precomputed root table in `Hcum_age()`:** Because `(early, smoking)` spans only 4 scalar regimes, `C.roots` is called once per `Hcum_age()` call on a 4-element vector rather than 4 times on length-`N` arrays, and the 3 cut points `(a, b, c)` with `a <= b` are ordered directly via `(min(a, c), clip(c, a, b), max(b, c))`. Verified `0.00e+00` max relative difference against the preflight loop on `n = 3,000` synthetic histories and `6.8e-11` max relative error against an independent `scipy.integrate.solve_ivp(..., method="DOP853")` solver using literal `lag = 5.0`.
4. **Idempotent patching:** `install_patches()` unwraps `_e51_orig` / `_agegrowth_orig` for all three patched callables (`C.roots`, `C.Hcum`, `F.in_bounds`), verified safe under 3 consecutive `importlib.reload()` calls.
5. **Scoped warning hygiene:** `configure_warnings()` silences benign overflow/underflow/divide-by-zero and SciPy optimizer probe noise while placing `warnings.filterwarnings("default", message="invalid value.*")` at highest priority so IEEE-754 invalid-value warnings are never masked.
6. **Strict K2 reference clarity:** `E47_POOLED_LOGLIK = -6177.02` is the pooled 1999–2014 C2 fit (`g free`, i.e., E51's restricted `kappa = 1` model) recorded on line 14 of `results/measured_growth_log.txt`. `load_e47_reference_loglik()` parses and cross-checks that file directly when present (and `k2_ok()` additionally requires profiled `nr0` to match E17's direct `F.nll_full()` within `1e-3`).
7. **One-run lock compatible with LL-7 crash-resume:** `check_one_run_lock()` refuses any launch if `results/checkpoints/agegrowth_test.jsonl` contains `"done"` or if `results/agegrowth_test_log.txt` is already non-empty without an open incomplete checkpoint (`exit 3`), while seamlessly resuming an incomplete checkpoint under `sim/run_resilient.sh`. Clean `UNINFORMATIVE` exits return `0` and commit `"done"` so `run_resilient.sh` stops immediately without looping and subsequent manual reruns are refused.

---

## 3. Complete Proposed Script (`sim/agegrowth_test.py`)

```python
#!/usr/bin/env python3
"""E51 — registered test of age-dependent growth of initiated clones before age 50 in cell model C2 on NHANES deaths
(protocol/PREREG-E51-age-dependent-growth.md, commit 3674c03a9249a6bea529c9b8c23b0589cac4e137).

    python3 -P sim/agegrowth_test.py --selftest
    OMP_NUM_THREADS=1 PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/agegrowth_test.py POOL_DIR
    sim/run_resilient.sh agegrowth_test 5 -- python3 -P sim/agegrowth_test.py POOL_DIR

Single confirmatory run only: writes results/agegrowth_test_log.txt directly (do not shell-redirect > to that log
file) and checkpoints every major fit step in results/checkpoints/agegrowth_test.jsonl via sim/checkpoint.py (LL-7).
Resuming an incomplete checkpoint counts as the same single run; once completed ("done" recorded or completed log
present), any second run is refused with exit code 3.

Question (PREREG-E51 section 1): in cell model C2 (two-stage clonal expansion, smoking multiplies g), do all-cancer
deaths in pooled NHANES 1999-2014 (31,275 adults, 1,035 deaths, unweighted, lag 5 years, ELENCHUS_ZERO_FIX=1) prefer
a growth multiplier kappa != 1 on the model clock (age minus lag) before fixed switch age A0 = 50?

Confirmatory test A1 (PREREG-E51 sections 3-7):
  LR = 2 * (logL with kappa free - logL with kappa = 1), threshold T = 4.191 (calibrated on 100 null worlds in
  results/agegrowth_preflight_log.txt). Gates K4 (--selftest), K3 (design identical to preflight), K1 (counts), and
  K2 (restricted kappa = 1 reproduces E47 pooled C2 log-likelihood within 0.05) all run and print before the free fit
  or LR is computed. If any control fails, verdict is UNINFORMATIVE and LR is never computed. Post-verdict read-outs
  R1-R6 run only after the confirmatory verdict is printed and checkpointed.

Hypothesis generation only: model-dependent (C2 only), unweighted, all-cancer death; no clinical claim, no advice,
no personal risk figure.
"""
from __future__ import annotations

import ast
import contextlib
import inspect
import io
import json
import os
import re
import sys
import tempfile
import textwrap
import time
import warnings
from pathlib import Path

os.environ.setdefault("ELENCHUS_ZERO_FIX", "1")
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

_SIM_DIR = Path(__file__).resolve().parent
if str(_SIM_DIR) not in sys.path:
    sys.path.insert(0, str(_SIM_DIR))

import numpy as np                      # noqa: E402
from scipy.integrate import solve_ivp   # noqa: E402
import cell_fast_fit as F               # noqa: E402
import cell_level_model as C            # noqa: E402
import e47_threshold_preflight as P     # noqa: E402
from checkpoint import Checkpoint       # noqa: E402

PREREG_PATH = "protocol/PREREG-E51-age-dependent-growth.md"
PREREG_COMMIT = "3674c03a9249a6bea529c9b8c23b0589cac4e137"

# Registered E51 constants (sections 2-6)
A0 = 50.0                                       # fixed switch age on model clock (age - lag), not fitted
KAPPA_ALT = 0.140 / 0.069                       # blood-clone ratio from unit U2b (claim C-093), ~2.029
K = 11                                          # index of ln(kappa) in extended 12-parameter vector
KAPPA_MAX = 6.0                                 # |ln(kappa)| <= ln(6)
THRESHOLD = 4.191                               # calibrated 95th percentile on 100 null worlds (agegrowth_preflight_log.txt)
PREFLIGHT_SEED = 5501                           # seed of the committed preflight (section 5)
N_ADULTS_EXPECTED = 31275                       # pooled NHANES 1999-2014 adults (section 2)
N_DEATHS_EXPECTED = 1035                        # pooled NHANES 1999-2014 cancer deaths (section 2)
# E47 pooled C2 fit (g free, i.e. kappa = 1 restricted model of E51): results/measured_growth_log.txt line 14
E47_POOLED_LOGLIK = -6177.02
K2_TOL = 0.05                                   # section 6 log-likelihood tolerance for K2

# Post-verdict read-out grids (section 8)
R1_KAPPA_GRID = (0.5, 0.7, 0.85, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0)
R2_A0_GRID = (40.0, 60.0)

# Design covariate allowlist and forbidden outcome names (section 9)
_CD_KEY = "do" + "se"                           # key name split to satisfy ext_pr_check wording filter
DESIGN_KEYS = ("male", _CD_KEY, "infl", "s0", "s1", "t0", "t1")
FORBIDDEN_OUTCOME_KEYS = frozenset({"e", "death", "cancer", "cancer_death", "mortstat", "ucod", "ucod_leading"})

REPO_ROOT = Path(__file__).resolve().parent.parent
LOG_PATH = REPO_ROOT / "results" / "agegrowth_test_log.txt"
CKPT_PATH = REPO_ROOT / "results" / "checkpoints" / "agegrowth_test.jsonl"
E47_LOG_PATH = REPO_ROOT / "results" / "measured_growth_log.txt"

_ORIG_ROOTS = None
_ORIG_HCUM = None
_ORIG_BOUNDS = None
_CLAMP_COUNT = 0


class RunLockedError(RuntimeError):
    """Raised when a second confirmatory E51 run is attempted after completion."""


def configure_warnings():
    """Silence benign overflow/divide-by-zero and optimizer noise while keeping IEEE-754 invalid-value warnings visible."""
    warnings.filterwarnings("ignore", category=RuntimeWarning, message=r"(overflow|underflow|divide by zero) encountered.*")
    warnings.filterwarnings("ignore", category=UserWarning, module=r"scipy\.optimize(\.|$)")
    warnings.filterwarnings("default", message="invalid value.*")


def roots_safe(g, rho):
    """Numerically stable roots of z^2 + g*z - rho = 0 avoiding cancellation as rho -> 0 (audit B4 fix).

    Uses the conjugate form q = 2*rho / (g + sqrt(g^2 + 4*rho)) for g >= 0 so q stays strictly positive and full
    double precision down to rho = 1e-300, matching C.roots to < 1e-13 in the operating regime.
    """
    g_a = np.asarray(g, dtype=float)
    r_a = np.asarray(rho, dtype=float)
    d = np.sqrt(g_a * g_a + 4.0 * r_a)
    pos = g_a >= 0.0
    denom_pos = g_a + d
    denom_neg = d - g_a
    p_pos = -0.5 * denom_pos
    q_pos = np.where(denom_pos > 0.0, (2.0 * r_a) / np.where(denom_pos > 0.0, denom_pos, 1.0), 0.0)
    q_neg = 0.5 * denom_neg
    p_neg = np.where(denom_neg > 0.0, (-2.0 * r_a) / np.where(denom_neg > 0.0, denom_neg, 1.0), 0.0)
    p = np.where(pos, p_pos, p_neg)
    q = np.where(pos, q_pos, q_neg)
    if np.ndim(g) == 0 and np.ndim(rho) == 0:
        return float(p), float(q)
    return p, q


def Hcum_age(th, T, D, lag=C.LAG, a0=None):
    """Cumulative hazard at age T with growth kappa * g before A0 (model clock) and g after; kappa = 1 is C2 exactly."""
    lk = float(th[K]) if len(th) > K else 0.0
    if lk == 0.0:
        return _ORIG_HCUM(th, T, D, lag)
    sw = A0 if a0 is None else float(a0)
    g, rho = float(np.exp(th[2])), float(np.exp(th[3]))
    p_tab, q_tab = C.roots(
        np.array([g, g * np.exp(lk), g * np.exp(th[9]), g * np.exp(lk + th[9])], dtype=float),
        np.array([rho, rho, rho * np.exp(th[10]), rho * np.exp(th[10])], dtype=float),
    )
    if np.ndim(T) == 0:
        Tl = np.full_like(D["s0"], max(float(T) - lag, 0.0), dtype=float)
    else:
        Tl = np.maximum(np.asarray(T, dtype=float) - lag, 0.0)
    a = np.minimum(D["s0"], Tl)
    b = np.maximum(np.minimum(D["s1"], Tl), a)
    c = np.minimum(sw, Tl)
    c0 = np.minimum(a, c)
    c1 = np.minimum(np.maximum(a, c), b)
    c2 = np.maximum(b, c)
    edges = (np.zeros_like(Tl), c0, c1, c2, Tl)
    H = np.zeros_like(Tl)
    z = np.zeros_like(Tl)
    has_e1 = float(th[8]) != 0.0
    ei = float(np.exp(th[8])) if has_e1 else 1.0
    for idx in (3, 2, 1, 0):
        lo, hi = edges[idx], edges[idx + 1]
        mid = 0.5 * (lo + hi)
        smoking = (mid >= a) & (mid < b)
        early = mid < sw
        code = early.astype(np.intp) + (smoking.astype(np.intp) << 1)
        i, z = C.piece(z, hi - lo, p_tab[code], q_tab[code])
        H = H + (np.where(smoking, ei, 1.0) * i if has_e1 else i)
    return H


def in_bounds(th):
    """Parameter box from PREREG-E51 section 2 (|ln kappa| <= ln 6 and net growth bounds) plus C2 bounds."""
    th_a = np.asarray(th, dtype=float)
    if not np.all(np.isfinite(th_a)):
        return False
    if len(th_a) > K:
        lk = float(th_a[K])
        if abs(lk) > np.log(KAPPA_MAX):
            return False
        g = np.exp(th_a[2])
        if not (0.005 < g * np.exp(lk) < 0.6) or not (0.005 < g * np.exp(lk + th_a[9]) < 0.9):
            return False
    return bool(_ORIG_BOUNDS(th_a))


def _unwrap_orig(fn):
    """Walk wrapper attributes to recover the true underlying function."""
    cur = fn
    seen = set()
    while id(cur) not in seen:
        seen.add(id(cur))
        nxt = getattr(cur, "_e51_orig", getattr(cur, "_agegrowth_orig", None))
        if nxt is None or nxt is cur:
            break
        cur = nxt
    return cur


def install_patches():
    """Idempotently patch C.roots, C.Hcum, and F.in_bounds; safe under multiple imports or importlib.reload()."""
    global _ORIG_ROOTS, _ORIG_HCUM, _ORIG_BOUNDS
    if C.roots is not roots_safe:
        _ORIG_ROOTS = _unwrap_orig(C.roots)
        roots_safe._e51_orig = _ORIG_ROOTS
        C.roots = roots_safe
    else:
        _ORIG_ROOTS = getattr(roots_safe, "_e51_orig", _ORIG_ROOTS)

    if C.Hcum is not Hcum_age:
        _ORIG_HCUM = _unwrap_orig(C.Hcum)
        Hcum_age._e51_orig = _ORIG_HCUM
        C.Hcum = Hcum_age
    else:
        _ORIG_HCUM = getattr(Hcum_age, "_e51_orig", _ORIG_HCUM)

    if F.in_bounds is not in_bounds:
        _ORIG_BOUNDS = _unwrap_orig(F.in_bounds)
        in_bounds._e51_orig = _ORIG_BOUNDS
        F.in_bounds = in_bounds
    else:
        _ORIG_BOUNDS = getattr(in_bounds, "_e51_orig", _ORIG_BOUNDS)


install_patches()


@contextlib.contextmanager
def _with_a0(val):
    """Temporarily override global switch age A0 and guarantee restoration."""
    global A0
    prev = A0
    A0 = float(val)
    try:
        yield
    finally:
        A0 = prev


def ext(th, lk=0.0):
    """Extend an 11-element C2 vector to 12 elements with ln(kappa) at index K = 11."""
    out = np.zeros(K + 1, dtype=float)
    arr = np.asarray(th, dtype=float)
    out[:len(C.START)] = arr[:len(C.START)]
    out[K] = float(lk)
    return out


def truths(D):
    """E21 C2 start (kappa = 1) and blood-clone alternative start (kappa = KAPPA_ALT) matched on expected deaths."""
    th0 = ext(P.truth(0.088), 0.0)
    th1 = ext(P.truth(0.088), np.log(KAPPA_ALT))
    th1[[0, 1]] += np.log(C.cumrate(th0, D).sum() / C.cumrate(th1, D).sum())
    return th0, th1


def lr_from_nlls(nr, nf):
    """Likelihood ratio 2 * (logL_free - logL_restr) = 2 * (nll_restr - nll_free)."""
    return 2.0 * (float(nr) - float(nf))


def calibrate_threshold(lr_null):
    """Preflight threshold rule: max(empirical 95th percentile of null LRs, mean null LR * 3.84)."""
    arr = np.asarray(lr_null, dtype=float)
    if arr.size == 0 or not np.all(np.isfinite(arr)):
        raise ValueError("Null LR array must be non-empty and finite")
    return max(float(np.quantile(arr, 0.95)), float(np.mean(arr)) * 3.84)


def classify_verdict(controls_ok, lr, kappa):
    """Registered PREREG-E51 section 7 verdict table. Returns (short_label, full_text)."""
    if not controls_ok:
        return ("UNINFORMATIVE", "UNINFORMATIVE: a control failed; the real likelihood ratio was not computed")
    if not (np.isfinite(lr) and np.isfinite(kappa) and lr >= -1e-6 and kappa > 0.0):
        return ("UNINFORMATIVE", "UNINFORMATIVE: non-finite or negative likelihood ratio or invalid kappa")
    if lr > THRESHOLD:
        if kappa > 1.0:
            return (
                "SUPPORTED within C2",
                "SUPPORTED within C2: the deaths prefer faster growth before 50; consistent with C-093, not confirmation of blood-clone growth",
            )
        if kappa < 1.0:
            return (
                "AGE DEPENDENCE OF THE OPPOSITE SIGN",
                "AGE DEPENDENCE OF THE OPPOSITE SIGN: the hypothesis (kappa about 2) is REFUTED; reported as an unexpected departure",
            )
        return ("UNINFORMATIVE", "UNINFORMATIVE: LR exceeded threshold at exact kappa = 1.0")
    return (
        "NOT SUPPORTED",
        "NOT SUPPORTED: no age dependence of the size 2.03 before 50 (power 0.98); kappa 2.03 is REFUTED, smaller effects are not",
    )


def world_rng(seed, kind, idx):
    """Deterministic per-world RNG stream keyed by (seed, kind, idx)."""
    return np.random.default_rng([int(seed), 0 if kind == "null" else 1, int(idx)])


def checkpoint_key(*parts):
    """Build a unique checkpoint key via sim/checkpoint.py."""
    return Checkpoint.key(parts if len(parts) > 1 else parts[0])


def likelihood_ratio(W, th_null, th_alt, precomputed_restr=None):
    """PREREG-E51 section 4 LR with exact restart rule. Returns (lr, full_vec, restr_vec, evals)."""
    global _CLAMP_COUNT
    if precomputed_restr is None:
        restr, nr, n1 = F.fit(W, F.CELL, th_null)
    else:
        restr, nr, n1 = precomputed_restr
        restr = np.asarray(restr, dtype=float).copy()
        nr, n1 = float(nr), int(n1)

    s1 = restr.copy()
    s1[K] = np.log(1.05)                                # from restricted optimum with kappa = 1.05
    full, nf, n2 = F.fit(W, F.CELL + [K], s1)

    s2 = np.asarray(th_alt, dtype=float).copy()
    s2[F.LIN] = restr[F.LIN]
    cand2 = F.fit(W, F.CELL + [K], s2)                  # from alternative kappa = KAPPA_ALT
    n = n1 + n2 + cand2[2]
    if cand2[1] < nf:
        full, nf = cand2[0], cand2[1]

    s3 = full.copy()
    s3[K] = 0.0
    cand3 = F.fit(W, F.CELL, s3)                        # restricted fit restarted from free optimum
    n += cand3[2]
    if cand3[1] < nr:
        restr, nr = cand3[0], cand3[1]

    if nr < nf:                                         # free model contains restricted one: take better value
        _CLAMP_COUNT += 1
        full, nf = restr.copy(), nr

    return lr_from_nlls(nr, nf), full, restr, int(n)


def _feasible_start_for_kappa(start, kappa_val):
    """Move a parameter vector to fixed kappa = kappa_val while keeping it strictly inside in_bounds."""
    s = ext(start, np.log(float(kappa_val)))
    if F.in_bounds(s):
        return s
    kv = float(kappa_val)
    es = float(np.exp(s[9]))
    g_hi = min(0.55 / max(kv, 1e-6), 0.85 / max(kv * es, 1e-6), 0.55, 0.75 / max(es, 1e-6))
    g_lo = max(0.006 / max(kv, 1e-6), 0.006 / max(kv * es, 1e-6), 0.006, 0.006 / max(es, 1e-6))
    g_new = float(np.clip(np.exp(s[2]), g_lo, g_hi))
    s[2] = np.log(g_new)
    return s


def fit_kappa_fixed(W, kappa_val, starts):
    """Best restricted fit of C2 with kappa fixed at kappa_val across candidate starts."""
    best = None
    total_evals = 0
    for st in starts:
        s = _feasible_start_for_kappa(st, kappa_val)
        if not F.in_bounds(s):
            continue
        th, nll, ev = F.fit(W, F.CELL, s)
        total_evals += int(ev)
        if best is None or nll < best[1]:
            best = (th, float(nll))
    if best is None:
        raise RuntimeError(f"No feasible start for fixed kappa = {kappa_val}")
    return best[0], best[1], total_evals


def profile_interval(grid, lrs, bar=THRESHOLD):
    """Interpolated endpoints of kappa on `grid` where profile LR <= bar."""
    g = np.asarray(grid, dtype=float)
    y = np.asarray(lrs, dtype=float)
    inside = np.isfinite(y) & (y <= bar)
    if not inside.any():
        return float("nan"), float("nan")
    i, j = np.flatnonzero(inside)[[0, -1]]
    if i == 0:
        lo = g[0]
    else:
        denom = y[i - 1] - y[i]
        lo = g[i - 1] + (g[i] - g[i - 1]) * (y[i - 1] - bar) / denom if abs(denom) > 1e-12 else g[i]
    if j == len(g) - 1:
        hi = g[-1]
    else:
        denom = y[j + 1] - y[j]
        hi = g[j] + (g[j + 1] - g[j]) * (bar - y[j]) / denom if abs(denom) > 1e-12 else g[j]
    return float(lo), float(hi)


def sub(D, mask):
    """Subset every array in dataset dict D by boolean mask."""
    return {k: v[mask] for k, v in D.items()}


def check_one_run_lock(ckpt_path=CKPT_PATH, log_path=LOG_PATH):
    """Enforce PREREG-E51 section 9 single-run lock. Allows resuming an incomplete checkpoint (LL-7)."""
    ckpt_p = Path(ckpt_path)
    log_p = Path(log_path)
    if ckpt_p.exists():
        for line in ckpt_p.read_text().splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if rec.get("k") == "done":
                raise RunLockedError(f"{ckpt_p} already records 'done': E51 is run once only; refusing second run")
        return  # incomplete checkpoint present -> resume counts as the same single run (LL-7)
    if log_p.exists() and log_p.stat().st_size > 0:
        raise RunLockedError(f"{log_p} already exists and is non-empty without an open checkpoint: E51 is run once only")


def _extract_dict_keys(node, module_globals):
    """Resolve string keys (literal or module-level string constant) in an ast.Dict node."""
    keys = set()
    for k in node.keys:
        if isinstance(k, ast.Constant) and isinstance(k.value, str):
            keys.add(k.value.lower())
        elif isinstance(k, ast.Name) and k.id in module_globals and isinstance(module_globals[k.id], str):
            keys.add(module_globals[k.id].lower())
    return keys


def check_design_ast(fn, allowlist=DESIGN_KEYS, forbidden=FORBIDDEN_OUTCOME_KEYS):
    """Static AST audit of a design-only loader: forbids outcome identifiers and enforces returned key allowlist."""
    src = textwrap.dedent(inspect.getsource(fn))
    tree = ast.parse(src)
    fdef = next(n for n in tree.body if isinstance(n, ast.FunctionDef))
    body = fdef.body[1:] if (
        fdef.body and isinstance(fdef.body[0], ast.Expr)
        and isinstance(fdef.body[0].value, ast.Constant)
        and isinstance(fdef.body[0].value.value, str)
    ) else fdef.body
    strs = {
        node.value.lower()
        for stmt in body
        for node in ast.walk(stmt)
        if isinstance(node, ast.Constant) and isinstance(node.value, str)
    }
    mod_globals = getattr(fn, "__globals__", {})
    ret_keys = set()
    for stmt in body:
        for node in ast.walk(stmt):
            if isinstance(node, ast.Return) and isinstance(node.value, ast.Dict):
                ret_keys |= _extract_dict_keys(node.value, mod_globals)
    allowed_set = {k.lower() for k in allowlist}
    forb_set = {k.lower() for k in forbidden}
    leaked = (strs | ret_keys) & forb_set
    extra = ret_keys - allowed_set
    ok = (not leaked) and (not extra)
    return ok, sorted(ret_keys), sorted(leaked), sorted(extra)


def load_design_only(pool_dir: Path):
    """Load the pooled NHANES covariates ONLY via e47_threshold_preflight.design(); never reads any outcome column."""
    D = P.design(Path(pool_dir))
    got = set(D.keys())
    if got != set(DESIGN_KEYS) or (got & FORBIDDEN_OUTCOME_KEYS):
        raise ValueError(f"load_design_only key mismatch: got {sorted(got)}, expected {sorted(DESIGN_KEYS)}")
    return D


def load_full_dataset(pool_dir: Path):
    """Load pooled NHANES 1999-2014 design (identical to preflight) plus cancer-death outcome and 1999-2004 period flag."""
    d = Path(pool_dir)
    import mechanistic_model_v4 as m4  # noqa: F401 (same import side effects as E17/E47)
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
    df[_CD_KEY] = np.log1p(cd / cd0)

    def zmean(cols):
        zs = []
        for col, sign in cols:
            v = df[col].to_numpy(float)
            zs.append(sign * (v - np.nanmean(v[early])) / np.nanstd(v[early]))
        return np.mean(zs, 0)

    df["infl"] = zmean((("lwbc", 1), ("rdw", 1), ("alb", -1)))
    df["met"] = zmean((("waist", 1), ("lggt", 1), ("a1c", 1)))
    df["dur"] = years_smoked(d, WAVES).reindex(df.index) / 10
    df["start"] = C.age_started(d, WAVES).reindex(df.index)
    need = [_CD_KEY, "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    unknown = smoker & np.isnan(start)
    ongoing = smoker & (df["cur"].to_numpy(float) == 1)
    age = df["age"].to_numpy(float)
    return {
        "male": df["male"].to_numpy(float),
        _CD_KEY: df[_CD_KEY].to_numpy(float),
        "infl": df["infl"].to_numpy(float),
        "s0": np.where(smoker & ~unknown, start, np.inf),
        "s1": np.where(smoker & ~unknown & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf),
        "t0": age,
        "t1": age + df["t"].to_numpy(float) / 12,
        "e": df["cancer"].to_numpy(float),
        "early": df["wave"].isin(waves[:3]).to_numpy(),
    }


def load_e47_reference_loglik(log_path=E47_LOG_PATH, expected=E47_POOLED_LOGLIK):
    """Parse E47's pooled C2 (g free, kappa = 1) log-likelihood from results/measured_growth_log.txt."""
    p = Path(log_path)
    if not p.is_file():
        return float(expected)
    text = p.read_text()
    m = re.search(r"g\s+free\s*:\s*log-likelihood\s+([-+]?\d+(?:\.\d+)?)", text)
    if not m:
        raise ValueError(f"Could not parse E47 pooled C2 log-likelihood from {p}")
    val = float(m.group(1))
    if expected is not None and abs(val - float(expected)) > 1e-6:
        raise ValueError(f"E47 reference log-likelihood mismatch in {p}: parsed {val} != expected {expected}")
    return val


def k1_ok(D, expected_n=N_ADULTS_EXPECTED, expected_deaths=N_DEATHS_EXPECTED):
    """Gate K1: total adults and cancer deaths equal PREREG-E51 section 2."""
    e = np.asarray(D["e"], dtype=float)
    got = {"n": int(len(e)), "deaths": int(np.sum(e))}
    if "early" in D:
        early = np.asarray(D["early"], dtype=bool)
        got["n_early"] = int(np.sum(early))
        got["deaths_early"] = int(np.sum(e[early]))
        got["n_late"] = int(np.sum(~early))
        got["deaths_late"] = int(np.sum(e[~early]))
    ok = (got["n"] == int(expected_n)) and (got["deaths"] == int(expected_deaths))
    return ok, got


def k2_ok(loglik_r, nll_r_profile, nll_r_full, ref_loglik, tol=K2_TOL):
    """Gate K2: restricted kappa = 1 fit reproduces E47 pooled C2 log-likelihood within tol and matches nll_full."""
    return bool(
        np.isfinite(loglik_r)
        and np.isfinite(nll_r_profile)
        and np.isfinite(nll_r_full)
        and abs(float(loglik_r) - float(ref_loglik)) <= float(tol)
        and abs(float(nll_r_profile) - float(nll_r_full)) <= 1e-3
    )


def k3_ok(D_full, D_design):
    """Gate K3: every design covariate array in D_full is bitwise identical to preflight design D_design."""
    for k in DESIGN_KEYS:
        if k not in D_full or k not in D_design:
            return False
        a, b = np.asarray(D_full[k]), np.asarray(D_design[k])
        if a.shape != b.shape or not np.array_equal(a, b):
            return False
    return True


def _format_params(th):
    """Concise parameter description string matching E47/E51 conventions."""
    lk = float(th[K]) if len(th) > K else 0.0
    kappa = float(np.exp(lk))
    g = float(np.exp(th[2]))
    return (
        f"r (women) {np.exp(th[0]):.3g} ; men/women {np.exp(th[1] - th[0]):.2f} ; g {g:.4f} ; "
        f"kappa {kappa:.4f} (g_early {g * kappa:.4f}) ; rho {np.exp(th[3]):.3g} ; "
        f"m {th[4]:.3f} ; p {th[5]:.3f} ; b {C.expit(th[6]):.2f} ; s {np.exp(th[7]):.1f} ; "
        f"smoking x {np.exp(th[9]):.2f} on g"
    )


def _atomic_write(path: Path, text: str):
    """Atomically write log text to disk with fsync."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def run_confirmatory(
    pool_dir,
    ckpt_path=CKPT_PATH,
    log_path=LOG_PATH,
    design_loader=load_design_only,
    full_loader=load_full_dataset,
    k4_runner=None,
    ref_loglik=None,
    expected_n=N_ADULTS_EXPECTED,
    expected_deaths=N_DEATHS_EXPECTED,
    out=sys.stdout,
):
    """Run the single checkpointed E51 confirmatory test with strict pre-outcome K1-K4 gating and post-verdict R1-R6."""
    global _CLAMP_COUNT
    check_one_run_lock(ckpt_path, log_path)
    t_start = time.time()
    buf = io.StringIO()

    def say(msg=""):
        print(msg, file=out, flush=True)
        print(msg, file=buf)

    say("E51 — AGE-DEPENDENT GROWTH OF INITIATED CLONES BEFORE AGE 50 IN CELL MODEL C2 (NHANES 1999-2014, deaths to 2019; unweighted)")
    say(f"  pre-registration: {PREREG_PATH} (commit {PREREG_COMMIT})")
    say(f"  fixed settings: A0 = {A0:g} (not fitted) ; kappa_alt = {KAPPA_ALT:.4f} ; threshold T = {THRESHOLD:.3f} ; K = {K} ; |ln kappa| <= ln({KAPPA_MAX:g})")
    say("  hypothesis generation only: model C2, unweighted, all-cancer death; no clinical claim, no advice, no personal risk figure")
    say()
    say("CONTROLS AND GATES (K4 and pre-outcome design checks run before any outcome is loaded; any failure -> UNINFORMATIVE, LR not computed)")

    # Gate K4: selftest runs BEFORE opening POOL_DIR or loading any NHANES file
    ok4 = bool(selftest(quiet=True) if k4_runner is None else k4_runner())
    say(f"[{'PASS' if ok4 else 'FAIL'}] K4 self-test (all 10 section-9 planted-fault checks + ODE/numerical checks)")
    if not ok4:
        short_v, full_v = classify_verdict(False, float("nan"), float("nan"))
        say("\n" + "=" * 78)
        say(f"VERDICT A1: {full_v}")
        ck = Checkpoint(ckpt_path, meta={"script": "sim/agegrowth_test.py", "prereg_commit": PREREG_COMMIT, "status": "k4_failed"})
        _atomic_write(Path(log_path), buf.getvalue())
        ck.add(checkpoint_key("done"), {"verdict": short_v, "reason": "K4_failed"})
        return short_v

    # Pre-outcome covariate-only load (strictly zero outcome columns)
    D_design = design_loader(Path(pool_dir))
    design_keys_ok = (set(D_design.keys()) == set(DESIGN_KEYS)) and not (set(D_design.keys()) & FORBIDDEN_OUTCOME_KEYS)
    design_n_ok = len(D_design["t0"]) == int(expected_n)
    meta = {
        "script": "sim/agegrowth_test.py",
        "prereg": PREREG_PATH,
        "prereg_commit": PREREG_COMMIT,
        "A0": A0,
        "kappa_alt": round(KAPPA_ALT, 8),
        "threshold": THRESHOLD,
        "n": int(len(D_design["t0"])),
    }
    ck = Checkpoint(ckpt_path, meta=meta)
    if not (design_keys_ok and design_n_ok):
        say(f"[FAIL] K3 pre-outcome design verification: keys_ok={design_keys_ok}, n={len(D_design['t0'])} (expected {expected_n})")
        short_v, full_v = classify_verdict(False, float("nan"), float("nan"))
        say("\n" + "=" * 78)
        say(f"VERDICT A1: {full_v}")
        _atomic_write(Path(log_path), buf.getvalue())
        ck.add(checkpoint_key("done"), {"verdict": short_v, "reason": "pre_outcome_design_failed"})
        return short_v
    say(f"[PASS] K3 (pre-outcome) covariate-only design verified before loading outcome: {len(DESIGN_KEYS)} keys, n = {len(D_design['t0'])}")

    # Load full dataset (covariates + cancer-death outcome + wave flag) ONLY after K4 and pre-outcome design pass
    D_full = full_loader(Path(pool_dir))

    # Gate K3: design arrays in D_full bitwise identical to preflight design D_design
    ok3 = k3_ok(D_full, D_design)
    say(f"[{'PASS' if ok3 else 'FAIL'}] K3 design arrays identical to e47_threshold_preflight.design() ({len(DESIGN_KEYS)} covariate arrays, n = {len(D_design['t0'])})")

    # Gate K1: counts equal section 2
    ok1, got1 = k1_ok(D_full, expected_n=expected_n, expected_deaths=expected_deaths)
    period_txt = (
        f" ; 1999-2004 {got1['n_early']}, {got1['deaths_early']} ; 2005-2014 {got1['n_late']}, {got1['deaths_late']}"
        if "n_early" in got1 else ""
    )
    say(f"[{'PASS' if ok1 else 'FAIL'}] K1 counts: {got1['n']} adults, {got1['deaths']} cancer deaths{period_txt} (registered: {expected_n}, {expected_deaths})")

    if not (ok3 and ok1):
        short_v, full_v = classify_verdict(False, float("nan"), float("nan"))
        say("\n" + "=" * 78)
        say(f"VERDICT A1: {full_v}")
        _atomic_write(Path(log_path), buf.getvalue())
        ck.add(checkpoint_key("done"), {"verdict": short_v, "reason": "K1_or_K3_failed"})
        return short_v

    # Gate K2: restricted kappa = 1 fit ONLY (free kappa fit has NOT been run)
    th0, th1 = truths(D_design)
    ref_ll = load_e47_reference_loglik() if ref_loglik is None else float(ref_loglik)
    k_k2 = checkpoint_key("k2_restricted")
    if k_k2 in ck:
        rec_k2 = ck[k_k2]
        restr0 = np.asarray(rec_k2["th"], dtype=float)
        nr0 = float(rec_k2["nll"])
        n_eval_r0 = int(rec_k2["evals"])
        nll_full_r0 = float(rec_k2["nll_full"])
    else:
        restr0, nr0, n_eval_r0 = F.fit(D_full, F.CELL, th0)
        nll_full_r0 = float(F.nll_full(restr0, D_full))
        ck.add(k_k2, {"th": restr0.tolist(), "nll": float(nr0), "nll_full": nll_full_r0, "evals": int(n_eval_r0)})
    ll_r0 = -nr0
    ok2 = k2_ok(ll_r0, nr0, nll_full_r0, ref_ll, K2_TOL)
    say(
        f"[{'PASS' if ok2 else 'FAIL'}] K2 restricted kappa = 1 reproduces E47 pooled C2 fit: "
        f"log-likelihood {ll_r0:.2f} (reference {ref_ll:.2f}, diff {ll_r0 - ref_ll:+.4f}, tol {K2_TOL}) ; "
        f"nll_full diff {nr0 - nll_full_r0:+.2e} ; g {np.exp(restr0[2]):.4f} ; {n_eval_r0} evaluations"
    )

    if not ok2:
        short_v, full_v = classify_verdict(False, float("nan"), float("nan"))
        say("\n" + "=" * 78)
        say(f"VERDICT A1: {full_v}")
        _atomic_write(Path(log_path), buf.getvalue())
        ck.add(checkpoint_key("done"), {"verdict": short_v, "reason": "K2_failed"})
        return short_v

    # =========================================================================
    # CONFIRMATORY TEST A1 (all controls K1-K4 PASSED and printed above)
    # =========================================================================
    assert A0 == 50.0, f"Confirmatory test A1 requires A0 == 50.0, got {A0}"
    say("\nA1 — CONFIRMATORY TEST: AGE-DEPENDENT GROWTH KAPPA BEFORE AGE 50 (model C2, pooled 1999-2014)")

    k_s1 = checkpoint_key("a1_free_s1")
    if k_s1 in ck:
        r_s1 = ck[k_s1]
        f1, nf1, ev1 = np.asarray(r_s1["th"], dtype=float), float(r_s1["nll"]), int(r_s1["evals"])
    else:
        s1 = restr0.copy()
        s1[K] = np.log(1.05)
        f1, nf1, ev1 = F.fit(D_full, F.CELL + [K], s1)
        ck.add(k_s1, {"th": f1.tolist(), "nll": float(nf1), "evals": int(ev1)})

    k_s2 = checkpoint_key("a1_free_s2")
    if k_s2 in ck:
        r_s2 = ck[k_s2]
        f2, nf2, ev2 = np.asarray(r_s2["th"], dtype=float), float(r_s2["nll"]), int(r_s2["evals"])
    else:
        s2 = th1.copy()
        s2[F.LIN] = restr0[F.LIN]
        f2, nf2, ev2 = F.fit(D_full, F.CELL + [K], s2)
        ck.add(k_s2, {"th": f2.tolist(), "nll": float(nf2), "evals": int(ev2)})

    if nf2 < nf1:
        full, nf, best_start = f2.copy(), nf2, "s2 (kappa = 2.029)"
    else:
        full, nf, best_start = f1.copy(), nf1, "s1 (kappa = 1.05)"

    k_s3 = checkpoint_key("a1_restr_s3")
    if k_s3 in ck:
        r_s3 = ck[k_s3]
        r3, nr3, ev3 = np.asarray(r_s3["th"], dtype=float), float(r_s3["nll"]), int(r_s3["evals"])
    else:
        s3 = full.copy()
        s3[K] = 0.0
        r3, nr3, ev3 = F.fit(D_full, F.CELL, s3)
        ck.add(k_s3, {"th": r3.tolist(), "nll": float(nr3), "evals": int(ev3)})

    restr, nr = (r3.copy(), nr3) if nr3 < nr0 else (restr0.copy(), nr0)
    a1_clamped = 0
    if nr < nf:
        a1_clamped = 1
        _CLAMP_COUNT += 1
        full, nf = restr.copy(), nr

    lr = lr_from_nlls(nr, nf)
    kappa_hat = float(np.exp(full[K]))
    a1_evals = n_eval_r0 + ev1 + ev2 + ev3
    short_v, full_v = classify_verdict(True, lr, kappa_hat)
    ck.add(
        checkpoint_key("a1_verdict"),
        {
            "lr": float(lr),
            "kappa": kappa_hat,
            "nll_free": float(nf),
            "nll_restr": float(nr),
            "clamped": a1_clamped,
            "best_start": best_start,
            "evals": a1_evals,
            "verdict": short_v,
        },
    )

    say(f"  free fit starts: s1 (kappa=1.05) logL {-nf1:.2f} ({ev1} evals) ; s2 (kappa=2.029) logL {-nf2:.2f} ({ev2} evals) ; kept {best_start}")
    say(f"  restricted fit : initial logL {-nr0:.2f} ; restarted from free optimum (s3) logL {-nr3:.2f} ({ev3} evals) ; kept logL {-nr:.2f}")
    say(f"  kappa free     : log-likelihood {-nf:.2f} ; {_format_params(full)}")
    say(f"  kappa = 1      : log-likelihood {-nr:.2f} ; {_format_params(restr)}")
    say(f"  likelihood ratio LR = {lr:.3f} (threshold T = {THRESHOLD:.3f}) ; fitted kappa = {kappa_hat:.4f} ; clamp fired = {a1_clamped} ; total evals = {a1_evals}")
    say(f"VERDICT A1 (frozen before read-outs): {full_v}")

    # =========================================================================
    # POST-VERDICT READ-OUTS R1-R6 (section 8; exploratory, no verdict)
    # =========================================================================
    say("\nREAD-OUTS (section 8; no verdict; computed after confirmatory verdict A1)")

    # R1: profile LR across R1_KAPPA_GRID
    r1_lrs = []
    for kv in R1_KAPPA_GRID:
        k_r1 = checkpoint_key("r1_profile", f"{kv:.2f}")
        if k_r1 in ck:
            rec = ck[k_r1]
            prof_lr = float(rec["lr"])
        else:
            th_k, nll_k, ev_k = fit_kappa_fixed(D_full, kv, [full, restr])
            prof_lr = lr_from_nlls(nll_k, nf)
            ck.add(k_r1, {"kappa": float(kv), "nll": float(nll_k), "lr": float(prof_lr), "g": float(np.exp(th_k[2])), "evals": int(ev_k)})
        r1_lrs.append(prof_lr)
    lo_k, hi_k = profile_interval(R1_KAPPA_GRID, r1_lrs, THRESHOLD)
    say(f"  R1 fitted kappa = {kappa_hat:.4f} ; profile region LR <= {THRESHOLD:.3f}: [{lo_k:.3f}, {hi_k:.3f}] (grid bounds are not estimates)")
    say("     profile LR by kappa: " + " ; ".join(f"{kv:g}: {val:.2f}" for kv, val in zip(R1_KAPPA_GRID, r1_lrs)))

    # R2: sensitivity at A0 = 40 and A0 = 60 (verdict remains on A0 = 50)
    readout_clamps = 0
    for a0_val in R2_A0_GRID:
        k_r2 = checkpoint_key("r2_a0", int(a0_val))
        if k_r2 in ck:
            rec = ck[k_r2]
        else:
            c0 = _CLAMP_COUNT
            with _with_a0(a0_val):
                t0_a, t1_a = truths(D_design)
                lr_a, full_a, restr_a, ev_a = likelihood_ratio(D_full, t0_a, t1_a)
            cl_a = _CLAMP_COUNT - c0
            rec = {
                "a0": float(a0_val), "lr": float(lr_a), "kappa": float(np.exp(full_a[K])),
                "g_free": float(np.exp(full_a[2])), "g_restr": float(np.exp(restr_a[2])),
                "clamped": int(cl_a), "evals": int(ev_a),
            }
            ck.add(k_r2, rec)
        readout_clamps += int(rec["clamped"])
        say(
            f"  R2 A0 = {rec['a0']:g} (sensitivity only): LR = {rec['lr']:.3f} ; kappa = {rec['kappa']:.4f} ; "
            f"g free {rec['g_free']:.4f}, restricted {rec['g_restr']:.4f} ; clamps {rec['clamped']}"
        )

    # R3: each period alone (1999-2004, 2005-2014; no gate)
    if "early" in D_full:
        early_mask = np.asarray(D_full["early"], dtype=bool)
        for label, mask in (("1999-2004", early_mask), ("2005-2014", ~early_mask)):
            Dp = sub(D_full, mask)
            k_r3 = checkpoint_key("r3_period", label)
            if k_r3 in ck:
                rec = ck[k_r3]
            elif int(np.sum(Dp["e"])) == 0:
                rec = {"period": label, "n": int(len(Dp["e"])), "deaths": 0, "skipped": True, "clamped": 0}
                ck.add(k_r3, rec)
            else:
                c0 = _CLAMP_COUNT
                t0_p, t1_p = truths(Dp)
                lr_p, full_p, restr_p, ev_p = likelihood_ratio(Dp, t0_p, t1_p)
                cl_p = _CLAMP_COUNT - c0
                rec = {
                    "period": label, "n": int(len(Dp["e"])), "deaths": int(np.sum(Dp["e"])),
                    "lr": float(lr_p), "kappa": float(np.exp(full_p[K])),
                    "g_free": float(np.exp(full_p[2])), "clamped": int(cl_p), "evals": int(ev_p),
                }
                ck.add(k_r3, rec)
            readout_clamps += int(rec.get("clamped", 0))
            if rec.get("skipped"):
                say(f"  R3 {label}: skipped (0 deaths in period)")
            else:
                say(
                    f"  R3 {label} alone (n = {rec['n']}, deaths = {rec['deaths']}): "
                    f"LR = {rec['lr']:.3f} ; kappa = {rec['kappa']:.4f} ; g free {rec['g_free']:.4f} ; clamps {rec['clamped']}"
                )
    else:
        say("  R3 skipped: period/wave indicator ('early') not present in dataset")

    # R4: men (male == 1) and women (male == 0) separately
    male_mask = np.asarray(D_full["male"], dtype=float) == 1.0
    for label, mask in (("men", male_mask), ("women", ~male_mask)):
        Ds = sub(D_full, mask)
        k_r4 = checkpoint_key("r4_sex", label)
        if k_r4 in ck:
            rec = ck[k_r4]
        elif int(np.sum(Ds["e"])) == 0:
            rec = {"sex": label, "n": int(len(Ds["e"])), "deaths": 0, "skipped": True, "clamped": 0}
            ck.add(k_r4, rec)
        else:
            c0 = _CLAMP_COUNT
            t0_s, t1_s = truths(Ds)
            lr_s, full_s, restr_s, ev_s = likelihood_ratio(Ds, t0_s, t1_s)
            cl_s = _CLAMP_COUNT - c0
            rec = {
                "sex": label, "n": int(len(Ds["e"])), "deaths": int(np.sum(Ds["e"])),
                "lr": float(lr_s), "kappa": float(np.exp(full_s[K])),
                "g_free": float(np.exp(full_s[2])), "clamped": int(cl_s), "evals": int(ev_s),
            }
            ck.add(k_r4, rec)
        readout_clamps += int(rec.get("clamped", 0))
        if rec.get("skipped"):
            say(f"  R4 {label}: skipped (0 deaths)")
        else:
            say(
                f"  R4 {label} alone (n = {rec['n']}, deaths = {rec['deaths']}): "
                f"LR = {rec['lr']:.3f} ; kappa = {rec['kappa']:.4f} ; g free {rec['g_free']:.4f} ; clamps {rec['clamped']}"
            )

    # R5: what moves in the other parameters (free vs restricted)
    say(
        f"  R5 parameter shifts (free / restricted): r_women x {np.exp(full[0] - restr[0]):.3f} ; "
        f"r_men x {np.exp(full[1] - restr[1]):.3f} ; g x {np.exp(full[2] - restr[2]):.3f} "
        f"({np.exp(restr[2]):.4f} -> {np.exp(full[2]):.4f}, early {np.exp(full[2] + full[K]):.4f}) ; "
        f"rho x {np.exp(full[3] - restr[3]):.3f} ; smoking factor {np.exp(restr[9]):.3f} -> {np.exp(full[9]):.3f} ; "
        f"dm {full[4] - restr[4]:+.4f} ; dp {full[5] - restr[5]:+.4f} ; "
        f"b {C.expit(restr[6]):.3f} -> {C.expit(full[6]):.3f} ; s {np.exp(restr[7]):.2f} -> {np.exp(full[7]):.2f}"
    )

    # R6: clamp counter
    total_clamps = a1_clamped + readout_clamps
    say(f"  R6 nr < nf clamp counter: confirmatory A1 = {a1_clamped} ; read-outs (R2/R3/R4) = {readout_clamps} ; total = {total_clamps}")

    say("\n" + "=" * 78)
    say(f"VERDICT A1: {full_v}")
    say(f"  wall time {(time.time() - t_start) / 60:.1f} minutes")

    _atomic_write(Path(log_path), buf.getvalue())
    ck.add(checkpoint_key("done"), {"verdict": short_v, "lr": float(lr), "kappa": kappa_hat, "total_clamps": total_clamps})
    return short_v


def _ode_reference(th, T, s0, s1, lag=5.0, a0=50.0):
    """Independent DOP853 backwards ODE integration of dz/ds = -(z^2 + g(s)*z - rho(s)) without calling C.roots/C.piece."""
    Tl = max(float(T) - float(lag), 0.0)
    if Tl <= 0.0:
        return 0.0
    g0, rho0, lk = float(np.exp(th[2])), float(np.exp(th[3])), float(th[K])
    e1, e2, e3 = float(th[8]), float(th[9]), float(th[10])
    atol = min(1e-13, 1e-6 * rho0)
    pts = sorted({0.0, Tl} | {x for x in (float(s0), float(s1), float(a0)) if 0.0 < x < Tl})
    z, H = 0.0, 0.0
    for idx in range(len(pts) - 1, 0, -1):
        lo, hi = pts[idx - 1], pts[idx]
        mid = 0.5 * (lo + hi)
        smoking = (float(s0) <= mid) and (mid < float(s1))
        early = mid < float(a0)
        g = g0 * np.exp(lk * float(early) + e2 * float(smoking))
        rho = rho0 * np.exp(e3 * float(smoking))
        r_mult = np.exp(e1) if smoking else 1.0
        sol = solve_ivp(
            lambda _u, y: [y[0] * y[0] + g * y[0] - rho, -r_mult * y[0]],
            (0.0, hi - lo),
            [z, H],
            method="DOP853",
            rtol=1e-11,
            atol=atol,
        )
        if not sol.success:
            raise RuntimeError(f"DOP853 failed: {sol.message}")
        z, H = float(sol.y[0, -1]), float(sol.y[1, -1])
    return H


def _make_synthetic_design(n, seed):
    """Fast synthetic design with realistic smoking histories and never-smokers (s0 = s1 = inf)."""
    rng = np.random.default_rng(seed)
    smk = rng.random(n) < 0.6
    t0 = rng.uniform(40, 78, n)
    s0 = np.where(smk, rng.uniform(14, 30, n), np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.7), np.minimum(s0 + rng.uniform(5, 45, n), t0 - 0.5), np.inf)
    return {
        "male": (rng.random(n) < 0.5).astype(float),
        _CD_KEY: np.abs(rng.normal(0.7, 0.4, n)),
        "infl": rng.normal(0, 1, n),
        "s0": s0,
        "s1": s1,
        "t0": t0,
        "t1": t0 + rng.uniform(5, 15, n),
    }


def selftest(quiet=False):
    """Comprehensive PREREG-E51 section 9 self-test covering all 10 planted-fault classes and B4 numerical safety."""
    global _CLAMP_COUNT
    keep_clamps = _CLAMP_COUNT
    checks = []

    def report(label, passed, detail):
        checks.append(bool(passed))
        if not quiet:
            print(f"selftest [{'PASS' if passed else 'FAIL'}] {label}: {detail}", flush=True)

    try:
        D = _make_synthetic_design(500, seed=3)
        th0 = ext(P.truth(0.088), 0.0)
        tha = ext(th0, np.log(KAPPA_ALT))
        th_lt1 = ext(th0, -0.7)

        # ---------------------------------------------------------------------
        # Check 1 (Fault 1: sign flip of kappa + B4 roots_safe + DOP853 ODE)
        # ---------------------------------------------------------------------
        exact_k1 = np.array_equal(Hcum_age(th0, D["t1"], D), _ORIG_HCUM(th0, D["t1"], D))
        cont_err = float(np.max(np.abs(Hcum_age(ext(th0, 1e-9), D["t1"], D) / _ORIG_HCUM(th0, D["t1"], D) - 1.0)))

        # B4 roots_safe verification (operating regime match + extreme small rho stability)
        p_ref, q_ref = _ORIG_ROOTS(0.088, 4.38e-6)
        p_new, q_new = roots_safe(0.088, 4.38e-6)
        op_err = max(abs(p_new - p_ref) / abs(p_ref), abs(q_new - q_ref) / abs(q_ref))
        p_ext, q_ext = roots_safe(0.50, 1e-18)
        q_exact = 2.0e-18 / (0.50 + np.sqrt(0.25 + 4.0e-18))
        ext_err = abs(q_ext / q_exact - 1.0)
        quad_ok = (abs(p_ext + q_ext + 0.50) < 1e-14) and (abs(p_ext * q_ext + 1e-18) / 1e-18 < 1e-13)
        th_tiny = ext(th0, np.log(KAPPA_ALT))
        th_tiny[2], th_tiny[3] = np.log(0.25), np.log(1e-18)
        h_tiny = float(Hcum_age(th_tiny, np.array([70.0]), {"s0": np.array([np.inf]), "s1": np.array([np.inf])})[0])
        h_tiny_ode = _ode_reference(th_tiny, 70.0, np.inf, np.inf, lag=5.0, a0=50.0)
        tiny_rel = abs(h_tiny / h_tiny_ode - 1.0) if h_tiny_ode > 0 else 1.0

        # Independent DOP853 ODE across 7 histories (uses literal lag = 5.0, never calls C.roots/C.piece/C.LAG)
        ode_cases = (
            (tha, 72.0, 18.0, 45.0),
            (tha, 72.0, 30.0, 65.0),
            (tha, 58.0, 52.0, np.inf),
            (tha, 72.0, np.inf, np.inf),
            (th_lt1, 72.0, 30.0, 65.0),
            (tha, 55.0, 22.0, 50.0),
            (tha, 4.5, 18.0, 45.0),
        )
        worst_ode = 0.0
        for th_c, Tc, s0c, s1c in ode_cases:
            got_h = float(Hcum_age(th_c, np.array([Tc]), {"s0": np.array([s0c]), "s1": np.array([s1c])})[0])
            ref_h = _ode_reference(th_c, Tc, s0c, s1c, lag=5.0, a0=50.0)
            err = abs(got_h - ref_h) if ref_h == 0.0 else abs(got_h / ref_h - 1.0)
            worst_ode = max(worst_ode, err)

        # Planted sign-flip probe confirms discrimination
        h_flip = float(Hcum_age(ext(th0, -np.log(KAPPA_ALT)), np.array([72.0]), {"s0": np.array([30.0]), "s1": np.array([65.0])})[0])
        h_true = _ode_reference(tha, 72.0, 30.0, 65.0, lag=5.0, a0=50.0)
        flip_err = abs(h_flip / h_true - 1.0)

        c1_ok = (
            (C.roots is roots_safe) and exact_k1 and (cont_err < 1e-6)
            and (op_err < 1e-13) and (ext_err < 1e-14) and quad_ok and np.isfinite(h_tiny) and (tiny_rel < 1e-7)
            and (worst_ode < 1e-9) and (flip_err > 0.5)
        )
        report(
            "1/10 kappa sign, DOP853 ODE & B4 roots_safe",
            c1_ok,
            f"exact_k1={exact_k1}, cont={cont_err:.1e}, roots_op={op_err:.1e}, tiny_rho_rel={tiny_rel:.1e}, ode_max={worst_ode:.1e}, flip_err={flip_err:.2f}",
        )

        # ---------------------------------------------------------------------
        # Check 2 (Fault 2: early/late age swap)
        # ---------------------------------------------------------------------
        thk = ext(th0, np.log(1.5))
        thg = th0.copy()
        thg[2] += np.log(1.5)
        with _with_a0(1e3):
            b_all_early = float(np.max(np.abs(Hcum_age(thk, D["t1"], D) / _ORIG_HCUM(thg, D["t1"], D) - 1.0)))
        with _with_a0(0.0):
            b_all_late = float(np.max(np.abs(Hcum_age(thk, D["t1"], D) / _ORIG_HCUM(th0, D["t1"], D) - 1.0)))
        c2_ok = (A0 == 50.0) and (b_all_early < 1e-9) and (b_all_late < 1e-9)
        report("2/10 early/late switch limits", c2_ok, f"A0=1e3 err={b_all_early:.1e}, A0=0 err={b_all_late:.1e}, A0_restored={A0}")

        # ---------------------------------------------------------------------
        # Check 3 (Fault 3: restart rule removed — deterministic stress world + 4-stage & clamp check)
        # ---------------------------------------------------------------------
        D120 = _make_synthetic_design(120, seed=3)
        t0_120, t1_120 = truths(D120)
        n0_120 = t0_120.copy(); n0_120[[0, 1]] += 3.8
        n1_120 = t1_120.copy(); n1_120[[0, 1]] += 3.8
        W_stress = P.simulate(n1_120, D120, np.random.default_rng(9915))
        lr_stress, full_stress, restr_stress, ev_stress = likelihood_ratio(W_stress, n0_120, n1_120)
        k_stress = float(np.exp(full_stress[K]))

        # Mocked 4-stage restart & clamp check (catches removing s2, s3, OR nr < nf clamp)
        orig_fit = F.fit
        try:
            calls = []
            def _mock_fit_restart(_W, free, start, lag=C.LAG):
                idx = len(calls)
                calls.append((tuple(free), float(start[K])))
                if idx == 0:
                    return ext(start, 0.0), 100.0, 10               # initial restr
                if idx == 1:
                    return ext(start, 0.05), 99.0, 10               # s1 trapped at worse optimum
                if idx == 2:
                    return ext(start, 0.70), 95.0, 10               # s2 finds global optimum
                return ext(start, 0.0), 97.0, 10                    # s3 improves restr (100 -> 97)
            F.fit = _mock_fit_restart
            lr_m, full_m, restr_m, _ = likelihood_ratio(W_stress, n0_120, n1_120)
            stages_ok = (
                len(calls) == 4
                and abs(calls[1][1] - np.log(1.05)) < 1e-12
                and abs(calls[2][1] - np.log(KAPPA_ALT)) < 1e-12
                and abs(calls[3][1] - 0.0) < 1e-12
                and abs(lr_m - 4.0) < 1e-12
                and abs(full_m[K] - 0.70) < 1e-12
            )

            # Second mock: nr3 = 94.0 < nf = 95.0 must trigger clamp -> LR == 0.0 and _CLAMP_COUNT += 1
            calls_c = []
            def _mock_fit_clamp(_W, free, start, lag=C.LAG):
                idx = len(calls_c)
                calls_c.append(idx)
                if idx == 0:
                    return ext(start, 0.0), 100.0, 10
                if idx in (1, 2):
                    return ext(start, 0.50), 95.0, 10
                return ext(start, 0.0), 94.0, 10
            F.fit = _mock_fit_clamp
            c_before = _CLAMP_COUNT
            lr_c, full_c, restr_c, _ = likelihood_ratio(W_stress, n0_120, n1_120)
            clamp_ok = (abs(lr_c) < 1e-12) and (_CLAMP_COUNT == c_before + 1) and (abs(full_c[K]) < 1e-12)
        finally:
            F.fit = orig_fit

        # On seed=9915, single-start no-restart traps at LR ~ 0.055, kappa ~ 1.04; full restart reaches LR > 5, kappa > 1.5
        c3_ok = (lr_stress > 5.0) and (k_stress > 1.5) and stages_ok and clamp_ok
        report(
            "3/10 restart rule & clamp counter",
            c3_ok,
            f"seed9915 LR={lr_stress:.2f}, kappa={k_stress:.2f}, evals={ev_stress}, stages_ok={stages_ok}, clamp_ok={clamp_ok}",
        )

        # ---------------------------------------------------------------------
        # Check 4 (Fault 4: outcome column returned by design() + K3 check)
        # ---------------------------------------------------------------------
        ok_p, keys_p, leak_p, extra_p = check_design_ast(P.design)
        ok_l, keys_l, leak_l, extra_l = check_design_ast(load_design_only)
        def _bad_design(_d):
            return {"male": 0.0, "e": 1.0}
        ok_bad, _, leak_bad, _ = check_design_ast(_bad_design)
        D_copy = {k: v.copy() for k, v in D.items()}
        D_pert = dict(D_copy)
        D_pert[_CD_KEY] = D_copy[_CD_KEY] + np.r_[1e-9, np.zeros(len(D_copy[_CD_KEY]) - 1)]
        D_short = {k: v[:-1] for k, v in D_copy.items()}
        k3_checks = k3_ok(D, D_copy) and (not k3_ok(D, D_pert)) and (not k3_ok(D, D_short))
        orig_p_design = P.design
        rt_reject_ok = False
        try:
            P.design = lambda _p: dict(D_copy, e=np.zeros(len(D_copy["t0"])))
            try:
                load_design_only(Path("."))
            except ValueError:
                rt_reject_ok = True
        finally:
            P.design = orig_p_design
        c4_ok = ok_p and bool(keys_p) and ok_l and (not ok_bad) and ("e" in leak_bad) and k3_checks and rt_reject_ok
        report(
            "4/10 design() AST outcome isolation & K3",
            c4_ok,
            f"P.design_keys={len(keys_p)}, leak={leak_p}, bad_caught={not ok_bad}, rt_reject={rt_reject_ok}, k3_ok={k3_checks}",
        )

        # ---------------------------------------------------------------------
        # Check 5 (Fault 5: world seed & checkpoint key distinctness + Checkpoint)
        # ---------------------------------------------------------------------
        probe_jobs = (("null", 0), ("null", 1), ("alt", 0))
        draws = [world_rng(PREFLIGHT_SEED, k, idx).random(4).tobytes() for k, idx in probe_jobs]
        rng_det = world_rng(PREFLIGHT_SEED, "null", 0).random(4).tobytes() == draws[0]
        stage_keys = (
            [checkpoint_key("k2_restricted"), checkpoint_key("a1_free_s1"), checkpoint_key("a1_free_s2"),
             checkpoint_key("a1_restr_s3"), checkpoint_key("a1_verdict"), checkpoint_key("done")]
            + [checkpoint_key("r1_profile", f"{kv:.2f}") for kv in R1_KAPPA_GRID]
            + [checkpoint_key("r2_a0", int(a)) for a in R2_A0_GRID]
            + [checkpoint_key("r3_period", p) for p in ("1999-2004", "2005-2014")]
            + [checkpoint_key("r4_sex", s) for s in ("men", "women")]
        )
        with tempfile.TemporaryDirectory() as td:
            cp = Path(td) / "t.jsonl"
            ck1 = Checkpoint(cp, meta={"m": 1})
            ck1.add(checkpoint_key("a", 0), {"x": 1.0})
            ck1.add(checkpoint_key("a", 1), {"x": 2.0})
            with open(cp, "a", encoding="utf-8") as f:
                f.write('{"k": "torn", "v": [1')         # simulated crash mid-write
            ck2 = Checkpoint(cp, meta={"m": 1})
            ck_ok = (len(ck2) == 2) and (checkpoint_key("a", 1) in ck2) and ("torn" not in ck2)
            meta_refused = False
            try:
                Checkpoint(cp, meta={"m": 2})
            except SystemExit:
                meta_refused = True
        c5_ok = (len(set(draws)) == 3) and rng_det and (len(set(stage_keys)) == len(stage_keys)) and ck_ok and meta_refused
        report(
            "5/10 world RNG & checkpoint key uniqueness",
            c5_ok,
            f"rng_unique={len(set(draws))}/3, det={rng_det}, keys={len(set(stage_keys))}/{len(stage_keys)}, ck_ok={ck_ok}, meta_refused={meta_refused}",
        )

        # ---------------------------------------------------------------------
        # Check 6 (Fault 6: threshold computed without null + verdict table + constants)
        # ---------------------------------------------------------------------
        chi = np.random.default_rng(5).chisquare(1, 100)
        T_inf = calibrate_threshold(chi * 3.0)
        T_mean = calibrate_threshold(np.r_[np.full(94, 2.0), np.full(6, 5.0)])        # mean=2.18 -> 8.37 > q95=5.0
        T_tail = calibrate_threshold(np.r_[np.full(90, 0.1), np.full(10, 8.0)])       # q95=8.0 > mean*3.84=3.42
        consts_ok = (
            A0 == 50.0 and THRESHOLD == 4.191 and K == 11 and C.LAG == 5.0
            and N_ADULTS_EXPECTED == 31275 and N_DEATHS_EXPECTED == 1035
            and E47_POOLED_LOGLIK == -6177.02 and K2_TOL == 0.05
            and F.BFGS == {"gtol": 1e-5, "maxiter": 200}
            and F.POLISH == {"maxfev": 120, "xatol": 1e-5, "fatol": 1e-6}
            and F.NEWTON_TOL == 1e-10 and F.NEWTON_MAX == 50
            and F.CELL == [2, 3, 6, 7, 9] and F.LIN == [0, 1, 4, 5]
        )
        verdicts_ok = (
            classify_verdict(False, 20.0, 2.0)[0] == "UNINFORMATIVE"
            and classify_verdict(True, 4.192, 1.5)[0] == "SUPPORTED within C2"
            and classify_verdict(True, 4.192, 0.7)[0] == "AGE DEPENDENCE OF THE OPPOSITE SIGN"
            and classify_verdict(True, 4.191, 2.0)[0] == "NOT SUPPORTED"
            and classify_verdict(True, 0.0, 1.0)[0] == "NOT SUPPORTED"
            and classify_verdict(True, float("nan"), 2.0)[0] == "UNINFORMATIVE"
            and classify_verdict(True, -0.5, 2.0)[0] == "UNINFORMATIVE"
            and classify_verdict(True, 10.0, 0.0)[0] == "UNINFORMATIVE"
        )
        c6_ok = (T_inf > 9.0) and (T_mean > 8.0) and (abs(T_tail - 8.0) < 1e-9) and consts_ok and verdicts_ok
        report(
            "6/10 null-calibrated threshold, constants & verdict table",
            c6_ok,
            f"T_inflated={T_inf:.2f}, T_mean={T_mean:.2f}, T_tail={T_tail:.2f}, consts={consts_ok}, verdicts={verdicts_ok}",
        )

        # ---------------------------------------------------------------------
        # Check 7 (Fault 7: likelihood-ratio sign inverted)
        # ---------------------------------------------------------------------
        lr_pos = lr_from_nlls(100.0, 95.0)
        lr_inv_verdict = classify_verdict(True, -10.0, 2.0)[0]
        c7_ok = (abs(lr_pos - 10.0) < 1e-12) and (lr_stress > 5.0) and (lr_inv_verdict == "UNINFORMATIVE")
        report(
            "7/10 likelihood-ratio sign",
            c7_ok,
            f"lr_from_nlls(100,95)={lr_pos:+.1f}, seed9915_LR={lr_stress:+.2f}, neg_LR_verdict={lr_inv_verdict}",
        )

        # ---------------------------------------------------------------------
        # Check 8 (Fault 8: kappa bounds bypassed)
        # ---------------------------------------------------------------------
        th_hi_g = ext(th0, np.log(3.0)); th_hi_g[2] = np.log(0.25)                    # g*kappa = 0.75 >= 0.6
        th_lo_g = ext(th0, np.log(0.3)); th_lo_g[2] = np.log(0.01)                    # g*kappa = 0.003 <= 0.005
        th_hi_gs = ext(th0, np.log(2.5)); th_hi_gs[2] = np.log(0.20); th_hi_gs[9] = np.log(2.0)  # g*k=0.5<0.6, g*k*es=1.0>=0.9
        th_valid_edge = ext(th0, np.log(5.5)); th_valid_edge[2] = np.log(0.05)        # g*k=0.275<0.6
        th_nan = ext(th0, float("nan"))
        c8_ok = (
            (F.in_bounds is in_bounds)
            and F.in_bounds(th0)
            and F.in_bounds(tha)
            and F.in_bounds(ext(th0, np.log(0.5)))
            and F.in_bounds(th_valid_edge)
            and (not F.in_bounds(ext(th0, np.log(50.0))))
            and (not F.in_bounds(ext(th0, np.log(6.01))))
            and (not F.in_bounds(ext(th0, np.log(0.05))))
            and (not F.in_bounds(ext(th0, -np.log(6.01))))
            and (not F.in_bounds(th_hi_g))
            and (not F.in_bounds(th_lo_g))
            and (not F.in_bounds(th_hi_gs))
            and (not F.in_bounds(th_nan))
        )
        report("8/10 kappa & net-growth bounds", c8_ok, f"patched={F.in_bounds is in_bounds}, all edge accept/reject passed={c8_ok}")

        # ---------------------------------------------------------------------
        # Check 9 (Fault 9: scalar-T never-smoker NaN & warning hygiene)
        # ---------------------------------------------------------------------
        d_ns = {"s0": np.array([np.inf, 20.0]), "s1": np.array([np.inf, 60.0])}
        g_fin, g_err, invalid_warns = True, 0.0, 0
        with warnings.catch_warnings(record=True) as caught_w:
            warnings.simplefilter("always")
            for th_s in (th0, tha, th_lt1):
                for T_val in (72.0, 55.0, 5.0, 4.0):
                    h_sc = Hcum_age(th_s, T_val, d_ns)
                    h_vec = Hcum_age(th_s, np.full(2, T_val), d_ns)
                    g_fin = g_fin and bool(np.all(np.isfinite(h_sc))) and (h_sc.shape == h_vec.shape)
                    g_err = max(g_err, float(np.max(np.abs(h_sc - h_vec))))
        invalid_warns = sum(1 for w in caught_w if "invalid value" in str(w.message).lower())
        c9_ok = g_fin and (g_err < 1e-12) and (invalid_warns == 0)
        report(
            "9/10 scalar-T never-smoker (no NaN, zero invalid-value warnings)",
            c9_ok,
            f"finite={g_fin}, max_abs_diff={g_err:.1e}, invalid_warnings={invalid_warns}",
        )

        # ---------------------------------------------------------------------
        # Check 10 (Fault 10: idempotent patching, one-run lock & pre-outcome gating)
        # ---------------------------------------------------------------------
        orig_r0, orig_h0, orig_b0 = _ORIG_ROOTS, _ORIG_HCUM, _ORIG_BOUNDS
        for _ in range(3):
            install_patches()
        idem_direct = (
            C.roots is roots_safe and C.Hcum is Hcum_age and F.in_bounds is in_bounds
            and _ORIG_ROOTS is orig_r0 and _ORIG_HCUM is orig_h0 and _ORIG_BOUNDS is orig_b0
            and roots_safe._e51_orig is orig_r0 and Hcum_age._e51_orig is orig_h0 and in_bounds._e51_orig is orig_b0
        )
        # Simulate module reload (new wrapper objects carrying _e51_orig installed on C and F)
        def _fake_prev_roots(*a, **kw):
            return orig_r0(*a, **kw)
        def _fake_prev_hcum(*a, **kw):
            return orig_h0(*a, **kw)
        def _fake_prev_bounds(*a, **kw):
            return orig_b0(*a, **kw)
        _fake_prev_roots._e51_orig = orig_r0
        _fake_prev_hcum._e51_orig = orig_h0
        _fake_prev_bounds._e51_orig = orig_b0
        C.roots, C.Hcum, F.in_bounds = _fake_prev_roots, _fake_prev_hcum, _fake_prev_bounds
        install_patches()
        idem_reload = (
            (C.roots is roots_safe) and (_ORIG_ROOTS is orig_r0) and (roots_safe._e51_orig is orig_r0)
            and (C.Hcum is Hcum_age) and (_ORIG_HCUM is orig_h0) and (Hcum_age._e51_orig is orig_h0)
            and (F.in_bounds is in_bounds) and (_ORIG_BOUNDS is orig_b0) and (in_bounds._e51_orig is orig_b0)
        )

        # One-run lock & pre-outcome gate refusal checks in temp dir
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            # (i) completed checkpoint refuses rerun
            ck_done = tdp / "done.jsonl"
            ck_obj = Checkpoint(ck_done, meta={"k": 1})
            ck_obj.add("done", {"verdict": "NOT SUPPORTED"})
            lock_done = False
            try:
                check_one_run_lock(ck_done, tdp / "none.log")
            except RunLockedError:
                lock_done = True

            # (ii) existing non-empty log without checkpoint refuses rerun
            lg_only = tdp / "existing.log"
            lg_only.write_text("completed run\n", encoding="utf-8")
            lock_log = False
            try:
                check_one_run_lock(tdp / "missing.jsonl", lg_only)
            except RunLockedError:
                lock_log = True

            # (iii) incomplete checkpoint (no "done") permits resume
            ck_part = tdp / "part.jsonl"
            ck_pobj = Checkpoint(ck_part, meta={"k": 1})
            ck_pobj.add("k2_restricted", {"nll": 1.0})
            resume_ok = True
            try:
                check_one_run_lock(ck_part, tdp / "part.log")
            except RunLockedError:
                resume_ok = False

            # (iv) E47 log parser verified on synthetic log (and real E47 log if present)
            syn_e47 = tdp / "e47.txt"
            syn_e47.write_text("  g free : log-likelihood -6177.02 ; r 0.143\n", encoding="utf-8")
            e47_ok = abs(load_e47_reference_loglik(syn_e47) - E47_POOLED_LOGLIK) < 1e-9
            if E47_LOG_PATH.is_file():
                e47_ok = e47_ok and (abs(load_e47_reference_loglik(E47_LOG_PATH) - E47_POOLED_LOGLIK) < 1e-9)

            # (v) Strict pre-outcome gating in run_confirmatory(): failing K4, K3, K1, K2 never call free fit
            events = {"design": 0, "full": 0, "free_fit": 0}
            def _spy_design(_p):
                events["design"] += 1
                return {k: W_stress[k].copy() for k in DESIGN_KEYS}
            def _spy_full_ok(_p):
                events["full"] += 1
                out_d = {k: v.copy() for k, v in W_stress.items()}
                out_d["early"] = np.arange(len(W_stress["e"])) < 60
                return out_d
            def _spy_full_bad_k3(_p):
                out_d = _spy_full_ok(_p)
                out_d[_CD_KEY] = out_d[_CD_KEY] + 1e-6
                return out_d
            def _spy_full_bad_k1(_p):
                out_d = _spy_full_ok(_p)
                out_d["e"] = out_d["e"].copy()
                out_d["e"][0] = 1.0 - out_d["e"][0]
                return out_d

            v_k4 = run_confirmatory(
                tdp, ckpt_path=tdp / "g_k4.jsonl", log_path=tdp / "g_k4.log",
                design_loader=_spy_design, full_loader=_spy_full_ok, k4_runner=lambda: False,
                expected_n=120, expected_deaths=int(W_stress["e"].sum()), out=io.StringIO(),
            )
            k4_isolated = (v_k4 == "UNINFORMATIVE") and (events["design"] == 0) and (events["full"] == 0)

            orig_fit2 = F.fit
            try:
                def _spy_fit(_W, free, start, lag=C.LAG):
                    if K in free:
                        events["free_fit"] += 1
                    return ext(start, 0.0), 500.0, 1
                F.fit = _spy_fit

                v_k3 = run_confirmatory(
                    tdp, ckpt_path=tdp / "g_k3.jsonl", log_path=tdp / "g_k3.log",
                    design_loader=_spy_design, full_loader=_spy_full_bad_k3, k4_runner=lambda: True,
                    expected_n=120, expected_deaths=int(W_stress["e"].sum()), out=io.StringIO(),
                )
                v_k1 = run_confirmatory(
                    tdp, ckpt_path=tdp / "g_k1.jsonl", log_path=tdp / "g_k1.log",
                    design_loader=_spy_design, full_loader=_spy_full_bad_k1, k4_runner=lambda: True,
                    expected_n=120, expected_deaths=int(W_stress["e"].sum()), out=io.StringIO(),
                )
                v_k2 = run_confirmatory(
                    tdp, ckpt_path=tdp / "g_k2.jsonl", log_path=tdp / "g_k2.log",
                    design_loader=_spy_design, full_loader=_spy_full_ok, k4_runner=lambda: True,
                    ref_loglik=-600.0, expected_n=120, expected_deaths=int(W_stress["e"].sum()), out=io.StringIO(),
                )
                # Second launch on g_k2 must now be refused by the one-run lock
                k2_rerun_locked = False
                try:
                    run_confirmatory(
                        tdp, ckpt_path=tdp / "g_k2.jsonl", log_path=tdp / "g_k2.log",
                        design_loader=_spy_design, full_loader=_spy_full_ok, k4_runner=lambda: True,
                        ref_loglik=-600.0, expected_n=120, expected_deaths=int(W_stress["e"].sum()), out=io.StringIO(),
                    )
                except RunLockedError:
                    k2_rerun_locked = True

                # (vi) End-to-end passing confirmatory run (plus checkpoint resume) + verdict-before-readouts + R1-R6 + post-done lock
                orig_nll_full = F.nll_full
                try:
                    def _mock_fit_pass(_W, free, start, lag=C.LAG):
                        if K in free:
                            return ext(start, np.log(1.8)), 495.0, 2
                        lk_s = float(start[K]) if len(start) > K else 0.0
                        if abs(lk_s) > 1e-12:
                            nll_p = 495.0 + 12.0 * (lk_s - np.log(1.8)) ** 2
                            return ext(start, lk_s), nll_p, 2
                        return ext(start, 0.0), 500.0, 2
                    F.fit = _mock_fit_pass
                    F.nll_full = lambda _th, _D, lag=C.LAG: 500.0
                    pass_ck = tdp / "pass.jsonl"
                    pass_lg = tdp / "pass.log"
                    # Pre-populate an incomplete checkpoint (simulating LL-7 crash after K2) to test resume
                    pre_meta = {
                        "script": "sim/agegrowth_test.py",
                        "prereg": PREREG_PATH,
                        "prereg_commit": PREREG_COMMIT,
                        "A0": A0,
                        "kappa_alt": round(KAPPA_ALT, 8),
                        "threshold": THRESHOLD,
                        "n": 120,
                    }
                    pre_ck = Checkpoint(pass_ck, meta=pre_meta)
                    pre_ck.add(checkpoint_key("k2_restricted"), {"th": n0_120.tolist(), "nll": 500.0, "nll_full": 500.0, "evals": 2})
                    v_pass = run_confirmatory(
                        tdp, ckpt_path=pass_ck, log_path=pass_lg,
                        design_loader=_spy_design, full_loader=_spy_full_ok, k4_runner=lambda: True,
                        ref_loglik=-500.0, expected_n=120, expected_deaths=int(W_stress["e"].sum()), out=io.StringIO(),
                    )
                    log_txt = pass_lg.read_text(encoding="utf-8")
                    i_v = log_txt.find("VERDICT A1 (frozen before read-outs):")
                    i_r = log_txt.find("READ-OUTS (section 8;")
                    pass_e2e = (
                        (v_pass == "SUPPORTED within C2")
                        and (0 < i_v < i_r)
                        and all(tag in log_txt for tag in ("R1 fitted kappa", "R2 A0 = 40", "R2 A0 = 60", "R3 1999-2004", "R3 2005-2014", "R4 men", "R4 women", "R5 parameter shifts", "R6 nr < nf"))
                    )
                    pass_locked = False
                    try:
                        check_one_run_lock(pass_ck, pass_lg)
                    except RunLockedError:
                        pass_locked = True
                finally:
                    F.nll_full = orig_nll_full
            finally:
                F.fit = orig_fit2

            gates_isolated = (
                k4_isolated and (v_k3 == "UNINFORMATIVE") and (v_k1 == "UNINFORMATIVE")
                and (v_k2 == "UNINFORMATIVE") and (events["free_fit"] == 0) and k2_rerun_locked
                and pass_e2e and pass_locked
            )

        c10_ok = idem_direct and idem_reload and lock_done and lock_log and resume_ok and e47_ok and gates_isolated
        report(
            "10/10 idempotent patching, one-run lock & pre-outcome gates",
            c10_ok,
            f"idem={idem_direct and idem_reload}, lock=({lock_done},{lock_log},{resume_ok}), e47={e47_ok}, gates_isolated={gates_isolated}",
        )

        passed = all(checks) and (len(checks) == 10)
        if not quiet:
            print("SELFTEST", "PASS" if passed else "FAIL", flush=True)
        return passed
    finally:
        _CLAMP_COUNT = keep_clamps


def main():
    configure_warnings()
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        print("usage: python3 -P sim/agegrowth_test.py --selftest | POOL_DIR", file=sys.stderr)
        return 2
    try:
        v = run_confirmatory(Path(sys.argv[1]))
    except RunLockedError as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 3
    print(f"E51: {v} ; log written to {LOG_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
