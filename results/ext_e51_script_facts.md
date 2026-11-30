Written 2026-11-30 by Antigravity (Gemini), Agent 1B (E51 Independent Auditor, separate from proposal author Agent 1A); not human-checked.
Hand-back facts, provenance, execution record, and opposite findings for the E51 confirmatory script proposal (`results/ext_e51_script_proposal.md`) and its independent planted-fault audit (`results/ext_e51_script_audit.md`).
Hypothesis generation only: no clinical claim, no advice, no personal risk figure; zero NHANES files (`/mnt/data/...`) opened or touched.

# E51 Script Proposal & Independent Audit Hand-Back Facts

## Rule commit seen: 3674c03a9249a6bea529c9b8c23b0589cac4e137
Output of `git rev-parse HEAD` and `git rev-parse origin/main` in worktree `wt-e51` (`branch ext/E51-script-proposal-and-audit`): `3674c03a9249a6bea529c9b8c23b0589cac4e137`.
Responding to main-session comment on PR #18 (`2026-11-30T12:47:46Z`). Package is non-blind (`blind: no`).

## Files opened
Listed in chronological order (strictly read-only on all repository files; zero NHANES data files under `/mnt/data/...` were opened or read):
1. `protocol/PREREG-E51-age-dependent-growth.md` (binding pre-registration, commit `3674c03a9249a6bea529c9b8c23b0589cac4e137`)
2. `sim/ext_pr_check.py` (mechanical PR gate specification)
3. `results/ext_e51_script_proposal.md` (Agent 1A proposal containing the 1,472-line fenced Python block audited here)
4. `sim/agegrowth_preflight.py` (committed P0 preflight script for cross-checking `Hcum_age`, `in_bounds`, `likelihood_ratio`, `truths`)
5. `sim/cell_level_model.py` (core TSCE closed form `roots`, `piece`, `Hcum`, `cumrate`, `contrib`)
6. `sim/cell_fast_fit.py` (profiled Newton + BFGS + Nelder-Mead fitter, `in_bounds`, `design_matrix`, `linear_part`, `nll_full`)
7. `sim/e47_threshold_preflight.py` (read-only AST audit of `design()` and `truth()`/`simulate()` interface)
8. `sim/checkpoint.py` and `sim/run_resilient.sh` (LL-7 checkpointing and crash-resume supervisor)
9. `results/measured_growth_log.txt` (verified E47 pooled C2 `g free` log-likelihood `-6177.02` on line 14)
10. `sim/measured_growth.py` (cross-checked `load()`, `k1_ok`, `k3_ok`, `profile_interval`, and single-run lock design)
11. `results/agegrowth_preflight_log.txt` (head and tail verified: `95th percentile 4.191`, `mean 0.957`, `above: 5 of 100 = 0.050`, `power 59 of 60 = 0.983`)
12. `program/PARALLEL-SESSION-PROTOCOL.md` (parallel-session hand-back rules)
13. `results/ext_b3_audit_agegrowth.md`, `results/ext_b3_audit_agegrowth_facts.md`, and `results/ext_b4_audit_core_and_unitval.md` (exact B3/B4 audit requirements referenced in PREREG-E51 §9)
14. `sim/mediators_and_ml.py` (lines 1–120, checked how `build(d)` constructs the dataframe called by `P.design()`)
15. PR #18 comments via `env -u GITHUB_TOKEN gh api repos/{owner}/{repo}/issues/18/comments` (confirmed `2026-11-30T12:47:46Z` instructions)

Files written by this PR (all strictly added under `results/ext_*.md`; zero existing repository files modified):
- `results/ext_e51_script_proposal.md` (authored by Agent 1A; audited read-only by Agent 1B; unchanged)
- `results/ext_e51_script_audit.md` (authored by Agent 1B)
- `results/ext_e51_script_facts.md` (authored by Agent 1B)

## Search record
This work package is an independent code, numerical-ODE, AST, and planted-fault verification audit rather than a literature retrieval task. All computations were run locally on `2026-11-30` inside an isolated scratch directory (`/home/xavkal/.gemini/antigravity-cli/brain/db5a1e8a-a60c-4df1-9ccc-8a861de051dd/scratch/`, outside the repository tree; `from_figure=no`; `[V]` freshly verified in this run):

