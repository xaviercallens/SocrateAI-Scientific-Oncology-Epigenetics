# Loop 19 Facts — Single-Cell Tumor Deconvolution of HPV Vaccine (`PRGN-2009`) ± Single-Dose Pembrolizumab (`GSE350364`)

- **Date**: `2026-12-23` | **Seed**: `20261223` | **Runtime**: `224.46 s`
- **Dataset & Trials**: `GSE350364` (released `2026-12-18`; C. Sievers, C. Allen (NCI / NIH Clinical Center); non-randomized sequential trials `NCT04432597` [`PRGN-2009` monotherapy] & `NCT05996523` [`PRGN-2009` + single-dose pembrolizumab 200 mg] in newly diagnosed p16+ HPV+ oropharyngeal squamous cell carcinoma).
- **Single-cell QC & Pairing**: `68` 10x Genomics `.h5` biopsies across `35` patients (`33` complete `Pre[A] -> Post[B]` pairs: `18` Combo [`18` `GPL24676`] vs `15` Vaccine alone [`9` `GPL24676`, `5` `GPL21290`, `1` cross-platform]); **`468,930` / `680,000` QC-pass cells** (`min_n_cells_qc = 4`; `1` biopsies `< 100` QC-pass cells, `1` pairs excluded from compartment analyses; `T_CD8=75,343`, `T_CD4=126,410` [strict `CD4+IL7R>0`: `84,479`], `B_PLASMA=70,019`, `MYELOID=26,078`, `EPITHELIAL=81,012`, `STROMA_ENDO=25,163`, `OTHER=64,905`).
- **Overall verdict**: **`MIXED (2/10 CONFIRMED)`**

## Pre-Registered Hypothesis Scorecard (`H1–H10`)

