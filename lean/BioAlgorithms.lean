/-
  BioAlgorithms.lean — algebraic and domain invariants for core computational
  biology, genetics, oncology, and epigenetics algorithms in the BioLM B3 bank.

  Written 2026-12-20 by a language model (Antigravity / Gemini).
  Not human-checked. Feedback read: REV-2026-12-14-07.
  Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

  HONEST TOOLCHAIN DISCLOSURE:
    `lean`, `lake`, and `elan` are NOT installed on the CPU authoring VM where
    this module was drafted. This file has been statically audited for syntax
    hygiene and zero forbidden proof-skip tokens, and awaits external kernel
    compilation via `lake env lean` + `sim/lean_gate_file.py` + `#print axioms`
    on the Lean 4 host (compatible with Mathlib4 v4.34.1 imports).

  ACCOUNTING (strictly separated):
    * 17 scalar definitions (`jc69Arg`, `hweAA`, `hweAB`, `hweBB`, `pBar`,
      `wrightFst`, `ldRSq`, `kmStep`, `ccfRaw`, `blissExpected`, `methBeta`,
      `cpgObsExp`, `doddF1`, `doddF2`, `f1Score`, `phipsonSmythP`, `cochranI2`).
    * 33 public theorems across 5 sections:
      - Biology / Phylogenetics (3): `jc69_arg_pos`, `jc69_arg_le_one`,
        `jc69_arg_antitone`.
      - Genetics / PopGen (10): `hwe_genotype_sum`, `hwe_het_le_half`,
        `wahlund_het_deficit_nonneg`, `wright_fst_nonneg`, `wright_fst_le_one`,
        `wright_fst_symm`, `wright_fst_eq_zero_iff`, `ld_r2_nonneg`,
        `ld_r2_le_one`, `ld_zero_of_independent`.
      - Oncology / Survival, Clonal CCF & Bliss Synergy (9): `km_step_nonneg`,
        `km_step_le_prev`, `ccf_nonneg`, `ccf_clonal_vaf_eq_one`,
        `ccf_mono_vaf`, `bliss_in_unit_interval`, `bliss_comm`, `bliss_assoc`,
        `bliss_ge_left`.
      - Epigenetics / Methylation, CpG & Dodd Chromatin Simplex (8):
        `beta_nonneg`, `beta_lt_one`, `beta_mono_meth`, `cpg_oe_nonneg`,
        `cpg_oe_zero_of_no_cg`, `dodd_inward_u`, `dodd_inward_m`,
        `dodd_inward_a`.
      - Cross-Domain Statistical Invariants (3): `f1_le_arith_mean`,
        `phipson_smyth_pos_floor`, `cochran_i2_in_unit_interval`.

  NOT PROVED HERE: biological truth of any model, empirical fit to patient
  cohorts, numerical floating-point rounding, or ODE trajectory existence.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SocrateBio.Algorithms

-- ============================================================================
-- Section 1: Biology — Jukes-Cantor (JC69) Substitution Domain Invariants
-- ============================================================================

/-- Argument `1 - (4/3) p` inside the Jukes-Cantor (JC69) logarithm. -/
noncomputable def jc69Arg (p : ℝ) : ℝ := 1 - (4 / 3) * p

/-- For nonsaturated mismatch proportion `p < 3/4`, the JC69 log argument is strictly positive. -/
theorem jc69_arg_pos (p : ℝ) (hp : p < 3 / 4) : 0 < jc69Arg p := by
  unfold jc69Arg
  linarith

/-- For any non-negative mismatch proportion `p ≥ 0`, the JC69 log argument is at most `1`. -/
theorem jc69_arg_le_one (p : ℝ) (hp : 0 ≤ p) : jc69Arg p ≤ 1 := by
  unfold jc69Arg
  linarith

/-- The JC69 log argument decreases monotonically as pairwise divergence `p` increases. -/
theorem jc69_arg_antitone (p1 p2 : ℝ) (h : p1 ≤ p2) : jc69Arg p2 ≤ jc69Arg p1 := by
  unfold jc69Arg
  linarith