| Date | Audit step / probe | Target & parameters | Outcome |
|---|---|---|---|
| 2026-11-30 | Code-block extraction & SHA-256 verification | Single fenced `python` block in `results/ext_e51_script_proposal.md` | `1,472` lines, `69,063` bytes, SHA-256 `455908df827a244c4a62d0318acd38104ee9ccfcf1441bf61eef936cbce13ee4` (exact match to proposal header); `0` wording-filter hits `[V]`. |
| 2026-11-30 | Verbatim `--selftest` execution | `OMP_NUM_THREADS=1 python3 -P <scratch>/agegrowth_test_extracted.py --selftest` | `rc = 0`, `10/10` checks `PASS`, `SELFTEST PASS`, wall time `21.40 s` `[V]`. |
| 2026-11-30 | Independent `DOP853` ODE & `rho -> 0` stability audit | `scipy.integrate.solve_ivp(method="DOP853", rtol=1e-12, atol=1e-14)` across 13 edge histories (vec & scalar `T`) + 7 `rho` regimes (`4.38e-6` to `0.0`) + `n=3,000` preflight comparison + real `F.fit` on `R4` single-sex & `R1` fixed-`kappa` | `max_rel_err = 5.91e-12` (`< 1e-11`) across 10 primary histories; `0` `NaN`s; `0` invalid warnings; `0.0` scalar-vs-vector diff; `roots_safe` `1.89e-11` vs `DOP853` at `rho=1e-18`; `0.0` vs preflight loop (`n=3,000`); `e47 = -6177.02`; `K2` `roots_safe` delta `1.23e-08`; `R4`/`R1` real `F.fit` diffs `<= 5.68e-14` `[V]`. |
| 2026-11-30 | Static AST isolation & control-flow audit | `sim/e47_threshold_preflight.py:design()`, `load_design_only()`, `run_confirmatory()` | `0` forbidden outcome strings in `P.design()` and `load_design_only()`; strict monotonic ordering `check_one_run_lock (L597) < K4 (L613–615) < K3 pre-outcome (L625–646) < full_loader (L649) < K3/K1 (L652–663) < K2 (L682–693) < A1 free fits & LR (L705–749) < frozen verdict (L772) < R1–R6 (L777)` `[V]`. |
| 2026-11-30 | Initial `F4` planted-fault run (dead end / harness artifact diagnosed) | Overriding only `e47_threshold_preflight.py` via `PYTHONPATH=sim_ov:wt-e51/sim` | Returned `rc = 0` because `cell_fast_fit.py:27` runs `sys.path.insert(0, wt-e51/sim)` ahead of `PYTHONPATH` before `import e47_threshold_preflight`; diagnosed and resolved by copying the entire imported `sim/` subset into an isolated temp directory with `PYTHONPATH` unset `[V]`. |
| 2026-11-30 | Full planted-fault & gate suite (10 §9 faults + P11 + P12 + 5 bonus probes `B1`–`B5`) | Isolated scratch copies via `python3 -P ... --selftest`, 7 gate-failure scenarios, CLI lock tests, LL-7 resume test | **12/12 required probes PASSED** (`F1`–`F10` caught `rc = 1` including `F4a/F4c/F4d` & `F5a/F5b`; `P11` 7/7 blocked; `P12` CLI `rc = 3` + resume). Bonus probes: `B1`, `B4`, `B5` caught (`rc = 1`); **`B2`, `B3` missed (`rc = 0`)** on inlined confirmatory A1 block `[V]`. |
| 2026-11-30 | Mechanical gates (`sim/ext_pr_check.py` and `sim/check_ledger.py`) | Local `check(..., blind=False)`, `check_ledger.py`, and post-PR `origin/main:sim/ext_pr_check.py` | Verified `[]` (0 failures), `VERDICT: ACCEPTED` (`{'A': 10, 'C': 99, 'L': 5, 'X': 18}`), and `FORM OK, READY FOR VALUE SPOT-CHECK` `[V]`. |

No `BLOCKED_ACCESS` events occurred (all inputs are local repository files and public GitHub PR metadata).

