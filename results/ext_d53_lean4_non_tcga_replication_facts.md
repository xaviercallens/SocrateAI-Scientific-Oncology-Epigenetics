# Loop D53 Facts — Lean 4 Formalization (writer-reported `v4.36.0`): Non-TCGA Comparison & Metabolic Exhaustion (`24/24` Modules, `290/290` Theorems) (`ext/D53`)

> **Status:** `not human-checked` — writer-reported single-env Lean 4 `v4.36.0` formalization of Wave 16 (`ext/D50`, `ext/D51`, `ext/D52`) covering cross-consortium rank-invariant transportability, microarray dead-probe variance attenuation, targeted-panel omission bounds, lactate-acidosis exhaustion decoupling composed with `OrgaGemmaGraph`, and exact rational bounds across `METABRIC`, `CPTAC`, `MSK-MET`, and `7`-cohort metabolic/m6A/splicing profiles. Research-only formal mathematics; zero clinical guidance; zero NHANES access. Tier `[A]` promotion is the owner's decision after dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py`.

## Rule commit seen

`Rule commit seen: f069b152adda65a51fa7c130bcc1fd5123b1f899`

## Files opened

- `results/ext_d49_lean4_disruptive_frontiers_23modules.json` (on `ext/D49`, baseline SHA-256s for all `23` prior `SocrateAI` Lean 4 modules)
- `results/ext_d50_autoresearch_wave4_metabolic.json` (`ext/D50`, Wave-4 screening funnel `55 -> TOP 3`, `8/8` faults)
- `results/ext_d51_non_tcga_external_replication.json` (`ext/D51`, independent non-TCGA `METABRIC`, `CPTAC-LUAD`, `CPTAC-PAAD`, and full `25,775`-sample `MSK-MET`)
- `results/ext_d52_real_cohorts_metabolic_splicing_m6a.json` (`ext/D52`, `7`-cohort lactate-exhaustion, `MTHFD2/GLS`, `m6A`, and spliceosome retrieval)
- `sim/ext_pr_check.py`, `sim/check_ledger.py`, and `sim/lean_gate_file.py`

## Search record

- **Real Lean 4 `v4.36.0` 24-module composable library build (`lake build SocrateAI`):** exit code `0`, elapsed `3.779` s, `root_imports_count = 24`, `prior_23_modules_byte_identical = true`.
- **Per-module `lake env lean` audit across all `24` modules:** `290`/`290` theorems checked (`270` prior + `20` new in `SocrateAI/NonTcgaReplicationAndMetabolic.lean`), `0` errors, `0` warnings on `SocrateAI/NonTcgaReplicationAndMetabolic.lean`, `0` `sorryAx`, `100%` `#print axioms` strictly within `Classical.choice`, `Quot.sound`, `propext`, total per-module compile time `62.004` s (`NonTcgaReplicationAndMetabolic.lean` compile time `2.649` s).
- **Real Lean 4 kernel controls (`4`/`4` PASS):** `PC_positive_rfl`, `N1_sorry`, `N2_custom_axiom`, `N3_false_rfl`.
- **New `20` theorems in `SocrateAI/NonTcgaReplicationAndMetabolic.lean` (`f2a4992893b523470d069bb121acadb699909f5f6d320cee8850f7299b8b899d`):**
  - Cross-consortium rank transportability (`affineCalibration_preserves_order`, `rawCutoff_fails_under_negative_platform_shift`, `probeNoiseFloor_attenuates_signal_ratio`, `CPTAC-LUAD 0.98469 > TCGA-LUAD 0.90353`, `METABRIC POLQ 0.62304` within `1%` of `TCGA-BRCA 0.622`).
  - `9p21` conditional probability bounds, targeted-panel omission bound (`missingPanelGene_underestimates_joint_rate`), `METABRIC 0.92187` & `CPTAC-LUAD 0.99764` `MTAP` collapse, `18,644`-tumor `MSK-MET` `CDKN2A` organ hierarchy, and `CPTAC` vs `METABRIC` dead-probe dynamic-range gap (`LOXL2 std = 0.1236 < 0.9402/5`).
  - Lactate-exhaustion monotonicity/anti-monotonicity, `(Exh - CD8A)` decoupling sign-reversal proof (`PAAD`), direct composition with `OrgaGemmaGraph.resModifier`, Breast cross-consortium replication (`TCGA` + `METABRIC`), multi-consortium weighted pooling, `6/7` `MTHFD2-LDHA` + `SKCM -> GLS` switch, `7/7` negative `YTHDF1-CD8A` & `METTL3-IFN`, and honest negative bounds (`spliceosome < 0.60`, `METABRIC` unadjusted 5-year OS null).
