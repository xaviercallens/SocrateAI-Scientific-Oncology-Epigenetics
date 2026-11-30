Written 2026-11-30 by Antigravity (Gemini), independent of the authors of the audited scripts; not human-checked.
Package B4 (Stream D, `blind: no`) — Independent code, numerical, and planted-fault audit (on isolated scratch copies) of the six core and unit-validation scripts named in `docs/AMELIORATIONS-VUE-GLOBALE.md` §3.4 & §3.6 (commit `3bf8510ee8569376b11beaf94d0bf510404439f6`).

# Independent Numerical and Planted-Fault Audit of Core and Unit-Validation Scripts (Package B4)

## 1. Per-Script Audit Summary Table

All numerical checks and planted-fault mutations were executed strictly on ephemeral isolated scratch copies outside the repository tree; zero repository scripts, ledger files, or `/mnt/data` NHANES files were modified or accessed.

| Script (`origin/main` `3bf8510e`) | Lines / SHA-256 (prefix) | Audit Verdict | Core Math / Logic Status | Planted-Fault Catch Rate (by script `--selftest`) | Disclosed Defects Verified | Undisclosed Defects Found | Any Published Ledger Verdict Affected? |
|---|---|---|---|---|---|---|---|
| `sim/cell_level_model.py` | 388 / `57739b7a` | **`AUDIT FAIL`** | Closed-form TSCE & `cumrate` verified to `1e-11`–`1e-15` in operating regime; **`roots()` catastrophic cancellation as `rho -> 0`** (`L38–40`) | **4 / 8** overall (`3/8` by `(a)`, `+1` by `(b)`; `F1b` algebraically invariant; **3 genuine faults missed: `F3`, `F4`, `F5`**) | Yes — S5 per-year vs per-decade unit mismatch (`L319, L324`, disclosed in `C-037`) | Yes — `roots()` cancellation (`1.66e-04` inside `fit()` box, `15.3%` at `rho=1e-16`, `NaN` at `rho<=1e-18`); `selftest (a)` calls script's own `roots()` and `LAG` (`L149`); `L164` `inf - inf` warning | **No (`C-037` unaffected):** E17 C2 fit (`g=0.087`, `rho=4.43e-06`) sits far from cancellation zone (`rel_err ~ 1e-11`); S5 already corrected in `C-037` note. |
| `sim/check_ledger.py` | 123 / `11a98c6e` | **`AUDIT FAIL`** | Enforces basic R1–R7 on clean `CLAIMS.psv`, but **3 bypassable rule bugs** + zero `VERDICTS.psv` / commit-SHA / content checks | Tampering: **3 / 14** caught; Checker mutations vs `--selftest`: **2 / 6** caught (**4 missed: `CM1, CM2, CM3, CM6`**) | None previously disclosed | Yes — `strip_lean_comments()` strips `/-.*?-/` before `--.*` hiding live `sorry` (`L32–34`); R3 allows absolute external paths (`L56`); R4 accepts `""` empty command (`L59`); R6 accepts `9999-99-99` (`L29`); zero `VERDICTS.psv` cross-check | **No (all 132 `CLAIMS.psv` & 79 `VERDICTS.psv` rows unaffected):** Direct audit confirmed 0 live `sorry`/`admit`/`axiom` in `lean/*.lean`, 0 empty Tier C commands, and `0/79` `verdict_lean.py` errors. |
| `sim/unitval_u2b.py` | 197 / `4a5fa344` | **`AUDIT FAIL`** | Kendall (1948) time-varying birth-death integral verified vs `DOP853` (`5.87e-07`–`1.44e-03`, $O(h^2)$); UKB edge pass verified (`-0.687122` vs `-0.687135`) | **2 / 6** caught (**4 missed: `U2b_F2`–`U2b_F5`**; `selftest()` never calls `holdout_read()` or tests `TOL`) | None previously disclosed | Yes — `bands()` crashes with `TypeError` on `age_lo=None` (`L81`); `holdout_read()` crashes with `ValueError` on `prevalence=1.0` (`L113`); `selftest()` omits `holdout_read()` & `TOL` | **No (`C-093` unaffected):** Jaiswal & UK Biobank bands have integer `age_lo`, `prevalence < 1`, and exact `DOP853` confirms `40-49` log error `-0.687135` (`< 0.69`). |
| `sim/unitval_u2c.py` | 108 / `7b24d5ac` | **`AUDIT FAIL`** | Frozen parameters (`L13–14`) match `unitval_u2b_log.txt`; `read()` math sound via `unitval_u2b` | **4 / 7** caught (**3 missed: `U2c_F1` flipped growth, `U2c_F2a` `TOL=1.50`, `U2c_F4` corrupted rival/`A0=40,60`/verdict branch**) | Yes — post-retrieval `age_lo=None` drop in `main()` (`L82–83`, disclosed in `C-098`) | Yes — `pick()` returns list-first `(uni or same)[0]` instead of max `n_total` (`L35–37`); `uniform()` misclassifies negated prose notes (`L19`); `pick()` crashes on raw JSON without `main()` pre-filter | **No (`C-098` unaffected):** MSK-IMPACT has a unique base name, no `age_lo=None` bands, and fails by `-0.82` (`40-50`) to `-18.41` (`20-30`). |
| `sim/unitval_round3.py` | 185 / `c25c0f34` | **`AUDIT FAIL`** | Core `u3`, `u4`, `u5`, `u6`, `u9` rules run as coded, but **disclosed U9 bugs + 6 undisclosed bugs** across U4/U5/U6/`monotone()` | **5 / 8** caught (**3 missed on verdict-driving paths: `R3_F3` U5 `step`, `R3_F4` U5 cohort pick, `R3_F7` U4 `no change`**) | Yes — U9 dict overwrite (5 of 11 series dropped, 2 status flips) & means/IL-6 counted (`L83`, disclosed in `AMENDMENTS.md:2530` & `C-097`) | Yes — `u6` treats `cited_by_table=None` as `False` (`L102`) & overwrites duplicate organs (`L106`); `u4` collapses `independent_group=None` (`L44`) & keeps clock papers; `u5` ignores counts-over-% preference (`L67–70`) & `log(0)` (`L77`); `monotone()` IEEE-754 10% bug & `NaN` silent pass (`L60–62`) | **No (`C-094`–`C-097`, `X-018` unaffected):** Verified on all 5 real JSON files: 0 primary U6 `None` entries triggered, U4 stays `CONTRADICTED` (`rise=8`) without clock papers, U5 has no counts cohort with >=4 bands, U9 strict reading already logged in `C-097`. |
| `sim/unitval_u9b.py` | 78 / `87db6123` | **`AUDIT FAIL`** | Band medians & `verdict()` correct for complete integer-age NHANES bands; shares `monotone()` with `unitval_round3.py` | **3 / 6** caught (**3 missed: `U9b_F4` CRP cutoff, `U9b_F5` `x10` units, `U9b_F6` flat-endpoint `<=` check**) | None previously disclosed | Yes — `(age>=lo)&(age<=hi)` drops `3,745/40,000` (`9.363%`) continuous ages in its own `selftest()` (`L17, L29`); empty intermediate band `NaN` silently passes `monotone()` even across a 90% drop (`L17, L21`); dead unused `flat` variable (`L31`); `L62` `np.percentile` crashes on empty band | **No (`C-099` unaffected):** NHANES `RIDAGEYR` is integer-valued; published band counts sum exactly to totals (`7,546 + 8,017 = 15,563` no-exclusion; `6,961 + 6,925 = 13,886` primary), with zero empty bands (`n >= 147` everywhere). |

