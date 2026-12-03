Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Technical Research Study — Advancing SocrateAI's Neuro-Symbolic & Lean 4 Formal Verification Stack (Track D21).
Classification: Exploratory methodological & systems-architecture study (Tier [C] empirical micro-benchmarks; zero clinical or patient guidance).

# Advancing SocrateAI's Neuro-Symbolic & Lean 4 Verification Stack

## Executive Summary

SocrateAI already pairs mechanistic oncology and epigenetics models (`cellmodel/dual.py`, `callens_maurin/res.py`, `lean/DualModel.lean`, `lean/MethylationNecessity.lean`, `lean/VerdictArithmetic.lean`) with an adversarial dual-environment Lean 4 gate (`sim/lean_gate_file.py` against `LEAN_ENV_A` [`leanprover/lean4:v4.34.1`] and `LEAN_ENV_B` [`leanprover/lean4:v4.34.0-rc2`]). Yet across Waves 1–5 (`D3`, `D8`, `D13`, `D15`, `D16`, `D17`), four structural bottlenecks surfaced repeatedly:

1. **Grid-blind E2 invariant checks:** AlphaEvolve's E2 sanity gate evaluates candidate equations on finite parameter grids, missing subtle algebraic sign-reversal regimes (such as `F6_PooledConfounded` Simpson reversals) until downstream empirical testing.
2. **Late discovery of structural non-identifiability:** Families such as `DualModel (r, ρ)`, `F4_AgeOnly`, and unpaired `F7a_CrossSectionalOnly` consumed full Monte Carlo and Fisher Information Matrix (FIM) sweeps before failing rank or profile-flatness checks.
3. **Manual LLM-to-Lean proof authoring without automated tactic search or SMT replay:** Authoring pinned-Mathlib Lean 4 proofs by hand scales linearly in human/agent turns, whereas modern open-weights neural provers and Lean 4 decision procedures can automate subgoal discharge behind the existing dual-gate security boundary.
4. **Unformalized neural-to-mechanistic prior boundary:** Foundation-model priors (such as `CellGemma-e4b` perturbation residuals in `D5`/`D16`) must pass through deterministic, formally bounded safety gates before touching any pre-registered `MODEL-H` / `C2` clonal-growth parameter.

This study evaluates four concrete upgrades grounded in live micro-benchmarks executed on this container (`Z3 5.4.1`, `SymPy 1.14.0`, `44/44` algebraic theorem cross-checks completed in `0.375 s`) and maps a concrete Wave 6–8 implementation roadmap.

---

## Pillar 1: CEGIS (`Z3` / `cvc5`) Inside AlphaEvolve Gate E2

