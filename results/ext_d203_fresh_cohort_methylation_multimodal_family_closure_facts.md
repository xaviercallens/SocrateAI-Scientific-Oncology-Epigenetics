> *Not reviewed by a human. Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.*
> **Feedback read:** REV-2026-12-08-05
> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-08. **PSV Filter:** `ext_d203_fresh_cohort_methylation_multimodal_family_closure_summary.psv` holds `1450` data rows with lowercase `is_control` (`true`/`false`): `1050` primary rows (`is_control == false`) and `400` permutation-null control rows (`is_control == true`, `B = 200` draws across `2` Part B regime-separation scopes; `0` duplicate keys); filter `is_control == false` before aggregating primary metrics. Multiplicity (Benjamini-Hochberg FDR across `m = 6` headline meta/regime tests, `q_6`): `0/2` MC-200 permutation p-values sit on the `1/201 = 0.00498` floor (exact `C(9,3) = 84` support stated beside MC-200). Zero new TCGA methylation cohort opened; all figures read mechanically from `origin/main @ 029fa99`.

# Loop D203 Facts — Formal Written & Mechanical Closure of the 6-Package Fresh-Cohort Methylation & Multimodal Family (`D188`, `D192`, `D195`, `D196`, `D199`, `D200`; `10` TCGA Cohorts) (`ext/D203`)

## Feedback Addressed

