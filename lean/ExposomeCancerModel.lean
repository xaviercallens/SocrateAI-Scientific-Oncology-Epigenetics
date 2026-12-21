/-
  ExposomeCancerModel.lean — formal algebraic and analytic invariants for
  multi-factor cancer risk attribution: Levin's Population Attributable
  Fraction (PAF) and joint sub-additivity, behavioral mediation / psychosocial
  and socioeconomic confounding decomposition, multiplicative Cox proportional
  hazards, reverse-causation landmark bias, and dual-pathway chemical exposure
  identifiability (tobacco vs environmental cadmium).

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
    * 12 scalar definitions (`levinPAF`, `jointPAF`, `totalEffect`,
      `mediatedShare`, `coxHazardRatio`, `twoFactorHR`, `logHazardSum`,
      `mixedHR`, `reverseBiasGap`, `cadmiumTotal`, `cadmiumNonTobacco`,
      `remainingRiskFactor`).
    * 20 public theorems across 5 sections:
      - Section 1 — Levin PAF & Joint Sub-Additivity (8):
        `paf_nonneg`, `paf_lt_one`, `paf_zero_of_rr_one`,
        `paf_strict_mono_prev`, `paf_strict_mono_rr`, `joint_paf_comm`,
        `joint_paf_lt_sum`, `joint_paf_lt_one`.
      - Section 2 — Behavioral Mediation & Psychosocial/SES Confounding (4):
        `total_eq_direct_plus_indirect`, `apparent_effect_of_zero_direct`,
        `attenuation_after_adjustment`, `mediated_share_in_unit_interval`.
      - Section 3 — Multiplicative Multi-Exposome Cox Proportional Hazards (4):
        `cox_hr_pos`, `cox_hr_gt_one_of_pos_lp`, `cox_hr_strict_mono`,
        `two_factor_hr_factorizes`.
      - Section 4 — Reverse-Causation Landmark Attenuation (2):
        `mixed_hr_eq_true_when_no_occult`, `mixed_hr_gt_true_of_occult`.
      - Section 5 — Dual-Pathway Chemical Exposure Identifiability (2):
        `cadmium_total_ge_env`, `cadmium_strict_gt_env_in_smoker`.

  NOT PROVED HERE: empirical truth of any epidemiological parameter, causal
  direction in observational surveys, finite-sample inference, or individual
  clinical risk prediction.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SocrateBio.ExposomeCancer

noncomputable section

-- ============================================================================
-- Section 1: Levin's Population Attributable Fraction (PAF) & Sub-Additivity
-- (Formalizing Islami CA Cancer J Clin 2024 PMID:38990124 modifiable PAFs)
-- ============================================================================

/-- Levin's Population Attributable Fraction `PAF(p, rr) = p*(rr - 1) / (1 + p*(rr - 1))`. -/
def levinPAF (p rr : ℝ) : ℝ :=
  (p * (rr - 1)) / (1 + p * (rr - 1))

/-- Complement `1 - f` representing residual unattributed fraction. -/
def remainingRiskFactor (f : ℝ) : ℝ := 1 - f

/-- Joint PAF for two independent exposures `1 - (1 - f1) * (1 - f2)`. -/
def jointPAF (f1 f2 : ℝ) : ℝ :=
  1 - remainingRiskFactor f1 * remainingRiskFactor f2

/-- Levin PAF is non-negative whenever prevalence `p ≥ 0` and relative risk `rr ≥ 1`. -/
theorem paf_nonneg (p rr : ℝ) (hp : 0 ≤ p) (hrr : 1 ≤ rr) :
    0 ≤ levinPAF p rr := by
  unfold levinPAF
  have hnum : 0 ≤ p * (rr - 1) := mul_nonneg hp (by linarith)
  have hden : 0 < 1 + p * (rr - 1) := by linarith
  exact div_nonneg hnum (le_of_lt hden)

