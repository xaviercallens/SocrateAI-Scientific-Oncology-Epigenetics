Feedback read: REV-2026-12-14-07 — changed: opened with Feedback read line, locked pre-registration (`881a7bf`) before patient stats + transparent v`1.1.0` Goldfish-audit amendments (`d4fede51`, all 11 findings fixed), computed deterministic 126-split Healthy-only (`18482` genes) calibration (`IM-02` panel-only FP=`0.1905`, dual FP=`0.0317`, `IM-01` planted `+0.8 SD` panel power=`1.0000` / dual power=`0.1032`), raised `B_perm=B_boot=10000` with exact without-replacement single-gene decile enumeration (`H2, H3, H6`), unified `H5`/`H9` patient-level calls (zero duplicate MC) plus 167-draw patient-cluster bootstrap, removed `CD3E` circularity and `58` doublets in `H8`, verified all 4 verdicts on synthetic data in `--selftest`, and rendered 100% of numbers programmatically from JSON; not changed: GPU/Lean/ext-D rules do not apply to a CPU GEO audit.

# Loop 20 Facts — Multi-Modal Audit of Tarlatamab-Treated SCLC Plasma Epigenomics, Mouse Escape RNA-seq & Single-Cell Metastasis (`GSE324850`, MIXED 6/10)

*Written 2026-12-25 by a language model (Antigravity / Gemini). Not human-checked. Research only; zero clinical, diagnostic, prognostic, or therapeutic claims.*

- **Article**: Vasseur D*, Saito S*, Gulati GS*, ..., Oser MG, Baca SC, Freedman ML, *"Transcription factor subtype governs response and resistance to DLL3-directed T cell engagement in small cell lung cancer"*, ***Cancer Cell*** (2026-11-23, `PMID:43072366`, `doi:10.1016/j.ccell.2026.10.015`; preprint `PMC13082099`; companion APEX `PMID:42926946`).
- **Pre-registration**: `protocol/PREREG-LOOP20-SCLC-TARLATAMAB-CFEPIGENOME.md` (locked `881a7bf` + v`1.1.0` Goldfish amendments) | **Script**: `sim/loop20_sclc_tarlatamab_cfepigenome_replay.py` v`1.1.0` | **Seed**: `20261225` | **`B_perm`/`B_boot`**: `10000` | **`B_panel`**: `2000` | **Runtime**: `82.95 s`.
- **Provenance (`7/7` SHA-256 matched = `True`)**: `GSE324733` (`177` cols = `10` Healthy + `167` draws across `46` DFCI patients, `18478` complete genes, `15` NA genes dropped, `0` bad rows, `0` unmatched, `0` duplicates); `GSE324848` (`7` mouse samples, `33130` expressed / `14615` active `mean>=1` genes, `882` duplicate symbols summed); `GSE324849` (`1957` raw -> `1896` QC-pass cells, median UMI `8920.5`).
- **Control-only calibration (`Healthy_1..10`, `18482` Healthy-only non-NA genes, all `126` exact 5-vs-5 splits)**: `IM-02` panel-only null FP (`alpha=0.05`) = `0.1905`, dual-null FP = `0.0317`; `IM-01` planted `+0.8 SD` power = `1.0000` (panel `0.05`) / `0.1032` (dual `0.025`).
- **Overall verdict**: **`MIXED` (`6/10 CONFIRMED`)** | Tally: `{'CONFIRMED': 6, 'NOT_CONFIRMED': 4}`.

## Pre-Registered Hypothesis Scorecard (`H1–H10`)

