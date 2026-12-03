Written 2026-12-03 by Antigravity parallel session; not human-checked.
Rule commit seen: 59a592d621508387fb3db392946582599edb206c

# Claude Code Handoff, Reproduction & Verification Guide for New Branches `D26`–`D31` (Base `59a592d`)

> **Scope:** Strictly research infrastructure, 0-issue synthetic multi-cell organ graphs (`OrgaGemma v1.1`), live public cBioPortal/PubMed re-audits, and Lean 4 formal proofs. Zero modifications to `main`, zero NHANES outcome access, zero clinical or treatment advice. All `6` branches (`D26`–`D31`) are re-audited `6/6 FORM OK` and `6/6 merge_clean=True` against `origin/main` @ `59a592d` (after Claude Code merged PR `#1` and PRs `#27`–`#50`).

## 1. Six New Verified Branches Ready for PR Creation & Review (`D26`–`D31`)

| Order | Branch | Commit | Files | Gate vs `59a592d` | Verified Scope |
|---:|---|---|---:|---|---|
| 1 | `ext/D26-orgagemma-v0-graph-and-lean4` | `586a5ec` | 4 | `FORM OK · clean` | 225-cell hexagonal spatial organ lattice anchored on 23/23 verbatim CellGemma KG edges; exact INFLAMED>EXCLUDED>DESERT Betti b0/b1; 100-world rival power 1.00 vs 0.03 WellMixed; 4/4 Z3 UNSAT; 8/8 faults; OrgaGemmaGraph.lean 13/13 kernel-verified. |
| 2 | `ext/D27-orgagemma-multi-organ-cancer-atlas` | `0ca5d10` | 3 | `FORM OK · clean` | 6 dedicated organ graphs (Esophagus, Colon 9-crypts Q=0.84, Lung airway Q=0.86, Liver lobule F8, Pancreas 54-CAF b1=1 ring, Blood well-mixed |dE|=0.004); 40/41 KG edges verified (1 absent dropped); 6/6 faults caught. |
| 3 | `ext/D28-orgagemma-known-answer-benchmarks` | `5c657f3` | 3 | `FORM OK · clean` | 11/11 live PubMed landmark benchmarks; Pass 1 caught PDAC monotherapy flaw (+0.222); Pass 2 OrgaGemma v1.1 separated direct cytolytic synapse from paracrine IFNG -> 12/12 PASS (PDAC mono +0.032, combo synergy +0.766 = 7.53x), 100% prior regression PASS, 10/10 Z3 UNSAT, 8/8 faults. |
| 4 | `ext/D29-layers-l1-l6-improvements-and-lean4-ka` | `d3be644` | 4 | `FORM OK · clean` | Formal GOAL-ORGAGEMMA-EXPERIMENTAL + 7-step LOOP-ORGAGEMMA-BENCH; 24-row L1-L6 research matrix (100% slot IDs verified against manifests); KnownAnswerBenchmarks.lean 16/16 kernel-verified (0 warns -> 139/139 total). |
| 5 | `ext/D30-orgagemma-10organ-adversarial-countertests` | `c68dbd3` | 3 | `FORM OK · clean` | Adds Breast (ESR1 OR 7.98), Prostate (AR OR 8.62, FGA 3.16x), Melanoma (TMB 2.65x > FGA 1.26x), Ovary (FGA ceiling 1.037x p=0.72), Endometrium (FGA 4.48x); live MSK-MET organotropism Spearman rho=0.9429 (p=0.0048) + 5 honest mismatches logged; 200-perm null FPR=0.04; 3-scale (11/15/21) & +-30% PASS; 5/5 Z3 UNSAT; 10/10 faults. |
| 6 | `ext/D31-lean4-genomics-library-172-theorems` | `32d54ac` | 3 | `FORM OK · clean` | lake build SocrateAI PASS (4024 jobs); 3 new composable modules (GeneticsAncestryPGx 12/12, MultiOrganMetastasis 11/11, UnifiedOncologyBridge 10/10) importing existing SocrateAI.* modules; 18/18 modules, 172/172 kernel-verified theorems, 0 errors, 0 warns on new modules, 0 sorryAx, 4/4 real kernel controls PASS. |