| ID | Hypothesis | Key Numeric Result | Verdict |
|---|---|---|---|
| **H1** | Combo (`n=18`) whole-tumor `B > A` on `CYT_8` & `ISG_IFN_12` | `CYT_8`: `Δ=+0.6235` (`p=0.0510/0.0005`); `ISG_IFN_12`: `Δ=+0.3670` (`p=0.0415/0.0005`) | **NOT_CONFIRMED** |
| **H2** | 2-arm `DiD` (`Combo` vs `Vaccine`) on `CYT_8`/`ISG_IFN_12` (Bonf `0.025` + `GPL24676`) | `CYT_8` `DiD=+0.6660` (`p=0.0575/0.0005`; `GPL24676` `DiD=+0.9319`, `p=0.0325`); `ISG_IFN_12` `DiD=-0.1056` (`p=0.5912/0.1429`; `GPL24676` `DiD=+0.5747`, `p=0.0500`) | **NOT_CONFIRMED** |
| **H3** | Vaccine monotherapy (`n=15`) paired `B > A` (`CYT_8`/`ISG_IFN_12`, Bonf `0.025`) | `CYT_8`: `Δ=-0.0425` (`p=0.6002/0.9990`); `ISG_IFN_12`: `Δ=+0.4726` (`p=0.1439/0.0055`) | **NOT_CONFIRMED** |
| **H4** | Cross-loop lymphoid panels (`TLS_CXCL13_6`, `LICENSE_4`, `LN_20`, `>=2/3` at `0.0167`) | `TLS_CXCL13_6` `Δ=+0.4061` (`p=0.1724/0.0045`); `LICENSE_4` `Δ=+0.1014` (`p=0.3163/0.1649`); `LN_20` `Δ=+0.1089` (`p=0.2879/0.0225`) | **NOT_CONFIRMED** |
| **H5** | Single-cell `CD8+ T` fraction (`>=100` QC cells/biopsy; `Combo B > A` & `DiD > 0`) | `T_CD8` frac (`n=18 vs 14`): Combo `0.155 -> 0.187` (`Δ=+0.0325`, `p=0.1074`), Vaccine `Δ=-0.0208`, `DiD=+0.0533` (`p=0.0500`; `GPL24676` `DiD=+0.0738`, `p=0.0215`) | **NOT_CONFIRMED** |
| **H6** | Pure `CD8+ T-cell` intrinsic activation (`n=16` Combo, `13` Vac pairs) | `CYT_8`: Combo `Δ=+0.0736` (`p=0.2159/0.0175`), `DiD=-0.0052` (`p=0.5177`); `ISG_IFN_12`: Combo `Δ=+0.2136` (`p=0.2134/0.0005`), `DiD=+0.1928` (`p=0.3088`) | **NOT_CONFIRMED** |
| **H7** | Pure `Epithelial` tumor-intrinsic (`n=15` Combo, `14` Vac pairs, `>=1/3` at `0.0167`) | **`MHCI_APM_6`**: Combo `Δ=+0.6159` (`14/15` up, `p=0.0005/0.0005`), Vaccine flat `Δ=+0.0336` (`p=0.4333`), **2-arm `DiD=+0.5824` (`p=0.0255/0.0005`; `GPL24676` `DiD=+0.7633`, `p=0.0100`)**; `PROLIF_10` Combo `Δ=-0.3945` (`p=0.0340`), **2-arm `DiD=-0.8112` (`p=0.0125`; `GPL24676` `-1.0163`, `p=0.0095`)** | **CONFIRMED** |
| **H8** | Pure `Myeloid` reprogramming (`n=14` Combo, `13` Vac pairs) | `IFNG_CHEMO_4` Combo `Δ=+0.8087` (`p=0.0260/0.0005`, 2-arm `DiD=+0.7703`, `p=0.0445`); `ISG_IFN_12` Combo `Δ=+0.4097` (`p=0.0835/0.0005`) | **NOT_CONFIRMED** |
| **H9** | Deconvolution (`Δ_bulk CYT_8` vs `Δ_frac CD8`) & **uncentered** tech-drift adjustment | `rho(bulk, frac_CD8) = +0.837` (`n=18`, `p=0.0005`); matched `n=16` `R²(frac)=0.552` vs `R²(intr)=0.529` (joint `0.654`); uncentered `E[Δ | Δ_tech=0]`: `CYT_8 β0=+0.4902` (`p_1s=0.1147`), `ISG_IFN_12 β0=+0.2723` (`p_1s=0.1080`) | **NOT_CONFIRMED** |
| **H10** | Baseline balance & strict `GPL24676`-only (`18 vs 9`) invariance | Checked `['H7']` (`1/1` pass; **note**: `H7` primary gate is single-arm Combo, natively 100% `GPL24676`, non-vacuously corroborated by 2-arm `GPL24676` `DiD` on epithelial `MHCI_APM_6` `+0.763, p=0.0100`) | **CONFIRMED** |

## Critical Forensic Findings & Confounding Audit