-- ============================================================================
-- Section 2: Genetics — Hardy-Weinberg, Wahlund Effect, Wright F_ST & LD r^2
-- ============================================================================

/-- Hardy-Weinberg expected frequency of homozygote `AA`. -/
def hweAA (p : ℝ) : ℝ := p * p

/-- Hardy-Weinberg expected frequency of heterozygote `AB`. -/
def hweAB (p : ℝ) : ℝ := 2 * p * (1 - p)

/-- Hardy-Weinberg expected frequency of homozygote `BB`. -/
def hweBB (p : ℝ) : ℝ := (1 - p) * (1 - p)

/-- Hardy-Weinberg genotype frequencies sum identically to `1` for every real allele frequency `p`. -/
theorem hwe_genotype_sum (p : ℝ) : hweAA p + hweAB p + hweBB p = 1 := by
  unfold hweAA hweAB hweBB
  ring

/-- Expected Hardy-Weinberg heterozygosity `2 p (1 - p)` never exceeds `1/2`. -/
theorem hwe_het_le_half (p : ℝ) : hweAB p ≤ 1 / 2 := by
  unfold hweAB
  have hid : 1 / 2 - 2 * p * (1 - p) = (2 * p - 1) ^ 2 / 2 := by ring
  have hsq : 0 ≤ (2 * p - 1) ^ 2 / 2 := by positivity
  linarith

/-- Wahlund heterozygote deficit: pooled heterozygosity of two equal-weight subpopulations
    exceeds or equals their mean within-population heterozygosity, with excess `(p1 - p2)^2 / 2`. -/
theorem wahlund_het_deficit_nonneg (p1 p2 : ℝ) :
    (hweAB p1 + hweAB p2) / 2 ≤ hweAB ((p1 + p2) / 2) := by
  unfold hweAB
  have hid :
      2 * ((p1 + p2) / 2) * (1 - (p1 + p2) / 2) - (2 * p1 * (1 - p1) + 2 * p2 * (1 - p2)) / 2 =
        (p1 - p2) ^ 2 / 2 := by ring
  have hsq : 0 ≤ (p1 - p2) ^ 2 / 2 := by positivity
  linarith

/-- Pooled biallelic allele frequency across two equal-weight subpopulations. -/
noncomputable def pBar (p1 p2 : ℝ) : ℝ := (p1 + p2) / 2

/-- Wright's two-subpopulation biallelic fixation index `F_ST`. -/
noncomputable def wrightFst (p1 p2 : ℝ) : ℝ :=
  (p1 - p2) ^ 2 / (4 * pBar p1 p2 * (1 - pBar p1 p2))

/-- Wright's `F_ST` is non-negative whenever the pooled locus is polymorphic (`0 < pBar < 1`). -/
theorem wright_fst_nonneg (p1 p2 : ℝ) (h0 : 0 < pBar p1 p2) (h1 : pBar p1 p2 < 1) :
    0 ≤ wrightFst p1 p2 := by
  unfold wrightFst
  have h1' : 0 < 1 - pBar p1 p2 := by linarith
  have hden : 0 < 4 * pBar p1 p2 * (1 - pBar p1 p2) := by positivity
  exact div_nonneg (sq_nonneg (p1 - p2)) (le_of_lt hden)

/-- Wright's `F_ST` is bounded above by `1` for allele frequencies `p1, p2 ∈ [0, 1]` with `0 < pBar < 1`. -/
theorem wright_fst_le_one (p1 p2 : ℝ) (hp1a : 0 ≤ p1) (hp1b : p1 ≤ 1)
    (hp2a : 0 ≤ p2) (hp2b : p2 ≤ 1) (h0 : 0 < pBar p1 p2) (h1 : pBar p1 p2 < 1) :
    wrightFst p1 p2 ≤ 1 := by
  unfold wrightFst
  have h1' : 0 < 1 - pBar p1 p2 := by linarith
  have hden : 0 < 4 * pBar p1 p2 * (1 - pBar p1 p2) := by positivity
  rw [div_le_one hden]
  unfold pBar
  have hgap :
      4 * ((p1 + p2) / 2) * (1 - (p1 + p2) / 2) - (p1 - p2) ^ 2 =
        2 * (p1 * (1 - p1)) + 2 * (p2 * (1 - p2)) := by ring
  have t1 : 0 ≤ p1 * (1 - p1) := mul_nonneg hp1a (by linarith)
  have t2 : 0 ≤ p2 * (1 - p2) := mul_nonneg hp2a (by linarith)
  linarith

