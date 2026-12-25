# Pre-Registration — Loop 21: Factorial Multi-HDACi Epigenetic-Immunomodulation Audit (`GSE330106`, Pitts, Celades, Schlom & Donahue, *Molecular Oncology*, Nov 2026)

*Locked in git prior to computing any gene-level or drug-arm statistics. Research audit only; zero clinical, diagnostic, prognostic, or therapeutic claims.*

## 1. Article & Public Dataset Provenance
- **Article**: Pitts SC, Celades C, Toney NJ, Lynch MT, McMyn NF, ..., Schlom J, Donahue RN (Center for Immuno-Oncology, National Cancer Institute / NIH), *"Immune potentiating effects of the HDAC inhibitor Zabadinostat on human immune and tumor cells"*, ***Molecular Oncology***, **16 November 2026** (`PMID: 43040962`, `PMC13774782`, `doi: 10.1002/1878-0261.70358`).
- **Dataset**: **`GSE330106`** (`0` prior hits on `origin/main`; `144` paired bulk RNA-seq libraries on `GPL24676`, `60,719` GENCODE rows -> `59,471` unique HGNC symbols after summing duplicate-symbol expected counts):
  - **Human Immune Compartment (`84` libraries)**: `7` healthy PBMC donors (`HD1..HD7`) × `12` conditions.
  - **Human Solid Tumor Compartment (`60` libraries)**: `5` solid tumor cell lines (`TU1..TU5`, corresponding to `SiHa`, `CaSki`, `HCT116`, `WiDr`, `SW480` per Methods) × `12` conditions.
  - **12 Completely Balanced Conditions per Donor / Cell Line**:
    - `4` Zero-Drug Controls (`48` libraries): `No_Tr` (Untreated), `D_120`, `D_125`, `D_133` (DMSO vehicle controls).
    - `8` Epigenetic Drug Arms (`96` libraries, Low & High doses): **Zabadinostat** (`Z_Lo`, `Z_Hi`; class I HDACi, `200 / 400 nM`), **Entinostat** (`E_Lo`, `E_Hi`; class I HDACi), **Vorinostat** (`V_Lo`, `V_Hi`; pan-HDACi, `1.5 / 3 μM` — exact drug audited in Loop 13 `GSE343570` RCT), **Panobinostat** (`P_Lo`, `P_Hi`; pan-HDACi, `11 / 22 ng/mL`).
- **SHA-256 Pinned GEO Artifacts**:
  - `GSE330106_ccbr1349_rsem_expected_counts.tsv.gz`: `733c15cf830c7a2cc5da8aa4cd511ddccdcd1671b3f916ca50c547ac0e9b9269`
  - `GSE330106_series_matrix.txt.gz`: `9be678c5a687eae1ce54421e9969db1c8f4691528fde292e8a2e2dfa2028f472`

## 2. Scientific Motivation & Cross-Study AureliaDB Link
1. **Resolving the Loop 13 Vorinostat RCT paradox (`GSE343570`)**: In Loop 13, adding vorinostat to pembrolizumab in NSCLC failed to lift bulk tumor `ISG_IFN_12` or `CYT_8`. `GSE330106` exposes all 4 clinical HDACis head-to-head in identical human PBMC donors and solid tumor lines, allowing exact separation of **immune-cell vs tumor-cell** transcriptional responses and **class-wide vs drug-specific** effects.
2. **Guarding against pan-chromatin HDACi inflation**: Class I and pan-HDACis hyperacetylate histones (`H3K9ac/H3K27ac`), shifting large fractions of the transcriptome. Standard unadjusted `P <= 0.05` DEG calls and GSEA without expression-decile random-panel controls (`Venet` null) can mistake broad chromatin derepression for targeted immune pathway activation.
3. **Head-to-head audit of the authors' "unique activity" claim**: While `PMC13774782` reported RNA-seq figures only for Zabadinostat (`Z_Hi`), all 4 HDACis (`Z, E, V, P`) at 2 doses were deposited in `GSE330106`.