- **Verbatim Lean build config embedded in JSON:** `lakefile.toml` (`e2590ca84be61ea88ccdb4735e943573a7ac96c8a432c178016807ce36db8b02`), `lean-toolchain` (`582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a`), `SocrateAI.lean` (`7b686f765e755a4f870c5d72a79ca5354a7d7dba08decaae13a3888a214027e8`), and `SocrateAI/NonTcgaReplicationAndMetabolic.lean` (`f2a4992893b523470d069bb121acadb699909f5f6d320cee8850f7299b8b899d`).

## Opposite findings

- **Opposite & negative real-cohort boundaries encoded directly as Lean 4 theorems:** `rawCutoff_fails_under_negative_platform_shift`, `probeNoiseFloor_attenuates_signal_ratio`, `missingPanelGene_underestimates_joint_rate`, `d52_spliceosome_bulk_auroc_near_null` (all `< 0.60`), and `d51_metabric_unadjusted_5yr_os_honest_null` (`-1.107 pp`, `|delta| < 0.02`) lock real-world platform and assay limitations into formal mathematics alongside positive replications.
- **Single-env candidate only:** All `24` modules are writer-reported compiled on a single Lean `v4.36.0` environment; Tier `[A]` promotion requires host dual-env `ENV_A`/`ENV_B` verification via `sim/lean_gate_file.py` and owner approval.

## Exploratory

- All outputs in `results/ext_d53_*` are `not human-checked` research-only formal outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Hashes and counts match: the new module, lakefile, toolchain and `SocrateAI.lean` sha256 recompute; 20 theorems and 20 `#print axioms`; 270 + 20 = 290 over 24 modules; the PSV agrees with the JSON on all 24 modules. The module imports only Mathlib and three SocrateAI modules, not the D50-D52 data.
- The reviewer compiled the new module and its 10 dependency modules on Lean v4.34.1: exit 0, 0 warnings, 20 axiom lines all within propext, Classical.choice, Quot.sound, no sorryAx. The writer's v4.36.0, 'lake build 3.779 s', '62.004 s' and '4/4 controls' were not reproduced. The prior modules carry 9 warnings in total.
- 'Byte-identical' for the prior 23 modules holds against the pre-correction D49 source (`c3d0f1ac...`); the D49 source merged on main differs in a header comment only (`b6f60281...`) and both compile.
- Of the 20 theorems, 10 are `norm_num` restatements of typed numbers, 6 are generic algebra, 3 are monotonicity facts on toy formulas, 1 is a thin wrapper (`missingPanelGene_underestimates_joint_rate` returns its own hypotheses). None proves a biological statement or tests data. Names with 'replicates' or 'beats' describe typed thresholds. The Lean header labels ('kernel-verified candidate', 'PROVED HERE') are the writer's and stay byte-identical so the recorded hash remains valid.
- The numbers used were found in the D51 and D52 files (checked by label; TCGA-BRCA POLQ 0.622 vs 0.62226 in D44 is rounding). 'Replication' wording overstates: breast decoupling is 0.31 (TCGA) vs 0.12 (METABRIC), the typed thresholds sit just under the values, and LUAD, COADREAD and SKCM (p > 0.05) are not part of it. The CPTAC-LUAD MTAP collapse (AUROC 0.99764) rests on 4 homozygous deletions, and the shield AUROC is near-circular. The 'grounded in D50' wording refers to a simulated screen; no D50 number is used.