1. **True tumor-intrinsic epithelial antigen-presentation remodeling (`H7` CONFIRMED — corroborated in 2-arm `DiD` & `GPL24676`-only)**: Stripping all immune and stromal cells reveals that pure malignant epithelial cells upregulate `MHCI_APM_6` (`HLA-A/B/C, B2M, TAP1/2`) in **`14/15`** `PRGN-2009 + pembrolizumab` patients (`Δ = +0.6159`, `p_perm = 0.0005`, `p_panel = 0.0005`), remain **completely flat under `PRGN-2009` monotherapy** (`n = 14`, `Δ = +0.0336`, `p_perm = 0.4333`), and pass 2-arm `DiD` on both all-29 (`DiD = +0.5824`, `p = 0.0255/0.0005`) and `GPL24676`-only (`DiD = +0.7633`, `p = 0.0100/0.0005`). Pure epithelial `PROLIF_10` simultaneously falls relative to vaccine alone (`all DiD = -0.8112`, `p = 0.0125`; `GPL24676 DiD = -1.0163`, `p = 0.0095`), and exploratory viral `HPV16-E6/E7` transcripts drop inside pure epithelial cells (`Combo Δ = -1.1023`, `p = 0.0245` vs `Vaccine Δ = +0.8153`, `all DiD = -1.9176`, `p = 0.0045`; `GPL24676 DiD = -1.6499`, `p = 0.0095`).
2. **Severe 4-fold inter-trial sequencing-depth imbalance & `GPL21290` cell-count drift (`d_log10_ncells` `t = +6.27`, `p = 1.00e-06`)**: Even on the identical `GPL24676` platform, baseline `median_umi_A` is **~4× higher** in Combo (`NCT05996523`: `5284` UMIs/cell) than in Vaccine monotherapy (`NCT04432597`: `1397`, `MW p = 3.47e-05`). Moreover, all `68` `.h5` files contain exactly `10,000` raw barcodes (`680,000` total; `1` biopsy `< 100` QC-pass cells: `106A` with `4` cells). Across all `15` Vaccine pairs (mixing `GPL21290` + `GPL24676`), random expressed genes drift upward by **`+0.220` to `+0.230`** (`log2(CPM+1)`), driven by `d_log10_ncells` (`ISG_IFN_12` OLS `t = +6.27`, `p = 1.00e-06`) and shifting the all-33 `DiD` random-panel null median to **`-0.221`** — collapsing back to `-0.029` on `GPL24676`-only (`18 vs 9`), where `CYT_8` (`+0.932`, `p = 0.0325`), `ISG_IFN_12` (`+0.575`, `p = 0.0500`), and `T_CD8` cell fraction (`+0.0738`, `p = 0.0215`) all turn nominally positive.
3. **Bulk-vs-Single-Cell deconvolution & single-gene superiority**: Across Combo pairs, bulk `CYT_8` shifts track `CD8+ T-cell` fractional influx tightly (`rho = +0.837`, `p = 0.0005`; matched `n=16` `R²(frac) = 0.552`, `R²(intrinsic CD8) = 0.529`, joint `R² = 0.654`), whereas intrinsic `CYT_8` inside pure `CD8+` T cells barely moves (`Δ = +0.0736`, `p = 0.2159`). Meanwhile, plain single genes **`CD8A`** (`Combo +0.713, p=0.0440`; `GPL24676 DiD +1.228, p=0.0120`), **`CXCL9`** (`Combo +1.273, p=0.0095`; `GPL24676 DiD +1.834, p=0.0085`), and **`CXCL13`** (`GPL24676 DiD +1.453, p=0.0350`) outperform multi-gene `CYT_8`, `IFNG_CHEMO_4`, and `TLS_CXCL13_6`.

## Pure-Compartment Deconvolution Table (`H6–H8`, Biopsies `>= 100` QC Cells & `>= 20` Compartment Cells)

