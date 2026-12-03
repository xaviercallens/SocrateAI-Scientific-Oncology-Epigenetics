Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Status: DRAFT proposals, not registered, owner decides: pre-registration protocol drafts + Pinned-Mathlib Lean 4 proof proposal suite (Track D17). None of the 35 Lean theorems was ever compiled.
Rule commit seen: `22d4bb204a06f31ee8e859745a3f14d894b10b61`. Research hypothesis-generation infrastructure only; zero clinical claims or personal guidance.

# Track D17: DRAFT Pre-Registration Proposals (`PREREG-F1-NICHE`, `PREREG-U1AB-CLOCK`; not registered, owner decides) & Pinned-Mathlib Lean 4 Proof Proposals

> **Verification Status Notice (`Tier [C]`):** All 5 Lean 4 proposal modules in `ext_d17_lean4_proof_proposals.json` are **NEVER COMPILED (no Lean kernel check). Tier [C] label only: STATICALLY PRE-CHECKED, UNCOMPILED LOCALLY (lean absent on container); run sim/lean_gate_file.py on host with LEAN_ENV_B ; any tier change is an owner decision**. Static pre-checking (`d17_lean_precheck.py`) passed `5/5` modules (`35` theorems) and caught `5/5` planted faults, but NO local `lean` kernel compilation occurred on this container.

---

## Protocol 1: `PREREG-F1-NICHE` — Logistic Niche Deceleration (`F1_LogisticNicheDecel`) vs `E51` Step-at-50 Rival & `C2` Baseline

- **SHA-256 of the draft schema text only (not a registration, not a freeze; stale after the review edits):** `ef5c36bb61bd54c654dc1e831bdcbaac5b5ce944c0e754eb13481be897689009`
- **Target Slot (`layers/STATUS.md`):** `l1_clonal_core` (secondary: `l1_normal_tissue_clonal_selection`)
- **Intake Registry Mapping (`layers/intake/`):** Proposed row `P-F1-NICHE` in `layers/intake/PROTOCOLS.psv` (status `draft`; requires `governance_checked=yes` and human review before any registry status change (owner-gated)); linked to `req_l1_normal_tissue_clonal_selection` in `layers/intake/DATA_REQUESTS.psv`.
- **Unit-Validation Script Mapping (`sim/unitval_*`):** Directly addresses `sim/unitval_chip.py` (`C-091` U2 FAIL: constant blood-clone growth misses age shape), `sim/unitval_u2b.py` (`C-093` U2b fragile pass at `A0=50`), and `sim/unitval_u2c.py` (`C-098` U2c NOT REPLICATED in patient cohorts under 40).

### 1.1 Mathematical Specification & Parameter Bounds
1. **Baseline `C2` (`k_extra = 0`):** Two-Stage Clonal Expansion (TSCE) exact backward Riccati cumulative hazard `H_C2(T; theta)` with fixed `lag = 5.0 yr` and 11 baseline parameters `theta[0..10]` (`g0 = exp(theta[2])`, `rho0 = exp(theta[3])`, smoking promotion multiplier `exp(theta[9])`). Conjugate-rationalized Riccati roots (`tsce_roots_safe`, `tsce_piece_safe`) guarantee zero `NaN`/`Inf` even as `rho -> 0` (`tiny_rho_h = 8.34e-13`).
2. **Candidate `F1_LogisticNicheDecel` (`k_extra = 1`):** Replaces constant baseline net clonal growth `g0` with a smooth age-decelerating niche factor governed by one scalar log-multiplier `lk = theta[11] = ln(kappa_niche)`:
   $$w_{\text{age}}(s) = \frac{1}{1 + \exp((s - A_0) / \tau)}, \qquad g_{\text{eff}}(s) = g_0 \cdot \exp\!\left(lk \cdot w_{\text{age}}(s) + \theta_9 \cdot \mathbb{I}_{\text{smk}}(s)\right)$$
   - **Fixed structural constants (NOT fitted):** `A0 = 50.0 yr`, `tau = 10.0 yr`, `lag = 5.0 yr`, piecewise Riccati integration step `step_yr = 2.0 yr` (writer-reported against DOP853 ODE reference: `max_ode_rel_err = 2.88e-4 < 1e-3`).
   - **Proposed parameter bounds (draft):** `lk in [-2.0, 2.0]` (`kappa_niche = exp(lk) in [0.1353, 7.3891]`).
   - **Exact nested reduction:** At `lk = 0`, `F1` reduces identically to `C2` (`c2_reduction_rel_err = 0.0`, `scalar_vs_vec_diff = 0.0`).
   - **Reference alternative effect size (external anchor):** `lk_alt = ln(2.0) = 0.693147` (`kappa_niche = 2.0`, anchored to `C-093` blood-clone early/late ratio `~2.03`; zero exposure to NHANES mortality outcomes).
