# Loop D208 Facts — OrgaSim-Topo Pillars 1 & 2 (`Understand` & `Predict`: `O(d)` Cellular Sheaf vs Scalar Graph Laplacian & Heterophilic Boundary Curvature) on Institution-External Spatial GeoMx Cohort `ovary_geomx_gray_foundation_2024` (`n = 567` ROIs, `34` Patients) (`ext/D208`)

> *Writer: Antigravity / Gemini | Date: 2026-12-08 | Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.*
> **Feedback read:** REV-2026-12-08-07 (and REV-2026-12-08-08)

**Headline Summary (Honest Mixed Result — Pillar 1 Positive on Exact `ORC W_1`, Pillar 2 Null for `O(d)` Sheaf vs Scalar Laplacian after BH-FDR, with `03-2` Matched-Null Shares):** On the institution-external, non-TCGA, non-MSK spatial GeoMx WTA cohort `ovary_geomx_gray_foundation_2024` (Gray Foundation, *Kader et al., Cancer Discov. 2024*, PMID `39386723`, `n = 567` spatial ROIs across `34` patients, `0` prior mentions on `origin/main`; `1` pre-specified compartment grouping tried: `ROI_TYPES` `Epithelial` `n = 407` vs `Stroma` `n = 160`), **Pillar 1 (`Understand`)** finds that cross-compartment (`Epithelial`-`Stroma`, `161/3,060 = 5.26%`) edges carry significantly more negative exact Ollivier-Ricci `W_1` curvature (`-0.018902` vs `+0.035965`, `delta_ORC = -0.054867`) than same-compartment edges, with `200` matched compartment-label permutations capturing only **`15.80%`** `(mean |null| / |obs|)` (global, rank `1/201`, `p = 0.004975`, `q_4 = 0.009950`) and **`17.24%`** `(mean |null| / |obs|)` (within-patient, rank `1/201`, `p = 0.004975`, `q_4 = 0.009950`) of the observed shift (`2/4` Pillar 1 tests pass `q_4 <= 0.05`; exact Topping Def. 1 Balanced Forman `delta_BF = -0.053494` has `37.88%` / `43.08%` null share and fails `q_4 <= 0.05` at `q_4 = 0.059701`). In contrast, **Pillar 2 (`Predict`) is honestly mostly null for `O(d)` cellular sheaf diffusion**: across `3` strictly gene-disjoint continuous biological targets (`197` feature genes vs `24` target genes, `0` overlap) under patient-grouped 5-fold CV, **`0/3` targets pass BH-FDR `q_3 <= 0.05` for `O(d)` Sheaf beating Scalar Normalized Graph Laplacian** (`EpiStr_Score`: `O(d)` Sheaf loses to both Ridge `0.807230` and ScalarLap `0.807178` at `0.806962`, `rank 75/201`; `Prolif_Score`: `O(d)` Sheaf `0.585043` trails ScalarLap `0.585652` and permuted-graph null captures `71.14%` of `O(d)` Sheaf's `+0.002386` gain over Ridge; `Immune_Score` is a **single-target nominal lead only** at `delta_R2 = +0.004032` vs random `O(d)` transport `-0.005799`, `-143.83%` [matched null moves opposite], rank `7/201`, `p = 0.034826`, **`q_3 = 0.104478 > 0.05`**), and at matched `0.9000` split-conformal coverage (`24-4`) **plain Ridge produces narrower intervals than `O(d)` Sheaf on `2/3` targets** (`EpiStr_Score` and `Immune_Score`).

**PSV Filter & Multiplicity (`21-3`, `24-2`):** `ext_d208_orgasim_topo_spatial_geomx_sheaf_laplacian_summary.psv` holds **`3479`** data rows (`279` primary `is_control == false`, `3200` matched-null draws `is_control == true`, `B = 200` draws per test across `4` Pillar 1 + `12` Pillar 2 = `16` audited tests, `0` empty/degenerate draws, `0` duplicate keys, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. Benjamini-Hochberg `BH-FDR` multiplicity correction is applied within each pre-specified family (`q_4` for Pillar 1; `q_3` per Pillar 2 contrast family and joint `q_12` across all 12 Pillar 2 contrasts). Permutation floor `1/201 = 0.004975`: **`5/16`** (`31.25%`) total raw tail hits sit on the `1/201` floor — **`4` positive-direction tests** (`2` Pillar 1 `ORC W_1` two-sided boundary-shift tests + `2` Pillar 2 `Immune_Score` graph-vs-Ridge tests with `obs_delta > 0`) plus **`1` wrong-sign test** (`EpiStr_Score` `OdSheaf_vs_Ridge_R2`, `obs_delta = -0.000268 < 0`, which ranks `1/201` on the one-sided upper tail only because the permuted-graph null degrades further to `-0.006332` and is excluded from directional gain pass counts).

## Feedback Addressed

- **`07-1` (Say "external" only for institution-external cohorts; note `D202` attrition correction):** `ovary_geomx_gray_foundation_2024` (Gray Foundation, *Kader et al., Cancer Discov. 2024*, PMID `39386723`) is strictly **institution-external** (non-TCGA, non-MSK; `0` overlap with `MSK-MET`/`MSK-CHORD`; `567/567` ROIs retained, `0%` attrition). In addition, this package explicitly acknowledges the `07-1` correction to merged `D202`: `crc_msk_2026` (`7,237 -> 192`, `3,474` overlapping `MSK-MET` and `5,457` overlapping `MSK-CHORD`) and `breast_msk_2025` (`3,879 -> 141`, `1,793` and `2,552` overlapping) are non-overlapping MSK remainders rather than institution-external cohorts; only `prad_su2c_2019` (`n = 384`, `0` overlap) is institution-external in `D202`.
- **`07-2` (Mark post-hoc groupings as exploratory in sentence 1; state number of groupings tried):** **`1` pre-specified grouping was tried** — the primary binary GeoMx spatial segmentation attribute `ROI_TYPES` (`Epithelial` `n = 407` vs `Stroma` `n = 160`, `0` missing values; `28/34` patients contain both compartments). Zero post-hoc groupings or alternative partitions were tested.
- **`07-3` (Stop copying the 150-180-line boilerplate verifier):** `ext_d208_orgasim_topo_spatial_geomx_sheaf_laplacian.json` embeds ONLY a compact **`64`-line (`<= 65`)** package-specific read-only `verifier_script` (SHA-256 `6a72ca087d40`) that imports the shared verifier helper (`ext_live_source_verifier.py`, proposed on owner-gated branch `feat/sim-ext-live-source-verifier-07-3 @ f0f1330`, narrowed to `except ImportError:`) if present on disk, with a minimal stdlib `urllib`/`json` fallback and `197`/`24` feature-target gene disjointness verification in both live (`05-2`) and `--offline` modes:
  - Live run: `VERIFIER: PASS (live_cbioportal:1/1; geomx=567,Epi=407,Str=160; genes=197+24,ov=0; F5_err=0.00e+00; rows=3479; max_delta=3.23e-07)`
  - Offline run: `VERIFIER: PASS (offline_receipt:1/1; geomx=567,Epi=407,Str=160; genes=197+24,ov=0; F5_err=0.00e+00; rows=3479; max_delta=3.23e-07)`
- **`07-4` (Open the next regulatory-region methylation question with a preflight, not a panel):** `D208` opens zero bulk or regulatory-region methylation panels (it advances `OrgaSim-Topo` Pillars 1 & 2 on spatial GeoMx transcriptomics); the next regulatory-region methylation question identified in `D203` awaits a dedicated `p0-preflight` minimum detectable effect (`MDE`) analysis before any cohort panel is executed.
- **`07-5` & `08-1`:** Opened with `Writer`, `Date`, `not human-checked`, and `> **Feedback read:** REV-2026-12-08-07 (and REV-2026-12-08-08)`, answered `07-1` through `07-5` and `08-1` explicitly, and listed only files present on `origin/main @ 00ab5dd` under `## Files opened`.

## Rule commit seen

Rule commit seen: `00ab5ddb21d03cf0b992cd1703b256b190e04c7b`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `results/ext_d202_orgagemma_v4_gated_three_fresh_external_cohorts_facts.md`
- `results/ext_d203_fresh_cohort_methylation_multimodal_family_closure_facts.md`
- `results/ext_d204_orgasim_topo_counterfactual_and_regime_shift_facts.md`

## Search record

- Checked `origin/main` (`00ab5dd`) via `git grep -i "geomx\|gray_foundation" origin/main -- results/` -> **`0` hits** (`ovary_geomx_gray_foundation_2024` is 100% fresh on `origin/main`).
- Queried live cBioPortal REST API `https://www.cbioportal.org/api/studies/ovary_geomx_gray_foundation_2024` (`allSampleCount = 567`, `34` patients, `28` patients with both `Epithelial` and `Stroma` ROIs), sample clinical data (`clinicalDataType=SAMPLE, pageSize=10000, pages_fetched=1, rows_fetched_total=3953, truncated=false`; `ROI_TYPES`: `407` `Epithelial`, `160` `Stroma`, `0` missing; `LOT_HUMAN_NGS_WHOLE_TRANSCRIPTOME_ATLAS_RNA_1_0`: `HW0040123` `318`, `HWTA21003` `160`, `H006053` `89`), and `ovary_geomx_gray_foundation_2024_mrna_seq_read_counts_Zscores` across `221` pre-specified HUGO genes (`221/221` resolved, `125,307` records, `567/567` complete ROIs with `0` missing values).
- **Strict Feature–Target Gene Disjointness (`0` Overlap, Machine-Verified):** The complete sorted list of all `197` feature genes (signaling, DNA repair, chromatin, metabolism, adhesion, TME; SHA-256 `0551a8ffcf1edba0462a3388f3fd4dac6a59d992d472c363f2eae1721e5e1bb0`, prefix `0551a8ffcf1e`, stored in `source_provenance_receipt.feature_gene_list_disjoint`) is used strictly to compute PCA coordinates, the `OrgaComplex` graph, and stalk vectors; the `24` canonical target genes (`Epi`: `EPCAM, KRT7, KRT8, KRT18, KRT19, CDH1`; `Str`: `COL1A1, COL1A2, COL3A1, FN1, VIM, FAP`; `Prolif`: `MKI67, TOP2A, PCNA, CDK1, CCNB1, UBE2C`; `Immune`: `PTPRC, CD3D, CD3E, CD8A, GZMA, NKG7`) are strictly excluded from all graph and stalk computations, and `verifier_script` asserts `len(feat) == 197`, `len(targ) == 24`, `set(feat).isdisjoint(targ)`, and exact `feature_gene_list_sha256` match.

## Exact `F5` Unit Checks & `OrgaComplex` 2-Complex Geometry

Exact Topping Def. 1 Balanced Forman (`(len(s4i) + len(s4j)) / (gmax * dmax)`) and exact integer min-cost max-flow Ollivier-Ricci `W_1` (`alpha = 0.5`) achieve **`0.00e+00`** max error across all `5/5` canonical unit graphs (`C_4` BF=`+1.0`, `C_4` ORC=`+0.5`, `5x5 Z^2` torus BF=`0.0`, `4x4 Z^2` torus BF=`+0.5`, `K_4` ORC=`+2/3`).

- **Non-planar `k = 8` GeoMx `OrgaComplex` (PCA-10 of `197` feature genes):** `|V| = 567`, `|E| = 3060`, `|T| = 4791` triangles, connected, Hodge boundary exactness **`||B1 @ B2||_F == 0.00e+00`**, `n_cross = 161` (`5.26%`) cross-compartment edges, `n_same = 2899` same-compartment edges, `n_boundary_rois = 139`, `n_interior_rois = 428`.
- **2D Planar Delaunay Interior Margin Check (`PC1`-`PC2`):** `|E| = 1681`, `|T| = 1115`, convex hull = `17` ROIs, interior after strictly excluding convex hull + 1-hop margin = `501` ROIs, Hodge exactness **`||B1_del @ B2_del||_F == 0.00e+00`**, mean interior hexatic order `|psi_6| = 0.369533`, mean planar Gauss–Bonnet `|deg - 6| = 1.079840`. Because planar Delaunay interior edges share `t = 2` triangles where Balanced Forman degenerates, discrete Ricci curvature is computed on the non-planar `k = 8` `OrgaComplex`.
- **`O(d)` Cellular Sheaf Operator Verification (`d = 6`):** Minimal geodesic `SO(d)` Procrustes restriction maps `O_uv` satisfy orthogonality `max ||O_uv^T O_uv - I_d||_F = 1.75e-15` and exact reduction to the Scalar Normalized Graph Laplacian when `O_uv = I_d` (`max |H_scalar - H_sheaf(I)| = 0.00e+00`). Fold-0 stalk Dirichlet energy drops from `4833.2799` (scalar) to `1571.4522` (`O(d)` sheaf).

## Pillar 1 — `Understand` (Heterophilic Compartment Boundary Curvature, `B = 200` Matched Label Permutations)

Comparing cross-compartment (`Epithelial`-`Stroma`, `n = 161`) vs same-compartment (`n = 2899`) edges on the non-planar `k = 8` `OrgaComplex`. Two-sided empirical ranks on `abs(obs_delta)` against `B = 200` exact compartment-count-preserving global permutations AND `B = 200` within-patient permutations (`is_control = true`, `0` empty draws).

| Curvature Metric | Null Scheme (`B = 200`) | Cross Mean | Same Mean | `Obs Delta` (`Cross - Same`) | Null `Mean(abs)` | Matched-Null Share | Rank | `emp_p` | `BH q_4` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: |
| Exact `ORC W_1` (`alpha=0.5`) | Global `407/160` perm | `-0.018902` | `+0.035965` | `-0.054867` | `0.008669` | `15.80%` | `1/201` | `0.004975` | `0.009950` |
| Exact `ORC W_1` (`alpha=0.5`) | Within-patient perm | `-0.018902` | `+0.035965` | `-0.054867` | `0.009460` | `17.24%` | `1/201` | `0.004975` | `0.009950` |
| Exact `Balanced Forman` (`F5`) | Global `407/160` perm | `-0.346415` | `-0.292921` | `-0.053494` | `0.020264` | `37.88%` | `9/201` | `0.044776` | `0.059701` |
| Exact `Balanced Forman` (`F5`) | Within-patient perm | `-0.346415` | `-0.292921` | `-0.053494` | `0.023044` | `43.08%` | `12/201` | `0.059701` | `0.059701` |

- **GeoMx Reagent-Lot Confounding Check:** `2,856/3,060` (`93.3%`) edges connect ROIs processed on the same WTA reagent lot (`HW0040123`, `HWTA21003`, or `H006053`). Restricting strictly to same-lot edges (`146` cross vs `2,710` same) preserves and strengthens the negative boundary shift (`delta_ORC = -0.062582`, `delta_BF = -0.077452`).

## Pillar 2 — `Predict` (`O(d)` Cellular Sheaf vs Scalar Normalized Graph Laplacian vs Ridge + Matched-Coverage Split-Conformal `24-4`)

Patient-grouped 5-fold outer CV (`34` patients, `0` same-patient ROI leakage); standardization, `PCA(d = 6)`, and inner 3-fold patient-grouped hyperparameter tuning (`tau in {0.25, 0.5, 1.0, 2.0, 4.0}`, `lambda_ridge in {0.1, 1.0, 10.0, 50.0}`) fit strictly inside training folds with zero target leakage.

### Point Accuracy & Heterophilic Boundary MSE (`n_bnd = 139`, `n_int = 428`)

| Target Score | Model | `OOS R^2` | `RMSE` | `Spearman rho` | `Boundary MSE` | `Interior MSE` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `EpiStr_Score` | `Ridge` | `0.807230` | `0.604324` | `0.820327` | `0.445574` | `0.339107` |
| `EpiStr_Score` | `ScalarLap` | `0.807178` | `0.604407` | `0.820503` | `0.454239` | `0.336425` |
| `EpiStr_Score` | `OdSheaf` | `0.806962` | `0.604744` | `0.820620` | `0.450400` | `0.338212` |
| `Prolif_Score` | `Ridge` | `0.582657` | `0.497713` | `0.763550` | `0.167178` | `0.273875` |
| `Prolif_Score` | `ScalarLap` | `0.585652` | `0.495924` | `0.765192` | `0.167409` | `0.271445` |
| `Prolif_Score` | `OdSheaf` | `0.585043` | `0.496288` | `0.765445` | `0.167518` | `0.271888` |
| `Immune_Score` | `Ridge` | `0.649967` | `0.450042` | `0.808656` | `0.316791` | `0.165433` |
| `Immune_Score` | `ScalarLap` | `0.653701` | `0.447635` | `0.807538` | `0.309699` | `0.164873` |
| `Immune_Score` | `OdSheaf` | `0.657733` | `0.445022` | `0.808499` | `0.308214` | `0.162265` |

### Pillar 2 Matched-Null Audit (`B = 200` Random `O(d)` Householder Transport & Degree-Preserving Graph Permutations)

**Ranking-Direction & Directional-Gain Gate Disclosure:** Whereas Pillar 1 uses **two-sided permutation ranks** (`1 + #{|null| >= |obs|}`), Pillar 2 uses **one-sided upper-tail ranks** (`1 + #{null >= obs}`, testing whether the observed contrast exceeds the permuted-graph or random-`O(d)` null) **AND requires `obs_delta > 0` (`obs_positive == true`) for a directional gain pass**. Under this directional gate, BH-FDR `q_3 <= 0.05` positive-gain pass counts are: `OdSheaf_vs_ScalarLap_R2` = **`0/3`**, `OdSheaf_vs_Ridge_R2` = **`1/3`** (`Immune_Score` `+0.007766` only; `EpiStr_Score` has `obs_delta = -0.000268 < 0`, so its raw upper-tail `q_3 = 0.007463` is excluded from directional gain passes, `2` raw tail hits including negative `obs_delta`), and `ScalarLap_vs_Ridge_R2` = **`2/3`** (`Prolif_Score` `+0.002995` and `Immune_Score` `+0.003734`; `EpiStr_Score` has `obs_delta = -0.000053 < 0`, excluded from directional gain passes, `3` raw tail hits including negative `obs_delta`).

| Target | Contrast | Null Control (`B = 200`) | `Obs Delta` | `Null Mean` | Null Share | Rank | `emp_p` | `BH q_3` | `BH q_12` |
| :--- | :--- | :--- | ---: | ---: | :--- | :---: | ---: | ---: | ---: |
| `EpiStr_Score` | `OdSheaf_vs_ScalarLap_R2` | `random_Od_householder_transport` | `-0.000215` | `-0.000789` | `NA` (obs <= 0) | `75/201` | `0.373134` | `0.373134` | `0.373134` |
| `EpiStr_Score` | `OdSheaf_vs_Ridge_R2` | `degree_preserving_graph_perm` | `-0.000268` | `-0.006332` | `NA` (obs <= 0) | `1/201` | `0.004975` | `0.007463` | `0.019900` |
| `EpiStr_Score` | `ScalarLap_vs_Ridge_R2` | `degree_preserving_graph_perm` | `-0.000053` | `-0.007777` | `NA` (obs <= 0) | `2/201` | `0.009950` | `0.014925` | `0.029851` |
| `EpiStr_Score` | `OdSheaf_vs_ScalarLap_bndMSE_drop` | `random_Od_householder_transport` | `+0.003839` | `+0.000711` | `18.52%` | `74/201` | `0.368159` | `0.368159` | `0.373134` |
| `Prolif_Score` | `OdSheaf_vs_ScalarLap_R2` | `random_Od_householder_transport` | `-0.000609` | `-0.002438` | `NA` (obs <= 0) | `49/201` | `0.243781` | `0.365672` | `0.351575` |
| `Prolif_Score` | `OdSheaf_vs_Ridge_R2` | `degree_preserving_graph_perm` | `+0.002386` | `+0.001698` | `71.14%` | `53/201` | `0.263682` | `0.263682` | `0.351575` |
| `Prolif_Score` | `ScalarLap_vs_Ridge_R2` | `degree_preserving_graph_perm` | `+0.002995` | `-0.003128` | `-104.43%` [matched null moves opposite] | `4/201` | `0.019900` | `0.019900` | `0.047761` |
| `Prolif_Score` | `OdSheaf_vs_ScalarLap_bndMSE_drop` | `random_Od_householder_transport` | `-0.000109` | `-0.000996` | `NA` (obs <= 0) | `72/201` | `0.358209` | `0.368159` | `0.373134` |
| `Immune_Score` | `OdSheaf_vs_ScalarLap_R2` | `random_Od_householder_transport` | `+0.004032` | `-0.005799` | `-143.83%` [matched null moves opposite] | `7/201` | `0.034826` | `0.104478` | `0.069652` |
| `Immune_Score` | `OdSheaf_vs_Ridge_R2` | `degree_preserving_graph_perm` | `+0.007766` | `-0.017322` | `-223.05%` [matched null moves opposite] | `1/201` | `0.004975` | `0.007463` | `0.019900` |
| `Immune_Score` | `ScalarLap_vs_Ridge_R2` | `degree_preserving_graph_perm` | `+0.003734` | `-0.005051` | `-135.27%` [matched null moves opposite] | `1/201` | `0.004975` | `0.014925` | `0.019900` |
| `Immune_Score` | `OdSheaf_vs_ScalarLap_bndMSE_drop` | `random_Od_householder_transport` | `+0.001485` | `-0.006078` | `-409.25%` [matched null moves opposite] | `33/201` | `0.164179` | `0.368159` | `0.281450` |

### Matched-Coverage Split-Conformal Intervals (`24-4`: Nominal `alpha = 0.10` & Interpolated `cov = 0.9000`)

| Target | Model | Nom-0.10 `Cov` | Nom-0.10 `Width` | Nom-0.10 `W/Marg` | Nom-0.10 `Winkler` | Matched `0.9000` `Width` | Matched `0.9000` `W/Marg` | Matched `0.9000` `Winkler` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `EpiStr_Score` | `Ridge` | `0.9436` | `2.3966` | `0.4194` | `2.8674` | `1.9431` | `0.3969` | `2.3639` |
| `EpiStr_Score` | `ScalarLap` | `0.9436` | `2.4078` | `0.4213` | `2.8895` | `2.0042` | `0.4093` | `2.4452` |
| `EpiStr_Score` | `OdSheaf` | `0.9453` | `2.4152` | `0.4226` | `2.8924` | `1.9677` | `0.4019` | `2.3980` |
| `Prolif_Score` | `Ridge` | `0.9030` | `1.6118` | `0.5665` | `2.1268` | `1.6077` | `0.5998` | `2.1231` |
| `Prolif_Score` | `ScalarLap` | `0.8959` | `1.6048` | `0.5641` | `2.1190` | `1.6141` | `0.6022` | `2.1416` |
| `Prolif_Score` | `OdSheaf` | `0.9012` | `1.6053` | `0.5642` | `2.1213` | `1.5988` | `0.5965` | `2.1092` |
| `Immune_Score` | `Ridge` | `0.8907` | `1.3501` | `0.5840` | `2.0456` | `1.4231` | `0.5664` | `2.1268` |
| `Immune_Score` | `ScalarLap` | `0.8942` | `1.3794` | `0.5967` | `2.0258` | `1.4251` | `0.5672` | `2.0587` |
| `Immune_Score` | `OdSheaf` | `0.8924` | `1.3563` | `0.5867` | `2.0142` | `1.4454` | `0.5753` | `2.1095` |

## Opposite findings

1. **`O(d)` Cellular Sheaf fails to beat Scalar Laplacian after BH-FDR (`0/3` pass `q_3 <= 0.05`):** On `EpiStr_Score` (`delta_R2 = -0.000215`, rank `75/201`) and `Prolif_Score` (`delta_R2 = -0.000609`, rank `49/201`), `O(d)` Sheaf trails Scalar Laplacian. Even on `Immune_Score` (`delta_R2 = +0.004032`), the nominal `p = 0.034826` fails BH-FDR (`q_3 = 0.104478 > 0.05`, `q_12 = 0.069652`).
2. **Neither diffusion operator beats plain Ridge on the primary compartment target `EpiStr_Score`:** Plain Ridge achieves both the highest `OOS R^2` (`0.807230`) and the lowest `Boundary MSE` (`0.445574`). Scalar Laplacian smoothing degrades boundary MSE to `0.454239`; `O(d)` Sheaf partially reduces that blurring to `0.450400` (rank `74/201`, `p = 0.368159`, null) without beating Ridge.
3. **High matched-null share on `Prolif_Score` (`O(d)` Sheaf vs Ridge):** On `Prolif_Score`, a random degree-preserving graph permutation already captures **`71.14%`** (`+0.001698` of `+0.002386`, rank `53/201`, `p = 0.263682`) of `O(d)` Sheaf's tiny gain over Ridge.
4. **Matched-coverage conformal intervals (`24-4`) favor Ridge on `2/3` targets:** At exact matched `0.9000` empirical coverage, plain Ridge gives narrower intervals than `O(d)` Sheaf on `EpiStr_Score` (`1.9431` vs `1.9677`) and `Immune_Score` (`1.4231` vs `1.4454`), with `O(d)` Sheaf improving width by only `0.55%` on `Prolif_Score` (`1.5988` vs `1.6077`).
5. **Pillar 1 Balanced Forman fails joint BH-FDR `q_4 <= 0.05`:** Unlike exact Ollivier-Ricci `W_1` (`15.80%`/`17.24%` null share, `q_4 = 0.009950`), Balanced Forman (`delta_BF = -0.053494`) exhibits `37.88%` (global) and `43.08%` (within-patient) null shares and sits above `0.05` after BH-FDR (`q_4 = 0.059701`).

## Exploratory Scope & Limitations

This analysis is strictly **Exploratory** computational graph-topology and cellular-sheaf research on publicly available GeoMx spatial transcriptomics ROI Z-scores (`ovary_geomx_gray_foundation_2024`, `n = 567` ROIs, `34` patients). Because the public cBioPortal release provides per-ROI expression profiles and compartment labels rather than physical slide `(x, y)` micrometer coordinates, the `OrgaComplex` graph represents transcriptional niche geometry rather than physical Euclidean tissue adjacency. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made.

## Corrections after review

Round REV-2026-12-08-09 read the embedded 64-line verifier (hash matches; urllib GET only) and ran it live: PASS (1/1 live study total, GeoMx 567 ROIs, Epithelial 407, Stroma 160, 197 feature genes and 24 target genes with no overlap, PSV to JSON difference 3e-07). Reading: a mixed result stated as such. Pillar 1: the exact Ollivier-Ricci curvature of the 161 cross-compartment edges is lower than that of same-compartment edges, with the matched label permutations (200) taking 15.8% to 17.2% of the shift; the Balanced Forman version fails BH-FDR (q = 0.0597). Pillar 2: 0/3 targets beat the scalar Laplacian after BH-FDR. One cohort, 34 patients with 567 ROIs from the same tissue sections, so ROIs are not independent; the within-patient permutation is the one to read. Not replicated elsewhere.