/-- Wright's `F_ST` is symmetric in the two subpopulation allele frequencies. -/
theorem wright_fst_symm (p1 p2 : ℝ) : wrightFst p1 p2 = wrightFst p2 p1 := by
  unfold wrightFst pBar
  congr 1 <;> ring

/-- On a polymorphic pooled locus, Wright's `F_ST` vanishes if and only if `p1 = p2`. -/
theorem wright_fst_eq_zero_iff (p1 p2 : ℝ) (h0 : 0 < pBar p1 p2) (h1 : pBar p1 p2 < 1) :
    wrightFst p1 p2 = 0 ↔ p1 = p2 := by
  unfold wrightFst
  have h1' : 0 < 1 - pBar p1 p2 := by linarith
  have hden_pos : 0 < 4 * pBar p1 p2 * (1 - pBar p1 p2) := by positivity
  have hden : 4 * pBar p1 p2 * (1 - pBar p1 p2) ≠ 0 := ne_of_gt hden_pos
  rw [div_eq_zero_iff]
  constructor
  · intro h
    cases h with
    | inl hsq =>
      have hsub : p1 - p2 = 0 := sq_eq_zero_iff.mp hsq
      linarith
    | inr hdz => exact absurd hdz hden
  · intro heq
    left
    rw [heq]
    ring

/-- Squared correlation `r^2` of two-locus haplotype linkage disequilibrium. -/
noncomputable def ldRSq (p11 p10 p01 p00 : ℝ) : ℝ :=
  (p11 * p00 - p10 * p01) ^ 2 /
    ((p11 + p10) * (p01 + p00) * (p11 + p01) * (p10 + p00))

/-- Linkage disequilibrium `r^2` is non-negative whenever both loci are polymorphic. -/
theorem ld_r2_nonneg (p11 p10 p01 p00 : ℝ)
    (ha : 0 < p11 + p10) (hb : 0 < p01 + p00) (hc : 0 < p11 + p01) (hd : 0 < p10 + p00) :
    0 ≤ ldRSq p11 p10 p01 p00 := by
  unfold ldRSq
  have hden : 0 < (p11 + p10) * (p01 + p00) * (p11 + p01) * (p10 + p00) := by positivity
  exact div_nonneg (sq_nonneg _) (le_of_lt hden)

/-- Linkage disequilibrium `r^2` never exceeds `1` for any non-negative haplotype frequencies. -/
theorem ld_r2_le_one (p11 p10 p01 p00 : ℝ)
    (h11 : 0 ≤ p11) (h10 : 0 ≤ p10) (h01 : 0 ≤ p01) (h00 : 0 ≤ p00)
    (ha : 0 < p11 + p10) (hb : 0 < p01 + p00) (hc : 0 < p11 + p01) (hd : 0 < p10 + p00) :
    ldRSq p11 p10 p01 p00 ≤ 1 := by
  unfold ldRSq
  have hden : 0 < (p11 + p10) * (p01 + p00) * (p11 + p01) * (p10 + p00) := by positivity
  rw [div_le_one hden]
  have hid :
      (p11 + p10) * (p01 + p00) * (p11 + p01) * (p10 + p00) - (p11 * p00 - p10 * p01) ^ 2 =
        4 * p11 * p10 * p01 * p00
          + (p11 * p00 + p10 * p01) * (p11 * p01 + p10 * p00 + p11 * p10 + p01 * p00)
          + (p11 * p01 + p10 * p00) * (p11 * p10 + p01 * p00) := by ring
  have hrhs :
      0 ≤ 4 * p11 * p10 * p01 * p00
          + (p11 * p00 + p10 * p01) * (p11 * p01 + p10 * p00 + p11 * p10 + p01 * p00)
          + (p11 * p01 + p10 * p00) * (p11 * p10 + p01 * p00) := by positivity
  linarith

