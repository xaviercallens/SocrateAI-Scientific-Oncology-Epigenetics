# Pre-Registration — Loop 19: Single-Cell Tumor Deconvolution of Therapeutic HPV Vaccine (`PRGN-2009`) Alone vs With Single-Dose Pembrolizumab in Newly Diagnosed Oropharyngeal Cancer (`GSE350364`)

- **Date locked**: `2026-12-23` (written **before** downloading `GSE350364_RAW.tar` or reading/computing any single-cell expression value or statistical outcome)
- **Random seed**: `20261223`
- **Primary dataset & clinical trials audited**: C. Sievers & C. Allen (National Cancer Institute / NIH Clinical Center), *"Single-dose pembrolizumab actuates intratumoral PRGN-2009-directed HPV-specific immunity in newly-diagnosed oropharyngeal cancers"*, NCBI GEO **`GSE350364`** (released **18 December 2026**; clinical trials **`NCT04432597`** Arm 2A [`PRGN-2009` monotherapy] and **`NCT05996523`** [`PRGN-2009` + single-dose pembrolizumab 200 mg IV] in newly diagnosed, previously untreated p16-positive HPV-associated oropharyngeal squamous cell carcinoma).
- **Cross-loop scientific bridges (Loops 13, 14, 17, 18 -> Loop 19)**:
  1. **Single-cell resolution (Direction #2)**: Moves beyond bulk tumor mixing (`Loops 13, 14, 17`) to `68` whole-tumor 10x Genomics single-cell RNA-seq biopsies (`33` complete paired pre `A` -> post `B` patients = `66` paired biopsies), separating **cell-fraction infiltration shifts** from **within-compartment transcriptional activation** (`CD8+ T`, `CD4+ T`, `B/TLS`, `Myeloid`, `Epithelial/Tumor`).
  2. **Two-arm Difference-in-Differences (`DiD`)**: Resolves Loop 17's single-arm limitation by contrasting paired `Post (B) − Pre (A)` shifts under **`PRGN-2009 + single-dose pembrolizumab` (`n = 18` pairs)** vs **`PRGN-2009` alone (`n = 15` pairs)** — testing the dataset's core title claim that *single-dose pembrolizumab actuates intratumoral PRGN-2009 immunity*.
  3. **Cross-loop module transfer**: Tests AureliaDB / OncoGraph surviving modules (`CYT_8`, `LICENSE_4`, `TLS_CXCL13_6`, `ISG_IFN_12`, `MHCI_APM_6`, `LN_20`, `PROLIF_10`, `CHECKPOINT_5`) in a new immunotherapy modality (viral-vector therapeutic cancer vaccine + PD-1 blockade).
- **Non-clinical scope**: Research audit of a public single-cell transcriptomic dataset only. No clinical, diagnostic, prognostic, or therapeutic recommendation follows from any outcome.

---

## 1. Pre-Analysis Forensic Observations (From GEO Metadata & ClinicalTrials.gov Only)

Inspection of `GSE350364-GPL21290_series_matrix.txt.gz` (`n = 12`) and `GSE350364-GPL24676_series_matrix.txt.gz` (`n = 56`) revealed **two critical structural confounders** BEFORE touching expression counts:
1. **Non-randomized sequential trials**: `PRGN-2009` monotherapy (`NCT04432597`, `n = 15` paired patients) and `PRGN-2009 + single-dose pembrolizumab` (`NCT05996523`, `n = 18` paired patients) are **two sequential non-randomized NCI Phase I/II trials**, NOT a randomized head-to-head trial. Baseline (`A`) imbalance between arms MUST be explicitly audited (`H10`), and primary inference relies on **within-patient paired deltas `Δ_i = Post(B_i) − Pre(A_i)`** (canceling additive patient-level baseline differences).
2. **Sequencing-platform imbalance (`GPL21290` vs `GPL24676`)**:
   - `PRGN-2009 + pembrolizumab` (`n = 18` pairs): **`18/18` pairs (`100%`) on `GPL24676`** (Illumina NovaSeq 6000).
   - `PRGN-2009` monotherapy (`n = 15` pairs): **`9` pairs on `GPL24676`**, **`5` pairs on `GPL21290`** (Illumina HiSeq 4000), and **`1` cross-platform pair (`A` on `GPL21290`, `B` on `GPL24676`)**.
   - Therefore, every two-arm `DiD` claim MUST be checked BOTH on all `33` paired patients (`18 vs 15`) AND on the **100%-same-platform `GPL24676`-only subset (`18 vs 9` pairs)**!

---

## 2. Locked Single-Cell QC, Deterministic Cell-Type Assignment & Panels (Zero Post-Hoc Edits)

### Cell-Level QC & Normalization
- Read each sample's 10x CellRanger filtered `.h5` matrix (`matrix/barcodes`, `matrix/features/name`, `matrix/data`, `matrix/indices`, `matrix/indptr`). Deduplicate identical HGNC gene symbols by summing UMI counts per symbol.
- **Cell QC filter**: retain cells with `n_UMI >= 500`, `n_genes >= 250`, and `MT% < 20%` (mitochondrial genes matching `^MT-`). Log exact pre-/post-QC cell counts per sample. Exclude any biopsy with `< 100` QC-pass cells from compartment analyses (if any; log transparently).
- **Whole-tumor pseudobulk**: sum raw UMI counts across all QC-pass cells in biopsy `s`, compute `log2(CPM + 1)` using total sample UMI sum (per-sample normalization, zero cross-sample leakage).
- **Deterministic canonical cell-type compartment assignment (zero clustering tuning / zero outcome peeking)**:
  Compute cell-level `log1p(CP10K)` scores for 6 mutually exclusive canonical lineage signatures:
  - `T_CD8`: mean(`CD3D, CD3E, CD8A, CD8B`) requiring `CD3D + CD3E > 0` and `(CD8A + CD8B) > 0` and `(CD8A + CD8B) >= CD4`
  - `T_CD4`: mean(`CD3D, CD3E, CD4, IL7R`) requiring `CD3D + CD3E > 0` and `CD8A == 0` and `CD8B == 0`
  - `B_PLASMA`: mean(`MS4A1, CD79A, CD79B, MZB1, JCHAIN`)
  - `MYELOID`: mean(`LYZ, CD14, CD68, C1QA, C1QB, FCGR3A, LYZ`) (deduped: `LYZ, CD14, CD68, C1QA, C1QB, FCGR3A, CSF1R`)
  - `EPITHELIAL`: mean(`EPCAM, KRT5, KRT14, KRT19, KRT6A, SFN`)
  - `STROMA_ENDO`: mean(`COL1A1, COL1A2, DCN, LUM, PECAM1, VWF, CDH5`)
  Assign each QC-pass cell deterministically to the highest-scoring lineage above threshold `0.5` (with `T_CD8` vs `T_CD4` gated strictly on `CD3+` and `CD8A/B` vs `CD4` expression; cells below `0.5` on all 6 lineages labeled `OTHER_IMMUNE_OR_UNASSIGNED`).
- **Compartment-specific pseudobulk** (`CD8+ T`, `CD4+ T`, `B/Plasma`, `Myeloid`, `Epithelial`): for each biopsy with `>= 20` cells in that compartment, sum raw UMIs strictly over cells in that compartment and compute compartment-level `log2(CPM + 1)`.

### Locked Gene Panels (Verbatim from AureliaDB Loops 2–18)
- **`CYT_8`**: `CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG`
- **`LICENSE_4`**: `CD4, CD40, CD40LG, HLA-DRA`
- **`TLS_CXCL13_6`**: `CXCL13, MS4A1, CD79A, LAMP3, CCR7, SELL`
- **`ISG_IFN_12`**: `IFIT1, IFIT2, IFIT3, ISG15, MX1, OAS1, RSAD2, IRF7, STAT1, STAT2, CXCL10, CCL5`
- **`MHCI_APM_6`**: `HLA-A, HLA-B, HLA-C, B2M, TAP1, TAP2`
- **`LN_20`** (Loop 18 surviving panel): `TNFRSF25, SELL, PIK3CD, IL16, BIRC3, CCL21, FOXP3, LY9, KLRB1, CD1C, LTB, CD40LG, LAMC2, SIGLEC5, MYBL1, ICOSLG, ATM, PDK1, C5, FCGR2B`
- **`PROLIF_10`** (Loop 17 surviving panel): `MKI67, TOP2A, CDK1, CCNB1, CCNB2, BIRC5, AURKA, AURKB, E2F1, MCM2`
- **`CHECKPOINT_5`** (Loop 13 panel): `PDCD1, CD274, CTLA4, LAG3, HAVCR2`
- **`IFNG_CHEMO_4`** (CXCR3-ligand / Th1 recruitment axis): `IFNG, CXCL9, CXCL10, CXCL11`
- **`T_ACT_EXH_6`** (within-CD8 effector/activation markers): `GZMB, PRF1, IFNG, CXCL13, PDCD1, TOX`
- **Plain single-gene baselines**: `CD8A`, `IFNG`, `CXCL9`, `CXCL13`, `CD274`, `MKI67`, `LTB`, `STAB1`.

---

## 3. Primary Statistical & Dual-Null Control Rules

- **Dual null controls** (mandatory for every gene-panel hypothesis):
  1. **Patient-level permutation null (`2,000` permutations)**: within-patient paired sign-flips (`±Δ_i`) for single-arm paired `Post − Pre` shifts; patient-level arm-label shuffles (`Combo` vs `Vaccine`) on paired deltas `Δ_i` for two-arm Difference-in-Differences (`DiD`). One-sided `p_perm_1s = (1 + count(null >= obs)) / 2001` (or `<=` for downward hypotheses).
  2. **Expression-decile-matched random gene-panel null (`2,000` random panels, Venet control)**: samples `2,000` random panels of identical gene count `k` from expressed genes (`mean log2(CPM + 1) >= 0.5` AND detected in `>= 10%` of biopsies), matched gene-by-gene to the mean-expression deciles of the target panel. `p_panel_1s = (1 + count(null >= obs)) / 2001`.
- **Pass rule**: A hypothesis is `CONFIRMED` **only** if all pre-registered thresholds pass simultaneously.

---

## 4. Ten Pre-Registered Hypotheses (`H1–H10`)

| ID | Design / Compartment | Hypothesis (Direction Locked) | Exact Confirmation Gate |
|---|---|---|---|
| **H1** | Whole-tumor pseudobulk, paired `B − A` in **`PRGN-2009 + pembrolizumab`** (`n = 18` pairs) | Adding single-dose pembrolizumab to PRGN-2009 actuates intratumoral cytotoxic (`CYT_8`) and interferon (`ISG_IFN_12`) programs (`B > A`). | **Both** `CYT_8` and `ISG_IFN_12` have paired `Δ(B − A) > 0`, `p_perm_1s <= 0.05` **AND** `p_panel_1s <= 0.05`. |
| **H2** | Whole-tumor pseudobulk, **2-arm `DiD`** (`Combo n=18` vs `PRGN-2009 alone n=15`) | Testing the title claim causally: single-dose pembrolizumab amplifies `CYT_8` and/or `ISG_IFN_12` induction above `PRGN-2009` monotherapy (`DiD > 0`), surviving same-platform `GPL24676`-only restriction (`18 vs 9`). | Either `CYT_8` OR `ISG_IFN_12` passes **Bonferroni `0.025`** (`DiD > 0`, `p_perm_1s <= 0.025`, `p_panel_1s <= 0.025`) on all `33` pairs **AND** retains `DiD > 0` with `p_perm_1s <= 0.05` on `GPL24676`-only (`18 vs 9`). |
| **H3** | Whole-tumor pseudobulk, paired `B − A` in **`PRGN-2009` monotherapy** (`n = 15` pairs) | `PRGN-2009` vaccine alone already induces intratumoral `CYT_8` or `ISG_IFN_12` (`B > A`) before adding pembrolizumab. | Either `CYT_8` OR `ISG_IFN_12` passes Bonferroni `0.025` (`Δ > 0`, `p_perm_1s <= 0.025`, `p_panel_1s <= 0.025`). |
| **H4** | Whole-tumor pseudobulk, **`Combo` paired `B − A`** AND **2-arm `DiD`** | Cross-loop AureliaDB transfer (`Loops 17 & 18`): `TLS_CXCL13_6`, `LICENSE_4`, and `LN_20` are actuated by `PRGN-2009 + pembrolizumab` (`B > A`), with `IFNG_CHEMO_4` & `CHECKPOINT_5` reported alongside. | At least **2 of 3** lymphoid panels (`TLS_CXCL13_6`, `LICENSE_4`, `LN_20`) pass paired `B > A` in Combo at `p_perm_1s <= 0.0167` AND `p_panel_1s <= 0.0167` (Bonferroni across 3). |
| **H5** | **Single-cell cell-fraction composition** (`CD8+ T`, `CD4+ T`, `B/Plasma`, `Epithelial` fractions of QC-pass cells) | `PRGN-2009 + pembrolizumab` increases the true intratumoral **`CD8+ T-cell fraction`** (`Δfrac_CD8 > 0`, paired `B − A` AND 2-arm `DiD > 0` vs vaccine alone), and reduces the `Epithelial/Tumor fraction`. | `Combo` paired `Δfrac_CD8 > 0` (`p_perm_1s <= 0.05`) **AND** 2-arm `DiD(frac_CD8) > 0` (`p_perm_1s <= 0.05`). |
| **H6** | **Pure `CD8+ T-cell` compartment pseudobulk** (controlling for cell-count infiltration!) | Disentangling intrinsic activation from infiltration: inside pure `CD8+ T` cells (`>= 20` CD8 cells/biopsy), `PRGN-2009 + pembrolizumab` upregulates intrinsic `CYT_8` and/or `ISG_IFN_12` beyond mere CD8 influx (`B > A` AND `DiD > 0`). | Either `CYT_8` OR `ISG_IFN_12` inside pure `CD8+ T` cells passes Combo paired `B > A` (`p_perm_1s <= 0.025` AND `p_panel_1s <= 0.025`) **AND** has `DiD > 0` (`p_perm_1s <= 0.05`). |
| **H7** | **Pure `Epithelial/Tumor` compartment pseudobulk** (`>= 20` epithelial cells/biopsy) | Tumor-intrinsic response to vaccine + PD-1: inside pure `Epithelial` cells, `PRGN-2009 + pembrolizumab` upregulates antigen presentation (`MHCI_APM_6 > 0`) and/or interferon response (`ISG_IFN_12 > 0`) while suppressing proliferation (`PROLIF_10 < 0`). | At least **1 of 3** epithelial-intrinsic tests (`MHCI_APM_6 > 0`, `ISG_IFN_12 > 0`, `PROLIF_10 < 0`) passes Combo paired dual null at Bonferroni `0.0167` (`p_perm_1s <= 0.0167` AND `p_panel_1s <= 0.0167`). |
| **H8** | **Pure `Myeloid` compartment pseudobulk** (`>= 20` myeloid cells/biopsy) | Vaccine + PD-1 reprograms intratumoral macrophages toward IFN/CXCR3-recruiting state (`IFNG_CHEMO_4 > 0` and `ISG_IFN_12 > 0` inside pure myeloid cells; `STAB1` M2 check reported alongside). | **Both** `IFNG_CHEMO_4` and `ISG_IFN_12` inside pure `Myeloid` cells pass Combo paired `B > A` (`p_perm_1s <= 0.05` AND `p_panel_1s <= 0.05`). |
| **H9** | **Whole-tumor vs Pure-Compartment Deconvolution Audit** (Direction #2 proof) | Quantify what fraction of the bulk/pseudobulk `CYT_8` (`B − A`) shift in Combo is explained by `CD8+ T-cell` fractional influx (`r` across paired patients between `Δ_bulk(CYT_8)` and `Δ_frac(CD8)` vs intrinsic `Δ_CD8_cell(CYT_8)`), AND test whether `Combo` vs `Vaccine` `DiD` survives adjusting for `Δ_log10(n_cells)` and `Δ_median_UMI`. | Confirmed if `Δ_bulk(CYT_8)` correlates with `Δ_frac(CD8)` at Spearman `rho >= 0.40` (`p_perm_1s <= 0.05`) **AND** primary Combo paired `CYT_8` or `ISG_IFN_12` retains sign & `p <= 0.05` after adjusting for `Δ_log10(n_cells)` and `Δ_median_UMI`. |
| **H10** | **Baseline Trial Balance, Platform (`GPL24676`-only), & Cross-Platform Sensitivity Audit** | Because `NCT04432597` and `NCT05996523` are non-randomized sequential trials spanning `GPL21290` & `GPL24676`, audit baseline (`A`) balance between arms (`CYT_8`, `ISG_IFN_12`, `frac_CD8`, `n_cells`, `median_UMI`), AND verify that every confirmed hypothesis among `{H1, H2, H4, H5, H6, H7, H8}` keeps identical sign and `p_perm_1s <= 0.05` when restricted strictly to `GPL24676`-only paired biopsies (`18 vs 9` pairs). | All confirmed hypotheses among `{H1, H2, H4, H5, H6, H7, H8}` keep identical sign and `p_perm_1s <= 0.05` in the `GPL24676`-only subset (and report any baseline imbalance transparently; if none confirmed, `NOT_APPLICABLE_NULL`). |
