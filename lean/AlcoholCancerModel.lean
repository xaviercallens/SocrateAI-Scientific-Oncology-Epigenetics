/-
  AlcoholCancerModel.lean — formal algebraic and analytic invariants for
  alcohol-to-cancer pharmacokinetics (ADH1B/ALDH2 acetaldehyde clearance),
  cumulative dose-duration relative risk, multiplicative alcohol-tobacco
  synergy, post-cessation exponential risk decay, and omitted-variable
  confounding bias.

  Written 2026-12-21 by a language model (Antigravity / Gemini).
  Not human-checked. Feedback read: REV-2026-12-14-07.
  Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

  HONEST TOOLCHAIN DISCLOSURE:
    `lean`, `lake`, and `elan` are NOT installed on the CPU authoring VM where
    this module was drafted. This file has been statically audited for syntax
    hygiene and zero incomplete-proof tokens, and awaits external kernel
    compilation via `lake env lean` + `sim/lean_gate_file.py` + `#print axioms`
    on the Lean 4 host (compatible with Mathlib4 v4.34.1 imports).

  ACCOUNTING (strictly separated):
    * 11 scalar definitions (`acetaldehydeSteady`, `cumDose`, `relativeRisk`,
      `excessRisk`, `jointRR`, `additiveRR`, `synergyExcess`,
      `postCessationExcess`, `postCessationRR`, `omittedVarBias`,
      `apparentAlcoholBeta`).
    * 19 public theorems across 5 sections:
      - Section 1 — Ethanol-to-Acetaldehyde Steady State (4):
        `acetaldehyde_nonneg`, `acetaldehyde_pos_of_pos_dose`,
        `acetaldehyde_strict_mono_dose`, `acetaldehyde_strict_anti_aldh2`.
      - Section 2 — Cumulative Dose-Duration Exponential Relative Risk (5):
        `rr_eq_one_at_zero_dose`, `rr_gt_one_of_pos`, `rr_strict_mono_dose`,
        `rr_strict_mono_duration`, `excess_risk_pos_of_pos`.
      - Section 3 — Multiplicative Alcohol x Tobacco Synergy (3):
        `synergy_factorization`, `multiplicative_gt_additive`,
        `synergy_strict_mono_alcohol`.
      - Section 4 — Post-Cessation Exponential Risk Decay & Half-Life (4):
        `cessation_at_zero`, `cessation_strict_decrease`,
        `cessation_gt_one_finite`, `cessation_half_life_exact`.
      - Section 5 — Omitted-Variable Confounding Attribution Bias (3):
        `ovb_pos_of_pos_confounding`, `apparent_gt_true_of_pos_confounding`,
        `ovb_zero_of_uncorrelated`.

  NOT PROVED HERE: empirical truth of any specific epidemiological parameter,
  causality in observational cohorts, finite-sample statistical inference, or
  individual clinical risk prediction.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SocrateBio.AlcoholCancer

noncomputable section

-- ============================================================================
-- Section 1: Ethanol -> Acetaldehyde -> Acetate Steady-State Pharmacokinetics
-- (Mechanistic bridge to Loop 14 ADH1B / ALDH2 / ETOH_DETOX_6)
-- ============================================================================

/-- Steady-state carcinogenic acetaldehyde concentration `A* = (k_adh * d) / k_aldh`
    under linear ethanol oxidation rate `k_adh`, intake dose `d`, and ALDH2
    clearance capacity `k_aldh`. -/
def acetaldehydeSteady (k_adh d k_aldh : ℝ) : ℝ :=
  (k_adh * d) / k_aldh

/-- Steady-state acetaldehyde is non-negative for non-negative rate, dose, and positive clearance. -/
theorem acetaldehyde_nonneg (k_adh d k_aldh : ℝ)
    (hk : 0 ≤ k_adh) (hd : 0 ≤ d) (ha : 0 < k_aldh) :
    0 ≤ acetaldehydeSteady k_adh d k_aldh := by
  unfold acetaldehydeSteady
  positivity

/-- Zero-threshold pharmacokinetic positivity: any strictly positive alcohol dose
    `d > 0` produces strictly positive steady-state acetaldehyde `A* > 0`. -/