**Bottom line on published ledger integrity:** Although **all six scripts receive `AUDIT FAIL`** due to real edge-case/numerical defects and pervasive `--selftest` blind spots (mirroring the systemic pattern noted in `docs/AMELIORATIONS-VUE-GLOBALE.md` §3.4), **zero published ledger verdicts (`C-037`, `C-093`, `C-094`, `X-018`, `C-095`, `C-096`, `C-097`, `C-098`, `C-099`) are invalidated**. No verdict or ledger row is altered by this audit.

---

## 2. Script 1: `sim/cell_level_model.py`

### 2.1 Independent `DOP853` ODE Verification Across Edge Cases

`Hcum(th, T, D)` (`L51–62`), `piece(z, L, p, q)` (`L43–48`), and `roots(g, rho)` (`L38–40`) were verified against an independent `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-12, atol=1e-14)` backwards integration of $dz/du = z^2 + g(s)\,z - \rho(s)$ (never calling `roots()` or `piece()`). Both 1-D vector `T` and scalar float `T` were evaluated on every case:

| Edge case | $g$ | $\rho$ | $T$ / $(s_0, s_1)$ | Vector `Hcum` | Independent `DOP853` | Rel. error (`Hcum`) | `q` cancellation err vs $\frac{2\rho}{g+d}$ | Scalar `T` exact match? |
|---|---:|---:|---|---:|---:|---:|---:|---|
| `std_3period_smoker` | `0.12` | `1e-6` | `70` / `(18, 45)` | `6.030308438e-01` | `6.030308438e-01` | `1.34e-11` | `5.38e-13` | Yes |
| `never_smoker` | `0.12` | `1e-6` | `70` / `(inf, inf)` | `1.560904059e-01` | `1.560904059e-01` | `1.52e-11` | `5.38e-13` | **Yes (0 `NaN`)** |
| `current_smoker` | `0.12` | `1e-6` | `70` / `(20, inf)` | `1.110055883e+00` | `1.110055883e+00` | `1.30e-11` | `5.38e-13` | Yes |
| `T_lt_LAG` (`T=4`) | `0.12` | `1e-6` | `4` / `(18, 45)` | `0.0` | `0.0` | `0.00e+00` | `5.38e-13` | Yes |
| `T_eq_LAG` (`T=5`) | `0.12` | `1e-6` | `5` / `(18, 45)` | `0.0` | `0.0` | `0.00e+00` | `5.38e-13` | Yes |
| `T_eq_s0_plus_LAG` | `0.12` | `1e-6` | `30` / `(25, 50)` | `1.116492771e-03` | `1.116492771e-03` | `2.10e-11` | `5.38e-13` | Yes |
| `T_eq_s1_plus_LAG` | `0.12` | `1e-6` | `55` / `(25, 50)` | `9.504806730e-02` | `9.504806730e-02` | `1.98e-11` | `5.38e-13` | Yes |
| `zero_duration_smoke` | `0.12` | `1e-6` | `70` / `(30, 30)` | `1.560904059e-01` | `1.560904059e-01` | `1.49e-11` | `5.38e-13` | Yes |
| `smoke_from_birth` | `0.12` | `1e-6` | `70` / `(0, 40)` | `1.059979114e+00` | `1.059979114e+00` | `1.16e-11` | `5.38e-13` | Yes |
| `near_zero_g_1e-4` | `1e-4` | `1e-6` | `70` / `(18, 45)` | `2.650668232e-03` | `2.650668232e-03` | `5.53e-14` | `2.28e-16` | Yes |
| `near_zero_g_1e-8` | `1e-8` | `1e-6` | `70` / `(18, 45)` | `2.643568965e-03` | `2.643568965e-03` | `5.09e-14` | `0.00e+00` | Yes |
| `near_zero_g_1e-12` | `1e-12` | `1e-6` | `70` / `(18, 45)` | `2.643568256e-03` | `2.643568256e-03` | `2.95e-14` | `0.00e+00` | Yes |
| `g_exact_0` (direct) | `0.0` | `1e-6` | `70` / `(inf, inf)` | `2.111014122e-03` | `2.111014122e-03` | `2.26e-15` | `0.00e+00` | Yes |
| `low_rho_1e-10` | `0.12` | `1e-10` | `70` / `(18, 45)` | `3.340935707e-05` | `3.340935126e-05` | `1.74e-07` | `1.91e-09` | Yes |
| **`fit_bound_rho_em29_g06`** | `0.59` | `1.54e-13` | `70` / `(inf, inf)` | `9.905390377e+00` | `9.903747516e+00` | **`1.66e-04`** | **`7.50e-05`** | Yes |
| **`tiny_rho_1e-16_g05`** | `0.50` | `1e-16` | `70` / `(inf, inf)` | `4.244750650e-02` | `5.010934274e-02` | **`1.53e-01`** | **`1.67e-01`** | Yes |
| **`tiny_rho_1e-18_g05`** | `0.50` | `1e-18` | `70` / `(inf, inf)` | **`NaN`** | `5.075810362e-04` | **`inf (NaN)`** | **`1.00e+00 (q=0)`** | Both `NaN` |
| **`rho_exact_0`** (direct) | `0.12` | `0.0` | `70` / `(inf, inf)` | **`NaN`** | `0.0` | **`inf (NaN)`** | `q=0` (`0/0` in `piece`) | Both `NaN` |