| Compartment / Module | `n` (Combo / Vac) | Combo `Δ(B−A)` (`p_perm`/`p_panel`) | Vaccine `Δ(B−A)` (`p_perm`/`p_panel`) | 2-Arm `DiD` All (`p_perm`/`p_panel`) | 2-Arm `DiD` `GPL24676` (`p_perm`/`p_panel`) |
|---|---|---|---|---|---|
| `T_CD8` / `CYT_8` | `16/13` | `+0.074` (`0.2159`/`0.0175`) | `+0.079` (`0.0960`/`0.1569`) | `-0.005` (`0.5177`/`0.4048`) | `+0.035` (`0.4188`/`0.2519`) |
| `T_CD8` / `ISG_IFN_12` | `16/13` | `+0.214` (`0.2134`/`0.0005`) | `+0.021` (`0.4533`/`0.3278`) | `+0.193` (`0.3088`/`0.0230`) | `+0.334` (`0.2054`/`0.0020`) |
| `T_CD8` / `T_ACT_EXH_6` | `16/13` | `+0.261` (`0.1269`/`0.0005`) | `-0.006` (`0.5132`/`0.7676`) | `+0.267` (`0.1714`/`0.0060`) | `+0.357` (`0.1484`/`0.0010`) |
| `T_CD8` / `CHECKPOINT_5` | `16/13` | `+0.053` (`0.3443`/`0.2159`) | `+0.040` (`0.3848`/`0.3083`) | `+0.013` (`0.4968`/`0.5177`) | `+0.034` (`0.4423`/`0.4118`) |
| `EPITHELIAL` / `MHCI_APM_6` | `15/14` | `+0.616` (`0.0005`/`0.0005`) | `+0.034` (`0.4333`/`0.8841`) | `+0.582` (`0.0255`/`0.0005`) | `+0.763` (`0.0100`/`0.0005`) |
| `EPITHELIAL` / `ISG_IFN_12` | `15/14` | `+0.452` (`0.0515`/`0.0005`) | `+0.209` (`0.3248`/`0.0900`) | `+0.243` (`0.2989`/`0.0010`) | `+0.664` (`0.0600`/`0.0005`) |
| `EPITHELIAL` / `PROLIF_10` | `15/14` | `-0.395` (`0.0340`/`0.0005`) | `+0.417` (`0.9040`/`1.0000`) | `-0.811` (`0.0125`/`0.0005`) | `-1.016` (`0.0095`/`0.0005`) |
| `MYELOID` / `IFNG_CHEMO_4` | `14/13` | `+0.809` (`0.0260`/`0.0005`) | `+0.038` (`0.4168`/`0.6182`) | `+0.770` (`0.0445`/`0.0005`) | `+0.786` (`0.0595`/`0.0005`) |
| `MYELOID` / `ISG_IFN_12` | `14/13` | `+0.410` (`0.0835`/`0.0005`) | `+0.096` (`0.3543`/`0.5367`) | `+0.314` (`0.2109`/`0.0005`) | `+0.428` (`0.1509`/`0.0005`) |
| `MYELOID` / `MHCI_APM_6` | `14/13` | `+0.291` (`0.0200`/`0.0030`) | `+0.056` (`0.3198`/`0.8676`) | `+0.235` (`0.1044`/`0.0025`) | `+0.346` (`0.0400`/`0.0020`) |

## Whole-Tumor Pseudobulk & Single-Gene Comparison (All 33 Pairs vs `GPL24676`-Only 27 Pairs)