3. **Equal-DOF rival candidate `E51_StepAt50` (`k_extra = 1`; reference only, not coupled to E51 and not mandatory; whether any E51 rival is used is for the owner to decide after reading E51):** discontinuous step switch as described in `protocol/PREREG-E51-age-dependent-growth.md` (`g_eff(s) = exp(lk) * g0` for `s < 50.0`, `g0` for `s >= 50.0`, `A0 = 50.0` fixed).

### 1.2 Identifiability, Synthetic Power Sweep & Minimum Event Floor
Anchored strictly on 100% synthetic covariates (`d3_results.json`, `d8_alphaevolve_r2_results.json`):
- **D3 AlphaEvolve Sandbox (Gates E0–E4 all PASS):** `FIM rank = 3/3`, `FIM cond = 766.23`, `profile_flat_frac = 0.467 < 0.60`, `mean_lr_null = 0.91`, `mean_lr_alt = 15.914`, `rival_sep_lr (F1 vs E51 step-at-50) = +3.557` (`+3.56`), `neg_lr = 0`, `neg_share_count = 0` (`min(h_f/h_n - 1) = +0.1076`, `max(h_f/h_c - 1) = -0.0294`), `E4 (U2_synthetic_chip)` `max_young_log_err = 0.0` vs rival `20.2137`.
- **D8 Event-Floor Sweep (`n_syn = 1,800`, Asimov expected-count Fisher/LR):**

| Target Events | `FIM cond` | `profile_flat_frac` | `Asimov LR (vs C2)` | `Approx P0 Power` | Eligibility (`pwr >= 0.80` & `flat < 0.60`) |
|---:|---:|---:|---:|---:|---|
| **180 (min floor)** | `520.64` | `0.385` | `14.359` | **`0.966`** | **PASS (`min_events = 180`)** |
| 500 | `520.64` | `0.231` | `39.885` | `1.000` | PASS |
| 1,200 | `520.64` | `0.154` | `95.724` | `1.000` | PASS |
| 3,000 | `520.64` | `0.077` | `239.310` | `1.000` | PASS |

### 1.3 Blinding Boundary & Rule P0 (draft text, no outcome read proposed)
- **Isolation while drafting:** Zero NHANES outcome columns (`mortstat`, `ucod`), SEER incidence counts, or real clinical endpoints were accessed during D3, D8, or D17 protocol construction.
- **Rule P0 (draft text):** These drafts must NOT be run on the pooled NHANES sample (`31,275` adults, `1,035` cancer deaths, as stated in ledger row C-068 on main) before the owner has read E51 and decided. No outcome read is proposed here. If the owner ever registers a test, a rule P0 preflight (null and alternative simulations on the covariate matrix, no outcome read) with the threshold and optimiser written in the registration would come first; the numbers `>= 100` null, `>= 60` alternative, type I `<= 0.07`, power `>= 0.80` are the writer's suggestions only.
- **Controls K1–K4 (proposed, if the owner ever registers):** `K1` exact cohort/event count match; `K2` restricted `lk = 0` log-likelihood matches `C2` reference within `0.05`; `K3` bit-identical design arrays to preflight; `K4` full `--selftest` passes including planted faults (sign flip of `lk`, outcome-leak AST guard, restart-rule removal, scalar-`T` NaN check, bounds bypass).

