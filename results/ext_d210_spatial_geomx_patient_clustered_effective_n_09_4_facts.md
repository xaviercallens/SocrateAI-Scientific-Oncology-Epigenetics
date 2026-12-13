> *Writer: Antigravity / Gemini | Date: 2026-12-08 | Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.*
> **Feedback read:** REV-2026-12-08-09 (and REV-2026-12-08-10)

# Loop D210 Facts — Patient-Clustered Spatial GeoMx Audit & Exact Effective Sample Size (`n_eff`) on `ovary_geomx_gray_foundation_2024` (`M = 34` Patients, `n = 567` ROIs) (`ext/D210`)

## 1. Executive Patient-Clustered Conclusion (`09-3`, `09-4`)

**With the patient as primary statistical unit (`M = 34` patients, `M_paired = 28`, Kish `n_eff_kish = 26.18`, ROI curvature `n_eff = 136.17`–`151.31` from `567` ROIs), both Pillar 1 boundary curvature (`0/4` Wilcoxon `q_4 <= 0.05`, `0/4` sign-flip `q_4 <= 0.05`, `1/4` patient-cluster 95% CIs excluding zero) and Pillar 2 `O(d)` Sheaf vs Scalar Laplacian (`0/3` Wilcoxon, `0/3` perm `q_3 <= 0.05`) are null.** Matched-null shares under patient-cluster sign-flip permutation reach `53.28%` on within-patient `ORC W_1` edges (`M_edge_paired = 8` patients) and `136.48%` on two-compartment patient-incident `ORC W_1` edges (`M = 25`), while within-patient ROI label permutations take `9.25%` and `40.71%` respectively.

