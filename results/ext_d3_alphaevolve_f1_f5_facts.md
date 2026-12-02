Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, execution record, provenance, and opposite findings for Stream D3 (`results/ext_d3_alphaevolve_f1_f5_sandbox.md` and `results/ext_d3_alphaevolve_f1_f5_results.json`).
Research infrastructure and hypothesis generation only (`layers/POLICY.md`); zero NHANES, SEER, or real cohort outcomes accessed or fitted.

# Hand-Back Facts: Stream D3 (Operational AlphaEvolve / MAP-Elites Cascade `E0`–`E4` for `F1`–`F5`)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D3 is `blind: no` (architecture & synthetic sandbox implementation; zero real data or outcomes touched). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `results/ext_d2_alphaevolve_socrateai_design.md` and `results/ext_d2_alphaevolve_socrateai_design_facts.md` (PR #23 D2 specification)
2. `sim/cell_level_model.py` (parameter indices `0..10` and baseline TSCE equations)
3. `sim/ext_pr_check.py` (mechanical PR form gate)
4. `program/PARALLEL-SESSION-PROTOCOL.md` (parallel-session boundaries)
5. `docs/AMELIORATIONS-VUE-GLOBALE.md` (§3.3 mandatory 1-parameter rival & §3.4 planted-fault rules)
6. `layers/unit_validation/GATE.md` (layer-1 unit targets `U0`–`U9`)

Zero protected files were modified and zero files under `/mnt/data/...` were accessed.

## Deliverables written
- `results/ext_d3_alphaevolve_f1_f5_sandbox.md` — Complete runnable Python module (SHA-256 `4a9b94cec00bde65c3a6493f011be9bc14d049b790c4d18ab44350612fb443a2`) implementing Gates `E0`–`E4`, `F1`–`F5`, 5 mandatory 1-parameter rivals, Lean 4 targeted-import obligation emitters, MAP-Elites archive, and 6 planted-fault negative controls.
- `results/ext_d3_alphaevolve_f1_f5_results.json` — Exact machine-readable metrics from the scratch verification run (`[V]`, `from_figure=no`).
- `results/ext_d3_alphaevolve_f1_f5_facts.md` — This hand-back document.

## Search record
Stream D3 is a local numerical-ODE, identifiability, and planted-fault engineering package (no external literature API queries; zero `BLOCKED_ACCESS` events). All computations executed on `2026-12-02` in an isolated scratch Python 3.12.13 venv (`numpy 2.5.5`, `scipy 1.18.1`, outside the git tree; `[V]` freshly verified):

| Date | Run / Audit Step | Parameters | Outcome (`[V]`) |
|---|---|---|---|
| 2026-12-02 | Initial scratch `--selftest` run | `F1`–`F5` + `6` planted faults, `n_syn=1,200`, `n_worlds=8` | Caught two harness bugs: (i) `np.log(beta)` warning in `tsce_piece_safe` when `beta=0`, (ii) `E2` Lean check matched `"sorry"` inside a `-- zero sorry` comment. Both fixed cleanly. |
| 2026-12-02 | Final verified `--selftest` & JSON dump (`d3_results.json`) | `F1`–`F5` + 5 rivals + `6` planted faults, `DOP853` (`rtol=1e-10, atol=1e-14`), conjugate `tsce_roots_safe` (`rho=1e-18`) | `SELFTEST PASS` (`rc=0`); `6/6` planted faults caught; `F1` & `F3` PASS all 5 gates and enter MAP-Elites Archive; `F2` caught by `E2` & `E3`; `F4` & `F5` caught by `E3` (`PROFILE_FLAT`). |
| 2026-12-02 | Mechanical form & ledger gates | `sim/ext_pr_check.check()` and `sim/check_ledger.py` | `0` form failures (`FORM OK`); `VERDICT: ACCEPTED`. |

## Opposite findings
Adversarial limitations and genuine negative diagnostics observed in the sandbox itself:
1. **Single-compartment `F2` fails Gate `E2` (`NEGATIVE SHARE FLAG`):** Applying `-beta / (s + 10)` to total post-cessation growth `g` causes former-smoker hazard to drop below never-smoker hazard; only an explicit excess-hazard or two-compartment formulation preserves the biological bracket $h_n \le h_f \le h_c$.
2. **Three of five candidate families (`F2`, `F4`, `F5`) fail Gate `E3` (`PROFILE_FLAT`) at `180` synthetic all-cancer events:** This directly demonstrates that biologically plausible cellular models can remain structurally unidentifiable on modest all-cancer mortality samples (`F4` `cond = 324,393`, collinear with `g`; `F2` `flat = 1.000`; `F5` `flat = 0.800`), reinforcing `AMELIORATIONS-VUE-GLOBALE.md` §5 and the need for site-specific (`S2`) or healthy-tissue (`E4`) data.
3. **Strong synthetic `F3` score (`LR_alt = 248.4`) is an artifact of synthetic effect size (`eta_g = 0.35` on standardized `infl`) and does NOT bypass real-world confounding:** As documented in `E27` (`C-053`) and Ferrucci 2005 (`PMID:15572589`), real CRP/inflammation is strongly shared with non-cancer mortality and cardiovascular frailty, so synthetic identifiability never implies biological causality.
4. **Gate `E4` here is strictly a synthetic-fixture self-test:** Per `program/PARALLEL-SESSION-PROTOCOL.md` §1, zero real retrieved healthy-tissue values (`A1v2`, `U4v2`, `A6`) were fitted; real Gate `E4` evaluation requires a main-session frozen rule.
5. **Lean 4 stubs are syntactic obligations only:** They were checked lexically (targeted import, zero `sorry`/`admit`), not compiled through `lake env lean` / `sim/lean_gate_file.py` (Lean 4 toolchain is not installed on this parallel-session machine).

## Exploratory
Not requested, exploratory (cannot alter any frozen rule):
- **Recommended next step for the main session:** Copy the audited code block into `tools/evo_sandbox/alphaevolve_f1_f5_cascade.py`, compile the emitted Lean 4 obligations through `sim/lean_gate_file.py`, refactor `F2` onto the two-compartment excess-hazard layer so it clears Gate `E2`, and run a formal Rule P0 preflight on real covariates for **F1** (`LogisticNicheDecel`) vs E51's step-at-50 rival as the cleanest next pre-registration candidate.