/-- Under exact linkage equilibrium `p11 * p00 = p10 * p01`, `r^2` equals `0`. -/
theorem ld_zero_of_independent (p11 p10 p01 p00 : ℝ) (hind : p11 * p00 = p10 * p01) :
    ldRSq p11 p10 p01 p00 = 0 := by
  unfold ldRSq
  have hsub : p11 * p00 - p10 * p01 = 0 := by linarith
  rw [hsub]
  ring

-- ============================================================================
-- Section 3: Oncology — Kaplan-Meier, Clonal CCF, and Bliss Drug Synergy
-- ============================================================================

/-- Single Kaplan-Meier multiplicative survival update `S * (1 - d / n)`. -/
noncomputable def kmStep (s d n : ℝ) : ℝ := s * (1 - d / n)

/-- A Kaplan-Meier survival step remains non-negative when `0 ≤ d ≤ n` and `n > 0`, `s ≥ 0`. -/
theorem km_step_nonneg (s d n : ℝ) (hs : 0 ≤ s) (hdn : d ≤ n) (hn : 0 < n) :
    0 ≤ kmStep s d n := by
  unfold kmStep
  have hfrac : d / n ≤ 1 := (div_le_one hn).mpr hdn
  exact mul_nonneg hs (by linarith)

/-- A Kaplan-Meier survival step is monotonically non-increasing when `d ≥ 0`, `n > 0`, `s ≥ 0`. -/
theorem km_step_le_prev (s d n : ℝ) (hs : 0 ≤ s) (hd : 0 ≤ d) (hn : 0 < n) :
    kmStep s d n ≤ s := by
  unfold kmStep
  have hfrac : 0 ≤ d / n := div_nonneg hd (le_of_lt hn)
  have hmul : s * (1 - d / n) ≤ s * 1 := mul_le_mul_of_nonneg_left (by linarith) hs
  linarith

/-- Unclamped Cancer Cell Fraction (CCF) under diploid normal contamination (`CN_normal = 2`). -/
noncomputable def ccfRaw (vaf purity cn mult : ℝ) : ℝ :=
  vaf * (purity * cn + 2 * (1 - purity)) / (purity * mult)

/-- Unclamped CCF is non-negative for valid non-negative VAF, purity in `(0, 1]`, and positive CN/multiplicity. -/
theorem ccf_nonneg (vaf purity cn mult : ℝ)
    (hv : 0 ≤ vaf) (hp0 : 0 < purity) (hp1 : purity ≤ 1) (hcn : 0 < cn) (hm : 0 < mult) :
    0 ≤ ccfRaw vaf purity cn mult := by
  unfold ccfRaw
  have hpcn : 0 < purity * cn := mul_pos hp0 hcn
  have hnorm : 0 ≤ 2 * (1 - purity) := by linarith
  have heff : 0 ≤ purity * cn + 2 * (1 - purity) := by linarith
  have hden : 0 < purity * mult := mul_pos hp0 hm
  exact div_nonneg (mul_nonneg hv heff) (le_of_lt hden)

/-- For a clonal heterozygous mutation (`mult = 1`) at its exact expected VAF
    `purity / (purity * cn + 2 * (1 - purity))`, `ccfRaw` equals `1`. -/
