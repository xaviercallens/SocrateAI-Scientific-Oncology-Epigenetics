# Release Notes — `v2.6.0` (2026-12-22)

> **Research pre-release — Not peer-reviewed — Not human-checked — No clinical content.**
> Drafted by AI coding agents under the direction of X. Callens. All positive, mixed, and null
> outcomes are reported identically. No diagnostic, prognostic, or therapeutic recommendation
> follows from any file in this archive.

## Highlights (`v2.5.0` → `v2.6.0`)

1. **Updated Student Books (v2, EN & FR) and Vision Articles (EN & FR)**:
   - `paper/book2/cancer_risk_data_models.pdf` (78 pages) & `paper/book2/risque_cancer_donnees_modeles.pdf` (79 pages): new December 2026 chapter covering **Loops 1–16** (cross-cohort CRC/pan-cancer immunity, single-cell dissection, neuroblastoma DNMT1i+STING switch, protein frustration null, randomized NSCLC pembrolizumab ± vorinostat trial, HNSCC alcohol transcriptomics, 3-cohort Illumina 450K alcohol methylation & OPSCC synergy, CDC NHANES 2005–2014 simultaneous multi-factor exposome audit, and uncompiled Lean 4 structural drafts).
   - `paper/book/epigenetic_switch_student_book.pdf` (51 pages) & `paper/book/memoire_epigenetique_livre_etudiant.pdf` (99 pages): December 2026 postscript covering pharmacological epigenetic switching (`GSE316865` vs `GSE343570`), 3-cohort 450K alcohol methylation (`n = 409`), and the three new Lean 4 modules.
   - `paper/vision/en/vision_en.pdf` (22 pages) & `paper/vision/fr/vision_fr.pdf` (23 pages): updated to 22 December 2026 with a Loops 1–16 / NBI / BioLM B2–B3 summary table and live AureliaDB/OncoGraph totals.

2. **Loop 15 — Formal Alcohol–Cancer Model & 3-Cohort Human 450K Methylation (`PR #503`, `n = 409`, `MIXED 3/10`)**:
   - Frozen `L2` on 10 shared blood CpGs transfers across independent centres (`GSE110043` ↔ `GSE57853`) at zero-refit `AUROC = 0.9265 / 0.9538` (`p_panel = 0.0005`), with honest disclosure of smoking co-exposure via `AHRR cg05575921` (`r = +0.8019 / +0.5786`; standalone `LIU_ALC_8` `0.8579 / 0.8246`).
   - Human oropharyngeal cancer (`GSE70977`, `n = 214`, adjusted for pack-years, age, sex): ordinal alcohol `OR = 2.0058 [1.1918, 3.3756]` (`p_perm_1s = 0.0055`) and super-additive alcohol × heavy-smoking synergy (`RERI = +1.488`).
   - Formal draft `lean/AlcoholCancerModel.lean` (`11` definitions, `19` theorems, `19/19` numerical oracle; **uncompiled on CPU VM / Tier X**).

3. **Loop 16 — Multi-Factor Exposome & Psychosocial Audit (`PR #504`, CDC NHANES 2005–2014, `n = 24,359`, `MIXED 2/10`)**:
   - Complete Model 2 (`n = 14,437`, `258` cancer deaths vs `1,061` all-cause deaths; Bonferroni `p < 0.00625`): Blood Cadmium (`HR = 1.451`, `p = 6.66e-05`, LM24 `1.486`) and Serum Cotinine (`HR = 1.359`, `p = 0.0032`, absorbing collinear self-reported smoking) survive full adjustment; `PHQ-9` depression collapses `103.0%` on cancer mortality (`1.354 → 0.991`, replicating van Tuijl *Cancer* 2023) while driving all-cause mortality (`HR = 1.474`); low income (`HR = 1.827 → 1.431`, nominal `p = 0.0113`) clusters downstream hazards; single-day diet (`0.972`) and pooled all-cancer alcohol (`1.034`) are null.
   - Formal draft `lean/ExposomeCancerModel.lean` (`12` definitions, `20` theorems, `20/20` numerical oracle; **uncompiled on CPU VM / Tier X**).

## Live Repository State (`2026-12-22`)

- **AureliaDB**: `356` experiments, `2,563` edges
- **OncoGraph**: `546` concepts, `92` cohorts, `68` claims, `59` external results, `1,447` edges (`validate` PASS, `0` errors)
- **Claim Ledger (`program/CLAIMS.psv`)**: `132` rows (`A:10, C:99, L:5, X:18`, `ACCEPTED`)
- **Lean 4 (`lean/`)**: `22` files (`361` theorem declarations; `3` December 2026 modules uncompiled on CPU VM, Tier X)
- **Zenodo Version 6 DOI**: [`10.5281/zenodo.25517575`](https://doi.org/10.5281/zenodo.25517575) (Concept DOI: [`10.5281/zenodo.24307466`](https://doi.org/10.5281/zenodo.24307466); published 2026-12-22 with all 6 rebuilt PDFs and `repository-snapshot-26c5018.zip`)
