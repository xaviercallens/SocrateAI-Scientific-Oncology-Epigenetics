Written 2026-11-30 by Antigravity (Gemini), independent hardening proposal for merged Audit B4 (`PR #21`); not human-checked.
Stream B4-Fix (`blind: no`, base `origin/main` `3674c03a9249a6bea529c9b8c23b0589cac4e137`) — Hand-back facts, provenance, verification record, and opposite findings for `results/ext_b4_hardening_patches.md`.

# Stream B4-Fix Hand-Back Facts: Hardening Patch Proposals for `sim/check_ledger.py` and `sim/cell_level_model.py`

## Rule commit seen: 3674c03a9249a6bea529c9b8c23b0589cac4e137
Output of `git rev-parse origin/main` in worktree `/home/xavkal/.gemini/antigravity-cli/scratch/wt-b4fix`: `3674c03a9249a6bea529c9b8c23b0589cac4e137`.

## Files opened
Listed in chronological order (package is `blind: no`; zero `/mnt/data` NHANES files were opened or touched; all patched scripts, unified diffs, and verification suites were constructed and executed strictly inside `/home/xavkal/.gemini/antigravity-cli/brain/b1afbd3e-1013-458c-905a-3eba700bc58f/scratch/` outside the repository tree):
1. `results/ext_b4_audit_core_and_unitval.md` (merged Audit B4 report from `PR #21`)
2. `results/ext_b4_audit_core_and_unitval_facts.md` (Audit B4 hand-back facts & checklist)
3. `sim/check_ledger.py` (`123` lines; SHA-256 `11a98c6ec6635eb5cc0be18a8d2b721f1223daadd08c164bcbd7319cc4accd77`)
4. `sim/cell_level_model.py` (`388` lines; SHA-256 `57739b7a0297f3109b359b00f5988a1dc6c682292af8e295c7a89a8594673d4f`)
5. `sim/ext_pr_check.py` (`105` lines; SHA-256 `4e7f248d7be12ce25c4277052fdbfb9f6c4045fcb68bc02eaa0a2ac86ecd9283`)
6. `program/CLAIMS.psv` (`136` lines / `132` rows; SHA-256 `85c1a5beae563e6bbfb59d1886153cc281edbc2a7557ab2d2cab8618c63d6ce3`)
7. `program/VERDICTS.psv` (`85` lines / `79` rows; SHA-256 `9d4a562057ad02360912866acc464c2f3337f71a22f116d35be9130baafb4cba`)
8. `sim/verdict_lean.py` (`139` lines; read-only reference for verdict formatting and number-matching rules)
9. `sim/cell_level_unit_check.py` (`24` lines; SHA-256 `90b5ab804710df2a5ea94014f6390e80e330e49552f1eea9b9972e12047ac653`)
10. `results/cell_level_model_log.txt` & `results/cell_level_unit_check_log.txt` (published E17 C2 MLE parameters and unit-check log)
11. `program/PARALLEL-SESSION-PROTOCOL.md` (parallel-session protocol rules)
12. `lean/*.lean` (all 12 committed Lean files read-only for lexer zero-false-positive verification and `VerdictArithmetic.lean` `79/79` theorem bijection)
13. `sim/mechanistic_model_v4.py`, `sim/mechanistic_model_v2.py`, `sim/autoresearch_income_diet.py` (imported read-only from `sim/` during scratch `cell_level_unit_check.py` synthetic verification; no data files opened)

## Search record
Stream B4-Fix is a local code-hardening and high-precision numerical verification task (no external literature API queries required; zero `BLOCKED_ACCESS` events). All computations ran on `2026-11-30` with Python 3, `numpy 1.26.4`, `scipy 1.17.1`, `mpmath 1.3.0` (`dps = 100`), and stdlib `decimal` (`prec = 60`), all provenance `[V]` freshly computed inside `/home/xavkal/.gemini/antigravity-cli/brain/b1afbd3e-1013-458c-905a-3eba700bc58f/scratch/`:

| Date | Scratch script / command | Target & parameters | Outcome (`[V]`) |
|---|---|---|---|
| 2026-11-30 | Read-only ledger & Lean inspection on `wt-b4fix` (`3674c03a`) | All `132` rows of `CLAIMS.psv`, `79` rows of `VERDICTS.psv`, `12` `lean/*.lean` files, `21` commit-SHA citations | Verified contiguous `1..N` IDs per tier (`A:10, C:99, L:5, X:18`), `0` blank fields, `21/21` valid git commits, `79/79` `VERDICTS.psv` <-> `VerdictArithmetic.lean` bijection, `0` forbidden tokens in all `10` Tier A Lean files. |
| 2026-11-30 | `verify_patch1.py` | Original `sim/check_ledger.py` vs scratch `check_ledger_patched.py`: real repo (`3674c03a`), `--selftest`, all `14` B4 probes (`L1`–`L14`), all `6` B4 checker mutations (`CM1`–`CM6`), `12` adversarial Lean 4 lexer edge cases, plus fake git SHA `deadbee` | Real repo: `0` faults (`VERDICT: ACCEPTED`); `--selftest`: `SELFTEST OK` (`31/31`); probes: `3/14 -> 14/14`; checker mutations: `2/6 -> 6/6`; Lean lexer: `12/12` PASS; fake git SHA `deadbee` rejected. |
| 2026-11-30 | `bench_roots_piece.py` & `verify_patch2.py` | Original `sim/cell_level_model.py` vs Roots-only vs Full Patch 2 (`roots` + `piece` + hardened `selftest (a)`): `40`-point `(g, rho)` grid (`g in [-0.5, 0.0, 1e-8, 0.088, 0.5]` x `rho in [0, 1e-30, 1e-18, 1e-12, 1e-8, 1e-4, 1e-2, 1.0]`), `20` B4 edge cases & `fit()` corners, synthetic `n=2,000` E17 C2 MLE cohort, `cell_level_unit_check.py` `m4` shift, `5` `selftest (a)` planted faults | `60`-digit `Decimal.from_float` vs `100`-digit `mpmath`: `<= 1.465e-32`. `40`-point grid: orig `7/40` `NaN` & max finite err `4.264e+10`; roots-only `4/40` `NaN` & max `2.796e+10`; Patch 2 **`0/40` `NaN`**, `0` warnings, max `I` err **`8.695e-16`** (`mpmath`) and **`1.988e-14`** (tight `DOP853`). `selftest (a)` caught `5/5` (`F1a, F2a, F2b, F2c, F3`). `m4.contrib` per-year shift max err `4.441e-16`. |
| 2026-11-30 | `cell_level_unit_check.py --selftest` (`n = 40,000` initial attempt) | Initial unoptimized `_h2` (`4.45x` per `contrib()`) launched on `n = 40,000` under load average `5.75` | Cancelled after `180s` for CPU hygiene; profiled `contrib()` (`0.498s -> 2.216s`), refactored to `_exp_and_h2` + `xp <= 500` fast path (`1.117s`, `2.51x` of original `0.445s`) with identical `8.695e-16` precision. |
| 2026-11-30 | Head-to-head `cell_level_unit_check.py --selftest` (`n = 1,000`, seed `53`) | Original (`208.84s`) vs Patched (`951.71s`) at `nice -n 19 OMP_NUM_THREADS=1` (matching B4's CPU-hygiene cohort size, unmodified `fit()`, `cumrate()`, `contrib()`) | Both exited `rc = 0` (`SELFTEST PASS`), identical `508` events, identical `g = 0.118` (planted `0.120`), `e2 = 0.335` (`0.350`), `C2-C3 = +36.0`, `C2-C1 = +29.1` (orig) vs `+29.0` (patched). |
| 2026-11-30 | Clean temp-repo `git apply --check` & `git apply` | Both unified diffs (`check_ledger.diff`, `cell_level_model.diff`) against clean copies of `3674c03a` | Both returned `rc = 0`, zero stderr, exact byte-for-byte match to verified scratch patched files; `0` banned-word hits. |

## Opposite findings
Evidence tempering or qualifying the hardening proposals, plus backward-compatibility checks confirming zero impact on published verdicts:

1. **Zero published ledger verdicts or empirical fits are invalidated by either defect or altered by either patch:**
   - All `132` rows of `program/CLAIMS.psv`, all `79` rows of `program/VERDICTS.psv`, all `10` Tier A `lean/*.lean` files, and all `21` cited git SHAs pass the hardened `check_ledger.py` with **`0` faults (`VERDICT: ACCEPTED`)**.
   - At the published E17 C2 MLE (`g = 0.087, rho = 4.43e-6`), original and patched `Hcum` agree to `2.75e-15` (never-smoker) and `9.36e-15` (smoker), confirming `C-037` and all downstream E18–E51 C2 fits are unaffected.
2. **Correction / refinement of B4's `1.66e-04` error figure inside `fit()`'s search box:**
   - Against 100-digit `mpmath` (`9.905315394117284`) at `g = 0.59, rho = exp(-29.5), T = 70`, the original script (`9.9053903768`) actually incurs **`7.570e-06`** relative error in `Hcum` (and `7.499e-05` in `q`; `6.997e-05` in `Hcum` at `T = 50`). Most of B4's `1.66e-04` discrepancy came from B4's fixed-`atol=1e-14` `DOP853` integrator (`9.9037475162`, error `1.583e-04`) whose initial step error at $u = 0$ (`atol = 1e-14` vs $\rho = 1.54 \times 10^{-13}$) was amplified by $e^{0.59 \times 65}$. Re-running `DOP853` with `atol = 1e-30, max_step = 0.2` yields `9.905315394117242` (`4.24e-15` vs `mpmath`). The underlying cancellation bug in `roots()` is still real (`7.50e-05` inside `fit()`'s box, `16.4%` at `rho = 1e-16`, `NaN` at `rho <= 1e-18`), and Patch 2 reduces it to `< 1.63e-15`.
3. **Runtime overhead trade-off of full `roots` + `piece` stabilization vs `roots()`-only:**
   - Full `roots()` + `piece()` stabilization increases per-call `contrib()` runtime on $n = 40,000$ from `0.445s` to `1.117s` (`2.51x`, and `208.84s -> 951.71s` in the `n = 1,000` 3-model `Nelder-Mead/BFGS` fit under `nice 19` contention) because `_exp_and_h2` evaluates both `-p*L` and `-q*L` branches inside `cumrate()`'s 24-node quadrature loop. Maintainers prioritizing speed over extreme $\rho \to 0$ (`rho = 0` or `rho = 1e-30`) edge accuracy can apply only the `roots()` hunk (`~1.0x` runtime), though doing so leaves `4/40` `NaN`/`ZeroDivisionError` points at $\rho = 0$ and `piece()` cancellation at tiny $\rho$.
4. **Known residual boundaries of `check_ledger.py` Patch 1:**
   - `R8` (per-tier contiguous `1..N` IDs) catches any internal row deletion (e.g., `C-093` in `L13`), but cannot by itself detect deletion of the highest-numbered tail row (`C-099`) without an external manifest or git-diff check.
   - `R11` checks explicit uppercase `Verdict ... <STATUS>` statements in Tier C claims (5 rows on `3674c03a`, including `C-098`) against their evidence logs, but does not perform general semantic NLI on arbitrary prose numbers in `CLAIMS.psv` (that remains the role of `VERDICTS.psv` + `verdict_lean.py` + human spot-checks).
   - `R5` scans Lean source lexically (eliminating comment/string bypasses and explicit `axiom`/`unsafe`/`native_decide`), but is complementary to—not a replacement for—the Lean 4 kernel gate (`sim/lean_gate_file.py` verifying `#print axioms`).

## Exploratory
Observations beyond the Stream B4-Fix request (no repository scripts or frozen rules were modified):
- **Secondary B4 defects queued for follow-up hardening proposals:** The remaining 4 scripts audited in B4 (`sim/unitval_u2b.py`, `sim/unitval_u2c.py`, `sim/unitval_round3.py`, `sim/unitval_u9b.py`) have clean, isolated fixes already outlined in `results/ext_b4_audit_core_and_unitval_facts.md` (`age_lo=None` guard, `pick()` `max(n_total)` fix, `monotone()` `NaN` & `0.10 + 1e-12` fix, U9 key tuple fix, `u9b` half-open age bands `[lo, hi+1)`).
- **Further vectorization of `piece()`:** On the `n = 40,000` hot path where `p, q` are scalars and `c*L` spans `0` (never-smokers) to `~10`, replacing boolean fancy indexing (`x[small]` / `x[large]`) in `_exp_and_h2` with a single `np.where` over a compact 7-term Padé rational approximation for $h_2(x)$ could bring `piece()` closer to `~1.3x` of original while preserving `< 1e-15` accuracy and $C^\infty$ smoothness.
- **Open question for the owner / main session:** Confirm whether to merge the full `roots` + `piece` hunk of `sim/cell_level_model.py` (`0/40` `NaN`s, `< 1e-15` everywhere, `~2.5x` `contrib()` cost) or the `roots()`-only hunk (`~1.0x` cost, leaving `rho = 0` `NaN` unguarded) when applying these verified proposals to `sim/`.