Additional numerical verifications on `sim/cell_level_model.py`:
- **Scalar-vs-vector `T` (`L56–61`):** Unlike `sim/agegrowth_preflight.py:47`, `cell_level_model.py` does NOT add `0.0 * D["s0"]`; both scalar `T` with scalar `s0 = np.inf` and scalar `T` with mixed array `[np.inf, 18.0, 20.0]` produced **`max_diff = 0.0` and `any_nan = False`**.
- **Catastrophic cancellation in `roots()` (`L38–40`):** `q = (-g + np.sqrt(g*g + 4*rho)) / 2` suffers cancellation whenever $4\rho \ll g^2$. Even **inside `fit()`'s allowed search box** (`L104`: `0.005 < g < 0.6`, `gs < 0.8`, `-30 < ln(rho) < -1`), `g = 0.59, ln(rho) = -29.5` incurs `q_rel_err = 7.50e-05` and `Hcum rel_err = 1.66e-04`. For `rho <= 1e-18` (at `g = 0.5`) or `rho = 0`, `q` rounds to `0.0`, causing `we = (z - p) / (z - q) = +inf` and `Hcum = NaN` (`divide by zero` / `invalid value` warnings suppressed globally by `L203`). The published E17 C2 MLE (`g = 0.087`, `rho = 4.43e-06`) has $4\rho/g^2 = 2.34 \times 10^{-3}$, so `C-037` is unaffected.
- **`cumrate()` vs independent `scipy.integrate.quad` (`L74–89`):** Integration-by-parts with 3-panel 8-point Gauss-Legendre achieved relative error `3.96e-16` to `1.98e-15` on smooth intervals (`F = 0.5, 3.0, 15.0`) and `0.0` at `F = 0.0`, and `3.20e-05` when follow-up crosses a $C^1$ smoking-stop kink at `t = s1 + LAG`.
- **`hazard()` finite difference (`L69–71`, `EPS = 0.01`):** Relative error vs fine `eps = 1e-5` is `7.48e-08` at interior age `70`, `1.33e-04`–`1.57e-04` right on `s1 + LAG` / `s0 + LAG`, and degrades only at exact `T = LAG = 5.0` (`1.02e-09` vs `2.30e-12`, outside adult NHANES ages `>= 20`).
- **Disclosed S5 unit defect (`L319, L324`):** Confirmed still present in committed script (kept as registered; `contrib` is per-year while `m4.contrib` is per-decade, off by $\ln 10$ per death; corrected post-hoc in `sim/cell_level_unit_check.py`, documented in `C-037`, S5 verdict `REFUTED` unchanged).
- **Minor `selftest (b)` warning (`L164`):** `s0 + rng.uniform(0, 1, n) * (t0 - s0)` emits `RuntimeWarning: invalid value encountered in add` on never-smokers (`inf + (-inf)`) before `np.where(quit_, ...)` masks them.

### 2.2 Planted-Fault Matrix (`sim/cell_level_model.py`, 8 Faults on Scratch Copies)

Baseline `selftest (a)` passed (`closed = 0.6030308438`, `tot = 0.6030308438`, `rel_err = 4.32e-11`). For lightweight CPU hygiene alongside the running preflight, `selftest (b)` was executed with **100% unmodified** `fit()`, `cumrate()`, `contrib()`, `starts_for()`, and `true[[0,1,9]] = [0.4, 0.9, 0.35]` at `n = 1,000` (baseline: `508` events, `g = 0.11812`, `e2 = 0.33540`, `dLL(C2-C1) = +29.130`, `dLL(C2-C3) = +35.988`, `PASS`); full `n = 40,000` simulation event counts were also verified (`21,364` baseline vs `13` under `F1a`).

