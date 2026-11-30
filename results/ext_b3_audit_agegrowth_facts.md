Written 2026-11-30 by Antigravity (Gemini), independent of the author of `sim/agegrowth_preflight.py`; not human-checked.
Package B3 (`blind: no`) — Hand-back facts, execution record, and provenance for the independent planted-fault audit of `sim/agegrowth_preflight.py`.

# Package B3 Hand-Back Facts: Planted-Fault Audit of `sim/agegrowth_preflight.py`

## Rule commit seen: `b5f3c61932a133953b6396b734eaea081327118c`
Output of `git rev-parse origin/main` at start of package B3: `b5f3c61932a133953b6396b734eaea081327118c`.

## Files opened
Listed in chronological order (package B3 is `blind: no`; zero NHANES data files or running preflight outputs/checkpoints were opened or touched):
1. `program/PARALLEL-SESSION-PROTOCOL.md` (binding protocol)
2. `.claude/skills/parallel-data-audit/SKILL.md` (binding skill)
3. `results/ext_parallel_tracks_abc_scaffold.md` (row B3)
4. `program/parallel/B3.md` (task brief for package B3)
5. `sim/agegrowth_preflight.py` (audited target script, read-only; all mutations executed on isolated copies in scratch outside the repository)
6. `sim/e47_threshold_preflight.py` (read-only static AST audit of `design()` and `simulate()` interface)
7. `sim/cell_level_model.py`, `sim/cell_fast_fit.py`, `sim/checkpoint.py` (imported read-only by scratch audit harness)
8. `protocol/AMENDMENTS.md` (specifically iteration 122, lines 2511–2520 and 2542–2544)
9. `results/agegrowth_preflight_selftest.txt` (committed baseline `n=3,000` self-test log)

No NHANES files, no `/mnt/data` files, and no running `results/agegrowth_preflight_log.txt` or checkpoint files were accessed.

## Search record
Package B3 is an independent code, numerical-ODE, and planted-fault audit rather than a bibliographic literature search. All verification computations were executed locally on `2026-11-30` in scratch (`/home/xavkal/.gemini/antigravity-cli/brain/8ffb3955-25ea-4026-9ebc-5ceba4a84877/scratch/run_b3_audit.py`, output `b3_audit_results.json`, `from_figure=no`):

| Date | Audit step / probe | Target & parameters | Outcome |
|---|---|---|---|
| 2026-11-30 | Static AST audit (`audit_static`) | `sim/agegrowth_preflight.py` + `sim/e47_threshold_preflight.py` (`b5f3c61932a1`) | Confirmed 0 leaked outcome columns in `design()`, 2 import-time monkey-patches (`C.Hcum`, `F.in_bounds`), and 4 `selftest()` coverage gaps (`P.design`, `one_world`, `run`/`Checkpoint`, `in_bounds`). |
| 2026-11-30 | Independent `scipy.integrate.solve_ivp` (`DOP853`, `rtol=1e-12`, `atol=1e-14`) | 10 edge histories (`kappa<1`, `kappa>1`, never-smoker, `T<=lag`, `T==A0+lag`, smoking start/stop at `A0`, non-zero `th[8]/th[10]`), tested with both vector `T` and scalar `T` | Vector `T`: `max_array_rel_err = 4.29e-12` (10/10 exact). Scalar `T`: **2/10 `NaN` failures** (`kappa_lt1_never_smoker`, `kappa_gt1_never_smoker`) at line 47 (`0.0 * np.inf`). |
| 2026-11-30 | `truths(D)` calibration audit (`audit_truths_gap`) | Synthetic `n = 30,000` cohort (`seed = 20261130`) | Poisson sums exact (`1024.665` vs `1024.665`); exact Bernoulli expected deaths `969.330` (null) vs `994.086` (alt), relative difference `2.554%`. |
| 2026-11-30 | Initial full-`n=3,000` planted-fault harness under `nice -n 19` | Terminated after noticing 8-core saturation by the live production preflight (`F.fit(n=3000)` ~48 s per call) | Dead end (runtime budget); replaced with lightweight `n_e = 120` harness caching `DOP853` references so production preflight cores were never starved (`2,449.13 s` total runtime, exit code 0). |
| 2026-11-30 | 10 planted faults (`F1`–`F10`) on isolated scratch copies | 6 brief faults (`F1`–`F6`) + 4 extra probes (`F7`–`F10`) | `F1, F2, F6, F7, F8` caught cleanly by `selftest()`; `F4, F5, F9, F10` missed by `selftest()` (`F9` mathematically redundant); `F3` not distinguished on `n_e=120` seeds `11/12` but caught on stress world `seed=9911`. |
| 2026-11-30 | Restart-rule stress check (`orig` vs `no_restart` vs `symmetric`) | 3 worlds (`n=120`: null `9901`, null `9902`, alt `9911`) | `orig == symmetric` to `0.0000` on all 3 worlds; `no_restart` dropped alt `seed=9911` LR from `5.9177` to `3.6893` (`delta = -2.2284`). |

