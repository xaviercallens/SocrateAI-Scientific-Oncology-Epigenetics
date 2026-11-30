Written 2026-11-30 by Antigravity (language model); not human-checked.
Stream D2 architectural design for SocrateAI (rule commit seen: 3674c03a9249a6bea529c9b8c23b0589cac4e137).
Value-free hypothesis-generation & mechanistic equation-discovery design only; zero fits on NHANES or cancer outcomes; no clinical claim or advice.

# Stream D2: Pre-Registration-Safe Evolutionary Hypothesis & Mechanistic Equation-Discovery Architecture for SocrateAI (`S5` & `L1`)

## Executive Summary

SocrateAI's scientific audit ([`docs/AMELIORATIONS-VUE-GLOBALE.md`](../docs/AMELIORATIONS-VUE-GLOBALE.md)) identifies two coupled bottlenecks:
1. **Mechanistic gap (`S5` and `L1`):** Two-stage clonal expansion model `C2` (`sim/cell_level_model.py`, claims `C-037`, `C-068`) matches baseline age-incidence scaling but fails post-exposure transitions (`C-069` smoking cessation, `C-070` aspirin) and fails or remains inconclusive across healthy-tissue unit validations (`layers/unit_validation/GATE.md`: `U0`, `U1`, `U2`, `U2b`, `U3`, `U4`, `U5`, `U6`, `U7`, `U9`). The descriptive law `logage` (`w(T) = (A/T)^beta`, `C-072`) captures age-dependent half-lives in `G-T7` round 3 only with declared family-choice contamination, a flat profile in `theta`, insufficient power on pooled NHANES (`C-073`: power 0.70 < 0.80), and failure on a fresh Korean cohort (`C-075`, `PMID:38319658`).
2. **Epistemic constraint (`§3.1`–`§3.4`):** Model families must be frozen *before* touching held-out cancer outcomes, paired with mandatory 1-parameter rivals, verified by planted-fault audits, and gated by synthetic Rule P0 power preflights (`protocol/POWER-PREFLIGHT.md`).

This document specifies a **pre-registration-safe adaptation of Google DeepMind's scientific discovery stack**—**AlphaEvolve** (`arXiv:2506.13131v1`), **FunSearch** (`PMID:38096900`), **AI Co-Scientist** (`arXiv:2502.18864v2`), **MAP-Elites** (`arXiv:1504.04909v1`), **AlphaFold 3** (`PMID:38718835`), and **AlphaGenome** (`PMID:41606153`)—engineered strictly for SocrateAI's anti-leakage architecture. Evolutionary code search and multi-agent hypothesis critique run exclusively inside an **outcome-blind Proposal Sandbox** evaluated by a 5-stage mechanical cascade (`E0`–`E4`), outputting frozen candidate families that only enter SocrateAI's confirmatory pipeline after an explicit owner commit, synthetic P0 power clearance, and independent planted-fault audit.

---

## Section 1 — Mapping DeepMind Scientific Paradigms onto SocrateAI's Epistemic Gates

### 1.1 Hard Firewall Between *Exploration / Proposal* and *Confirmation*

In open-ended algorithm discovery (matrix multiplication, compiler heuristics, cap-set bounds), the evaluator is an exact mathematical oracle with zero statistical sampling noise, so optimizing directly on the benchmark cannot overfit a finite clinical cohort (`PMID:38096900`; `arXiv:2506.13131v1`). Biomedical epidemiology and carcinogenesis modeling have the opposite geometry: finite cancer deaths (~1,035 across 31,275 NHANES 1999–2014 adults, `C-068`), correlated exposures, unmeasured site heterogeneity, and sloppy nonlinear parameter manifolds (`PMID:17922568`).

Running an evolutionary coding agent directly against NHANES mortality likelihoods or held-out cancer registry targets would trigger three compounding epistemic failures:
1. **Catastrophic multiple-testing / garden-of-forking-paths contamination:** Generating $M \in [10^2, 10^4]$ mutated hazard equations and selecting survivors by held-out likelihood or concordance inflates family-wise Type-I error toward 1 even under a true null (`PMID:22006061`, Simmons, Nelson & Simonsohn 2011; `DOI:10.1511/2014.111.460`, Gelman & Loken 2014). SocrateAI's own ledger already documented mild single-step contamination when the `logage` family was chosen after viewing scratch model-side half-lives (`C-072`, `docs/AMELIORATIONS-VUE-GLOBALE.md` §1.4 & §3.1) and when `S3c` colorectal fitting rules shifted after residual inspection (`C-085`).
2. **Goodhart's Law & specification gaming (reward hacking):** Evolutionary search aggressively exploits proxy metric loopholes, numerical bugs, or unidentifiable edge regimes rather than true biological mechanisms (`arXiv:1803.03453v4` / `DOI:10.1162/artl_a_00319`, Lehman et al. 2020; `arXiv:2209.13085v2`, Skalse et al. 2022; `arXiv:2210.10760v1`, Gao et al. 2022). In `C2` extensions, an unconstrained evolutionary loop could trivially game likelihood ratios via step discontinuities aligned to NHANES examination ages, near-singular `rho -> 0` cancellation, or collinear parameter redundancies.
3. **LLM hallucination and literature publication-bias amplification:** Multi-agent LLM ideation systems exhibit flawed self-evaluation, citation fabrication, and amplification of positive-result corpus bias (`arXiv:2409.04109v1`, Si et al. 2024; `arXiv:2502.14297v3`, Beel et al. 2025; `arXiv:2604.26835v1`, Sakai et al. 2026; `arXiv:2606.04220v1`, Chauhan 2026, estimating a ~0.35 null-result gap in cancer biology amplified ~2.18x across standard retrieve-generate-evaluate pipelines).

To harness evolutionary equation synthesis **without weakening SocrateAI's procedural proof of order**, we partition the system across an immutable **Freeze Wall**:

| Phase | DeepMind / Discovery Paradigm | Concrete Role in SocrateAI | Allowed Inputs | Strictly Forbidden Inputs | Output Artifact |
|---|---|---|---|---|---|
| **Phase I: Prior Grounding (Exploration)** | **AlphaFold 3** (`PMID:38718835`) & **AlphaGenome** (`PMID:41606153`) | Supply fixed biological structural/regulatory priors (e.g., driver-gene perturbation classes for `C1`/F5; 1 Mb single-bp chromatin/histone/splice regulatory priors for `U4`/F4) | Reference genomes, protein structures, public non-cancer functional genomics | Any cancer mortality cohort, NHANES outcomes, SEER held-out curves | Versioned JSON prior tables (`status: PRIOR`, Stream C/D) |
| **Phase II: Hypothesis Critique (Exploration)** | **AI Co-Scientist** (`arXiv:2502.18864v2`) | Multi-agent Generate → Reflect → Elo-Tournament → Meta-Review loop with a mandatory **Red-Team Falsifier** enforcing `AMELIORATIONS-VUE-GLOBALE.md` §5 and `UNITS.json` failure modes | Committed `GATE.md`, `UNITS.json`, verified `[V]` literature abstracts, `C2` equations | NHANES outcome columns, held-out epidemiological target values | Ranked candidate family briefs with mandatory 1-parameter rivals |
| **Phase III: Programmatic Equation Evolution (Exploration)** | **FunSearch** (`PMID:38096900`) + **AlphaEvolve** (`arXiv:2506.13131v1`) + **MAP-Elites** (`arXiv:1504.04909v1`) | LLM diff-mutations of candidate `Hcum` / clone-dynamics Python modules archived across `(slot, extra_params, identifiability_tier)` cells, scored ONLY by mechanical cascade `E0`–`E4` | Synthetic covariate cohorts, `DOP853` ODE solver, Lean 4 kernel, healthy-tissue unit tables (`U2`–`U9`) | `/mnt/data/...`, `e`, `cancer`, `mortstat`, `ucod`, SEER/trial held-out targets | Top diverse MAP-Elites candidates + Lean proof obligations |
| **=== FREEZE WALL ===** | **SocrateAI §3.1 Family Freeze** | Owner reviews top archive cells (1–3 parsimonious families), selects family + 1-parameter rival, commits `protocol/PREREG-*.md` + frozen script SHA-256 to `main` | Phase III archive cards + provenance facts | Retroactive family edits after any confirmatory read | Immutable Git commit SHA on `main` |
| **Phase IV: Confirmatory Preflight & Audit** | **SocrateAI Rule P0 & B3 Audit** | Synthetic P0 power/Type-I preflight on real design covariates *only* (`protocol/POWER-PREFLIGHT.md`, `sim/agegrowth_preflight.py`), followed by independent planted-fault audit (`registered-test` step 3) | Real cohort design matrix `D` (exposures, ages, follow-up ONLY; **zero outcome columns**) | Real death/incidence indicators (`e`, `cancer`) | `REGISTRABLE` or `NOT REGISTRABLE` preflight log + audit log |
| **Phase V: Single Held-Out Read** | **SocrateAI Main Session Execution** | Single deterministic run on fresh, unseen outcome data (`S4` / `S2` / fresh non-overlapping cohort); mechanical verdict logged verbatim in `program/CLAIMS.psv` | Frozen script + verified checksummed outcome dataset | Evolutionary mutation, hyperparameter re-tuning, family switching | Tier `C` (and Tier `A` Lean) ledger rows (`CLAIMS.psv`) |

### 1.2 Hard Anti-Leakage Evaluator Sandbox Architecture

To guarantee that Phase III cannot leak held-out outcome information even accidentally, the evolutionary evaluator runs inside a four-layer containment boundary:

