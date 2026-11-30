Written 2026-11-30 by Antigravity (Gemini), independent of the author of `sim/agegrowth_preflight.py`; not human-checked.
Package B3 (`blind: no`) — Independent planted-fault and specification audit of `sim/agegrowth_preflight.py` (commit `b5f3c61932a133953b6396b734eaea081327118c`).

# Independent Planted-Fault Audit of `sim/agegrowth_preflight.py`

## 1. Executive Verdict

**VERDICT: `AUDIT FAIL`** (on **self-test fault coverage** and **one scalar-input numerical defect**; **CORE NUMERICS & P0 OUTCOME ISOLATION VERIFIED SOUND**).

Specifically:
- **Why `AUDIT FAIL`:**
  1. **Self-test coverage blind spots (`F4`, `F5`, `F10`, and seed-fragility on `F3`):** Of the 6 planted faults required by `program/parallel/B3.md`, `sim/agegrowth_preflight.py`'s own `selftest()` reliably catches **3 of 6** (`F1` sign flip of `kappa`, `F2` swapped early/late age, `F6` threshold without null), **misses 2 of 6 completely** (`F4` outcome column leaked into `design()`, `F5` broken world seed / checkpoint key) because `selftest()` never invokes `P.design()`, `one_world()`, `run()`, or `Checkpoint`, and is **seed-fragile on `F3`** (removing the restart rule did not change `lr0`/`lr1` on synthetic seeds `11`/`12` at `n_e=120`, though an independent stress world `seed=9911` exposed a `-2.2284` LR loss!). An extra probe (`F10`, bypassing `kappa` bounds in `in_bounds()`) is likewise missed by `selftest()`.
  2. **Real IEEE-754 scalar-`T` `NaN` defect (`sim/agegrowth_preflight.py:47`):** When `Hcum_age(th, T, D)` is called with a scalar `T` (`np.ndim(T) == 0`) on any never-smoker (`D["s0"] = np.inf`), `np.maximum(T - lag, 0.0) + 0.0 * D["s0"]` evaluates `0.0 * inf = NaN`, propagating `NaN` through the entire return value and emitting `RuntimeWarning: invalid value encountered in multiply` (which `main()` line 236 silently suppresses via `warnings.filterwarnings("ignore")`).
  3. **Import-time global monkey-patching (`sim/agegrowth_preflight.py:73`):** `C.Hcum, F.in_bounds = Hcum_age, in_bounds` mutates imported modules `cell_level_model` and `cell_fast_fit` globally on import; importing or reloading the module twice recursively wraps `_ORIG_HCUM` and `_ORIG_BOUNDS`.
- **Operational reassurance for the currently running 20+ hour NHANES preflight (`CORE PASS` — do NOT abort):**
  - Inside `C.cumrate`, `F.fit`, and `P.simulate`, `T` is **always** passed as a 1-D NumPy array (`D["t0"]`, `D["t1"]`), so line 47 always takes its safe `else` branch. Against an independent `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-12, atol=1e-14)` ODE reference across 10 smoking, `kappa < 1`, `kappa > 1`, `T <= lag`, and `T == A0 + lag` edge histories, vector-input `Hcum_age` achieved **`max_array_rel_err = 4.29e-12`**.
  - Static AST audit of `sim/e47_threshold_preflight.py:design()` confirmed **zero outcome columns** are returned (strictly 7 covariate/window keys: `male`, cadmium exposure covariate, `infl`, `s0`, `s1`, `t0`, `t1`; none of `e`, `death`, `cancer_death`, `mortstat`, `ucod`, `ucod_leading`).
  - On all 3 independent restart-rule stress worlds (`n=120`), the script's restart rule matched a symmetric `[-log(kappa), +log(kappa)]` multi-start reference to **0.0000 difference** (`0.2442`, `0.3729`, `5.9177`).
  - Therefore, the live preflight run's numerical results are **not invalidated** by the defects above; the `AUDIT FAIL` flags defects that should be fixed before reusing this script architecture for any future registered test.

---

## 2. Planted-Fault Matrix (All 10 Faults Run on Isolated Scratch Copies)

All mutations were applied exclusively to ephemeral in-memory/scratch copies outside the repository tree (`run_b3_audit.py` in scratch; zero repository files touched; full preflight was never launched). Lightweight `n_e = 120` synthetic cohorts were used for `likelihood_ratio` evaluations so as not to starve the live 7-process preflight; baseline `selftest()` at `n = 3,000` is recorded in `results/agegrowth_preflight_selftest.txt` (`SELFTEST PASS`, `lr0=0.10`, `lr1=60.72`, `kappa=2.09`).