theorem acetaldehyde_pos_of_pos_dose (k_adh d k_aldh : ℝ)
    (hk : 0 < k_adh) (hd : 0 < d) (ha : 0 < k_aldh) :
    0 < acetaldehydeSteady k_adh d k_aldh := by
  unfold acetaldehydeSteady
  positivity

/-- Higher ethanol intake strictly increases steady-state acetaldehyde burden. -/
theorem acetaldehyde_strict_mono_dose (k_adh d1 d2 k_aldh : ℝ)
    (hk : 0 < k_adh) (ha : 0 < k_aldh) (hd : d1 < d2) :
    acetaldehydeSteady k_adh d1 k_aldh < acetaldehydeSteady k_adh d2 k_aldh := by
  unfold acetaldehydeSteady
  have hnum : k_adh * d1 < k_adh * d2 := mul_lt_mul_of_pos_left hd hk
  exact div_lt_div_of_pos_right hnum ha

/-- Lower ALDH2 clearance capacity (genetic deficiency or alcohol-induced
    downregulation as observed in Loop 14 H5) strictly amplifies steady-state
    acetaldehyde at any positive ethanol dose. -/
theorem acetaldehyde_strict_anti_aldh2 (k_adh d k1 k2 : ℝ)
    (hk : 0 < k_adh) (hd : 0 < d) (h1 : 0 < k1) (hlt : k1 < k2) :
    acetaldehydeSteady k_adh d k2 < acetaldehydeSteady k_adh d k1 := by
  unfold acetaldehydeSteady
  have hnum : 0 < k_adh * d := mul_pos hk hd
  exact div_lt_div_of_pos_left hnum h1 hlt

-- ============================================================================
-- Section 2: Cumulative Dose-Duration Exponential Relative Risk
-- (Log-linear dose-response formalizing Bagnardi 2015 / IARC site curves)
-- ============================================================================

/-- Cumulative ethanol exposure `D_cum = d * T` (daily dose times years). -/
def cumDose (d T : ℝ) : ℝ := d * T

/-- Log-linear relative risk `RR(beta, d, T) = exp(beta * d * T)`. -/
def relativeRisk (beta d T : ℝ) : ℝ := Real.exp (beta * cumDose d T)

/-- Excess relative risk `ERR(beta, d, T) = RR(beta, d, T) - 1`. -/
def excessRisk (beta d T : ℝ) : ℝ := relativeRisk beta d T - 1

/-- At zero alcohol dose (`d = 0`), relative risk equals baseline `1`. -/
theorem rr_eq_one_at_zero_dose (beta T : ℝ) :
    relativeRisk beta 0 T = 1 := by
  unfold relativeRisk cumDose
  simp

/-- No safe nonzero threshold: for any positive carcinogenic slope `beta > 0`,
    positive dose `d > 0`, and positive duration `T > 0`, relative risk is
    strictly greater than `1`. -/
theorem rr_gt_one_of_pos (beta d T : ℝ)
    (hb : 0 < beta) (hd : 0 < d) (hT : 0 < T) :
    1 < relativeRisk beta d T := by
  unfold relativeRisk cumDose
  rw [Real.one_lt_exp_iff]
  positivity

/-- Relative risk is strictly increasing in daily dose `d` for any positive
    slope `beta > 0` and duration `T > 0`. -/
theorem rr_strict_mono_dose (beta d1 d2 T : ℝ)
    (hb : 0 < beta) (hT : 0 < T) (hd : d1 < d2) :
    relativeRisk beta d1 T < relativeRisk beta d2 T := by
  unfold relativeRisk cumDose
  apply Real.exp_lt_exp.mpr
  have h1 : d1 * T < d2 * T := mul_lt_mul_of_pos_right hd hT
  exact mul_lt_mul_of_pos_left h1 hb

/-- Relative risk is strictly increasing in exposure duration `T` for any
    positive slope `beta > 0` and daily dose `d > 0`. -/
theorem rr_strict_mono_duration (beta d T1 T2 : ℝ)
    (hb : 0 < beta) (hd : 0 < d) (hT : T1 < T2) :
    relativeRisk beta d T1 < relativeRisk beta d T2 := by
  unfold relativeRisk cumDose
  apply Real.exp_lt_exp.mpr
  have h1 : d * T1 < d * T2 := mul_lt_mul_of_pos_left hT hd
  exact mul_lt_mul_of_pos_left h1 hb

