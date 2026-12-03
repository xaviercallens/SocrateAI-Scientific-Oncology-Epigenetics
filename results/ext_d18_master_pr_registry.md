Written 2026-12-02 by parallel autonomous workflow (Waves 1-5); corrected 2026-12-03 by a second Claude session; not human-checked.
Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61 (writer); corrections checked against origin/main 0e01a9d

# SocrateAI Master Branch Registry & Results Catalog (Waves 1-5), DRAFT index, owner decides

> **Scope:** research infrastructure index only. It lists parallel-session branches and their pull request state. It merges nothing, registers nothing and gives no instruction to the main session. Slot ids S01..S16 are internal to this file and are NOT pull request numbers (pull request #1, for example, is a different, open pull request). Statuses below were re-retrieved on 2026-12-03 with `gh pr list --state all`; the 'FORM OK' and 'ACCEPTED' marks and the key findings are writer-reported and were not re-run or re-verified.

## 1. Branch and pull request table (16 slots; this registry branch ext/D18 is the 17th item; origin also has ext/D19 to ext/D25, not covered here)

| Slot | Wave | Branch | Writer commit | Current origin head | Pull request (2026-12-03) | Files | Writer-reported finding |
|---|---|---|---|---|---|---:|---|
| S01 | Wave 1 | `ext/B4-unitval-hardening-and-fault-harness` | `5b29dd4` | `5b29dd4` | PR #27 merged (merge 8444cc3) | 2 | 4 git-apply-writer-reported unitval diffs (3/3 identical committed verdicts) + tools/planted_fault_check.py catching 8/8 planted faults. |
| S02 | Wave 1 | `ext/D3-alphaevolve-f1-f5-sandbox-and-evaluation` | `be3e4d8` | `be3e4d8` | PR #28 merged (merge 839f35a) | 3 | 0-issue synthetic E0-E4 + MAP-Elites cascade across F1-F5 + 5 1-param rivals + 6/6 planted faults caught; flags F2 negative shares & F4_AgeOnly flatness. |
| S03 | Wave 1 | `ext/D4-deepmind-genetics-epigenetics-datasets` | `0b71333` | `5a24418` | PR #32 merged (merge 1b5dc57) | 2 | 30 genes, 9 GRCh38-writer-reported variants, 5 multi-ancestry PGS benchmarks; reveals 0/12 germline TSGs with pLI>0.90 vs 10/12 epigenetic enzymes & 34.6x NUDT15/42x DPYD ancestry divergence. |
| S04 | Wave 1 | `ext/D5-cellgemma-virtual-cell-integration` | `c394cad` | `4687fc2` | PR #33 merged (merge 95caba2) | 3 | Live HF audit of google/cellgemma-e4b (7.73B BF16, 13 decoders, 32 splits, 35/35 SocrateAI genes in KG) + Prior Bridge (4/4 selftest PASS, /z/>=2.0 & /LFC/>=0.15). |
| S05 | Wave 2 | `ext/D6-mcp-disprot-intact-cbioportal-crossval` | `80bd196` | `80bd196` | PR #29 merged (merge 5c75f4b) | 2 | 45-protein DisProt cross-val exposes VHL AFDB 13.1% vs DisProt 100% (-86.9%) conditional-folding trap; feature_disorder_overlap shows NOTCH1 20/20 binding in IDR; MSK-MET n=25775 live somatic baseline. |
| S06 | Wave 2 | `ext/D7-u1-normal-tissue-mutational-clocks` | `77d479f` | `3d958f5` | PR #34 merged (merge 71e8b37) | 2 | 6 full PMC OA papers + 3 abstracts reporting linear background clock (Machado 15-25 SNVs/yr; Abascal post-mitotic neurons reported against division-only U6) plus discrete AID (+1034) & cirrhosis (+1251) jumps. |
| S07 | Wave 2 | `ext/D8-autonomous-goal-loop-and-alphaevolve-r2` | `7c0749f` | `7c0749f` | PR #30 merged (merge 450b583) | 3 | Repairs F2 -> F2v2_ExcessWashout (0 neg shares); reports F4_PairedMeth cuts FIM cond 158x (2098 vs 331274, min_N=180 pwr=0.997); maps 6-family event floors (F5 needs 3000 pooled). |
| S08 | Wave 3 | `ext/D9-cbioportal-primary-vs-metastasis-and-civic` | `0d80446` | `c7bd78a` | PR #35 merged (merge b811733) | 2 | Live MSK-MET Primary (15632) vs Metastasis (10143): FGA 1.904x vs TMB 1.000x, TP53 OR 1.23, ESR1 OR 1.616, pooled trunk OR<1 paradox + CIViC GraphQL accepted tiers. |
| S09 | Wave 3 | `ext/D10-s1-targets-and-s2-site-specific-p0` | `493ef43` | `493ef43` | no pull request as of 2026-12-03 | 2 | S1 live PMC OA audit (Pirie 2013 & Park 2024 OA; Reitsma/Fry/Rothwell NO_PMC); S2 lung HR=8.43 lowers C2 floor to 500 deaths (pwr 0.842) but F2v2 vs constrelax requires >10800 lung deaths (LR=1.065@3000). |
| S10 | Wave 3 | `ext/D11-encode-chromatin-and-intact-exact-mcp` | `2c704f7` | `fb4d1e8` | PR #36 merged (merge 1764d3a) | 2 | Identifies K562 & HepG2 as triple-matched ENCODE (H3K36me3+H3K27me3+WGBS) x CellGemma CRISPR anchors (HCT116 has 0 WGBS); reports IntAct broad inflates KRAS 2.06x & EED 1.34x vs exact_id. |
| S11 | Wave 4 | `ext/D12-cellgemma-phase2-k562-hepg2-panel` | `da91f7b` | `75d5818` | PR #37 merged (merge 0e01a9d) | 3 | 45-perturbation kit, 7/7 mock-selftest PASS, 13-cell Colab/T4 NF4 notebook (r>=0.95 gate); exposes missing 6/8 antigen-presentation genes in k562/hepg2 (routed to parse+tisch) & 23/45 native controls split. |
| S12 | Wave 4 | `ext/D13-alphaevolve-r3-f6-f7-u1ab` | `0f8a9ce` | `0f8a9ce` | no pull request as of 2026-12-03 | 3 | 0-issue E0-E4 + 7/7 planted faults: archives F6_WithinStratum (FIM 192.7, min_N=120), F7b_PairedClonePanel (FIM 24439, min_N=30), U1ab (FIM 2027, min_N=20); rejects F6_Pooled (Simpson OR 0.567) & F7a (flat 0.727). |
| S13 | Wave 4 | `ext/D14-roadmap-alphaevolve-cellgemma-workflow` | `d3a0d7b` | `d3a0d7b` | no pull request as of 2026-12-03 | 4 | Formal 5-phase roadmap, 5 Goals, 4 autonomous Loops, 15 milestones PSV, 5 candidate dead ends (proposal), 7 guardrails, cross-linked to writer-reported Wave 1-4 SHAs. |
| S14 | Wave 5 | `ext/D15-f6-within-stratum-cbioportal-and-seer-s3` | `a31f7b0` | `a31f7b0` | no pull request as of 2026-12-03 | 4 | Live 25775-tumor verification: beta_FGA=+0.4289 (z=+30.27, p=2.6e-201) vs beta_TMB=-0.0082 (p=0.60); FGA wins 7/10 cancers; APC sign-reverses (0.871->1.233 MH), ARID1A & BRAF collapse to null; TCGA aneuploidy 4/6 vs TMB 0/6. |
| S15 | Wave 5 | `ext/D16-cellgemma-exvivo-calibration-and-native-controls` | `0316458` | `0316458` | PR #31 merged (merge 07ab535) | 4 | Live Open Targets 26.09 DepMap Chronos on 29/29 D12 genes (28/29 exact K562 & Hep G2): flags 4 pan-essential confounders (MYC/GAPDH/DNMT1/UHRF1), reports EZH2 non-essential (-0.012), verifies all 7/7 decoder control sources + 5/5 validator faults. |
| S16 | Wave 5 | `ext/D17-prereg-f1-u1ab-and-lean4-proof-proposals` | `078d334` | `078d334` | no pull request as of 2026-12-03 | 4 | DRAFT pre-registration proposals (not registered, owner decides) PREREG-F1-NICHE & PREREG-U1AB-CLOCK + 5 pinned-Mathlib zero-sorry Lean 4 proposal modules (35 theorems, never compiled, Tier [C] label only, 5/5 static precheck + 5/5 planted faults caught). |

A writer commit that differs from the current head means the branch received later fix commits (for example after review) before merge.

## 2. Owner-only plan for pull requests and merges (text only, no commands)

- Opening or merging pull requests, and deciding merge order, are owner decisions (protocol section 5). This file stores no `gh pr create` command.
- As of 2026-12-03 the slots without a pull request are those marked 'no pull request' in the table (S09, S12, S13, S14, S16), plus ext/D18 itself and ext/D19 to ext/D25.
- Possible reading order for the owner, as a suggestion only: infrastructure and hardening (S01, S02, S07, S13), then retrieval and database audits (S03, S05, S06, S08, S09, S10, S14), then the CellGemma track (S04, S11, S15), then AlphaEvolve round 3 and the draft proposals (S12, S16).
- Registering or running any test named in a branch (for example PREREG-F1-NICHE or PREREG-U1AB-CLOCK in S16), a Colab or GPU pilot, a Lean compile, or any ledger or slot-status change is owner-only. Nothing in this index authorises it. The 35 Lean theorems of S16 were never compiled.
- The mechanical gate for a pull request is `sim/ext_pr_check.py`; the main session decides if and when to run it.

## 3. Compare links (branch names checked to exist on origin on 2026-12-03)

- **S01** `ext/B4-unitval-hardening-and-fault-harness`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/B4-unitval-hardening-and-fault-harness
- **S02** `ext/D3-alphaevolve-f1-f5-sandbox-and-evaluation`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D3-alphaevolve-f1-f5-sandbox-and-evaluation
- **S03** `ext/D4-deepmind-genetics-epigenetics-datasets`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D4-deepmind-genetics-epigenetics-datasets
- **S04** `ext/D5-cellgemma-virtual-cell-integration`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D5-cellgemma-virtual-cell-integration
- **S05** `ext/D6-mcp-disprot-intact-cbioportal-crossval`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D6-mcp-disprot-intact-cbioportal-crossval
- **S06** `ext/D7-u1-normal-tissue-mutational-clocks`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D7-u1-normal-tissue-mutational-clocks
- **S07** `ext/D8-autonomous-goal-loop-and-alphaevolve-r2`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D8-autonomous-goal-loop-and-alphaevolve-r2
- **S08** `ext/D9-cbioportal-primary-vs-metastasis-and-civic`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D9-cbioportal-primary-vs-metastasis-and-civic
- **S09** `ext/D10-s1-targets-and-s2-site-specific-p0`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D10-s1-targets-and-s2-site-specific-p0
- **S10** `ext/D11-encode-chromatin-and-intact-exact-mcp`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D11-encode-chromatin-and-intact-exact-mcp
- **S11** `ext/D12-cellgemma-phase2-k562-hepg2-panel`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D12-cellgemma-phase2-k562-hepg2-panel
- **S12** `ext/D13-alphaevolve-r3-f6-f7-u1ab`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D13-alphaevolve-r3-f6-f7-u1ab
- **S13** `ext/D14-roadmap-alphaevolve-cellgemma-workflow`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D14-roadmap-alphaevolve-cellgemma-workflow
- **S14** `ext/D15-f6-within-stratum-cbioportal-and-seer-s3`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D15-f6-within-stratum-cbioportal-and-seer-s3
- **S15** `ext/D16-cellgemma-exvivo-calibration-and-native-controls`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D16-cellgemma-exvivo-calibration-and-native-controls
- **S16** `ext/D17-prereg-f1-u1ab-and-lean4-proof-proposals`: https://github.com/xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics/compare/main...ext/D17-prereg-f1-u1ab-and-lean4-proof-proposals

For branches already merged the compare view is empty or shows only later changes; the pull request is the record.