### 1.4 Primary/Secondary Endpoints, Falsification & Kill Criteria (DRAFT proposal, not registered)
- **Primary Endpoint P1:** `LR_F1_vs_C2 = 2 * (ll_F1 - ll_C2)` tested against `T_F1` (nominal `chi2_1` bar `3.84`; preflight-calibrated expected `~4.1–4.2`).
- **Primary Rival Separation Endpoint P2 (equal-DOF non-nested):** `Delta_LR(F1 - E51) = 2 * (ll_F1 - ll_E51)`.
- **Secondary Read-Outs (no verdict):** `R1` 1D profile likelihood of `lk` on `[-2.0, 2.0]`; `R2` sensitivity at `A0 in {40, 50, 60}` and `tau in {5, 10, 15}`; `R3` sex-stratified & period-split fits; `R4` clamp counter and former-smoker hazard bracket verification (`h_n <= h_f <= h_c`).

| Observed Outcome | Draft decision proposal (not binding, owner decides) |
|---|---|
| Any control `K1–K4` or `--selftest` fails | **UNINFORMATIVE** — halt immediately; real outcomes NOT read; no rerun. |
| `LR_F1_vs_C2 <= T_F1` | **draft category 1: not separated from `C2`** (writer-reported power `>= 0.966` at `kappa_niche = 2.0` for `n_events >= 180`). |
| `LR_F1_vs_C2 > T_F1` and `lk_hat < 0` | **draft category 2: opposite sign** — growth accelerates rather than decelerates with age. |
| `LR_F1_vs_C2 > T_F1`, `lk_hat > 0`, and `Delta_LR(F1 - E51) <= -3.84` (or `Delta_LR < 0` with `LR_E51_vs_C2 > T_E51`) | **draft category 3: the `E51` step-at-50 rival fits better** — discontinuous midlife switch beats smooth logistic deceleration. |
| `LR_F1_vs_C2 > T_F1`, `lk_hat > 0`, and `-3.84 < Delta_LR(F1 - E51) < +2.0` | **draft category 4: better than `C2`, not separated from `E51`** — age-deceleration shape unidentifiable at observed sample size. |
| `LR_F1_vs_C2 > T_F1`, `lk_hat > 0`, and `Delta_LR(F1 - E51) >= +2.0` (strong at `>= +3.56`) | **draft category 5: better than both `C2` and `E51`**. |

---

## Protocol 2: `PREREG-U1AB-CLOCK` — Decomposed Somatic Mutation Clock (`U1a` Linear Age-Clock + `U1b` Discrete Differentiation/Exposure Jump)

- **SHA-256 of the draft schema text only (not a registration, not a freeze; stale after the review edits):** `306d7738ea63c5ec02a8057657cb325f389e03300d4b11bd6ad386bf97e7014d`
- **Target Slot (`layers/STATUS.md`):** `l1_somatic_mutation_clock` (slot id NOT FOUND in layers/ on origin/main at review: owner to choose the slot; secondary: `l1_mutational_signatures`, `l1_intrinsic_risk_debate`, `l1_normal_tissue_clonal_selection`)
- **Intake Registry Mapping (`layers/intake/`):** Proposed row `P-U1AB-CLOCK` in `layers/intake/PROTOCOLS.psv` (status `draft`); linked to `req_l1_mutational_signatures` and `req_l1_intrinsic_risk_debate` in `layers/intake/DATA_REQUESTS.psv`.
- **Ledger mapping (`program/CLAIMS.psv`; the draft only proposes to address these rows, it resolves nothing; ledger changes are owner-only):**
  - Proposes to address **`X-017` (`U1` CONTRADICTED)** (`sim/unitval_mutation.py`): splits monolithic constant-rate `U1` into `U1a` (continuous linear background rate `r_const + r_div * d`) plus `U1b` (discrete differentiation/exposure jumps `Delta_s * I_s` with state-specific variance `sigma_s^2`), explaining why differentiated B cells and cirrhotic/aged hepatocytes depart from a single-line fit while stem and post-mitotic cells remain linear.
  - Proposes to address **`C-096` (`U6` FAIL)** (`sim/unitval_round3.py`): eliminates dependence on unverified stem-cell division counts (`1.35e8` vs `50,000–200,000` blood stem-cell discrepancy, ratio `1,350`) by parameterizing an explicit division-independent clock `r_const > 0` testable directly against `R_U6_DivisionOnly` (`r_const = 0`).