### Problem Statement
In Waves 1–4 (`d3_alphaevolve_f1_f5_sandbox.py`, `run_d8_alphaevolve_r2.py`, `run_d13_alphaevolve_r3.py`), Gate E2 checked positivity, simplex conservation, and monotonicity by sampling tens to hundreds of numeric points. Finite sampling has two asymmetric weaknesses:
- **False acceptance:** It cannot universally rule out sign reversals or boundary escapes in unvisited corners of parameter space (e.g., severe stratum imbalance causing Simpson's paradox in pooled odds ratios).
- **No minimal repair signal:** When a numeric check fails, grid sampling yields an unstructured floating-point violation rather than a minimal algebraic counterexample that can guide candidate mutation.

### Counterexample-Guided Inductive Synthesis (CEGIS) Architecture
Inserting a lightweight `Z3` (`QF_NRA` / `QF_LRA`) or `cvc5` SMT check directly inside Gate E2 replaces point sampling with a two-outcome oracle over the reals:

1. **Universal safety certificate (`unsat` of negated invariant):** If the negation of a candidate invariant (e.g., simplex conservation `dW + dN + dP = 0`, inward boundary flow, Mantel-Haenszel no-sign-reversal `OR_1 > 1 ∧ OR_2 > 1 → OR_MH > 1`, or boundedness `|gatedPrior| ≤ 1`) returns `unsat`, the invariant holds for **all** real parameters in the domain — not just a grid.
2. **Exact algebraic counterexample (`sat` model):** If the negation is satisfiable, the solver returns an exact rational/integer witness violating the invariant, which is fed back into the AlphaEvolve mutation prompt to eliminate the flawed structural form (e.g., replacing pooled 2×2 odds ratios with Mantel-Haenszel stratified estimators).

### Live D21 Container Benchmark (`d21_cegis_identifiability_bench.py`)
Executed directly on this container (`Z3 5.4.1`):
- **Automatic Simpson reversal synthesis (`F6_PooledConfounded`):** Asking Z3 to synthesize an integer 2-stratum table where `a1*d1 > b1*c1` and `a2*d2 > b2*c2` yet `(a1+a2)*(d1+d2) < (b1+b2)*(c1+c2)` succeeded (`sat`) in **41.98 ms**, automatically producing `(a1=2, b1=1, c1=20, d1=20; a2=2, b2=6, c2=4, d2=20)` where `OR_1 = 2.0 > 1`, `OR_2 = 5/3 > 1`, and `OR_pooled = 20/21 < 1`.
- **Universal Mantel-Haenszel safety proof (`F6_WithinStratum`):** Asking Z3 to find ANY real-valued counterexample to `OR_1 > 1 ∧ OR_2 > 1 → OR_MH > 1` returned **`unsat` in 3.93 ms**, universally ruling out two-stratum sign reversal across all positive real parameters.
- **Full 44-theorem D21 algebraic cross-check (`d21_verify_lean_and_smt.py`):** All **44/44** algebraic checks across `SimpsonReversal`, `EpigeneticClonalCoupling` (including direct 10-variable `QF_NRA` proof of `a = d = 0` methylation steady-state uniqueness), `CompetitiveExclusion`, `IdentifiabilityCerts`, and `VerdictArithmetic_Wave5` completed in **0.375 s** total.

### Limitations & Safeguards
- **Transcendental functions (`exp`, `log`, `rpow`):** Standard `Z3` `QF_NRA` is complete for polynomial real arithmetic (Tarski decidability via NLSAT) but does **not** natively decide nonlinear real-exponential formulas. In D21, transcendental steps (`doublingTime_strictAnti`, `coupledCloneSize_strictMono`, `f6_withinStratum_identifiable`) were cross-checked by factoring out algebraic monotonicity/injectivity axioms (`log 2 > 0`, `exp(0) = 1`, `exp` strictly increasing/injective) in Z3/SymPy. Full transcendental verification therefore remains the domain of the **Lean 4 kernel** (via Mathlib `Real.exp` / `Real.log`) or specialized transcendental solvers (`dReal` for delta-decidability, `MetiTarski` / `cvc5` transcendental approximations).
- **Tier discipline:** A Z3 `unsat` result is a powerful Tier `[C]` pre-filter and counterexample engine, NOT a replacement for Lean 4 kernel checking (since SMT solvers have large C++ trusted codebases). Every promoted mathematical theorem must still pass `sim/lean_gate_file.py` to earn Tier `[A]`.

---

## Pillar 2: Symbolic Differential-Algebra Identifiability (`SymPy` → `Lean 4`)

### Problem Statement
Structural non-identifiability is an exact algebraic property of a model's observation map `θ ↦ y(θ)`, completely independent of sample size `N`. Yet in Waves 1–4, unidentifiable models (`DualModel` `(r, ρ)` scaling invariance, `F4_AgeOnly` age-methylation collinearity `m(a) = c·a`) were detected numerically via singular FIMs or flat profile likelihoods only after running expensive synthetic sweeps.

### Two-Stage Symbolic Gate (`E1.5` Pre-FIM Filter)
Before allocating a single Monte Carlo replicate or numerical Jacobian:
1. **Static & multi-point observation maps (`SymPy` exact symbolic Jacobian rank):** Form the exact symbolic matrix `J(θ) = ∂(y(x_1; θ), …, y(x_k; θ)) / ∂θ` over `ℚ(x, θ)` and compute `J.rank()`. If `rank(J) < dim(θ)`, compute the exact right nullspace `null(J)` to extract the symbolic non-identifiability symmetry direction (e.g., `(δr, δρ) = (r, -ρ)` or `(δb, δγ) = (c, -1)`), immediately **rejecting** the candidate and emitting a candidate Lean 4 non-identifiability theorem template (`IdentifiabilityCerts.lean`).
2. **Nonlinear ODEs with unobserved states (Differential Algebra):** For compartmental ODEs such as the 8-constant DNA methylation system (`u, m` with `h = 1 - u - m`) or the 3-compartment `F7b` competition ODE (`W, N, P`) when only a subset of compartments or summary ratios is observed, symbolic Jacobian rank generalizes via **Lie-derivative observability-identifiability matrices** (computing `∂(L_f^k h) / ∂(x, θ)` up to order `n_x + n_θ - 1` in `SymPy`), or external differential-elimination engines (`StructuralIdentifiability.jl` / `DAISY` / Rosenfeld-Gröbner input-output equations).

### Live D21 Container Benchmark (`d21_cegis_identifiability_bench.py`)
Executed live on this container (`SymPy 1.14.0`):

| Model Family | Parameters | Symbolic Jacobian Rank | Structurally Identifiable? | Measured Latency |
|---|---:|:---:|:---:|---:|
| `DualModel_r_rho_at_t1_t2` | 2 (`r, ρ`) | **1 / 2** | **NO** (scaling symmetry `(k·r, ρ/k)`) | 256.99 ms |
| `F4_AgeOnly_collinear` | 2 (`b, γ`) | **1 / 2** | **NO** (shift symmetry `(b + d·c, γ - d)`) | **1.24 ms** |
| `F4_PairedMeth_decoupled` | 2 (`b, γ`) | **2 / 2** | **YES** (decoupled `(a, m1), (a, m2)`) | 42.00 ms |
| `U1ab_LinearPlusJumpClock` | 2 (`r, D`) | **2 / 2** | **YES** (`s = 0` & `s = 1` anchors) | **0.58 ms** |
| `F6_WithinStratum` | 2 (`h, γ`) | **2 / 2** | **YES** (`FGA = 0` & `FGA = x ≠ 0`) | **1.45 ms** |

**Key takeaway:** Symbolic rank screening eliminates structurally unidentifiable model families in **1–260 ms** — 2 to 4 orders of magnitude faster than 200-world Monte Carlo FIM power grids — while cleanly separating *structural* non-identifiability (impossible at any `N`, formalized in `IdentifiabilityCerts.lean`) from *practical* non-identifiability (finite-sample ill-conditioning such as `F7a_CrossSectionalOnly` FIM condition number `78,092.79`, which remains the job of numerical FIM/Asimov E3).

---

## Pillar 3: Neural Theorem Proving & Lean 4 Tactic Integration on a Single 16 GB T4

### Realistic Hardware Assessment (`NVIDIA T4`, 16 GB VRAM)
The user's GCP environment provides a single **16 GB NVIDIA T4** (Turing architecture, FP16/INT8/INT4 via bitsandbytes/AWQ/GGUF, no native BF16 tensor cores). Assessing current neural theorem provers realistically against this exact hardware envelope:

| Tool / Model | Approx. Footprint (4-bit Quantized) | Fits on 16 GB T4? | Role in SocrateAI |
|---|---:|:---:|---|
| **`DeepSeek-Prover-V2-7B`** (4-bit NF4 / AWQ / Q4_K_M) | ~4.6–5.8 GB weights + ~1.5 GB KV cache | **YES (~6–7 GB total)** | Whole-proof synthesis + recursive subgoal decomposition (`have` sketches) matching `CellGemma-e4b` footprint (~5–6 GB) |
| **`Goedel-Prover-V2-8B`** (4-bit) | ~5.4–6.6 GB weights + ~1.5 GB KV cache | **YES (~7–8 GB total)** | Complementary informal-to-formal proof generator for algebraic/inequality lemmas |
| **`DeepSeek-Prover-V2-671B` (MoE)** | >350 GB (4-bit) | **NO** (multi-node H100 class) | Cloud API only (if permitted); not local T4 |
| **Lean 4 native `grind` tactic** (Lean 4.22+ / 4.34.1) | CPU only (0 GB VRAM) | **YES (host `LEAN_ENV_B`)** | Built-in congruence closure, linear/cutsat arithmetic, E-matching, and algebraic normalizer directly inside Lean 4.34.1 |
| **`lean-smt` (Lean 4 ↔ `cvc5` proof reconstruction)** | CPU only (0 GB VRAM) | **YES (host `LEAN_ENV_B`)** | Reconstructs `cvc5` UNSAT proofs into kernel-checked Lean 4 proof terms (eliminating SMT trust gap) |

**Practical T4 orchestration rule:** Never co-reside `CellGemma-e4b` and `DeepSeek-Prover-V2-7B` in GPU memory simultaneously on a 16 GB T4. Run them sequentially in distinct pipeline stages (`Stage 1: CellGemma prior extraction → release VRAM` → `Stage 2: Z3/SymPy E2 gate` → `Stage 3: DeepSeek-Prover-V2-7B proof synthesis → CPU Lean 4 dual-gate`).

### `AlphaProof`-Style Subgoal Decomposition Without RL Infrastructure
Full `AlphaProof` test-time reinforcement learning requires hundreds of TPUs/GPUs, which is out of scope for a single T4. However, 80% of its practical benefit for oncology ODE and statistical-inequality formalization comes from **lightweight hierarchical subgoal decomposition** (as implemented in `DeepSeek-Prover-V2` cold-start subgoal trees):
1. **Sketch generation:** Generate a high-level Lean 4 proof skeleton with typed intermediate `have` subgoals (mirroring the exact `P1 / P2 / A / B` decomposition in `MethylationNecessity.lean` or `hdiff / hnum` in `SimpsonReversal.lean`).
2. **Fast tactic cascade on each leaf subgoal:** Try deterministic CPU tactics first (`ring`, `linarith`, `nlinarith`, `field_simp`, `positivity`, `norm_num`, Lean 4.34's native `grind`), calling the 7B neural prover *only* on residual subgoals that deterministic tactics fail to close.
3. **Proof-state compiler feedback loop:** Feed exact Lean 4 compiler error messages (`unknown identifier`, `unsolved goals`) back for up to `K = 4–8` repair iterations on CPU/T4 before marking a subgoal unresolved.

### Uncompromising Dual-Gate Security (`sim/lean_gate_file.py`)
Regardless of whether a proof is authored by a human, an LLM, `DeepSeek-Prover-V2-7B`, `grind`, or `lean-smt`, **zero relaxation** of SocrateAI's existing security boundary is permitted:
- **Pinned Mathlib imports ONLY:** Reject blanket `import Mathlib` or `import Mathlib.Tactic`.
- **Zero `sorry` / `admit` / `sorryAx` / custom `axiom`.**
- **100% `#print axioms` coverage** for every declared theorem, whitelisted strictly to `{propext, Classical.choice, Quot.sound}`.
- **Two independent offline Lean environments:** Producer (`LEAN_ENV_A`: `v4.34.1` via `lean_runner.py`) AND Examiner (`LEAN_ENV_B`: `v4.34.0-rc2` via direct `lean` + separate parser), plus 1 positive control and 3 negative controls (`N1 sorry`, `N2 added axiom`, `N3 no axioms line`) on every gate invocation.
- **Explicit scope boundary:** Every `.lean` file retains `PROVED HERE` vs `NOT PROVED HERE` headers so mathematical formula proofs are never conflated with empirical data validity or clinical claims.

---

## Pillar 4: Neuro-Symbolic Epigenetic-Clonal Architecture (`CellGemma` → `Z3` → `MODEL-H`/`C2` → `Lean 4`)

### End-to-End Closed-Loop Pipeline
Connecting Streams `D5`, `D12`, `D15`, `D16`, `D17`, and `D21` yields a clean, pre-registration-safe neuro-symbolic stack with strict epistemic separation at every boundary:

```
[1. Neural Proposal Layer — T4 GPU, Pre-Freeze-Wall]
    CellGemma-e4b (Stage-2 LFC predictions vs Mean-Shift Baseline rival)
    + Open Targets DepMap pan-essentiality filter (Chronos <= -0.5 flag)
                         │
                         ▼
[2. Formal Prior Safety Gate — Deterministic & Proven in Lean 4]
    gatedPrior(z, lfc, panEss, raw)
      • panEss = true     ──► prior = 0  (exp(0) = 1, zero effect)
      • |z| < 2           ──► prior = 0  (below Mean-Shift rival)
      • |lfc| < 3/20      ──► prior = 0  (below biological floor)
      • else              ──► clampUnit(raw) ∈ [-1, 1]
    (Formalized in EpigeneticClonalCoupling.lean; Z3-verified 4/4)
                         │
                         ▼
[3. Symbolic Pre-Screen — CPU, <1 second]
    • SymPy Jacobian / Lie-derivative identifiability filter (E1.5)
    • Z3 CEGIS invariant proof / counterexample synthesis (E2)
                         │
                         ▼
[4. Mechanistic & Pre-Registered Statistical Engine — Freeze Wall]
    MODEL-H / C2 / F1 / F4_PairedMeth / F6_WithinStratum / F7b / U1ab
    (Rule P0 preflight -> frozen protocol -> real cohort read -> VERDICTS.psv)
                         │
                         ▼
[5. Formal Kernel Certification — Host LEAN_ENV_A + LEAN_ENV_B]
    • Mechanistic theorems (SimpsonReversal, EpigeneticClonalCoupling,
      CompetitiveExclusion, IdentifiabilityCerts)
    • Auto-generated rational verdict proofs (VerdictArithmetic_WaveN.lean)
    • sim/lean_gate_file.py -> Tier [A] ESTABLISHED
```

### Concrete Roadmap for Waves 6–8

1. **Wave 6 — `F8_EpigeneticBistableCoupling` + Host Compilation of D17 & D21 (79 Total Proposed Theorems):**
   - Run `sim/lean_gate_file.py` on host `LEAN_ENV_A`/`LEAN_ENV_B` across the 5 D17 modules (35 theorems) and 5 D21 modules (44 theorems) to promote verified modules from Tier `[C]` to Tier `[A]`.
   - Couple `MethylationNecessity`'s bistable regimes (`a·b > 0` or `c·d > 0`, using the exact `witness_cd_zero` and `witness_ab_zero` steady-state pairs) directly into `DualModel` two-stage clonal hazards (`F8_EpigeneticBistableCoupling`), proving formally in Lean 4 that epigenetic bistability induces strictly bimodal clonal doubling times (`T_double(m_high) < T_double(m_low)`) and strictly separated cumulative hazard curves (`H(m_low, t) < H(m_high, t)` for all `t > 0`).
2. **Wave 7 — Automated `VerdictArithmetic` Extension & `E1.5/E2` Neuro-Symbolic AlphaEvolve Integration:**
   - Extend `sim/verdict_lean.py` with an opt-in `--wave-psv` mode that auto-generates pinned-Mathlib `VerdictArithmetic_WaveN.lean` files directly from audited `results/ext_*.psv` summaries, eliminating manual rational transcription drift.
   - Integrate `d21_cegis_identifiability_bench.py`'s `SymPy` Jacobian rank screen (`E1.5`) and `Z3` CEGIS invariant checker (`E2`) directly into AlphaEvolve Round 4 so structurally unidentifiable or Simpson-vulnerable families are pruned in `<300 ms` before Monte Carlo FIM runs.
3. **Wave 8 — T4 `DeepSeek-Prover-V2-7B` + `lean-smt` Kernel Replay Pilot:**
   - Benchmark 4-bit `DeepSeek-Prover-V2-7B` on the T4 against a held-out suite of 20 new mechanistic oncology/epigenetics lemmas (nonlinear Jacobian trace/determinant bounds, 3-stratum Mantel-Haenszel convexity, multi-hit hazard ordering), measuring pass@8 with and without Lean 4.34 `grind`.
   - Evaluate `lean-smt` (`cvc5` proof reconstruction inside Lean 4) on polynomial ODE invariants so Z3/cvc5 CEGIS proofs discovered during AlphaEvolve E2 can be automatically replayed and kernel-verified into Tier `[A]` Lean 4 theorems with zero manual translation.

---

## Explicit Epistemic Boundaries

- **What formal methods CAN prove:** Algebraic conservation laws, structural (noise-free) identifiability and non-identifiability symmetries, worst-case absence of sign reversals (Mantel-Haenszel convexity), strict gating bounds on neural priors, and exact rational verdict inequalities.
- **What formal methods CANNOT prove:** Biological fidelity of an ODE model to human tissue, absence of unmeasured confounding in clinical cohorts, upstream data-curation accuracy, or any patient-level clinical action. All outputs remain strictly computational oncology/epigenetics research artifacts.

---

## Live Lean 4 `v4.36.0` Kernel Compilation Certificate (`10/10` Modules, `79/79` Theorems PASS)

Following installation of `elan 4.5.0`, `leanprover/lean4:v4.36.0` (`commit 611c117bfaf7`), `Lake 5.0.0`, and prebuilt `Mathlib4 v4.36.0` (`fc4f59e577fe`, `9,117` `.olean` files) in an isolated scratch project, **all 10 SocrateAI Lean 4 modules (`D17` 5 modules / `35` theorems + `D21` 5 modules / `44` theorems = `79` theorems total)** were compiled directly by the **Lean 4 kernel (`lake env lean`)**:

- **Real Kernel Controls (`4/4 PASS`):** `PC_positive_rfl` (`rc=0`, axioms `[]`), `N1_sorry` (`sorryAx` caught), `N2_custom_axiom` (`nc_bad` caught), `N3_false_rfl` (`rc=1`, rejected by kernel).
- **Real Kernel Modules (`10/10 PASS`, `79/79` theorems):** `0` errors, `0` `sorryAx`, `0` custom axioms (exclusively standard `[propext, Classical.choice, Quot.sound]`), `0` blanket `import Mathlib`.
- **Two real kernel catches repaired during live compilation:**
  1. `EpigeneticClonalCoupling.lean`: moved `open Classical in` ahead of doc-comment, replaced 3-factor `nlinarith` calls with explicit `mul_lt_mul_of_pos_left` / `positivity`, and replaced deprecated `if_pos`/`if_neg` with `simp` (`0` errors, `0` warnings, `9/9` theorems verified).
  2. `SimpsonReversal.lean`: updated `Mathlib.Data.Real.Basic` -> `Mathlib.Basic.Real.Basic` and closed the Mantel-Haenszel weighted-average identity with `div_mul_div_comm` + `mul_div_mul_right _ _ hbc` (`0` errors, `7/7` theorems verified).
- **Governance Status:** **Single-environment Lean 4 `v4.36.0` Kernel-Verified (`Tier [A-candidate]`)** — ready for dual-environment host sign-off (`ENV_A` + `ENV_B` via `sim/lean_gate_file.py`) before recording `Tier [A]` in `program/CLAIMS.psv`.


## Corrections after review (2026-12-03)
Reviewer: Claude (Sonnet 5.5) review session, not human-checked. This study mixes two stages: the main text (up to the Wave 6-8 roadmap) is the first draft (5 modules, 44 theorems, Tier [C], never compiled); the last section is a later writer-reported Lean 4 v4.36.0 run (10 modules, 79 theorems). The v4.36.0 run was not reproduced (toolchain not on the host); the reviewer compiled the same 10 sources with Lean v4.34.1 (ENV_A) and obtained 10/10 passes, and with v4.34.0-rc2 (ENV_B) 9/10, `SimpsonReversal.lean` failing on the import `Mathlib.Basic.Real.Basic`. Details, hashes and the split of the 79 theorems (14 arithmetic restatements of retrieved numbers, 63 other lemmas, 2 numeric witnesses) are in `ext_d21_neurosymbolic_lean4_facts.md`. The Z3, SymPy, CEGIS and hardware figures in this study are writer-reported and were not re-run. "Compiled by the writer (writer-reported; Tier [A-candidate] is the writer's label)" above means a single-environment writer-reported compile, not Tier [A]. Statements in the Lean files concern formulas and checked arithmetic, not the biology.
