# Replay of a recent article (Loop 4): MHC-I antigen-presentation loss, Wnt divergence, and cICB CD8+ T-cell licensing in MMRd colorectal cancer (2026-12-14)

*Written 2026-12-14 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Article and data
Requesens M, Gneo L, Tomasevic T, van Rooij N, Plat A, et al., *EMBO Molecular Medicine* 2026 (Dec 2026), "CD4+ T cell-licensed CD8+ T cells are required for immunotherapy response in MHC-I negative MMRd cancer". PMID `42934339`, `PMC13845092`, `doi:10.1038/s44321-026-00538-x` (identifiers and full text read live via NCBI E-utilities PMC XML on 2026-12-14).

Data: GEO **GSE330748** (two input files pinned by SHA-256 inside the script):
- `GSE330748_gene_counts.tsv.gz` (4.1 MB, sha256 `fd593cbb52deefad4cc64d593120e1f13c08a23487e56c027b4e0f9af447c878`, `54,035` genes × `28` murine RNA-seq libraries)
- `GSE330748_series_matrix.txt.gz` (sha256 `809299b2c1fbe25bc23eb4e53d1629e687b37e140b04fc366864dc77f84af26e`, exact `28/28` GSM-to-column annotation):
  - **GEMM MMRd (`Apc:Het | Mlh1:Hom`, 5 mice)**: `5` Normal Intestine (`MGWX171d_N, BTFM121a_N, BTFM124c_NI, MGWW123a_N, MGWX113a_N`) + `7` Intestinal Polyps/Tumours (`MGWX171d_P, MGWX171d2_P, BTFM121a_P, BTFM124c_P, MGWW123a_P, MGWX113a_P, MGWX113a2_P`)
  - **GEMM MMRp (`Apc:Het | Mlh1:WT`, 4 mice)**: `4` Normal Intestine (`MGWX181f_N, MGWW102b_N, MGWW105g_N, MGWX111g_N`) + `4` Intestinal Polyps (`MGWX181f_P, MGWW102b_P, MGWW105g_P, MGWX111g_P`)
  - **Syngeneic CT26 `Mlh1 KO B2m KO` (`MHC-IKO`, 8 mice)**: `4` `aPD1/aCTLA-4` cICB (`Tumor_146, Tumor_147, Tumor_152, Tumor_154`) vs `4` Isotype CTRL (`Tumor_148, tumor_155, Tumor_156, Tumor_157`)

CPU-only (`numpy`, `scipy`), run time < 20 s.

## What was looked at before this rule (including `IM-07` full-file completeness preflight)
1. **`IM-07` full-file non-empty numeric completeness check**: parsed all `54,035` rows × `28` numeric columns (`cols[4:]`) with **`0` bad/truncated/empty rows** before writing this rule.
2. Only GEO series-matrix sample labels (`28/28` exact match), target gene symbol presence (`Trdc, Trgc1, Trgc2, Trgc4` confirmed as mouse γδ-TCR symbols), and a **normal-intestine-only** (`9` normal samples; zero polyp, tumour, or cICB counts read!) feasibility & ceiling pilot. **No polyp, tumour, or cICB expression value or contrast was read or computed before this commit.**
3. Known before the run from normal-only inspection:
   - `15,924` genes are expressed in normal intestine (mean CPM ≥ 1.0).
   - Both the 8-gene MHC-I panel and 9-gene Wnt panel show strong co-expression across normal intestine samples (`panel_p < 0.05` alone = `31.2%` and `37.6%` under null splits!), confirming again why **conjunction** with exact sample-label permutation (`4.8%` null rate) is mandatory (`IM-02`).
   - Across `9` normal samples, between-mouse SD is large (`0.51` MHC-I, `0.84` Wnt), so unpaired `4 vs 5` power at `1.0 log2FC` is `< 0.80` (`0.40` / `0.27`); therefore non-significant unpaired GEMM contrasts cannot be called `REFUTED` unless power ≥ 0.80 (they yield `INCONCLUSIVE` or `NOT CONFIRMED`, `IM-01` / `LL-44`), and R2b uses **mouse-paired** `lesion - normal` deltas (`n = 4` MMRp vs `n = 5` MMRd mice, averaging the two lesions per mouse for mice `MGWX171d` and `MGWX113a` so each mouse is one independent exchangeability unit!).