/-- Excess relative risk is strictly positive whenever `beta > 0`, `d > 0`, and `T > 0`. -/
theorem excess_risk_pos_of_pos (beta d T : ℝ)
    (hb : 0 < beta) (hd : 0 < d) (hT : 0 < T) :
    0 < excessRisk beta d T := by
  unfold excessRisk
  have h := rr_gt_one_of_pos beta d T hb hd hT
  linarith

-- ============================================================================
-- Section 3: Multiplicative Alcohol x Tobacco Synergy (Super-Additivity)
-- ============================================================================

/-- Joint multiplicative relative risk `RR_joint = RR_A * RR_S`. -/
def jointRR (rrA rrS : ℝ) : ℝ := rrA * rrS

/-- Additive reference relative risk `RR_add = RR_A + RR_S - 1`. -/
def additiveRR (rrA rrS : ℝ) : ℝ := rrA + rrS - 1

/-- Relative Excess Risk due to Interaction (`RERI = RR_joint - RR_add`). -/
def synergyExcess (rrA rrS : ℝ) : ℝ := jointRR rrA rrS - additiveRR rrA rrS

/-- Exact algebraic factorization: `RERI = (RR_A - 1) * (RR_S - 1)`. -/
theorem synergy_factorization (rrA rrS : ℝ) :
    synergyExcess rrA rrS = (rrA - 1) * (rrS - 1) := by
  unfold synergyExcess jointRR additiveRR
  ring

/-- Super-additivity theorem: whenever alcohol (`rrA > 1`) and tobacco (`rrS > 1`)
    both elevate risk, their multiplicative joint risk strictly exceeds the
    additive sum `rrA + rrS - 1`. -/
theorem multiplicative_gt_additive (rrA rrS : ℝ)
    (hA : 1 < rrA) (hS : 1 < rrS) :
    additiveRR rrA rrS < jointRR rrA rrS := by
  have hdiff : 0 < (rrA - 1) * (rrS - 1) := mul_pos (by linarith) (by linarith)
  have hfac := synergy_factorization rrA rrS
  unfold synergyExcess at hfac
  linarith

/-- Among smokers (`rrS > 1`), the super-additive synergy excess increases
    strictly with alcohol relative risk `rrA`. -/
theorem synergy_strict_mono_alcohol (rrA1 rrA2 rrS : ℝ)
    (hS : 1 < rrS) (hlt : rrA1 < rrA2) :
    synergyExcess rrA1 rrS < synergyExcess rrA2 rrS := by
  rw [synergy_factorization, synergy_factorization]
  exact mul_lt_mul_of_pos_right (by linarith) (by linarith)

-- ============================================================================
-- Section 4: Post-Cessation Exponential Risk Decay & Exact Half-Life
-- (Formalizing IARC Handbook 20A / Gapstur NEJM 2023 & GSE57853 T1 -> T2)
-- ============================================================================

/-- Residual excess relative risk at `t_quit` years after alcohol cessation,
    given excess risk `E0` at cessation and decay rate `kappa > 0`. -/
def postCessationExcess (E0 kappa t_quit : ℝ) : ℝ :=
  E0 * Real.exp (-kappa * t_quit)

/-- Post-cessation relative risk `1 + E0 * exp(-kappa * t_quit)`. -/
def postCessationRR (E0 kappa t_quit : ℝ) : ℝ :=
  1 + postCessationExcess E0 kappa t_quit

/-- At the moment of cessation (`t_quit = 0`), excess risk equals `E0`. -/
theorem cessation_at_zero (E0 kappa : ℝ) :
    postCessationExcess E0 kappa 0 = E0 := by
  unfold postCessationExcess
  simp

/-- Strict post-cessation benefit: for any positive initial excess risk `E0 > 0`
    and decay rate `kappa > 0`, longer abstinence `t2 > t1` strictly lowers
    relative risk. -/