| ID | Hypothesis | Key Numeric Result | Verdict |
|---|---|---|---|
| **H1** | `C1D1` (`n=38`) vs `Healthy` (`n=10`): `SCLC_NE_6` & `PROLIF_10` | `SCLC_NE_6` `Δ=+2.715` (`AUROC=0.897`, `p=0.0002/0.0005`, `null_share=32.9%`); `PROLIF_10` `Δ=+2.859` (`AUROC=0.958`, `p=0.0001/0.0005`, `null_share=55.8%`) | **CONFIRMED** |
| **H2** | Lineage `ASCL1 -> DLL3 | TFx` vs `NEUROD1 -> DLL3 | TFx` (`n=38`) | `r_part(ASCL1,DLL3|TFx)=+0.603` (`p_perm=0.0001`, exact decile `p_panel=0.0022`); vs `NEUROD1` `r_part=+0.386` (`Δr=+0.217`, 95% CI `[+0.013, +0.436]`, `p_boot=0.0180`) | **CONFIRMED** |
| **H3** | Baseline `ASCL1`/`DLL3` predicting early `TFx` clearance (`n=32` pairs; `n=30` det: `23R/7NR`) | Plain `TFx` bar=`0.652`; `DLL3` `r_part=+0.480` (`p=0.0030/0.0027`, det-`n30` `r=+0.381` `p=0.0194`, `AUC=0.839`, `ΔAUC=+0.186` `p_boot=0.0970`); `ASCL1` `r_part=+0.238` (`p=0.0949/0.0612`, `AUC=0.733`) | **CONFIRMED** |
| **H4** | Paired `C1D1 -> C1D15` (`n=32`) clearance of `SCLC_NE_6` & `PROLIF_10` vs `ΔTFx` | `SCLC_NE_6` `Δ=-1.731` (`29/32`, `p=0.0001/0.0005`, `r_dTFx=+0.683`, `b0@dTFx=0=-0.731` `p=0.0223`); `PROLIF_10` `Δ=-0.719` (`p=0.0031/0.0010`, `b0@dTFx=0=+0.061` `p=0.7925`, `null_share=42.2%`) | **CONFIRMED** |
| **H5** | Forensic `1 - TFx` leukocyte-dilution audit (`n=46` patients, Bonf `0.0125`) | `0/4` pass patient-mean bar: `ISG_IFN_12` `r=-0.324` (`p=0.0135/0.0025`; 167-draw cluster `r=-0.373` `p=0.0001`), `CYT_8` `r=-0.008`, `TREG_EXH_7` `r=+0.119`, `TLS_5` `r=+0.249` | **NOT_CONFIRMED** |
| **H6** | Index patients `6527` (`C9D1-C1D4`) & `5685` (`C14D15-C1D1`) (`N=2` forensic check) | `6527`: `NEUROD1_PROG_4` `Δ=+4.343` (`p_panel=0.0005`), `DLL3` `Δ=-3.968` (`rank_p=0.0022`); `5685` (global mean `-0.829`): `DLL3` `Δ=-2.481` (`rank_p=0.0725`), `z_ASCL1=+2.99`, `z_NEUROD1=-0.00` | **NOT_CONFIRMED** |
| **H7** | Mouse SCLC escape RNA-seq (`GSE324848`, `Tarlaesc2 vs 1014P2` + in vivo `Tarla03 vs PBS`) | Cell: `NEUROD1_PROG_4` `Δ=+0.718` (`p_panel=0.0160`), `Ascl1+Dll3` **OPPOSITE** `Δ=+0.541` (`p_opp=0.0065`); In vivo: `NEUROD1_PROG_4` `+1.211`, `Ascl1+Dll3` `+0.654` (`p_opp=0.0135`) | **NOT_CONFIRMED** |
| **H8** | Patient `7373` adrenal metastasis scRNA-seq (`GSE324849`, `N=1`, `377` SCLC vs `989` clean T cells) | `H8a MHCI_APM_6(SCLC-Imm)=-0.852` (`p_panel=0.0010`); `H8b TREG_EXH_8(T-NonT)=+0.432` (`p_panel=0.0030`, lineage localization); `EPCAM+` non-imm (`n=297`): `%DLL3+=14.8%`, `%NEUROD1+=0.3%` | **CONFIRMED** |
| **H9** | `de novo SCLC`-only sensitivity (`n=32` `C1D1`, `26` paired) & `PROLIF_10` vs `TFx` (`n=46`) | `de novo` match=`{'H1': True, 'H2': True, 'H3': True, 'H4': True}` (`de novo H3 DLL3 r_part=+0.397`, `p=0.0231/0.0097`, `AUC=0.842`); `PROLIF_10 vs TFx` `r=+0.653` (`p=0.0001/0.0055`) | **CONFIRMED** |
| **H10** | Integrity, control calibration & `sample-z` invariance (`H1, H2, H4`) | `mech_ok=True`, `sample_z_match={'H1': True, 'H2': False, 'H4': True}` (`sz_H2 r_part=+0.526` `p=0.0003/0.0065`, **`Δr=+0.252`**, 95% CI `[-0.014, +0.521]`, **`p_boot=0.0302`**) | **NOT_CONFIRMED** |