| Module / Single Gene | Combo `Δ(B−A)` (`p_perm`/`p_panel`, `null_med`) | Vaccine `Δ(B−A)` (`p_perm`/`p_panel`, `null_med`) | `DiD` All 33 (`p_perm`/`p_panel`, `null_med`) | `DiD` `GPL24676` 27 (`p_perm`/`p_panel`) |
|---|---|---|---|---|
| `CYT_8` | `+0.623` (`0.0510`/`0.0005`, `+0.016`) | `-0.043` (`0.6002`/`0.9990`, `+0.220`) | `+0.666` (`0.0575`/`0.0005`, `-0.207`) | `+0.932` (`0.0325`/`0.0005`) |
| `ISG_IFN_12` | `+0.367` (`0.0415`/`0.0005`, `+0.013`) | `+0.473` (`0.1439`/`0.0055`, `+0.230`) | `-0.106` (`0.5912`/`0.1429`, `-0.221`) | `+0.575` (`0.0500`/`0.0005`) |
| `IFNG_CHEMO_4` | `+1.004` (`0.0150`/`0.0005`, `-0.008`) | `+0.398` (`0.1869`/`0.0860`, `+0.246`) | `+0.606` (`0.1709`/`0.0005`, `-0.242`) | `+1.318` (`0.0245`/`0.0005`) |
| `CHECKPOINT_5` | `+0.340` (`0.1254`/`0.0060`, `-0.001`) | `+0.358` (`0.2054`/`0.1939`, `+0.260`) | `-0.018` (`0.5087`/`0.0820`, `-0.245`) | `+0.552` (`0.1009`/`0.0030`) |
| `TLS_CXCL13_6` | `+0.406` (`0.1724`/`0.0045`, `+0.015`) | `+0.128` (`0.4398`/`0.8366`, `+0.243`) | `+0.278` (`0.3123`/`0.0030`, `-0.215`) | `+0.607` (`0.1709`/`0.0040`) |
| `LICENSE_4` | `+0.101` (`0.3163`/`0.1649`, `+0.004`) | `+0.394` (`0.2634`/`0.1264`, `+0.227`) | `-0.293` (`0.6937`/`0.6172`, `-0.231`) | `+0.170` (`0.3208`/`0.0994`) |
| `LN_20` | `+0.109` (`0.2879`/`0.0225`, `-0.002`) | `+0.212` (`0.2059`/`0.5942`, `+0.228`) | `-0.104` (`0.6327`/`0.0600`, `-0.228`) | `+0.045` (`0.4578`/`0.1134`) |
| `MHCI_APM_6` | `+0.351` (`0.0170`/`0.0145`, `+0.034`) | `+0.256` (`0.2394`/`0.3133`, `+0.199`) | `+0.095` (`0.3918`/`0.0780`, `-0.154`) | `+0.522` (`0.0180`/`0.0070`) |
| `PROLIF_10` | `-0.201` (`0.1439`/`0.0040`, `+0.014`) | `+0.282` (`0.8921`/`0.6092`, `-0.261`) | `-0.483` (`0.0395`/`0.0280`, `+0.264`) | `-0.516` (`0.0255`/`0.0005`) |
| Single `CD8A` | `+0.713` (`0.0440`/—) | `-0.083` (`0.6142`/—) | `+0.796` (`0.0510`/—) | `+1.228` (`0.0120`/—) |
| Single `IFNG` | `+0.592` (`0.0760`/—) | `-0.239` (`0.8041`/—) | `+0.830` (`0.0515`/—) | `+0.733` (`0.1119`/—) |
| Single `CXCL9` | `+1.273` (`0.0095`/—) | `+0.551` (`0.2309`/—) | `+0.722` (`0.1864`/—) | `+1.834` (`0.0085`/—) |
| Single `CXCL13` | `+0.608` (`0.1274`/—) | `-0.190` (`0.6882`/—) | `+0.798` (`0.1089`/—) | `+1.453` (`0.0350`/—) |
| Single `CD274` | `+0.073` (`0.3658`/—) | `+0.646` (`0.0575`/—) | `-0.574` (`0.9070`/—) | `-0.047` (`0.5402`/—) |
| Single `MKI67` | `-0.110` (`0.3073`/—) | `-0.058` (`0.3693`/—) | `-0.052` (`0.4288`/—) | `-0.320` (`0.1774`/—) |
| Single `LTB` | `+0.095` (`0.4218`/—) | `-0.227` (`0.9030`/—) | `+0.322` (`0.2704`/—) | `+0.132` (`0.4543`/—) |
| Single `STAB1` | `-0.027` (`0.4518`/—) | `+0.437` (`0.8901`/—) | `-0.464` (`0.1219`/—) | `+0.058` (`0.5832`/—) |

## Single-Cell Compartment Fractions (`Pre -> Post`, `H5`, `n=18` Combo vs `14` Vac with `>= 100` QC Cells)

| Compartment | Combo `Pre -> Post` (`Δ`, `p_perm`) | Vaccine `Pre -> Post` (`Δ`, `p_perm`) | `DiD` All (`p_perm`) | `DiD` `GPL24676` (`p_perm`) |
|---|---|---|---|---|
| `T_CD8` | `0.1545 -> 0.1870` (`+0.0325`, `0.1074`) | `0.1322 -> 0.1114` (`-0.0208`, `0.9135`) | `+0.0533` (`0.0500`) | `+0.0738` (`0.0215`) |
| `T_CD4` | `0.2358 -> 0.2666` (`+0.0308`, `0.1864`) | `0.2490 -> 0.2613` (`+0.0123`, `0.3068`) | `+0.0186` (`0.3458`) | `+0.0230` (`0.3478`) |
| `B_PLASMA` | `0.1199 -> 0.1405` (`+0.0206`, `0.2184`) | `0.1718 -> 0.1520` (`-0.0199`, `0.7341`) | `+0.0404` (`0.1579`) | `+0.0106` (`0.3893`) |
| `MYELOID` | `0.0741 -> 0.0630` (`-0.0110`, `0.6737`) | `0.0491 -> 0.0519` (`+0.0028`, `0.3843`) | `-0.0138` (`0.6802`) | `+0.0019` (`0.4253`) |
| `EPITHELIAL` | `0.1942 -> 0.1169` (`-0.0773`, `0.0930`) | `0.1684 -> 0.2013` (`+0.0329`, `0.8496`) | `-0.1102` (`0.0560`) | `-0.1165` (`0.0560`) |
| `STROMA_ENDO` | `0.0614 -> 0.0819` (`+0.0206`, `0.2469`) | `0.0384 -> 0.0717` (`+0.0333`, `0.0460`) | `-0.0128` (`0.6392`) | `+0.0078` (`0.4738`) |
| `T_CD4_strict` | `0.1977 -> 0.2225` (`+0.0248`, `0.2079`) | `0.1184 -> 0.1391` (`+0.0207`, `0.1114`) | `+0.0041` (`0.4768`) | `+0.0076` (`0.4513`) |