### 2.1 Empirical Grounding from Stream D7 (`d7_u1_normal_tissue_clocks.json`: 6 PMC OA Full Texts + 3 Abstracts)

| Study | Access | PMID / PMCID | Quantitative Anchor Extracted in D7 |
|---|---|---|---|
| **Machado et al. 2022** (*Nature*) | PMC OA full text | `35948631` / `PMC9402440` | 717 normal B/T cells & HSPCs: HSPCs `16 SNVs/yr` (CI `13–19`, SD `70`); naive B `15/yr` (`+110` jump); memory B `17/yr` + **`+1,034 SNVs`** (CI `604–1,465`, SD **`820`**, `P < 10^-16` variance heterogeneity); naive T `22/yr` (`+59`); memory T `25/yr` (`+277`, SD `592`). |
| **Brunner et al. 2019** (*Nature*) | PMC OA full text | `31645727` / `PMC6837891` | 482 liver microdissections (5 normal, 9 cirrhotic): continuous rate `33 SNVs/yr` (CI `-17 to 84`); cirrhosis jump **`+1,251 SNVs`** (CI `233–2,268`, `p = 0.02`), independent of age. |
| **Brazhnik et al. 2020** (*Sci Adv*) | PMC OA full text | `32064334` / `PMC6994209` | 48 single hepatocytes (12 donors, 5 mo–77 yr) + LSCs: young `<=36 yr` `1,222 ± 855` vs aged `>=46 yr` `4,054 ± 1,168` (+4 outliers `20,557–37,897`); LSCs `11` vs differentiated hepatocytes `21` SNVs/mitosis (`p = 1.26e-4`), Levene variance `p = 1.42e-3`; reports exponential fit `R = 0.892` in differentiated hepatocytes (**key falsification benchmark**). |
| **Cagan et al. 2022** (*Nature*) | PMC OA full text | `35418684` / `PMC9021023` | 208 intestinal crypts across 16 mammalian species: human colon **`47.12 SNVs/yr`** vs mouse `796.42/yr`; colibactin signature in `21%` of human crypts (`P = 7e-14`); end-of-lifespan burden varies only `2.94`-fold across `30.44`-fold lifespan range. |
| **Mitchell et al. 2022** (*Nature*) | PMC OA full text | `35650442` / `PMC9177428` | 3,579 single-cell HSC colonies (10 donors, 0–81 yr): linear **`16.8 SNVs/yr`** (CI `16.5–17.1`), `0.71 indels/yr`, birth intercept **`~55 SNVs`**, telomere attrition `30.8 bp/yr` bounding symmetric divisions to `1–2/yr`. |
| **Fabre et al. 2022** (*Nature*, key `Mitchell_2022_Nature_HSC`) | PMC OA full text | `35650444` / `PMC9177423` | 697 CH clones (385 donors `>=55 yr`) + 1,731 WGS colonies: birth intercept **`~55 SNVs`**, linear somatic molecular clock after birth; `92.4%` constant exponential growth in older age with earlier-life deceleration in DNMT3A. |
| **Abascal et al. 2021** (*Nature*, NanoSeq) | Abstract only | `33911282` | Post-mitotic neurons accumulate somatic mutations linearly without cell division (`~17 SNVs/yr` anchor) at rates comparable to mitotically active tissues; mature blood/colon burdens match stem cells. |
| **Moore et al. 2021** (*Nature*) | Abstract only | `34433962` | 29 human somatic & germline cell types: ubiquitous SBS1 and SBS5/40 plus tissue-specific SBS18/exogenous burdens; lowest rate in spermatogonia. |
| **Lee-Six et al. 2019** (*Nature*) | Abstract only | `31645730` | 445 normal colorectal crypts (42 donors): continuous ubiquitous age clocks plus sporadic regional exposures (colibactin, APOBEC). |