## Forensic `TFx` Polarity Map Across AureliaDB Panels (`n = 46` Patients, Reused Exactly Across `H5` & `H9`)

| Panel | Expected Dir | `r(panel, TFx)` (`n=46`) | `rho` | `p_perm_1s` | `p_panel_1s` | Null Mean | `167`-Draw Cluster `r` (`95% CI`, `p_boot_1s`) |
|---|---|---:|---:|---:|---:|---:|---|
| `SCLC_NE_6` | `pos` | `+0.6095` | `+0.6929` | `0.0001` | `0.1664` | `+0.3818` | — |
| `PROLIF_10` | `pos` | `+0.6526` | `+0.6874` | `0.0001` | `0.0055` | `+0.4169` | — |
| `WNT_9` | `pos` | `+0.6522` | `+0.5813` | `0.0001` | `0.0520` | `+0.3893` | — |
| `STROMA_6` | `neg` | `+0.4368` | `+0.4045` | `0.9982` | `0.5532` | `+0.3676` | — |
| `CYT_8` | `neg` | `-0.0078` | `+0.0105` | `0.4856` | `0.0510` | `+0.3375` | `+0.033` (`[-0.119, +0.181]`, `p=0.6797`) |
| `ISG_IFN_12` | `neg` | `-0.3240` | `-0.3354` | `0.0135` | `0.0025` | `+0.4202` | `-0.373` (`[-0.483, -0.261]`, `p=0.0001`) |
| `TREG_EXH_7` | `neg` | `+0.1193` | `+0.1218` | `0.7890` | `0.1624` | `+0.3308` | `+0.115` (`[-0.029, +0.257]`, `p=0.9420`) |
| `TLS_5` | `neg` | `+0.2492` | `+0.2157` | `0.9540` | `0.3853` | `+0.2941` | `+0.215` (`[+0.079, +0.348]`, `p=0.9985`) |

## Paired `C1D1 -> C1D15` Immune Remodeling vs `ΔTFx = 0` Intercept (`H5` OLS, `n = 32` Pairs)

| Immune Panel | Raw `Δ(C1D15 - C1D1)` | `p_perm` / `p_panel` (up) | `r(Δpanel, ΔTFx)` | Intercept `b0` at `ΔTFx = 0` (`p_2s`) | Slope `b1` (`p_2s`) |
|---|---:|---|---:|---:|---:|
| `CYT_8` | `+0.0930` | `0.2140` / `0.0045` | `-0.1204` | `+0.0292` (`0.8461`) | `-0.2964` (`0.5115`) |
| `TREG_EXH_7` | `-0.0359` | `0.6276` / `0.1179` | `+0.0861` | `+0.0088` (`0.9527`) | `+0.2074` (`0.6394`) |
| `ISG_IFN_12` | `+0.4799` | `0.0018` / `0.0005` | `-0.2915` | `+0.2738` (`0.1632`) | `-0.9574` (`0.1055`) |
| `TLS_5` | `-0.1788` | `0.9384` / `0.6122` | `+0.1270` | `-0.1100` (`0.4750`) | `+0.3194` (`0.4885`) |