theorem ccf_clonal_vaf_eq_one (purity cn : ℝ)
    (hp0 : 0 < purity) (hp1 : purity ≤ 1) (hcn : 0 < cn) :
    ccfRaw (purity / (purity * cn + 2 * (1 - purity))) purity cn 1 = 1 := by
  unfold ccfRaw
  have hpcn : 0 < purity * cn := mul_pos hp0 hcn
  have hnorm : 0 ≤ 2 * (1 - purity) := by linarith
  have heff_pos : 0 < purity * cn + 2 * (1 - purity) := by linarith
  have heff : purity * cn + 2 * (1 - purity) ≠ 0 := ne_of_gt heff_pos
  have hpne : purity ≠ 0 := ne_of_gt hp0
  rw [div_mul_cancel₀ purity heff, mul_one, div_self hpne]

/-- Unclamped CCF is monotonically non-decreasing in observed variant allele frequency `vaf`. -/
theorem ccf_mono_vaf (v1 v2 purity cn mult : ℝ)
    (hv : v1 ≤ v2) (hp0 : 0 < purity) (hp1 : purity ≤ 1) (hcn : 0 < cn) (hm : 0 < mult) :
    ccfRaw v1 purity cn mult ≤ ccfRaw v2 purity cn mult := by
  unfold ccfRaw
  have hpcn : 0 < purity * cn := mul_pos hp0 hcn
  have hnorm : 0 ≤ 2 * (1 - purity) := by linarith
  have heff : 0 ≤ purity * cn + 2 * (1 - purity) := by linarith
  have hden : 0 < purity * mult := mul_pos hp0 hm
  apply div_le_div_of_nonneg_right _ (le_of_lt hden)
  exact mul_le_mul_of_nonneg_right hv heff

/-- Bliss probabilistic independence expected combination effect `ea + eb - ea * eb`. -/
def blissExpected (ea eb : ℝ) : ℝ := ea + eb - ea * eb

/-- If single-agent effects `ea, eb` lie in `[0, 1]`, the Bliss expected combination effect lies in `[0, 1]`. -/
theorem bliss_in_unit_interval (ea eb : ℝ)
    (ha0 : 0 ≤ ea) (ha1 : ea ≤ 1) (hb0 : 0 ≤ eb) (hb1 : eb ≤ 1) :
    0 ≤ blissExpected ea eb ∧ blissExpected ea eb ≤ 1 := by
  unfold blissExpected
  have hlo_id : ea + eb - ea * eb = ea * (1 - eb) + eb := by ring
  have hhi_id : 1 - (ea + eb - ea * eb) = (1 - ea) * (1 - eb) := by ring
  have h1 : 0 ≤ ea * (1 - eb) := mul_nonneg ha0 (by linarith)
  have h2 : 0 ≤ (1 - ea) * (1 - eb) := mul_nonneg (by linarith) (by linarith)
  constructor <;> linarith

/-- Bliss independence is commutative in the two drug effects. -/
theorem bliss_comm (ea eb : ℝ) : blissExpected ea eb = blissExpected eb ea := by
  unfold blissExpected
  ring

/-- Bliss independence is associative across three independent agents. -/
theorem bliss_assoc (ea eb ec : ℝ) :
    blissExpected (blissExpected ea eb) ec = blissExpected ea (blissExpected eb ec) := by
  unfold blissExpected
  ring

/-- For `ea ∈ [0, 1]` and `eb ≥ 0`, the Bliss combination effect dominates single-agent `ea`. -/
theorem bliss_ge_left (ea eb : ℝ) (ha1 : ea ≤ 1) (hb0 : 0 ≤ eb) :
    ea ≤ blissExpected ea eb := by
  unfold blissExpected
  have hid : (ea + eb - ea * eb) - ea = (1 - ea) * eb := by ring
  have hprod : 0 ≤ (1 - ea) * eb := mul_nonneg (by linarith) hb0
  linarith

-- ============================================================================
-- Section 4: Epigenetics — Methylation Beta, CpG O/E & Dodd Chromatin Simplex
-- ============================================================================

/-- Illumina array DNA methylation Beta-value `m / (m + u + offset)`. -/
noncomputable def methBeta (m u offset : ℝ) : ℝ := m / (m + u + offset)