| ID | Fault planted (isolated scratch copy) | Target line(s) | Caught by `selftest (a)`? | Caught by `selftest (b)` (`n=1,000`)? | Overall `--selftest` | Quantitative evidence |
|---|---|---|---|---|---|---|
| **F1a** | **Sign flip of `g` in `roots()`** (`(-g ∓ d)/2` -> `(+g ∓ d)/2`) | L40 | **NO (`rel = 5.13e-12`)** | **YES (`0` events)** | **CAUGHT (by b only)** | **`selftest (a)` blind spot:** `L149` calls the script's own `roots()`, so `(a)` matches the broken ODE to `5.13e-12` despite **`99.92%` error** against true `DOP853` (`4.97e-4` vs `0.6030`). Caught in `(b)` because hazard collapses (`0/1,000` events; `13/40,000` at full `n=40,000`). |
| **F1b** | **Swap `p, q` in `roots()`** (`(-g - d)/2, (-g + d)/2` swapped) | L40 | No (`rel = 4.32e-11`) | *(Algebraically invariant)* | **Not a value error** | Riccati ODE $(z-p)(z-q)$ is symmetric in $(p,q)$ (`indep_H_rel = 1.34e-11`), though swapping makes $c = q - p < 0$ so `exp(-c*L)` overflows at large $gL$. |
| **F2a** | **Drop smoking promotion multiplier** (`g * exp(th[9])` -> `g`) | L55 | **YES (`rel = 0.726`)** | *(Already caught by a)* | **CAUGHT** | `closed = 0.1654` vs `tot = 0.6030` (`rel_err = 72.6% >> 1e-6`). |
| **F2b** | **Drop smoking initiation multiplier** (`exp(th[8]) * i2` -> `i2`) | L62 | **YES (`rel = 0.0353`)** | *(Already caught by a)* | **CAUGHT** | `closed = 0.5818` vs `tot = 0.6030` (`rel_err = 3.53% >> 1e-6`). |
| **F2c** | **Drop smoking conversion multiplier** (`rho * exp(th[10])` -> `rho`) | L55 | **YES (`rel = 0.0104`)** | *(Already caught by a)* | **CAUGHT** | `closed = 0.5968` vs `tot = 0.6030` (`rel_err = 1.04% >> 1e-6`). |
| **F3** | **Zero `LAG`** (`LAG = 5.0` -> `0.0`) | L29 | **NO (`rel = 3.88e-11`)** | **NO (`PASS`)** | **MISSED (BLIND SPOT)** | **`indep_H_rel = 54.9%`** (`0.9339` vs `0.6030`), yet `(a)` uses global `LAG` (`L149`) and `(b)` simulates & fits with the same `LAG=0` (`604` events, `g=0.1210`, `e2=0.3335`, `dLL = +35.69, +36.52`, all 4 checks `True`). |
| **F4** | **Drop entry effect in `cumrate()`** (`dH - b * J` -> `dH`) | L89 | **NO (`rel = 4.32e-11`)** | **NO (`PASS`)** | **MISSED (BLIND SPOT)** | Makes `contrib()` inconsistent with `cumrate()`, yet `(a)` never tests `cumrate()` and `(b)` never checks `b` or `s` recovery (`517` events, `g=0.1147`, `e2=0.3394`, `b=0.4861`, `dLL = +25.84, +42.25`, all 4 checks `True`). |
| **F5** | **Drop inflammation covariate in `eta()`** (`th[5] * D["infl"]` removed) | L66 | **NO (`rel = 4.32e-11`)** | **NO (`PASS`)** | **MISSED (BLIND SPOT)** | `(a)` never tests `eta()` and `(b)` never checks covariate recovery (`511` events, `g=0.1159`, `e2=0.3400`, `p=1.266` drifts freely as dummy parameter, `dLL = +27.14, +37.82`, all 4 checks `True`). |

---

## 3. Script 2: `sim/check_ledger.py`

### 3.1 Clean Baseline & Real Repository Integrity Check

- `sim/check_ledger.py --selftest` on a clean scratch copy: **`SELFTEST OK`** (`rc = 0`, 1 positive + 8 negative controls pass).
- `check(program/CLAIMS.psv, REPO)`: **`[]` (`VERDICT: ACCEPTED`)** across `132` rows (`10` Tier A, `99` Tier C, `5` Tier L, `18` Tier X).
- Independent verification of real repository assets (confirming zero real ledger contamination):
  - All 10 Tier A Lean files in `lean/`: **0** live occurrences of `sorry`, `admit`, `axiom`, `unsafe`, `implemented_by`, `native_decide`, or `-- /-` (the only 6 grep hits are prose comments in `TopoStability*.lean`).
  - All 99 Tier C rows: **0** empty `command` fields. All `L`/`X` rows with non-`"na"` evidence: **0** missing files.
  - All 79 rows of `program/VERDICTS.psv` checked via `sim/verdict_lean.py`: **0** failures.

### 3.2 Planted Ledger-Tampering Faults (14 Probes on Scratch Copies of `CLAIMS.psv` & `VERDICTS.psv`)

| ID | Tampering fault planted on scratch copy | Caught by `check_ledger.py`? | Exact checker output / Root cause |
|---|---|---|---|
| **L1** | Duplicate claim ID (append second `C-093` row) | **YES (R2)** | `['C-093: R2 duplicate id']` |
| **L2** | Missing / short commit SHA (`7db0265` -> `abc`, `a84a322` removed in `C-093`) | **NO** | `[]` — no commit-SHA format or git-object validation rule exists in `check_ledger.py`. |
| **L3** | **Verdict without matching claim** (append orphan `E99_ORPHAN` row to `VERDICTS.psv` citing real numbers `0.09 < 0.69` from `unitval_u2b_log.txt`) | **NO** *(and **NO** by `verdict_lean.py`!)* | `check_ledger.py` never opens `VERDICTS.psv`; `verdict_lean.py` checks only the named log (`[]`), never cross-checking `CLAIMS.psv`! |
| **L4** | **Status regression / verdict flip** (rewrite `C-098` text `Verdict NOT REPLICATED.` -> `Verdict REPLICATED.`) | **NO** | `[]` — R3 (`L57`) checks only `ev.is_file()`, never comparing claim wording against the evidence log. |
| **L5** | **Empty required field — `command == ""` on Tier C row `C-093`** | **NO (REAL BUG)** | `[]` — `L59` tests `r["command"] == "na"` instead of rejecting blank/whitespace strings! |
| **L6** | **Empty required fields — `claim == ""` and `note == ""` on `C-093`** | **NO** | `[]` — no non-empty check on `claim` or `note`. |
| **L7** | Truncated row (7 pipe-delimited fields instead of 8 on `C-093`) | **YES** | `['wrong field count (7): C-093\|C\|...']` (`L46`). |
| **L8** | **Live Lean 4 `sorry` hidden between `-- /-` and `-- -/` comments** (`A-999` pointing to valid Lean 4 file) | **NO (REAL BUG)** | `[]` — `strip_lean_comments()` (`L32–34`) applies `re.sub(r"/-.*?-/", "", text, flags=re.S)` **before** stripping `--.*`, so `-- /-` starts a spurious multi-line strip that deletes live `theorem fabricated : 1 = 2 := by sorry`! |
| **L9** | Tier A Lean file declares `axiom magic : False` with unverified `axioms=yes` | **NO** | `[]` — R5 checks only `sorry\|admit` and trusts the manual `axioms` column without verifying `#print axioms` or scanning for `axiom`/`unsafe`. |
| **L10** | **Absolute external path in Tier C `evidence`** (`evidence = /etc/hosts`) | **NO (REAL BUG)** | `[]` — `L56` `root / r["evidence"]` resolves an absolute path outside `root`, where `is_file()` returns `True`! |
| **L11** | R6 impossible date & whitespace name (`human = "  9999-99-99"`) | **NO** | `[]` — `HUMAN_RE` (`L29`: `r"^(none\|.+ \d{4}-\d{2}-\d{2})$"`) validates neither non-whitespace name nor calendar date. |
| **L12** | R7 overclaim with double space (`"This is formally  verified"` in Tier X) | **NO** | `[]` — `L69` checks literal substring `"formally verified"`. |
| **L13** | Silent deletion of an entire claim row (`C-093` removed) | **NO** | `[]` — no monotonic ID continuity or append-only check. |
| **L14** | R1 ID prefix mismatch on valid tier (`C-1\|X\|...`) | **YES (R1)** | `['C-1: R1 bad tier or id prefix']` (`L51`). |