1. **Filesystem & Network Air-Gap (OS-Level):** The evaluator worker executes inside a read-only chroot/container with **no mount** of `/mnt/data/...`, no network egress, and read-only visibility solely to (i) the baseline `C2` kernel, (ii) synthetic cohort generators, and (iii) frozen healthy-tissue non-cancer JSON fixtures for Gate `E4`.
2. **AST Static Isolation (Gate `E0`):** Every LLM-mutated Python diff is parsed via `ast.parse` *before* execution. Any import of I/O/system/network/dataframe modules (`os`, `sys`, `subprocess`, `pathlib`, `urllib`, `pandas`, `pickle`, `ctypes`), dynamic execution builtins (`open`, `eval`, `exec`, `__import__`), or string literals referencing outcome/registry columns (`"e"`, `"cancer"`, `"mortstat"`, `"ucod"`, `"nhanes"`, `"/mnt/data"`) causes immediate hard rejection (`E0_FAIL_ISOLATION`).
3. **Zero-Outcome Fitness Functional:** The MAP-Elites fitness score combines *only*:
   - structural & ODE accuracy (`E1`),
   - formal Lean 4 invariant pass status (`E2`),
   - Fisher information conditioning and synthetic P0 identifiability/power (`E3`),
   - non-cancer healthy-tissue unit consistency (`E4`, strictly separated from cancer incidence/mortality), and
   - an explicit **Occam complexity penalty** (`-2.0 * k_extra` per added free parameter, directly operationalizing `AMELIORATIONS-VUE-GLOBALE.md` §5: never add parameters until curves fit).
4. **Cryptographic Family Commitment & Anti-Contamination Audit Trail:** Every evaluated mutation is hash-logged (`code_sha256`, prompt hash, parent ID, gate outcomes) in an append-only archive log. No "unrecorded scratch calculation" (the root cause of `C-072` `logage` contamination) is permitted to cross the Freeze Wall into a pre-registration.

---

## Section 2 — 5-Stage Mechanical Evaluator Cascade (No Held-Out Outcome Access)

Mirroring AlphaEvolve's cascaded evaluation strategy (`arXiv:2506.13131v1`)—where cheap deterministic filters prune invalid mutations in milliseconds before expensive checks run—every candidate equation passes through five sequential gates. Failure at any gate terminates evaluation immediately and feeds structured diagnostic error text back to the LLM mutator and AI Co-Scientist Reflection agent.

```
[LLM Diff Proposal]
   │
   ▼
[Gate E0: AST Sandbox, Forbidden Columns, Domain & C2-Reduction]  (~5 ms)
   │ PASS
   ▼
[Gate E1: DOP853 Backward Riccati ODE Verification & Edge Limits] (~50 ms)
   │ PASS
   ▼
[Gate E2: Structural Invariants & Dual-Env Lean 4 Proof Gate]     (~1–30 s)
   │ PASS
   ▼
[Gate E3: Fisher Rank, Profile Flatness & Synthetic P0 LR Power]  (~2–20 s)
   │ PASS
   ▼
[Gate E4: Non-Cancer Healthy-Tissue Unit Benchmarks (U2–U9 ONLY)] (~1–10 s)
   │ PASS
   ▼
[MAP-Elites Archive (slot × k_extra × identifiability_tier)]
   │ (Owner Selection + AI Co-Scientist Red-Team Tournament)
   ▼
[=== FREEZE WALL: Git Commit + Full P0 Preflight + B3 Audit ===]
```

### Gate E0 — Syntax, AST Safety, Forbidden-Column Isolation, Dimensional & Positivity Checks
- **AST & Capability Audit:** Parses candidate source code; rejects forbidden imports, builtins, attribute tampering, or string tokens referencing outcome/mortality files or columns.
- **Interface & Dimensional Signature:** Enforces `Hcum_candidate(th, T, D, lag=5.0)` accepting extended parameter vector `th` (`len(th) = 11 + k_extra`, preserving `sim/cell_level_model.py` indices `0..10`), scalar or 1D array `T`, and covariate dictionary `D` containing exposure histories (`s0`, `s1`, `male`, `infl`, `cd_exp`) with zero outcome keys.
- **Broadcast & Boundary Traps:** Tests scalar `T` against arrays containing `s0 = np.inf` (never-smokers) to catch floating-point traps such as `0.0 * np.inf -> NaN` (explicitly guarded via `np.broadcast_to`). Verifies `Hcum == 0.0` for all `T <= lag`.
- **Positivity & Monotonicity:** Asserts `Hcum(T)` is finite, `>= 0`, and non-decreasing across `T in [25, 45, 65, 80]` for never, continuing, and former smokers.
- **Exact Baseline Reduction:** When extra parameters `th[11:] == 0`, relative deviation from exact `C2` (`hcum_c2_baseline`) must satisfy `< 1e-9`.

### Gate E1 — Exact ODE Agreement vs `DOP853` & Edge-Case Stability
- **Independent Reference Solver:** Integrates the candidate's declared mechanistic rate laws $(g(s), \rho(s), r(s))$ directly via the backward Riccati differential system (matching `sim/gt7_logage.py:_ode_H` and `sim/agegrowth_preflight.py:brute`):
  $$\frac{dz}{du} = z^2 + g(T_l - u) z - \rho(T_l - u), \qquad \frac{dH}{du} = -r(T_l - u)\, z, \qquad z(0) = 0,\; H(0) = 0,$$
  with `scipy.integrate.solve_ivp(..., method="DOP853", rtol=1e-10, atol=1e-13)`, splitting explicitly at exposure transitions `(0, a, b, Tl)` so the solver encounters smooth intervals.
- **Accuracy Bar:** Relative error between the candidate's fast/closed-form solver and `DOP853` must be `< 1e-3` (tightened to `< 1e-6` before Freeze Wall promotion) across never-smoker, continuing-smoker, early-quit (`s1 = 42`), and late-quit (`s1 = 58`) trajectories.
- **Edge-Case Stress Tests:**
  - `rho -> 1e-12` (small-conversion regime: verifies no catastrophic cancellation in `(z - p)/(z - q)` or `log((1 - w)/(1 - we))`).
  - `T <= lag` and `T = s1 + lag` (cessation boundary continuity: eliminates segment-mesh discretization jumps).
  - Scalar `T` vs length-1 array `T` numerical identity.
  - `g -> 1e-4` (near-neutral clonal drift limit, connecting seamlessly to `cellmodel/clones.py` `g = 0` branch `S(t) = 1 / (1 + alpha*t)`).

### Gate E2 — Formal Lean 4 Structural Invariants (SocrateAI Tier-A Pipeline Integration)
- **Empirical Pre-Screen:** Computes finite-difference hazards over a stress grid `(A in [35..80], k in [0..60])` verifying strict ordering $h_{\text{never}}(T) \le h_{\text{former}}(T) \le h_{\text{current}}(T)$ (no never-smoker crossing, zero `NEGATIVE SHARE FLAG` as enforced in `sim/gt7_logage.py`).
- **Automated Proof-Obligation Emission:** Emits a self-contained Lean 4 module targeting `sim/lean_gate_file.py` (dual-environment producer + examiner check, explicit targeted Mathlib imports—never blanket `import Mathlib`—zero `sorry`/`admit`, `#print axioms` checked against the trusted axiom whitelist as enforced by `sim/check_ledger.py` R5).
- **Mandatory Theorem Bundle per Candidate Family:**
  1. `reduces_to_c2_at_zero`: algebraic identity proving the perturbation collapses identically to baseline `C2` when extra parameter(s) vanish.
  2. `rates_strictly_positive`: strict positivity of modified clonal growth, conversion, or initiation rates on the admissible parameter box.
  3. `hazard_bracket_invariant` (for cessation laws): $0 \le w(T, A) \le 1$ and $\partial w / \partial T \le 0$ for all $T \ge A > 0$, ensuring former-smoker hazard stays bracketed between never-smoker and continuing-smoker hazards.
  4. `simplex_invariance` (for multi-state epigenetic/compartment models like F4): vector field points inward on the simplex boundary $u \ge 0, m \ge 0, u + m \le 1$, directly extending `lean/MethylationSwitch.lean`.
- **Promotion Rule:** Lightweight symbolic/tactic checks run during archive search; full dual-environment `sim/lean_gate_file.py` compilation is mandatory before any candidate crosses the Freeze Wall to claim Tier `A` structural guarantees.

### Gate E3 — Parameter Identifiability (Fisher Rank / Profile Flatness) & Synthetic P0 Power Calibration
- **Defeating Sloppy & Unidentifiable Models:** Systems-biology ODE models universally exhibit "sloppy" eigenvalue spectra spanning many orders of magnitude (`PMID:17922568`, Gutenkunst et al. 2007), and symbolic regression benchmarks confirm high accuracy can coexist with completely wrong or over-parameterized functional forms (`arXiv:2107.14351v1`, La Cava et al. 2021). Gate `E3` directly automates rejection of unidentifiable mutations:
  1. **Expected Fisher Information Matrix (FIM) Rank & Conditioning:** On a purely synthetic covariate cohort (`N_syn = 400–3,000`, zero real outcomes), computes the Poisson expected Fisher matrix $I(\theta) = J^\top \operatorname{diag}(\mu) J$ over `[ln r, ln g, th[11:]]`. Any mutation with effective rank `< len(params)` or condition number $\kappa(I) > 10^6$ is **automatically rejected** (`E3_FAIL_SLOPPY_OR_COLLINEAR`).
  2. **1D Profile-Likelihood Non-Flatness:** Mirrors `sim/gt7_logage.py` lines 440–466: if `>= 50%` of an extra parameter's 20-point profile grid lies within `delta_loss <= 3.84` of the minimum on synthetic data, the candidate is flagged `PROFILE_FLAT` and rejected.
  3. **Fast Synthetic P0 Power & Type-I Check:** Simulates matched-expected-event null (`C2`) and alternative worlds (analytically profiling `ln r` as in `sim/cell_fast_fit.py`), computes nested likelihood ratios with the restart rule (`LR >= 0` strictly enforced, matching `sim/agegrowth_preflight.py`), and checks that null mean `LR` stays calibrated near $k_{\text{extra}}$ (`neg_lr == 0`) while alternative `LR` separates cleanly from both `C2` and the candidate's mandatory 1-parameter rival (`AMELIORATIONS-VUE-GLOBALE.md` §3.3).
  4. **Full Rule P0 Gate:** Surviving MAP-Elites elites only earn `REGISTRABLE` status *after* the Freeze Wall via a full `N_null = 100, N_alt = 60..100` preflight on the real cohort design covariates (`protocol/POWER-PREFLIGHT.md`, Type-I `<= 0.08`, power `>= 0.80` at an external literature effect size).

