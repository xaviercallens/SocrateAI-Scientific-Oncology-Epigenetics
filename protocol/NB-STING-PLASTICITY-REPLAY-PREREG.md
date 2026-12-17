# Replay of a recent article (Loop 11): ADRN/MES cell-state plasticity, DNMT1 inhibition (GSK-3484862), and cGAS-STING (diABZI) competence in neuroblastoma (2026-12-17)

*Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Committed with the frozen script before the run. Feedback read: REV-2026-12-14-07.*

## Article and data
Di Giulio S, Schirano R, Salerno D, Manfredi C, Sibilio P, ..., Thiele CJ, Veschi V, Giannini G (32 authors), *EMBO Reports* 2026 (published online 2026-12-05), "Cell state plasticity defines STING pathway competence in neuroblastoma". PMID `43143519`, `doi:10.1038/s44319-026-01001-1` (metadata and abstract read live via NCBI E-utilities PubMed XML on 2026-12-17; 100% absent from the repository prior to this commit).

Data: GEO **GSE316865** (`PRJNA1405377`, public on 2026-12-11, Illumina NovaSeq 6000 `GPL24676`, paired-end 150 bp, Salmon v1.10.1 on Ensembl GRCh38 release 109), 40 bulk RNA-seq libraries (`10` arms × `4` biological replicates) across three human neuroblastoma lines — parental `SK-N-SH` (MYCN single-copy, mixed/MES-competent), isogenic `SK-N-MYC` (stable MYCN-overexpressing derivative of `SK-N-SH`, ADRN-shifted, cultured in 200 µg/mL hygromycin B), and `LAN-1` (MYCN-amplified, ADRN):
- `S1` (`S1A–S1D`, `n = 4`): `LAN-1`, `DMSO` (15 h; backbone control)
- `S2` (`S2A–S2D`, `n = 4`): `LAN-1`, `diABZI` (10 µM compound 3, 15 h)
- `S3` (`S3A–S3D`, `n = 4`): `LAN-1`, `STING1 transfected + DMSO` (2 µg/mL pMSCV-hygro-STING, 24 h prior, then DMSO 15 h)
- `S4` (`S4A–S4D`, `n = 4`): `LAN-1`, `STING1 transfected + diABZI`
- `S5` (`S5A, S5B, S5C, S5E`, `n = 4`): `SK-N-SH`, `DMSO` (15 h)
- `S6` (`S6A, S6D, S6E, S6F`, `n = 4`): `SK-N-SH`, `diABZI` (10 µM, 15 h)
- `S7` (`S7A, S7B, S7C, S7E`, `n = 4`): `SK-N-MYC`, `DMSO` (15 h)
- `S8` (`S8A, S8B, S8C, S8E`, `n = 4`): `SK-N-MYC`, `diABZI` (10 µM, 15 h)
- `S9` (`S9A, S9B, S9C, S9E`, `n = 4`): `SK-N-MYC`, `GSK348 treated + DMSO` (0.5 µM `GSK-3484862` selective non-covalent DNMT1 inhibitor for 144 h, then DMSO 15 h)
- `S10` (`S10A, S10B, S10C, S10E`, `n = 4`): `SK-N-MYC`, `GSK348 treated + diABZI`

Pinned input files (SHA-256 verified inside the script before analysis):
- `GSE316865_raw_counts.txt.gz` (`1,633,374` bytes): `cc715017eba72fecb1e0d730b19f2b53b32b93a1654b29cf100c09a50dad8939`
- `GSE316865_series_matrix.txt.gz` (`5,214` bytes): `a10b62e8df438ba5e52e5b5e0f65da4d93599155caeb684afba6f34043c6defc`
- `hgnc_complete_set.txt` (`17,074,561` bytes, HGNC GRCh38 `status == "Approved"` & `locus_group == "protein-coding gene"`): `40c6b8be5076a51627fad2ce94a7d3b454d02eeae29a235548b1d73834bca4ea`

Frozen script: `sim/nb_sting_plasticity_replay.py` (SHA-256 `bb0421d290466d247cf01b3c629df56af3e9670089f60830056a835c7efdda55`, `--selftest` `180/180` checks covering all `10/10` claim IDs and `4/4` verdict words under `IM-03`). CPU-only (`numpy`, `scipy`), runtime < 10 s.

