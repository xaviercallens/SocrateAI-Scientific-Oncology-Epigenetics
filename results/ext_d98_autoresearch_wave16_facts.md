# Loop D98 Facts — SIMULATED Hypothesis-Triage Funnel (Wave 16, `55 → 3`, Seed `2026120498`), Non-Circular SymPy Matrix Algebra, Z3 UNSAT Checks & Executable Synthetic Fixture Suite (`ext/D98`)

> **Status:** `not human-checked` — authored `2026-12-04` by a language model (`Antigravity / Gemini`). **100% SIMULATED screening funnel in Part A** (`55 → 34 → 21 → 13 → 8 → 5 → 3`, seed `2026120498`, `200`-world synthetic permutation null, simulated `40%` holdout draw that is an independent synthetic draw and NOT a split of real data; opens no biological dataset, makes no network calls, runs no Lean compiler). Parts B (SymPy `3x3` matrix derivations + `3/3` narrow fixed-instance Z3 UNSAT checks) and C (`8/8` self-authored synthetic fixture validators) execute directly in the embedded script. Research-only; no clinical/dosing statements; zero NHANES access.
> **Feedback read:** REV-2026-12-04-06 — changed: `06-4` (reported exact decision margins between lowest retained and highest pruned scores at every stage `R1`–`R6`, `0.00008–0.00797`, rather than differences between consecutive stage cutoffs, and compared them against the synthetic composite redraw SD `0.01080`), `06-6` (explicitly decoupled `separation` from `prior_mean` and reported exact `Pearson` and `Spearman` correlations over both all `55` rows and the `45` typed-true rows), `06-8` / `05-3` (replaced hand-typed polynomial cancellations with genuine `sympy.Matrix` derivations `L = D - W = B^T W_e B`, `P = δJ + R`, and signed sheaf Laplacian determinants `det(L_frust) = 4` vs `det(L_cons) = 0`), `05-2` (named the exact narrow fixed-instance scope of all `3` Z3 UNSAT checks and stated plainly next to TOP 3 that all `3` top-ranked rows have NO symbolic or empirical support inside `D98`), and `06-15` (wrote the embedded script docstring last so it makes no claims about sibling branches or unmerged modules); not changed: `06-1`–`06-3` apply to Lean 4 theorem modules, `06-5`, `06-7`, and `06-9`–`06-14` apply to live CCLE/cohort empirical packages (`D99`–`D100`).

## Rule commit seen

`Rule commit seen: 8acc72ddc23c8051a1d4fc884a4dd4a5adf74a4b`

## Files opened