## Full Diagnostics & Surprising Negatives (Goldfish Completeness Parity)
- **`H1` global APEX shift & `TFx < 0.05` boundary**: `83.3%` of all `18,478` genes shift positive in `C1D1` vs `Healthy` (mean `Δ = +0.839`), explaining `null_share = 32.9%` (`SCLC_NE_6`) and `55.8%` (`PROLIF_10`); under per-gene z-scoring, `SCLC_NE_6` remains significant (`p_panel=0.0260`, `null_share=67.7%`). Only `n = 2` baseline samples have `TFx < 0.05` (`['carcinoid', 'NEC']`, both `TFx = 0.0`), where `SCLC_NE_6` drops to `-0.384` vs `+2.887` in `TFx >= 0.05` (`n=36`).
- **`H3` detectable-`TFx` sensitivity & `ΔAUROC` CI**: Excluding the 2 undetectable (`TFx=0`) non-SCLC outliers (`n=30` pairs, `23R/7NR`), `DLL3` partial correlation stays significant (`r_part=+0.381`, `p_perm=0.0194`, `p_panel=0.0043`), while paired bootstrap on binary `ΔAUROC = +0.186` (`0.839` vs `0.652`) has wide CI `[-0.069, +0.494]` (`p_boot=0.0970`) due to only `7` non-responders.
- **`H4` `PROLIF_10` vs `SCLC_NE_6` at `ΔTFx = 0`**: `SCLC_NE_6` retains a selective negative intercept at `ΔTFx = 0` (`b0=-0.731`, `p=0.0223`), whereas `PROLIF_10`'s drop is fully explained by `ΔTFx` clearance (`b0=+0.061`, `p=0.7925`).
- **`H6` Patient `5685` global shift & Patient `7373` post-adrenalectomy plasma**: `d5685` carries a genome-wide mean shift of `-0.829` (`sd=0.932`) despite stable `TFx` (`0.578 -> 0.596`), masking raw `ΔNEUROD1=-0.829` as `z=-0.00`; under `sample-z`, `5685` `DLL3=-0.817`, `ASCL1=+1.401`, `NEUROD1=+0.017`. In Patient `7373` (`C10D15 - C9D1`, `TFx 0.369 -> 0.046`), `ASCL1=-1.532`, `INSM1=-1.817`, `DLL3=-1.352` all drop cleanly after adrenalectomy.
- **`H7` Mouse `Dll3` mRNA paradox & `genO-panhCD3` note**: In raw deposited counts (`GSE324848_gene_count.txt.gz`, confirmed consistent across CPM/TPM/FPKM), `Dll3` mRNA rises `+1.322` (`Tarlaesc2` cell line) and `+2.155` (`Tarla03_1` in vivo) despite published DLL3 protein/surface loss — pointing to post-transcriptional/surface-trafficking loss alongside transcriptional `Neurod1` (`+1.980`/`+2.465`) & `Neurod4` (`+0.928`/`+2.523`) induction and `Ascl1` (`-0.241`/`-0.847`) / `Sez6` (`-1.478`/`-1.515`) drop. In active-only (`mean>=1`) sensitivity, `NEUROD1_EXP_2` (`Neurod1+Neurod4`) is `+1.454` (`p_panel=0.0085`) and `MHCI_APM_5_MM` flips from `-0.374` (cell) to `+1.570` (in vivo); `TLS_CXCL13_6` in vivo = `+0.522`. Murine `Cd3e` is structurally `0` across all 7 samples because hosts are `genO-panhCD3` humanized CD3 mice.
- **`H8` Single-cell `GSE324849` gate disclosure (`1,896` QC cells, `N = 1` patient)**: Compartments = `{'T_cell': 989, 'Malignant_SCLC': 377, 'Myeloid': 237, 'Putative_T_Tumor_Doublet': 58, 'Other_Unassigned': 195, 'B_cell': 36, 'Stromal': 4}` (`58` `ASCL1+/EPCAM+` putative doublets excluded from `T_cell`). `ASCL1/INSM1/CHGA` are `Malignant_SCLC` selection gates (circular inside `Malignant_SCLC`); across all `1,896` QC cells: `ASCL1=22.5%`, `NEUROD1=0.05%`, `POU2F3=0.00%`, `DLL3=2.9%`. Inside `Malignant_SCLC` (`n=377`), `HLA-A/B/C/B2M` remain expressed in `92–96%` of cells (`mean log1p = 2.68–3.28`) yet sit `-0.852` below `Immune` (`3.63–5.02`), alongside `EZH2` in `50.9%`. Clean `T_cell` (`n=989`): `FOXP3=19.3%`, `CTLA4=58.0%`, `TIGIT=57.9%`, `LAG3=51.1%`, `TOX=39.2%`, `CYT_7_NO_CD3E=+0.829` (`p_panel=0.0005`), `TLS_CXCL13_6(Imm-SCLC)=+0.146` (`p_panel=0.0005`), `LICENSE_4(Imm-SCLC)=+0.399` (`p_panel=0.0195`). `H8b` confirms T-cell compartment localization of Treg/checkpoint transcripts rather than proving enrichment over resting healthy T cells.

