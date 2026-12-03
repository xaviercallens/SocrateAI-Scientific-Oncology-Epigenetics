# Loop D65 Facts — Organon Biosymbolicum Lean 4 Proteomics & Lineage Stratification (writer-reported `v4.36.0`) (`27/27` Modules, `350/350` Theorems) (`ext/D65`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization of Wave 19 (`ext/D62`, `ext/D63`, `ext/D64`). `15/20` new theorems are general structural algebraic/statistical theorems over arbitrary reals `ℝ`; `5/20` are exact rational numeric summaries of `D63`/`D64`. Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: d612760be2dee6aa5b108972292c63befd14db49`

## Files opened

- `results/ext_d53_lean4_non_tcga_replication_facts.md` (merged reviewer notes carried forward)
- `results/ext_d61_lean4_agir_response_26modules.json` (on `ext/D61`, baseline SHA-256s for all `26` prior modules)
- `results/ext_d62_autoresearch_wave7_proteomics_tmb.json`, `results/ext_d63_tmb_stratified_icb_and_10iatlas.json`, `results/ext_d64_real_proteomics_and_solid_drugs.json`
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Real Lean 4 `v4.36.0` 27-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `5.433` s, `root_imports_count = 27`, `prior_26_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `27` modules:** `350`/`350` theorems checked (`330` prior + `20` new in `SocrateAI/ProteomicsAndLineageStratification.lean`), `0` errors, `0` warnings on `SocrateAI/ProteomicsAndLineageStratification.lean`, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `70.717` s (`ProteomicsAndLineageStratification.lean` compile time `2.845` s).
- **Real Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **Structural theorem mix (`15/20` general structural + `5/20` explicitly named `..._numeric_summary`):**
  - Monotone mRNA-to-protein translation, post-transcriptional noise attenuation, TMT batch-offset cancellation (`linearTranslation_preserves_order`, `postTranscriptional_noise_lowers_signal_fraction`, `proteinLogRatio_cancels_tmt_batch_offset`).
  - TMB-stratified Mantel-Haenszel resistance dominance (`OR < 1`), TMB masking theorem (`tmbImbalance_masks_resistance_general`), and multi-cohort weighted meta-AUROC convexity.
  - Hematologic-vs-solid lineage dilution, recovery, and spurious pooled gap theorem (`hematologicBaselineShift_creates_spurious_pooled_gap`), plus `OrgaGemmaGraph` composition.
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`913a706056ea3926d0699f0f2c75868a0b1ab6a22994b1e2180347c219e6c76e`), and `SocrateAI/ProteomicsAndLineageStratification.lean` (`e777cb0aaea3f401e9318a33ff3bb3f0db728862059000f5fab2a12579894fee`).

## Opposite findings

- **Formal proofs govern abstract mathematical formulas, not biological causality:** Parts A–C verify algebraic/statistical identities on general reals; Part D verifies exact rational inequalities on `D63`/`D64` numbers (`d64_honest_lineage_and_proteomics_nulls_numeric_summary` explicitly preserves the null `PROTEIN Shield -> Vorinostat = 0.0415` and `Breast/Ovary BRCA1/2 -> Olaparib = 0.42639`).
- **Single-env candidate only:** Tier `[A]` promotion requires host dual-env `sim/lean_gate_file.py` and owner approval.

## Exploratory

- All outputs in `results/ext_d65_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Hashes recompute (new module `e777cb0a...`, lakefile, toolchain, `SocrateAI.lean` with 27 imports); the 26 prior-module hashes equal the D61 audit and the sources on main except D49 (known header-comment difference, `b6f60281...` vs `c3d0f1ac...`). Counts: 330 + 20 = 350 theorems; PSV agrees with JSON on all 27 modules. The new module and its 13-module import chain contain no dangerous construct and compile on Lean v4.34.1: exit 0, 0 warnings, 20 of 20 axiom lines within propext, Classical.choice, Quot.sound. The writer's v4.36.0, 'lake build 5.433 s' and '4/4 kernel controls' were not reproduced; 'Real Lean' means writer-reported.
- Classification: 12 of 20 are generic real algebra (in theorem 7 the hypothesis already contains the conclusion), 3 re-export D61 lemmas (theorems 9, 14, 15), 5 are `norm_num` restatements of typed numbers, not '15/20 general structural'. No theorem touches data.
- The restatements use thresholds set just below the observed values (0.96854 > 0.96, 0.97642 > 0.97, 0.62882 > 0.62, 0.48687 > 0.48, 0.70269 > 0.70, 0.85634 > 0.85, 0.635 > 0.63); they add no information. 0.0415 is a rho, not a p-value (its p is 0.531). 0.52224 and 0.41332 come from D60, not D63 or D64.
- n = 1015 in the Lean docstring counts RNA-seq samples, not patients (938 unique patients in the nine evaluable cohorts; see D63 corrections). The D63 and D64 caveats carry over: no Simpson reversal, overlapping MSK cohorts, non-ICB samples pooled, CXCL9 alone as good as the ratio, solid-line restriction not a lineage adjustment.
- The `kernel_verified` column and keys mean 'compiled, axioms whitelisted, writer-reported'. 'PROVED HERE' and 'milestone' in the Lean comments are the writer's wording; the source is left byte-identical so the hash stays valid. 'Honest' in the text is the writer's word. D62, D63 and D64 were on unmerged branches when reviewed; D65 is merged after them.