## 2. Step-by-Step Verification & Reproduction Instructions for Claude Code

### A. Open PRs (Owner Host with `gh` Authenticated)
```bash
cd /home/kalxav/SocrateAI-Scientific-Oncology-Epigenetics

env -u GITHUB_TOKEN gh pr create --base main --head ext/D26-orgagemma-v0-graph-and-lean4 --title "ext/D26: OrgaGemma v0 multi-cell organ graph (23/23 CellGemma KG edges, Betti b0/b1, Z3, 123/123 Lean 4 theorems)" --body "225-cell hexagonal spatial organ lattice anchored on 23/23 verbatim CellGemma KG edges; exact INFLAMED>EXCLUDED>DESERT Betti b0/b1; 100-world rival power 1.00 vs 0.03 WellMixed; 4/4 Z3 UNSAT; 8/8 faults; OrgaGemmaGraph.lean 13/13 kernel-verified. Verified via sim/ext_pr_check.py (FORM OK) and sim/check_ledger.py (ACCEPTED) against main 59a592d."
env -u GITHUB_TOKEN gh pr create --base main --head ext/D27-orgagemma-multi-organ-cancer-atlas --title "ext/D27: OrgaGemma 6-Organ x 6-Cancer cell-network atlas, G_body macro-graph & 6/6 fault audit" --body "6 dedicated organ graphs (Esophagus, Colon 9-crypts Q=0.84, Lung airway Q=0.86, Liver lobule F8, Pancreas 54-CAF b1=1 ring, Blood well-mixed |dE|=0.004); 40/41 KG edges verified (1 absent dropped); 6/6 faults caught. Verified via sim/ext_pr_check.py (FORM OK) and sim/check_ledger.py (ACCEPTED) against main 59a592d."
env -u GITHUB_TOKEN gh pr create --base main --head ext/D28-orgagemma-known-answer-benchmarks --title "ext/D28: 12-case Known-Answer Experimental Medicine benchmarks (11/12->12/12 OrgaGemma v1.1 upgrade, 11/11 live PMIDs, 10/10 Z3)" --body "11/11 live PubMed landmark benchmarks; Pass 1 caught PDAC monotherapy flaw (+0.222); Pass 2 OrgaGemma v1.1 separated direct cytolytic synapse from paracrine IFNG -> 12/12 PASS (PDAC mono +0.032, combo synergy +0.766 = 7.53x), 100% prior regression PASS, 10/10 Z3 UNSAT, 8/8 faults. Verified via sim/ext_pr_check.py (FORM OK) and sim/check_ledger.py (ACCEPTED) against main 59a592d."
env -u GITHUB_TOKEN gh pr create --base main --head ext/D29-layers-l1-l6-improvements-and-lean4-ka --title "ext/D29: GOAL/LOOP experimental workflow, 24-row L1-L6 per-organ improvement matrix & 139/139 Lean 4 v4.36.0 kernel theorems" --body "Formal GOAL-ORGAGEMMA-EXPERIMENTAL + 7-step LOOP-ORGAGEMMA-BENCH; 24-row L1-L6 research matrix (100% slot IDs verified against manifests); KnownAnswerBenchmarks.lean 16/16 kernel-verified (0 warns -> 139/139 total). Verified via sim/ext_pr_check.py (FORM OK) and sim/check_ledger.py (ACCEPTED) against main 59a592d."
env -u GITHUB_TOKEN gh pr create --base main --head ext/D30-orgagemma-10organ-adversarial-countertests --title "ext/D30: 10-organ OrgaGemma expansion, live MSK-MET organotropism (n=10143 mets) & 10/10 adversarial counter-tests" --body "Adds Breast (ESR1 OR 7.98), Prostate (AR OR 8.62, FGA 3.16x), Melanoma (TMB 2.65x > FGA 1.26x), Ovary (FGA ceiling 1.037x p=0.72), Endometrium (FGA 4.48x); live MSK-MET organotropism Spearman rho=0.9429 (p=0.0048) + 5 honest mismatches logged; 200-perm null FPR=0.04; 3-scale (11/15/21) & +-30% PASS; 5/5 Z3 UNSAT; 10/10 faults. Verified via sim/ext_pr_check.py (FORM OK) and sim/check_ledger.py (ACCEPTED) against main 59a592d."
env -u GITHUB_TOKEN gh pr create --base main --head ext/D31-lean4-genomics-library-172-theorems --title "ext/D31: Composable 18-module SocrateAI Lean 4 v4.36.0 library (lake build PASS, 172/172 kernel-verified theorems)" --body "lake build SocrateAI PASS (4024 jobs); 3 new composable modules (GeneticsAncestryPGx 12/12, MultiOrganMetastasis 11/11, UnifiedOncologyBridge 10/10) importing existing SocrateAI.* modules; 18/18 modules, 172/172 kernel-verified theorems, 0 errors, 0 warns on new modules, 0 sorryAx, 4/4 real kernel controls PASS. Verified via sim/ext_pr_check.py (FORM OK) and sim/check_ledger.py (ACCEPTED) against main 59a592d."
env -u GITHUB_TOKEN gh pr create --base main --head ext/D32-orgagemma-repro-and-claude-handoff-d26-d31 --title "ext/D32: Claude Code handoff, reproduction & verification guide for new branches D26-D31 (OrgaGemma + 172 Lean 4 theorems)" --body "Master handoff, SHA-256 registry, and step-by-step reproduction/verification commands for new branches D26-D31 on top of main 59a592d. FORM OK."
```