**Secondary Breakdown, PSV Filter & Multiplicity (`13-21`, `24-2`):** Reusing `D208`'s exact gene-disjoint `ovary_geomx_gray_foundation_2024` dataset (`197` feature genes, `24` target genes, `0` overlap; `1` pre-specified grouping `ROI_TYPES`: `407` Epithelial, `160` Stroma; `k = 8` `OrgaComplex` `|V| = 567`, `|E| = 3060`, `|T| = 4791`, Hodge `||B1 @ B2||_F = 0.00e+00`, `F5` max error `0.00e+00`), clustering `567` ROIs within `34` patients (`5`–`49` ROIs/patient, Kish `m_0 = 16.526`) shrinks effective ROI sample size to `99.05` (`Prolif_Score`, `ICC = 0.3043`) through `206.02` (`EpiStr_Score`, `ICC = 0.1129`). Only `M_edge_paired = 8/34` patients have direct within-patient cross-compartment edges (`50/1,124` within-patient edges, with `2` patients carrying `70.0%` of them), so `D208`'s pooled edge-level `ORC W_1` shift (`-0.054867`, patient-cluster 95% CI `[-0.1366, -0.0054]`) attenuates to null once each patient receives equal weight. `ext_d210_spatial_geomx_patient_clustered_effective_n_09_4_summary.psv` holds **`4838`** data rows (`238` primary `is_control == false`, `4600` matched-null draws `is_control == true`, `B = 200` draws across `23` audited null tests, `0` empty/degenerate draws, `0` duplicate keys, `0` rank discrepancies, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. BH-FDR multiplicity control is applied within pre-specified families (`q_4` for Pillar 1 primary tests; `q_3` per Pillar 2 contrast family with `obs_delta > 0` directional gating). Permutation floor `1/201 = 0.004975`: `6/23` (`26.09%`) control tests sit on the `1/201` floor.

## Feedback Addressed

- **`09-1` (Shared verifier PR & standalone execution):** Noted that the review loop already opened draft PRs `#293` and `#294` for the helper branches. This package runs **100% standalone without needing any unmerged helper**: its compact **`63`-line (`<= 65`)** embedded read-only `verifier_script` (SHA-256 `2087cb629e3b`) uses `except ImportError:` fallback and verifies live cBioPortal `ovary_geomx_gray_foundation_2024=567`, `34` patients, `ROI_TYPES=407/160`, `197+24` gene disjointness, exact `F5=0.00e+00`, full JSON↔PSV parity, and `0` rank discrepancies across all `23` `is_control == true` tests in both live and `--offline` modes:
  - Live run: `VERIFIER: PASS (live_cbioportal:1/1; geomx=567,pts=34,Epi=407,Str=160; genes=197+24,ov=0; F5=0.00e+00; rows=4838,ctrl_tests=23,rk_err=0; max_diff=0.00e+00)`
  - Offline run: `VERIFIER: PASS (offline_verified:1/1; geomx=567,pts=34,Epi=407,Str=160; genes=197+24,ov=0; F5=0.00e+00; rows=4838,ctrl_tests=23,rk_err=0; max_diff=0.00e+00)`
- **`09-2` (Do not open methylation panel on CPTAC-sized cohorts):** Does not apply to `D210`, which analyzes spatial GeoMx transcriptomics (`ovary_geomx_gray_foundation_2024`) and opens zero bulk or regulatory-region methylation panels.
- **`09-3` (Shorten the first paragraph):** Section 1 opens with two crisp sentences carrying only the patient-clustered conclusion, matched-null shares, and exact patient unit / effective sample size (`M = 34`, `M_paired = 28`, `n_eff_kish`, curvature `n_eff`); all secondary breakdowns follow in paragraph 2 and tables.
- **`09-4` (Spatial data: name the unit, make clustered within-patient result primary, state `n_eff`):** Directly answered as the core design of `D210`. Every Pillar 1 and Pillar 2 primary inference treats the **`M = 34` patients (`M_paired = 28`)** as the primary statistical unit (exact Kish `ICC`/`DEFF`/`n_eff`, patient-level Wilcoxon signed-rank, `B = 200` patient-cluster sign-flip & patient-block graph permutations, and `1,000`-draw patient-cluster block bootstrap 95% CIs).
- **`09-5` (Lean: say what a module adds):** Does not apply to `D210`, which adds zero Lean 4 modules or theorems.
- **`09-6` & `10-1` (Answer round `REV-2026-12-08-09` explicitly):** Answered in `> **Feedback read:** REV-2026-12-08-09 (and REV-2026-12-08-10)` and item-by-item above.
- **`10-2` (One GPU, two queued runs — avoid GPU collision):** `D210` is **100% CPU-only** (pure Python stdlib + NumPy sparse CG and exact integer min-cost max-flow), uses `0` GPU resources, and opens no GPU protocol, ensuring zero collision with the HepG2/Jurkat/CellGemma blend GPU queue.

## Rule commit seen

Rule commit seen: `a9080c4bb66517309221f1cf84f906c58942f0c9`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/check_ledger.py`
- `results/ext_d208_orgasim_topo_spatial_geomx_sheaf_laplacian.json`
- `results/ext_d208_orgasim_topo_spatial_geomx_sheaf_laplacian_facts.md`

## Search record

- Reused verified live cBioPortal GeoMx cohort `ovary_geomx_gray_foundation_2024` (`allSampleCount = 567`, `M = 34` patients with GeoMx ROIs out of `43` registered study patients, `M_paired = 28` two-compartment patients; `/samples?pageSize=10000` `pages_fetched=1, rows_fetched_total=567, truncated=false`; `/clinical-data?clinicalDataType=SAMPLE&pageSize=10000` `pages_fetched=1, rows_fetched_total=3953, truncated=false`; `ROI_TYPES`: `407` Epithelial, `160` Stroma, `0` missing; `1` pre-specified grouping tried per `07-2`).
- Verified exact `197` feature genes (SHA-256 `0551a8ffcf1e`) and `24` target genes (`0` overlap) from `D208` on `origin/main`, reproducing `D208`'s exact `k = 8` `OrgaComplex` (`|V| = 567`, `|E| = 3060`, `|T| = 4791`, Hodge `||B1 @ B2||_F = 0.00e+00`, `n_cross = 161`, pooled `delta_ORC = -0.054867`, pooled `delta_BF = -0.053494`) and `D208`'s exact Ridge `OOS R^2` across all `3` targets (`0.807230`, `0.582657`, `0.649967`).
- Exact `F5` unit checks (`C_4` BF=`+1.0`, `C_4` ORC=`+0.5`, `5x5 Z^2` torus BF=`0.0`, `4x4 Z^2` torus BF=`+0.5`, `K_4` ORC=`+2/3`) pass with `max_abs_error = 0.00e+00`. `O(d)` sheaf operator (`d = 6`) satisfies `max ||O_uv^T O_uv - I||_F = 1.26e-15` and exact reduction to Scalar Normalized Laplacian at `O_uv = I` (`max_err = 0.00e+00`).

## 2. Exact Kish `ICC`, Design Effect (`DEFF`), & Effective Sample Size (`n_eff`) (`09-4`)

Across **`M = 34` patients** (`N = 567` ROIs; cluster sizes `5`–`49`, median `15.5`), Kish's unequal-cluster average is **`m_0 = 16.5256`** and Kish's unequal-cluster effective patient count is **`n_eff_kish = (sum n_i)^2 / sum(n_i^2) = 26.18`** (down from `34` patients due to cluster-size imbalance).

| ROI-Level Variable | One-Way ANOVA `ICC` | Design Effect `DEFF` | Effective Sample Size `n_eff` | `%` of Naive `N = 567` |
| :--- | ---: | ---: | ---: | ---: |
| `v_ORC_vertex_avg` | `0.1770` (`raw=0.1770`) | `3.747` | **`151.31`** | `26.7%` |
| `v_BF_vertex_avg` | `0.2038` (`raw=0.2038`) | `4.164` | **`136.17`** | `24.0%` |
| `EpiStr_Score` | `0.1129` (`raw=0.1129`) | `2.752` | **`206.02`** | `36.3%` |
| `Prolif_Score` | `0.3043` (`raw=0.3043`) | `5.724` | **`99.05`** | `17.5%` |
| `Immune_Score` | `0.1204` (`raw=0.1204`) | `2.869` | **`197.66`** | `34.9%` |
| `ROI_TYPES_Epithelial` | `0.0917` (`raw=0.0917`) | `2.423` | **`233.96`** | `41.3%` |

## 3. Pillar 1 Primary Analysis — Patient-Clustered Boundary Curvature (`09-4`)

Each patient `p` receives equal weight (`1` vote per patient) via `d_p = mean_cross(p) - mean_same(p)`. Within-patient edges comprise `1124/3060` (`36.73%`) of all edges, with `50` cross-compartment edges concentrated in **`M_edge_paired = 8/34`** patients (`2` patients carry `35/50 = 70.0%`). Across all incident edges, `4` patients carry `129/272 = 47.4%` of cross-edge incidences. Two-sided permutation ranks (`B = 200`, `is_control = true`, `0` rank discrepancies) and `1,000`-draw patient-cluster block bootstrap 95% CIs (`M = 34` patients):

| Contrast (Patient-Level Unit) | `M` (`Neg`) | Patient Mean `d_p` | Patient-Boot 95% CI | Wilcoxon `p` (`q_4`) | Sign-Flip Null Share (`rank`, `q_4`) | Within-Pt Label Perm (`rank`, `q_4`) |
| :--- | :---: | ---: | :--- | :--- | :--- | :--- |
| `ORC_W1__within_patient_edges` (Primary (`q_4`)) | `8` (`6` neg) | `-0.172606` | `[-0.3760, -0.0082]` | `0.1094` (`0.4375`) | `53.28%` (`23/201`, `0.4577`) | `9.25%` (`1/201`, `0.0100`) |
| `BF__within_patient_edges` (Primary (`q_4`)) | `8` (`5` neg) | `-0.236562` | `[-0.6161, +0.1179]` | `0.3125` (`0.6250`) | `64.80%` (`48/201`, `0.4776`) | `18.35%` (`1/201`, `0.0100`) |
| `ORC_W1__patient_incident_paired28` (Primary (`q_4`)) | `25` (`13` neg) | `-0.020536` | `[-0.0879, +0.0475]` | `0.7112` (`0.7112`) | `136.48%` (`116/201`, `0.5771`) | `40.71%` (`10/201`, `0.0547`) |
| `BF__patient_incident_paired28` (Primary (`q_4`)) | `25` (`12` neg) | `+0.051529` | `[-0.0992, +0.2096]` | `0.5782` (`0.7112`) | `118.11%` (`110/201`, `0.5771`) | `38.61%` (`11/201`, `0.0547`) |
| `ORC_W1__patient_incident_all34` (Sensitivity) | `29` (`17` neg) | `-0.067339` | `[-0.1482, +0.0021]` | `0.1901` (`NA`) | `43.87%` (`23/201`, `NA`) | `21.07%` (`1/201`, `NA`) |
| `BF__patient_incident_all34` (Sensitivity) | `29` (`16` neg) | `-0.043912` | `[-0.2143, +0.1084]` | `0.6856` (`NA`) | `168.65%` (`133/201`, `NA`) | `78.30%` (`67/201`, `NA`) |

- **Pooled `D208` Edge Contrast Under Patient-Cluster Block Bootstrap (`1,000` Draws of `M = 34` Patients):** `ORC W_1` `delta = -0.054867`, 95% CI **`[-0.136602, -0.005411]`** (barely excludes zero); `Balanced Forman` `delta = -0.053494`, 95% CI **`[-0.187535, +0.038012]`** (crosses zero).
- **Degree-Confounding Diagnostic (`v_ORC` / `v_BF` Boundary vs Interior ROI Averages, `M = 25/28` Paired Patients):** Although unpermuted Wilcoxon appears nominally significant (`v_ORC` `mean = -0.036760`, `p = 0.0275`; `v_BF` `mean = -0.051745`, `p = 0.1266`), matched within-patient ROI label permutations expose **`111.78%`** (`v_ORC`, rank `97/201`) and **`188.29%`** (`v_BF`, rank `143/201`) matched-null share because high-degree ROIs mechanically have higher probability of crossing under random labels.

## 4. Pillar 2 Primary Analysis — Patient-Clustered Block-Bootstrap & Patient-Block Permuted-Graph Nulls (`M = 34` Patients)

Patient-grouped 5-fold outer CV (`34` patients, `0` same-patient ROI leakage) with 3-fold inner patient-grouped CV for resolvent diffusion `(I + tau L)^{-1}` (`tau in {0.25, 0.5, 1.0, 2.0, 4.0}`, `lambda in {0.1, 1.0, 10.0, 50.0}`). Ridge `OOS R^2` reproduces `D208` to 6 decimals (`EpiStr: 0.807230`, `Prolif: 0.582657`, `Immune: 0.649967`). One-sided upper-tail `B = 200` **patient-block permuted-graph nulls** (`obs_delta > 0` gated `BH q_3`) + exact patient-level paired Wilcoxon (`M = 34` patient MSEs) + `1,000`-draw patient-cluster block bootstrap 95% CIs:

| Target | Contrast | Pooled `Delta R^2` | Patient-Boot `Delta R^2` 95% CI | Patient Mean `MSE` Drop (`Pts > 0`) | Patient Wilcoxon (`M = 34`) | Patient-Block Graph Perm (`B = 200`) |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| `EpiStr_Score` | `OdSheaf_vs_ScalarLap_R2` | `-0.000309` | `[-0.0047, +0.0043]` | `-0.000941` (`12/34`) | `0.1166` (`q_3=0.3499`) | `NA` (`obs <= 0`) (`80/201`, `q_3=0.5970`) |
| `Prolif_Score` | `OdSheaf_vs_ScalarLap_R2` | `+0.001015` | `[-0.0040, +0.0058]` | `+0.000678` (`16/34`) | `0.6606` (`q_3=0.7871`) | `1213.84%` (`197/201`, `q_3=0.9801`) |
| `Immune_Score` | `OdSheaf_vs_ScalarLap_R2` | `-0.000187` | `[-0.0066, +0.0056]` | `-0.000568` (`17/34`) | `0.7871` (`q_3=0.7871`) | `NA` (`obs <= 0`) (`41/201`, `q_3=0.5970`) |
| `EpiStr_Score` | `OdSheaf_vs_Ridge_R2` | `-0.000380` | `[-0.0031, +0.0026]` | `+0.000470` (`14/34`) | `0.8660` (`q_3=1.0000`) | `NA` (`obs <= 0`) (`1/201`, `q_3=0.0075`) |
| `Prolif_Score` | `OdSheaf_vs_Ridge_R2` | `+0.000375` | `[-0.0052, +0.0044]` | `-0.000769` (`17/34`) | `1.0000` (`q_3=1.0000`) | `494.42%` (`163/201`, `q_3=0.8109`) |
| `Immune_Score` | `OdSheaf_vs_Ridge_R2` | `+0.005065` | `[-0.0070, +0.0156]` | `+0.000959` (`16/34`) | `0.8001` (`q_3=1.0000`) | `-316.97%` [null opposite] (`1/201`, `q_3=0.0075`) |
| `EpiStr_Score` | `ScalarLap_vs_Ridge_R2` | `-0.000071` | `[-0.0069, +0.0064]` | `+0.001412` (`22/34`) | `0.1478` (`q_3=0.4434`) | `NA` (`obs <= 0`) (`61/201`, `q_3=0.3035`) |
| `Prolif_Score` | `ScalarLap_vs_Ridge_R2` | `-0.000640` | `[-0.0067, +0.0042]` | `-0.001448` (`17/34`) | `0.8660` (`q_3=0.8660`) | `NA` (`obs <= 0`) (`8/201`, `q_3=0.0597`) |
| `Immune_Score` | `ScalarLap_vs_Ridge_R2` | `+0.005253` | `[-0.0033, +0.0125]` | `+0.001527` (`21/34`) | `0.3605` (`q_3=0.5407`) | `-194.47%` [null opposite] (`1/201`, `q_3=0.0149`) |

- **Pillar 2 Directional Pass Counts (`q_3 <= 0.05` with `obs_delta > 0`):** `OdSheaf_vs_ScalarLap_R2` = **`0/3`** (perm), **`0/3`** (Wilcoxon), **`0/3`** (boot 95% CI > 0); `OdSheaf_vs_Ridge_R2` = **`1/3`** (perm), **`0/3`** (Wilcoxon); `ScalarLap_vs_Ridge_R2` = **`1/3`** (perm), **`0/3`** (Wilcoxon). Note that even on `Immune_Score`, `O(d)` Sheaf trails Scalar Laplacian slightly under resolvent diffusion (`-0.000187`), and on `Prolif_Score` its tiny `+0.001015` lead has patient-cluster 95% CI `[-0.0040, +0.0058]` and Wilcoxon `p = 0.6606`.

## Opposite findings

1. **Pooled `D208` Pillar 1 `ORC W_1` significance does NOT survive unweighted patient-level inference:** While pooled edge-level `delta_ORC = -0.054867` barely excludes zero under patient-cluster bootstrap (`[-0.1366, -0.0054]`), unweighted patient-level Wilcoxon (`p = 0.1094` on `M = 8` within-patient edges; `p = 0.7112` on `M = 25` paired incident edges), patient sign-flip permutations (`q_4 = 0.4577` / `0.5771`), and `3/4` unweighted patient-cluster 95% CIs cross zero (with only `ORC_W1__within_patient_edges` barely excluding zero at `[-0.3760, -0.0082]` across `M = 8` patients).
2. **Within-patient label permutation vs patient-level sign-flip diverge on `M_edge_paired = 8` patients:** On the `8` patients having within-patient cross-compartment edges, graph-conditioned within-patient label permutation yields `1/201` (`9.25%` `ORC` / `18.35%` `BF` null share, `q_4 = 0.0100`) because `6/8` patients have steep negative within-patient bridge curvature, yet patient-cluster sign-flip (`p = 0.1144`) and exact Wilcoxon (`p = 0.1094`) remain null due to `M = 8` small patient count and positive `d_p` in `Pt-39` (`+0.0867`, `19/50` cross edges) and `Pt-21` (`+0.2037`).
3. **`Balanced Forman` flips sign on two-compartment patient-incident averages (`+0.051529`):** Restricting incident edges to the `25/28` two-compartment patients turns unweighted patient-mean `Balanced Forman` positive (`+0.051529`, Wilcoxon `p = 0.5782`).
4. **Unpermuted ROI-level boundary-vs-interior curvature tests are severely degree-confounded:** Naive patient-paired Wilcoxon gives `p = 0.0275` (`v_ORC`), but matched within-patient label permutation shows `111.78%` (`v_ORC`) and `188.29%` (`v_BF`) of the shift arises under random labels.
5. **Pillar 2 `O(d)` Sheaf fails to beat Scalar Laplacian (`0/3` across every patient-clustered test):** None of the `3` gene-disjoint targets passes patient-level Wilcoxon `q_3 <= 0.05`, patient-cluster 95% CI > 0, or patient-block permuted-graph `q_3 <= 0.05` (`0/3`).

## Exploratory Scope & Limitations

This analysis is strictly **Exploratory** computational graph-topology and patient-clustered statistical inference research on public GeoMx spatial transcriptomics ROI Z-scores (`ovary_geomx_gray_foundation_2024`, `M = 34` patients, `N = 567` ROIs). Because public cBioPortal metadata lacks physical `(x, y)` tissue coordinates, the `k = 8` `OrgaComplex` captures transcriptional niche adjacency rather than physical micrometer adjacency, and only `8/34` patients have direct within-patient cross-compartment edges in transcriptional `k = 8` space. Larger multi-patient spatial cohorts (`M >= 100` patients) with physical slide coordinates are required before drawing generalizable spatial-curvature conclusions. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made.

## Corrections after review

Round REV-2026-12-08-12 read the embedded 63-line verifier (json, math, urllib GET only; hash matches) and ran it live: PASS (1/1 live study total, 567 ROIs, 34 patients, Epithelial 407, Stroma 160, 197 + 24 genes with no overlap, 4838 rows, 23 control tests, PSV to JSON difference 0). At source I recomputed the Kish effective sample size from cBioPortal's sample-to-patient map of ovary_geomx_gray_foundation_2024: 34 patients, 567 ROIs, (sum n)^2 / sum n^2 = 26.18, equal to the package. Reading: with the patient as the unit this answers 09-4 and changes the reading of D208. D208's Pillar 1 curvature effect (null share 15.8 to 17.2% under ROI label permutations) does not survive at the patient level: 0/4 tests pass BH-FDR on Wilcoxon and on patient sign-flip, and the patient-cluster null share reaches 53.3% and 136.5% on two edge types. Treat D208's Pillar 1 as not supported; Pillar 2 stays null. One cohort, 34 patients, 28 with both compartments: low power, and the package says so.