### 2.2 Mathematical Specification & Heteroscedastic WLS Test Design
1. **Unified Model (`U1ab_LinearPlusJumpClock`):**
   $$M(a, d, I_s) = m_0 + (r_{\text{const}} + r_{\text{div}} \cdot d) \cdot a + \Delta_s \cdot I_s$$
   - `m0 in [0, 500]` (birth intercept, anchor `55.0 SNVs`), `r_const in [0, 100]` (`U1a` division-independent rate, anchor `17.0 SNVs/yr`), `r_div in [0, 20]` (mitosis-coupled rate, anchor `1.0 SNV/div`), `Delta_s in [0, 10,000]` (`U1b` discrete jump, anchors `+1,034` AID / `+1,251` cirrhosis).
   - Writer-reported ODE agreement against DOP853 Gaussian-pulse integration: `max_ode_rel_err = 0.0`, `birth_err = 0.0`.
2. **Mandatory Rivals:**
   - **`R_U1_PureLinear` (`Delta_s = 0`):** Tests whether `U1b` discrete jumps are required (`1 df`).
   - **`R_U6_DivisionOnly` (`r_const = 0`):** Predicts zero post-mitotic accumulation (`M(a, d=0, I=0) = m0`); tests whether `U1a` division-independent mutagenesis is required (`1 df`).
   - **`R_Quad_NonlinearAge` (`+ beta_2 * a^2`):** Falsification rival checking non-linear acceleration in healthy stem/post-mitotic cells (`1 df`).
3. **Heteroscedastic WLS Estimator:** Because variance expands `>100`-fold across cell states (`Machado 2022`: HSPC SD `70` vs memory B SD `820`, `P < 10^-16`), homoscedastic OLS is invalid. The proposed estimator is exact heteroscedastic Gaussian MLE (WLS) with stratum weights `w_i = 1 / sigma_{c(i)}^2`:
   $$\text{NLL}(\beta) = \frac{1}{2} \sum_{i=1}^{N} \left[ \left(\frac{y_i - X_i \beta}{\sigma_i}\right)^2 + 2 \ln(\sigma_i) + \ln(2\pi) \right]$$
   with biological-unit design matrix `X = [1, age/10, (div/30)*(age/10), I_s]`.

### 2.3 D13 Identifiability & Sample-Size Floors (writer-reported from a scratch JSON not in the repository; unverified) (`ext_d13_alphaevolve_r3_results.json`)

| Arm / Panel | `FIM rank` | `FIM cond (N=120)` | `N = 20` Asimov LR / Power (MC 200w) | `N = 40` Asimov LR / Power (MC 200w) | `min_N` Floor (`pwr >= 0.80`) |
|---|---|---|---|---|---|
| **Unified 4-Class Panel** (vs `R_U1_PureLinear`) | `4/4` | **`2,026.69`** | `7.831` / Asimov `0.799` (MC **`0.850`**) | `15.672` / Asimov **`0.977`** (MC `0.965`) | **`20` MC / `40` Asimov** |
| **Unified 4-Class Panel** (vs `R_U6_DivisionOnly`) | `4/4` | **`2,026.69`** | `56.909` / Asimov `1.000` (MC `1.000`) | `112.380` / Asimov `1.000` (MC `1.000`) | **`20` MC / `20` Asimov** |
| **Arm 1: Lymphoid AID Jump** (`Machado 2022`) | `3/3` | `1,304.27` | `15.558` / Asimov `0.976` (MC `0.970`) | `31.130` / Asimov `1.000` (MC `1.000`) | `20` cells |
| **Arm 2: Liver Cirrhosis Jump** (`Brunner 2019`) | `3/3` | `252.22` | `16.725` / Asimov `0.983` (MC `0.995`) | `33.537` / Asimov `1.000` (MC `1.000`) | `20` cells |
| **Arm 3: Neuron vs Colon** (`Abascal`/`Cagan`) | `3/3` | `211.96` | `41.015` / Asimov `1.000` (MC `1.000`) | `79.449` / Asimov `1.000` (MC `1.000`) | `20` cells |