## Mouse Escape & In Vivo Key Genes (`GSE324848`, `log2(CPM+1)` Fold Changes)

| Mouse Gene | Escape Line `Tarlaesc2 - 1014P2` | In Vivo `Tarla03 - PBS` | Mean `log2(CPM+1)` |
|---|---:|---:|---:|
| `Ascl1` | `-0.241` | `-0.847` | `10.34` |
| `Dll3` | `+1.322` | `+2.155` | `5.74` |
| `Neurod1` | `+1.980` | `+2.465` | `3.25` |
| `Neurod4` | `+0.928` | `+2.523` | `1.98` |
| `Tcf15` | `+0.000` | `+0.247` | `0.04` |
| `Nhlh1` | `-0.038` | `-0.393` | `0.12` |
| `Sez6` | `-1.478` | `-1.515` | `6.36` |
| `Cd276` | `-0.015` | `-0.567` | `5.69` |
| `Foxp3` | `-0.187` | `+0.425` | `1.32` |
| `Pdcd1` | `+0.000` | `+0.428` | `0.37` |
| `Ctla4` | `+0.000` | `+0.424` | `0.19` |
| `Cd8a` | `+0.000` | `+0.814` | `0.40` |
| `Cd3e` | `+0.000` | `+0.000` | `0.00` |
| `Gzmb` | `+0.000` | `+0.865` | `0.39` |
| `B2m` | `+0.943` | `+2.637` | `4.42` |
| `H2-K1` | `-2.063` | `+0.995` | `4.17` |

## Mandatory Limitations & Clinical Scope Disclosures
1. **Public GEO lacks per-patient radiographic `PR/SD/PD` and `PFS` outcomes**: `H3` evaluates objective molecular `TFx` clearance (`C1D1 -> C1D15`), which the authors link to PFS (`11.7 vs 1.9 mo`), rather than unpublished individual CT-scan labels.
2. **Single-patient (`H6` `N=2`, `H8` `N=1`) and small-replicate (`H7` `n=2 vs 2` / `n=1 vs 2`) boundaries**: `H6`, `H7`, and `H8` test gene-set specificity against expression-matched random panels — they do NOT constitute population-level clinical replication.
3. **APEX inferred expression is model-derived from plasma `H3K4me3`/`H3K36me3` chromatin**, not direct tumor mRNA; `HLA-A/B/C`, `TAP1/2`, `CD4`, `HLA-DRA`, `FOXP3`, and `CD79A` are absent from the deposited APEX matrix.
4. **Strictly non-clinical research audit**: zero diagnostic, prognostic, or therapeutic recommendation.