- `results/ext_d94_autoresearch_wave15_facts.md` and `results/ext_d94_autoresearch_wave15_antigen_escape_bh3_hodge.json` (merged on `origin/main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — 100% SIMULATED Wave 16 Funnel (`55 → 3`, seed `2026120498`, `200`-world synthetic null, uncorrected `perm_p`):**
  - Composite weights pre-stated: `prior = 0.40`, `train_auroc = 0.20`, `sim_holdout_auroc = 0.20`, `stability = 0.10`, `calibration = 0.10`.
  - **Prior / separation coupling diagnostics (`06-6`):**
    - `Spearman(prior_mean, composite)`: **`0.94251`** across all `55` rows; **`0.90161`** within the `45` typed-true rows.
    - `Pearson(separation, prior_mean)`: **`0.91949`** across all `55` rows (`Spearman = 0.64601`); within the `45` typed-true rows, **`Pearson = 0.42087`** (`Spearman = 0.36661`).
    - Typed-false elimination is **true by construction**: `max typed-false composite = 0.43971` vs `min typed-true composite = 0.67463` (built-in gap `0.23492`; `0` typed-false rows survive `R1`).
    - Permutation floor: **`15` of `55` rows** sit on the `1/201 = 0.004975` floor (`200` permutations, uncorrected — the `200`-world test cannot rank those `15` rows).
  - **Exact stage pruning gaps (`lowest retained - highest pruned`, `06-4`) vs synthetic redraw SD (`0.01080`):**
    - `R1 (55 → 34)`: `H43 (0.71453) - H33 (0.71395) = 0.00058` (`0.05x` redraw SD)
    - `R2 (34 → 21)`: `H16 (0.75294) - H38 (0.75286) = 0.00008` (`0.01x` redraw SD)
    - `R3 (21 → 13)`: `H21 (0.76794) - H30 (0.76694) = 0.00100` (`0.09x` redraw SD)
    - `R4 (13 → 8)`: `H11 (0.77699) - H03 (0.77478) = 0.00221` (`0.20x` redraw SD)
    - `R5 (8 → 5)`: `H37 (0.78092) - H02 (0.78013) = 0.00079` (`0.07x` redraw SD)
    - `R6 (5 → 3)`: `H01 (0.79748) - H29 (0.78951) = 0.00797` (`0.74x` redraw SD)
  - **Simulated TOP 3 with explicit D98 support disclosure (`05-2`):**
    1. Rank `1`: `H19` (`P3_Ext_Immune`, composite `0.82488`) — **NO symbolic or empirical support inside `D98`** (simulated rank only).
    2. Rank `2`: `H10` (`P2_SLFN11_DDR`, composite `0.80291`) — **NO symbolic or empirical support inside `D98`** (simulated rank only).
    3. Rank `3`: `H01` (`P1_CCLE_Calib`, composite `0.79748`) — **NO symbolic or empirical support inside `D98`** (simulated rank only).
    - Full `55`-row simulated ledger is in sibling `ext_d98_autoresearch_wave16_ledger.psv`.
- **Part B — Non-Circular SymPy Matrix Derivations (`06-8`) & Narrow Fixed-Instance Z3 UNSAT (`3/3`, `05-2`):**
  - *SymPy 1 (`3x3` Weighted Graph Laplacian):* Constructed explicit `sympy.Matrix` oriented incidence `B`, diagonal weights `W_e = diag(w12, w23, w31)`, degree `D`, adjacency `W`, and `L = D - W`; derived symbolically `L - B^T W_e B = 0`, `x^T L x - (Bx)^T W_e (Bx) = 0`, `L = L^T`, and `L * 1 = 0`.
  - *SymPy 2 (`3x3` Row-Stochastic Dobrushin Matrix & Signed Sheaf Frustration):* Constructed symbolic `3x3` row-stochastic matrix `P` and `R = P - δJ`; derived `P * 1 = 1` and `R * 1 = (1 - 3δ) * 1`. Constructed `3x3` signed cellular sheaf incidence matrices `B_frust` (`r_ca = -1`) and `B_cons` (`r_ca = +1`), yielding `det(B_frust^T B_frust) = 4 ≠ 0` (invertible, trivial kernel) vs `det(B_cons^T B_cons) = 0` (singular, harmonic kernel).
  - *Z3 UNSAT (`3/3`, exact narrow fixed-instance scope):*
    1. `Z3_1_3node_dobrushin_strict_contraction` (`unsat`) — fixed `3`-node, `2`-row single-step stochastic matrix with entry floor `δ > 0`.
    2. `Z3_2_3node_frustrated_triangle_energy_pos` (`unsat`) — fixed `3`-node frustrated signed triangle (`r_ab = 1, r_bc = 1, r_ca = -1`) with positive edge weights and `x_a ≠ 0`.
    3. `Z3_3_3sample_ols_residual_norm_contraction` (`unsat`) — fixed `3`-sample univariate zero-mean OLS residual sum-of-squares `≤` total sum-of-squares (`β` computed directly by Z3).
- **Part C — `8/8` Executable Self-Authored Synthetic Fixture Validators (`V1`–`V8`):** All `8` callable Python validators (`V1_housekeeping_inflation_guard` through `V8_sheaf_frustration_zero_energy_guard`) passed on clean synthetic fixtures and caught injected faults with exact diagnostic strings; these are **self-authored in-script fixture unit tests** (they do NOT run on live cohorts or on Part A).
- **Provenance:** Embedded script SHA-256 `a3e082b8c3a1d8937f7f9c373027e5f9757d94640af83e6014a0db7a9e25f01c` in sibling JSON `ext_d98_autoresearch_wave16_ccle_calib_slfn11_sheaf.json`.

## Opposite findings

- **Part A generates no empirical knowledge:** All `330` Part A metrics come from synthetic Monte Carlo draws and script-defined priors (`Spearman(prior, composite) = 0.94251`); elimination of all `10` typed-false decoys is forced by construction via the typed parameter gap (`0.23492`); and every stage pruning gap (`0.00008–0.00797`) is strictly smaller than the synthetic redraw SD (`0.01080`, `1.4x`–`135x` narrower than redraw noise), meaning individual boundary rankings flip easily under re-seeding.
- **Zero symbolic or empirical support in `D98` for the simulated TOP 3 (`05-2`):** None of `H19`, `H10`, or `H01` belongs to `P5_Lean_Sheaf`, so none is touched by Part B's fixed `3`-node SymPy/Z3 algebraic checks, and `D98` opens no biological dataset.
- **Fixed-size scope of Part B & synthetic scope of Part C:** Part B's SymPy/Z3 checks establish identities/UNSAT only for fixed `3`-node / `3`-sample real-arithmetic instances (not arbitrary finite graphs or empirical datasets), and Part C's `8/8` validators test only self-authored in-script fixtures.

## Exploratory

- All outputs in `ext_d98_*` are `not human-checked` simulated screening, symbolic-instance, and fixture-test outputs; none constitute empirical findings, clinical statements, or tier changes.