## 3. Preprocessing, Exact Inference & Locked Gene Panels
- **Primary matrix**: Collapse duplicate HGNC symbols by summing RSEM expected counts (`59,471` symbols); transform via plain **`log2(CPM + 1)`** (no cross-sample leakage). Sensitivity in `H9` adds **TMM `log2(CPM + 1)`** and **Quantile-normalized `log2(CPM + 1)`** (mirroring the authors' NIDAP pipeline).
- **Active gene universe**: Genes with `mean log2(CPM + 1) >= 1.0` within the tested compartment (`PBMC` or `Tumor`), partitioned into `10` expression deciles for strictly without-replacement random-panel matching (`B_panel = 2,000`, excluding target panel genes).
- **Primary paired vehicle baseline**: Within each biological unit (`HD1..HD7`, `TU1..TU5`), `DMSO_POOL = mean(D_120, D_125, D_133)` in `log2(CPM + 1)` space (reduces vehicle variance 3× and avoids arbitrary dilution choice; tested against every individual DMSO and `No_Tr` in `H9`).
- **Exact paired sign-flip inference (zero Monte Carlo noise)**:
  - `PBMC` (`n = 7` donors): complete exact enumeration of all `2^7 = 128` paired sign flips (`min p_sign_1s = 1/128 = 0.0078125`).
  - `Tumor` (`n = 5` cell lines): complete exact enumeration of all `2^5 = 32` paired sign flips (`min p_sign_1s = 1/32 = 0.03125`, requiring `5/5` concordance to pass `<= 0.05`), supplemented by exact `p_panel` (`B_panel = 2,000`, resolution `0.0005`) and paired Student's `t` (df=4).
- **Locked Gene Panels (100% present in `GSE330106`)**:
  - `HDAC_PD_5`: `CDKN1A, H1-2, GADD45A, DHRS2, JUN`
  - `MHCI_APM_6` (AureliaDB core): `HLA-A, HLA-B, HLA-C, B2M, TAP1, TAP2`
  - `MHCII_5`: `HLA-DRA, HLA-DRB1, HLA-DPA1, HLA-DPB1, CD74`
  - `TUMOR_IMM_VIS_6` (Pitts et al. abstract/Fig. 6): `CD274, FAS, ICAM1, HLA-A, HLA-B, B2M`
  - `EMT_EPI_5`: `CDH1, EPCAM, KRT18, JUP, OCLN` | `EMT_MES_6`: `VIM, FN1, CDH2, ZEB1, SNAI1, SNAI2` | `EMT_REVERT_DIFF = EMT_EPI_5 - EMT_MES_6`
  - `TREG_SUPP_6` (Pitts et al. Fig. 5): `FOXP3, IL2RA, CTLA4, TIGIT, IKZF2, TNFRSF18`
  - `T_STEM_7` (Pitts et al. Fig. 7): `TCF7, LEF1, CCR7, SELL, IL7R, BCL2, TCF7L2`
  - `CYT_8` (AureliaDB core): `CD8A, CD8B, GZMA, GZMB, PRF1, IFNG, NKG7, CD3E`
  - `NK_ACT_6` (Pitts et al. Fig. 1/3): `KLRK1, NCR1, GNLY, KLRD1, FCGR3A, NCAM1`
  - `ISG_IFN_12` (AureliaDB core): `IFIT1, IFIT2, IFIT3, ISG15, MX1, MX2, OAS1, OAS2, STAT1, IRF7, CXCL9, CXCL10`
  - `PROLIF_10` (AureliaDB core): `MKI67, TOP2A, CDK1, CCNB1, CCNB2, BIRC5, AURKA, AURKB, E2F1, MCM2`
  - `TLS_CXCL13_6` (AureliaDB core): `CXCL13, MS4A1, CD79A, LAMP3, CCR7, SELL`
  - `WNT_9` (AureliaDB core): `AXIN2, MYC, CCND1, LEF1, LGR5, NKD1, ASCL2, RNF43, ZNRF3`
  - Single-gene comparators (exact decile tail rank without replacement): `CDKN1A, B2M, CD274, FAS, ICAM1, FOXP3, IKZF2, TCF7L2, BCL2A1, KLRK1, IFNG`.

## 4. Ten Pre-Registered Hypotheses (`H1–H10`) & Kill Criteria

| ID | Contrast & Compartment | Pre-Registered Confirmation Rule | Refutation Rule |
|---|---|---|---|
| **H1** | `Z_Hi - DMSO_POOL` pharmacodynamic positive control (`HDAC_PD_5`) + global drift audit | `PBMC` `Δ > 0` (`p_sign <= 0.05` & `p_panel <= 0.05`) **AND** `Tumor` `Δ > 0` (`p_sign <= 0.05` & `p_panel <= 0.05`) | Opposite significant (`Δ < 0`, `p_sign_opp <= 0.05` & `p_panel_opp <= 0.05`) in either compartment |
| **H2** | `Z_Hi - DMSO_POOL` PBMC Treg suppression (`TREG_SUPP_6`, `n=7`) | `Δ < 0`, exact `p_sign <= 0.05` **AND** `p_panel <= 0.05` | `Δ > 0`, `p_sign_opp <= 0.05` & `p_panel_opp <= 0.05` |
| **H3** | `Z_Hi - DMSO_POOL` PBMC T-cell stemness (`T_STEM_7`) + effector/NK activation (`CYT_8` or `NK_ACT_6`, `n=7`) | `T_STEM_7` (`Δ > 0`, `p_sign <= 0.025`, `p_panel <= 0.025`) **AND** at least one of `{CYT_8, NK_ACT_6}` (`Δ > 0`, `p_sign <= 0.025`, `p_panel <= 0.025`) | Both `T_STEM_7` and `{CYT_8, NK_ACT_6}` significantly suppressed in opposite direction |
| **H4** | `Z_Hi - DMSO_POOL` Tumor antigen visibility (`MHCI_APM_6`, `TUMOR_IMM_VIS_6`) & EMT reversion (`EMT_REVERT_DIFF`, `n=5`) | `MHCI_APM_6` (`Δ > 0`, exact `p_sign <= 0.05` [5/5], `p_panel <= 0.025`) **AND** at least one of `{TUMOR_IMM_VIS_6, EMT_REVERT_DIFF}` (`Δ > 0`, `p_sign <= 0.05`, `p_panel <= 0.025`) | `MHCI_APM_6` significantly suppressed (`Δ < 0`, `p_sign_opp <= 0.05`, `p_panel_opp <= 0.025`) |
| **H5** | Loop 13 Vorinostat paradox: PBMC `ISG_IFN_12` suppression under BOTH `Z_Hi` and `V_Hi` (`n=7`) | `ISG_IFN_12` `Δ < 0` (`p_sign <= 0.025` & `p_panel <= 0.025`) in **BOTH** `Z_Hi - DMSO_POOL` and `V_Hi - DMSO_POOL` | `ISG_IFN_12` significantly UP (`p_sign_opp <= 0.025` & `p_panel_opp <= 0.025`) in both `Z_Hi` and `V_Hi` |
| **H6** | Head-to-head "unique PBMC activity" (`n=7`): `Z_Hi` vs `V_Hi` and `P_Hi` on `Z_IMM_SCORE = Δ(T_STEM_7) + Δ(NK_ACT_6) - Δ(TREG_SUPP_6)` | `Z_Hi - V_Hi > 0` (`p_sign <= 0.025`) **AND** `Z_Hi - P_Hi > 0` (`p_sign <= 0.025`) | Both `V_Hi` and `P_Hi` significantly beat `Z_Hi` (`p_sign_opp <= 0.025`) |
| **H7** | Head-to-head 4-HDACi Tumor audit (`n=5`): `Z_Hi` vs `V_Hi` and `P_Hi` on `MHCI_APM_6` or `TUMOR_IMM_VIS_6` | `Z_Hi` beats BOTH `V_Hi` (`Δ > 0`, `p_sign <= 0.05`) AND `P_Hi` (`Δ > 0`, `p_sign <= 0.05`) on `MHCI_APM_6` or `TUMOR_IMM_VIS_6` | Both `V_Hi` and `P_Hi` beat `Z_Hi` (`p_sign_opp <= 0.05`) on both panels |
| **H8** | Monotonic pharmacological dose-response (`Z_Hi` vs `Z_Lo`) | `PBMC HDAC_PD_5` (`Z_Hi > Z_Lo`, `p_sign <= 0.05`) **AND** `Tumor HDAC_PD_5` (`Z_Hi > Z_Lo`, `p_sign <= 0.05`) **AND** PBMC genome-wide `r(Δ_Z_Lo, Δ_Z_Hi) >= 0.70` | Opposite sign on both `HDAC_PD_5` contrasts or `r < 0` |
| **H9** | Normalization (`TMM`, `Quantile`) & vehicle-control (`D_120`, `D_125`, `D_133`, `No_Tr`) invariance | 100% of `H1–H5` verdicts match under **TMM** AND **Quantile** AND `>= 2/3` individual DMSO controls, with `|DMSO_POOL - No_Tr| < 0.25` on primary panels | Major reversal of confirmed hits across normalizations or vehicles |
| **H10** | Integrity (`7/7`), control-only calibration (`48` zero-drug libraries: `IM-02 <= 0.10`, `IM-01 >= 0.80`) & library-size confounding guard | All integrity gates pass, `IM-02 <= 0.10`, `IM-01 >= 0.80`, and all confirmed `H1–H5` hits survive `Δ log10(total_counts)` adjustment | Any integrity failure or `IM-02 > 0.10` / `IM-01 < 0.80` |

## 5. Mandatory Reporting Disclosures
- Every table & headline metric is generated programmatically from JSON; all 15 locked panels (`14` base + `EMT_REVERT_DIFF`) and all 4 HDAC inhibitors (`Z, E, V, P` at `Lo` and `Hi`) are reported symmetrically with per-panel active-gene coverage.
- Sample-size boundaries (`n = 7` PBMC donors, `n = 5` tumor cell lines, single replicate per donor/line×condition, in vitro 5 h/day × 2 days exposure) are stated prominently.

## 6. Goldfish-Audit Amendments (`v1.1.0`, 2026-12-25, Zero-Context Critic `be19cb8c`)
Zero threshold changes were made to `H1–H10`. The following methodological and reporting defects flagged by the independent zero-context critic were fixed in `v1.1.0`:
1. **Full 48-library control calibration (`B1`)**: Calibrate PBMC (`28` control libraries: `21` DMSO for symmetric all-6 ordered DMSO pairs `IM-02`, `14` `D_120/D_125` for `IM-01`) **and** Tumor (`20` control libraries: `15` DMSO for all-6 ordered pairs `IM-02`, `10` `D_120/D_125` for `IM-01`) separately at `b_panel_cal = 1000`, using **within-unit paired control SD** plus a multi-amplitude power curve (`+0.15, +0.25, +0.35 log2` at both `alpha=0.05` and `0.025`), plus a biological-panel vehicle-drift table.
2. **Explicit inactive-gene pool (`B2`)**: Match inactive (`mean < 1.0`) panel genes strictly against an explicit inactive pool (`mean < 1.0`) rather than active decile `0`; record `n_active/n_total` per panel and run active-genes-only sensitivity for panels containing inactive genes.
3. **`H9` & `H10` prereg parity (`B3`)**: Wire `H9` `REFUTED` branch (major reversal of confirmed hits across normalizations/vehicles), include `EMT_REVERT_DIFF` in `DMSO_POOL - No_Tr`, restore full `B_PANEL = 2000` in `H9`, add `V_Hi` + all `H3`/`H4` sub-panels to `H10` library-size OLS, flag vacuous `lib_sign_preserved` honestly when `0` hits confirmed, and add `all_nonnegative_counts` to `8/8` integrity gates.
4. **Honest verdict taxonomy & two-sided exploratory tables (`B4`)**: Separate **Scientific Hypotheses (`H1–H8`)**, **Robustness (`H9`)**, and **Technical QC (`H10`)** in headline reporting instead of labeling `0/8` scientific hits `"MIXED"`; use explicit two-sided p-values in exploratory Tables 2–4 (zero post-hoc sign-peeking) and print `N/A (inactive)` for unexpressed single genes.
5. **Exact tail-integral Student-t CDF (`B5`)**: Fix `student_t_p2s` via exact trigonometric tail quadrature $\int_{\arctan(|t|/\sqrt{\nu})}^{\pi/2}\cos^{\nu-1}\theta\,d\theta$ with `inf -> 0.0`.
6. **Forensic diagnostics & selftest (`NB1/NB2`)**: Surface DMSO vehicle heterogeneity (`D_120/D_125/D_133/No_Tr`), `TU1_E_Hi`/`TU4_E_Hi` vehicle-like anomaly, Tumor dose-scaling, PBMC `CYT_8` suppression & `TCF7`/`TCF7L2` cancellation, per-condition TMM factors, `HD7` leverage, and end-to-end synthetic `evaluate_h1_to_h5` selftest coverage.