## Claims (the paper's own words, with their place)
- **R0 (`Mlh1` deletion check, Fig. 1B)**: "Analysis of morphologically normal intestine confirmed that `Mlh1` deletion reduced `Mlh1` mRNA and protein levels." Tested on `5` MMRd vs `4` MMRp normal intestine samples (`C(9,5) = 126`, `p_floor = 0.00794`).
- **R1a & R1b (Antigen processing & MHC-I downregulation in MMRd and MMRp lesions vs normal intestine, Fig. 1E–F, Fig. 2A)**: "Enrichment analysis of bulk RNAseq data revealed that antigen processing and presentation were among the most significantly downregulated biological processes in both MMRp and MMRd tumors compared to normal intestine (Fig. 2A)." Tested via the canonical 8-gene MHC-I antigen-presentation composite (`B2m, H2-K1, H2-D1, Tap1, Tap2, Psmb8, Psmb9, Nlrc5`; `C = mean(normal) - mean(lesion)` > 0) in MMRd (`R1a`, `C(12,7) = 792`, `p_floor = 0.00126`) and MMRp (`R1b`, `C(8,4) = 70`, `p_floor = 0.0143`), plus mouse-paired lesion-minus-normal summaries.
- **R2a & R2b (Wnt pathway upregulation in MMRp but not MMRd, Fig. 2A)**: "Interestingly, while MMRp tumors also showed significant upregulation of Wnt pathway genes and enrichment of Wnt gene sets, MMRd tumors did not (Fig. 2A)." Tested via the canonical 9-gene intestinal Wnt composite (`Axin2, Lgr5, Myc, Ccnd1, Lef1, Tcf7, Ascl2, Nkd1, Sp5`) in MMRp polyps vs normals (`R2a`, `C(8,4) = 70`) and direct mouse-paired differential activation `delta_MMRp - delta_MMRd` (`R2b`, `n = 4` vs `5` mice, `C(9,4) = 126`, `p_floor = 0.00794`).
- **R3a (cICB cytotoxic CD8+ T-cell surge & `Cd8 > Cd4` hierarchy in CT26 `MHC-IKO` tumours, Fig. 4G–H)**: "Comparison of bulk RNAseq from cICB-treated MMRd MHC-IKO tumors with isotype or vehicle (PBS) controls revealed CD8 cytotoxic T cell markers `Cd8a` and `Cd8b1` were among the most significantly upregulated genes (`log2 fold-change (FC) = 5.0`, `Padj = 9.74e-29` and `Log2FC = 5.43`, `Padj = 6.84e-25` respectively). `Cd4` upregulation was more modest (`Log2FC = 2.53`, `Padj = 1.70e-08`)." Tested on `4` cICB vs `4` Isotype CT26 `MHC-IKO` tumours (`C(8,4) = 70`, `p_floor = 0.0143`) via the 6-gene cytotoxic T-cell composite (`Cd8a, Cd8b1, Gzmb, Prf1, Ifng, Cd3e`) AND explicit hierarchy `min(log2FC_Cd8a, log2FC_Cd8b1) > log2FC_Cd4 > +0.50`.
- **R3b (γδ-TCR genes similar between cICB and Isotype in CT26 `MHC-IKO` tumours, Fig. 4G–H)**: "and expression of genes encoding γδ T cell receptors was similar between groups." Tested on the 4-gene γδ-TCR composite (`Trdc, Trgc1, Trgc2, Trgc4`).

Not replayed: IHC / QuPath histology, flow cytometry / spectral cytometry, CD4/CD8/γδ in vivo depletion and CD40 agonism survival curves, SMARTseq2 sorted-CD8+ mini-bulk (`GSE333300`), and `BrafV600E` / `Apcmin` GEMMs (not in `GSE330748`).

## Definitions & decision rule (fixed before the run)
- Normalization: `y = log2(CPM + 1)` across `54,035` genes (unique symbol resolved by highest normal-intestine mean; matched-panel universe = normal-expressed non-target genes for R1/R2, and CT26-expressed [mean CPM ≥ 1 across the 8 CT26 tumours] non-target genes for R3).
- Dual-null controls (`seed = 20261214`): exact sample-label permutation (`C(12,7)=792`, `C(8,4)=70`, `C(9,4)=126`, `C(9,5)=126`) AND `2,000` expression-matched random panels (`p_floor = 0.000500`).
- **R0**: `CONFIRMED` if `log2FC(Mlh1) <= -0.50` AND exact one-sided `p_exact < 0.05`; `REFUTED` if `log2FC(Mlh1) >= 0.0`; else `NOT CONFIRMED`.
- **R1a, R1b, R2a**: `CONFIRMED` if `composite >= +0.50` AND `p_exact < 0.05` AND `p_panel < 0.05`; `REFUTED` if `composite <= 0.0` AND planted power ≥ 0.80 (`INCONCLUSIVE` if `composite <= 0.0` and power < 0.80); else `NOT CONFIRMED`.
- **R2b (mouse-paired Wnt `MMRp - MMRd`)**: `CONFIRMED` if `delta_diff >= +0.50` AND exact `C(9,4)` `p_exact < 0.05` AND `p_panel < 0.05`; `REFUTED` if `delta_diff <= 0.0` AND power ≥ 0.80 (else `INCONCLUSIVE` if `<= 0.0`); else `NOT CONFIRMED`.
- **R3a (cICB CD8 surge & `Cd8 > Cd4`)**: `CONFIRMED` if 6-gene CD8 composite `>= +1.50` AND exact `C(8,4)` `p_exact < 0.05` AND `p_panel < 0.05` AND `min(log2FC_Cd8a, log2FC_Cd8b1) > log2FC_Cd4 > 0.50`; `REFUTED` if 6-gene CD8 composite `<= 0.0`; else `NOT CONFIRMED`.
- **R3b (γδ-TCR unchanged)**: `CONFIRMED` if `|gd_composite| < 1.00` AND two-sided exact `C(8,4)` `p_exact >= 0.05` AND `|gd_composite| < log2FC_Cd4`; `REFUTED` if `|gd_composite| >= 1.50` AND two-sided `p_exact < 0.05`; else `NOT CONFIRMED`.

## Reading written in advance
`CONFIRMED` on R1a–R3b confirms from the authors' deposited bulk RNA-seq counts (`GSE330748`) that GEMM intestinal lesions suppress MHC-I antigen presentation, MMRp polyps selectively activate Wnt, and anti-PD1 + anti-CTLA4 cICB drives massive CD8+ (exceeding CD4+, without γδ-TCR surge) transcriptional infiltration even inside MHC-I-deficient (`B2m`-KO) MMRd tumours. Preclinical mouse models only; zero clinical claims. One run, one analysis.

## Command
`uv run --project aureliadb python -I -B sim/mmrd_mhci_cicb_crc_replay.py --run DATA_DIR --out results/mmrd_mhci_cicb_crc_replay_20261214_result.json`