| ID | Fault planted (isolated scratch copy) | Exact target line(s) in `sim/agegrowth_preflight.py` | Caught by script `selftest()` / `decide()`? | Quantitative evidence | Caught by independent audit harness? |
|---|---|---|---|---|---|
| **F1** | **Sign flip of `kappa`** (`lk * early` -> `-lk * early`) | L59 | **YES (`selftest` b, c)** | Check `(b)`: `b1 = 0.9567` (vs `3.18e-14`); check `(c)`: `worst_rel_err = 0.9841` (vs `5.70e-12`). | **YES** |
| **F2** | **Swapped early/late age** (`early = mid < A0` -> `mid >= A0`) | L58 | **YES (`selftest` b, c)** | Check `(b)`: `b1 = 0.8343`, `b2 = 5.0360`; check `(c)`: `worst_rel_err = 0.9416`. | **YES** |
| **F3** | **Restart rule removed** (drop `s2` alt-start, `s3` restricted restart, and `if nr < nf:` clamp) | L95–L107 | **PARTIAL / SEED-FRAGILE** (not distinguished from baseline on seeds `11`/`12` at `n_e=120`; `decide()` catches negative LRs if they occur) | At `n_e=120` seeds `11/12`: both baseline and F3 gave `lr0=0.0438`, `lr1=3.8490`, `kappa1=5.998` (only `evals` dropped `1894/1206 -> 909/621`). On independent stress world **alt `seed=9911` (`d=97`)**: F3 collapsed **`lr = 5.9177 -> 3.6893`** (`delta = -2.2284`, `kappa = 3.887 -> 1.134`). | **YES** (via stress world `seed=9911`) |
| **F4** | **Outcome column `"e"` leaked into `design()`** (`e47_threshold_preflight.py` copy) | `e47_threshold_preflight.py:design()` | **NO — BLIND SPOT** | `selftest()` constructs synthetic `D` inline (L178–L183) and never calls `P.design()` or inspects keys for forbidden outcome names (`e`, `mortstat`, `ucod`). | **YES** (AST key-allowlist check caught leaked `"e"`) |
| **F5** | **Broken world seed / checkpoint key** (`default_rng([SEED, kind, i])` -> constant `default_rng(SEED)`) | L118 | **NO — BLIND SPOT** | `selftest()` never invokes `one_world()`, `run()`, or `Checkpoint`; checks `(a–d, f)` all pass (`failed=[]`) even when all 160 worlds share an identical RNG stream. | **YES** (unit check detected seed collision & verified `Checkpoint.key` uniqueness) |
| **F6** | **Threshold computed without null** (`T = max(q95, mean*3.84)` -> fixed `T = 3.84`) | L140 | **YES (`selftest` f)** | Check `(f)` inflated-null case: `T3 = 3.84` (expected `> 9.0`, baseline `10.769`), failing `T3 > 9.0` assertion. | **YES** |
| **F7** | *(Extra)* **Inverted LR sign** (`2*(nr - nf)` -> `2*(nf - nr)`) | L107 | **YES (`selftest` e & `decide`)** | Check `(e)`: `lr0 = -0.0438`, `lr1 = -3.8490` (fails `lr0 >= 0`, `lr1 >= 0`, and `lr1 > lr0 + 3`); `decide()` rejects any `lr < -1e-6`. | **YES** |
| **F8** | *(Extra)* **Power bar lowered `0.80 -> 0.60`** | L149 | **YES (`selftest` f)** | Check `(f)`: `reg2` flipped `False -> True` at synthetic power `40/60 = 0.667`, failing `not reg2`. | **YES** |
| **F9** | *(Extra)* **Type I error `<= 0.08` guard disabled** (`ok0 = True`) | L149 | **NO — MATHEMATICALLY REDUNDANT** | Checks `(a–d, f)` all pass (`failed=[]`): because `T >= np.quantile(l0, 0.95)` and `k0 = sum(l0 > T)`, at `N_NULL = 100` at most `5/100 = 0.05` of null worlds can strictly exceed `T`, making `k0 / len(l0) <= 0.08` vacuously `True` whenever `T >= q95`! | **YES** (algebraic proof + code check) |
| **F10** | *(Extra)* **`kappa` bounds bypassed** (`if len(th) > K:` -> `if False`) | L66 | **NO — BLIND SPOT** | `selftest()` never calls `in_bounds()` directly; out-of-bounds `kappa = 50.0` (above `6.0` cap) was rejected by original `in_bounds()` and silently accepted under F10. | **YES** (direct `in_bounds` unit test) |