/-- Levin PAF is strictly bounded below `1` whenever `p ≥ 0` and `rr ≥ 1`. -/
theorem paf_lt_one (p rr : ℝ) (hp : 0 ≤ p) (hrr : 1 ≤ rr) :
    levinPAF p rr < 1 := by
  unfold levinPAF
  have hnum : 0 ≤ p * (rr - 1) := mul_nonneg hp (by linarith)
  have hden : 0 < 1 + p * (rr - 1) := by linarith
  rw [div_lt_one hden]
  linarith

/-- At null relative risk (`rr = 1`), Levin PAF equals zero. -/
theorem paf_zero_of_rr_one (p : ℝ) : levinPAF p 1 = 0 := by
  unfold levinPAF
  simp

/-- Levin PAF is strictly increasing in exposure prevalence `p` when `rr > 1`. -/
theorem paf_strict_mono_prev (p1 p2 rr : ℝ)
    (hp1 : 0 ≤ p1) (hrr : 1 < rr) (hlt : p1 < p2) :
    levinPAF p1 rr < levinPAF p2 rr := by
  unfold levinPAF
  have ha : 0 ≤ p1 * (rr - 1) := mul_nonneg hp1 (by linarith)
  have hab : p1 * (rr - 1) < p2 * (rr - 1) := mul_lt_mul_of_pos_right hlt (by linarith)
  have hd1 : 0 < 1 + p1 * (rr - 1) := by linarith
  have hd2 : 0 < 1 + p2 * (rr - 1) := by linarith
  rw [div_lt_div_iff₀ hd1 hd2]
  nlinarith

/-- Levin PAF is strictly increasing in relative risk `rr` when prevalence `p > 0`. -/
theorem paf_strict_mono_rr (p rr1 rr2 : ℝ)
    (hp : 0 < p) (h1 : 1 ≤ rr1) (hlt : rr1 < rr2) :
    levinPAF p rr1 < levinPAF p rr2 := by
  unfold levinPAF
  have ha : 0 ≤ p * (rr1 - 1) := mul_nonneg (le_of_lt hp) (by linarith)
  have hab : p * (rr1 - 1) < p * (rr2 - 1) := mul_lt_mul_of_pos_left (by linarith) hp
  have hd1 : 0 < 1 + p * (rr1 - 1) := by linarith
  have hd2 : 0 < 1 + p * (rr2 - 1) := by linarith
  rw [div_lt_div_iff₀ hd1 hd2]
  nlinarith

/-- Joint PAF is symmetric in the two risk factors. -/
theorem joint_paf_comm (f1 f2 : ℝ) : jointPAF f1 f2 = jointPAF f2 f1 := by
  unfold jointPAF remainingRiskFactor
  ring

/-- Sub-additivity of independent PAFs: for two strictly positive PAFs `f1, f2 > 0`,
    their combined PAF is strictly smaller than their naive arithmetic sum `f1 + f2`. -/
theorem joint_paf_lt_sum (f1 f2 : ℝ) (h1 : 0 < f1) (h2 : 0 < f2) :
    jointPAF f1 f2 < f1 + f2 := by
  unfold jointPAF remainingRiskFactor
  have hprod : 0 < f1 * f2 := mul_pos h1 h2
  nlinarith

/-- Joint PAF of two risk factors strictly below `1` stays strictly below `1`. -/
theorem joint_paf_lt_one (f1 f2 : ℝ) (h1 : f1 < 1) (h2 : f2 < 1) :
    jointPAF f1 f2 < 1 := by
  unfold jointPAF remainingRiskFactor
  have hprod : 0 < (1 - f1) * (1 - f2) := mul_pos (by linarith) (by linarith)
  linarith

-- ============================================================================
-- Section 2: Behavioral Mediation & Psychosocial / Low-Income Confounding
-- (Formalizing van Tuijl Cancer 2023 / Psychol Med 2024 & NHANES SES mediation)
-- ============================================================================