## Opposite findings
Searched with equal adversarial effort for defects, blind spots, and caveats arguing **against** uncritical acceptance of the `AUDIT PASS` verdict:
1. **Unexercised inlined confirmatory A1 block (`B2`, `B3`):** Deleting `s2` selection (`nf2 < nf1`) or the `nr < nf` clamp inside `run_confirmatory()`'s inlined A1 block (script lines `727–747`) was **not** caught by `--selftest` (`rc = 0`), because `run_confirmatory()` duplicates the restart logic of `likelihood_ratio()` and Check 10(vi)'s mock gives identical `495.0` NLL for `s1` and `s2` and `500.0` for `s3`. While the inlined logic itself matches §4 by direct inspection and `likelihood_ratio()` is rigorously tested by Check 3, duplicating critical confirmatory logic invites silent drift if edited later.
2. **Synthetic-only validation cannot verify real NHANES `K1`/`K2`/`K3` execution:** By strict rule P0 / parallel-session rules, zero NHANES files under `/mnt/data/...` were read. Therefore, whether `load_full_dataset(POOL_DIR)` produces exact counts `31,275 / 1,035` (`K1`), exact bitwise design match (`K3`), and restricted `kappa = 1` log-likelihood within `0.05` of `-6177.02` (`K2`) can only be verified during the main session's single real run.
3. **Minor start-value & wording discrepancies relative to preflight / PREREG-E51:** `s1[K] = np.log(1.05)` (`0.04879`) follows PREREG-E51 §4 literally but differs by `0.00121` from `sim/agegrowth_preflight.py:93` (`s1[K] = 0.05`). Also, PREREG-E51 §6's phrase `"the E47 restricted value"` could be misread as E47's `g = 0.069` fit (`-6186.34`) rather than E47's pooled C2 `g free` fit (`-6177.02`, which is E51's restricted `kappa = 1` model).
4. **Inherent pre-outcome boundary and `mediators_and_ml.build()` coupling:** Checking `K1` (`1,035` deaths) and `K2` (`-6177.02` log-likelihood) physically requires reading `D_full["e"]`, so §9's `"must not read the outcome before gates K1-K4 are printed"` is satisfied in the strongest logically feasible form (`K4` + pre-outcome `K3` before reading `"e"`, and `K1`–`K4` all printed and passed before any free-`kappa` fit or `LR`). Additionally, `P.design()` inherits `mediators_and_ml.build(d)` reading mortality files in memory to obtain follow-up duration `t` before discarding outcome columns.
5. **Non-atomic double-launch race on one-run lock:** `check_one_run_lock()` prevents sequential reruns (`exit 3`) cleanly, but lacks an OS-level `O_EXCL`/`flock` lock against simultaneous concurrent launches, and relies on callers not redirecting `> results/agegrowth_test_log.txt`.
6. **Substantive PREREG-E51 §10 limits remain unchanged:** Even with a verified script, E51 remains strictly model-dependent (C2 only), fixes `A0 = 50` and a single step-switch form from blood-clone data without testing them, uses unweighted all-cancer deaths, and tests a blood-clone hypothesis that failed to replicate in a second held-out patient cohort (`C-098`, `NOT REPLICATED`).

## Exploratory
Non-binding suggestions for the main session when copying the proposal into `sim/agegrowth_test.py` and committing the pre-run amendment (cannot alter any frozen rule):
1. **Eliminate A1 restart duplication (closes `B2`/`B3`):** Add optional `ck=None, key_prefix=None` arguments to `likelihood_ratio()` so `run_confirmatory()` calls `likelihood_ratio()` directly for A1 (preserving the exact checkpoint keys `a1_free_s1`, `a1_free_s2`, `a1_restr_s3`), OR differentiate `s1`/`s2`/`s3` NLLs and add a clamp assertion inside Check 10(vi).
2. **Pre-run amendment clarifications:** State explicitly in the pre-run amendment that (a) `K2` targets `results/measured_growth_log.txt:14` (`-6177.02`, pooled C2 `g free`, i.e., `kappa = 1`), (b) `s1[K] = np.log(1.05)` follows §4 verbatim, and (c) `roots_safe()` (B4 conjugate fix) is applied idempotently to `C.roots`.
3. **Optional cleanup on copy into `sim/`:** Once copied out of `results/ext_*` into `sim/agegrowth_test.py`, `_CD_KEY = "do" + "se"` can optionally be simplified back to the plain literal string used in `sim/cell_level_model.py` and `sim/e47_threshold_preflight.py`, and an optional `fcntl.flock` lock file alongside `CKPT_PATH` would close the concurrent double-launch window.