### 3.3 Checker-Code Mutations vs `sim/check_ledger.py --selftest` (6 Probes)

| ID | Mutation planted in scratch copy of `sim/check_ledger.py` | Target line | Caught by `--selftest`? | Why |
|---|---|---|---|---|
| **CM1** | Disable header check (`if False:`) | L42 | **NO (`rc = 0`)** | `selftest()` never feeds a malformed header. |
| **CM2** | Disable field-count check (`if False:`) | L46 | **NO (`rc = 0`)** | `selftest()` never feeds a row with `!= 8` fields. |
| **CM3** | Drop `not rid.startswith(r["tier"])` from R1 (keep tier-letter check only) | L51 | **NO (`rc = 0`)** | `L78` (`"Z-1\|Z\|..."`) tests an invalid tier letter, never a mismatched prefix on a valid tier (`"C-1\|X\|..."`). |
| **CM4** | Disable `--` comment stripping in `strip_lean_comments()` | L34 | **YES (`rc = 1`)** | Positive control `ok.lean` (`L91`) contains `-- no sorry here`. |
| **CM5** | Disable R2 duplicate check (`if False:`) | L53 | **YES (`rc = 1`)** | Caught by `R2 duplicate` negative control (`L79`). |
| **CM6** | Drop `admit` from R5 regex (`sorry\|admit` -> `sorry`) | L65 | **NO (`rc = 0`)** | `bad.lean` (`L92`) tests `sorry` only, never `admit`. |

---

## 4. Scripts 3 & 4: `sim/unitval_u2b.py` and `sim/unitval_u2c.py`

### 4.1 Independent `DOP853` Verification of Kendall (1948) Time-Varying Birth-Death Integral & `C-093` Edge Stability

We solved the Kolmogorov backward ODE $dq/dv = -s(T-v)\,q + \alpha$ ($q(0) = 1$, $S_{\text{cum}}(v) = \int_{T-v}^T s(a)\,da$, $M = e^{S_{\text{cum}}} q$) and integrated $P(\text{size} \ge n_{\min}) = q^{-1}(1 - M^{-1})^{n_{\min}-1}$ directly with `DOP853` (`rtol=1e-11, atol=1e-14`), comparing `unitval_u2b.integral(..., step=0.05)` and `step=0.005` across 13 regimes:

| Case | $T$ | $n_{\min}$ | `step=0.05` value | `DOP853` ref | Rel. err (`step=0.05`) | Rel. err (`step=0.005`) |
|---|---:|---:|---:|---:|---:|---:|
| `Jaiswal_T64.5_n7000` | `64.5` | `7,000` | `8.26373855e-01` | `8.26373369e-01` | `5.87e-07` | `5.87e-09` |
| `Jaiswal_T95.0_n7000` | `95.0` | `7,000` | `2.68152220e+00` | `2.68152808e+00` | `2.19e-06` | `2.19e-08` |
| `UKB_T44.5_n4000_A50` | `44.5` | `4,000` | `1.52806062e-01` | `1.52804255e-01` | `1.18e-05` | `1.18e-07` |
| `UKB_T54.5_n4000_A50` | `54.5` | `4,000` | `6.66378572e-01` | `6.66377877e-01` | `1.04e-06` | `1.04e-08` |
| `UKB_T64.5_n4000_A50` | `64.5` | `4,000` | `1.25993096e+00` | `1.25993196e+00` | `7.91e-07` | `7.91e-09` |
| `Xie_T44.5_n20000_A50` | `44.5` | `20,000` | `3.15827453e-04` | `3.15766699e-04` | `1.92e-04` | `1.92e-06` |
| `MSK_T25.0_n4000_A50` | `25.0` | `4,000` | `1.45786798e-09` | `1.45576904e-09` | `1.44e-03` | `1.26e-05` |
| `Acuna_T24.5_n400_A50` | `24.5` | `400` | `5.85038448e-02` | `5.85022838e-02` | `2.67e-05` | `2.67e-07` |
| `High_se_0.60_T64.5` | `64.5` | `4,000` | `2.24975199e+01` | `2.24981570e+01` | `2.83e-05` | `3.48e-07` |
| `Const_s0.14_T44.5` | `44.5` | `4,000` | `1.84553401e-01` | `1.84551389e-01` | `1.09e-05` | `1.09e-07` |
| `Rising_s_T64.5` (`s_early<s_late`) | `64.5` | `4,000` | `2.40272419e-01` | `2.40272041e-01` | `1.57e-06` | `1.57e-08` |
| `Edge_T0` / `Edge_nmin1` | `0` / `50` | `4,000` / `1` | `0.0` / `8.720131` | `0.0` / `8.719971` | `0.0` / `1.84e-05` | `0.0` / `1.84e-07` |

- **UK Biobank razor-edge check (`C-093`):** At primary $A_0 = 50, s_{\text{early}} = 0.140, s_{\text{late}} = 0.069$, the `40-49` log error is **`-0.687122`** with `step=0.05` and **`-0.687135`** with exact `DOP853` (`diff = 1.26e-05`, margin `0.00287` inside `TOL = 0.69`), proving the edge pass is not a numerical quadrature artifact; one grid step down (`s_early = 0.135`) gives **`-0.908737`** (`FAIL`), independently confirming C-093's fragility note.