- **Blinding Boundary:** D7 papers were used solely to parameterize synthetic power sweeps and define hypotheses; confirmatory testing of `PREREG-U1AB-CLOCK` requires **held-out** single-cell or duplex (NanoSeq/SCMDA/colony WGS) normal-tissue cohorts NOT included in the 9 D7 studies (minimum `N >= 40` cells across age span `>= 40 yr` per unified panel, `>= 20` per individual arm).

### 2.4 Falsification & Kill Criteria (DRAFT proposal, not registered) (`Asimov / WLS LR >= 3.84` nominal; `>= 5.02` Holm-corrected)
1. **Draft contradiction criterion for `U1a` (division-independent clock):** `U1a` is in the draft 'contradicted' category if in post-mitotic tissue (`d = 0`), `LR(U1ab vs R_U6_DivisionOnly) < 3.84` OR `r_const_hat <= 0`.
2. **Draft contradiction criterion for `U1a` linearity:** `U1a` linearity is in the draft 'contradicted' category if adding `beta_2 * a^2` to healthy stem/post-mitotic strata achieves `LR >= 3.84` with `beta_2 > 0` across `>= 2` independent tissues (after excluding pre-registered somatic-outlier mixtures).
3. **Draft contradiction criterion for `U1b` (discrete jumps):** `U1b` is in the draft 'contradicted' category if in matched-age stem-vs-differentiated or normal-vs-exposed comparisons, `LR(U1ab vs R_U1_PureLinear) < 3.84` OR `Delta_hat <= 0`.
4. **Draft contradiction criterion for `U1b` discreteness:** Discrete jump `Delta_s * I_s` is in the draft 'contradicted' category in favor of a continuous rate-shift model if an interaction slope `delta_r * a * I_s` beats `Delta_s * I_s` by `Delta_LR >= 3.84`.
5. **Joint Confirmation:** `U1ab` is in the draft 'both comparisons met' category only if BOTH `LR(vs R_U1_PureLinear) >= 5.02` (`Delta_hat > 0`) AND `LR(vs R_U6_DivisionOnly) >= 5.02` (`r_const_hat > 0`) pass Holm correction while the quadratic curvature check remains null (`LR < 3.84`).

---

## Consolidated Pinned-Mathlib Lean 4 Proof Proposal Suite (`Tier [C]`)

All 5 proposal modules follow `lean/NetworkModel.lean` and `lean/DualModel.lean` conventions: explicit pinned Mathlib imports only, zero `sorry`, zero `admit`, zero custom `axiom`, explicit `PROVED HERE` vs `NOT PROVED HERE` headers, and `#print axioms` for every declared theorem (`35` theorems total, NEVER compiled by any Lean kernel).

**Static Pre-Checker Results (`d17_lean_precheck.py`):**
- Clean modules passed: **`5/5`**
- Planted-fault negative controls caught: **`5/5`** (`PF1_BlanketImportMathlib`, `PF2_SorryProofStub`, `PF3_AdmitProofStub`, `PF4_CustomAxiomInjection`, `PF5_MissingRequiredTheorem`).

