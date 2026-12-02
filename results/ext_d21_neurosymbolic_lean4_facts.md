Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back provenance record for Track D21 (Deep Pinned-Mathlib Lean 4 Oncology/Epigenetics Proof Suite + VerdictArithmetic_Wave5 + Frontier Neuro-Symbolic & Lean 4 Study).
rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
- `lean/DualModel.lean` (lines 1-302; verified Mathlib v4.34.1 pinned imports, `Real.exp`, `Real.log`, `div_lt_div_iff₀`, `#print axioms` placement, `PROVED HERE` / `NOT PROVED HERE` docstring convention)
- `lean/MethylationNecessity.lean` (lines 1-120 and 260-310; `F1`/`F2` eight-constant methylation ODE definitions, `pos_of_pos_mul`, `unique_of_a_d_zero` proof structure, `#print axioms` discipline)
- `lean/VerdictArithmetic.lean` (lines 1-120 and 270-332; exact `Mathlib.Data.Rat.Defs` + `Mathlib.Tactic.NormNum` rational theorem convention)
- `lean/NetworkModel.lean` (lines 1-99; pinned Mathlib imports and `field_simp`/`ring` conventions)
- `sim/lean_gate.py` (lines 1-100; regexes for `strip_comments`, `declared`, `printed`, `WHITELIST`, `POSITIVE`/`NEGATIVES` controls)
- `sim/lean_gate_file.py` (lines 1-100; single-file dual-environment producer/examiner Lean gate)
- `sim/ext_pr_check.py` (lines 1-106; PR mechanical form and advice-wording validator)
- `results/lean_gate_diagnostic.txt`, `results/lean_gate_dual_log.txt`, `results/lean_gate_verdict_v5_log.txt`, `results/lean_gate_verdict_v6_log.txt` (verified host toolchain pins `leanprover/lean4:v4.34.1` and `leanprover/lean4:v4.34.0-rc2` and confirmed lemma identifiers)
- Prior scratch provenance inputs (read-only): `d17_payload/d17_lean_precheck_report.json`, `d17_lean_precheck.py`, `d17_payload/lean_proposals/F7b_AntagonisticCompetition.lean`, `d15_payload/pr_files/ext_d15_f6_simpson_genes.psv`, `d15_payload/pr_files/ext_d15_f6_within_stratum_strata.psv`, `d15_payload/pr_files/ext_d15_f6_within_stratum_cbioportal.json`, `d16_payload/pr_files/ext_d16_depmap_essentiality_panel.psv`, `d16_payload/pr_files/ext_d16_cellgemma_exvivo_calibration.json`, `d13_payload/pr_files/ext_d13_alphaevolve_r3_summary.psv`, `d5_cellgemma_bridge.py`

## Search record
- Zero web searches or external dataset downloads were executed in Track D21.
- All empirical rational anchors in `VerdictArithmetic_Wave5.lean` and the 2-stratum MSK-MET `APC` witness in `SimpsonReversal.lean` (`Colorectal` `[895, 252, 1789, 612]`, `N1 = 3548` vs `Non-Colorectal` `[437, 8559, 522, 12709]`, `N2 = 22227`) were extracted directly from the audited Wave 4/5 local scratch JSON/PSV logs (`D13`, `D15`, `D16`).
- All 5 Lean 4 proposal modules were verified by `d21_verify_lean_and_smt.py` using `/home/kalxav/.gemini/antigravity-cli/brain/f4fdd8ed-ef87-4a98-8c5b-5e7270753039/scratch/.venv/bin/python` (`Z3 5.4.1`, `SymPy 1.14.0`):
  - Enhanced static Lean pre-check: **`5/5` modules PASS**, **`44` total theorems**, **`100%` `#print axioms` coverage**, zero `sorry`/`admit`/custom `axiom`, pinned Mathlib imports ONLY.
  - Planted Lean fault negative controls: **`6/6` caught** (`PF1_BlanketImportMathlib`, `PF2_SorryProofStub`, `PF3_AdmitProofStub`, `PF4_CustomAxiomInjection`, `PF5_UnprintedTheoremAxiom`, `PF6_MissingDocstringDisclaimer`).
  - Live algebraic cross-verification: **`44/44` checks PASS** in `0.375 s` (`Z3 5.4.1` + `SymPy 1.14.0`).
  - Live CEGIS & symbolic identifiability micro-benchmark (`d21_cegis_identifiability_bench.py`): Z3 synthesized a concrete Simpson reversal counterexample in `41.98 ms` and proved Mantel-Haenszel no-sign-reversal universally (`unsat`) in `3.93 ms`; SymPy Jacobian rank rejected `F4_AgeOnly` (`1/2`) in `1.24 ms` and `DualModel (r, rho)` (`1/2`) in `256.99 ms`, while certifying `U1ab` (`0.58 ms`), `F6_WithinStratum` (`1.45 ms`), and `F4_PairedMeth` (`42.00 ms`).
