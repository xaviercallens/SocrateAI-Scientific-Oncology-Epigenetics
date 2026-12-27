/-
  JepaGeneInvariants.lean — formal algebraic invariants for JEPA-Gene
  (Plan A · C2-DNA) and JEPA-DNA (Larey et al., arXiv:2602.17162v4) anti-collapse
  regularization (VICReg variance hinge & covariance penalty, pairwise cosine
  diversity bounds, hybrid JEPA objective non-negativity, scheduled span masking
  monotonicity, Guard F3b zero-weight safety, and T4/WDDM VRAM headroom).

  Written 2026-12-26 by a language model (Antigravity / Gemini).
  Not human-checked. Feedback read: REV-2026-12-14-07.
  Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

  HONEST TOOLCHAIN DISCLOSURE:
    `lean`, `lake`, and `elan` are NOT installed on the CPU authoring VM where
    this module was drafted. This file has been statically audited for syntax
    hygiene and zero incomplete-proof tokens, and awaits external kernel
    compilation via `lake env lean` + `sim/lean_gate_file.py` + `#print axioms`
    on the Lean 4 host (compatible with Mathlib4 v4.34.1 imports).

  ACCOUNTING (strictly separated):
    * 9 scalar definitions (`vicregVarHinge`, `vicregCovTerm`, `hybridJepaLoss`,
      `cosineSimUnit`, `diversityTwoUnit`, `linearSchedule`, `f3bGuardWeight`,
      `f3bBlendedScore`, `vramHeadroom`).
    * 15 public theorems across 5 sections:
      - Section 1 — VICReg Variance Hinge & Covariance Invariants (5):
        `vicregVarHinge_nonneg`, `vicregVarHinge_zero_of_ge`,
        `vicregVarHinge_pos_of_lt`, `vicregVarHinge_antitone`,
        `vicregCovTerm_nonneg`.
      - Section 2 — Pairwise Cosine Diversity & Collapse Bounds (3):
        `diversityTwoUnit_ge_neg_one`, `diversityTwoUnit_le_one`,
        `diversityTwoUnit_collapsed_eq_one`.
      - Section 3 — Hybrid JEPA+MLM+VICReg Objective Non-Negativity (2):
        `hybridJepaLoss_nonneg`, `hybridJepaLoss_mono_jepa`.
      - Section 4 — Scheduled Span Masking Monotonicity & Bounds (3):
        `linearSchedule_at_zero`, `linearSchedule_at_one`,
        `linearSchedule_mono`.
      - Section 5 — Guard F3b Zero-Weight Safety & VRAM Headroom (2):
        `f3b_zero_weight_preserves_plain`, `vramHeadroom_ge_floor`.

  NOT PROVED HERE: empirical biological accuracy of any genomic foundation model,
  convergence of stochastic gradient descent, or any clinical/diagnostic claim.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SocrateBio.JepaGene

noncomputable section

-- ============================================================================
-- Section 1: VICReg Variance Hinge and Off-Diagonal Covariance Penalty
-- (Bardes et al. 2022; Larey et al. JEPA-DNA arXiv:2602.17162v4 Eq. 2-3)
-- ============================================================================

/-- Per-dimension VICReg variance hinge `max(0, gamma - std)`. -/
def vicregVarHinge (gamma std : ℝ) : ℝ :=
  max 0 (gamma - std)

/-- Squared off-diagonal covariance penalty term `c^2`. -/
def vicregCovTerm (c : ℝ) : ℝ :=
  c ^ 2

theorem vicregVarHinge_nonneg (gamma std : ℝ) :
    0 ≤ vicregVarHinge gamma std := by
  unfold vicregVarHinge
  exact le_max_left 0 (gamma - std)

theorem vicregVarHinge_zero_of_ge (gamma std : ℝ) (h : gamma ≤ std) :
    vicregVarHinge gamma std = 0 := by
  unfold vicregVarHinge
  exact max_eq_left (by linarith)

theorem vicregVarHinge_pos_of_lt (gamma std : ℝ) (h : std < gamma) :
    0 < vicregVarHinge gamma std := by
  unfold vicregVarHinge
  exact lt_max_of_lt_right (by linarith)

theorem vicregVarHinge_antitone (gamma s₁ s₂ : ℝ) (h : s₁ ≤ s₂) :
    vicregVarHinge gamma s₂ ≤ vicregVarHinge gamma s₁ := by
  unfold vicregVarHinge
  exact max_le_max_left 0 (by linarith)

theorem vicregCovTerm_nonneg (c : ℝ) :
    0 ≤ vicregCovTerm c := by
  unfold vicregCovTerm
  positivity

-- ============================================================================
-- Section 2: Pairwise Cosine Diversity Bounds (Unit-Norm Pair, B = 2 exact)
-- (NVIDIA-BioNeMo/JEPA-DNA jepa_losses.py diversity_loss)
-- ============================================================================

/-- Inner product of two 2D real vectors `(u1, u2)` and `(v1, v2)`. -/
def cosineSimUnit (u₁ u₂ v₁ v₂ : ℝ) : ℝ :=
  u₁ * v₁ + u₂ * v₂

/-- Pairwise cosine diversity score for a batch of two unit-norm embeddings (`B = 2`). -/
def diversityTwoUnit (u₁ u₂ v₁ v₂ : ℝ) : ℝ :=
  cosineSimUnit u₁ u₂ v₁ v₂

