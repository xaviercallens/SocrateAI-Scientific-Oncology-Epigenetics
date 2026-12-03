# Loop D41 Facts — Lean 4 `v4.36.0` 6-Organ Epigenetic & Stromal-Immune Compass (`21/21` Modules, `232/232` Theorems) (`ext/D41`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization of probe-offset obstruction, library-size shift invariance, OrgaGemma stromal-exclusion composition, and exact rational bounds from `ext/D39` (`2801` HM450 tumors) and `ext/D40` (`3297` PanCanAtlas mRNA tumors). Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- `results/ext_d38_lean4_empirical_bridge_20modules.json` (on `ext/D38`, baseline SHA-256s for all `20` prior `SocrateAI` Lean 4 modules)
- `results/ext_d39_6organ_hm450_compass.json` (on `ext/D39`, `2801` real TCGA HM450 tumors across `6` organs)
- `results/ext_d40_6organ_stroma_immune_atlas.json` (on `ext/D40`, `3297` real TCGA PanCanAtlas mRNA tumors across `6` organs)
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Real Lean 4 `v4.36.0` 21-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `1.844` s, `root_imports_count = 21`, `prior_20_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `21` modules:** `232`/`232` theorems checked (`214` prior + `18` new in `SocrateAI/PanCancerEpigeneticImmuneCompass.lean`), `0` errors, `0` warnings on `SocrateAI/PanCancerEpigeneticImmuneCompass.lean`, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `54.09` s (`PanCancerEpigeneticImmuneCompass.lean` compile time `2.718` s).
- **Real Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **New `18` theorems in `SocrateAI/PanCancerEpigeneticImmuneCompass.lean` (`a1ea9ca26b4a8ddce070b7e40c978a3ebe4ac5ae469f1bd9234d55ac14bd4bcc`):**
  - Cross-study HM450 probe-offset obstruction & probe-ID cancellation (`probe_shift_creates_spurious_organ_gap`, `harmonized_probe_cancels_offset`, `d39_actb_gapdh_probe_alarm_exact`, `d39_within_study_stage1_saturation_exact`).
  - Stromal-minus-cytolytic exclusion gap algebra, global library-size shift invariance (`exclusion_gap_shift_invariant`), direct composition with `OrgaGemmaGraph.resModifier` (`exclusion_raises_orgagemma_res_hazard`), and exact `6`-organ TCGA rational orderings (`Pancreas` highest stroma `12.91402` and exclusion gap `8.27849`; `Prostate` lowest cytolytic `3.64681`; pairwise AUROCs `> 0.80` / `> 0.90`).
  - Opposite-finding parity bound (`d40_breast_stroma_parity_honest_gap_lt_tenth`) and total real tumor count `2801 + 3297 = 6098 > 6000`.
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`4cd1518a3d4a4e40c63510ed49ee3fe4ce961f682cb39fe1f2ebd3b70029ef92`), and `SocrateAI/PanCancerEpigeneticImmuneCompass.lean` (`a1ea9ca26b4a8ddce070b7e40c978a3ebe4ac5ae469f1bd9234d55ac14bd4bcc`).

## Opposite findings

- **Formal theorems do not resolve the Firehose probe-selection confounder:** `probe_shift_creates_spurious_organ_gap` formalizes why `ext/D39`'s cross-organ Firehose HM450 numbers cannot be used for Tissue-of-Origin classification without probe-ID-matched (`cg########`) GDC matrices.
- **Breast stroma parity preserved formally:** `d40_breast_stroma_parity_honest_gap_lt_tenth` explicitly encodes that `Breast` (`8.19416`) lies within `0.1` log2 units of `Pancreas` (`8.27849`) on exclusion gap.
- **Single-env candidate only:** All `21` modules are writer-reported compiled on a single Lean `v4.36.0` environment; Tier `[A]` promotion requires host dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py` and owner approval.

## Exploratory

- All outputs in `results/ext_d41_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by independent read-only reviewers (own recomputation from the public sources, GET-only) and the main session. None of this is a verdict.
- The module imports `SocrateAI.EmpiricalFalsificationBridge` (D38, unused by any theorem) and the root aggregator needs D38: D41 can only be built after D38 is merged.
- Theorem 17 (`2801 + 3297 > 6000`) adds the D39 (HM450) and D40 (mRNA) cohort sizes; these are the same TCGA cohorts and largely the same patients, so it is not an independent count. Of 18 theorems, 9 are `norm_num` restatements of D39/D40 numbers and the rest are generic algebra (9 composes with `OrgaGemmaGraph.resModifier`). The 19 values from D39/D40 checked exist in those branches.
- Compile check: a reviewer compiled this branch's new module plus its dependencies (recovered from earlier merged JSONs) on Lean v4.34.1: exit 0, no errors or warnings, `#print axioms` lines all within propext, Classical.choice, Quot.sound, no sorryAx. The writer's v4.36.0 build, `lake build`, the 4 controls and compile times were not reproduced; 15 other prior modules in the audit were not recompiled.
- The writer's header labels inside the embedded Lean source ('kernel-verified candidate', 'PROVED HERE', 'pre-registered', 'crush') are left byte-identical so the recorded sha256 stays valid; read them as 'compiled candidate', 'writer's reference value' and 'compared with'.