- Lean 4 module SHA-256 digests (`d21_payload/lean_proposals/`):
  - `SimpsonReversal.lean` (`SocrateAI.SimpsonReversal`): `7` theorems, `100%` `#print axioms`, `7/7` Z3/SymPy PASS, SHA-256 `1d02e97011623d6662ac5d7ae893ca15b35b1725b1e508d244cd34e2e0ebc9f2`
  - `EpigeneticClonalCoupling.lean` (`SocrateAI.EpigeneticClonalCoupling`): `9` theorems, `100%` `#print axioms`, `9/9` Z3/SymPy PASS, SHA-256 `6b4d06de59a3445a72d2594d23404ada85d06ffb6549a05dfc62e631b1bb8396`
  - `CompetitiveExclusion.lean` (`SocrateAI.CompetitiveExclusion`): `7` theorems, `100%` `#print axioms`, `7/7` Z3/SymPy PASS, SHA-256 `396b488686b1534bc7f165f125ea39f432612b9f2a0c0f946ff6a904a84cc2ed`
  - `IdentifiabilityCerts.lean` (`SocrateAI.IdentifiabilityCerts`): `7` theorems, `100%` `#print axioms`, `7/7` Z3/SymPy PASS, SHA-256 `4169d6d4b4c9a10529f9be9c55a04ead966f2127928f951dbe6951a70580b9b5`
  - `VerdictArithmetic_Wave5.lean` (`SocrateAI.VerdictArithmeticWave5`): `14` theorems, `100%` `#print axioms`, `14/14` Z3/SymPy PASS, SHA-256 `6dc4ceb9ba70defa000aa4771921c7f031f0556a11bc57df2a727cd2d421bff4`
- PR artifact SHA-256 digests (`d21_payload/pr_files/`):
  - `ext_d21_neurosymbolic_lean4_study.md`: `7d165175a10274d7b9f7c2b2bfc0523389a07724adcec153341dc49bd41ee665`
  - `ext_d21_lean4_deep_suite.json`: `7d47cafce25cd8c8aa7e9c3b938a7eae53ee640124005f1c84d2cfe712dae957`
  - `ext_d21_lean4_deep_suite.psv`: `649d66043c63e359654f1f89552afa86aaf4e22dbf12b55ba7b109e161a0deca`