## What was looked at before this rule (zero outcome peeking; `IM-07` preflight)
1. **`IM-07` full-file non-empty numeric completeness check**: parsed all `62,330` Ensembl gene rows × `40` library columns (`2,493,200` integer cells; R `write.table` format with 40 header fields and 41 fields per data row) with **`0` bad/truncated/empty rows**, **`0` duplicate Ensembl IDs**, **`0` fractional cells**, **`0` negative cells**, and `0` Ensembl version suffixes.
2. **Sample-label bijection**: parsed all `40` `!Sample_description` (`Library name: S*`) entries in `GSE316865_series_matrix.txt.gz` and verified exact 1:1 identity and column order with the 40 header names of `GSE316865_raw_counts.txt.gz`.
3. **HGNC gene-index & label-blind depth check**: `19,205 / 19,258` HGNC-approved protein-coding genes are present in `GSE316865` (`94.86%–97.71%` of total counts; total library size `17,743,910`–`27,261,938`, median `20,901,178`; `13,231` protein-coding genes with pooled 40-sample `mean CPM >= 1.0`; `17,793` with `sum(count) > 0`). All `96` pre-fixed panel and descriptive symbols map uniquely to HGNC protein-coding Ensembl IDs inside `GSE316865`.
4. **Label-blind zero-count disclosure**: exactly `1` of the `96` target symbols (`SYCP1`, in `CTA_DEMETH_8`) has `0` total counts across all `40` samples. It is retained unmodified in `CTA_DEMETH_8` (and matched to 200 distinct zero-count protein-coding genes in the null), while `CTA_DEMETH_7` (excluding `SYCP1`) is reported alongside as a secondary readout.
5. **Zero peeking into target contrasts**: no gene's expression value, fold change, t-statistic, or arm-level mean was printed or inspected for any cell line, `diABZI`, `STING1` transfection, or `GSK-3484862` arm before this commit.

## Claims tested (paper's abstract + GEO design + cross-loop OncoGraph bridges)
- **R0a (Construct manipulation checks)**: `STING1` transfection upregulates `STING1` in `S3 (LAN-1 STING+ DMSO)` vs `S1 (LAN-1 STING- DMSO)`, and stable `MYCN` overexpression upregulates `MYCN` in isogenic `S7 (SK-N-MYC DMSO)` vs parental `S5 (SK-N-SH DMSO)`.
- **R0b (Baseline ADRN/MES cell-state separation, DMSO)**: using the externally defined 20-gene `MES_MINUS_ADRN_20` directional composite (van Groningen *et al.*, *Nat Genet* 2017 core TFs/markers), `S5 (SK-N-SH)` is shifted toward MES relative to both `S1 (LAN-1)` and isogenic `S7 (SK-N-MYC)`.
- **R0c (`GSK-3484862` pharmacodynamic control, `S9` vs `S7`)**: 144 h `0.5 µM` DNMT1 inhibitor treatment induces methylation-silenced germline/cancer-testis antigens (`CTA_DEMETH_8`) in `SK-N-MYC`.
- **R1 (Baseline proximal `cGAS-STING` repression in ADRN vs MES — abstract claim 1)**: *"upstream components of the STING pathway (cGAS and STING) are very poorly expressed in ADRN cells, whereas STING, and occasionally also cGAS, are expressed in MES cells."* Tested in DMSO: `S5 (SK-N-SH)` minus `S1 (LAN-1)` and `S5 (SK-N-SH)` minus `S7 (SK-N-MYC)` for `STING1` and `PROXIMAL_STING_2` (`CGAS`, `STING1`), with `CGAS` reported individually.
- **R2 (MES-competent `diABZI` response vs ADRN refractoriness — abstract claim 3)**: *"the MES state uniquely retains STING competence, mounting robust type I interferon and pro-inflammatory responses."* Tested on `ISG_IFN_12` in `S6 - S5` (`SK-N-SH`) and the two `2×2` interactions `(S6 - S5) - (S2 - S1)` (vs `LAN-1`) and `(S6 - S5) - (S8 - S7)` (vs isogenic `SK-N-MYC`), plus margin over `HK_NEG_10` and `WRONG_OBJECT_10`.
- **R3 (ADRN refractoriness despite enforced `STING1` expression — abstract claim 2)**: *"ADRN cells remain refractory to STING agonists even after enforced STING expression, indicating broader pathway dysfunction."* Tested on `ISG_IFN_12` in `S4 - S3` (`LAN-1 STING+ diABZI - DMSO`) vs `S6 - S5` (`SK-N-SH`), gated on `R0a` confirming `STING1` overexpression (also reporting tonic transfection shift `S3 - S1` and total `S4 - S1` to expose any plasmid/Lipofectamine baseline ceiling).
- **R4a (`GSK-3484862` baseline `STING1` derepression, `S9 - S7`)**: whether DNMT1 inhibition re-expresses `STING1` in `SK-N-MYC` without `diABZI` (also reporting `CGAS`, `PROXIMAL_STING_2`, `MES_MINUS_ADRN_20`, and basal `ISG_IFN_12` viral mimicry).
- **R4b (`GSK-3484862` sensitization of `diABZI` response, `(S10 - S9) - (S8 - S7)`)**: whether DNMT1 inhibitor pretreatment produces a positive interaction with `diABZI` on `ISG_IFN_12` in `SK-N-MYC` beyond basal viral mimicry `S9 - S7`.
- **R5 (Cross-loop OncoGraph bridge — MHC-I antigen presentation `MHCI_APM_6`)**: bridging the repository's Loops 4/8/9 `B2M`/MHC-I axis — whether `diABZI` induces `MHCI_APM_6` in `S6 - S5` with positive interactions over `LAN-1` and `SK-N-MYC`.
- **R6 (Cross-loop OncoGraph transfer — frozen `STROMA_6` in pure tumor cells with zero CAFs)**: bridging Loops 7–10 (`POSTN, FAP, COL1A1, COL3A1, FN1, VIM`) — whether `STROMA_6` tracks the tumor-intrinsic MES state (`S5 > S1` and `S5 > S7` in DMSO) in pure neuroblastoma cultures without fibroblasts.

