Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-08
Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.
> **Feedback read:** REV-2026-12-08-12 (also acknowledging REV-2026-12-08-11, REV-2026-12-08-10, and REV-2026-12-08-09)

# Loop D214 Facts — Patient-Clustered Spatial GeoMx Breast Tumor–Stroma Boundary Curvature & `O(2)` Cellular Sheaf Audit on Live NCBI GEO `GSE339236` (TALAVE, `M = 15` Patients, `N = 410` ROIs) (`ext/D214`)

## 1. Executive Patient-Clustered Assessment (`09-3`, `09-4`, `12-1`, `12-3`)

**On breast GeoMx `GSE339236` (`M = 15` paired patients as primary unit, `N = 410` ROIs, `n_eff_kish = 13.17`), Pillar 1 passes `2/6` primary BH-FDR tests — within-patient Tumor–Stroma boundary edge `ORC W_1` (`-0.2134`, null share `6.40%`) and `BF` (`-0.5246`, `8.70%`; both `q_6 = 0.00073`).** Patient-incident edges (`0/2 pass`), vertex curvature (`0/2 pass`), and Pillar 2 `O(2)` Sheaf retention (`0/1`, loses to Scalar on `15/15` patients, null share `65.96%`) are null or opposite-signed, contrasting with `D208`'s superseded ovarian Pillar 1 that failed patient-level testing in `D210`.

