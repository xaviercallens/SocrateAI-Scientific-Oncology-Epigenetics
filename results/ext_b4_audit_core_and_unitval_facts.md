Written 2026-11-30 by Antigravity (Gemini), independent of the authors of the audited scripts; not human-checked.
Package B4 (Stream D, `blind: no`) — Hand-back facts, execution record, and provenance for the independent numerical and planted-fault audit of six core and unit-validation scripts.

# Package B4 Hand-Back Facts: Independent Audit of Core and Unit-Validation Scripts

## Rule commit seen: 3bf8510ee8569376b11beaf94d0bf510404439f6
Output of `git rev-parse origin/main` in worktree `/home/xavkal/.gemini/antigravity-cli/scratch/wt-b4`: `3bf8510ee8569376b11beaf94d0bf510404439f6`.

## Files opened
Listed in chronological order (package B4 is `blind: no`; zero `/mnt/data` NHANES files and zero running `agegrowth_preflight.py` outputs/checkpoints were opened or touched; all mutations ran exclusively on ephemeral scratch copies outside the repository):
1. `sim/ext_pr_check.py` (mechanical PR gate rules)
2. `docs/AMELIORATIONS-VUE-GLOBALE.md` (§3.4 & §3.6 audit mandate)
3. `protocol/AMENDMENTS.md` (lines 2505–2544, including line 2530 disclosed round-3 defects)
4. `program/PARALLEL-SESSION-PROTOCOL.md` (binding parallel-session protocol)
5. `results/ext_b3_audit_agegrowth.md` & `results/ext_b3_audit_agegrowth_facts.md` (reference audit format)
6. `sim/cell_level_model.py` (audited target #1; 388 lines; SHA-256 `57739b7a0297f3109b359b00f5988a1dc6c682292af8e295c7a89a8594673d4f`)
7. `sim/check_ledger.py` (audited target #2; 123 lines; SHA-256 `11a98c6ec6635eb5cc0be18a8d2b721f1223daadd08c164bcbd7319cc4accd77`)
8. `sim/unitval_u2b.py` (audited target #3; 197 lines; SHA-256 `4a5fa344f8ac6a753d10d0553bd7cf2f6de91296736059fbf297d950a96b4d2d`)
9. `sim/unitval_u2c.py` (audited target #4; 108 lines; SHA-256 `7b24d5ac0de11f6e868d4e072062fbf747450073f12249c8b0508f512e5ff0ed`)
10. `sim/unitval_round3.py` (audited target #5; 185 lines; SHA-256 `c25c0f34a94e2515b10d3e9cc20e905b99b63c5376c57feca31126c4d6f7b71b`)
11. `sim/unitval_u9b.py` (audited target #6; 78 lines; SHA-256 `87db61239ecc2f8363dc74f35ecd18639e2a556da56493a2686123a8664e2c96`)
12. `cellmodel/clones.py` (imported read-only by `unitval_u2b.py` self-test)
13. `program/CLAIMS.psv`, `program/VERDICTS.psv`, `sim/verdict_lean.py`, and `lean/*.lean` (read-only cross-checks for `check_ledger.py` and published verdict verification)
14. `protocol/PREREG-E17-cell-level-model.md`, `sim/cell_level_unit_check.py`, `results/cell_level_model_log.txt`
15. `results/unitval_u2b_plan.md`, `results/unitval_u2c_plan.md`, `results/unitval_round3_plan.md`, `results/unitval_u9b_plan.md`
16. `results/unitval_u2b_log.txt`, `results/unitval_u2c_log.txt`, `results/unitval_round3_log.txt`, `results/unitval_u9b_log.txt`, `results/unitval_*_selftest.txt`
17. `results/unitval_chip_inputs.json`, `results/unitval_chip_inputs_young.json`, `results/unitval_chip_inputs_indep.json`
18. `results/unitval_r3_u3.json`, `results/unitval_r3_u4.json`, `results/unitval_r3_u5.json`, `results/unitval_r3_u6.json`, `results/unitval_r3_u9.json`
19. `layers/unit_validation/GATE.md`

## Search record
Package B4 is an independent code, numerical-ODE, and planted-fault audit of local repository scripts rather than a bibliographic literature search. All computations ran on `2026-11-30` under `nice -n 19 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1` (Python 3, `numpy 1.26.4`, `scipy 1.17.1`, `pandas 2.3.3`; `from_figure=no`; all provenance `[V]` freshly computed in this run) inside `/home/xavkal/.gemini/antigravity-cli/brain/c6b81c0e-e28e-4dea-8aaa-9c1b1afcdeba/scratch/`:

| Date | Audit script / probe | Target & parameters | Outcome |
|---|---|---|---|
| 2026-11-30 | `audit_1_cell_level_model.py` (Stage A) | `sim/cell_level_model.py`: 17 edge cases + 5 direct boundary checks vs independent `DOP853` (`rtol=1e-12, atol=1e-14`); 5 `cumrate` vs `quad`; 4 `hazard` FD checks; 8 planted faults vs `selftest (a)` | Core regimes exact (`1.16e-11`–`2.10e-11`), scalar-vs-vector `T` exact (`max_diff=0.0`, 0 `NaN`), `g->0` exact (`2.26e-15`–`5.53e-14`); discovered `roots()` cancellation (`1.66e-04` inside `fit()` box, `15.3%` at `rho=1e-16`, `NaN` at `rho<=1e-18`); `selftest (a)` caught `3/8` (`F2a, F2b, F2c`) and missed `F1a, F1b, F3, F4, F5`. |
| 2026-11-30 | Initial `audit_1` Stage B with `lr_shift=+2.5` (`n=1,200`, then `n=300`) | Terminated after noticing `+2.5` saturated early events and caused BFGS to spin under load average `~15` | Dead end (synthetic rate scaling); replaced with exact unmodified `true[[0,1,9]] = [0.4, 0.9, 0.35]` (`lr_shift=0.0`) at `n=1,000` (`508` events) in `audit_1b_selftest_b.py` + `n=40,000` event-count diagnostic. |
| 2026-11-30 | `audit_1b_selftest_b.py` (Stage B) + `n=40,000` sim check | Unmodified `cell_level_model.fit()`, `cumrate()`, `contrib()` at `n=1,000` across `baseline`, `F1a`, `F3`, `F4`, `F5` (`787s` total at `nice 19`) | `baseline` passed (`508` events, `g=0.11812`, `e2=0.33540`); `F1a` caught (`0/1,000` events; `13/40,000` vs `21,364/40,000` baseline); **`F3_zero_LAG`, `F4_drop_entry_effect`, `F5_drop_infl_covar` all passed (`MISSED`)**. |
| 2026-11-30 | `audit_2_check_ledger.py` + `lean/*.lean` grep + `verdict_lean` check | `sim/check_ledger.py`: clean `--selftest`, real `CLAIMS.psv` (132 rows) & `VERDICTS.psv` (79 rows), 14 ledger-tampering probes (`L1`–`L14`), 6 checker mutations (`CM1`–`CM6`) (`28.15s`) | Real ledger & Lean files clean (`0` faults). Tampering: `3/14` caught (`L1, L7, L14`), `11/14` missed (incl. `L5` empty Tier C command, `L8` `-- /-` live `sorry` regex bypass, `L10` `/etc/hosts` absolute path, `L3` orphan `VERDICTS.psv` row missed by both `check_ledger` and `verdict_lean`). Checker mutations: `2/6` caught (`CM4, CM5`), `4/6` missed (`CM1, CM2, CM3, CM6`). |
| 2026-11-30 | `audit_3_u2b_u2c.py` | `sim/unitval_u2b.py` & `sim/unitval_u2c.py`: 13 Kendall `DOP853` checks (`step=0.05` & `0.005`), UKB razor-edge check, 4 edge-case/loader probes, 13 planted faults (`692.08s` at `nice 19`) | Kendall math verified (`5.87e-07`–`1.44e-03`); UKB `40-49` log error `-0.687122` (`step=0.05`) vs `-0.687135` (`DOP853`), confirming `C-093` edge pass. Found 4 edge/loader bugs (`age_lo=None` `TypeError`, `prevalence=1.0` `ValueError`, `pick()` list-order bug, `uniform()` negated-prose bug). Planted faults caught: `u2b` `2/6`, `u2c` `4/7`. |
| 2026-11-30 | `audit_4_round3_u9b.py` | `sim/unitval_round3.py` & `sim/unitval_u9b.py`: disclosed U9 reproduction on real JSONs, undisclosed bug scan across U3/U4/U5/U6/U9/U9b, NHANES log count reconciliation, 14 planted faults (`47.84s`) | Reproduced U9 5/11 overwrites (2 status flips) and mean/IL-6 inclusion; found undisclosed bugs in `u6` (`cited_by_table=None` treated as `False`; duplicate organ overwrite), `u4` (`independent_group=None`; clock papers), `u5` (counts-vs-% ignored; `log(0)`), `monotone` (IEEE-754 10% step; `NaN` silent pass), and `u9b` (`9.363%` continuous-age gap in `selftest`; empty-band `NaN` pass; dead `flat` var). Planted faults caught: `round3` `5/8`, `u9b` `3/6`. |

No `BLOCKED_ACCESS` events occurred (all audited targets are committed in the local repository clone).

## Opposite findings
Searched with equal effort for evidence **against** our `AUDIT FAIL` flags (confirming where the scripts behave reliably in production and why published verdicts stand):
1. **Core mathematical engines are verified accurate in every published operating regime:**
   - `sim/cell_level_model.py` `Hcum()` matches independent `DOP853` to `1.16e-11`–`2.10e-11` on all realistic smoking histories and near-zero `g`, matches `quad` to `10^-15` on smooth `cumrate` intervals, and avoids the scalar-`T` `0 * inf = NaN` bug found in `sim/agegrowth_preflight.py` (`B3`).
   - `sim/unitval_u2b.py` `integral()` matches independent `DOP853` Kendall backward-ODE integration to `5.87e-07`–`1.18e-05` on Jaiswal and UK Biobank, confirming the razor-edge `C-093` pass (`-0.687135` exact vs `0.69` bar) is genuine and not a trapezoidal-step artifact.
2. **All published ledger verdicts and real repository assets are intact:**
   - Real `program/CLAIMS.psv` (132 rows), `program/VERDICTS.psv` (79 rows), and all 10 Tier A `lean/*.lean` files contain zero live `sorry`/`admit`/`axiom`/`-- /-` constructs, zero empty Tier C commands, and zero `verdict_lean.py` mismatches.
   - Real `unitval_r3_u6.json` had zero primary entries triggering the `cited_by_table=None` bug; `unitval_r3_u4.json` stays `CONTRADICTED` (`rise=8`) when clock papers are excluded; `unitval_r3_u5.json` had no eligible counts cohort; `unitval_u9b_log.txt` band counts reconcile `100%` (`15,563` and `13,886`) proving zero NHANES integer ages were dropped by the inter-band gap.
3. **Several key failure modes ARE caught by existing self-tests:**
   - All three smoking multipliers in `cell_level_model.py` (`F2a, F2b, F2c`) are caught cleanly by `selftest (a)`; `roots()` sign flip (`F1a`) is caught by `selftest (b)`'s event collapse; `unitval_u2b.py` catches flipped early/late growth and survival-denominator errors; `unitval_u2c.py` catches `FROZEN[50.0]`, `EXCLUDE`, and youngest-band drop; `unitval_round3.py` catches `TOL`, `monotone` step threshold, U3 swap, U6 bar, and U9 `wrong` bypass; `unitval_u9b.py` catches direction flip, `any -> all`, and dropped bands.

## Exploratory
Observations beyond the Package B4 audit request (cannot modify any frozen rule, ledger row, or repository script in this PR):
- **Minimal hardening checklist for future maintenance PRs (not applied here):**
  1. `sim/cell_level_model.py`: rationalize `q = 2*rho / (g + d)` for $g \ge 0$ (`L40`), short-circuit `rho == 0` -> `0.0`, compute `selftest (a)`'s ODE RHS directly from `z^2 + g*z - rho` with literal `lag = 5.0` instead of reusing `roots()` and global `LAG`, and assert `b`, `s`, `m`, `p` recovery plus an independent `cumrate` check in `selftest()`.
  2. `sim/check_ledger.py`: strip `--.*` per-line and implement nested Lean block-comment stripping instead of regex order `/-.*?-/` first (`L32–34`); resolve `ev = (root / r["evidence"]).resolve()` and enforce `ev.is_relative_to(root.resolve())` (`L56`); require `bool(r["command"].strip()) and r["command"].strip().lower() != "na"` for Tier C (`L59`); add negative controls in `--selftest` for bad header, wrong field count, R1 prefix mismatch, and `admit`; optionally add cross-check hooks against `VERDICTS.psv` and Tier A `#print axioms` logs.
  3. `sim/unitval_u2b.py` & `sim/unitval_u2c.py`: guard `b.get("age_lo") is None` inside `B.bands()` (`u2b:81`) and `bs[k][3] >= 1.0` inside `B.holdout_read()` (`u2b:113`); add `holdout_read()` and `TOL`-margin assertions to `u2b.selftest()`; fix `u2c.pick()` (`u2c:37`) to pick `max(uni or same, key=lambda c: c.get("n_total") or 0)`; test `rv`, `FROZEN[40.0]`, `FROZEN[60.0]`, a `TOL = 1.0` boundary cohort, and all 3 `verdict()` outcomes in `u2c.selftest()`.
  4. `sim/unitval_round3.py` & `sim/unitval_u9b.py`: in `monotone()` (`r3:55–63`), reject `np.any(np.isnan(y))` explicitly and use `ups[0] <= 0.10 + 1e-12` for IEEE-754 decimal boundary safety; in `u6()` (`r3:102, 106`), require `m.get("cited_by_table") is False` and disallow duplicate organ keys; in `u4()` (`r3:44`), use `s.get("independent_group") or s.get("pmid")`; in `u5()` (`r3:67`), prefer absolute-count cohorts before percentages; in `u9()` (`r3:83`), key by `(pmid, name, marker, statistic)` and filter by plan criteria; in `u9b` (`u9b:17, 31`), use half-open intervals `[lo, hi + 1)` (with `hi = np.inf` for 80+) and wire the unused `flat` / exact-tie case into `u9b.selftest()`.
- **Automated planted-fault gate (`docs/AMELIORATIONS-VUE-GLOBALE.md` §3.4):** The scratch harness pattern developed here (isolated temporary-directory copy + mutation + `--selftest` exit-code check) can be generalized into a lightweight CI check without touching production scripts.