Not replayed: Western blots (p-TBK1, p-IRF3, p-STAT1), bisulfite/methylation sequencing of `CGAS`/`STING1` promoters, NK-cell co-culture killing assays, PDX chemotherapy (`NSG` mice), primary human neuroblastoma cohorts, and full-panel cell-line qPCR screens (not deposited in `GSE316865`).

## Fixed gene panels (all HGNC protein-coding; exact ENSG IDs pinned in script)
- `PROXIMAL_STING_2`: `CGAS, STING1`
- `ADRN_CORE_10`: `PHOX2A, PHOX2B, HAND2, GATA3, ISL1, TBX2, ASCL1, DBH, TH, DLK1`
- `MES_CORE_10`: `PRRX1, YAP1, WWTR1, SNAI2, FOSL1, FOSL2, NOTCH2, NOTCH3, SMAD3, CD44`
- `MES_MINUS_ADRN_20`: `mean(MES_CORE_10) - mean(ADRN_CORE_10)`
- `ISG_IFN_12` (primary STING/IFN readout): `IFNB1, CCL5, CXCL10, ISG15, IFIT1, IFIT2, IFIT3, MX1, MX2, OAS1, OAS2, RSAD2`
- `STING_IFN_CORE_4` (locked secondary, paper Fig. 2D): `IFNB1, CCL5, CXCL10, ISG15`
- `MHCI_APM_6`: `B2M, HLA-A, HLA-B, HLA-C, TAP1, PSMB9`
- `STROMA_6` (frozen Loops 7–10 panel): `POSTN, FAP, COL1A1, COL3A1, FN1, VIM`
- `CTA_DEMETH_8`: `DAZL, DDX4, MAEL, SYCP1, MAGEA1, MAGEA3, MAGEA4, CTAG1B` (`CTA_DEMETH_7` drops zero-count `SYCP1`, secondary)
- `HK_NEG_10` (expressed housekeeping negative control, Eisenberg & Levanon 2013): `CHMP2A, EMC7, GPI, PSMB2, PSMB4, RAB7A, REEP5, SNRPD3, VCP, VPS29`
- `WRONG_OBJECT_10` (off-target tissue negative control): `HBB, HBA1, INS, ALB, MYH7, TNNT2, RHO, AQP2, SFTPC, KLK3`
- Descriptive single genes also logged: `MYCN, TBK1, IRF3, TREX1, ENPP1, NT5E, DNMT1, UHRF1, DNMT3A, DNMT3B, STAT1, STAT2, IRF7, IFNL1, NFKBIA, IL6, CXCL8, CD274, CD40, HLA-DRA, TAP2, PSMB8`.