theorem diversityTwoUnit_ge_neg_one (u₁ u₂ v₁ v₂ : ℝ)
    (hu : u₁ ^ 2 + u₂ ^ 2 = 1) (hv : v₁ ^ 2 + v₂ ^ 2 = 1) :
    -1 ≤ diversityTwoUnit u₁ u₂ v₁ v₂ := by
  unfold diversityTwoUnit cosineSimUnit
  have hsq : 0 ≤ (u₁ + v₁) ^ 2 + (u₂ + v₂) ^ 2 := by positivity
  nlinarith

theorem diversityTwoUnit_le_one (u₁ u₂ v₁ v₂ : ℝ)
    (hu : u₁ ^ 2 + u₂ ^ 2 = 1) (hv : v₁ ^ 2 + v₂ ^ 2 = 1) :
    diversityTwoUnit u₁ u₂ v₁ v₂ ≤ 1 := by
  unfold diversityTwoUnit cosineSimUnit
  have hsq : 0 ≤ (u₁ - v₁) ^ 2 + (u₂ - v₂) ^ 2 := by positivity
  nlinarith

theorem diversityTwoUnit_collapsed_eq_one (u₁ u₂ : ℝ)
    (hu : u₁ ^ 2 + u₂ ^ 2 = 1) :
    diversityTwoUnit u₁ u₂ u₁ u₂ = 1 := by
  unfold diversityTwoUnit cosineSimUnit
  nlinarith

-- ============================================================================
-- Section 3: Hybrid JEPA + MLM + VICReg Objective Non-Negativity
-- ============================================================================

/-- Weighted hybrid objective `λ1*L_llm + λ2*L_jepa + λ3*L_var + λ4*L_cov`. -/
def hybridJepaLoss (lam1 lam2 lam3 lam4 lLlm lJepa lVar lCov : ℝ) : ℝ :=
  lam1 * lLlm + lam2 * lJepa + lam3 * lVar + lam4 * lCov

theorem hybridJepaLoss_nonneg (lam1 lam2 lam3 lam4 lLlm lJepa lVar lCov : ℝ)
    (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (h3 : 0 ≤ lam3) (h4 : 0 ≤ lam4)
    (hl1 : 0 ≤ lLlm) (hl2 : 0 ≤ lJepa) (hl3 : 0 ≤ lVar) (hl4 : 0 ≤ lCov) :
    0 ≤ hybridJepaLoss lam1 lam2 lam3 lam4 lLlm lJepa lVar lCov := by
  unfold hybridJepaLoss
  positivity

theorem hybridJepaLoss_mono_jepa (lam1 lam2 lam3 lam4 lLlm j₁ j₂ lVar lCov : ℝ)
    (h2 : 0 ≤ lam2) (hj : j₁ ≤ j₂) :
    hybridJepaLoss lam1 lam2 lam3 lam4 lLlm j₁ lVar lCov ≤
      hybridJepaLoss lam1 lam2 lam3 lam4 lLlm j₂ lVar lCov := by
  unfold hybridJepaLoss
  nlinarith

-- ============================================================================
-- Section 4: Scheduled Span Masking Linear Schedule
-- ============================================================================

/-- Linear interpolation schedule `a + p * (b - a)` for masking span count or ratio. -/
def linearSchedule (a b p : ℝ) : ℝ :=
  a + p * (b - a)

theorem linearSchedule_at_zero (a b : ℝ) :
    linearSchedule a b 0 = a := by
  unfold linearSchedule
  ring

theorem linearSchedule_at_one (a b : ℝ) :
    linearSchedule a b 1 = b := by
  unfold linearSchedule
  ring

theorem linearSchedule_mono (a b p₁ p₂ : ℝ) (hab : a ≤ b) (hp : p₁ ≤ p₂) :
    linearSchedule a b p₁ ≤ linearSchedule a b p₂ := by
  unfold linearSchedule
  nlinarith

-- ============================================================================
-- Section 5: NBI Guard F3b Zero-Weight Safety & Shared GPU VRAM Headroom
-- ============================================================================

/-- Validation-learned Guard F3b weight: returns `0` when JEPA-Gene fails to exceed plain baseline. -/
def f3bGuardWeight (wCandidate valJepa valPlain : ℝ) : ℝ :=
  if valPlain < valJepa then wCandidate else 0

/-- Convex blend of plain GC/CpG/k-mer baseline score and JEPA-Gene score. -/
def f3bBlendedScore (w plainScore jepaScore : ℝ) : ℝ :=
  (1 - w) * plainScore + w * jepaScore

/-- Remaining GPU free VRAM after allocating a job on a shared node. -/
def vramHeadroom (totalVram usedVram : ℝ) : ℝ :=
  totalVram - usedVram

theorem f3b_zero_weight_preserves_plain (wCandidate valJepa valPlain plainScore jepaScore : ℝ)
    (hfail : valJepa ≤ valPlain) :
    f3bBlendedScore (f3bGuardWeight wCandidate valJepa valPlain) plainScore jepaScore = plainScore := by
  unfold f3bGuardWeight f3bBlendedScore
  have hnot : ¬ valPlain < valJepa := not_lt.mpr hfail
  simp [hnot]

theorem vramHeadroom_ge_floor (totalVram usedVram floorVram : ℝ)
    (hbudget : usedVram + floorVram ≤ totalVram) :
    floorVram ≤ vramHeadroom totalVram usedVram := by
  unfold vramHeadroom
  linarith

end
end SocrateBio.JepaGene