No `BLOCKED_ACCESS` events occurred (all audited source files are in the local repository clone).

## Opposite findings
Searched with equal effort for evidence **against** our `AUDIT FAIL` concerns (i.e. evidence that the production script behaves soundly despite the identified defects):
1. **Line-47 scalar-`T` `NaN` bug does NOT affect the running preflight:** Inspecting every call site of `C.Hcum` across `cell_level_model.py`, `cell_fast_fit.py`, `e47_threshold_preflight.py`, and `agegrowth_preflight.py` confirmed that production calls always pass 1-D arrays (`D["t0"]`, `D["t1"]`), never scalar floats, so the buggy `np.ndim(T) == 0` branch is dead during the live run (`max_array_rel_err = 4.29e-12` on arrays).
2. **Asymmetric free-fit starts (`+0.05`, `+log(2.029)`) did NOT induce downward-`kappa` bias in stress testing:** On null world `seed=9901` where the true MLE lies below 1 (`kappa = 0.6238`), the script's original asymmetric starts reached the exact same optimum (`LR = 0.2442`, `kappa = 0.6238`) as a symmetric 3-start optimizer including `-log(2.029)` (`delta = 0.0000`).
3. **Production P0 isolation holds cleanly:** Despite `selftest()` failing to test `P.design()` (`F4`), direct AST inspection verified that `e47_threshold_preflight.design()` currently returns zero outcome columns.
4. **Original `n = 3,000` self-test passed cleanly (`results/agegrowth_preflight_selftest.txt`):** The `kappa1 = 5.998` boundary hit seen on our lightweight `n_e = 120` baseline `selftest (e)` is purely a small-sample (`d1 = 98` deaths) variance effect, not a failure of `likelihood_ratio` at `n = 3,000` (where the committed log achieved `lr0 = 0.10`, `lr1 = 60.72`, `kappa = 2.09`).

## Exploratory
Observations beyond the package B3 request (cannot change any frozen rule):
- **Concrete minimal patch checklist (if `sim/agegrowth_preflight.py` is later adapted for a registered test; not applied here):**
  1. Replace line 47's `+ 0.0 * D["s0"]` with `np.full_like(D["s0"], max(float(T) - lag, 0.0), dtype=float)`.
  2. Add unit assertions inside `selftest()` covering (i) `P.design()` forbidden-outcome-key allowlist (`F4`), (ii) `one_world` RNG seed distinctness and `Checkpoint.key` uniqueness (`F5`), (iii) `in_bounds()` rejection of out-of-range `kappa` (`F10`), and (iv) scalar-`T` call on a never-smoker (`s0 = np.inf`).
  3. Record `nr < nf` clamp activations explicitly as a counter rather than silently folding optimiser non-convergence into `LR = 0`.
  4. Replace global `warnings.filterwarnings("ignore")` (line 236) with targeted warning filters so IEEE-754 `invalid value` warnings remain visible.
  5. Consider matching exact Bernoulli expected deaths `(1 - np.exp(-C.cumrate(th, D))).sum()` via 1-D root-finding in `truths(D)` if eliminating the `2.55%` Jensen gap is desired in future high-hazard cohorts.
