# Loop D61 Facts — Organon Biosymbolicum Lean 4 Layer AGIR Invariants (writer-reported `v4.36.0`) (`26/26` Modules, `330/330` Theorems) (`ext/D61`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization of Wave 18 (`ext/D58`, `ext/D59`, `ext/D60`). `15/20` new theorems prove general mathematical properties over arbitrary reals `ℝ` (bulk-vs-pure cellular mixture deconvolution, ICB Bayesian updating, predictive-vs-prognostic 2x2 separation, functional drug-AUC killing order, and `OrgaGemmaGraph` composition); `5/20` are exact rational numeric summaries of `D59`/`D60`. Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- `results/ext_d57_lean4_simpson_clock_25modules.json (on an unmerged branch when reviewed; not opened by the Lean build)` (on `ext/D57`, baseline SHA-256s for all `25` prior modules)
- `results/ext_d58_autoresearch_wave6_agir.json (on an unmerged branch when reviewed; not opened by the Lean build)`, `results/ext_d59_real_icb_8cohorts_response.json (on an unmerged branch when reviewed; not opened by the Lean build)`, `results/ext_d60_functional_ccle_and_organoid_attribution.json (on an unmerged branch when reviewed; not opened by the Lean build)`
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Real Lean 4 `v4.36.0` 26-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `5.118` s, `root_imports_count = 26`, `prior_25_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `26` modules:** `330`/`330` theorems checked (`310` prior + `20` new in `SocrateAI/AgirResponseAndAttribution.lean`), `0` errors, `0` warnings on `SocrateAI/AgirResponseAndAttribution.lean`, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `67.237` s (`AgirResponseAndAttribution.lean` compile time `2.711` s).
- **Real Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **Structural theorem mix (`15/20` general structural + `5/20` explicitly named `..._numeric_summary`):**
  - Cellular mixture deconvolution (`bulkMixture_convex_bounds`, `bulkMixture_strict_anti_in_purity_when_stromal`, `bulkMixture_pure_limit_recovers_tumor`, `bulkMixture_excess_over_tumor_eq`, `relativeToHousekeeping_cancels_platform_offset`).
  - ICB Bayesian & predictive-vs-prognostic separation (`bayesPosteriorOdds_strict_gt_prior_of_lr_gt_one`, `bayesPosteriorProb_strict_mono_in_odds`, `multiCohort_auroc_weighted_gt_half`, `treatmentInteraction_zero_allows_positive_singleArm_prognostic`, `predictiveInteraction_strict_iff_treated_gap_gt_control_gap`).
  - Functional drug-AUC killing & `OrgaGemmaGraph` composition (`killingScore_strict_anti_in_auc`, `killingScore_bounds_of_auc_unit`, `resistanceShift_lowers_killingScore`, `icbEscape_raises_orgagemma_resModifier`, `stromalBarrier_and_lowEffector_widen_exclusionGap`).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`06034261bd10f52b4e9062fcfae660662278ce430bf927db632b957f0956050e`), and `SocrateAI/AgirResponseAndAttribution.lean` (`4f9903778b2ebe46f823c59a8d861c97048f875237a05aa0b513ab87edbfff54`).

## Opposite findings

- **Single-arm ICB separation formally cannot prove treatment-specific predictive interaction:** Encoded directly as a formal Lean 4 theorem (`treatmentInteraction_zero_allows_positive_singleArm_prognostic`), proving that a strictly positive single-arm biomarker gap is algebraically compatible with zero treatment interaction (`Δ_int = 0`).
- **Honest negative boundaries preserved in numeric summary (`d59_d60_honest_null_and_negative_boundaries_numeric_summary`):** Pan-cancer `CCLE` `BRCA1/2 -> Olaparib` (`0.43037 < 0.5`) and `Rizvi` pooled `STK11|KEAP1` `DCB` (`OR = 0.9876 < 1`).
- **Single-env candidate only:** Tier `[A]` promotion requires host dual-env `sim/lean_gate_file.py` and owner approval.

## Exploratory

- All outputs in `results/ext_d61_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Hashes recompute (new module, lakefile, toolchain, `SocrateAI.lean`); prior-module hashes match the sources merged on main except D49 (audit `c3d0f1ac...` vs merged `b6f60281...`, a header-comment difference from the earlier correction). Audit sums, PSV vs JSON on every module, and the absence of dangerous constructs and data imports were checked. The reviewer compiled the new module and its dependencies on Lean v4.34.1: exit 0, 0 warnings, 0 errors, axioms within propext, Classical.choice, Quot.sound. The writer's v4.36.0, 'lake build' timing and '4/4 controls' were not reproduced.
- 'Rule commit seen' is the merge commit of PR #75, not a protocol commit (the protocol file and gate are unchanged between them).
- Header labels in the Lean source ('kernel-verified candidate', 'PROVED HERE') and theorem docstrings are the writer's and stay byte-identical so the recorded hash remains valid. No theorem touches data; theorem names describe typed toy formulas or typed thresholds, not biology.
- Of the 20 theorems, 5 are `norm_num` restatements (#16-20), 13 are generic algebra on toy formulas, and 2 are one-line wrappers of D57 lemmas (#14 is the same statement under three names across D53, D57, D61). The thresholds proved are 0.74, 0.60, 0.90 and 0.81; module comment text saying '> 0.60' is the writer's.
- All numeric constants match the D59 and D60 files (six CXCL9:SPP1 AUROCs reproduced live; RECIST counts 298+122+91+98+247+85 = 941). The 941 are samples, not patients: Gide 91 samples from 75 patients, Riaz 98 from 56, Prince 85 from 66, so 864 unique patients.
- 'CXCL9:SPP1 exceeds 0.57 in all 6/6' is true but set by construction: 0.57 sits just under the observed minimum (0.57264). The defensible statement is AUROC > 0.5 in 6/6; Liu p = 0.177, Riaz 0.112, Prince 0.050 (uncorrected), bootstrap intervals include 0.5 for Liu and Riaz; CXCL9 or CD8A alone is as good or better in most cohorts. 'Frozen' is not supported: the score was never registered. The cohorts are single-arm.
- Circularity: the D60 MTAP 'collapse' (AUROC 0.91) is the expression of a gene that is itself deleted, and KEAP1 vs shield is NRF2-target circular; the bulk-vs-cell-line AUROCs mix platform, lineage and normalisation (TCGA-LUAD only vs pan-cancer CCLE). Which group is the biomarker group for TP53/BRAF/RB1 in D60 (n 594, 776) was not re-derived. HCMI p = 0.036 is uncorrected.
- D59, D60, D57 JSON were on unmerged branches when reviewed. Status remains writer-reported, single environment.