### Gate E4 — Non-Cancer Healthy-Tissue Unit Benchmarks ONLY (`U2`–`U9`)
- **Strict Cancer-Outcome Separation:** Gate `E4` tests biological realism solely against non-cancer healthy-tissue observables catalogued in `layers/unit_validation/UNITS.json` and `GATE.md`—never against NHANES cancer deaths, SEER incidence rates, or randomized cancer trial endpoints:
  - `U2` / `U2b` / `U2c` (blood clonal haematopoiesis age-band prevalence & longitudinal clone trajectories, `cellmodel/clones.py`),
  - `U3` (normal epithelial mutant-clone area fraction & `dN/dS` selection by age),
  - `U4` (adult somatic Polycomb / bivalent promoter hypermethylation dynamics),
  - `U5` (naive CD8/CD4 T-cell decline with adult age),
  - `U6` (stem-cell pool size consistency across organs),
  - `U7` (normal colonic crypt fission rates in mutant vs wild-type crypts),
  - `U9` / `U9b` (sex-stratified CRP age trajectories and inter-individual dispersion).
- **Anti-Overfitting Rule Inside `E4`:** Even on healthy-tissue unit data, `E4` splits units into **development healthy cohorts** (used only for coarse feasibility checks—e.g. order-of-magnitude match within factor 2 without tuning free cancer parameters) and **held-out healthy replication cohorts** (e.g. Stream `A1` population CH cohorts outside UK Biobank, never opened during evolutionary search!).

### MAP-Elites Archive & AI Co-Scientist Tournament Loop
- **Archive Coordinates:** Instead of collapsing search to a single scalar winner (which accelerates Goodhart reward hacking), a **MAP-Elites** grid (`arXiv:1504.04909v1`) preserves the highest-scoring valid mechanism in every cell indexed by:
  - `slot` $\in$ `{l1_clonal_core, l1_normal_tissue_clonal_selection, l1_microenvironment_ageing, l1_epigenetic_state, l1_ageing_immune_competence}`,
  - `extra_params` $\in \{0, 1, 2\}$ (hard ceiling at `k_extra <= 2`, rejecting bloated models outright),
  - `identifiability_tier` $\in$ `{well_conditioned (<1e3), moderate (1e3..1e5), marginal (1e5..1e6)}`.
- **AI Co-Scientist Tournament (`arXiv:2502.18864v2`):** Periodically pairs elites from adjacent cells in structured pairwise critiques executed by distinct prompt roles:
  1. *Mechanistic Biologist Agent*: checks biological grounding against `[V]` primary literature and AlphaFold 3 / AlphaGenome priors;
  2. *Adversarial Falsifier Agent*: tries to break each candidate with `AMELIORATIONS-VUE-GLOBALE.md` §5 failure modes, planted boundary cases, and simpler 1-parameter rivals;
  3. *Meta-Reviewer*: synthesizes an owner-readable proposal card—never an automated claim or status change (`program/PARALLEL-SESSION-PROTOCOL.md` §1 & §5).

---

## Section 3 — Five Concrete Cellular Candidate Families for `S5` (`logage` Cellular Basis) & `L1` Replacements

Each family below targets a specific failure or gap in `docs/AMELIORATIONS-VUE-GLOBALE.md` (`S5`) and `layers/unit_validation/GATE.md` (`U0`, `U2`/`U2b`, `U3`, `U4`, `U9`), introduces **at most 1–2 free parameters** (or 0 free parameters under strict external-prior substitution), reduces algebraically to `C2`, names a mandatory 1-parameter rival, and states an explicit pre-registration falsification criterion.

---

### Candidate Family F1 — Stem-Cell Niche Carrying-Capacity / Logistic Deceleration
- **Targets:** `l1_clonal_core` (`U0` FAIL, `U2` FAIL, `U2b`/`U2c` INCONCLUSIVE) & `S5` smooth early-to-late growth transition.
- **Biological Grounding `[V]`:** Mitchell et al. 2022 (`PMID:35650442`, `DOI:10.1038/s41586-022-04786-y`) showed that adult haematopoiesis under age 65 is maintained by a stable polyclonal pool of 20,000–200,000 HSC/MPPs, collapsing after age 75 so that 12–18 independent clones account for 30–60% of blood production, most having started expanding before age 40. Fabre et al. 2022 (`PMID:35650444`, `DOI:10.1038/s41586-022-04785-z`) confirmed that *DNMT3A*-mutant clones expand preferentially early in life and display slower growth in old age within an increasingly competitive oligoclonal landscape. This replaces the unphysical step discontinuity at `A0 = 50` tested in `sim/agegrowth_preflight.py` (`C-093`/`C-098`).
- **Exact Differential Equation / Hazard Formulation:**
  - *Clone-level birth-death carrying capacity (for `U2`/`U2b`)*: In a stem-cell niche of effective carrying capacity $K$, an initiated clone of size $n(t)$ obeys logistic-damped net growth:
    $$\frac{dn}{dt} = g_0 \left(1 - \frac{N_{\text{mut}}(t)}{K}\right) n, \qquad N_{\text{mut}}(t) = \sum_j n_j(t).$$
  - *Mean-field TSCE hazard coupling (smooth Riccati form)*: Replacing the discontinuous indicator $\mathbf{1}_{s < A_0}$ in `sim/agegrowth_preflight.py` with a smooth age-crowding kernel $w_{\text{niche}}(s) = \left[1 + \exp\left(\frac{s - A_0}{\tau_0}\right)\right]^{-1}$ (with fixed external midpoint $A_0 = 50\text{ y}$ and transition width $\tau_0 = 10\text{ y}$ from phylogenetic inflection scales):
    $$g(s) = g_{\text{late}} \exp\!\Big(\kappa \, w_{\text{niche}}(s) + e_2 \mathbf{1}_{\text{smoke}}(s)\Big), \qquad \frac{dz}{du} = z^2 + g(T_l - u)z - \rho, \qquad H(T) = \int_0^{T_l} r(s)(-z(s))\,ds.$$
- **Free Parameter Count:** **1 extra free parameter** ($\kappa = \ln(g_{\text{early}}/g_{\text{late}})$); $A_0 = 50$, $\tau_0 = 10$ fixed externally (sensitivity axis $\tau_0 \in \{5, 10, 15\}$).
- **Exact Reduction Limit to `C2`:** $\kappa = 0 \implies g(s) \equiv g_{\text{late}} \exp(e_2 \mathbf{1}_{\text{smoke}}(s))$, recovering `sim/cell_level_model.py:Hcum` identically (verified to relative error `0.0` in Section 4 blueprint).
- **Mandatory 1-Parameter Rival:** Piecewise step-function age growth (`sim/agegrowth_preflight.py`: $g(s) = g \cdot e^{\kappa \mathbf{1}_{s < 50}}$) with 1 free parameter $\kappa$, plus constant-growth `C2` ($\kappa = 0$).
- **Pre-Registration Falsification Criterion:** On held-out population CH cohorts (`A1` outside UK Biobank, bands spanning ages 20–85), F1 is **refuted** if (i) maximum absolute log prevalence error under age 50 exceeds `0.69` (factor 2) after calibrating only on bands $\ge 60$, OR (ii) F1 fails to improve log-likelihood over constant-growth `C2` by `LR > 3.84` on synthetic-P0-cleared fresh cohorts, OR (iii) F1 is indistinguishable from the step rival (`|ΔLL| < 2.0`) while failing to fix the young-adult under-prediction seen in `C-098`.

---