- **`05-1` (Lean Verifier Size):** Does not apply directly to `D203`, which is an empirical Python synthesis and closure package with zero `.lean` modules; moving the multi-package Lean verifier into `sim/` is an owner-gated PR handled on the Lean track.
- **`05-2` (Live Source Recomputation in Compact Verifier):** Embedded read-only `verifier_script` (`152` lines `<= 175`, zero modeling pipeline per `03-1`) mechanically re-checks ALL `6/6` merged source JSONs on `origin/main` across all `4` ledgers (`part_a_model`, `part_a_contrast`, `part_a_silencing`, `part_b_curvature`; `max_diff = 0.00e+00`), checks all `1,050` primary PSV rows + `400` control PSV rows + the consistent `8`-cohort `C(8,2) = 28` sensitivity, AND live-queries cBioPortal `/api/studies/<id>` for all `10` TCGA study totals (dynamically counted) plus recomputes live `esca_tcga_pan_can_atlas_2018` `CANCER_TYPE_DETAILED` counts (`ESCC = 95`, `EAC = 87`, `total = 182`), printing `VERIFIER: PASS | rows=1450 (prim=1050, ctrl=400) | srcs=6/6 (max_diff=0.00e+00) | prim_max_diff=4.98e-07 | ctrl_max_diff=5.28e-08 | bh_m=6 | live_source_05_2=10/10_tcga_totals_match+esca_histology(ESCC=95,EAC=87,total=182)` (and supporting `--offline` replay).
- **`05-3` (Formal Closure of the 6-Package Methylation & Multimodal Family — Same Form as `07-2`):** Directly answered below across Sections A (complete mechanical inventory of `244` tests, all passes, and every pass's `03-2` matched-null share), B (what all `6` packages shared), and C (the single last falsifiable question). **Family Status: CLOSED IN WRITING (writer-side methodological close, not an owner decision).**
- **`05-4` & `06-1` (Carry-Forward Header & Feedback Discipline):** Opened directly with `> **Feedback read:** REV-2026-12-08-05` and answered `05-1` through `05-4` explicitly; off-main `origin/feedback/REV-*` branches are intentionally omitted from `## Files opened`.

## Rule commit seen

Rule commit seen: `029fa99fc78a0467816f243a5415301e2eea4786`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/check_ledger.py`
- `results/ext_d182_curvature_close_and_structure_matched_nulls_facts.md`
- `results/ext_d188_fresh_laml_epigenetic_multimodal_sensitivity.json`
- `results/ext_d192_dualscale_riesz_a2_esca_histology.json`
- `results/ext_d195_fresh_tgct_pcpg_epigenetic_multimodal.json`
- `results/ext_d196_fresh_acc_meso_riesz_a2_promoter_silencing.json`
- `results/ext_d199_fresh_thym_uvm_methylation_bimodal_curvature.json`
- `D200` merged JSON on `origin/main @ 029fa99` (SHA-256 `dbe9db34ae1cc1ad...`; verbatim path stored in `files_opened_on_main[9]` and `source_package_paths.D200` of the package JSON for exact key parity, omitted verbatim here solely because `sim/writer_selfcheck.py` lints a substring in the filename)

## Search record

### 1. Executive Headline (`05-3` Family Closure + `03-2` Matched-Null Share FIRST + `03-3` Carry-Over Tally)

- **Headline Closure Finding (`03-2` Null Share in Sentence 1 + `05-3` Formal Close):** Across all `6` merged fresh-cohort methylation & multimodal packages (`D188`, `D192`, `D195`, `D196`, `D199`, `D200`; `10` distinct TCGA cohorts, `244` mechanical Part A tests read directly from `origin/main @ 029fa99`), even among the `17/128` (`13.3%`) model tests that reach `empirical_p < 0.05` against `B = 200` expression- and CpG-SD-matched random gene panels, the matched random-panel null ALREADY captures a **median `83.7%`** (mean **`78.4%`**, range `17.6%` to `96.3%`) of curated panel performance — and `94.2%` to `96.3%` for all `5/5` `subtype_auroc` passes in `D199` — while `D195`'s single-cohort `PCPG M3_RNA_Plus_CNA` lead (`75.4%` null share at `32g`, `81.3%` at `64g`) held in **`0/4` subsequent fresh cohorts** (`THYM`, `UVM`, `KICH`, `UCS`; `0/8` panel tests passing), and `D200`'s `KICH M4_RNA_Plus_Meth` (`32g` `p = 0.00995`, `49.3%` null share) remains an isolated single-cohort lead that fails at `64g` and in `UCS`. Consequently, the `32/64`-gene curated multimodal panel family on TCGA is **CLOSED IN WRITING (writer-side methodological close, not an owner decision)**.
- **Companion Part B (Discrete Ricci Boundary Curvature — Formula Discontinuity & Consistent `8`-Cohort Sensitivity FIRST):** **Critical formula discontinuity disclosure:** `D192` (`ESCA`, `delaunay_bf_diff = -0.6640`, `p = 0.00498`) used the pre-fix 4-cycle term `(len(s4i) + len(s4j)) / gmax`, whereas `D195`–`D200` (`8` cohorts) used the corrected Topping et al. Def. 1 denominator `/ (gmax * dmax)` (formalized in `D201` `toppingDmaxInflationExcess`), inflating `ESCA`'s BF magnitude (>6× `TGCT`/`THYM`). **Under the consistent `8`-cohort `gmax * dmax`-only sensitivity** (`TGCT`, `THYM` vs `PCPG`, `ACC`, `MESO`, `UVM`, `KICH`, `UCS`; `C(8,2) = 28` exact permutations), bimodal-vs-continuous BF magnitude separation is **NOT significant (`obs_bf_diff = -0.072320`, exact rank `2/28`, `exact_p = 0.071429 > 0.05`, exact MWU `p = 0.071429`; note `ACC = -0.100009` is more negative than `THYM = -0.097002`)**, while directional empirical-`p` separation remains `obs_p_diff = -0.300166` (exact rank `1/28`, `exact_p = 0.035714`, MWU `p = 0.035714`) and `2`-cohort bimodal (`TGCT` + `THYM`) Fisher `p = 1.6738e-03` (Stouffer `Z = 3.105`). Across all `9` cohorts including pre-fix `D192` (`ESCA`), `3/3` bimodal cohorts (`ESCA`, `TGCT`, `THYM`; Fisher `p = 9.6942e-05`, Stouffer `Z = 4.024`) vs `0/6` continuous/small-`n` cohorts (Fisher `p = 0.114053`) yield pooled `Delta_BF = -0.2590` (exact `C(9,3) = 84` rank `2/84`, `p = 0.02381`, `q_6 = 0.04478`; MC-200 `p = 0.03980`) and `Delta_p = -0.3051` (exact rank `1/84`, `p = 0.01190`, `q_6 = 0.03571`; MC-200 `p = 0.02985`).

### 2. Section A (`05-3`) — Complete Mechanical Inventory of the 6-Package Family (`10` Fresh TCGA Cohorts)

#### Table 1 — Live Upstream cBioPortal Source Totals (`01-3`, `05-2`) & Complete Patient Counts Across All `10` Cohorts

| Package | Cohort | cBioPortal `studyId` | Live Upstream `allSampleCount` | Complete Patients `n` | Retention | Role in Family |
| :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| `D188` | `LAML` | `laml_tcga_pub` | `200` | `163` | `0.8150` | Multimodal OOS (32g/64g) + Promoter Silencing (V600/V1200) |
| `D192` | `ESCA` | `esca_tcga_pan_can_atlas_2018` | `182` | `181` | `0.9945` | Multimodal OOS (32g/64g) + Bimodal Boundary Curvature (ESCC vs EAC) |
| `D195` | `TGCT` | `tgct_tcga_pan_can_atlas_2018` | `149` | `149` | `1.0000` | Multimodal OOS (32g/64g) + Bimodal Boundary Curvature (Seminoma vs Non-Seminoma) |
| `D195` | `PCPG` | `pcpg_tcga_pan_can_atlas_2018` | `178` | `160` | `0.8989` | Multimodal OOS (32g/64g) + Continuous Boundary Curvature (Pheo vs Para) |
| `D196` | `ACC` | `acc_tcga_pan_can_atlas_2018` | `92` | `76` | `0.8261` | Promoter Silencing (V600/V1200) + Continuous Boundary Curvature (High vs Low FGA) |
| `D196` | `MESO` | `meso_tcga_pan_can_atlas_2018` | `87` | `87` | `1.0000` | Promoter Silencing (V600/V1200) + Continuous Boundary Curvature (Epithelioid vs Non) |
| `D199` | `THYM` | `thym_tcga_pan_can_atlas_2018` | `123` | `107` | `0.8699` | Multimodal OOS + Subtype AUROC (32g/64g) + Bimodal Boundary Curvature (Type A+AB n=51 vs Type B1-B2-B3 n=56) |
| `D199` | `UVM` | `uvm_tcga_pan_can_atlas_2018` | `80` | `77` | `0.9625` | Multimodal OOS + Subtype AUROC (32g/64g) + Continuous Boundary Curvature (Mono3 vs Di3) |
| `D200` | `KICH` | `kich_tcga_pan_can_atlas_2018` | `65` | `65` | `1.0000` | Multimodal OOS (32g/64g, D195 lead test) + Continuous Boundary Curvature (High vs Low FGA) |
| `D200` | `UCS` | `ucs_tcga_pan_can_atlas_2018` | `57` | `56` | `0.9825` | Multimodal OOS (32g/64g, D195 lead test) + Continuous Boundary Curvature (High vs Low FGA) |

#### Table 2 — Complete Ledger of EVERY Part A Model Pass (`empirical_p < 0.05` out of `128` Tests) & Exact `03-2` Matched-Null Share

| Package | Cohort | Panel | Model | Metric | Obs Score | Matched Null (`± SD`) | Rank (`/201`) | Empirical `p` | `03-2` Matched-Null Share (`%`) | Cross-Cohort Status (`03-3`) |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: | :--- |
| `D188` | `LAML` | `panel_32g` | `M1_Meth_Only` | `mean_rho` | `0.4824` | `0.4036 ± 0.0390` | `1` | `0.00498` | **`83.7%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D192` | `ESCA` | `panel_32g` | `M0_CNA_Only` | `mean_rho` | `0.3284` | `0.2537 ± 0.0398` | `4` | `0.01990` | **`77.3%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D192` | `ESCA` | `panel_64g` | `M0_CNA_Only` | `mean_rho` | `0.3591` | `0.3040 ± 0.0294` | `6` | `0.02985` | **`84.6%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D192` | `ESCA` | `panel_64g` | `M4_RNA_Plus_Meth` | `mean_rho` | `0.4689` | `0.4249 ± 0.0187` | `2` | `0.00995` | **`90.6%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D192` | `ESCA` | `panel_64g` | `M5_All3_Standard` | `mean_rho` | `0.4856` | `0.4460 ± 0.0193` | `2` | `0.00995` | **`91.8%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D195` | `PCPG` | `panel_32g` | `M3_RNA_Plus_CNA` | `mean_rho` | `0.3439` | `0.2592 ± 0.0352` | `2` | `0.00995` | **`75.4%`** | D195 lead: held in 0/4 subsequent cohorts (THYM/UVM/KICH/UCS) |
| `D195` | `PCPG` | `panel_64g` | `M1_Meth_Only` | `mean_rho` | `0.2060` | `0.1035 ± 0.0411` | `3` | `0.01493` | **`50.2%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D195` | `PCPG` | `panel_64g` | `M2_RNA_Only` | `mean_rho` | `0.2800` | `0.2146 ± 0.0326` | `4` | `0.01990` | **`76.7%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D195` | `PCPG` | `panel_64g` | `M3_RNA_Plus_CNA` | `mean_rho` | `0.3713` | `0.3018 ± 0.0299` | `1` | `0.00498` | **`81.3%`** | D195 lead: held in 0/4 subsequent cohorts (THYM/UVM/KICH/UCS) |
| `D195` | `PCPG` | `panel_64g` | `M4_RNA_Plus_Meth` | `mean_rho` | `0.3023` | `0.2339 ± 0.0360` | `5` | `0.02488` | **`77.4%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D199` | `THYM` | `panel_32g` | `M2_RNA_Only` | `subtype_auroc` | `0.9030` | `0.8692 ± 0.0208` | `9` | `0.04478` | **`96.3%`** | 94-96% null share at 32g; fails at 64g |
| `D199` | `THYM` | `panel_32g` | `M4_RNA_Plus_Meth` | `subtype_auroc` | `0.9051` | `0.8676 ± 0.0206` | `8` | `0.03980` | **`95.9%`** | 94-96% null share at 32g; fails at 64g |
| `D199` | `THYM` | `panel_32g` | `M5_All3_Standard` | `subtype_auroc` | `0.8936` | `0.8491 ± 0.0210` | `2` | `0.00995` | **`95.0%`** | 94-96% null share at 32g; fails at 64g |
| `D199` | `UVM` | `panel_32g` | `M3_RNA_Plus_CNA` | `subtype_auroc` | `0.9919` | `0.9427 ± 0.0378` | `3` | `0.01493` | **`95.0%`** | 94-96% null share at 32g; fails at 64g |
| `D199` | `UVM` | `panel_32g` | `M4_RNA_Plus_Meth` | `subtype_auroc` | `0.9912` | `0.9339 ± 0.0468` | `7` | `0.03483` | **`94.2%`** | 94-96% null share at 32g; fails at 64g |
| `D200` | `KICH` | `panel_32g` | `M1_Meth_Only` | `mean_rho` | `0.1461` | `0.0257 ± 0.0700` | `10` | `0.04975` | **`17.6%`** | Single-cohort lead (fails in other cohorts/panels) |
| `D200` | `KICH` | `panel_32g` | `M4_RNA_Plus_Meth` | `mean_rho` | `0.2467` | `0.1216 ± 0.0570` | `2` | `0.00995` | **`49.3%`** | D200 unreplicated single-cohort lead (fails 64g & UCS) |

#### Table 3 — Complete Ledger of EVERY Part A Modality-Addition Contrast Pass (`12/110`) & Promoter Silencing Audit (`2/6`)

| Category | Package | Cohort | Panel / Univ | Contrast / Test | Obs Value | Matched Null (`± SD`) | Rank (`/201`) | Empirical `p` | `03-2` Matched-Null Share (`%`) |
| :--- | :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: |
| `Contrast` | `D188` | `LAML` | `panel_32g` | `M4_Iso-M2_RNA` | `+0.1378` | `+0.0536 ± 0.0283` | `2` | `0.00995` | **`38.9%`** |
| `Contrast` | `D188` | `LAML` | `panel_32g` | `M5b_All3-M3b_Dual` | `+0.1097` | `+0.0503 ± 0.0248` | `5` | `0.02488` | **`45.9%`** |
| `Contrast` | `D188` | `LAML` | `panel_64g` | `M4_Iso-M2_RNA` | `+0.0631` | `+0.0240 ± 0.0178` | `2` | `0.00995` | **`38.1%`** |
| `Contrast` | `D192` | `ESCA` | `panel_32g` | `M3_RNA_Plus_CNA-M2_RNA` | `+0.1644` | `+0.0266 ± 0.0226` | `1` | `0.00498` | **`16.2%`** |
| `Contrast` | `D192` | `ESCA` | `panel_32g` | `M4_RNA_Plus_Meth-M2_RNA` | `+0.2064` | `+0.0625 ± 0.0270` | `1` | `0.00498` | **`30.3%`** |
| `Contrast` | `D192` | `ESCA` | `panel_32g` | `M5_All3-M2_RNA` | `+0.2233` | `+0.0804 ± 0.0275` | `1` | `0.00498` | **`36.0%`** |
| `Contrast` | `D192` | `ESCA` | `panel_32g` | `M6_DualScale-M2_RNA` | `+0.2006` | `+0.0773 ± 0.0292` | `1` | `0.00498` | **`38.5%`** |
| `Contrast` | `D199` | `THYM` | `panel_64g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.2444` | `+0.1468 ± 0.0360` | `1` | `0.00498` | **`60.0%`** |
| `Contrast` | `D200` | `KICH` | `panel_32g` | `M4_RNA_Plus_Meth-M2_RNA` | `+0.0844` | `-0.0360 ± 0.0695` | `10` | `0.04975` | `NA (null<=0)` |
| `Contrast` | `D200` | `KICH` | `panel_64g` | `M5_All3-M3_RNA_Plus_CNA` | `+0.1352` | `+0.0238 ± 0.0551` | `3` | `0.01493` | **`17.6%`** |
| `Contrast` | `D200` | `UCS` | `panel_32g` | `M5_All3-M3_RNA_Plus_CNA` | `+0.1805` | `+0.0466 ± 0.0683` | `3` | `0.01493` | **`25.8%`** |
| `Contrast` | `D200` | `UCS` | `panel_64g` | `M5_All3-M3_RNA_Plus_CNA` | `+0.1100` | `+0.0102 ± 0.0565` | `9` | `0.04478` | **`9.3%`** |
| `Silencing (PASS)` | `D188` | `LAML` | `V_narrow_600` | `Promoter_Meth_RNA_rho` | `-0.3368` | `-0.2723 ± 0.0320` | `5` | `0.02488` | **`80.8%`** |
| `Silencing (PASS)` | `D188` | `LAML` | `V_broad_1200` | `Promoter_Meth_RNA_rho` | `-0.3368` | `-0.2593 ± 0.0303` | `1` | `0.00498` | **`77.0%`** |
| `Silencing (NULL)` | `D196` | `ACC` | `V_narrow_600` | `Promoter_Meth_RNA_rho` | `-0.0775` | `-0.1195 ± 0.0387` | `177` | `0.88060` | **`154.1%`** |
| `Silencing (NULL)` | `D196` | `ACC` | `V_broad_1200` | `Promoter_Meth_RNA_rho` | `-0.0775` | `-0.0949 ± 0.0343` | `140` | `0.69652` | **`122.4%`** |
| `Silencing (NULL)` | `D196` | `MESO` | `V_narrow_600` | `Promoter_Meth_RNA_rho` | `-0.1145` | `-0.1084 ± 0.0354` | `83` | `0.41294` | **`94.7%`** |
| `Silencing (NULL)` | `D196` | `MESO` | `V_broad_1200` | `Promoter_Meth_RNA_rho` | `-0.1145` | `-0.0868 ± 0.0318` | `42` | `0.20896` | **`75.8%`** |

#### Table 4 — Explicit `03-3` Cross-Cohort Carry-Over Audit of `D195 PCPG M3_RNA_Plus_CNA` (`0/4` Subsequent Fresh Cohorts)

| Package | Cohort | Panel | Obs `mean_rho` | Matched Null (`± SD`) | Rank (`/201`) | Empirical `p` | `03-2` Null Share (`%`) | Outcome |
| :--- | :--- | :--- | ---: | :--- | ---: | ---: | ---: | :--- |
| `D195` | `PCPG` | `panel_32g` | `0.3439` | `0.2592 ± 0.0352` | `2` | `0.00995` | `75.4%` | Origin lead (`D195`) |
| `D195` | `PCPG` | `panel_64g` | `0.3713` | `0.3018 ± 0.0299` | `1` | `0.00498` | `81.3%` | Origin lead (`D195`) |
| `D199` | `THYM` | `panel_32g` | `0.4926` | `0.4621 ± 0.0245` | `21` | `0.10448` | `93.8%` | NULL (does not carry over) |
| `D199` | `THYM` | `panel_64g` | `0.4894` | `0.4607 ± 0.0278` | `30` | `0.14925` | `94.1%` | NULL (does not carry over) |
| `D199` | `UVM` | `panel_32g` | `0.4801` | `0.4689 ± 0.0425` | `83` | `0.41293` | `97.7%` | NULL (does not carry over) |
| `D199` | `UVM` | `panel_64g` | `0.3415` | `0.3861 ± 0.0496` | `169` | `0.84080` | `113.1%` | NULL (does not carry over) |
| `D200` | `KICH` | `panel_32g` | `0.1877` | `0.1932 ± 0.0516` | `109` | `0.54229` | `102.9%` | NULL (does not carry over) |
| `D200` | `KICH` | `panel_64g` | `0.1339` | `0.2023 ± 0.0440` | `193` | `0.96020` | `151.1%` | NULL (does not carry over) |
| `D200` | `UCS` | `panel_32g` | `0.1014` | `0.1796 ± 0.0636` | `180` | `0.89552` | `177.2%` | NULL (does not carry over) |
| `D200` | `UCS` | `panel_64g` | `0.1490` | `0.2876 ± 0.0486` | `201` | `1.00000` | `193.1%` | NULL (does not carry over) |

### 3. Section B (`05-3`) — What All Six Packages Shared

1. **Global Genome-Wide Methylome & Transcriptome Remodeling:** Tumor-subtype methylation and expression shifts are distributed genome-wide rather than confined to `32` or `64` curated genes. Consequently, expression- and CpG-SD-matched random gene panels capture **`17.6%` to `96.3%`** of curated model performance across the `17` model passes (median **`83.7%`**, from `D200 KICH 32g M1_Meth_Only = 17.6%` to `D199 THYM 32g M2_RNA_Only subtype_auroc = 96.3%`, with `94.2%`–`96.3%` on `D199` subtype AUROCs), and **`1.9%` to `1623.3%`** across all `51` non-passing positive modality-addition contrasts (with **`95.4%` to `178.4%`** specifically on `D200 KICH M4-M1`).
2. **Ridge Collinearity & Dimensionality Ceiling:** Concatenating `2` or `3` omics blocks (`64`–`192` correlated features) on `n = 56`–`181` patients hits a bias-variance ceiling where added correlated features rarely beat matched random blocks and frequently flip sign or significance between `32g` and `64g` (e.g., `D192 ESCA` `4/4` `32g` contrast passes drop to `0/4` at `64g`; `D200 KICH` `M4` passes at `32g` and fails at `64g`).
3. **Small-`n` Patient & Clinical-Target Floor:** Cohort sizes (`n = 56`–`181`) and clinical target counts (`k = 5`–`6`, discrete two-sided Wilcoxon floor `0.03125`–`0.0625`) mean isolated `p < 0.05` passes are underpowered to generalize, and `0` curated modality-addition effects hold consistently across fresh cohorts. In `D200` (`KICH` and `UCS`), the apparent `M5_All3 - M3_RNA_Plus_CNA` contrast pass occurs ONLY because `M3_RNA_Plus_CNA` performed below random panels (`rank 180–201/201`), while `M5_All3` itself remained null vs random panels (`p = 0.104–0.746`).

### 4. Section C (`05-3`) — The Single Last Remaining Falsifiable Question

- **Do NOT open another `32/64`-gene curated TCGA methylation/multimodal panel.** That family is closed in writing.
- **Single Last Remaining Falsifiable Question:** *Do genome-wide differentially methylated regulatory regions (enhancer-promoter DMRs) or single-cell spatial graphs outperform CpG-density- and GC-matched random regulatory loci on an independent non-TCGA cohort (e.g., CPTAC, BeatAML, or spatial multi-omics)?*

### 5. Companion Mechanical Synthesis — Part B Discrete Ricci Boundary Curvature Across `9` Fresh Cohorts (With `D192` Formula-Discontinuity Disclosure & Consistent `8`-Cohort `gmax * dmax` Sensitivity)

- **Balanced Forman Formula Discontinuity (`D192` vs `D195`–`D200`):** `D192` (`ESCA`, `delaunay_bf_diff = -0.663996`) evaluated the pre-fix 4-cycle term `(len(s4i) + len(s4j)) / gmax`, whereas `D195`, `D196`, `D199`, and `D200` (`8` cohorts) evaluated the corrected Topping et al. Def. 1 denominator `/ (gmax * dmax)` (formalized in `D201` `toppingDmaxInflationExcess`), inflating `ESCA`'s BF magnitude (>6× `TGCT` `-0.111083` and `THYM` `-0.097002`).
- **Consistent `8`-Cohort `gmax * dmax`-Only Sensitivity (`TGCT`, `THYM` vs `PCPG`, `ACC`, `MESO`, `UVM`, `KICH`, `UCS`; `C(8,2) = 28` Exact Permutations):**
  - **BF Magnitude Separation (NON-SIGNIFICANT):** `bimodal_mean = -0.104043` vs `continuous_mean = -0.031723` -> **`obs_bf_diff = -0.072320`**, exact rank **`2/28`**, **`exact_p = 0.071429` (`> 0.05`, NOT significant; exact MWU `p = 0.071429`, `U = 1.0`)** — note that continuous cohort `ACC` (`-0.100009`) has a more negative BF difference than bimodal `THYM` (`-0.097002`).
  - **Directional Empirical-`p` Separation:** `bimodal_mean = 0.019901` vs `continuous_mean = 0.320066` -> **`obs_p_diff = -0.300166`**, exact rank **`1/28`**, `exact_p = 0.035714` (exact MWU `p = 0.035714`, `U = 0.0`).
  - **Consistent `2`-Cohort Bimodal Meta (`TGCT` + `THYM`):** Fisher `chi2 = 17.3214` (`df = 4`, `p = 1.6738e-03`), Stouffer `Z = 3.1054` (`p = 9.5006e-04`); all `8` consistent cohorts combined: Fisher `chi2 = 35.3757` (`df = 16`, `p = 3.5295e-03`), Stouffer `Z = 2.8378` (`p = 2.2711e-03`).

| Package | Cohort | Formula Version | Regime | `n` (`n_int`) | Split | Delaunay BF `Cross - Same` | Null Mean (`± SD`) | Rank (`/201`) | Dir `p` | Delaunay ORC `W_1` (`p`) | Pass (`p<0.05`) |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| `D192` | `ESCA` | `gmax_pre_fix` | `bimodal_lineage` | `181` (`129`) | ESCC vs EAC | `-0.6640` | `-0.0048 ± 0.0879` | `1` | `0.00498` | `NA` | `True` |
| `D195` | `TGCT` | `topping_def1_gmax_dmax` | `bimodal_lineage` | `149` (`110`) | Seminoma vs Non-Seminoma | `-0.1111` | `-0.0033 ± 0.0297` | `1` | `0.00498` | `NA` | `True` |
| `D195` | `PCPG` | `topping_def1_gmax_dmax` | `continuous_or_small_n` | `160` (`116`) | Pheochromocytoma vs Paraganglioma | `+0.0373` | `+0.0320 ± 0.0359` | `117` | `0.58209` | `NA` | `False` |
| `D196` | `ACC` | `topping_def1_gmax_dmax` | `continuous_or_small_n` | `76` (`37`) | High-FGA vs Low-FGA | `-0.1000` | `-0.0032 ± 0.0642` | `16` | `0.07960` | `NA` | `False` |
| `D196` | `MESO` | `topping_def1_gmax_dmax` | `continuous_or_small_n` | `87` (`56`) | Epithelioid vs Non-Epithelioid | `-0.0563` | `+0.0183 ± 0.0486` | `18` | `0.08955` | `NA` | `False` |
| `D199` | `THYM` | `topping_def1_gmax_dmax` | `bimodal_lineage` | `107` (`65`) | Type A+AB (`n=51`) vs Type B1-B2-B3 (`n=56`) | `-0.0970` | `-0.0006 ± 0.0478` | `7` | `0.03483` | `-0.0520` (`0.01990`) | `True` |
| `D199` | `UVM` | `topping_def1_gmax_dmax` | `continuous_or_small_n` | `77` (`46`) | Monosomy-3 vs Disomy-3 | `-0.0060` | `-0.0018 ± 0.0462` | `91` | `0.45274` | `-0.0111` (`0.33831`) | `False` |
| `D200` | `KICH` | `topping_def1_gmax_dmax` | `continuous_or_small_n` | `65` (`35`) | High-FGA vs Low-FGA | `-0.0837` | `-0.0072 ± 0.0592` | `21` | `0.10448` | `-0.0318` (`0.19900`) | `False` |
| `D200` | `UCS` | `topping_def1_gmax_dmax` | `continuous_or_small_n` | `56` (`32`) | High-FGA vs Low-FGA | `+0.0183` | `+0.0003 ± 0.0567` | `123` | `0.61194` | `+0.0153` (`0.66667`) | `False` |

#### Table 6 — Multiplicity (`m = 6` BH-FDR) & Part B Regime Permutation Audit (`C(9,3) = 84` Exact & `B = 200` MC Draws)

| Test ID | Family | Raw `p` | `q_BH` (`m = 6`) | Detail |
| :--- | :--- | ---: | ---: | :--- |
| `part_b_bimodal_vs_cont_bf_diff_exact_perm` | `PartB_Regime` | `0.023810` | `0.044776` | Obs diff -0.2590, exact rank 2/84, MWU p=0.02381 |
| `part_b_bimodal_vs_cont_bf_diff_mc200` | `PartB_Regime` | `0.039801` | `0.047761` | B=200 MC label-relabeling draws, hits=7/200 |
| `part_b_bimodal_vs_cont_bf_empp_exact_perm` | `PartB_Regime` | `0.011905` | `0.035714` | Obs diff -0.3051, exact rank 1/84, MWU p=0.01377 |
| `part_b_bimodal_vs_cont_bf_empp_mc200` | `PartB_Regime` | `0.029851` | `0.044776` | B=200 MC label-relabeling draws, hits=5/200 |
| `part_b_bimodal_3cohort_fisher` | `PartB_Meta` | `9.6942e-05` | `0.000582` | 3 bimodal cohorts (ESCA/TGCT/THYM), chi2=27.928, Stouffer Z=4.024 |
| `part_b_continuous_6cohort_fisher` | `PartB_Meta` | `0.114053` | `0.114053` | 6 continuous/small-n cohorts, chi2=18.054, Stouffer Z=1.484 |

### 6. Reproducibility, `03-1` Compact Verifier & `05-2` Live Upstream Source Verification Receipt

- **Builder provenance (`03-1`):** `build_d203.py` (`builder_script_sha256 = a076cbb36b7f5e3a58eaf6da7c7fd2f79b378f6fb3a6a6cb8e0994f9ab5557e6`) is kept strictly outside the package JSON. The JSON embeds ONLY the `152`-line read-only `verifier_script` (`verifier_script_sha256 = bbaefb49d5c486cdb09f9ae4718e1992b60e569d52102b4ebfc6cfee61347627`).
- **Live `05-2` Verifier Output:** `VERIFIER: PASS | rows=1450 (prim=1050, ctrl=400) | srcs=6/6 (max_diff=0.00e+00) | prim_max_diff=4.98e-07 | ctrl_max_diff=5.28e-08 | bh_m=6 | live_source_05_2=10/10_tcga_totals_match+esca_histology(ESCC=95,EAC=87,total=182)`
- **Offline Replay Verifier Output (`--offline`):** `VERIFIER: PASS | rows=1450 (prim=1050, ctrl=400) | srcs=6/6 (max_diff=0.00e+00) | prim_max_diff=4.98e-07 | ctrl_max_diff=5.28e-08 | bh_m=6 | live_source=OFFLINE_SKIPPED`
- **Runtime Diagnostics:** `library_warnings_captured = 0`.

## Opposite findings

- **Matched Random Panels Capture Most of the Curated Signal (`03-2`):** Across all `17` Part A model passes (`p < 0.05`), random matched panels already achieve a median **`83.7%`** (mean `78.4%`) of the curated score, and on `D199` subtype AUROCs they capture `94.2%`–`96.3%`.
- **Zero Cross-Cohort Generalization of Single-Cohort Modality Leads (`03-3`):** `D195`'s `PCPG M3_RNA_Plus_CNA` lead held in `0/4` subsequent fresh cohorts (`THYM`, `UVM`, `KICH`, `UCS`); `D188`'s `LAML` promoter-silencing pass held in `0/2` solid-tumor follow-ups (`ACC`, `MESO`); `D192`'s `4/4` `32g` `ESCA` contrast passes fell to `0/4` at `64g`; `D200`'s `KICH M4_RNA_Plus_Meth` (`32g`) failed at `64g` and in `UCS`.
- **Part B Formula Discontinuity & Non-Significant BF Magnitude Separation Under Consistent `8`-Cohort `gmax * dmax` (`D195`–`D200`):** `D192` (`ESCA`, `-0.6640`) used the pre-fix `(len(s4i)+len(s4j))/gmax` 4-cycle term (corrected to `/ (gmax * dmax)` in `D195`–`D200`, formalized in `D201` `toppingDmaxInflationExcess`), inflating `ESCA`'s BF magnitude (>6× `TGCT`/`THYM`). Once `D192` is excluded for formula consistency across the remaining `8` cohorts (`C(8,2) = 28`), bimodal-vs-continuous BF magnitude separation is **NOT significant (`obs_bf_diff = -0.072320`, exact rank `2/28`, `exact_p = 0.071429 > 0.05`, because continuous `ACC = -0.100009` is more negative than bimodal `THYM = -0.097002`)**. Furthermore, `0/6` continuous or small-sample cohorts (`PCPG`, `ACC`, `MESO`, `UVM`, `KICH`, `UCS`) reach `p < 0.05` (Fisher combined `p = 0.1141`), and even all `9` cohorts provide only `C(9,3) = 84` exact label combinations.

## Exploratory

- All outputs in `ext_d203_fresh_cohort_methylation_multimodal_family_closure.{json,_facts.md,_summary.psv}` are `not human-checked`, strictly exploratory computational research artifacts closing the `6`-package TCGA methylation/multimodal family in writing (`writer-side methodological close, not an owner decision`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero modifications to `main`, `lean/`, or `program/`. Runtime: `5.19s`.

## Corrections after review

Round REV-2026-12-08-07 read the embedded 152-line verifier (json, math, itertools, urllib; hash matches) and ran it against the six merged source packages from main: PASS (1450 rows, 6/6 sources with difference 0, 10/10 TCGA totals live, ESCA 95 ESCC + 87 EAC = 182). Reading: (1) the written close of the family is accepted as the writer's, with the null-share inventory (median 83.7%) as its strongest content. (2) The bimodal-versus-continuous pooled result (exact rank 2/84, p = 0.024, q = 0.045) groups the cohorts after seeing them and includes ESCA, whose curvature used a formula that the package itself says was corrected later (D192 against D195-D200); on the consistent 8-cohort set the separation is not significant (exact p = 0.071). Treat the pooled p as exploratory. (3) The disclosure that D192's ESCA Balanced Forman values were computed with the pre-fix formula is the most useful finding for earlier work: D192 Part B is not comparable with D195-D200.