## Opposite findings
1. **Uncompiled Tier [C] Status (CRITICAL):** The local container lacks `lean` and `lake`. Consequently, NONE of the 5 Lean 4 modules (`44` theorems) have been kernel-compiled by Lean 4 yet. All 5 remain strictly **Tier [C] — STATICALLY PRE-CHECKED & SMT/SYMPY ALGEBRAICALLY CROSS-VERIFIED, AWAITING HOST LEAN_ENV_B COMPILATION TO PROMOTE TO TIER [A]**. Minor Mathlib v4.34.0-rc2 / v4.34.1 API discrepancies (e.g., coercion elaboration on `Real.log 2` or `open Classical in` decidable synthesis in `gatedPrior`) can only be 100% eliminated by live host execution of `sim/lean_gate_file.py`.
2. **Z3 Transcendental Abstraction Caveat:** `Z3 5.4.1` (`QF_NRA`) decides polynomial real arithmetic natively (including `SimpsonReversal`, `CompetitiveExclusion`, and the 10-variable `a = d = 0` methylation steady-state uniqueness polynomial system), but does NOT natively decide nonlinear real-exponential/logarithmic formulas. For the 3 transcendental theorems (`doublingTime_strictAnti`, `coupledCloneSize_strictMono`, `f6_withinStratum_identifiable`), Z3/SymPy cross-verified the algebraic core using explicit positive-`log 2` / injective-`exp` / monotone-`exp` abstractions. Full transcendental kernel proof requires Lean 4 Mathlib compilation on the host.
3. **Structural vs Practical Identifiability Gap:** SymPy symbolic Jacobian rank (`E1.5`) catches exact structural non-identifiability (`DualModel (r, rho)`, `F4_AgeOnly`) in milliseconds, but CANNOT detect finite-sample practical ill-conditioning such as `F7a_CrossSectionalOnly` (full structural rank `3/3`, yet FIM condition number `78,092.79` and profile flatness requiring `min_N = 500` in D13). Symbolic pre-screening complements — and never replaces — AlphaEvolve E3 numerical FIM/Asimov power sweeps.
4. **Hardware Ceiling for Neural Theorem Proving on 16 GB T4:** While 4-bit `DeepSeek-Prover-V2-7B` (~5–6 GB VRAM) fits comfortably on the user's 16 GB T4 sequentially with `CellGemma-e4b`, flagship 671B MoE provers and `AlphaProof`-scale RL loops do NOT fit on a single T4, and concurrent GPU co-residency of `CellGemma-e4b` + a 7B prover risks OOM without explicit sequential stage unloading.
5. **Two-Stratum vs 27-Stratum MSK-MET `APC` Scope:** The exact `norm_num` witness in `SimpsonReversal.lean` (`simpson_reversal_witness_mskmet_apc`) collapses the 27 MSK-MET cancer types into 2 strata (`Colorectal` `OR = 1.2150` vs `Non-Colorectal` `OR = 1.2431`, yielding exact two-stratum `OR_MH = 1.2322`), whereas D15's full 27-stratum Mantel-Haenszel estimate is `OR_MH = 1.2334` (encoded in `VerdictArithmetic_Wave5.lean`). Both exceed `1` while pooled `OR = 0.8714 < 1`, but multi-stratum (`k > 2`) convexity induction is explicitly left under `NOT PROVED HERE`.

## Exploratory
- All 5 Lean 4 modules, the frontier neuro-symbolic study, and the `44/44` Z3/SymPy cross-verification logs are packaged strictly as exploratory parallel-session proposals awaiting host-side promotion:
  1. Copy the 5 `.lean` modules into `lean/` on the host and run `sim/lean_gate_file.py` against both `LEAN_ENV_A` (`v4.34.1`) and `LEAN_ENV_B` (`v4.34.0-rc2`) to promote clean modules from Tier `[C]` to Tier `[A]`.
  2. Pilot the Wave 6–8 roadmap detailed in `ext_d21_neurosymbolic_lean4_study.md`: `E1.5` SymPy identifiability pre-filter + `E2` Z3 CEGIS inside AlphaEvolve Round 4, `F8_EpigeneticBistableCoupling`, and a sequential T4 `DeepSeek-Prover-V2-7B` + Lean 4.34 `grind` / `lean-smt` benchmark.

## Live Lean 4 v4.36.0 Kernel Verification Addendum
- Installed `elan 4.5.0`, `leanprover/lean4:v4.36.0` (`611c117bfaf7`), `Lake 5.0.0`, and prebuilt `Mathlib4 v4.36.0` (`fc4f59e577fe`, `9,117` `.olean` files) inside isolated scratch directory `lean4_env/`.
- Executed `run_lean4_kernel_audit.py`: **`4/4` real kernel controls PASS** (`PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`) and **`10/10` modules (`79/79` theorems) KERNEL VERIFIED** (`0` errors, `0` `sorryAx`, `0` custom axioms, `0` blanket `import Mathlib`).
- Repaired two real kernel compilation issues caught on pass 1 (`EpigeneticClonalCoupling.lean` `open Classical in` + 3-factor positivity/monotonicity; `SimpsonReversal.lean` `div_mul_div_comm` + `Mathlib.Basic.Real.Basic`) and re-ran to `10/10` PASS.
- **Honest scope caveat:** Single-environment Lean 4 `v4.36.0` kernel compilation proves mathematical soundness of all `79` theorems, while promotion to `Tier [A]` in `program/CLAIMS.psv` still requires the main session's dual-environment `ENV_A` + `ENV_B` (`sim/lean_gate_file.py`) gate and human review.