/-- Total effect `beta_direct + alpha * gamma` combining direct biological effect
    `beta_direct` and indirect behavioral pathway `alpha * gamma` (e.g. via smoking). -/
def totalEffect (beta_direct alpha gamma : ℝ) : ℝ :=
  beta_direct + alpha * gamma

/-- Proportion of total effect mediated by the behavioral pathway `alpha * gamma`. -/
def mediatedShare (beta_direct alpha gamma : ℝ) : ℝ :=
  (alpha * gamma) / totalEffect beta_direct alpha gamma

/-- Exact Baron-Kenny decomposition identity. -/
theorem total_eq_direct_plus_indirect (beta_direct alpha gamma : ℝ) :
    totalEffect beta_direct alpha gamma = beta_direct + alpha * gamma := by
  rfl

/-- Apparent cancer hazard with zero direct biological effect: if an intuitive
    psychosocial exposure has `beta_direct = 0` yet increases smoking (`alpha > 0`)
    and smoking increases cancer hazard (`gamma > 0`), naive unadjusted analysis
    observes a strictly positive apparent effect. -/
theorem apparent_effect_of_zero_direct (alpha gamma : ℝ)
    (ha : 0 < alpha) (hg : 0 < gamma) :
    0 < totalEffect 0 alpha gamma := by
  unfold totalEffect
  have h := mul_pos ha hg
  linarith

/-- Adjustment attenuation theorem: controlling a positively associated harmful
    behavioral mediator (`alpha > 0`, `gamma > 0`) strictly shrinks the estimated
    effect from `totalEffect` down to `beta_direct`. -/
theorem attenuation_after_adjustment (beta_direct alpha gamma : ℝ)
    (ha : 0 < alpha) (hg : 0 < gamma) :
    beta_direct < totalEffect beta_direct alpha gamma := by
  unfold totalEffect
  have h := mul_pos ha hg
  linarith

/-- When direct effect is non-negative (`beta_direct ≥ 0`) and indirect behavioral
    mediation is strictly positive (`alpha > 0`, `gamma > 0`), the mediated share
    lies strictly above `0` and at most `1`. -/
theorem mediated_share_in_unit_interval (beta_direct alpha gamma : ℝ)
    (hd : 0 ≤ beta_direct) (ha : 0 < alpha) (hg : 0 < gamma) :
    0 < mediatedShare beta_direct alpha gamma ∧
    mediatedShare beta_direct alpha gamma ≤ 1 := by
  unfold mediatedShare totalEffect
  have hind : 0 < alpha * gamma := mul_pos ha hg
  have htot : 0 < beta_direct + alpha * gamma := by linarith
  constructor
  · exact div_pos hind htot
  · rw [div_le_one htot]
    linarith

-- ============================================================================
-- Section 3: Multiplicative Multi-Exposome Cox Proportional Hazards
-- ============================================================================

/-- Cox proportional hazard ratio `exp(lp)` for linear predictor `lp`. -/
def coxHazardRatio (lp : ℝ) : ℝ := Real.exp lp

/-- Sum of two additive log-hazard terms `b1 * x1 + b2 * x2`. -/
def logHazardSum (b1 x1 b2 x2 : ℝ) : ℝ := b1 * x1 + b2 * x2

/-- Joint two-exposure Cox hazard ratio `exp(b1 * x1 + b2 * x2)`. -/
def twoFactorHR (b1 x1 b2 x2 : ℝ) : ℝ := coxHazardRatio (logHazardSum b1 x1 b2 x2)

/-- Any Cox hazard ratio is strictly positive. -/
theorem cox_hr_pos (lp : ℝ) : 0 < coxHazardRatio lp := by
  unfold coxHazardRatio
  exact Real.exp_pos lp

/-- A strictly positive exposome linear predictor yields `HR > 1`. -/
theorem cox_hr_gt_one_of_pos_lp (lp : ℝ) (h : 0 < lp) : 1 < coxHazardRatio lp := by
  unfold coxHazardRatio
  exact Real.one_lt_exp_iff.mpr h