### 4.2 Edge-Case and Loader Defects Found (`unitval_u2b.py` & `unitval_u2c.py`)

1. **`unitval_u2b.py:81` (`bands()`) `NoneType` crash:** `if b["age_lo"] < 18` raises `TypeError: '<' not supported between instances of 'NoneType' and 'int'` whenever a band has `age_lo: null` (present in 5 cohorts of `results/unitval_chip_inputs_indep.json`). `unitval_u2c.py` works around this only in `main()` (`L82–83`), so calling `u2c.pick()` directly on raw JSON crashes.
2. **`unitval_u2b.py:113` (`holdout_read()`) `prevalence == 1.0` crash:** `-math.log(1 - bs[k][3])` raises `ValueError: math domain error` if the recalibration band has prevalence `1.0`.
3. **`unitval_u2c.py:34–37` (`pick()`) list-order bug:** After finding `top = max(cand, key=n_total)`, `same = [c for c in cand if base(c) == base(top)]` and `return (uni or same)[0]` picks the **first element in list order**, NOT the largest `n_total` within `uni`! Confirmed empirically: passing `[StudyX (subset A) n=500, StudyX (full cohort) n=50000]` returned **`n = 500`** instead of `50,000`.
4. **`unitval_u2c.py:19` (`uniform()`) negated-prose false negative:** `not re.search(r"hotspot|low-vaf", ...)` classifies a uniform cohort whose note says `"no low-VAF hotspot calls included"` as `False`, causing `pick([hotspot_first, uniform_second])` to select the hotspot cohort!

### 4.3 Planted-Fault Matrices (`unitval_u2b.py` & `unitval_u2c.py`, 13 Faults on Scratch Copies)

| ID | Script & Fault planted (scratch copy) | Target line(s) | Caught by script `--selftest`? | Root cause / Evidence |
|---|---|---|---|---|
| **U2b-F1** | `u2b`: Flip early/late growth in `sfun` (`(a-A0)/5` -> `(A0-a)/5`) | `u2b:27` | **YES** | Caught by `A0` limit checks, Monte Carlo check, and calibration recovery (`selftest` items 3–6). |
| **U2b-F2** | `u2b`: **Relax error band `TOL = 0.69` -> `10.0`** | `u2b:20` | **NO (BLIND SPOT)** | `selftest()` checks only `best[2] < 1e-3`, never `acc` or `TOL`. |
| **U2b-F3** | `u2b`: **Drop youngest `<60` band** in `holdout_read()` (`[1:]`) | `u2b:115` | **NO (BLIND SPOT)** | `u2b.selftest()` **never calls `holdout_read()`**. |
| **U2b-F4** | `u2b`: **Hard-code `holdout_read()` pass flag to `True`** | `u2b:116` | **NO (BLIND SPOT)** | `u2b.selftest()` **never calls `holdout_read()`**. |
| **U2b-F5** | `u2b`: **Drop diploid factor `2`** in `n_min = ceil(2*VAF*NSTEM)` | `u2b:105` | **NO (BLIND SPOT)** | `u2b.selftest()` passes `n_min = 200` directly and never calls `holdout_read()`. |
| **U2b-F6** | `u2b`: Drop `(1 + Iu)` survival denominator in `integral()` | `u2b:41` | **YES** | Caught by `clones.py` agreement checks 1–4. |
| **U2c-F1** | `u2c`: **Flip early/late growth** inside imported `B.sfun` | `u2b:27` (via `u2c`) | **NO (BLIND SPOT)** | `u2c.selftest()` `L65` generates synthetic bands with the same broken `B.sfun` (tautology!), and flat `c2` fails even harder under flipped growth. |
| **U2c-F2a** | `u2c`: **Relax `TOL` `0.69` -> `1.50` (>2x looser!)** | `u2b:20` (via `u2c`) | **NO (BLIND SPOT)** | Flat cohort `c2`'s `40-49` log error is `-1.864`, so any `TOL < 1.864` still passes `u2c.selftest()`. |
| **U2c-F2b** | `u2c`: Relax `TOL` `0.69` -> `10.0` | `u2b:20` (via `u2c`) | **YES** | Exceeds `c2`'s `|-1.864|`, causing `c2` to pass and failing `NOT REPLICATED` assertion (`L70`). |
| **U2c-F3** | `u2c`: Drop youngest `<60` band (`40-49`) in `holdout_read()` | `u2b:115` (via `u2c`) | **YES** | `c2`'s `50-59` error is `-0.5196` (`< 0.69`), so dropping `40-49` makes `c2` pass (`L70` fails). |
| **U2c-F4** | `u2c`: **Corrupt `RIVAL=0.550`, `FROZEN[40]=0.999`, `FROZEN[60]=0.001`, AND invert `REPLICATED`/`NOT SEPARATED` in `verdict()`** | `u2c:13–14, 52` | **NO (BLIND SPOT)** | `u2c.selftest()` never inspects `rv`, `out[40.0]`, `out[60.0]`, or the non-failing branches of `verdict()`. |
| **U2c-F5** | `u2c`: Corrupt `FROZEN[50.0]` (`0.140` -> `0.300`) | `u2c:13` | **YES** | `L65` hardcodes literal `0.140`, breaking `max |le| < 1e-6` (`L67`). |
| **U2c-F6** | `u2c`: Remove `EXCLUDE` filter (allow UKB / Jaiswal) | `u2c:23` | **YES** | Caught by `pick([u, j]) is None` (`L59`). |

---

## 5. Scripts 5 & 6: `sim/unitval_round3.py` and `sim/unitval_u9b.py`

### 5.1 Reproduction of Disclosed Defects (`protocol/AMENDMENTS.md` Line 2530)

