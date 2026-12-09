Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-09 (09-1, carrying 08-1, 07-1, 06-1..06-5, 05-1..05-5) — changed: computed live cll_broad_2022 (1154 samples, 711 deduplicated TPM patients, 340 U-CLL vs 356 M-CLL, 538 CLL_EPITYPE-annotated) with 6/14 tests clearing BH-FDR q_14 <= 0.05 against B = 200 patient permutations (0 new GeoMx spatial-curvature cohorts per 05-3/06-2; 0 new EPIC methylation cohorts per 06-1, noting D226 AML GSE190931 passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %; 0 new Lean #66 modules per 05-4/06-4 with 65 modules on origin/main after D225; all rankings and the 1/201 = 0.004975 floor explicitly labeled exploratory per 06-3; zero mechanistic citation of the unrun #316 blend test per 06-4); not changed: Retained pure NumPy/stdlib exact W1 Ollivier-Ricci, Balanced Forman, Hodge B1@B2 == 0, normalized Ricci flow, and O(d) Procrustes sheaf definitions because origin/main OrgaSim-Topo invariants remain unchanged.

On live cll_broad_2022 (340 U-CLL vs 356 M-CLL patients), sample-complex Ricci bottlenecks and Ricci-flow Fiedler ARI pass BH-FDR (6/14). Conversely, 30-gene co-expression topology (0/3), Ricci-flow recall vs ExprDissim (-0.0059), and O(d) sheaf contrast (-0.0018) are null.

# Loop D230 Facts — OrgaSim-Topo Pillars 1 & 2 (`OrgaComplex`, `ORC`, `BF`, `O(d)` Sheaf, & `15`-Step Normalized Ricci Flow + Surgery) on Live `cll_broad_2022` (`n = 711` Deduplicated Patients) (`ext/D230`)

## Feedback Addressed & Compliance Disclosures (`09-1`, `08-1`, `07-1`, `06-1`..`06-5`, `05-1`..`05-5`)

- **`05-1` / `03-1` (Opening Two Short Sentences):** Sentence 1 has `19` words, Sentence 2 has `17` words (`36` words total `<= 45`, `2` sentences, `0` semicolons).
- **`05-3` / `06-2` (Spatial Curvature Line Stopped):** `0` new GeoMx spatial-curvature cohorts or packages added.
- **`06-1` (Methylation Line):** `0` third EPIC methylation cohort added; `D226` paediatric AML `GSE190931` "passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %".
- **`05-4` / `06-4` (Lean Line & Unrun `#316` Blend):** `0` Lean `#66` modules added (`65` modules on `origin/main` after `D225`); unrun `#316` blend test is never cited as mechanistic support (at most distant analogy).
- **`06-3` (Exploratory Rankings & Permutation Floor):** All `14` hypothesis rankings and the `6/14` tests sitting at the `1/201 = 0.004975` permutation floor are strictly **exploratory** (cannot rank floor-tied rows by `p_emp` alone; BH-FDR `q_14` floor `0.011609`).

## Rule commit seen: `a1f25493ffe3c34d5957dd5b940262c64787d7a4`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `results/ext_d155_molecular_ricci_vs_entropy_200_null.json`
- `results/ext_d159_spatial_sheaf_ricci_surgery_breast.json`
- `results/ext_d204_orgasim_topo_counterfactual_and_regime_shift.json`
- `results/ext_d226_geo_epic_enhancer_methylation_registered_run_facts.md`
- `results/ext_d227_spatial_geomx_oral_gse324769_intratissue_xy_facts.md`
- `results/ext_d228_orgagemma_v5_karpathy_autoresearch_21_hypotheses_facts.md`
- `sim/check_ledger.py`
- `sim/ext_pr_check.py`
- `sim/writer_selfcheck.py`

## Search record

- Verified `0` prior hits for `cll_broad_2022` on `origin/main`; queried live cBioPortal `/studies/cll_broad_2022` (`allSampleCount = 1154`, `cll_broad_2022_tpm = 715`, `cll_broad_2022_sequenced = 1075`), paginated `clinicalDataType=PATIENT` (`16397` rows, `pageSize=10000`) for `IGHV_MUTATION_STATUS`, and paginated `clinicalDataType=SAMPLE` (`26036` rows, `pageSize=10000`) for `CLL_EPITYPE` and `TUMOR_MOLECULAR_SUBTYPE`.
- Deduplicated `715` TPM samples to `711` unique patients (`4` dual-sample patients resolved deterministically to sequenced/epitype-annotated sample): `340` `IGHV-unmutated` (`U-CLL`), `356` `IGHV-mutated` (`M-CLL`), `15` missing `IGHV` excluded from subtype contrasts; `538`/`696` carry 3-class `CLL_EPITYPE` (`231` `n-CLL`, `83` `i-CLL`, `224` `m-CLL`).
- Verified `30/30` canonical CLL genes in `cll_broad_2022_mrna_seq_tpm` (`21450` complete values, transformed via `log2(TPM + 1)`); among `629`/`696` WES-sequenced patients (`291` `U-CLL`, `338` `M-CLL`), nonsynonymous driver rates follow expected CLL biology (`NOTCH1`: `27/291` vs `3/338`, `MYD88`: `0/291` vs `19/338`, `SF3B1`: `59/291` vs `41/338`, `TP53`: `31/291` vs `15/338`).
- **PSV Filter & Exact Invariants (`24-1`, `24-2`, `F5`):** `ext_d230_orgasim_topo_cll_broad_2022_hodge_ricci_sheaf_flow_summary.psv` holds `3031` rows (`231` primary `is_control == false`, `2800` matched-null draws `is_control == true` across `14` series x `B = 200`, `0` duplicate primary keys, `0` warnings). Exact unit checks pass (`C_4` `BF` err `0.00e+00`, `ORC` err `0.00e+00`, `K_4` `ORC` err `0.00e+00`, `4x4`/`5x5` torus `BF` err `0.00e+00`/`0.00e+00`), exact Hodge `max(|B1 @ B2|) == 0` on all `3` complexes, non-planarity holds (`|E| = 138`, `141 > 84`; sample `3197 > 2082`), `O(8)` orthogonality max error `3.94e-15`, and 15-step Ricci flow weight conservation drift `4.55e-13`.

## 1. Pillar 1 (`Understand` — `OrgaComplex`, `ORC`, `BF`, & `O(8)` Procrustes Sheaf)

- **30-Gene `k = 6` Co-Expression Complexes (`U-CLL` vs `M-CLL`):** `U-CLL` (`|E| = 138`, `T = 240`, `B1@B2 = 0`) vs `M-CLL` (`|E| = 141`, `T = 252`, `B1@B2 = 0`): `gene_d_orc = -0.010309`, `gene_d_bf = -0.068037`, and `gene_d_shf_lap_ratio = -0.007970`.
- **Sample `k = 6` Neighborhood Complex (`n = 696`, `|E| = 3197`, `T = 2844`, `B1@B2 = 0`, `676` cross-`IGHV` edges):** Boundary edges have significantly more negative `ORC` (`-0.149281` vs intra `-0.117536`, delta `-0.031745`, null mean `-0.000065`, share `0.20%`, `|abs|` share `17.09%`, rank `1/201`, `p = 0.004975`, `q_14 = 0.011609`) and more negative `BF` (`-0.696630` vs intra `-0.641310`, delta `-0.055320`, share `1.23%`, `|abs|` share `20.20%`, rank `1/201`, `p = 0.004975`, `q_14 = 0.011609`).
- **Sample Subgraph Dirichlet Energy (`U-CLL` minus `M-CLL`):** `O(8)` Sheaf `0.030248` (`E_shf(U)=0.196983`, `E_shf(M)=0.166735`, `p = 0.039801`, `q_14 = 0.061913`) vs Scalar `0.038085` (`E_lap(U)=0.258395`, `E_lap(M)=0.220310`, `p = 0.034826`, `q_14 = 0.061913`).

## 2. Pillar 2 (`Predict` — `15`-Step Ricci Flow + Surgery & `O(8)` Sheaf Diffusion) & Complete `14`-Test BH-FDR Ledger

- **Baseline & Pre-Surgery Comparators (`Raw_Unweighted` & `ExprDissim_Cut` vs `RicciFlow_Surgery_Cut`, `q = 20%` = `639` edges):** Raw unweighted Fiedler ARI is `0.035719` (`IGHV`) and `0.065213` (`CLL_EPITYPE`); `ExprDissim_Cut` gives boundary recall `0.261834`, boundary AUROC `0.548216`, Fiedler `IGHV` ARI `-0.000150`, and epitype ARI `-0.001574`; `RicciFlow_Surgery_Cut` gives boundary recall `0.255917`, boundary AUROC `0.557320`, Fiedler `IGHV` ARI `0.052879`, and epitype ARI `0.063734`.
- **`O(8)` Sheaf Diffusion vs Scalar Laplacian (`K = 3` steps, `eta = 0.35`):** Raw boundary contrast ratio `1.287624` smooths to `1.208758` under Scalar Laplacian, `1.206973` under `O(8)` Procrustes Sheaf (`delta = -0.001785`), and `1.222234` under Haar random `O(8)` maps.

| Test ID | Metric | Observed | Null Mean | Null SD | Share `null/obs` | `|null|/|obs|` | Rank (`/201`) | `p_emp` | `q_14` (BH-FDR) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `gene_d_orc` | 30-gene U-CLL vs M-CLL delta ORC | `-0.010309` | `0.000254` | `0.012930` | `-2.47%` | `99.84%` | `87/201` | `0.432836` | `0.482587` |
| `gene_d_bf` | 30-gene U-CLL vs M-CLL delta BF | `-0.068037` | `0.001462` | `0.036099` | `-2.15%` | `42.45%` | `16/201` | `0.079602` | `0.107644` |
| `gene_d_shf_lap_ratio` | 30-gene U-CLL vs M-CLL delta Sheaf/Lap ratio | `-0.007970` | `0.000099` | `0.003966` | `-1.24%` | `40.73%` | `8/201` | `0.039801` | `0.061913` |
| `samp_bnd_minus_intra_orc` | Sample U-M boundary minus intra ORC | `-0.031745` | `-0.000065` | `0.006959` | `0.20%` | `17.09%` | `1/201` | `0.004975` | `0.011609` |
| `samp_bnd_minus_intra_bf` | Sample U-M boundary minus intra BF | `-0.055320` | `-0.000683` | `0.014240` | `1.23%` | `20.20%` | `1/201` | `0.004975` | `0.011609` |
| `samp_u_minus_m_shf` | Sample U-CLL minus M-CLL O(8) Sheaf Dirichlet energy | `0.030248` | `-0.001192` | `0.014037` | `-3.94%` | `37.26%` | `8/201` | `0.039801` | `0.061913` |
| `samp_u_minus_m_lap` | Sample U-CLL minus M-CLL Scalar Dirichlet energy | `0.038085` | `-0.001521` | `0.017978` | `-3.99%` | `37.92%` | `7/201` | `0.034826` | `0.061913` |
| `rf_bnd_recall` | Ricci flow top-20% surgery U-M boundary recall | `0.255917` | `0.200989` | `0.006678` | `78.54%` | `78.54%` | `1/201` | `0.004975` | `0.011609` |
| `rf_minus_ed_recall` | Ricci flow minus ExprDissim boundary recall | `-0.005917` | `0.001607` | `0.008620` | `-27.17%` | `118.19%` | `97/201` | `0.482587` | `0.482587` |
| `rf_bnd_auroc` | Ricci flow edge length w_T boundary AUROC | `0.557320` | `0.500554` | `0.009394` | `89.81%` | `89.81%` | `1/201` | `0.004975` | `0.011609` |
| `rf_minus_ed_auroc` | Ricci flow minus ExprDissim boundary AUROC | `0.009104` | `0.000434` | `0.012888` | `4.77%` | `114.25%` | `95/201` | `0.472637` | `0.482587` |
| `rf_fiedler_ari_ighv` | Ricci flow post-surgery Fiedler ARI vs IGHV | `0.052879` | `0.000239` | `0.002243` | `0.45%` | `2.79%` | `1/201` | `0.004975` | `0.011609` |
| `rf_epitype_ari3` | Ricci flow post-surgery 3-cluster ARI vs CLL_EPITYPE | `0.063734` | `-0.000116` | `0.005019` | `-0.18%` | `6.20%` | `1/201` | `0.004975` | `0.011609` |
| `sheaf_minus_scalar_contrast` | O(8) Sheaf minus Scalar K=3 U-M contrast ratio | `-0.001785` | `0.000028` | `0.000957` | `-1.58%` | `42.54%` | `17/201` | `0.084577` | `0.107644` |

## Opposite findings

1. **30-Gene Co-Expression Complex (`0/3` pass BH-FDR `q_14 <= 0.05`):** Gene-level `ORC` (`-0.010309`, `p = 0.432836`, `q_14 = 0.482587`, `|abs|` null share `99.84%`), `BF` (`-0.068037`, `q_14 = 0.107644`), and Sheaf/Laplacian ratio (`-0.007970`, `p = 0.039801`, `q_14 = 0.061913`) fail multiplicity-adjusted significance; bulk 30-gene co-expression curvature is not statistically distinguishable between `U-CLL` and `M-CLL`.
2. **Ricci-Flow Surgery Does NOT Outperform Baseline `ExprDissim` on Boundary Edge Recall or Boundary AUROC, and Trails Raw Unweighted Spectral Clustering on `CLL_EPITYPE`:** On top-`20%` edge cut recall, `ExprDissim_Cut` (`0.261834`) exceeds `RicciFlow` (`0.255917`, `rf_minus_ed_recall = -0.005917`, `p = 0.482587`, `q_14 = 0.482587`, `|abs|` null share `118.19%`), while raw `rf_bnd_recall` (`78.54%` `null/obs`) and `rf_bnd_auroc` (`89.81%` `null/obs`) owe `>75%` of their raw magnitude to the `20%` cut / `0.50` chance floor; `rf_minus_ed_auroc = 0.009104` is non-significant (`p = 0.472637`, `q_14 = 0.482587`); and `Raw_Unweighted` Fiedler 3-cluster ARI (`0.065213`) already slightly exceeds `RicciFlow` epitype ARI (`0.063734`).
3. **`O(8)` Procrustes Sheaf Diffusion Fails to Improve Heterophilic Contrast Over Scalar Laplacian:** On the predominantly homophilic (`78.86%` same-`IGHV` edges) sample kNN complex, `O(8)` Sheaf contrast ratio (`1.206973`) is marginally below Scalar Laplacian (`1.208758`, `delta = -0.001785`, `p = 0.084577`, `q_14 = 0.107644`), consistent with `0/5` prior homophilic feature-graph sheaf gains.

## Exploratory

- Strictly exploratory computational oncology graph-topology research (`not human-checked`; single cohort `cll_broad_2022`, `n = 696` `IGHV`-annotated patients; pure NumPy + stdlib, `PYTHONHASHSEED=0`, fixed seed `20261209`, `0` library warnings). Embedded `114`-line verifier (`SHA-256 f450f359483e4f810ad661c90533b23c8854f431d14747c2abd5d2795f6b18df`) passed live (`VERIFIER: PASS (live_cbioportal_cll_broad_2022; f5=0.00e+00; prim=231; ctrl=14x200; bh_pass=6/14; diff=7.36e-09)`) and `--offline` (`VERIFIER: PASS (offline_verified; f5=0.00e+00; prim=231; ctrl=14x200; bh_pass=6/14; diff=7.36e-09)`).

## Corrections after review

Round `REV-2026-12-09-10`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal: `cll_broad_2022` `allSampleCount = 1154`; the TPM list holds `715` samples from `711` patients; among them `340` IGHV-unmutated, `356` IGHV-mutated, `15` missing. All as written.
- **Recomputed, correct.** Benjamini-Hochberg over the 14 `p_emp` of the table gives the printed `q_14` to within `1e-6`. `6/14` pass, and all six sit at the floor `1/201`.
- **Honest reading.** The six passes are tests of patient-label permutations on an expression neighbourhood graph. They show that U-CLL and M-CLL patients sit in different expression neighbourhoods, which is long known: IGHV status is one of the strongest expression axes in CLL. The test of what Ricci flow adds is `rf_minus_ed_recall` (`p = 0.48`) and `rf_minus_ed_auroc` (`p = 0.47`), and both are null. The package says so in its opposite findings. Nothing here supports a geometric method over a plain dissimilarity cut. No random-gene-set null was run (LL-16), so the 30-gene results are not tested against other 30-gene panels.
- **Not re-run:** the curvature, flow and sheaf computations, and the 200 permutations.