### Possible host verification commands (reference text only; the owner or main session decides whether to compile, and any tier change is owner-only)
Nothing here authorises placing files in `lean/` or running anything. The commands are the writer's suggestion for an owner-approved compile:

### `LEAN-F1-NICHE` — `lean/F1_NicheDecel.lean` (7 theorems; SHA-256 `b6be23da802b441bdf9052d25bb5f993ec1aaf742c2416147af6b08adda8b23c`)
- **Tier Status:** NEVER COMPILED (no Lean kernel check). Tier [C] label only: STATICALLY PRE-CHECKED, UNCOMPILED LOCALLY (lean absent on container); run sim/lean_gate_file.py on host with LEAN_ENV_B ; any tier change is an owner decision
- **Pinned Imports (6):** `Mathlib.Analysis.SpecialFunctions.Exp, Mathlib.Tactic.Linarith, Mathlib.Tactic.Positivity, Mathlib.Tactic.Ring, Mathlib.Tactic.FieldSimp, Mathlib.Tactic.NormNum` (blanket `import Mathlib`: `False`)
- **Theorems (7):** `logisticWeight_bounds`, `logisticWeight_strictAnti`, `decelMultiplier_pos`, `decelMultiplier_strictAnti`, `decelMultiplier_asymptotic_bounds`, `decelMultiplier_at_zero_eq_one`, `effectiveGrowth_at_zero_eq_baseline`
- **Host Gate Command (run on host with `LEAN_ENV_A` & `LEAN_ENV_B`):**
```bash
LEAN_ENV_B=/mnt/data/home/xavkal/lake_packages python3 sim/lean_gate_file.py lean/F1_NicheDecel.lean logisticWeight_bounds logisticWeight_strictAnti decelMultiplier_pos decelMultiplier_strictAnti decelMultiplier_asymptotic_bounds decelMultiplier_at_zero_eq_one effectiveGrowth_at_zero_eq_baseline
```
### `LEAN-F4P-METH` — `lean/F4_PairedMeth.lean` (7 theorems; SHA-256 `073d4a070e2af7a0dba377fa1351d4656e70b65929cae7a80c6595924e389b27`)
- **Tier Status:** NEVER COMPILED (no Lean kernel check). Tier [C] label only: STATICALLY PRE-CHECKED, UNCOMPILED LOCALLY (lean absent on container); run sim/lean_gate_file.py on host with LEAN_ENV_B ; any tier change is an owner decision
- **Pinned Imports (4):** `Mathlib.Analysis.SpecialFunctions.Exp, Mathlib.Tactic.Linarith, Mathlib.Tactic.Positivity, Mathlib.Tactic.Ring` (blanket `import Mathlib`: `False`)
- **Theorems (7):** `methModifier_pos`, `modifiedHazard_pos`, `methModifier_strictMono`, `modifiedHazard_mono`, `methModifier_zero_slope`, `modifiedHazard_zero_slope`, `modifiedHazard_baseline_meth`
- **Host Gate Command (run on host with `LEAN_ENV_A` & `LEAN_ENV_B`):**
```bash
LEAN_ENV_B=/mnt/data/home/xavkal/lake_packages python3 sim/lean_gate_file.py lean/F4_PairedMeth.lean methModifier_pos modifiedHazard_pos methModifier_strictMono modifiedHazard_mono methModifier_zero_slope modifiedHazard_zero_slope modifiedHazard_baseline_meth
```
### `LEAN-F6-CIN` — `lean/F6_WithinStratum.lean` (8 theorems; SHA-256 `588ab6c607368f29e8b9a267b504999c9fa1ecfe8f178ef084017b7654a242cc`)
- **Tier Status:** NEVER COMPILED (no Lean kernel check). Tier [C] label only: STATICALLY PRE-CHECKED, UNCOMPILED LOCALLY (lean absent on container); run sim/lean_gate_file.py on host with LEAN_ENV_B ; any tier change is an owner decision
- **Pinned Imports (5):** `Mathlib.Analysis.SpecialFunctions.Exp, Mathlib.Tactic.Linarith, Mathlib.Tactic.Positivity, Mathlib.Tactic.Ring, Mathlib.Tactic.FieldSimp` (blanket `import Mathlib`: `False`)
- **Theorems (8):** `cinFactor_pos`, `cinFactor_ge_one`, `cinFactor_mono`, `cinFactor_strictMono`, `cinFactor_at_zero_fga`, `stratumRate_at_zero_fga`, `within_stratum_ratio_scale_invariant`, `within_stratum_rate_ratio_eq_exp_diff`
- **Host Gate Command (run on host with `LEAN_ENV_A` & `LEAN_ENV_B`):**
```bash
LEAN_ENV_B=/mnt/data/home/xavkal/lake_packages python3 sim/lean_gate_file.py lean/F6_WithinStratum.lean cinFactor_pos cinFactor_ge_one cinFactor_mono cinFactor_strictMono cinFactor_at_zero_fga stratumRate_at_zero_fga within_stratum_ratio_scale_invariant within_stratum_rate_ratio_eq_exp_diff
```
### `LEAN-F7B-COMP` — `lean/F7b_AntagonisticCompetition.lean` (6 theorems; SHA-256 `dc671fc500f4d42080c749b3e923bb48059b13ae346cb09e50a4c5125bb96f04`)
- **Tier Status:** NEVER COMPILED (no Lean kernel check). Tier [C] label only: STATICALLY PRE-CHECKED, UNCOMPILED LOCALLY (lean absent on container); run sim/lean_gate_file.py on host with LEAN_ENV_B ; any tier change is an owner decision
- **Pinned Imports (3):** `Mathlib.Data.Real.Basic, Mathlib.Tactic.Linarith, Mathlib.Tactic.Ring` (blanket `import Mathlib`: `False`)
- **Theorems (6):** `simplex_conservation`, `boundary_inward_W`, `boundary_inward_N`, `boundary_inward_P`, `dP_antagonistic_decomposition`, `antagonistic_strict_suppression`
- **Host Gate Command (run on host with `LEAN_ENV_A` & `LEAN_ENV_B`):**
```bash
LEAN_ENV_B=/mnt/data/home/xavkal/lake_packages python3 sim/lean_gate_file.py lean/F7b_AntagonisticCompetition.lean simplex_conservation boundary_inward_W boundary_inward_N boundary_inward_P dP_antagonistic_decomposition antagonistic_strict_suppression
```
### `LEAN-U1AB-CLOCK` — `lean/U1ab_Clock.lean` (7 theorems; SHA-256 `e3774599d67f26c61cb4a10314bfeb7f55948b8bddf262d95a3fd8b6feea5653`)
- **Tier Status:** NEVER COMPILED (no Lean kernel check). Tier [C] label only: STATICALLY PRE-CHECKED, UNCOMPILED LOCALLY (lean absent on container); run sim/lean_gate_file.py on host with LEAN_ENV_B ; any tier change is an owner decision
- **Pinned Imports (3):** `Mathlib.Data.Real.Basic, Mathlib.Tactic.Linarith, Mathlib.Tactic.Ring` (blanket `import Mathlib`: `False`)
- **Theorems (7):** `postmitotic_decomposition`, `burdenClock_pos`, `burdenFull_pos`, `postmitotic_rate_pos`, `postmitotic_strictMono_age`, `reduces_to_pure_linear_at_zero_jump`, `division_only_rival_zero_postmitotic`
- **Host Gate Command (run on host with `LEAN_ENV_A` & `LEAN_ENV_B`):**
```bash
LEAN_ENV_B=/mnt/data/home/xavkal/lake_packages python3 sim/lean_gate_file.py lean/U1ab_Clock.lean postmitotic_decomposition burdenClock_pos burdenFull_pos postmitotic_rate_pos postmitotic_strictMono_age reduces_to_pure_linear_at_zero_jump division_only_rival_zero_postmitotic
```