Re-running `unitval_round3.u9()` on `results/unitval_r3_u9.json` reproduced every defect disclosed at `AMENDMENTS.md:2530` and quantified the exact overwrite casualties:
- Of **11** series with `>= 4` adult bands, `res = {s["name"]: ...}` (`L83`) silently **overwrites 5 entries**, leaving only 6 dict keys:
  1. `Puzianowska-Kuznicka 2016 (PolSenior), all` (`PMID 27274758`): `IL-6` (`ok`) overwritten by `hsCRP` (`ok`).
  2. **`Puzianowska-Kuznicka 2016 (PolSenior), successfully ageing` (`PMID 27274758`)**: `IL-6` (**`ok`**) overwritten by `hsCRP` (**`step`**) — **status flip**.
  3. `Wyczalkowska-Tomasik 2016` (`PMID 26283530`): `CRP` mean (`step`) overwritten by `IL-6` mean (`step`).
  4. **`Schoormans 2026 (Dutch general population), men` (`PMID 42374603`)**: `CRP` mean (**`step`**, `-36.7%` drop `3.71 -> 2.35`) **silently overwritten by `IL-6` mean (`ok`)** — **status flip hiding a failed CRP series**!
  5. `Schoormans 2026, women` (`PMID 42374603`): `CRP` mean (`step`) overwritten by `IL-6` mean (`step`).
- Furthermore, `u9()` does not filter on `statistic` (`median` / `geometric mean`), does not filter on `marker`, and does not deduplicate nested subcohorts sharing one `pmid` (`27274758` PolSenior `all` vs `successfully ageing`).
- **Verdict check (`C-097`):** Keeping all 11 series without overwrite gives `INCONCLUSIVE`; restricting to `median`/`geometric mean` across both CRP and IL-6 (2 distinct PMIDs: `27274758`, `42210961`) gives `INCONCLUSIVE`; restricting strictly to median/GM CRP yields only **1 distinct PMID** (`27274758`) -> **`NOT ASSESSABLE`** — matching the strict reading already documented in `C-097` and `AMENDMENTS.md:2529`.
- **U3 observable (`AMENDMENTS.md:2530`):** Confirmed in `results/unitval_r3_u3.json:40` that primary tissue Yamaguchi 2022 (`PMID 35177608`, 32 donors) reports drivers per gland (an upper bound on share); reproduced `s = 0.01836`, `growth_err = 0.0868`, `neutral_err = 0.1382` (`INCONCLUSIVE`, `C-094`).

### 5.2 Additional Undisclosed Defects Found Across U3, U4, U5, U6, U9, and U9b

1. **`unitval_round3.py:102` (`u6` — `None` treated as `False`):** `if t and m and gm(m) and not m.get("cited_by_table"):` evaluates `not None` as `True`, treating `"cited_by_table": null` (**unknown independence**, per `unitval_r3_u6.json:5`) as confirmed independent (`False`)! Demonstrated on synthetic input (organ with `cited_by_table=None` triggered `FAIL`). Verified **0** primary entries in real `unitval_r3_u6.json` had `cited_by_table=None` with non-null `gm(m)` (`C-096` unaffected).
2. **`unitval_round3.py:106` (`u6` — duplicate organ overwrite):** `out[o["organ"]]` silently overwrites earlier entries of the same organ; demonstrated flipping a `DISCREPANT` blood row (`FAIL`) to `CONSISTENT` (`PASS`).
3. **`unitval_round3.py:44` (`u4` — `independent_group=None` collapse & clock filter gap):** `s.get("independent_group", s.get("pmid"))` returns `None` when key `"independent_group": null` exists, collapsing distinct PMIDs into `{None}` (`rise = 1`, `NOT ASSESSABLE`). Also `u4()` keeps 3 clock/pre-selected papers (`PMIDs 27716309, 32580750, 24138928`) marked `healthy: true` despite `unitval_round3_plan.md:14` ("Clock rates are not used"), and drops 11 `healthy: null` rows (including 2 weak-Polycomb `"fall"` rows, `39242518`, `27654999`). Excluding the 3 clock papers preserves `rise = 8` groups and `CONTRADICTED` (`X-018` unaffected).
4. **`unitval_round3.py:67–70, 77` (`u5` — counts-over-% preference ignored & `log(0)`):** `u5()` picks `max(c, key=n_total)` without preferring absolute counts over percentages (`unitval_round3_plan.md:18`); demonstrated picking `large_pct` (`CONTRADICTED`) over `small_counts` (`SUPPORTED`). At `L77`, `value = 0.0` triggers `RuntimeWarning: divide by zero encountered in log`, silently defaulting `*_better` to `"linear"`. Verified in real `unitval_r3_u5.json`: no counts cohort had `>= 4` bands for both subsets, and Jia 2023 has 1 CD8 step (`+1.41%`, `ok`) and 3 CD4 steps (`+0.16%`, `+0.42%`, `+0.99%`, `step`), so `C-095` is unaffected.
5. **`unitval_round3.py:60–62` (`monotone`, shared with `unitval_u9b.py`) — IEEE-754 boundary & `NaN` silent-pass bugs:**
   - **IEEE-754 10% step boundary:** `[10.0, 8.0, 8.8, 4.0]` (exact `+10%`) returns **`"step"`** because `(8.8 - 8.0) / 8.0 = 0.10000000000000009 > 0.10`.
   - **`NaN` silent-pass bug:** An intermediate `NaN` makes adjacent `b > a` comparisons evaluate to `False`: `[1.0, 2.0, NaN, 0.2, NaN, 0.1, 2.5]` returns **`"ok"`** despite a 90% drop! Conversely, a `NaN` in the first or last element makes `y[-1] < y[0]` evaluate to `False`, returning **`"wrong"` (`CONTRADICTED`)** instead of `"short"`.
