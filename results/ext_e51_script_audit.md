Written 2026-11-30 by Antigravity (Gemini), Agent 1B (E51 Independent Auditor, separate from proposal author Agent 1A); not human-checked.
Independent planted-fault, numerical-ODE, AST, and specification audit of the proposed `sim/agegrowth_test.py` embedded in `results/ext_e51_script_proposal.md` against `protocol/PREREG-E51-age-dependent-growth.md` (commit `3674c03a9249a6bea529c9b8c23b0589cac4e137`).
Hypothesis generation only: no clinical claim, no advice, no personal risk figure; zero NHANES files (`/mnt/data/...`) accessed.

# Independent Planted-Fault and Specification Audit of Proposed `sim/agegrowth_test.py` (E51)

## 1. Executive Verdict

**VERDICT: `AUDIT PASS`** (with **1 medium structural test-coverage recommendation** and **6 low-severity operational/documentation notes** for the main session's pre-run amendment; **zero blocking defects** on core numerics, PREREG-E51 §1–§10 compliance, all 10 §9 planted faults, K1–K4 gate isolation, or one-run locking).

Summary of independent verification results (all executed on an isolated scratch extraction outside the repository tree; zero repository files edited, zero NHANES files opened):
- **Provenance & integrity:** Extracted the sole fenced Python block from `results/ext_e51_script_proposal.md` -> **`1,472` lines**, **`69,063` bytes** (UTF-8, LF), SHA-256 **`455908df827a244c4a62d0318acd38104ee9ccfcf1441bf61eef936cbce13ee4`** — exact byte-for-byte match with Agent 1A's stated hash.
- **Verbatim `--selftest`:** `10/10` checks passed (`SELFTEST PASS`, `rc = 0`) in **`21.40 s`** (single-threaded `OMP_NUM_THREADS=1`).
- **Independent `DOP853` ODE & `rho -> 0` stability:** Across all 10 edge histories from audit B3 (plus `kappa = 1` never-smoker and `A0 = 40, 60` sensitivity checks), both vector `T` and scalar `T` achieved **`max_rel_err = 5.91e-12`** (`< 1e-11`), **`0` `NaN`s**, **`0` `invalid value` warnings**, and **`0.0` scalar-vs-vector difference**. `roots_safe()` eliminated audit B4's catastrophic cancellation (`1.12e-11` vs `DOP853` at `in_bounds` edge `g = 0.59, rho = 1.54e-13`; `1.89e-11` at `rho = 1e-18` where original `C.roots` returned `NaN`).
- **Required 12-probe planted-fault & gate suite:** **`12 / 12` PASS** — all 10 PREREG-E51 §9 planted faults (`F1`–`F10`, including `F5a`/`F5b` and `F4a`/`F4c`/`F4d` sub-probes) were caught cleanly (`rc = 1`) by the script's own `--selftest`, **7/7** K1–K4 gate-failure scenarios (`P11`) blocked confirmatory `LR` with `0` free-`kappa` fits and returned `UNINFORMATIVE`, and the one-run lock + LL-7 checkpoint resume (`P12`) refused reruns with CLI exit code `3`.
- **Bonus adversarial discovery (non-blocking recommendation):** Bonus probes `B2` and `B3` revealed that because `run_confirmatory()` inlines a checkpointed copy of the 4-stage restart/clamp block (script lines `707–748`) instead of delegating to `likelihood_ratio()`, and Check 10(vi)'s mock returns identical NLL (`495.0`) for both `s1` and `s2` and `500.0` for `s3`, deleting `nf2 < nf1` (`B2`) or `if nr < nf:` (`B3`) inside the inlined A1 block slips past `--selftest` (`rc = 0`). The inlined A1 code itself is faithful to §4, and `likelihood_ratio()` catches `F3` cleanly (`seed=9915` drops `LR = 19.76 -> 0.06` plus mocked 4-stage & clamp checks), so this does not fail the §9 audit, but sharing one checkpoint-capable `likelihood_ratio()` or strengthening Check 10(vi) is strongly advised before the pre-run amendment.

---

## 2. Extracted Code Provenance and Verbatim `--selftest` Output

- **Source file audited:** `results/ext_e51_script_proposal.md` (untracked addition by Agent 1A on branch `ext/E51-script-proposal-and-audit`, based on `origin/main` `3674c03a9249a6bea529c9b8c23b0589cac4e137`).
- **Extracted scratch copy:** `/home/xavkal/.gemini/antigravity-cli/brain/db5a1e8a-a60c-4df1-9ccc-8a861de051dd/scratch/agegrowth_test_extracted.py`
- **Measured size & hash:** `1,472` lines, `69,063` bytes, SHA-256 `455908df827a244c4a62d0318acd38104ee9ccfcf1441bf61eef936cbce13ee4` (matches proposal header line 12 byte-for-byte).
- **Command run:**
  ```text
  OMP_NUM_THREADS=1 PYTHONPATH=/home/xavkal/.gemini/antigravity-cli/scratch/wt-e51/sim /usr/bin/time -f "ELAPSED_SEC=%e" python3 -P <scratch>/agegrowth_test_extracted.py --selftest
  ```
- **Verbatim stdout (`rc = 0`, `ELAPSED_SEC = 21.40`):**
  ```text
  selftest [PASS] 1/10 kappa sign, DOP853 ODE & B4 roots_safe: exact_k1=True, cont=3.6e-09, roots_op=1.9e-15, tiny_rho_rel=9.5e-09, ode_max=6.8e-11, flip_err=0.98
  selftest [PASS] 2/10 early/late switch limits: A0=1e3 err=1.6e-14, A0=0 err=2.3e-14, A0_restored=50.0
  selftest [PASS] 3/10 restart rule & clamp counter: seed9915 LR=19.76, kappa=5.51, evals=1175, stages_ok=True, clamp_ok=True
  selftest [PASS] 4/10 design() AST outcome isolation & K3: P.design_keys=7, leak=[], bad_caught=True, rt_reject=True, k3_ok=True
  selftest [PASS] 5/10 world RNG & checkpoint key uniqueness: rng_unique=3/3, det=True, keys=21/21, ck_ok=True, meta_refused=True
  selftest [PASS] 6/10 null-calibrated threshold, constants & verdict table: T_inflated=10.77, T_mean=8.37, T_tail=8.00, consts=True, verdicts=True
  selftest [PASS] 7/10 likelihood-ratio sign: lr_from_nlls(100,95)=+10.0, seed9915_LR=+19.76, neg_LR_verdict=UNINFORMATIVE
  selftest [PASS] 8/10 kappa & net-growth bounds: patched=True, all edge accept/reject passed=True
  selftest [PASS] 9/10 scalar-T never-smoker (no NaN, zero invalid-value warnings): finite=True, max_abs_diff=0.0e+00, invalid_warnings=0
  selftest [PASS] 10/10 idempotent patching, one-run lock & pre-outcome gates: idem=True, lock=(True,True,True), e47=True, gates_isolated=True
  SELFTEST PASS
  ```

---

## 3. Independent `DOP853` ODE Verification, Scalar-`T` Hygiene, and `rho -> 0` Stability

### 3.1 `Hcum_age` Across 13 Edge Histories (`DOP853`, `rtol=1e-12`, `atol=1e-14`)

We integrated $dz/ds = -(z^2 + g(s)\,z - \rho(s))$, $H = \int_0^{T - 5} r_{\text{mult}}(s)\,(-z(s))\,ds$ independently with `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-12, atol=1e-14)` (never calling `C.roots`, `C.piece`, or `C.LAG`), testing both 1-D vector `T` and scalar `float(T)` under `warnings.simplefilter("always")`:

| Edge history | $T$ / $(s_0, s_1)$ / $A_0$ | Vector `Hcum_age` | Scalar `Hcum_age` | Independent `DOP853` | Rel. err (vec & scalar) | Scalar `NaN` / inv. warn |
|---|---|---:|---:|---:|---:|---|
| `kappa_gt1_straddle_A0` (`kappa=2.029`) | `72` / `(30, 65)` / `50` | `3.214617242674` | `3.214617242674` | `3.214617242672` | `6.62e-13` | No / `0` |
| `kappa_lt1_straddle_A0` (`ln k=-0.7`) | `72` / `(30, 65)` / `50` | `0.061472505626` | `0.061472505626` | `0.061472505625` | `1.22e-12` | No / `0` |
| `kappa_lt1_never_smoker` (`ln k=-0.7`) | `72` / `(inf, inf)` / `50` | `0.044414292224` | `0.044414292224` | `0.044414292224` | `1.01e-12` | No / `0` |
| `kappa_gt1_never_smoker` (`kappa=2.029`) | `72` / `(inf, inf)` / `50` | `2.232356752488` | `2.232356752488` | `2.232356752487` | `5.16e-13` | No / `0` |
| `exact_boundary_T_eq_A0_plus_lag` | `55` / `(20, 60)` / `50` | `1.404192749532` | `1.404192749532` | `1.404192749523` | `5.91e-12` | No / `0` |
| `pre_lag_T_eq_4` | `4` / `(inf, inf)` / `50` | `0.0` | `0.0` | `0.0` | `0.0` | No / `0` |
| `exact_lag_T_eq_5` | `5` / `(inf, inf)` / `50` | `0.0` | `0.0` | `0.0` | `0.0` | No / `0` |
| `smoking_starts_at_A0` | `72` / `(50, 62)` / `50` | `2.394751654551` | `2.394751654551` | `2.394751654549` | `5.14e-13` | No / `0` |
| `smoking_stops_at_A0` | `72` / `(22, 50)` / `50` | `3.349971775907` | `3.349971775907` | `3.349971775905` | `4.75e-13` | No / `0` |
| `smoking_all_life_with_e1_e3` (`0.25, 0.15`) | `72` / `(0, 75)` / `50` | `5.692778032050` | `5.692778032050` | `5.692778032048` | `2.82e-13` | No / `0` |
| `kappa_eq1_never_smoker` (`_ORIG_HCUM` path) | `72` / `(inf, inf)` / `50` | `0.184059762697` | `0.184059762697` | `0.184059762697` | `3.54e-13` | No / `0` |
| `sensitivity_A0_40` (`_with_a0(40)`) | `72` / `(25, 55)` / `40` | `2.314446731299` | `2.314446731299` | `2.314446731298` | `4.02e-13` | No / `0` |
| `sensitivity_A0_60` (`_with_a0(60)`) | `72` / `(25, 68)` / `60` | `4.348943270002` | `4.348943270002` | `4.348943269998` | `9.36e-13` | No / `0` |

- **Max relative error across all 10 primary edge histories:** **`5.91e-12`** (`< 1e-11` threshold; `0.0` scalar-vs-vector difference across all 13 rows; `0` `NaN`s; `0` invalid-value warnings).

### 3.2 `roots_safe(g, rho)` Stability Ladder (`rho -> 0`, B4 Fix Verification)

| Regime | $g$ | $\rho$ | `q_safe` | `q_orig` (`C.roots`) | Vieta sum / prod rel err | `Hcum_age` vs `DOP853` rel err (`T=70`, never-smoker) | Inv. warn |
|---|---:|---:|---:|---:|---:|---:|---:|
| `E21_operating` | `0.088` | `4.38e-6` | `4.974460765919e-05` | `4.974460765919e-05` | `0.0` / `0.0` | `5.32e-13` | `0` |
| `in_bounds_edge` (`ln rho=-29.5`) | `0.59` | `1.54e-13` | `2.610169491524e-13` | `2.610134330894e-13` | `0.0` / `0.0` | `1.12e-11` (was `1.66e-04` in B4) | `0` |
| `tiny_1e-16` | `0.50` | `1e-16` | `2.000000000000e-16` | `1.665334536938e-16` | `0.0` / `0.0` | `1.49e-11` (was `1.53e-01` in B4) | `0` |
| `tiny_1e-18` | `0.50` | `1e-18` | `2.000000000000e-18` | **`0.0` (`NaN` in `Hcum`)** | `0.0` / `0.0` | `1.89e-11` (was `NaN` in B4) | `0` |
| `tiny_1e-30` | `0.50` | `1e-30` | `2.000000000000e-30` | `0.0` | `0.0` / `0.0` | *(analytic Vieta check)* | `0` |
| `neg_g_1e-18` | `-0.20` | `1e-18` | `0.2` (`p=-5e-18`) | `0.2` | `0.0` / `0.0` | *(negative-`g` branch check)* | `0` |
| `zero_zero` | `0.0` | `0.0` | `0.0` (`p=-0.0`) | `0.0` | `0.0` / `0.0` | *(zero-guard check)* | `0` |

### 3.3 Additional Numerical Consistency Checks (Real `F.fit` & E47 Log)

- **4-regime lookup table vs `agegrowth_preflight.py` `np.sort` loop (`n = 3,000`, `seed = 17`):** max relative difference **`0.0`** (bit-for-bit identical).
- **Real E47 reference parser (`results/measured_growth_log.txt:14`):** `load_e47_reference_loglik()` parsed **`-6177.02`** directly from the committed log (`g free : log-likelihood -6177.02`).
- **`roots_safe` impact on restricted `K2` fit (`n = 200` synthetic cohort):** `|nll_safe - nll_orig| = 1.23e-08`, more than six orders of magnitude below `K2_TOL = 0.05`.
- **Single-sex `R4` real `F.fit` check (testing rank-deficient `male` indicator column in `cell_fast_fit.linear_part`):** both `men` (`n=99, deaths=64`, `|nll_prof - nll_full| = 2.84e-14`) and `women` (`n=101, deaths=53`, `|nll_prof - nll_full| = 5.68e-14`) converged cleanly with finite parameters.
- **Fixed-`kappa` `R1` real `F.fit` check (`kappa in {0.5, 1.0, 3.0}`):** all three converged strictly `in_bounds = True` with `|nll_prof - nll_full| <= 5.68e-14`.

---

## 4. Planted-Fault Audit Matrix (12 Required Probes + 5 Bonus Adversarial Probes)

Every code-mutation fault (`F1`–`F10`, `B1`–`B5`) was planted independently on a fresh isolated scratch copy and executed via `python3 -P <mutated_copy> --selftest` (`OMP_NUM_THREADS=1`). For `F4`, the entire imported `sim/` subset was copied into a fresh temp directory with no repo `PYTHONPATH` so `cell_fast_fit.py:27`'s `sys.path.insert(0, ...)` stayed strictly inside the mutated temp directory.

### 4.1 Required 12-Probe Suite (10 PREREG-E51 §9 Faults + 2 Gate/Lock Probes)

| ID | PREREG-E51 / Brief target | Fault / Probe planted (isolated scratch copy) | Caught / Verified? | Exit / Verdict | Quantitative evidence |
|---|---|---|---|---|---|
| **F1** | §9 #1: sign flip of `kappa` | `Hcum_age` root table `np.exp(lk)` -> `np.exp(-lk)` | **CAUGHT** | `rc = 1` (`35.5 s`) | Checks 1, 2, 3, 7 failed (`ode_max=5.0e+01`, `flip_err=0.00`, `A0=1e3 err=9.6e-01`, `seed9915 LR=1.17, kappa=0.32`). |
| **F2** | §9 #2: early/late swap | `Hcum_age`: `early = mid < sw` -> `early = mid >= sw` | **CAUGHT** | `rc = 1` (`32.0 s`) | Checks 1, 2, 3, 7 failed (`ode_max=2.3e+00`, `A0=1e3 err=8.3e-01`, `A0=0 err=5.0e+00`, `seed9915 LR=2.38, kappa=0.29`). |
| **F3** | §9 #3: restart rule removed | `likelihood_ratio()`: drop `s2`, `s3`, and `if nr < nf:` clamp | **CAUGHT** | `rc = 1` (`9.6 s`) | Checks 3, 7 failed (`seed9915 LR=0.06` vs `19.76`, `kappa=1.04` vs `5.51`, `stages_ok=False`, `clamp_ok=False`). |
| **F4** | §9 #4: outcome in `design()` + allowlist | **F4a:** add `"e": df["cancer"]` to `P.design()` return dict; **F4c:** indirect `out = {...}; return out` with `"y_out"`; **F4d:** disable allowlist in `load_design_only()` | **CAUGHT (3/3)** | `rc = 1` (all 3) | Check 4 failed on all 3: `F4a` (`P.design_keys=8, leak=['cancer', 'e']`); `F4c` (`P.design_keys=0`); `F4d` (`rt_reject=False`). |
| **F5** | §9 #5: world seed / ckpt key constant | **F5a:** `world_rng()` ignores `(kind, idx)`; **F5b:** `checkpoint_key()` returns `"constant_key"` | **CAUGHT (2/2)** | `rc = 1` (`21.1 s` / `20.2 s`) | Check 5 failed on both: `F5a` (`rng_unique=1/3`); `F5b` (`keys=1/21, ck_ok=False`, also crashed Check 10 with `KeyError: 'lr'`). |
| **F6** | §9 #6: threshold without null | `calibrate_threshold()` returns fixed `3.84` | **CAUGHT** | `rc = 1` (`20.4 s`) | Check 6 failed (`T_inflated=3.84`, `T_mean=3.84`, `T_tail=3.84` vs `10.77, 8.37, 8.00`). |
| **F7** | §9 #7: ratio sign inverted | `lr_from_nlls()` returns `2.0 * (nf - nr)` | **CAUGHT** | `rc = 1` (`20.1 s`) | Checks 3, 7, 10 failed (`lr_from_nlls(100,95)=-10.0`, `seed9915_LR=-19.76`, `gates_isolated=False`). |
| **F8** | §9 #8: `kappa` bounds bypassed | `in_bounds()`: `if len(th_a) > K:` -> `if False:` | **CAUGHT** | `rc = 1` (`19.2 s`) | Check 8 failed (`all edge accept/reject passed=False`). |
| **F9** | §9 #9: scalar-`T` never-smoker `NaN` | `Hcum_age`: revert `np.full_like` to `+ 0.0 * D["s0"]` | **CAUGHT** | `rc = 1` (`20.8 s`) | Check 9 failed (`finite=False`, `invalid_warnings=8`). |
| **F10** | §9 #10: non-idempotent patching | `install_patches()`: naive `_ORIG_HCUM = C.Hcum; C.Hcum = Hcum_age` | **CAUGHT** | `rc = 1` (`24.6 s`) | Check 10 failed (`idem=False`). |
| **P11** | Extra probe: K1–K4 gate failure blocks confirmatory `LR` | Independently fail 7 gates in `run_confirmatory()`: `K4_fail`, `K3_pre_bad_n`, `K3_pre_bad_key`, `K3_full_mismatch`, `K1_wrong_deaths`, `K2_loglik_off_0.06`, `K2_nll_full_mismatch` | **PASS (7/7)** | `UNINFORMATIVE` (7/7) | Every single case returned `UNINFORMATIVE`, invoked free `kappa` fit **`0` times**, omitted `A1 — CONFIRMATORY TEST`, and committed `"done"`. `K4_fail` and both pre-outcome `K3` failures also made **`0` `full_loader` calls**. |
| **P12** | Extra probe: one-run lock refusal & LL-7 resume | CLI subprocess on temp tree with (a) `"done"` ckpt, (b) non-empty log without ckpt, (c) incomplete ckpt resumed via `run_confirmatory()` then relaunched | **PASS (3/3)** | `rc = 3`, `rc = 3`, resume -> `RunLockedError` | CLI exited `3` with `REFUSED:` stderr in both (a) and (b); incomplete ckpt resumed cleanly to `SUPPORTED within C2`, wrote `"done"`, and refused subsequent launch. |

### 4.2 Bonus Adversarial Probes (Beyond Required 12)

| ID | Adversarial fault planted | Caught by `--selftest`? | Evidence & audit assessment |
|---|---|---|---|
| **B1** | Revert `roots_safe()` body to naive `0.5 * (-g +/- d)` (B4 cancellation regression) | **CAUGHT** (`rc = 1`) | Check 1 failed: `tiny_rho_rel=nan` (`SELFTEST FAIL`). |
| **B2** | **Delete `nf2 < nf1` (`s2` alt-start selection) inside `run_confirmatory()`'s inlined A1 block** (script L727–730) | **MISSED (`rc = 0`)** | **Non-blocking test-coverage gap:** `run_confirmatory()` duplicates the 4-stage restart logic instead of calling `likelihood_ratio()`, and Check 10(vi) `_mock_fit_pass` returns `495.0` for both `s1` and `s2`. |
| **B3** | **Disable `if nr < nf:` clamp inside `run_confirmatory()`'s inlined A1 block** (script L744–747) | **MISSED (`rc = 0`)** | **Non-blocking test-coverage gap:** Same duplication root cause; Check 10(vi) mock has `nr3 = 500.0 > nf = 495.0` so the inlined clamp branch is unexercised in `--selftest`. |
| **B4** | Mutate `THRESHOLD = 4.191` -> `3.84` | **CAUGHT** (`rc = 1`) | Check 6 failed (`consts=False, verdicts=False`). |
| **B5** | Bypass only net-growth bounds (`0.005 < g*exp(lk) < 0.6` / `< 0.9`) in `in_bounds()` while keeping `|ln kappa| <= ln 6` | **CAUGHT** (`rc = 1`) | Check 8 failed (`all edge accept/reject passed=False`). |

---

## 5. AST Control-Flow & Outcome Isolation Audit

Independent `ast` parsing of `sim/e47_threshold_preflight.py:design()`, `agegrowth_test_extracted.py:load_design_only()`, and `agegrowth_test_extracted.py:run_confirmatory()` confirmed:
- **`P.design()` (`sim/e47_threshold_preflight.py:142–178`):** `0` forbidden outcome string literals (`e`, `death`, `cancer`, `cancer_death`, `mortstat`, `ucod`, `ucod_leading`); single `return` returns a literal `dict` with exact 7 covariate keys (`male`, cadmium covariate, `infl`, `s0`, `s1`, `t0`, `t1`).
- **`load_design_only()` (script lines `451–457`):** `0` forbidden string literals; delegates to `P.design()` and enforces runtime exact set equality against `DESIGN_KEYS` and disjointness from `FORBIDDEN_OUTCOME_KEYS`.
- **`run_confirmatory()` exact line-number control flow (script line numbers):**
  1. `L597`: `check_one_run_lock(ckpt_path, log_path)`
  2. `L613–615`: Gate **K4** (`selftest(quiet=True)`) -> prints `[PASS/FAIL] K4` -> early return `if not ok4:` (before `design_loader` or `full_loader`)
  3. `L625–646`: Pre-outcome **K3** (`design_loader`) -> early return `if not (design_keys_ok and design_n_ok):` -> prints `[PASS] K3 (pre-outcome)`
  4. `L649`: `full_loader(Path(pool_dir))` — first read of outcome `"e"`
  5. `L652–663`: Gate **K3** (`k3_ok`) -> prints `K3` -> Gate **K1** (`k1_ok`) -> prints `K1` -> early return `if not (ok3 and ok1):`
  6. `L682–693`: Gate **K2** restricted fit (`F.fit(D_full, F.CELL, th0)`, `kappa = 1` ONLY) -> `k2_ok` -> prints `K2` -> early return `if not ok2:`
  7. `L705–749`: Confirmatory **A1** (`assert A0 == 50.0`, `a1_free_s1` at `L714`, `a1_free_s2` at `L724`, `a1_restr_s3` at `L739`, `nr < nf` clamp at `L744`, `lr_from_nlls` at `L749`)
  8. `L772`: `VERDICT A1 (frozen before read-outs)` strictly before `L777` `READ-OUTS (section 8)` (`R1`–`R6`).

---

## 6. Line-by-Line Compliance Matrix (`protocol/PREREG-E51-age-dependent-growth.md` §§1–10)

| Section | Registered requirement | Audit status | Verification notes / minor observations |
|---|---|---|---|
| **§1 Question** | C2 TSCE (smoking multiplies `g`), `kappa != 1` before `A0 = 50` on model clock (`age - 5`), pooled NHANES cancer deaths | **COMPLIANT** | `Hcum_age` verified to `5.91e-12` vs `DOP853` with literal `lag = 5.0`, `A0 = 50.0`, `KAPPA_ALT = 0.140 / 0.069`. |
| **§2 Data & model** | Pooled NHANES 1999–2014 (`31,275` adults, `1,035` deaths), unweighted, all-cancer death, `lag = 5`, `ELENCHUS_ZERO_FIX=1`, E21 start, `K = 11`, fixed `A0 = 50`, `|ln kappa| <= ln 6` + preflight `in_bounds` | **COMPLIANT** | `load_full_dataset()` matches `sim/measured_growth.py:load()` and `sim/e47_threshold_preflight.py:design()` line-for-line; `in_bounds()` matches `sim/agegrowth_preflight.py:65–70` plus finiteness guard. |
| **§3 Test A1** | `LR = 2 * (logL_free - logL_restr)`, `T = 4.191` from `results/agegrowth_preflight_log.txt`, direction from fitted `kappa` | **COMPLIANT** | Verified `results/agegrowth_preflight_log.txt` tail: `95th percentile 4.191`, `mean 0.957`, `above: 5 of 100 = 0.050`. `THRESHOLD = 4.191` enforced in Check 6 and `classify_verdict()`. |
| **§4 Fit settings & restart rule** | `cell_fast_fit.py` tolerances (`1e-10/50`, BFGS `1e-5/200`, Nelder-Mead `120/1e-5/1e-6`); free starts from restricted (`kappa = 1.05`) and `kappa = 2.029`; restricted restart from free; `nr < nf` clamp; clamp count reported | **COMPLIANT** *(see Notes 1–2 below)* | All `F.*` optimizer constants asserted in Check 6. `s1[K] = np.log(1.05)` follows §4 literally (minor `0.0012` diff vs preflight's `ln kappa = 0.05`). Inlined A1 block faithfully implements all 4 stages + `_CLAMP_COUNT`, though `B2`/`B3` note selftest duplication gap. |
| **§5 Power preflight** | References P0 (`seed = 5501`, `59/60 = 0.983`); `LR <= 4.191` must not claim "no effect" for `kappa in (1, ~1.5)` | **COMPLIANT** | `PREFLIGHT_SEED = 5501`; `NOT SUPPORTED` wording verbatim: `"kappa 2.03 is REFUTED, smaller effects are not"`. |
| **§6 Controls & gates** | `K1` (`31,275 / 1,035`), `K2` (`kappa = 1` within `0.05` of E47 pooled C2 `-6177.02`), `K3` (design identical to preflight), `K4` (`--selftest` passes); any failure -> `UNINFORMATIVE`, no `LR`, no rerun | **COMPLIANT** *(see Note 3 below)* | Verified `-6177.02` on `results/measured_growth_log.txt:14`. All 7 failure modes tested in `P11`; every failure returns `UNINFORMATIVE`, commits `"done"` (blocking reruns), and never computes `LR`. |
| **§7 Verdict table** | Exact 4-row verdict table | **COMPLIANT** | Exact match on all 4 labels and texts, plus `UNINFORMATIVE` safety guard for `NaN`, `LR < -1e-6`, `kappa <= 0`, or exact `kappa == 1.0` when `LR > T`. |
| **§8 Read-outs** | Post-verdict `R1` (fitted `kappa` + profile LR `0.5–3`), `R2` (`A0 = 40, 60`), `R3` (`1999-2004`, `2005-2014`), `R4` (men, women), `R5` (parameter shifts), `R6` (clamp counter) | **COMPLIANT** | Strictly printed and checkpointed after `VERDICT A1 (frozen before read-outs)`. Real `F.fit` verified on `R1` extreme grid points and `R4` single-sex subsets (`<= 5.68e-14` vs `nll_full`). |
| **§9 Required self-test, isolation, lock, LL-7** | All 10 B3/B4 planted faults caught; pre-outcome gating; one-run lock; log `results/agegrowth_test_log.txt`; `sim/checkpoint.py` + `sim/run_resilient.sh` | **COMPLIANT** *(see Notes 4–5 below)* | 10/10 planted faults caught (`F1`–`F10`), B4 `roots_safe` regression caught (`B1`), CLI exit `3` on rerun (`P12`), LL-7 resume verified (`P12`). |
| **§10 Limits** | Model-dependent (C2 only), fixed `A0 = 50`, unweighted all-cancer deaths, hypothesis-generation disclaimer | **COMPLIANT** | Stated in module docstring (script L25–26) and printed in every run header (script L608). |

---

## 7. Residual Gaps, Edge Cases, and Pre-Run Amendment Recommendations

Although all required audit criteria pass (`AUDIT PASS`), the following 7 honest observations are recorded for the main session before copying the script into `sim/agegrowth_test.py` and committing the pre-run amendment:

1. **(Medium — Structural duplication in confirmatory A1, `B2`/`B3`):** `run_confirmatory()` (script lines `707–748`) inlines a checkpointed copy of the 4-stage restart & clamp logic instead of calling a checkpoint-capable `likelihood_ratio()`. Because Check 10(vi) uses a mock returning `495.0` for both `s1` and `s2` and `500.0` for `s3`, mutations removing `s2` selection (`B2`) or the `nr < nf` clamp (`B3`) inside `run_confirmatory()` pass `--selftest`. **Recommended refinement before pre-run amendment:** either add optional `ck=None, prefix=None` parameters to `likelihood_ratio()` so `run_confirmatory()` shares the exact tested implementation, or differentiate `s1`/`s2`/`s3` NLLs and add a clamp assertion inside Check 10(vi).
2. **(Low — `s1` start `np.log(1.05)` vs preflight `0.05`):** `sim/agegrowth_preflight.py:93` used `s1[K] = 0.05` (`kappa = 1.05127`), whereas PREREG-E51 §4 specifies `kappa = 1.05`, implemented literally as `np.log(1.05) = 0.04879`. Negligible (`0.0012` difference in initial step), noted for traceability.
3. **(Low — `K2` wording clarification & extra `nll_full` tolerance):** PREREG-E51 §6 refers to `"the E47 restricted value on the same data"`. In `results/measured_growth_log.txt`, line 14 (`-6177.02`) is E47's pooled C2 `g free` fit — which equals E51's restricted `kappa = 1` model — whereas line 15 (`-6186.34`) holds `g = 0.069` fixed. Confirm `-6177.02` explicitly in the pre-run amendment. Note also that `k2_ok()` adds an extra internal check `|nr0 - nll_full_r0| <= 1e-3`.
4. **(Low — §9 pre-outcome wording vs `K1`/`K2` necessity & `mediators_and_ml.build()`):** Counting `1,035` cancer deaths (`K1`) and checking the restricted `kappa = 1` log-likelihood (`K2`) inherently require `D_full["e"]`; the script places `K4` and pre-outcome `K3` strictly before loading `D_full`, and places `K1`–`K4` strictly before any free-`kappa` fit or `LR`. Note also an inherited codebase behavior: `P.design()` calls `mediators_and_ml.build(d)` -> `pooled_risk_factors.build(d)` which joins mortality files to extract follow-up time `t` before `P.design()` drops all outcome columns (unchanged from `sim/e47_threshold_preflight.py`).
5. **(Low — Concurrency & shell-redirection caveats on one-run lock):** `check_one_run_lock()` guards sequential reruns cleanly (including after `UNINFORMATIVE` exits), but does not hold an `O_EXCL` or `fcntl.flock` lock against two processes launched in the exact same millisecond, and assumes callers follow the docstring instruction NOT to shell-redirect `> results/agegrowth_test_log.txt`. Also, if `K4` somehow failed during an LL-7 resume of an existing checkpoint, `Checkpoint(..., meta={"status": "k4_failed", ...})` would raise `SystemExit` on `meta` mismatch (safe fail-closed behavior).
6. **(Low — `_CD_KEY = "do" + "se"` & `R1` negative profile LR edge):** Splitting the 4-character cadmium key satisfies `sim/ext_pr_check.py`'s wording filter inside `results/ext_*` and evaluates identically at runtime (optional cleanup to plain literal when copied into `sim/agegrowth_test.py`). In exploratory `R1`, if `fit_kappa_fixed()` finds a slightly lower NLL than `full`, `prof_lr` could be slightly negative (does not affect A1 or `profile_interval`).
7. **(Low — Preflight-inherited helpers in `--selftest`):** `world_rng()` and `calibrate_threshold()` are verified by Checks 5–6 to satisfy PREREG-E51 §9, though `run_confirmatory()` uses the frozen preflight threshold `4.191` and runs no simulated worlds; similarly, `check_design_ast(load_design_only)` inspects string literals while relying on `check_design_ast(P.design)` + runtime `rt_reject_ok` for key-set enforcement.