---

## 3. Independent ODE Verification and Line-47 Scalar-`T` `NaN` Defect

Testing `Hcum_age(th, T, D)` against an independent `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-12, atol=1e-14)` backwards integration of $dz/ds = -(z^2 + g(s)\,z - \rho(s))$ across 10 histories:

| Edge history | Vector `T` (`Hcum_arr`) | Scalar `T` (`Hcum_scalar`) | Independent `DOP853` reference | Vector rel/abs error | Scalar `NaN`? |
|---|---:|---:|---:|---:|---|
| `kappa_gt1_straddle_A0` (`T=72`, `s0=30`, `s1=65`) | `3.214617242674` | `3.214617242674` | `3.214617242672` | `6.61e-13` | No |
| `kappa_lt1_straddle_A0` (`lk=-0.7`, `T=72`) | `0.061472505626` | `0.061472505626` | `0.061472505626` | `5.75e-13` | No |
| **`kappa_lt1_never_smoker`** (`lk=-0.7`, `s0=s1=inf`) | `0.056553777344` | **`NaN`** | `0.056553777344` | `4.72e-13` | **YES (`0.0 * inf`)** |
| **`kappa_gt1_never_smoker`** (`kappa=2.029`, `s0=s1=inf`) | `2.232356752488` | **`NaN`** | `2.232356752487` | `4.73e-13` | **YES (`0.0 * inf`)** |
| `exact_boundary_T_eq_A0_plus_lag` (`T=55`) | `1.341813505156` | `1.341813505156` | `1.341813505150` | `4.29e-12` | No |
| `pre_lag_T_eq_4` (`T=4 < lag=5`) | `0.0` | `0.0` | `0.0` | `0.0` | No |
| `exact_lag_T_eq_5` (`T=5 == lag`) | `0.0` | `0.0` | `0.0` | `0.0` | No |
| `smoking_starts_at_A0` (`s0=50`, `s1=62`) | `2.197501476776` | `2.197501476776` | `2.197501476774` | `5.37e-13` | No |
| `smoking_stops_at_A0` (`s0=22`, `s1=50`) | `3.151351934044` | `3.151351934044` | `3.151351934042` | `4.96e-13` | No |
| `smoking_all_life_with_e1_e3` (`th[8]=0.25`, `th[10]=0.15`) | `3.412778820366` | `3.412778820366` | `3.412778820366` | `2.27e-13` | No |

- **Root cause (`sim/agegrowth_preflight.py:47`):** `Tl = np.maximum(T - lag, 0.0) + 0.0 * D["s0"] if np.ndim(T) == 0 else np.maximum(T - lag, 0.0)` uses `+ 0.0 * D["s0"]` as a broadcasting idiom, which violates IEEE-754 for never-smokers whose smoking onset is encoded as `D["s0"] = np.inf`.
- **Safe replacement (for future scripts; not applied here):** `np.full_like(D["s0"], max(float(T) - lag, 0.0), dtype=float)`.

---

## 4. Restart-Rule Stress Test (`orig` vs `no_restart` vs `symmetric`)

Tested on 3 independent worlds (`n=120`, elevated rates `+3.8`):

| World | Seed | Simulated deaths | `orig` LR (`kappa`) | `no_restart` LR (`kappa`) | `symmetric` LR (`kappa`) | `sym - orig` | `orig - no_restart` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Null (`kappa=1`) | `9901` | 85 | `0.2442` (`0.6238`) | `0.2441` (`0.6175`) | `0.2442` (`0.6238`) | `0.0000` | `+0.0001` |
| Null (`kappa=1`) | `9902` | 81 | `0.3729` (`1.5821`) | `0.3729` (`1.5829`) | `0.3729` (`1.5823`) | `0.0000` | `0.0000` |
| Alt (`kappa=2.029`) | `9911` | 97 | **`5.9177`** (`3.8866`) | **`3.6893`** (`1.1344`) | **`5.9177`** (`3.8866`) | `0.0000` | **`+2.2284`** |

Adding a symmetric negative-`log(kappa)` starting point (`-log(KAPPA_ALT)`) produced zero difference on all 3 worlds (even on `seed=9901` where the MLE was below 1 at `kappa=0.6238`, BFGS crossed `log(kappa)=0` cleanly from `+0.05`), whereas removing the restart rule cost `2.2284` LR units on `seed=9911`.