/-- Cox hazard ratio is strictly monotone in the exposome linear predictor. -/
theorem cox_hr_strict_mono (lp1 lp2 : ℝ) (h : lp1 < lp2) :
    coxHazardRatio lp1 < coxHazardRatio lp2 := by
  unfold coxHazardRatio
  exact Real.exp_lt_exp.mpr h

/-- Exact multiplicative factorization of two additive log-hazard exposures. -/
theorem two_factor_hr_factorizes (b1 x1 b2 x2 : ℝ) :
    twoFactorHR b1 x1 b2 x2 = coxHazardRatio (b1 * x1) * coxHazardRatio (b2 * x2) := by
  unfold twoFactorHR coxHazardRatio logHazardSum
  exact Real.exp_add (b1 * x1) (b2 * x2)

-- ============================================================================
-- Section 4: Reverse-Causation Landmark Attenuation (Occult Pre-Existing Cancer)
-- ============================================================================

/-- Observed short-term hazard ratio as mixture `(1 - pi) * h_true + pi * h_occult`
    when fraction `pi` of exposed individuals carry undiagnosed occult cancer. -/
def mixedHR (pi h_true h_occult : ℝ) : ℝ :=
  (1 - pi) * h_true + pi * h_occult

/-- Reverse-causation inflation `mixedHR - h_true`. -/
def reverseBiasGap (pi h_true h_occult : ℝ) : ℝ :=
  mixedHR pi h_true h_occult - h_true

/-- When occult cancer prevalence is eliminated (`pi = 0`), observed HR equals `h_true`. -/
theorem mixed_hr_eq_true_when_no_occult (h_true h_occult : ℝ) :
    mixedHR 0 h_true h_occult = h_true := by
  unfold mixedHR
  ring

/-- When occult cancer fraction `pi > 0` elevates mortality (`h_occult > h_true`),
    un-landmarked short-term follow-up strictly inflates the observed hazard ratio. -/
theorem mixed_hr_gt_true_of_occult (pi h_true h_occult : ℝ)
    (hpi : 0 < pi) (hh : h_true < h_occult) :
    h_true < mixedHR pi h_true h_occult := by
  unfold mixedHR
  nlinarith

-- ============================================================================
-- Section 5: Dual-Pathway Chemical Exposure Identifiability (Cadmium)
-- ============================================================================

/-- Total internal cadmium burden `c_env + c_tob * s` combining non-tobacco
    environmental/dietary intake `c_env` and tobacco-smoke contribution `c_tob * s`. -/
def cadmiumTotal (c_env c_tob s : ℝ) : ℝ := c_env + c_tob * s

/-- Non-tobacco environmental cadmium burden `c_env`. -/
def cadmiumNonTobacco (c_env : ℝ) : ℝ := c_env

/-- Total internal cadmium is at least the non-tobacco environmental burden. -/
theorem cadmium_total_ge_env (c_env c_tob s : ℝ) (hc : 0 ≤ c_tob) (hs : 0 ≤ s) :
    cadmiumNonTobacco c_env ≤ cadmiumTotal c_env c_tob s := by
  unfold cadmiumNonTobacco cadmiumTotal
  have h := mul_nonneg hc hs
  linarith

/-- In active smokers (`s > 0`, `c_tob > 0`), total blood cadmium strictly exceeds
    non-tobacco environmental cadmium, requiring smoking/cotinine adjustment to
    isolate environmental chemical toxicity. -/
theorem cadmium_strict_gt_env_in_smoker (c_env c_tob s : ℝ)
    (hc : 0 < c_tob) (hs : 0 < s) :
    cadmiumNonTobacco c_env < cadmiumTotal c_env c_tob s := by
  unfold cadmiumNonTobacco cadmiumTotal
  have h := mul_pos hc hs
  linarith

end

end SocrateBio.ExposomeCancer