### Candidate Family F2 — Mutant-vs-Wildtype Competitive Crowding & Smoking-Cessation Washout
- **Targets:** `S5` (**cellular basis for `logage` `(A/T)^beta`**) & `l1_normal_tissue_clonal_selection` (`U3` INCONCLUSIVE).
- **Biological Grounding `[V]`:** Yoshida et al. 2020 (`PMID:31996850`, `DOI:10.1038/s41586-020-1961-1`) sequenced 632 single bronchial epithelial colonies across 16 subjects and discovered a population of near-normal cells (never-smoker mutational burden, substantially longer telomeres) that was **fourfold more frequent in ex-smokers than current smokers**, replenishing bronchial epithelium from mitotically quiescent reserve cells after cessation. Complementarily, Colom et al. 2020 (`PMID:32424351`, `DOI:10.1038/s41588-020-0624-3`) and Colom et al. 2021 (`PMID:34646013`, `DOI:10.1038/s41586-021-03965-7`) demonstrated that spatial clone-neighbor competition in normal epithelium slows mutant expansion upon clone collision and actively purges nascent pre-malignant lesions.
- **Exact Differential Equation / Hazard Formulation:**
  - *Cellular mechanism behind `1/T` clearance rate*: Partition initiated clones at cessation age $A$ into baseline age-intrinsic burden $M_n(s)$ and smoke-excess burden $M_{\text{ex}}(s) = M(s) - M_n(s)$. During active smoking ($s \in [s_0, A]$), carcinogen injury suppresses quiescent reserve replenishment and elevates mutant clonal growth ($g_s = g e^{e_2}$). After cessation ($s > A$), undamaged quiescent stem/basal cells re-enter the proliferative pool and displace smoke-damaged clones via niche competition. Because the undisturbed quiescent reserve fraction $Q(s)$ declines inversely with cumulative lifetime stem-cell turnover/niche occupancy ($Q(s) \propto (s + s_{\text{ref}})^{-1}$, where fixed $s_{\text{ref}} = 10\text{ y}$ prevents singularity at $s = 0$ and represents developmental reserve scale), the post-cessation net displacement rate of smoke-excess initiated cells obeys:
    $$\frac{dM_{\text{ex}}}{ds} = -\frac{\beta_{\text{comp}}}{s + s_{\text{ref}}} M_{\text{ex}}(s) \quad (s > A) \implies \frac{M_{\text{ex}}(T_l)}{M_{\text{ex}}(A_l)} = \left(\frac{A_l + s_{\text{ref}}}{T_l + s_{\text{ref}}}\right)^{\beta_{\text{comp}}},$$
    where $A_l = \max(A - \text{lag}, 0)$ and $T_l = \max(T - \text{lag}, 0)$ preserve the 5-year malignant latency pipeline of `C2`.
  - *Resulting former-smoker hazard*: Letting $h_n(T)$ and $h_c(T)$ be exact `C2` never- and continuing-smoker hazards, the cellular washout weight on post-lag newly converting lesions is:
    $$w_{\text{comp}}(T, A; \beta_{\text{comp}}) = \begin{cases} 1 & T \le A + \text{lag}, \\ \left(\dfrac{\max(A - \text{lag}, 0) + s_{\text{ref}}}{\max(T - \text{lag}, 0) + s_{\text{ref}}}\right)^{\beta_{\text{comp}}} & T > A + \text{lag}, \end{cases}$$
    $$h_f(T) = h_n(T) + w_{\text{comp}}(T, A; \beta_{\text{comp}})\,\big(h_c(T) - h_n(T)\big).$$
  - Note two critical improvements over descriptive `logage` (`C-072`): (i) the `T <= A + lag` boundary naturally produces an initial post-quit latency plateau (addressing `C-075`, Park et al. 2024 `PMID:38319658`, where risk stays elevated before falling rapidly), and (ii) the `(A + s_ref)/(T + s_ref)` law is derived directly from age-depleting quiescent-reserve replenishment rather than an assumed `1/T` ansatz.
- **Free Parameter Count:** **1 extra free parameter** ($\beta_{\text{comp}} \ge 0$); `lag = 5.0 y` inherited from `C2`, $s_{\text{ref}} = 10.0\text{ y}$ fixed (sensitivity axis $s_{\text{ref}} \in \{0, 5, 10, 20\}$).
- **Exact Reduction Limit to `C2`:** Note that $\beta_{\text{comp}} = 0$ recovers the continuing-smoker upper bound $h_c(T)$ (`w = 1`); in the full Riccati ODE version where post-cessation competitive loss enters as a negative drift $-\frac{\beta_{\text{comp}}}{s + s_{\text{ref}}}$ applied only to smoke-initiated/promoted sub-clones ($g_{\text{after}}(s) = g_0 - \frac{\beta_{\text{comp}}}{s + s_{\text{ref}}}$ on the excess compartment), setting $\beta_{\text{comp}} = 0$ recovers **exact `C2`** (`h_former_c2`) identically!
- **Mandatory 1-Parameter Rival:** Constant-rate post-cessation washout `constrelax` with identical 5-year lag: $w_{\text{const}}(T, A; d) = \exp(-d \cdot \max(T - A - \text{lag}, 0))$, 1 free parameter $d \ge 0$ (`sim/gt7_logage.py`).
- **Pre-Registration Falsification Criterion:** F2 is **refuted** if (i) in healthy ex-smoker epithelial sequencing cohorts (Yoshida-type longitudinal/cross-sectional airway or esophageal datasets, Gate `E4`), the near-normal replenishing cell fraction fails to decline with age at quitting $A$ (contradicting $Q(A) \propto (A + s_{\text{ref}})^{-1}$), OR (ii) on a fresh, P0-cleared site-specific lung cohort (`S2`/`S4`, never previously read), F2 fails to beat both `C2` and the 1-parameter `constrelax` rival by `LR > 3.84` on the age-at-quitting interaction slope.

---

### Candidate Family F3 — Sex-Stratified Microenvironment & Latent Frailty Inflammaging Coupling
- **Targets:** `l1_microenvironment_ageing` (`U9`/`U9b` FAIL, `C-097`, `C-099`).
- **Biological Grounding `[V]`:** Unit `U9b` (`C-099`) refuted a sex-invariant monotone age rise in CRP on NHANES 2005–2010: median CRP rose 2.1-fold with age in men (0.90 to 1.90 mg/L) but remained flat in women (1.80 to 2.30 to 1.80 mg/L), while inter-individual spread (IQR ratio 4.5–6x) dominated the age trend in every stratum. Ferrucci et al. 2005 (`PMID:15572589`, `DOI:10.1182/blood-2004-07-2599`, 595 men and 748 women aged 20–102 y) similarly showed that cardiovascular risk factors/morbidity substantially attenuate age-CRP slopes in men while soluble IL-6 receptor rises significantly with age only in men. Rozhok & DeGregori 2016/2019 (`PMID:28439564`; `PMID:31034356`, `DOI:10.7554/eLife.39950`) established theoretically that age-remodeled microenvironments act primarily by altering somatic clonal selection fitness rather than mutation rates alone.
- **Exact Differential Equation / Hazard Formulation:**
  - Replace `C2`'s static initiation multiplier $\exp(p \cdot I_i)$ with a sex-stratified microenvironment trajectory acting on clonal net growth $g_i(s)$, separating dominant individual baseline state $I_{i,0}$ from sex-specific age drift $\alpha_{\text{sex}}$:
    $$I_i(s) = I_{i,0} + \alpha_{\text{sex}} \cdot \frac{\max(s - 30, 0)}{50}, \qquad g_i(s) = g_0 \exp\!\Big(\eta_g \, I_i(s) + e_2 \mathbf{1}_{\text{smoke}}(s)\Big),$$
    where $(\alpha_{\text{male}}, \alpha_{\text{female}})$ are **fixed externally** from healthy-population non-cancer reference cohorts (`U9b` / Woloshin & Schwartz 2005 `PMID:15829550` / Ferrucci 2005 `PMID:15572589` / Stream `A6`, e.g. $\alpha_{\text{male}} > 0$, $\alpha_{\text{female}} = 0$ in primary specification), and baseline individual dispersion $I_{i,0}$ is measured directly from the cohort's standardized inflammation covariate `D["infl"]`.
- **Free Parameter Count:** **1 extra free parameter** ($\eta_g$, promotion coupling of inflammation), while retaining `th[5]` ($p$, initiation coupling) or testing pure slot substitution (`th[5] = 0`, **0 extra parameters**).
- **Exact Reduction Limit to `C2`:** $\eta_g = 0 \implies g_i(s) = g_0 \exp(e_2 \mathbf{1}_{\text{smoke}}(s))$, recovering exact `C2` identically.
- **Mandatory 1-Parameter Rival:** Sex-pooled age-invariant inflammation on promotion ($I_i(s) \equiv I_{i,0}$, $\alpha_{\text{male}} = \alpha_{\text{female}} = 0$, 1 free parameter $\eta_g$) and baseline `C2` (inflammation on initiation `r` only).
- **Pre-Registration Falsification Criterion:** F3 is **refuted** if (i) external healthy non-cancer CRP/IL-6 reference tables excluding chronic morbidity (`A6`, Gate `E4`) fail to replicate a male-specific positive age slope once BMI/hormone-use covariates are stratified, OR (ii) in a P0-cleared cancer-incidence cohort (`S2`), moving inflammation from initiation (`r`) to sex-stratified clonal promotion (`g`) fails to improve held-out log-likelihood over the sex-pooled age-invariant rival (`LR <= 3.84`) or violates the `E27` specificity check (`C-053`: inflammation remains equally or more strongly associated with non-cancer deaths, flagging it as a general frailty marker rather than a cancer-specific promotion driver).

---

### Candidate Family F4 — Adult Somatic Bivalent Polycomb Epigenetic-Switching State
- **Targets:** `l1_epigenetic_state` (`U4` FAIL, `X-018`) & integration with SocrateAI's formally verified three-state CpG switch (`lean/MethylationSwitch.lean`, `C-015`–`C-020`).
- **Biological Grounding `[V]`:** Teschendorff et al. 2010 (`PMID:20219944`, `DOI:10.1101/gr.103606.109`) showed stem-cell Polycomb group target (PCGT) promoters gain DNA methylation with age (`OR = 5.3 [3.8–7.4], P < 10^-10`) across tissues, and Rakyan et al. 2010 (`PMID:20219945`, `DOI:10.1101/gr.103101.109`) localized human aging-associated hypermethylation predominantly to bivalent chromatin domain promoters across hematopoietic and buccal lineages. Unit `U4` (`X-018`) failed strictly by the letter of its overly broad rule only because gonads showed no change and pediatric blood bivalent *enhancers* showed developmental loss, whereas 8 independent groups agreed on adult somatic promoter hypermethylation gain. Meanwhile, **AlphaGenome** (`PMID:41606153`, `DOI:10.1038/s41586-025-10014-0`) provides single-base-pair predictions across 1 Mb contexts for H3K27me3, H3K36me3, chromatin accessibility, and transcription initiation, allowing locus-level separation of adult somatic bivalent promoters from developmental enhancers and gene-body H3K36me3/DNMT3B loci (`C-018`–`C-020`).
- **Exact Differential Equation / Hazard Formulation:**
  - Restrict the epigenetic locking state $E(s) \in [0, 1]$ explicitly to **adult somatic tissues** ($s \ge A_{\text{adult}}$, fixed $A_{\text{adult}} = 20\text{ y}$), coarse-graining the collaborative three-state CpG ODE (`u, h, m` in `lean/MethylationSwitch.lean`) in its slow somatic locking regime:
    $$\frac{dE}{ds} = \mathbf{1}_{s \ge A_{\text{adult}}} \Big(\lambda_{\text{PCG}}(1 - E) - \delta_{\text{PCG}} E\Big), \qquad E(0) = E_0 \approx 0,$$
    yielding closed-form adult somatic bivalent hypermethylation occupancy:
    $$E(s) = \frac{\lambda_{\text{PCG}}}{\lambda_{\text{PCG}} + \delta_{\text{PCG}}} \left(1 - e^{-(\lambda_{\text{PCG}} + \delta_{\text{PCG}})\max(s - A_{\text{adult}},\, 0)}\right).$$
  - Couple $E(s)$ into `C2` clonal initiation (stem-cell plasticity locking, stabilizing pre-malignant states):
    $$r_{\text{eff}}(s) = r_0 \exp\!\big(\xi \, E(s)\big), \qquad H(T) = \int_0^{T_l} r_{\text{eff}}(s)\, (-z(s))\,ds,$$
    with $(\lambda_{\text{PCG}}, \delta_{\text{PCG}})$ **fixed externally** from healthy adult somatic methylation cohorts (`U4` revised adult-promoter unit) and AlphaGenome chromatin-state filters, leaving only **1 free parameter** $\xi \ge 0$.
