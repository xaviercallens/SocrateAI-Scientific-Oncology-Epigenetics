Written 2026-11-30 by Antigravity (Gemini); not human-checked. Research infrastructure and numerical-verification hardening only (`layers/POLICY.md`). No clinical claim, diagnosis, regimen specification, or personal risk figure.
Stream B (Validated Owner Action 2 — Ready-for-Review Owner PR): Minimal hardening of `sim/agegrowth_preflight.py` remediating merged audit PR #11 (`results/ext_b3_audit_agegrowth.md`).

# Stream B Hand-Back Facts: Hardening `sim/agegrowth_preflight.py` per B3 Audit (PR #11)

## Rule commit seen: `3bf8510ee8569376b11beaf94d0bf510404439f6`
Output of `git rev-parse origin/main` in `/home/xavkal/.gemini/antigravity-cli/scratch/wt-b3-fix` (verified against `git ls-remote origin refs/heads/main`): `3bf8510ee8569376b11beaf94d0bf510404439f6` (`Merge pull request #11 from xaviercallens/ext/B3-audit-agegrowth-preflight`).

## Files opened
Listed in chronological order (strictly inside worktree `/home/xavkal/.gemini/antigravity-cli/scratch/wt-b3-fix`; zero `/mnt/data` files, zero NHANES datasets, zero running preflight logs, and zero checkpoint files were accessed or disturbed):
1. `results/ext_b3_audit_agegrowth.md` (merged PR #11 audit findings)
2. `sim/agegrowth_preflight.py` (hardened target; post-edit SHA-256 `7f75bda7745e0076873b2b6ef97257fb0a09a1ec66c04acd95521ad60b6dbcaf`, `+86/-10` lines)
3. `sim/ext_pr_check.py` (mechanical form and provenance gate)
4. `sim/e47_threshold_preflight.py` (read-only interface reference for `design()`, `simulate()`, `truth()`, `wilson()`)
5. `sim/checkpoint.py` (read-only interface reference for `Checkpoint.key()`)
6. `results/ext_b3_audit_agegrowth_facts.md` (merged PR #11 hand-back facts)
7. `sim/cell_fast_fit.py` (read-only interface reference for `in_bounds()`, `fit()`, `BFGS`, `POLISH`)
8. `sim/cell_level_model.py` (lines 1–120; read-only interface reference for `Hcum()`, `cumrate()`, `roots()`, `piece()`)
9. `program/parallel/B3.md` (read-only audit brief reference)

**Operational isolation confirmation:** The currently running NHANES `agegrowth_preflight.py` process, `/mnt/data/*`, `results/agegrowth_preflight_log.txt`, and `results/checkpoints/agegrowth_preflight.jsonl` were **never touched, read, killed, or disturbed**. Neither `run()` nor `main()` was ever launched on NHANES data. All protected paths (`program/`, `layers/`, `lean/`, `protocol/`, `LL.md`, `INSTRUCTIONS.md`, `MANIFESTO.md`, `sim/check_ledger.py`) have **0 edits**.

## Summary of Surgical Changes in `sim/agegrowth_preflight.py`

1. **Scalar-`T` `0.0 * inf -> NaN` fix (line 47):** Replaced `np.maximum(T - lag, 0.0) + 0.0 * D["s0"]` with `np.full_like(D["s0"], max(float(T) - lag, 0.0), dtype=float)` in the `np.ndim(T) == 0` branch of `Hcum_age()`, preserving array-`T` behavior identically while eliminating IEEE-754 `0.0 * inf = NaN` on never-smokers (`D["s0"] = np.inf`).
2. **Idempotent monkey-patch guard (lines 73–80):** Moved `_ORIG_HCUM` / `_ORIG_BOUNDS` capture behind `if C.Hcum is not Hcum_age:` and `if F.in_bounds is not in_bounds:` with `_agegrowth_orig` attribution so `importlib.reload()` or duplicate-module re-import preserves the true unpatched `cell_level_model.Hcum` and `cell_fast_fit.in_bounds` without recursive wrapping.
3. **Explicit `nr < nf` clamp counter (lines 38, 99, 113–115, 134–138, 142, 149–155, 329):** Added module counter `_CLAMP_COUNT = 0`, incremented inside `likelihood_ratio()` whenever `nr < nf` activates without changing `likelihood_ratio()`'s 4-tuple return signature `(ratio, full, restr, evaluations)`. `one_world()` records per-world `clamped` count (backward-compatible via `.get("clamped", 0)` when resuming existing checkpoints), and `run()` prints total `nr < nf` clamp activations across all worlds.
4. **Scoped warning hygiene in `main()` (lines 304–312):** Replaced blind `warnings.filterwarnings("ignore")` with `_configure_warnings()`, silencing only benign `overflow`/`underflow`/`divide by zero` `RuntimeWarning`s and `scipy.optimize` `UserWarning`s while keeping `warnings.filterwarnings("default", message="invalid value.*")` at highest filter precedence so IEEE-754 invalid-value warnings cannot be silently swallowed.
5. **Closed B3 `selftest()` blind spots with fast checks `(g)`–`(j)` (lines 119–121, 197, 252–299):**
   - `(g)` Scalar-`T` never-smoker check (`s0 = s1 = np.inf`, `lk = log(KAPPA_ALT)` and `lk = -0.7`): verifies all outputs are finite and match vector-`T` to `< 1e-12` (catches line-47 regression).
   - `(h)` Static AST inspection of `e47_threshold_preflight.design()`: parses `inspect.getsource(P.design)` and confirms zero forbidden outcome names (`e`, `death`, `cancer_death`, `mortstat`, `ucod`, `ucod_leading`) appear in returned dict keys or function-body string literals (catches `F4`).
   - `(i)` RNG seed distinctness & `Checkpoint.key` uniqueness: extracts deterministic `world_rng(kind, i)` (`[SEED, 0 if kind == "null" else 1, i]`, bit-for-bit identical stream to prior code), verifies pairwise-distinct draws across `("null", 0)`, `("null", 1)`, `("alt", 0)` both directly and via `one_world()` on a tiny `n = 40` cohort with stubbed `likelihood_ratio`, verifies repeatability of `("null", 0)`, and verifies all `160` (`N_NULL + N_ALT`) `Checkpoint.key` strings are unique (catches `F5`).
   - `(j)` `in_bounds()` unit check: confirms `F.in_bounds is in_bounds`, accepts `kappa = 1` and `kappa = KAPPA_ALT`, and rejects out-of-range `kappa = 50.0` and `kappa = 0.05` (catches `F10`).

## Search record
This work is code hardening and local numerical/planted-fault verification (no external literature queries or web downloads; `BLOCKED_ACCESS = 0`; `from_figure = no`). All verification runs were executed on `2026-11-30` in scratch (`/home/xavkal/.gemini/antigravity-cli/brain/23da09b8-a316-41a6-befe-aaece1e820e2/scratch/verify_b3_hardening.py`, raw JSON record `verify_b3_hardening_results.json`, total wall time `120.66 s`, exit code `0`):

| Date | Verification step | Exact parameters & scope | Outcome |
|---|---|---|---|
| 2026-11-30 | Syntax compilation | `python3 -P -m py_compile sim/agegrowth_preflight.py` | **PASS** (exit 0) |
| 2026-11-30 | Idempotent monkey-patch reload & re-import | `importlib.reload(agegrowth_preflight)` + second module load via `spec_from_file_location` + call `Hcum_age(th0, ...)` and `in_bounds(th0)` | **PASS** (`_ORIG_HCUM is orig_C_Hcum`, `_ORIG_BOUNDS is orig_F_in_bounds`, 0 recursion) |
| 2026-11-30 | Independent `DOP853` ODE across 10 edge histories | `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-12, atol=1e-14)` on all 10 B3 edge histories, both vector `T` and scalar `T` | **PASS**: `scalar_nans = 0`, `max_vec_rel_err = 6.082e-12`, `max_scalar_rel_err = 6.082e-12`, `scalar_abs_vs_vec = 0.0` on all 10 cases, `0` invalid warnings |
| 2026-11-30 | Scoped warning hygiene | `_configure_warnings()` tested against `np.float64(0.0) * np.inf` and `np.exp(np.float64(1000.0))` | **PASS**: `"invalid value encountered in scalar multiply"` visible; overflow silenced |
| 2026-11-30 | Clamp tracking & bounded `F.fit` integration smoke test | Forced `nr < nf` via mocked `F.fit` + bounded real `F.fit` smoke test (`n = 40`, `maxiter = 3`, `maxfev = 6`, alt world) | **PASS**: 4-tuple signature preserved; forced clamp gave `lr = 0.0`, `_CLAMP_COUNT += 1`, `one_world` `clamped = 1`; bounded smoke gave `deaths = 14`, `lr = 2.261`, `kappa = 2.336`, `evals = 173`, `0` clamps, `0` warnings |
| 2026-11-30 | Baseline hardened `selftest` (`a, b, c, d, f, g, h, i, j`) | Full `n = 3,000` for `(a, b, d[e1/e0], f, g, h, i, j)`; `brute(..., step=2e-3)` in `(c)` (plus single default `step=2e-4` spot check on `(72, 18, 45)` = `3.3180851339921023`, `20.6 s`); `n = 300` x 10 worlds for `(d)` MC expectation (`39.0` vs `38.7`); slow `n = 3,000` `(e)` skipped under live load | **PASS** (`9/9` checks `True`, `0` invalid warnings): `(a) 3.6e-09`, `(b) 3.2e-14 / 3.0e-14`, `(c) 6.2e-09`, `(d) 129.69 == 129.69; 39.0 vs 38.7`, `(f) T3 = 10.8`, `(g) 0.0e+00`, `(h) 7 keys, 0 forbidden`, `(i) 3/3 direct, 3/3 one_world, 160/160 keys`, `(j) True` |
| 2026-11-30 | 9 planted-fault regressions on isolated scratch copies | Isolated temp copies of `agegrowth_preflight.py` (and `e47_threshold_preflight.py` for `F4`), with cached `brute` reference and `(a, b, c, f, g, h, i, j)` executed verbatim | **9/9 CAUGHT**: `F1 -> ['b','c']`, `F2 -> ['b','c']`, `F4 -> ['h']`, `F5a -> ['i']`, `F5b -> ['i']`, `F5c -> ['i']`, `F6 -> ['f']`, `F10 -> ['j']`, `ScalarT -> ['g']` (+ `1` visible `invalid value encountered in multiply` warning) |
| 2026-11-30 | Dead ends / runtime adjustments under live load | Initial uncached `nice -n 19` / full 30-world `n = 3,000` `(d)` + unconstrained `n = 60` `F.fit` harness runs hit `>180 s` under 7-process live CPU saturation (`1 sim(3000) = 27.4 s`, `1 brute(step=2e-4) = 20.6 s`) | Cancelled promptly so live preflight cores were never starved; replaced with cached `brute` and bounded smoke test as documented above |

### Independent `DOP853` ODE Verification Table (All 10 Edge Histories, Post-Fix)

| Edge history | Vector `T` (`Hcum_age`) | Scalar `T` (`Hcum_age`) | `DOP853` reference | Vector rel err | Scalar rel err | Scalar `NaN`? |
|---|---:|---:|---:|---:|---:|---|
| `kappa_gt1_straddle_A0` (`T=72, s0=30, s1=65`) | `3.214617242674` | `3.214617242674` | `3.214617242672` | `6.61e-13` | `6.61e-13` | No |
| `kappa_lt1_straddle_A0` (`lk=-0.7, T=72`) | `0.061472505626` | `0.061472505626` | `0.061472505626` | `5.75e-13` | `5.75e-13` | No |
| `kappa_lt1_never_smoker` (`lk=-0.7, s0=s1=inf`) | `0.044414292224` | `0.044414292224` | `0.044414292224` | `1.03e-12` | `1.03e-12` | No (was `NaN`) |
| `kappa_gt1_never_smoker` (`kappa=2.029, s0=s1=inf`) | `2.232356752488` | `2.232356752488` | `2.232356752487` | `4.73e-13` | `4.73e-13` | No (was `NaN`) |
| `exact_boundary_T_eq_A0_plus_lag` (`T=55`) | `1.404192749532` | `1.404192749532` | `1.404192749523` | `6.08e-12` | `6.08e-12` | No |
| `pre_lag_T_eq_4` (`T=4 < lag=5`) | `0.0` | `0.0` | `0.0` | `0.0` | `0.0` | No |
| `exact_lag_T_eq_5` (`T=5 == lag`) | `0.0` | `0.0` | `0.0` | `0.0` | `0.0` | No |
| `smoking_starts_at_A0` (`s0=50, s1=62`) | `2.394751654551` | `2.394751654551` | `2.394751654550` | `2.88e-13` | `2.88e-13` | No |
| `smoking_stops_at_A0` (`s0=22, s1=50`) | `3.349971775907` | `3.349971775907` | `3.349971775905` | `4.83e-13` | `4.83e-13` | No |
| `smoking_all_life_with_e1_e3` (`th[8]=0.25, th[10]=0.15`) | `5.692778032050` | `5.692778032050` | `5.692778032048` | `2.80e-13` | `2.80e-13` | No |

## Opposite findings
Checked explicitly for limitations, counter-evidence, or residual gaps not solved by this minimal hardening patch:
1. **Unmodified `n = 3,000` check `(e)` and 30-world `n = 3,000` check `(d)` were NOT re-run in full during this session:** To avoid saturating cores needed by the live 7-process NHANES preflight, full `n = 3,000` `likelihood_ratio` optimization in check `(e)` was skipped and replaced by a bounded `n = 40`, `maxiter = 3`, `maxfev = 6` integration smoke test plus mocked-`F.fit` unit tests, while check `(d)`'s Monte Carlo draw used `n = 300` x 10 worlds (`e1/e0` still ran at full `n = 3,000`). The owner should run `python3 -P sim/agegrowth_preflight.py --selftest` once the live preflight completes to confirm full `n = 3,000` `(a)`–`(j)` end-to-end.
2. **B3 audit notes intentionally left untouched (scope discipline):** Three non-bug observations from PR #11 were intentionally NOT changed because they are governed by frozen `protocol/AMENDMENTS.md` (iteration 122) or are design choices reserved to the owner: (i) `F3` seed-fragility on `n = 3,000` check `(e)` restart rule, (ii) the `2.55%` Poisson-vs-Bernoulli Jensen gap in `truths(D)`, and (iii) the algebraic redundancy of `k0 / len(l0) <= 0.08` when `T >= q95` (`F9`).
3. **Checkpoint compatibility nuance:** New `one_world()` records include `"clamped": int`, whereas existing records written before this patch do not contain that key. `run()` handles mixed checkpoints safely via `r.get("clamped", 0)` without altering `Checkpoint` `meta`, so resume validation is unaffected.
4. **AST check `(h)` boundary:** Check `(h)` statically parses `inspect.getsource(P.design)` and catches any forbidden outcome column name in returned dict keys or function-body literals; it does not execute `P.design()` on real NHANES files (intentionally, to preserve P0 isolation during `--selftest`) and would not catch an outcome column dynamically constructed from computed substrings without literal names.
5. **Data-only `ext_pr_check.py` scope:** Because this is a Ready-for-Review Owner PR intentionally modifying `sim/agegrowth_preflight.py`, running `sim/ext_pr_check.py` against the full PR diff will flag `sim/agegrowth_preflight.py` as `status M` and `outside results/ext_*` (zero protected-path violations), while `results/ext_b3_hardening_facts.md` passes all `ext_pr_check` checks with `0` failures.

## Exploratory
None beyond the five validated B3 hardening items requested for Stream B. Optional future consideration for any post-preflight registered script: replacing `C.Hcum` / `F.in_bounds` import-time monkey-patching with explicit dependency injection once `cell_fast_fit.py` supports passing a custom hazard function.