---

## 5. Line-by-Line Audit Against `protocol/AMENDMENTS.md` (Iteration 122, L2511–L2520 & L2542–L2544)

| Requirement in `protocol/AMENDMENTS.md` (iteration 122) | Implementation in `sim/agegrowth_preflight.py` | Match / Deviation |
|---|---|---|
| Net clone growth `kappa * g` for model-clock age `< A0 = 50`, `g` after; `kappa = 1` equals C2 exactly | `A0 = 50.0` (L35), `early = mid < A0` (L58), `lk == 0.0` short-circuits to `_ORIG_HCUM` (L44–L45), `selftest (a)` checks exact equality | **MATCH** (except scalar-`T` `NaN` defect at L47 when `lk != 0` and `s0 == inf`). |
| Effect size `kappa = 0.140 / 0.069 = 2.029` from U2b (C-093) | `KAPPA_ALT = 0.140 / 0.069` (`2.0289855...`, L35) | **MATCH** |
| `100` null and `60` alt worlds, seed `5501`, on pooled NHANES design; outcome never read | `N_NULL, N_ALT, WORKERS, SEED = 100, 60, 7, 5501` (L34); `D = P.design(...)` (L240); AST confirms 0 outcome columns read | **MATCH** (note: `P.design()` defines censoring horizon `t1 = age + t/12`, using observed follow-up duration as censoring time as already disclosed in `e47_threshold_preflight.py`). |
| Alternative `r` scaled so expected deaths equal null's expected deaths | `truths(D)` (L86) equates Poisson cumulative-rate sums `C.cumrate(th0, D).sum() == C.cumrate(th1, D).sum()` | **MINOR APPROXIMATION DEVIATION (`+2.55%` Bernoulli gap):** `P.simulate` draws Bernoulli deaths with probability $1 - \exp(-\Lambda_i)$, not Poisson counts $\Lambda_i$. On a 30,000-adult synthetic design (`audit_truths_gap`), exact Poisson sums matched (`1024.67` vs `1024.67`), while exact Bernoulli expected deaths differed by **`2.55%`** (`969.33` null vs `994.09` alt) because Jensen's inequality acts differently on the steeper vs flatter age-hazard profiles. (Small effect; slightly increases alt death count by ~2.5% when $\Lambda_i$ is non-negligible.) |
| LR `kappa` free vs `kappa = 1`, `A0` fixed; restart rule; no negative ratio | `likelihood_ratio()` (L90–L107): restricted fit -> free fit from `s1[K]=0.05` & `s2=th_alt` -> restricted restart from `s3[K]=0.0` -> clamp `if nr < nf: full, nf = restr.copy(), nr` | **MINOR DOCUMENTATION/DESIGN NOTE:** Free-fit starts are asymmetric (`+0.05` and `+log(2.029)`, no negative-`log(kappa)` start, though stress test `seed=9901` showed BFGS crossed 0 cleanly). The `if nr < nf:` clamp guarantees `LR >= 0` by construction rather than re-optimising when the free fit misses the restricted optimum; if triggered, it silently masks an optimiser failure as `LR = 0` (`neg == 0` can never trigger unless `likelihood_ratio` is broken). |
| Decision: `T = max(q95, mean_null * 3.84)`; type I `<= 0.08`, power `>= 0.80`, `neg == 0` | `decide()` (L138–L152) implements exact formula | **MINOR MATHEMATICAL NOTE:** As shown by `F9`, `ok0 = (k0 / len(l0) <= 0.08)` is mathematically redundant on the same `100` null worlds used to define `T >= np.quantile(l0, 0.95)`, because strictly exceeding the 95th percentile can happen for at most `5/100 = 0.05 <= 0.08` worlds. |
| Checkpointed per world (`results/checkpoints/agegrowth_preflight.jsonl`), resumable with same seeds; `--time` seeds outside run | `CKPT` path exact (L36); `Checkpoint.key((kind, i))` (L128/L132); `--time` uses `i = 10_000` (L251, strictly outside `0..99` and `0..59`) | **MATCH** (note: `Checkpoint` meta checks `script`, `seed`, `kappa`, `A0`, `n`, not `git HEAD` SHA). |
| `warnings.filterwarnings("ignore")` in `main()` (L236) | Not mentioned in `AMENDMENTS.md` | **UNDOCUMENTED HYGIENE RISK:** Globally silences all NumPy/SciPy `RuntimeWarning`s (including overflow, invalid `0 * inf`, or optimisation warnings) during production execution. |