- **Free Parameter Count:** **1 extra free parameter** ($\xi$); $A_{\text{adult}} = 20\text{ y}$ and kinetic rates $(\lambda_{\text{PCG}}, \delta_{\text{PCG}})$ pinned from non-cancer methylation time-courses.
- **Exact Reduction Limit to `C2`:** $\xi = 0 \implies r_{\text{eff}}(s) \equiv r_0$, recovering exact `C2` identically.
- **Mandatory 1-Parameter Rival:** Linear chronological drift $r_{\text{eff}}(s) = r_0 \exp(c_{\text{lin}} \cdot \max(s - 20, 0) / 60)$ (1 free parameter $c_{\text{lin}}$, matching `C-085` variant `b` linear-in-age `ln r`!).
- **Pre-Registration Falsification Criterion:** F4 is **refuted** if (i) in adult somatic healthy-tissue methylation cohorts restricted strictly to bivalent promoters (Gate `E4`, excluding gonads and pediatric enhancers), hypermethylation fails to saturate monotonically (or is reversed in >1 independent adult somatic tissue), OR (ii) in prospective cohorts with paired blood/tissue methylation, adding $E(s)$ fails to outperform the 1-parameter chronological linear drift rival (`LR <= 3.84`) or shows non-identifiability against `g` in Gate `E3` (`fim_cond > 1e6`).

---

### Candidate Family F5 — Gene-Class Heterogeneous Fitness Mixture (`DNMT3A` vs `TET2` vs Splicing)
- **Targets:** `l1_clonal_core` (`U0` FAIL, `U2` FAIL, `U2b`/`U2c` young-adult under-prediction, Stream `C1` & `D1`).
- **Biological Grounding `[V]`:** Watson et al. 2020 (`PMID:32217721`, `DOI:10.1126/science.aay9333`, ~50,000 individuals) established that clonal haematopoiesis is governed by a broad distribution of positive fitness effects across driver genes rather than a single homogeneous growth rate. Fabre et al. 2022 (`PMID:35650444`, `DOI:10.1038/s41586-022-04785-z`, 697 clones across 385 individuals ≥55 y tracked median 13 y + 1,731 phylogenetic colonies) measured distinct gene-class dynamics: *DNMT3A* (~5%/yr late life, preferentially expanding early and decelerating in old age), *TET2* (emerging steadily across all ages), and splicing factors such as *SRSF2* P95H (>50%/yr, expanding predominantly later in life). Robertson et al. 2022 (`PMID:35788175`, `DOI:10.1038/s41591-022-01883-3`, 12-year longitudinal sequencing) independently confirmed that gene-specific fitness differences outweigh inter-individual variation. Structural/functional pathogenicity priors from **AlphaFold 3** (`PMID:38718835`) and **AlphaGenome** (`PMID:41606153`) provide sequence-to-class assignment rules without touching outcome data.
- **Exact Differential Equation / Hazard Formulation:**
  - Replace the homogeneous single-`g` Poisson clone pool in `cellmodel/clones.py` and `sim/cell_level_model.py` with a **3-class biological mixture** over $c \in \{\text{C1: DNMT3A-like},\; \text{C2: TET2-like},\; \text{C3: Splicing-like}\}$:
    - *Healthy-tissue CH prevalence (`U2`/`U2b`)*: Independent Poisson arrival of mutant clones across classes with externally fixed class mutation shares $u_c$ and gene-specific growth trajectories $g_c(s)$:
      $$\Lambda_{\text{CH}}(a) = \sum_{c=1}^{3} u_c \int_0^a P_c\!\Big(\text{size}(a - s;\, \alpha_c, g_c(\cdot)) \ge n_{\min}\Big)\,ds, \qquad \text{Prev}(a) = 1 - e^{-\Lambda_{\text{CH}}(a)}.$$
    - *Cancer cumulative hazard (`C2` multi-class Riccati extension)*: Because independent Poisson-initiated clone lineages add linearly in cumulative hazard (exact Poisson superposition):
      $$H_{\text{mix}}(T) = \sum_{c=1}^{3} \pi_c \, H_{\text{TSCE}}\!\Big(T;\, g_c(s) = g_0 \cdot \exp\big(\sigma_{\text{mix}}\,\delta_c(s) + e_2 \mathbf{1}_{\text{smoke}}(s)\big),\, \rho,\, r\Big),$$
      where $\sum_{c=1}^{3} \pi_c = 1$ and the centered gene-class log-fitness profile $\delta_c(s)$ (early-peaking *DNMT3A*, flat *TET2*, late-accelerating splicing) are **fixed externally** from Stream `C1` longitudinal CH measurements (`PMID:35650444`, `PMID:32217721`, `PMID:35788175`).
- **Free Parameter Count:** **0 extra free parameters** in strict external-prior substitution mode (`sigma_mix = 1`, testing `U0`/`U2` directly with zero tuning), or **1 extra dispersion scaling parameter** ($\sigma_{\text{mix}} \ge 0$) when testing heterogeneous fitness vs homogeneous `C2` on cancer incidence.
- **Exact Reduction Limit to `C2`:** $\sigma_{\text{mix}} = 0 \implies g_c(s) \equiv g_0 \exp(e_2 \mathbf{1}_{\text{smoke}}(s))$ for all $c$, so $\sum_c \pi_c H_{\text{TSCE}} = H_{\text{C2}}$ identically!
- **Mandatory 1-Parameter Rival:** Homogeneous single-class age-dependent growth (`sim/agegrowth_preflight.py`, 1 free parameter $\kappa$ with identical `g` across all clones) and single-`g` `C2` ($\sigma_{\text{mix}} = 0$).
- **Pre-Registration Falsification Criterion:** On held-out population CH cohorts with gene-stratified age bands (`A1` + `C1`, Gate `E4`), F5 is **refuted** if (i) the fixed 3-class external prior still under-predicts young-adult (<50 y) total CH prevalence by more than factor 2 (`|log err| > 0.69`, repeating the `C-098` failure), OR (ii) predicted class-specific age ratios (`DNMT3A / Splicing` prevalence at 40–59 vs 70–85) fall outside published 95% confidence bounds, OR (iii) on a P0-cleared hematological malignancy registry (`S2`), $\sigma_{\text{mix}}$ fails to improve fit over homogeneous age-dependent growth (`LR <= 3.84`).

### Summary Matrix of Candidate Families (F1–F5)

| Family | Target Slot / Units | Free Params Over `C2` | Exact `C2` Reduction | Mandatory 1-Param Rival | Primary Healthy-Tissue Gate (`E4`) |
|---|---|---:|---|---|---|
| **F1** Niche Logistic Deceleration | `l1_clonal_core` (`U2`/`U2b`, `S5`) | 1 ($\kappa$) | $\kappa = 0$ | Step-switch at `A0 = 50` (`agegrowth_preflight.py`) | `U2`/`U2b` population CH cohorts (`A1`) |
| **F2** Competitive Quiescent Washout | `S5` (`logage` basis), `U3` | 1 ($\beta_{\text{comp}}$) | $\beta_{\text{comp}} = 0$ | Lagged constant-rate decay `constrelax` ($d$) | Ex-smoker airway/epithelial normal-clone recovery (`U3`) |
| **F3** Sex-Stratified Inflammaging | `l1_microenvironment_ageing` (`U9`/`U9b`) | 0 or 1 ($\eta_g$) | $\eta_g = 0$ | Sex-pooled age-constant `infl` on `g` or `r` | Healthy chronic-disease-free CRP/IL-6 tables (`A6`/`U9b`) |
| **F4** Adult Somatic Polycomb Lock | `l1_epigenetic_state` (`U4`) | 1 ($\xi$) | $\xi = 0$ | Chronological linear age drift in `ln r` ($c_{\text{lin}}$) | Adult somatic bivalent-promoter methylation cohorts (`U4`) |
| **F5** 3-Class Gene-Fitness Mixture | `l1_clonal_core` (`U0`/`U2`/`U2b`/`C1`) | 0 (strict) or 1 ($\sigma_{\text{mix}}$) | $\sigma_{\text{mix}} = 0$ | Homogeneous 1-class age-switch ($\kappa$) | Gene-stratified population CH cohorts (`A1`/`C1`) |

---

## Section 4 — Runnable Reference Blueprint (Embedded Python Evaluator Skeleton)