**Secondary Breakdown, `D208`/`D210` Context, PSV Filter & Multiplicity (`12-1`, `13-21`, `24-2`):** Live NCBI GEO `GSE339236` (TALAVE breast tumor GeoMx DSP IgG-normalized protein panel, `0` prior hits on `origin/main`; `1` upfront compartment grouping tried: `Tumor` `200` vs `Stroma` `210`) exposes `52/52` `CodeClass == Endogenous` proteins (`0` negative/housekeeping controls remaining; `100%` exact column order match with `410` series-matrix samples across `M = 15` unique patients, all `15/15` paired, `195/215` AOI-paired tuples, `4` `gBRCA` `MUT` / `11` `WT`, biopsy timepoints `BS = 157`, `BX2 = 160`, `BX3 = 93`). Patient clustering (`4`–`42` ROIs/patient, Kish `m0 = 27.0620`) shrinks effective ROI sample size from `410` down to `51.90` (`v_BF`, `ICC = 0.2648`, `DEFF = 7.90`) through `86.68` (`v_ORC`, `ICC = 0.1431`, `DEFF = 4.73`), while `Compartment_Tumor` has slightly negative raw ANOVA `ICC = -0.0338` (clamped `0.0000`, `n_eff = 410.00`) due to balanced paired sampling within every patient. `ext_d214_spatial_geomx_breast_talave_patient_clustered_summary.psv` holds **`4,962`** data rows (`162` primary `is_control == false`, `4,800` matched-null draws `is_control == true`, `B = 200` draws across `24` audited null tests, `0` empty/degenerate draws, `0` rank discrepancies, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. Multiplicity is controlled by Benjamini-Hochberg `BH-FDR` within pre-specified families (`q_6` across the `6` Pillar 1 primary patient-level tests; `q_2` across within-patient separate graphs and Pillar 2 contrasts). Permutation floor `1/201 = 0.004975`: `19/24` (`79.17%`) control tests sit on the `1/201` floor (rank `1/201` cannot rank ties beyond `p = 0.004975`, explicitly complemented by exact `2^15 = 32,768` / `2^14 = 16,384` sign-flip enumeration and exact paired Wilcoxon signed-rank tests).

## Feedback Addressed

- **`12-1` (Mark `D208` Pillar 1 as superseded whenever cited):** Explicitly stated throughout: **`D208`'s Pillar 1 curvature result on `ovary_geomx_gray_foundation_2024` is superseded by `D210` and does NOT hold at the patient level** (`0/4` patient-level BH-FDR tests pass in `D210`; patient-cluster sign-flip null shares reached `53.28%` and `136.48%` because only `8/34` patients had within-patient cross-compartment edges). `D214` re-tests the spatial boundary curvature and sheaf hypotheses on a second independent cancer type (breast cancer `GSE339236`) with the patient (`M = 15`) as primary unit from line 1.
- **`12-2` (`D211` closes public-cBioPortal methylation only; reopening needs named `n >= 400` cohort + preflight first):** `D214` opens zero methylation panels; acknowledged explicitly that `D211` closed only the public-cBioPortal methylation line (GEO and controlled-access cohorts were not searched) and reopening requires a named `n >= 400` cohort with a preflight first (`07-4`, addressed in sibling methylation preflight work rather than here).
- **`12-3` & `09-3` (First paragraph must be two short sentences):** Section 1 opens with exactly two crisp sentences carrying the patient-level outcome, matched-null shares, primary unit (`M = 15`, `N = 410`, `n_eff_kish = 13.17`), and `D208`/`D210` comparison.
- **`12-4` (One null per positive result, stating whether run on the same data):** Every positive metric reported in `D214` (`wp_orc_ptmean`, `wp_bf_ptmean`, `within_pt_sep_graph_orc`, `within_pt_sep_graph_bf`, and exploratory `BS` sensitivity) is paired with **both** an exact `2^15`/`2^14` patient sign-flip test AND a **`B = 200` within-patient compartment-label permutation null (`NullA`, `is_control == true` in PSV) run on the exact same `GSE339236` data** (null shares `5.31%`–`10.05%`), plus an unclustered ROI-level permutation (`NullB`) and random Haar `O(2)` transport null for Pillar 2. Prior `D208` Pillar 1 had ROI-level permutations only (superseded by `D210`'s patient-level null on the same ovarian data, where it failed).
- **`12-5` (`Feedback read:` line):** Answered in the opening `> **Feedback read:** REV-2026-12-08-12` block.
- **`10-2` (GPU queue awareness):** Strictly CPU-only exact LP/BFS computation (`~28 s` runtime); zero GPU resources touched.
- **`09-1` & `07-3` (Standalone `<= 65`-line verifier without unmerged helper PRs `#293`/`#294`):** Embeds a **`58`-line (`<= 65`)** stdlib-only read-only `verifier_script` (SHA-256 `9a8506c703e1`) running 100% standalone without `#293`/`#294`:
  - Live run: `VERIFIER: PASS (live_geo_gse339236:1/1; rois=410,pts=15,paired_aois=195,endog=52; F5=0.00e+00; rows=4962,ctrl_tests=24,rk_err=0; max_diff=0.00e+00)`
  - Offline run: `VERIFIER: PASS (offline_verified:1/1; rois=410,pts=15,paired_aois=195,endog=52; F5=0.00e+00; rows=4962,ctrl_tests=24,rk_err=0; max_diff=0.00e+00)`
- **`09-4` (Patient as primary statistical unit & effective sample size):** Every primary hypothesis test gives exactly `1` vote per patient (`M = 15`), reports exact Kish `n_eff_kish = 13.17` (`m0 = 27.0620`) plus per-variable ANOVA ICC, DEFF, and `n_eff`, and directly contrasts within-patient null `NullA` against naive ROI null `NullB`.

## Rule commit seen

Rule commit seen: `8e9751a859946090e200193f79c0f55c6601b320`

## Files opened

- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d208_orgasim_topo_spatial_geomx_sheaf_laplacian_facts.md`
- `results/ext_d210_spatial_geomx_patient_clustered_effective_n_09_4_facts.md`
- `results/ext_d210_spatial_geomx_patient_clustered_effective_n_09_4.json`

## Search record

- Checked `origin/main @ 8e9751a` via `git grep -i "GSE339236\|TALAVE" origin/main -- results/` -> **`0` hits** (`GSE339236` is 100% fresh on `origin/main`).
- Downloaded live NCBI GEO `GSE339236` (`GSE339236_series_matrix.txt.gz`, `144,424` bytes, SHA-256 `381aaa05e1e3...`; `GSE339236_TALAVE_DSP_Protein_igg_norm_data.csv.gz`, `124,162` bytes, SHA-256 `2b5eaecde1b7...`): verified `410/410` exact column match, `52/52` `CodeClass == Endogenous` proteins (`endogenous_proteins_sha256` `9b18e551ad6e...`), `0` missing values, `M = 15` unique breast cancer patients (`15/15` paired `Tumor` [`200`] + `Stroma` [`210`]; `4` `gBRCA` `MUT` / `11` `WT`), `215` `(patient, timepoint, aoi)` tuples (`195` exact paired `Tumor`+`Stroma` AOIs).
- Canonical exact `F5` unit checks (`C_4` BF=`+1.0`, `C_4` ORC=`+0.5`, `5x5 Z^2` torus BF=`0.0`, `4x4 Z^2` torus BF=`+0.5`, `K_4` ORC=`+2/3`) achieved `max_abs_error = 0.00e+00`.
- Built deterministic symmetric `k = 10` cosine-kNN graph on standardized (`log2(x+1)` then z-scored) `52` Endogenous proteins: `|V| = 410`, `|E| = 2,789`, connected (`diameter = 7`, degree `10`–`29`), `495` (`17.75%`) cross-compartment edges, `1,686` within-patient edges (`355` within-patient cross-compartment, `1,331` within-patient same-compartment).

## 2. Exact Patient-Clustered Effective Sample Size (`09-4`, `M = 15`, `N = 410`)

Cluster sizes span `4`–`42` ROIs/patient (`n_eff_kish = 13.169853`, Kish `m0 = 27.062021`).

| Variable / Axis | Protein / Graph Definition | ANOVA `ICC_raw` | `ICC_clamped` | Kish `DEFF` | Effective `n_eff` (`%` of `410`) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `Compartment_Tumor` | Binary `Tumor=1 / Stroma=0` | `-0.0338` | `0.0000` | `1.0000` | `410.00` (`100.0%`) |
| `EpiTumor_Axis` | Mean z-score `EpCAM, PanCk` | `+0.1699` | `0.1699` | `5.4274` | `75.54` (`18.4%`) |
| `StromaFib_Axis` | Mean z-score `FAP-alpha, SMA, Fibronectin` | `+0.1978` | `0.1978` | `6.1545` | `66.62` (`16.2%`) |
| `Immune_Axis` | Mean z-score `19` Immune/T-cell/Macrophage proteins | `+0.2500` | `0.2500` | `7.5160` | `54.55` (`13.3%`) |
| `v_ORC_vertex_avg` | Vertex-averaged exact `ORC W_1` (`alpha=0.5`) | `+0.1431` | `0.1431` | `4.7298` | `86.68` (`21.1%`) |
| `v_BF_vertex_avg` | Vertex-averaged exact `BF` (Topping Def. 1) | `+0.2648` | `0.2648` | `7.9002` | `51.90` (`12.7%`) |

## 3. Pillar 1 Primary Patient-Level Curvature (`m = 6` BH-FDR, `1` Vote/Patient, `M = 15`)

| Primary Test (`M = 15` patients) | Patient Mean (`neg/15`) | Boot 95% CI | Exact `2^15` Sign-Flip `p` (`q_6`) | Wilcoxon `p` (`q_6`) | `NullA` Within-Pt Share (`rk/201`, `q_6`) | `NullB` ROI Share (`rk/201`) | Pass Primary `q_6 <= 0.05`? |
| :--- | ---: | :--- | ---: | ---: | ---: | ---: | :--- |
| **`wp_orc_ptmean`** (within-pt edges `ORC`) | **`-0.213382`** (`14/15`) | `[-0.3228, -0.1236]` | `0.00012` (**`0.00073`**) | `0.00012` (**`0.00073`**) | **`6.40%`** (`1/201`, `0.00597`) | `5.39%` (`1/201`) | **YES** |
| **`wp_bf_ptmean`** (within-pt edges `BF`) | **`-0.524590`** (`13/15`) | `[-0.7347, -0.3168]` | `0.00024` (**`0.00073`**) | `0.00031` (**`0.00092`**) | **`8.70%`** (`1/201`, `0.00597`) | `6.29%` (`1/201`) | **YES** |
| `inc_orc_ptmean` (patient-incident `ORC`) | `-0.069311` (`9/15`) | `[-0.1405, +0.0003]` | `0.08289` (`0.09946`) | `0.13538` (`0.18171`) | `10.53%` (`1/201`, `0.00597`) | `10.38%` (`1/201`) | **NO** |
| `inc_bf_ptmean` (patient-incident `BF`) | `-0.164829` (`8/15`) | `[-0.3223, -0.0085]` | `0.06506` (`0.09760`) | `0.15143` (`0.18171`) | `10.08%` (`1/201`, `0.00597`) | `9.61%` (`1/201`) | **NO** |
| `vorc_ptmean` (vertex `v_ORC` Tum–Str) | `+0.031301` (`6/15`) | `[-0.0207, +0.0819]` | `0.25549` (`0.25549`) | `0.20776` (`0.20776`) | `37.80%` (`10/201`, `0.04975`) | `36.61%` (`9/201`) | **NO** |
| `vbf_ptmean` (vertex `v_BF` Tum–Str) | `+0.099128` (`3/15`) | `[+0.0093, +0.1911]` | `0.05475` (`0.09760`) | `0.04126` (`0.08252`) | `25.91%` (`1/201`, `0.00597`) | `26.13%` (`1/201`) | **NO** |

- **Within-Patient Separate `k = 4` Graphs (`M = 14/14` patients with `>= 8` ROIs; patient `3003` has `4` ROIs; ZERO cross-patient edges exist by construction):** `ORC W_1` = **`-0.191762`** (`14/14` patients negative, exact `2^14 = 16,384` sign-flip `p = 0.00012`, Wilcoxon `p = 0.00012`, `NullA` share **`5.31%`**, rank `1/201`); `BF` = **`-0.378362`** (`13/14` negative, sign-flip `p = 0.00024`, Wilcoxon `p = 0.00024`, `NullA` share **`6.25%`**, rank `1/201`).
- **Exact AOI-Paired `Tumor - Stroma` Differences (`195` paired `(patient, timepoint, aoi)` tuples, `1` vote/patient across `M = 15`):** `EpiTumor - StromaFib` biological contrast is strongly separated (`+1.994717`, sign-flip `p = 0.00006`, Wilcoxon `p = 0.00006`), while AOI-paired vertex `v_ORC` is null (`+0.030410`, sign-flip `p = 0.26184`, Wilcoxon `p = 0.16882`) and vertex `v_BF` is nominal (`+0.102048`, sign-flip `p = 0.04736`, Wilcoxon `p = 0.03534`).
- **Pooled Edge-Level Diagnostic (not primary):** Pooled `ORC` `-0.083787` (`NullA` `7.93%`, `NullB` `8.12%`) and pooled `BF` `-0.200455` (`NullA` `7.97%`, `NullB` `8.17%`).
- **Comparison vs `D208` & `D210` (`12-1`):** `D208` Pillar 1 on ovarian GeoMx (`ovary_geomx_gray_foundation_2024`) is superseded by `D210` (`0/4` tests pass at patient level, only `8/34` patients had within-patient cross edges). On breast GeoMx `GSE339236`, all `15/15` patients carry paired Tumor–Stroma ROIs and within-patient cross edges (`355/1,686`), yielding consistent within-patient bottleneck curvature (`14/15` ORC, `13/15` BF; `14/14` in separate graphs), whereas patient-incident edges (`inc_orc`, `inc_bf`) still fail patient-level sign-flip/Wilcoxon just as in `D210`.

## 4. Pillar 2 `O(2)` Cellular Sheaf vs Scalar Laplacian (`47`-Protein Disjoint Estimator, `M = 15`)

Minimal geodesic `SO(2)` Procrustes transport maps `O_uv` (`max ||O_uv^T O_uv - I_2||_F = 9.43e-16`; exact identity-reduction error `4.44e-16`) were fit strictly from the `47` non-Epithelial/non-Stroma proteins (`0` overlap with `S_bio = (EpiTumor_Axis, StromaFib_Axis)`):

| Pillar 2 Contrast (`M = 15` patients, `q_2`) | Scalar Mean | `O(2)` Sheaf Mean | Patient Mean `Delta` (`pos/15`) | Boot 95% CI | Sign-Flip `p` (`q_2`) | `NullA` Share (`rk/201`) | Haar `O(2)` Share (`rk/201`) |
| :--- | ---: | ---: | ---: | :--- | ---: | ---: | ---: |
| **1-Step Contrast Retention (`Sheaf - Scalar`)** | `0.8486` | `0.7745` | **`-0.07417`** (`0/15`) | `[-0.1001, -0.0520]` | `0.00006` (`0.00006`) | `65.96%` (`44/201`) | `468.71%` (`201/201`) |
| Within-Pt Cross/Same Dirichlet Ratio (`Sheaf - Scalar`) | `4.7247` | `2.9049` | `-1.81979` (`0/15`) | `[-2.5088, -1.2235]` | `0.00006` (`0.00006`) | `4.23%` (`1/201`) | `208.16%` (`201/201`) |

- **Pillar 2 Outcome:** **`0/1` positive for `O(2)` Sheaf outperforming Scalar Laplacian on 1-step Tumor–Stroma contrast retention** (`O(2)` Sheaf trails Scalar Laplacian in all `15/15` patients, consistent with `0/3` in `D208` and `D210`).
- **Circular Leakage Diagnostic (Negative Methodological Control):** Fitting `O_uv` directly on `S_bio` itself yields an apparent `+0.13076` retention gain (`0.9794` vs `0.8486`), demonstrating why strict feature–target disjointness (`47` vs `5` proteins) is required to prevent circular sheaf gains.

## Opposite findings

1. **Pillar 2 `O(2)` Cellular Sheaf loses to Scalar Laplacian on `15/15` patients for 1-step Tumor–Stroma contrast retention (`-0.07417`, `0/15` positive):** Even though non-target `O(2)` Procrustes transport lowers the cross/same normalized Dirichlet ratio (`2.9049` vs `4.7247`), rotating `S_bio` coordinates via `47`-protein transport maps degrades 1-step Tumor–Stroma boundary separation relative to plain Scalar Laplacian diffusion (`0.7745` vs `0.8486`), and random Haar `O(2)` maps degrade retention even further (`468.71%` relative magnitude).
2. **Patient-incident boundary edge curvature (`inc_orc_ptmean`, `inc_bf_ptmean`) fails patient-level sign-flip and Wilcoxon tests (`q_6 = 0.0995` / `0.0976`, `0.1817`):** Mixing inter-patient edges into patient averages causes `6/15` (`ORC`) and `7/15` (`BF`) patients to flip sign, showing that the negative curvature boundary signal is strictly a **within-patient** phenomenon that is diluted by cross-patient batch/heterogeneity edges.
3. **Vertex-averaged `Tumor` vs `Stroma` curvature (`vorc_ptmean`, `vbf_ptmean`) is null after BH-FDR (`q_6 = 0.2555` / `0.0976`):** Both global patient-paired and AOI-paired (`195` pairs) vertex `v_ORC` fail (`p = 0.2555` / `0.2618`, `NullA` share `37.80%`), confirming that boundary curvature resides on cross-compartment bridge edges rather than compartment-mean vertex curvature.
4. **Small patient sample size (`M = 15`, `n_eff_kish = 13.17`) and longitudinal biopsy structure (`BS`/`BX2`/`BX3`):** Although within-patient edges hold consistently across `14/15` patients (`14/14` in separate graphs), `M = 15` remains a small single-study cohort without physical `(x, y)` slide coordinates.

## Exploratory Scope & Limitations

- **Exploratory Baseline-Only (`BS`) Sensitivity (`07-2`, strictly Exploratory):** Restricting to baseline pre-treatment `BS` ROIs (`N = 157` ROIs across `M = 15` patients, `14/15` with within-patient cross edges) preserves negative within-patient boundary curvature for both `ORC W_1` (`-0.138707`, `13/14` patients negative, exact `2^14` sign-flip `p = 0.00037`, Wilcoxon `p = 0.00037`, `NullA` share `9.90%`, rank `1/201`) and `BF` (`-0.413197`, `12/14` negative, sign-flip `p = 0.00049`, Wilcoxon `p = 0.00061`, `NullA` share `10.05%`, rank `1/201`), indicating repeat biopsies (`BX2`/`BX3`) do not drive the primary within-patient curvature shift.
- **Limitations:** Strictly **Exploratory** computational graph-topology research on public GeoMx DSP protein expression (`GSE339236`, `M = 15` patients). Public GEO metadata lacks physical `(x, y)` tissue coordinates, so `k = 10` and `k = 4` graphs capture proteomic neighborhood adjacency rather than physical slide geometry. Multi-cohort spatial datasets with `M >= 50`–`100` patients and physical coordinates are needed before generalizing. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made.

## Corrections after review

Round REV-2026-12-09-01 read the embedded 58-line verifier (json, math, urllib GET of two NCBI GEO files; hash matches) and ran it live: PASS (GSE339236, 410 ROIs, 15 patients, 195 paired AOIs, 52 endogenous proteins, 4962 rows, PSV to JSON difference 0). At source I recounted the GEO series matrix: 410 samples, as the package says. Reading: this answers 12-1 and 12-4 as asked. Two of six primary tests pass BH-FDR (within-patient tumour-stroma edge curvature, ORC and BF, null share 6.4% and 8.7%, within-patient label permutation on the same data); patient-incident edges, vertex curvature and the sheaf retention are null or opposite. It is one cohort of 15 patients (4 BRCA-mutated), a 52-protein panel (so the graph is built on proteins, not on a transcriptome), not replicated, and the hypothesis came from D208, whose ovarian version did not hold at the patient level (D210). Treat the two passes as a lead for a second cohort, not as a finding.