/-- Methylation Beta-value is non-negative for non-negative intensities and positive offset. -/
theorem beta_nonneg (m u offset : ℝ) (hm : 0 ≤ m) (hu : 0 ≤ u) (ho : 0 < offset) :
    0 ≤ methBeta m u offset := by
  unfold methBeta
  exact div_nonneg hm (by linarith)

/-- Methylation Beta-value is strictly less than `1` for any positive stabilization offset. -/
theorem beta_lt_one (m u offset : ℝ) (hm : 0 ≤ m) (hu : 0 ≤ u) (ho : 0 < offset) :
    methBeta m u offset < 1 := by
  unfold methBeta
  have hden : 0 < m + u + offset := by linarith
  exact (div_lt_one hden).mpr (by linarith)

/-- Methylation Beta-value increases monotonically as methylated intensity `m` grows. -/
theorem beta_mono_meth (m1 m2 u offset : ℝ)
    (hm1 : 0 ≤ m1) (hm12 : m1 ≤ m2) (hu : 0 ≤ u) (ho : 0 < offset) :
    methBeta m1 u offset ≤ methBeta m2 u offset := by
  unfold methBeta
  have hd1 : 0 < m1 + u + offset := by linarith
  have hd2 : 0 < m2 + u + offset := by linarith
  rw [div_le_div_iff₀ hd1 hd2]
  have hdiff : m2 * (m1 + u + offset) - m1 * (m2 + u + offset) = (m2 - m1) * (u + offset) := by ring
  have hpos : 0 ≤ (m2 - m1) * (u + offset) := mul_nonneg (by linarith) (by linarith)
  linarith

/-- Gardiner-Garden & Frommer CpG observed-over-expected ratio `(nCG * L) / (nC * nG)`. -/
noncomputable def cpgObsExp (nCG nC nG L : ℝ) : ℝ := (nCG * L) / (nC * nG)

/-- CpG observed-over-expected ratio is non-negative for non-negative counts and positive `nC, nG`. -/
theorem cpg_oe_nonneg (nCG nC nG L : ℝ) (hcg : 0 ≤ nCG) (hL : 0 ≤ L) (hc : 0 < nC) (hg : 0 < nG) :
    0 ≤ cpgObsExp nCG nC nG L := by
  unfold cpgObsExp
  exact div_nonneg (mul_nonneg hcg hL) (le_of_lt (mul_pos hc hg))

/-- When no `CG` dinucleotides are present, the CpG O/E ratio equals `0`. -/
theorem cpg_oe_zero_of_no_cg (nC nG L : ℝ) : cpgObsExp 0 nC nG L = 0 := by
  unfold cpgObsExp
  ring

/-- Dodd et al. (2007) cooperative chromatin feedback velocity `du/dt` on `(u, a, m)` with `a = 1 - u - m`. -/
def doddF1 (kw ke kn u m : ℝ) : ℝ := (kn + ke * u) * (1 - u - m) - (kn + kw * m) * u

/-- Dodd et al. (2007) cooperative chromatin feedback velocity `dm/dt` on `(u, a, m)` with `a = 1 - u - m`. -/
def doddF2 (kw ke kn u m : ℝ) : ℝ := (kn + kw * m) * (1 - u - m) - (kn + ke * u) * m

/-- On the simplex boundary `u = 0` (`m ≤ 1`), Dodd velocity `du/dt` points inward (`≥ 0`). -/
theorem dodd_inward_u (kw ke kn m : ℝ) (hkn : 0 ≤ kn) (hm : m ≤ 1) :
    0 ≤ doddF1 kw ke kn 0 m := by
  have h : doddF1 kw ke kn 0 m = kn * (1 - m) := by unfold doddF1; ring
  rw [h]
  exact mul_nonneg hkn (by linarith)

/-- On the simplex boundary `m = 0` (`u ≤ 1`), Dodd velocity `dm/dt` points inward (`≥ 0`). -/
theorem dodd_inward_m (kw ke kn u : ℝ) (hkn : 0 ≤ kn) (hu : u ≤ 1) :
    0 ≤ doddF2 kw ke kn u 0 := by
  have h : doddF2 kw ke kn u 0 = kn * (1 - u) := by unfold doddF2; ring
  rw [h]
  exact mul_nonneg hkn (by linarith)