The self-contained Python 3.12 blueprint below (`numpy` + `scipy` + stdlib only; zero reads of NHANES or real registries) implements the **MAP-Elites archive** and **Mechanical Evaluator Cascade (`E0`–`E3`)** with planted-fault self-tests. It was executed in an isolated scratch directory (`test_d2_blueprint.py`) to verify syntax, ODE accuracy, Lean 4 stub emission, Fisher conditioning rejection, and AST outcome-leak blocking without modifying any file under `sim/`.

```python
#!/usr/bin/env python3
"""Reference Blueprint for SocrateAI Stream D2:
Pre-registration-safe AlphaEvolve / MAP-Elites mechanical evaluator cascade (E0-E3).
Synthetic data ONLY; zero access to real cohorts, registries, or outcome columns.
Not human-checked. Hypothesis-generation architecture blueprint only.
"""
from __future__ import annotations

import ast
import hashlib
import math
from dataclasses import dataclass, field
from typing import Callable

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

# ---------------------------------------------------------------------------
# Baseline C2 closed-form two-stage clonal expansion (TSCE) kernel
# Matches sim/cell_level_model.py (th indices: 2=ln_g, 3=ln_rho, 8=e1, 9=e2, 10=e3)
# ---------------------------------------------------------------------------
LAG_DEFAULT = 5.0
BASE_TH = np.array([
    math.log(0.164),          # 0: ln r (women)
    math.log(0.164 * 1.67),   # 1: ln r (men)
    math.log(0.088),          # 2: ln g
    math.log(4.38e-6),        # 3: ln rho
    0.396,                    # 4: cadmium exposure slope
    0.291,                    # 5: inflammation slope
    math.log(0.79 / 0.21),    # 6: logit b (entry effect)
    math.log(2.2),            # 7: ln s (entry timescale)
    0.0,                      # 8: e1 (initiation smoking log-mult)
    0.219,                    # 9: e2 (promotion smoking log-mult)
    0.0,                      # 10: e3 (conversion smoking log-mult)
], dtype=float)


def tsce_roots(g: np.ndarray | float, rho: np.ndarray | float):
    d = np.sqrt(g * g + 4.0 * rho)
    return (-g - d) / 2.0, (-g + d) / 2.0


def tsce_piece(z: np.ndarray, L: np.ndarray, p: np.ndarray, q: np.ndarray):
    c = q - p
    we = (z - p) / (z - q)
    w = we * np.exp(-c * L)
    return -p * L + np.log((1.0 - w) / (1.0 - we)), (p - q * w) / (1.0 - w)


def hcum_c2_baseline(th: np.ndarray, T, D: dict, lag: float = LAG_DEFAULT) -> np.ndarray:
    """Exact baseline C2 cumulative hazard (eta = 0)."""
    g, rho = math.exp(float(th[2])), math.exp(float(th[3]))
    p0, q0 = tsce_roots(g, rho)
    ps, qs = tsce_roots(g * math.exp(float(th[9])), rho * math.exp(float(th[10])))
    s0 = np.asarray(D["s0"], dtype=float)
    s1 = np.asarray(D["s1"], dtype=float)
    T_arr = np.asarray(T, dtype=float)
    Tl = np.broadcast_to(np.maximum(T_arr - lag, 0.0), s0.shape).astype(float, copy=True)
    a = np.minimum(s0, Tl)
    b = np.maximum(np.minimum(s1, Tl), a)
    i3, z = tsce_piece(np.zeros_like(Tl), Tl - b, p0, q0)
    i2, z = tsce_piece(z, b - a, ps, qs)
    i1, z = tsce_piece(z, a, p0, q0)
    return i3 + i1 + math.exp(float(th[8])) * i2


# ---------------------------------------------------------------------------
# Gate E0: Static AST safety, forbidden-column isolation, domain invariants
# ---------------------------------------------------------------------------
FORBIDDEN_IMPORTS = frozenset({
    "os", "sys", "subprocess", "pathlib", "shutil", "socket", "urllib",
    "requests", "http", "pandas", "sqlite3", "pickle", "importlib", "ctypes",
})
FORBIDDEN_CALLS = frozenset({"open", "eval", "exec", "__import__", "compile", "getattr"})
FORBIDDEN_STRINGS = frozenset({
    "e", "cancer", "mortstat", "ucod", "ucod_leading", "nhanes", "/mnt/data",
    "pool_dir", "permth_exm", "eligstat",
})


@dataclass
class GateResult:
    passed: bool
    gate: str
    metrics: dict = field(default_factory=dict)
    reasons: list[str] = field(default_factory=list)


def gate_e0_static_and_domain(
    source_code: str,
    candidate_fn: Callable,
    extra_dim: int,
) -> GateResult:
    reasons: list[str] = []
    try:
        tree = ast.parse(source_code)
    except SyntaxError as exc:
        return GateResult(False, "E0", {}, [f"SyntaxError: {exc}"])

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    reasons.append(f"Forbidden import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in FORBIDDEN_IMPORTS:
                reasons.append(f"Forbidden from-import: {node.module}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in FORBIDDEN_CALLS:
                reasons.append(f"Forbidden builtin call: {node.func.id}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            low = node.value.strip().lower()
            if low in FORBIDDEN_STRINGS or any(tok in low for tok in ("/mnt/data", "mortstat", "nhanes")):
                reasons.append(f"Forbidden outcome/data reference string: {node.value!r}")

    if reasons:
        return GateResult(False, "E0", {}, reasons)

    # Synthetic domain & edge-case probes (no outcome columns exist in D_syn)
    D_syn = {
        "s0": np.array([np.inf, 20.0, 20.0, 18.0]),
        "s1": np.array([np.inf, np.inf, 45.0, 55.0]),
    }
    th_zero = np.concatenate([BASE_TH, np.zeros(extra_dim)])
    th_pert = np.concatenate([BASE_TH, np.full(extra_dim, 0.25)])

    # Check T <= lag -> 0.0 and scalar T support (guards 0.0 * np.inf -> NaN)
    h_lag = np.asarray(candidate_fn(th_pert, 4.0, D_syn, lag=5.0), dtype=float)
    if h_lag.shape != (4,) or not np.all(h_lag == 0.0):
        reasons.append(f"T <= lag failed: got {h_lag}")

    # Positivity, finiteness, and monotonicity in T
    ages = [25.0, 45.0, 65.0, 80.0]
    vals = []
    for t in ages:
        ht = np.asarray(candidate_fn(th_pert, np.full(4, t), D_syn, lag=5.0), dtype=float)
        if ht.shape != (4,) or not np.all(np.isfinite(ht)) or np.any(ht < 0.0):
            reasons.append(f"Non-finite or negative Hcum at T={t}: {ht}")
            break
        vals.append(ht)
    if len(vals) == len(ages):
        for i in range(len(ages) - 1):
            if np.any(vals[i + 1] < vals[i] - 1e-12):
                reasons.append(f"Non-monotone Hcum between T={ages[i]} and T={ages[i+1]}")

    # Exact baseline C2 reduction when extra parameters = 0
    ref_c2 = hcum_c2_baseline(BASE_TH, np.array([60.0, 60.0, 65.0, 72.0]), D_syn, lag=5.0)
    got_zero = np.asarray(candidate_fn(th_zero, np.array([60.0, 60.0, 65.0, 72.0]), D_syn, lag=5.0), dtype=float)
    rel_c2 = float(np.max(np.abs(got_zero / np.maximum(ref_c2, 1e-300) - 1.0)))
    if not np.isfinite(rel_c2) or rel_c2 > 1e-9:
        reasons.append(f"Baseline C2 reduction failed (rel err {rel_c2:.2e} > 1e-9)")

    return GateResult(len(reasons) == 0, "E0", {"c2_reduction_rel_err": rel_c2}, reasons)


# ---------------------------------------------------------------------------
# Gate E1: Independent DOP853 backward Riccati ODE verification & stability
# ---------------------------------------------------------------------------
def ode_reference_riccati(
    g_of_s: Callable[[float, bool], float],
    rho_of_s: Callable[[float, bool], float],
    r_mult_of_s: Callable[[float, bool], float],
    T: float,
    s0: float,
    s1: float,
    lag: float = LAG_DEFAULT,
) -> float:
    """Reference backward ODE: dz/du = (z^2 + g(s)*z - rho(s)), dH/du = -r(s)*z, u = Tl - s."""
    Tl = max(T - lag, 0.0)
    if Tl <= 0.0:
        return 0.0
    a = min(s0, Tl)
    b = max(min(s1, Tl), a)
    knots = sorted({0.0, a, b, Tl}, reverse=True)
    z, H = 0.0, 0.0
    for s_hi, s_lo in zip(knots[:-1], knots[1:]):
        if s_hi <= s_lo:
            continue
        mid = 0.5 * (s_hi + s_lo)
        smoking = (s0 <= mid < s1)
        def rhs(u, y):
            s = s_hi - u
            gs = g_of_s(s, smoking)
            rhos = rho_of_s(s, smoking)
            rm = r_mult_of_s(s, smoking)
            return [y[0] * y[0] + gs * y[0] - rhos, -rm * y[0]]
        sol = solve_ivp(rhs, (0.0, s_hi - s_lo), [z, 0.0], method="DOP853", rtol=1e-10, atol=1e-13)
        if not sol.success:
            raise RuntimeError(f"DOP853 failed: {sol.message}")
        z, H = float(sol.y[0, -1]), H + float(sol.y[1, -1])
    return H


def gate_e1_ode_and_stability(
    candidate_fn: Callable,
    rate_laws_fn: Callable,
    th_test: np.ndarray,
    rel_tol: float = 1e-3,
) -> GateResult:
    reasons: list[str] = []
    histories = [
        ("never", 72.0, np.inf, np.inf),
        ("current", 65.0, 20.0, np.inf),
        ("former_early", 70.0, 18.0, 42.0),
        ("former_late", 76.0, 20.0, 58.0),
    ]
    g_of_s, rho_of_s, r_of_s = rate_laws_fn(th_test)
    worst = 0.0
    for label, T, s0, s1 in histories:
        ref = ode_reference_riccati(g_of_s, rho_of_s, r_of_s, T, s0, s1, lag=LAG_DEFAULT)
        D1 = {"s0": np.array([s0]), "s1": np.array([s1])}
        got = float(candidate_fn(th_test, np.array([T]), D1, lag=LAG_DEFAULT)[0])
        err = abs(got / max(ref, 1e-300) - 1.0)
        worst = max(worst, err)
        if not np.isfinite(err) or err > rel_tol:
            reasons.append(f"ODE mismatch ({label}): rel_err={err:.2e} > {rel_tol:.1e}")

    th_small_rho = th_test.copy()
    th_small_rho[3] = math.log(1e-12)
    D_edge = {"s0": np.array([20.0]), "s1": np.array([50.0])}
    h_small = float(candidate_fn(th_small_rho, np.array([70.0]), D_edge, lag=LAG_DEFAULT)[0])
    if not (np.isfinite(h_small) and h_small > 0.0):
        reasons.append(f"Small-rho instability: H={h_small}")

    return GateResult(len(reasons) == 0, "E1", {"max_ode_rel_err": worst, "h_small_rho": h_small}, reasons)


# ---------------------------------------------------------------------------
# Gate E2: Structural invariants & Lean 4 obligation emitter
# ---------------------------------------------------------------------------
def gate_e2_structural_and_lean_stub(
    candidate_id: str,
    candidate_fn: Callable,
    th_test: np.ndarray,
    extra_dim: int,
) -> tuple[GateResult, str]:
    """Check hazard ordering (h_never <= h_former <= h_current) and emit Lean 4 stub."""
    reasons: list[str] = []
    eps = 0.01
    ages = np.array([48.0, 55.0, 65.0, 75.0])
    D_n = {"s0": np.full(len(ages), np.inf), "s1": np.full(len(ages), np.inf)}
    D_f = {"s0": np.full(len(ages), 20.0), "s1": np.full(len(ages), 40.0)}
    D_c = {"s0": np.full(len(ages), 20.0), "s1": np.full(len(ages), np.inf)}

    def haz(D):
        return (candidate_fn(th_test, ages + eps, D) - candidate_fn(th_test, ages - eps, D)) / (2.0 * eps)

    hn, hf, hc = haz(D_n), haz(D_f), haz(D_c)
    min_above_never = float(np.min(hf / np.maximum(hn, 1e-300) - 1.0))
    max_above_curr = float(np.max(hf / np.maximum(hc, 1e-300) - 1.0))
    if min_above_never < -1e-6:
        reasons.append(f"Never-smoker crossing violation: min(hf/hn - 1)={min_above_never:.3e}")
    if max_above_curr > 1e-6:
        reasons.append(f"Exceeds continuing smoker: max(hf/hc - 1)={max_above_curr:.3e}")

    lean_stub = f"""/- Auto-emitted structural proof obligation for {candidate_id} (Gate E2).
   Targets sim/lean_gate_file.py: explicit targeted Mathlib imports, zero sorry. -/
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Tactic.Linarith

namespace SocrateAI.AutoDiscovery.{candidate_id}

def gScale (g0 kappa : Real) (w : Real) : Real := g0 * Real.exp (kappa * w)

theorem reduces_to_c2_at_zero (g0 w : Real) : gScale g0 0 w = g0 := by
  simp [gScale]

theorem gScale_pos (g0 kappa w : Real) (hg : 0 < g0) : 0 < gScale g0 kappa w := by
  exact mul_pos hg (Real.exp_pos _)

#print axioms reduces_to_c2_at_zero
#print axioms gScale_pos

end SocrateAI.AutoDiscovery.{candidate_id}
"""
    return GateResult(
        len(reasons) == 0,
        "E2",
        {"min_hf_over_hn_minus_1": min_above_never, "max_hf_over_hc_minus_1": max_above_curr, "extra_dim": extra_dim},
        reasons,
    ), lean_stub


# ---------------------------------------------------------------------------
# Gate E3: Fisher Information Identifiability Rank & Synthetic P0 Power Check
# ---------------------------------------------------------------------------
def make_synthetic_cohort(n: int = 400, seed: int = 2026) -> dict:
    """Purely synthetic design covariate table (zero real cohort data)."""
    rng = np.random.default_rng(seed)
    smk = rng.random(n) < 0.55
    t0 = rng.uniform(35.0, 76.0, n)
    s0 = np.where(smk, np.minimum(rng.uniform(15.0, 26.0, n), t0 - 2.0), np.inf)
    quit_ = smk & (rng.random(n) < 0.55)
    s1 = np.where(quit_, s0 + rng.uniform(5.0, 35.0, n), np.inf)
    s1 = np.minimum(s1, np.where(quit_, t0 - 1.0, np.inf))
    return {"s0": s0, "s1": s1, "t0": t0, "t1": t0 + rng.uniform(6.0, 14.0, n)}


def poisson_expected_counts(candidate_fn: Callable, th: np.ndarray, D: dict, scale: float = 1.0) -> np.ndarray:
    dH = np.maximum(candidate_fn(th, D["t1"], D) - candidate_fn(th, D["t0"], D), 1e-300)
    return scale * math.exp(float(th[0])) * dH


def gate_e3_identifiability_and_p0(
    candidate_fn: Callable,
    th_alt: np.ndarray,
    extra_idx: list[int],
    n_worlds: int = 4,
    cond_max: float = 1e6,
) -> GateResult:
    """Check Fisher Information rank on [ln_r, ln_g, *extra_idx] and lightweight synthetic P0 LR."""
    reasons: list[str] = []
    D = make_synthetic_cohort(n=400, seed=77)
    mu0 = poisson_expected_counts(candidate_fn, th_alt, D, scale=1.0)
    scale = 250.0 / float(np.sum(mu0))
    mu_ref = mu0 * scale

    check_idx = [0, 2] + list(extra_idx)
    J = np.zeros((len(D["t0"]), len(check_idx)), dtype=float)
    step = 1e-4
    for col, idx in enumerate(check_idx):
        th_p, th_m = th_alt.copy(), th_alt.copy()
        th_p[idx] += step
        th_m[idx] -= step
        lp = np.log(poisson_expected_counts(candidate_fn, th_p, D, scale=scale))
        lm = np.log(poisson_expected_counts(candidate_fn, th_m, D, scale=scale))
        J[:, col] = (lp - lm) / (2.0 * step)

    fim = J.T @ (J * mu_ref[:, None])
    if not np.all(np.isfinite(fim)):
        return GateResult(False, "E3", {"fim_cond": float("inf")}, ["Non-finite Fisher Information Matrix"])
    eigvals = np.linalg.eigvalsh(fim)
    min_ev, max_ev = float(eigvals[0]), float(eigvals[-1])
    cond = float(max_ev / max(min_ev, 1e-30))
    eff_rank = int(np.sum(eigvals > max_ev * 1e-8))

    if eff_rank < len(check_idx):
        reasons.append(f"Rank-deficient FIM: effective rank {eff_rank} < {len(check_idx)}")
    if not np.isfinite(cond) or cond > cond_max:
        reasons.append(f"Sloppy/ill-conditioned FIM: cond={cond:.2e} > {cond_max:.1e}")

    rng = np.random.default_rng(101)
    th_null = th_alt.copy()
    th_null[extra_idx] = 0.0
    mu_null = poisson_expected_counts(candidate_fn, th_null, D, scale=scale)
    scale_null = scale * (float(np.sum(mu_ref)) / float(np.sum(mu_null)))
    mu_null = poisson_expected_counts(candidate_fn, th_null, D, scale=scale_null)

    def fit_sub(y: np.ndarray, free_cell: list[int], start: np.ndarray, sc: float):
        """Profile out baseline rate ln_r analytically (mirrors sim/cell_fast_fit.py)."""
        y_sum = max(float(np.sum(y)), 1e-12)

        def nll(v):
            t = start.copy()
            t[free_cell] = v
            if np.any(np.abs(t[extra_idx]) > 4.0) or not (-6.0 < t[2] < -0.3):
                return 1e12
            dH = np.maximum(candidate_fn(t, D["t1"], D) - candidate_fn(t, D["t0"], D), 1e-300)
            r_hat = y_sum / float(np.sum(sc * dH))
            mu = r_hat * sc * dH
            val = float(np.sum(mu - y * np.log(np.maximum(mu, 1e-300))))
            return val if np.isfinite(val) else 1e12

        r = minimize(nll, start[free_cell], method="Nelder-Mead",
                     options={"maxfev": 80 * len(free_cell), "xatol": 1e-4, "fatol": 1e-5})
        t_out = start.copy()
        t_out[free_cell] = r.x
        dH = np.maximum(candidate_fn(t_out, D["t1"], D) - candidate_fn(t_out, D["t0"], D), 1e-300)
        t_out[0] = math.log(y_sum / float(np.sum(sc * dH)))
        return t_out, float(r.fun)

    free_null, free_alt = [2], [2] + list(extra_idx)
    lr_null, lr_alt = [], []
    if not reasons:
        for _ in range(n_worlds):
            for mu_w, sc_w, bucket in ((mu_null, scale_null, lr_null), (mu_ref, scale, lr_alt)):
                y = rng.poisson(mu_w)
                r_th, nr = fit_sub(y, free_null, th_null, sc_w)
                s_alt = r_th.copy()
                s_alt[extra_idx] = 0.05
                f_th, nf = fit_sub(y, free_alt, s_alt, sc_w)
                f2_th, nf2 = fit_sub(y, free_alt, th_alt, sc_w)
                if nf2 < nf:
                    f_th, nf = f2_th, nf2
                if nr < nf:
                    nf = nr
                bucket.append(2.0 * (nr - nf))

    mean_lr_null = float(np.mean(lr_null)) if lr_null else float("nan")
    mean_lr_alt = float(np.mean(lr_alt)) if lr_alt else float("nan")
    neg_lr = int(sum(x < -1e-6 for x in lr_null + lr_alt))
    if neg_lr > 0:
        reasons.append(f"Negative LR detected: {neg_lr}")

    return GateResult(
        len(reasons) == 0,
        "E3",
        {
            "fim_rank": eff_rank,
            "fim_expected_rank": len(check_idx),
            "fim_cond": cond,
            "mean_lr_null": mean_lr_null,
            "mean_lr_alt": mean_lr_alt,
            "neg_lr": neg_lr,
        },
        reasons,
    )


# ---------------------------------------------------------------------------
# MAP-Elites Archive (slot x extra_params x identifiability_tier)
# ---------------------------------------------------------------------------
@dataclass
class ArchiveEntry:
    candidate_id: str
    slot: str
    extra_params: int
    identifiability_tier: str
    score: float
    code_sha256: str
    metrics: dict


class MapElitesArchive:
    def __init__(self):
        self.cells: dict[tuple[str, int, str], ArchiveEntry] = {}

    @staticmethod
    def _tier(cond: float) -> str:
        if cond < 1e3:
            return "well_conditioned"
        if cond < 1e5:
            return "moderate"
        return "marginal"

    def try_insert(
        self,
        candidate_id: str,
        slot: str,
        extra_params: int,
        source_code: str,
        e0: GateResult,
        e1: GateResult,
        e2: GateResult,
        e3: GateResult,
    ) -> bool:
        if not (e0.passed and e1.passed and e2.passed and e3.passed):
            return False
        tier = self._tier(e3.metrics["fim_cond"])
        score = (
            float(e3.metrics["mean_lr_alt"])
            - 2.0 * extra_params
            - 0.25 * math.log10(max(e3.metrics["fim_cond"], 1.0))
        )
        key = (slot, min(extra_params, 3), tier)
        entry = ArchiveEntry(
            candidate_id=candidate_id,
            slot=slot,
            extra_params=extra_params,
            identifiability_tier=tier,
            score=score,
            code_sha256=hashlib.sha256(source_code.encode("utf-8")).hexdigest()[:16],
            metrics={**e0.metrics, **e1.metrics, **e2.metrics, **e3.metrics},
        )
        prev = self.cells.get(key)
        if prev is None or entry.score > prev.score:
            self.cells[key] = entry
            return True
        return False


# ---------------------------------------------------------------------------
# Candidate F1 prototype + 3 planted-fault negative controls
# ---------------------------------------------------------------------------
CANDIDATE_1_SRC = """
def hcum_logistic_niche(th, T, D, lag=5.0, step_yr=4.0):
    import math
    import numpy as np
    g0, rho0 = math.exp(float(th[2])), math.exp(float(th[3]))
    lk = float(th[11])
    if lk == 0.0:
        return hcum_c2_baseline(th, T, D, lag)
    s0 = np.asarray(D["s0"], dtype=float)
    s1 = np.asarray(D["s1"], dtype=float)
    Tl = np.broadcast_to(np.maximum(np.asarray(T, dtype=float) - lag, 0.0), s0.shape).astype(float, copy=True)
    a = np.minimum(s0, Tl)
    b = np.maximum(np.minimum(s1, Tl), a)
    H = np.zeros_like(Tl)
    z = np.zeros_like(Tl)
    for lo_seg, hi_seg, is_smk in ((b, Tl, False), (a, b, True), (np.zeros_like(Tl), a, False)):
        L_seg = hi_seg - lo_seg
        max_L = float(np.max(L_seg))
        if max_L <= 0.0:
            continue
        n_steps = max(1, int(math.ceil(max_L / step_yr)))
        ds = L_seg / n_steps
        for k in range(n_steps - 1, -1, -1):
            mid = lo_seg + (k + 0.5) * ds
            w_age = 1.0 / (1.0 + np.exp((mid - 50.0) / 10.0))
            gs = g0 * np.exp(lk * w_age + (float(th[9]) if is_smk else 0.0))
            rhos = rho0 * math.exp(float(th[10]) if is_smk else 0.0)
            p, q = tsce_roots(gs, rhos)
            i_k, z = tsce_piece(z, ds, p, q)
            H = H + (math.exp(float(th[8])) if is_smk else 1.0) * i_k
    return H
"""

FAULTY_LEAK_SRC = """
import os
def hcum_leaky(th, T, D, lag=5.0):
    deaths = D["e"]
    return hcum_c2_baseline(th, T, D, lag) + 0.0 * deaths
"""

FAULTY_UNIDENT_SRC = """
def hcum_unidentifiable(th, T, D, lag=5.0):
    import numpy as np
    th_eff = th.copy()
    th_eff[2] = th[2] + th[11] + th[12]
    return hcum_c2_baseline(th_eff, T, D, lag)
"""


def run_selftest() -> None:
    ns = {"hcum_c2_baseline": hcum_c2_baseline, "tsce_roots": tsce_roots, "tsce_piece": tsce_piece}
    exec(CANDIDATE_1_SRC, ns)
    exec(FAULTY_UNIDENT_SRC, ns)
    hcum_logistic_niche = ns["hcum_logistic_niche"]
    hcum_unidentifiable = ns["hcum_unidentifiable"]

    def rates_logistic(th):
        g0, rho0, lk = math.exp(float(th[2])), math.exp(float(th[3])), float(th[11])
        e1, e2, e3 = float(th[8]), float(th[9]), float(th[10])
        g_fn = lambda s, smk: g0 * math.exp(lk / (1.0 + math.exp((s - 50.0) / 10.0)) + (e2 if smk else 0.0))
        rho_fn = lambda s, smk: rho0 * math.exp(e3 if smk else 0.0)
        r_fn = lambda s, smk: math.exp(e1) if smk else 1.0
        return g_fn, rho_fn, r_fn

    th_alt = np.concatenate([BASE_TH, [math.log(2.0)]])
    e0 = gate_e0_static_and_domain(CANDIDATE_1_SRC, hcum_logistic_niche, extra_dim=1)
    e1 = gate_e1_ode_and_stability(hcum_logistic_niche, rates_logistic, th_alt)
    e2, lean_stub = gate_e2_structural_and_lean_stub("LogisticNicheDecel", hcum_logistic_niche, th_alt, extra_dim=1)
    e3 = gate_e3_identifiability_and_p0(hcum_logistic_niche, th_alt, extra_idx=[11], n_worlds=4)

    archive = MapElitesArchive()
    inserted = archive.try_insert("LogisticNicheDecel", "l1_clonal_core", 1, CANDIDATE_1_SRC, e0, e1, e2, e3)
    assert e0.passed and e1.passed and e2.passed and e3.passed and inserted

    e0_leak = gate_e0_static_and_domain(FAULTY_LEAK_SRC, hcum_c2_baseline, extra_dim=0)
    assert not e0_leak.passed

    bad_rates = lambda th: (lambda s, smk: math.exp(float(th[2])) * 1.8,
                            lambda s, smk: math.exp(float(th[3])),
                            lambda s, smk: 1.0)
    e1_bad = gate_e1_ode_and_stability(hcum_logistic_niche, bad_rates, th_alt)
    assert not e1_bad.passed

    th_unident = np.concatenate([BASE_TH, [0.15, 0.15]])
    e3_bad = gate_e3_identifiability_and_p0(hcum_unidentifiable, th_unident, extra_idx=[11, 12], n_worlds=4)
    assert not e3_bad.passed
    print("BLUEPRINT SELFTEST PASS")


if __name__ == "__main__":
    run_selftest()
```