## Baseline Balance (`Pre [A]` Between Non-Randomized Sequential Trials)

| Baseline (`A`) Metric | All 33: Combo vs Vaccine (`MW p_2s`) | `GPL24676` 27: Combo vs Vaccine (`MW p_2s`) |
|---|---|---|
| `CYT_8_A` | `5.6527` vs `6.0828` (`p=0.4159`) | `5.6527` vs `6.2273` (`p=0.3413`) |
| `ISG_IFN_12_A` | `5.9475` vs `5.6265` (`p=0.6776`) | `5.9475` vs `6.0414` (`p=0.7381`) |
| `TLS_CXCL13_6_A` | `5.7221` vs `5.9111` (`p=0.6001`) | `5.7221` vs `6.3079` (`p=0.3681`) |
| `frac_T_CD8_A` | `0.1545` vs `0.1400` (`p=1.0000`) | `0.1545` vs `0.1540` (`p=0.7381`) |
| `frac_EPITHELIAL_A` | `0.1942` vs `0.2072` (`p=0.5269`) | `0.1942` vs `0.1878` (`p=0.4558`) |
| `n_cells_A` | `6007.9444` vs `6636.4000` (`p=0.9567`) | `6007.9444` vs `7748.6667` (`p=0.4558`) |
| `median_umi_A` | `5284.0278` vs `1316.0333` (`p=1.16e-06`) | `5284.0278` vs `1397.4444` (`p=3.47e-05`) |

## Key Caveats & Limitations
- **Non-randomized sequential trials & 4× UMI depth gap**: `NCT04432597` (`PRGN-2009` alone) and `NCT05996523` (`PRGN-2009` + single-dose pembrolizumab) are non-randomized sequential trials with a ~4× baseline `median_umi_A` gap (`5284` vs `1397` even inside `GPL24676`, `p = 3.47e-05`), so two-arm `DiD` comparisons represent observational cross-trial contrasts rather than randomized causal estimates.
- **Missing clinical endpoints**: Public GEO `GSE350364` does **not** include patient-level pathologic/radiographic response, HPV clearance, recurrence, or survival outcomes.
- **`T_CD4` dropout sensitivity**: Locked primary `T_CD4` gating (`CD3+ & CD8==0`) classifies `126,410` cells (absorbing low-UMI `CD8`-dropout T cells preferentially in lower-UMI vaccine samples); requiring `(CD4 + IL7R) > 0` retains `84,479` cells (`T_CD4_strict` reported in the table above).
- **`H10` single-arm scope**: Because `H7` is the sole single-arm primary confirmation in `{H1, H2, H4, H5, H6, H7, H8}` and all Combo biopsies are natively on `GPL24676`, `H10` is non-vacuously corroborated by the 2-arm `GPL24676`-only `DiD` on epithelial `MHCI_APM_6` (`+0.763, p = 0.0100`) and `PROLIF_10` (`-1.016, p = 0.0095`).
- Non-clinical research audit only; no clinical, diagnostic, prognostic, or therapeutic claim is made.