## Definitions and three mandatory rivals (fixed)
- **Normalization**: `CPM = count / (total_library_count / 1e6)` over all `62,330` rows; `y = log2(CPM + 1)`.
- **Empirical-Bayes moderated t-test** (4 vs 4, `df_resid = 6`, `d0 = 4.0`, total `df = 10`): prior `s0^2 = median(s_p^2 > 0)` over the `13,231` protein-coding genes with pooled `mean CPM >= 1.0`. BH FDR `mod_q` for single-gene targets is computed over all `17,793` nonzero protein-coding genes (so inducible/silenced genes are never dropped and the BH denominator is conservative); transcriptome-wide DEG counts are reported over the `13,231` `mean CPM >= 1.0` universe (`q < 0.05` at `|log2FC| > 1.0` and `> 0.5`).
- **Rival 1 — Exact sample-label permutation**: for 4v4 pairwise contrasts, all `C(8, 4) = 70` exact partitions (`p_exact_floor = 1/70 = 0.014286 < 0.05`); for `2×2` interaction contrasts `(A1 - A0) - (B1 - B0)`, all `C(8, 4) × C(8, 4) = 4,900` exact within-stratum partitions (`p_exact_floor = 1/4900 = 0.000204`).
- **Rival 2 — Expression-matched random panels (`B = 2,000`, `seed = 20261217`)**: for each gene in a panel, draw without replacement across positions from the `200` nearest non-target HGNC protein-coding genes in **label-blind pooled 40-sample `mean log2(CPM + 1)`** (deterministic tie-break). One-sided `p_panel = (1 + count(null >= obs)) / 2001` (`p_panel_floor = 0.000500`), plus `random_share = null_mean / obs`.
- **Rival 3 — Negative controls & genome-wide baseline**: identical contrast evaluated on `HK_NEG_10`, `WRONG_OBJECT_10`, and the genome-wide `mean CPM >= 1.0` mean/median shift, plus `2,000`-draw stratified bootstrap 95% CIs.

## Decision rules (fixed before the run)
- **R0a**: `CONFIRMED` if `STING1(S3-S1) >= +2.0` (`mod_q < 0.05, p_exact < 0.05`) AND `MYCN(S7-S5) >= +1.5` (`mod_q < 0.05, p_exact < 0.05`); `REFUTED` if either `<= 0`; else `NOT CONFIRMED`.
- **R0b**: `CONFIRMED` if `MES_MINUS_ADRN_20 >= +0.50` (`p_exact < 0.05, p_panel < 0.05`) in both `S5-S1` and `S5-S7`; `REFUTED` if either `<= 0`; else `NOT CONFIRMED`.
- **R0c**: `CONFIRMED` if `CTA_DEMETH_8(S9-S7) >= +0.50` (`p_exact < 0.05, p_panel < 0.05`); `REFUTED` if `<= 0`; else `NOT CONFIRMED`.
- **R1**: `CONFIRMED` if in both `S5-S1` and `S5-S7`, `STING1 >= +1.00` (`mod_q < 0.05, p_exact < 0.05`) AND `PROXIMAL_STING_2 >= +0.50` (`p_exact < 0.05`); `REFUTED` if `STING1 <= 0` in either; else `NOT CONFIRMED` (`p_panel` also reported descriptively).
- **R2**: `CONFIRMED` if `ISG_IFN_12` satisfies `S6-S5 >= +1.00` (`p_exact < 0.05, p_panel < 0.05`), `(S6-S5)-(S2-S1) >= +0.75` (`p_exact < 0.05, p_panel < 0.05`), `(S6-S5)-(S8-S7) >= +0.75` (`p_exact < 0.05, p_panel < 0.05`), AND margins `S6-S5 - |HK_NEG_10| >= +0.75` and `S6-S5 - |WRONG_OBJECT_10| >= +0.75`; `REFUTED` if `S6-S5 <= 0` or either interaction `<= 0`; else `NOT CONFIRMED`.
- **R3**: `INCONCLUSIVE` if `R0a` `STING1` check fails or `ISG_IFN_12(S6-S5) <= 0`. `CONFIRMED` (strict refractoriness) if `ISG_IFN_12(S4-S3) < +0.50` AND `(S6-S5)-(S4-S3) >= +0.75` (`p_exact < 0.05, p_panel < 0.05`). `REFUTED` (robust rescue) if `ISG_IFN_12(S4-S3) >= +1.00` (`p_exact < 0.05, p_panel < 0.05`) AND `(S4-S3)/(S6-S5) >= 0.50`. Else `NOT CONFIRMED` (partial/attenuated rescue).
- **R4a**: `CONFIRMED` if `STING1(S9-S7) >= +1.00` (`mod_q < 0.05, p_exact < 0.05`); `REFUTED` if `<= 0` and `R0c == CONFIRMED` (`INCONCLUSIVE` if `<= 0` and `R0c != CONFIRMED`); else `NOT CONFIRMED`.
- **R4b**: `CONFIRMED` if `ISG_IFN_12` `(S10-S9)-(S8-S7) >= +0.50` (`p_exact < 0.05, p_panel < 0.05`) AND `S10-S9 >= +0.50`; `REFUTED` if interaction `<= 0` and `R0c == CONFIRMED` (`INCONCLUSIVE` if `<= 0` and `R0c != CONFIRMED`); else `NOT CONFIRMED`.
- **R5**: `CONFIRMED` if `MHCI_APM_6` satisfies `S6-S5 >= +0.50` (`p_exact < 0.05, p_panel < 0.05`) AND both interactions `(S6-S5)-(S2-S1) > 0` and `(S6-S5)-(S8-S7) > 0` (`p_exact < 0.05, p_panel < 0.05`); `REFUTED` if `S6-S5 <= 0`; else `NOT CONFIRMED`.
- **R6**: `CONFIRMED` if `STROMA_6 >= +0.50` (`p_exact < 0.05, p_panel < 0.05`) in both `S5-S1` and `S5-S7`; `REFUTED` if `<= 0` in either; else `NOT CONFIRMED`.