### B. Mechanical Gate & Spot-Check Before Each Merge
```bash
git fetch origin 'refs/pull/*/head:refs/remotes/pr/*'
python3 -P sim/ext_pr_check.py <PR#>
# Spot-check primary live numbers:
# 1. D26/D27: Verify curated L-R edges exist verbatim as unsigned `functional` triples in cellgemma_kg_sentences.json (note: TGFB1-ACTA2 was dropped as absent).
# 2. D28: Verify 11/11 live PubMed PMIDs and confirm Pass 1 (v1.0 KA-09 fail +0.222) -> Pass 2 (v1.1 KA-09 pass +0.032, KA-10 synergy +0.766) log.
# 3. D30: Spot-check MSK-MET METASTATIC_SITE totals (10,143 mets: Lymph_Node 2,349, Liver 2,322, Lung 1,363, Peritoneum 953, Bone 726, Brain 421) and honest mismatches MM-01..MM-05.
# 4. D31: Extract 18 SocrateAI/*.lean modules + SocrateAI.lean and run `lake build SocrateAI` + `sim/lean_gate_file.py` on ENV_A/ENV_B (expected: 172/172 theorems, 0 sorryAx, 0 custom axioms).
```

### C. Post-Merge Repository Integrity Checks
```bash
python3 -P sim/check_ledger.py
python3 -P layers/core/validate.py
bash tools/check_all.sh
```

## 3. Direct GitHub Web Compare Links (`D26`–`D32`)

- **#1** `ext/D26-orgagemma-v0-graph-and-lean4` (`586a5ec`): https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D26-orgagemma-v0-graph-and-lean4
- **#2** `ext/D27-orgagemma-multi-organ-cancer-atlas` (`0ca5d10`): https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D27-orgagemma-multi-organ-cancer-atlas
- **#3** `ext/D28-orgagemma-known-answer-benchmarks` (`5c657f3`): https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D28-orgagemma-known-answer-benchmarks
- **#4** `ext/D29-layers-l1-l6-improvements-and-lean4-ka` (`d3be644`): https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D29-layers-l1-l6-improvements-and-lean4-ka
- **#5** `ext/D30-orgagemma-10organ-adversarial-countertests` (`c68dbd3`): https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D30-orgagemma-10organ-adversarial-countertests
- **#6** `ext/D31-lean4-genomics-library-172-theorems` (`32d54ac`): https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D31-lean4-genomics-library-172-theorems
- **#7** `ext/D32-orgagemma-repro-and-claude-handoff-d26-d31`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D32-orgagemma-repro-and-claude-handoff-d26-d31
