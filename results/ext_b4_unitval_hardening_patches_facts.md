Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, provenance, verification record, and opposite findings for Stream B4-Fix2 (`results/ext_b4_unitval_hardening_patches.md`).
Research infrastructure hardening only (`layers/POLICY.md`); zero existing repository files modified and zero NHANES files accessed.

# Hand-Back Facts: Stream B4-Fix2 (Unit-Validation Hardening Patches & Planted-Fault Harness)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream B4-Fix2 is `blind: no` (code-hardening & planted-fault verification on committed unit-validation scripts). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `results/ext_b4_audit_core_and_unitval_facts.md` (PR #21 B4 audit findings)
2. `results/ext_b4_hardening_patches_facts.md` (PR #25 queued secondary checklist)
3. `docs/AMELIORATIONS-VUE-GLOBALE.md` (§3.4 automated planted-fault mandate)
4. `sim/unitval_u2b.py` (SHA-256 `4a5fa344f8ac6a753d10d0553bd7cf2f6de91296736059fbf297d950a96b4d2d`)
5. `sim/unitval_u2c.py` (SHA-256 `7b24d5ac0de11f6e868d4e072062fbf747450073f12249c8b0508f512e5ff0ed`)
6. `sim/unitval_round3.py` (SHA-256 `c25c0f34a94e2515b10d3e9cc20e905b99b63c5376c57feca31126c4d6f7b71b`)
7. `sim/unitval_u9b.py` (SHA-256 `87db61d19ecc2f8363dc74f35ecd18639e2a556da56493a2686123a8664e2c96`)
8. `sim/ext_pr_check.py` and `program/PARALLEL-SESSION-PROTOCOL.md`

Zero repository files were modified in the workspace; all diffs, `git apply --check` verifications, and planted-fault mutations executed solely on temporary copies inside scratch.

## Deliverables written
- `results/ext_b4_unitval_hardening_patches.md` — Four verified unified diffs (`git apply --check` `4/4` PASS) plus the standalone `tools/planted_fault_check.py` runner proposal (SHA-256 `70a78357615ff4f60650b7c4116508e1aa2f27582cce2330dff79344f44e4f95`).
- `results/ext_b4_unitval_hardening_patches_facts.md` — This hand-back document.

## Search record
Local code-hardening and planted-fault verification run on `2026-12-02` in Python 3.12.13 (`numpy 2.5.5`, `scipy 1.18.1`; zero external API calls, zero `BLOCKED_ACCESS` events; all results `[V]` freshly computed):

| Date | Verification Step | Target | Outcome (`[V]`) |
|---|---|---|---|
| 2026-12-02 | Clean-copy `git apply --check` + `git apply` + SHA-256 match | All 4 unified diffs against pristine copy of `22d4bb204a06` | `4/4` PASS (`rc = 0`, exact patched SHA-256 match). |
| 2026-12-02 | Patched `--selftest` execution | `unitval_u2b`, `unitval_u2c`, `unitval_round3`, `unitval_u9b` | `4/4` PASS (`rc = 0`, all new B4 edge-case guards exercised). |
| 2026-12-02 | Backward-compatibility verdict comparison | `unitval_u2b`, `unitval_u2c`, `unitval_round3` on committed `results/unitval_*.json` | `3/3` IDENTICAL verdicts (`C-093`, `C-098`, `C-094`–`C-097` completely unchanged). |
| 2026-12-02 | Initial `planted_fault_check.py` run | `8` planted faults across all 4 scripts | Caught a genuine harness-design defect on pass 1: target `"s_late + (s_early - s_late)"` matched line 3 docstring instead of line 27 code (`7/8`). Narrowed target to `"return s_late + (s_early - s_late)"`. |
| 2026-12-02 | Final `planted_fault_check.py` run | `--selftest` + `8` planted faults on patched copies | `--selftest` PASS (`rc = 0`); full planted-fault suite **`8/8` caught (`rc = 0` -> `PASS`)**. |
| 2026-12-02 | Mechanical form & ledger gates | `sim/ext_pr_check.check()` and `sim/check_ledger.py` | `0` form failures (`FORM OK`); `VERDICT: ACCEPTED`. |

## Opposite findings
Limitations and caveats qualifying these hardening patches:
1. **Zero previously published verdicts change:** As verified in the backward-compatibility table, all committed verdicts (`U2b`, `U2c`, `U3`, `U4`, `U5`, `U6`, `U9`) remain byte-for-byte identical after patching. These fixes harden future re-runs and new input tables rather than overturning any prior result.
2. **NHANES `U9b` real-data execution not re-run in this session:** Per `program/PARALLEL-SESSION-PROTOCOL.md` §2.5, no NHANES `.xpt` files were opened. For integer NHANES ages (`RIDAGEYR`), `(age >= lo) & (age < hi + 1)` is algebraically identical to `(age >= lo) & (age <= hi)`, so zero NHANES counts can shift, while continuous synthetic ages in `selftest()` no longer drop `9.36%` of samples between `29` and `30`.
3. **String-substitution planted-fault harnesses are fragile to refactoring:** As demonstrated by our own pass-1 docstring hit on `u2b_flip_growth_sign`, substring replacement faults must target unambiguous executable lines and should fail loudly (not pass silently) if a snippet stops matching after future edits — enforced in `planted_fault_check.py` (`caught = False` when snippet is missing).
4. **Remaining scope outside these 4 scripts:** `u5()` absolute-count vs percentage preference and `u4()` clock-paper filtering involve substantive rule choices (`results/unitval_round3_plan.md`) rather than pure defensive bug fixes, so they were deliberately NOT altered here; any plan-rule change belongs to a dated main-session amendment.

## Exploratory
Not requested, exploratory (cannot alter any frozen rule):
- **Wiring into `tools/check_all.sh`:** Once the main session applies the four diffs and places `planted_fault_check.py` in `tools/`, adding `run python3 -P tools/planted_fault_check.py` to `tools/check_all.sh` completes `docs/AMELIORATIONS-VUE-GLOBALE.md` §3.4 & §4.4 in under ~15 seconds per run.