## Pre-run feasibility (`IM-01` / `LL-44`) and control ceiling (`IM-02` / `LL-45`)
Measured strictly on `54` canonical within-arm balanced `2+2 vs 2+2` splits across the 12 untreated DMSO samples (`18` splits each of `S1+S5`, `S1+S7`, `S5+S7` — mathematically orthogonal to every cell-line and treatment effect; `B = 500` matched panels):
- **Transcriptome-wide DEG null ceiling**: `mean = 0.00`, `max = 0` DEGs at both `|log2FC| > 1.0` and `|log2FC| > 0.5` (`q < 0.05`).
- **Panel null false-positive rate (`plant = 0.00`) and above-threshold power (`plant = thr + 0.25`)**:
  - `ISG_IFN_12` (`thr = 1.00`): `plant = 0.00` mean `-0.0004` (SD `0.0217`), pass `0.000`; `plant = 1.25` pass `1.000`.
  - `MHCI_APM_6` (`thr = 0.50`): `plant = 0.00` mean `-0.0069` (SD `0.0220`), pass `0.000`; `plant = 0.75` pass `1.000`.
  - `STROMA_6` (`thr = 0.50`): `plant = 0.00` mean `+0.0037` (SD `0.0251`), pass `0.000`; `plant = 0.75` pass `1.000`.
  - `CTA_DEMETH_8` (`thr = 0.50`): `plant = 0.00` mean `+0.0021` (SD `0.0150`), pass `0.000`; `plant = 0.75` pass `1.000`.
  - `MES_MINUS_ADRN_20` (`thr = 0.50`): `plant = 0.00` mean `+0.0052` (SD `0.0299`), pass `0.000`; `plant = 0.75` pass `1.000`.

## Reading written in advance
Three human neuroblastoma cell lines (`n = 4/arm`), bulk mRNA only, in vitro perturbation; zero clinical or therapeutic claim. `CONFIRMED` on R1–R2 verifies baseline ADRN repression of `STING1` and MES-selective `diABZI` ISG induction against exact permutations, 2,000 expression-matched protein-coding panels, and two negative-control panels. `R3` distinguishes strict ADRN refractoriness from partial/full rescue after enforced `STING1` overexpression (including any tonic transfection ceiling `S3 - S1`). `R4a`–`R4b` separate pharmacological DNMT1-inhibition (`GSK-3484862`) basal derepression/viral mimicry from genuine synergistic `diABZI` sensitization. `R5`–`R6` test whether Loop 4–10 `OncoGraph` axes (`MHCI_APM_6`, `STROMA_6`) transfer into pure tumor cells in a new pediatric malignancy. One run, one analysis.

## Command
`uv run --project aureliadb python -I -B sim/nb_sting_plasticity_replay.py --run DATA_DIR --out results/nb_sting_plasticity_replay_20261217_result.json`