/-- On the simplex boundary `a = 1 - u - m = 0` (`u + m = 1`), `du/dt + dm/dt ≤ 0`, so `da/dt ≥ 0`. -/
theorem dodd_inward_a (kw ke kn u m : ℝ) (hkw : 0 ≤ kw) (hke : 0 ≤ ke) (hkn : 0 ≤ kn)
    (hu : 0 ≤ u) (hm : 0 ≤ m) (hsum : u + m = 1) :
    doddF1 kw ke kn u m + doddF2 kw ke kn u m ≤ 0 := by
  have hz : 1 - u - m = 0 := by linarith
  have h : doddF1 kw ke kn u m + doddF2 kw ke kn u m =
      -((kn + kw * m) * u + (kn + ke * u) * m) := by
    unfold doddF1 doddF2
    rw [hz]
    ring
  rw [h]
  have t1 : 0 ≤ (kn + kw * m) * u := mul_nonneg (add_nonneg hkn (mul_nonneg hkw hm)) hu
  have t2 : 0 ≤ (kn + ke * u) * m := mul_nonneg (add_nonneg hkn (mul_nonneg hke hu)) hm
  linarith

-- ============================================================================
-- Section 5: Cross-Domain Statistical Invariants (F1, Phipson-Smyth, Cochran I^2)
-- ============================================================================

/-- Harmonic F1 score `2 * p * r / (p + r)`. -/
noncomputable def f1Score (p r : ℝ) : ℝ := 2 * p * r / (p + r)

/-- The F1 score never exceeds the arithmetic mean `(p + r) / 2` for positive `p + r`. -/
theorem f1_le_arith_mean (p r : ℝ) (hpos : 0 < p + r) :
    f1Score p r ≤ (p + r) / 2 := by
  unfold f1Score
  rw [div_le_div_iff₀ hpos (by linarith : (0 : ℝ) < 2)]
  have hid : (p + r) * (p + r) - 2 * p * r * 2 = (p - r) ^ 2 := by ring
  have hsq : 0 ≤ (p - r) ^ 2 := sq_nonneg (p - r)
  linarith

/-- Phipson & Smyth (2010) exact permutation p-value `(b + 1) / (m + 1)`. -/
noncomputable def phipsonSmythP (b m : ℝ) : ℝ := (b + 1) / (m + 1)

/-- Exact permutation p-value is strictly bounded below by `1 / (m + 1)` and above by `1`. -/
theorem phipson_smyth_pos_floor (b m : ℝ) (hb0 : 0 ≤ b) (hbm : b ≤ m) (hm : 0 ≤ m) :
    1 / (m + 1) ≤ phipsonSmythP b m ∧ phipsonSmythP b m ≤ 1 := by
  unfold phipsonSmythP
  have hden : 0 < m + 1 := by linarith
  constructor
  · exact div_le_div_of_nonneg_right (by linarith) (le_of_lt hden)
  · exact (div_le_one hden).mpr (by linarith)

/-- Cochran heterogeneity fraction `(Q - df) / Q` when `Q > df > 0`. -/
noncomputable def cochranI2 (q df : ℝ) : ℝ := (q - df) / q

/-- When `0 < df ≤ Q`, Cochran's `I^2 = (Q - df) / Q` lies strictly below `1` and is non-negative. -/
theorem cochran_i2_in_unit_interval (q df : ℝ) (hdf : 0 < df) (hq : df ≤ q) :
    0 ≤ cochranI2 q df ∧ cochranI2 q df < 1 := by
  unfold cochranI2
  have hqpos : 0 < q := lt_of_lt_of_le hdf hq
  constructor
  · exact div_nonneg (by linarith) (le_of_lt hqpos)
  · exact (div_lt_one hqpos).mpr (by linarith)

end SocrateBio.Algorithms