### Synthetic Unit-Test Verification Output (Scratch Run, Zero Real Data)

Executed in scratch on `2026-11-30` (purely synthetic covariates; zero real cohort data):
- **Valid prototype (`LogisticNicheDecel`, Family F1):** `E0=PASS` (`c2_reduction_rel_err = 0.0`), `E1=PASS` (`max_ode_rel_err = 6.32e-4` vs `DOP853`, `h_small_rho = 2.46e-6`), `E2=PASS` (`min(hf/hn - 1) = +0.0828`, `max(hf/hc - 1) = -0.0918`, 19-line Lean 4 obligation emitted), `E3=PASS` (`fim_rank = 3/3`, `fim_cond = 6.41e3`, synthetic `mean_lr_null = 1.85`, `mean_lr_alt = 13.95`, `neg_lr = 0`), inserted into MAP-Elites cell `('l1_clonal_core', 1, 'moderate')`.
- **Planted Fault 1 (outcome leak `"e"` + `import os`):** Rejected by `E0` (`['Forbidden import: os', "Forbidden outcome/data reference string: 'e'"]`).
- **Planted Fault 2 (wrong ODE growth rate):** Rejected by `E1` (`ODE mismatch (never): rel_err=1.80e-01 > 1.0e-03`).
- **Planted Fault 3 (collinear unidentifiable 2-parameter extension):** Rejected by `E3` (`Rank-deficient FIM: effective rank 2 < 4`, `fim_cond = 1.07e+34 > 1.0e+06`).

---

## Section 5 — Open Decisions Required from the Owner

Per `program/PARALLEL-SESSION-PROTOCOL.md` §1 and §5, this parallel session judges nothing, freezes no rules, and edits no repository scripts. Owner approval is required to:
1. Select which candidate family (or pair, e.g., **F1** vs **F5** for `l1_clonal_core`, **F2** for `S5`) enters formal pre-registration first;
2. Approve deployment of the `E0`–`E4` sandbox harness in `sim/` (by the main session) alongside a containerized air-gap from `/mnt/data/...`;
3. Confirm whether Gate `E2` Lean proof obligations will be required before or in parallel with the full Rule P0 preflight (`protocol/POWER-PREFLIGHT.md`).