6. **`unitval_round3.py:149` vs `L27` (`u3`):** `main()` counts truthy `b.get("share")` (accepts negative values) while `u3()` requires `share > 0`; zero-share bands (`Moore 2020`, `10-19`) are silently dropped without declaration in `unitval_round3_plan.md`.
7. **`unitval_u9b.py:17, 29, 31, 62` — Continuous-age inter-band gap, empty-band `NaN` pass, dead `flat` variable, and `percentile` crash:**
   - `BANDS = [(20, 29), (30, 39), ...]` with `(age >= lo) & (age <= hi)` (`L17`) drops **`3,745` of `40,000` (`9.363%`)** continuous-age draws in `u9b.selftest()` (`L29`: ages in `(29, 30), ..., (79, 80)`). Arithmetic verification of `results/unitval_u9b_log.txt` confirms **0 real NHANES adults were dropped** (`7,546 + 8,017 = 15,563` no-exclusion; `6,961 + 6,925 = 13,886 = 15,563 - 1,677` primary) because NHANES `RIDAGEYR` is integer-valued (`C-099` unaffected).
   - If any intermediate band is empty (e.g. `40-49` empty with medians `[1.0, 5.0, NaN, 0.5, 0.6, 0.7, 2.0]` — a **90% drop**), `u9b.verdict()` returns **`SUPPORTED` (`['ok', 'ok']`)**! In `main()` `L62`, `np.percentile` would crash with `IndexError` on an empty band.
   - `L31` computes `flat = np.exp(rng.normal(np.log(0.2), 0.9, 40000))` and **never uses it**, leaving the exact flat-endpoint boundary untested.
   - `L62–64` prints `oldest/youngest` and median within-band `IQR` separately rather than their ratio as worded in `unitval_u9b_plan.md:9` (minor reporting note).

### 5.3 Planted-Fault Matrices (`unitval_round3.py` & `unitval_u9b.py`, 14 Faults on Scratch Copies)

| ID | Script & Fault planted (scratch copy) | Target line(s) | Caught by script `--selftest`? | Evidence / Root cause |
|---|---|---|---|---|
| **R3-F1** | `round3`: Relax U3 `TOL = 0.69` -> `5.0` | `r3:12` | **YES** | U3 `PASS` and `FAIL` assertions fail (`L119, L122`). |
| **R3-F2** | `round3`: Relax `monotone` step limit `0.10` -> `0.50` | `r3:63` | **YES** | `monotone` and `u9` step tests fail (`L125, L134`). |
| **R3-F3** | `round3`: **Allow `"step"` as `SUPPORTED` in `u5()`** | `r3:72` | **NO (BLIND SPOT)** | `u5` selftest (`L129–131`) tests only strict fall vs strict rise, never `"step"` — the **exact condition** that produced `C-095 CONTRADICTED`! |
| **R3-F4** | `round3`: **Break `u5()` cohort pick (`max(n_total)` -> `c[0]`)** | `r3:70` | **NO (BLIND SPOT)** | `u5` selftest passes only single-element cohort lists. |
| **R3-F5** | `round3`: Disable `CONTRADICTED` branch in `u9()` | `r3:86` | **YES** | Caught by falling-series `u9` test (`L134`). |
| **R3-F6** | `round3`: Relax `u6` consistent bar `<= 3` -> `<= 5` | `r3:106` | **YES** | Caught by `100/20 = 5` `INCONCLUSIVE` test (`L136`). |
| **R3-F7** | `round3`: **Drop `"no change"` from `u4()` valid directions** | `r3:43` | **NO (BLIND SPOT)** | `u4` selftest (`L124`) tests `"fall"` only, never `"no change"` — one of the **two rows** (`PMID 42448427`) that triggered `X-018 CONTRADICTED`! |
| **R3-F8** | `round3`: Swap `eg` and `en` in `u3()` verdict logic | `r3:37` | **YES** | Caught by U3 growth-recovery test (`L119`). |
| **U9b-F1** | `u9b`: Flip `monotone(y, +1)` -> `monotone(y, -1)` | `u9b:21` | **YES** | Fails checks 1, 3, 6 (`L34–36`). |
| **U9b-F2** | `u9b`: Change `any(x == "wrong")` -> `all(x == "wrong")` | `u9b:22` | **YES** | Fails `[m, medians(age, down)]` check (`L34`). |
| **U9b-F3** | `u9b`: Drop `(70, 79)` from `BANDS` | `u9b:13` | **YES** | Caught by `len(m) == 7` (`L35`). |
| **U9b-F4** | `u9b`: **Relax CRP cutoff `<= 1.0` -> `<= 100.0` mg/dL** | `u9b:69` | **NO (BLIND SPOT)** | `selftest()` never exercises `main()` data-filtering logic. |
| **U9b-F5** | `u9b`: **Drop `mg/dL -> mg/L` `* 10` conversion** | `u9b:59` | **NO (BLIND SPOT)** | `selftest()` never tests `main()` unit scaling. |
| **U9b-F6** | `u9b`: **Allow flat endpoints (`y[-1] < y[0]` -> `y[-1] <= y[0]`)** | `r3:60` (via `u9b`) | **NO (BLIND SPOT)** | Dead `flat` variable (`L31`) was never asserted! Directly misses the **exact condition (`1.80 -> 1.80`)** that produced women's `CONTRADICTED` verdict in `C-099`! |

---

## 6. Cross-Cutting Conclusions (Supporting `docs/AMELIORATIONS-VUE-GLOBALE.md` §3.4 & §3.6)

1. **Systemic self-test tautology & blind spots:** Across the 6 scripts, **20 of 40 (`50.0%`)** non-invariant code-mutation faults slipped past existing `--selftest` suites (in addition to **11 of 14** ledger-tampering probes missed by `check_ledger.py:check()`) — most critically when a self-test reuses the script's own helper or global constant (`cell_level_model` `roots()`/`LAG`, `unitval_u2c` `B.sfun`), omits a verdict-driving function (`unitval_u2b` `holdout_read()`/`TOL`), or omits the exact boundary that fired on real data (`round3` U5 `"step"` & U4 `"no change"`, `u9b` dead `flat` variable).
2. **Concrete evidence supporting §3.4:** An automated planted-fault runner (mutating key constants/signs on ephemeral copies and asserting `--selftest` exits non-zero) would immediately expose every blind spot documented above.
3. **No published ledger verdict needs reversal:** Every real defect identified here was checked directly against the committed data and logs; none altered the published verdicts of `C-037`, `C-093`–`C-099`, or `X-018`.