theorem cessation_strict_decrease (E0 kappa t1 t2 : ℝ)
    (hE : 0 < E0) (hk : 0 < kappa) (ht : t1 < t2) :
    postCessationRR E0 kappa t2 < postCessationRR E0 kappa t1 := by
  unfold postCessationRR postCessationExcess
  have hexp : Real.exp (-kappa * t2) < Real.exp (-kappa * t1) := by
    apply Real.exp_lt_exp.mpr
    nlinarith
  have hmul : E0 * Real.exp (-kappa * t2) < E0 * Real.exp (-kappa * t1) :=
    mul_lt_mul_of_pos_left hexp hE
  linarith

/-- Finite-horizon persistence: for any finite abstinence duration `t_quit`,
    residual relative risk stays strictly above `1` (explaining multi-year
    recovery latency). -/
theorem cessation_gt_one_finite (E0 kappa t_quit : ℝ) (hE : 0 < E0) :
    1 < postCessationRR E0 kappa t_quit := by
  unfold postCessationRR postCessationExcess
  have hexp : 0 < Real.exp (-kappa * t_quit) := Real.exp_pos _
  have hmul : 0 < E0 * Real.exp (-kappa * t_quit) := mul_pos hE hexp
  linarith

/-- Exact half-life theorem: at `t_quit = Real.log 2 / kappa`, post-cessation
    excess risk drops to exactly half of its initial value `E0 / 2`. -/
theorem cessation_half_life_exact (E0 kappa : ℝ) (hk : 0 < kappa) :
    postCessationExcess E0 kappa (Real.log 2 / kappa) = E0 / 2 := by
  unfold postCessationExcess
  have hne : kappa ≠ 0 := ne_of_gt hk
  have harg : -kappa * (Real.log 2 / kappa) = -Real.log 2 := by
    rw [neg_mul, mul_div_cancel₀ _ hne]
  rw [harg, Real.exp_neg, Real.exp_log (by linarith : (0 : ℝ) < 2)]
  ring

-- ============================================================================
-- Section 5: Omitted-Variable Confounding Attribution Bias (Alcohol vs Tobacco)
-- (Formalizing Loop 14 H4/H10 & Loop 15 M6/M9 multivariable adjustment rule)
-- ============================================================================

/-- Classical linear omitted-variable bias `beta_s * (cov_as / var_a)` when
    smoking (`beta_s`) is omitted from an alcohol regression. -/
def omittedVarBias (beta_s cov_as var_a : ℝ) : ℝ :=
  beta_s * (cov_as / var_a)

/-- Naive unadjusted alcohol slope `beta_a + omittedVarBias`. -/
def apparentAlcoholBeta (beta_a beta_s cov_as var_a : ℝ) : ℝ :=
  beta_a + omittedVarBias beta_s cov_as var_a

/-- When smoking has a positive carcinogenic slope (`beta_s > 0`) and correlates
    positively with alcohol (`cov_as > 0`), omitted-variable bias is strictly
    positive. -/
theorem ovb_pos_of_pos_confounding (beta_s cov_as var_a : ℝ)
    (hbs : 0 < beta_s) (hcov : 0 < cov_as) (hvar : 0 < var_a) :
    0 < omittedVarBias beta_s cov_as var_a := by
  unfold omittedVarBias
  positivity

/-- An unadjusted alcohol regression strictly overstates the true alcohol slope
    whenever alcohol and smoking are positively correlated and smoking is harmful. -/
theorem apparent_gt_true_of_pos_confounding (beta_a beta_s cov_as var_a : ℝ)
    (hbs : 0 < beta_s) (hcov : 0 < cov_as) (hvar : 0 < var_a) :
    beta_a < apparentAlcoholBeta beta_a beta_s cov_as var_a := by
  unfold apparentAlcoholBeta
  have h := ovb_pos_of_pos_confounding beta_s cov_as var_a hbs hcov hvar
  linarith

/-- Omitted-variable bias vanishes identically when alcohol and smoking are
    uncorrelated (`cov_as = 0`). -/
theorem ovb_zero_of_uncorrelated (beta_s var_a : ℝ) :
    omittedVarBias beta_s 0 var_a = 0 := by
  unfold omittedVarBias
  simp

end

end SocrateBio.AlcoholCancer
