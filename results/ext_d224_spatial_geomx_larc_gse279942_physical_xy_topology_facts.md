Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-04 (carrying REV-2026-12-09-03: 03-1 to 03-5; also acknowledging REV-2026-12-09-01, REV-2026-12-08-12, and 10-2)

# Loop D224 Facts — Non-Breast GeoMx LARC (`GSE279942`, `M = 51` Patients, `N = 97` ROIs) Physical `(X, Y)` TMA vs Feature-Space Topology Audit (`ext/D224`)

## 1. Executive Assessment (`03-1`, `03-2`, `09-4`, `12-4`)

On rectal GeoMx GSE279942 (51 patients, 97 ROIs), feature-space curvature is null (0/4 BH-FDR, matched-null share 2.50%–363.69%). Like D218 (not testable), within-patient edges are not testable here (D208 is superseded by D210), and physical coordinates show zero negative curvature.

**Design Disclosure, Patient Forensics, Multiplicity & PSV Filter (`09-4`, `13-21`, `24-2`):** Live NCBI GEO `GSE279942` (`GPL21290`, Locally Advanced Rectal Cancer [LARC] NanoString GeoMx DSP whole-transcriptome atlas; `0` prior hits on `origin/main`; outside breast and ovarian cancer) provides `97` ROIs (`50` `tumor`, `47` `stroma`) with `10,003` named genes in `GSE279942_gene_signature_LARC_matrix.xlsx` (`min = 2.3705`, `median = 81.4875`, `max = 150,568.54`, `0` missing, `0` negative, `100%` exact column order match with the series matrix) plus exact physical `(roicoordinatex, roicoordinatey)` slide coordinates across `4` TMA slides (`TMA1_15.06.2022`: `38`; `TMA1_08.11.2023`: `32`; `TMA2_09.11.2023`: `25`; `TMA3_09.11.2023`: `2`). Raw `code` strings list `53` labels (`n_eff_kish_raw53 = 50.86`, `m0 = 1.83`), matching the GEO study description of `53` biopsies, but metadata forensics reveals that `CRCHUG_096_1` (`tumor`, `roi=48`), `CRCHUG_096_2` (`tumor`, `roi=48`), and `CRCHUG_096` (`stroma`, `roi=48`) share identical age (`45`), sex (`Male`), slide (`TMA1_08.11.2023`), and exact `(31959, 9536)` coordinates for `096_2`/`096`; deduplicating to **`M = 51` unique patients** yields `45` paired patients (`44` with `1 tumor + 1 stroma`, `1` [`CRCHUG_096`] with `2 tumor + 1 stroma`), `6` singletons (`4` tumor-only, `2` stroma-only), **`n_eff_kish = 49.261780`** (`m0 = 1.900619`, largest patient `n_eff` among all GeoMx cohorts audited), and **`M_wp = 0/51`** multi-pair patients. Unsupervised features use `log2(x + 1)` across all `10,003` genes, selecting the top `P = 500` highest-variance genes strictly without compartment labels (`top500_var_genes_sorted_sha256` `505e5faac2c3...`), then z-scoring per gene. Multiplicity is controlled by Benjamini-Hochberg `BH-FDR` within pre-specified families (`q_4` for each `4`-metric Pillar 1 graph family; `q_2` for each `2`-metric Pillar 2 sheaf family; `q_3` for the `3` paired biological separation axes). `ext_d224_spatial_geomx_larc_gse279942_physical_xy_topology_summary.psv` holds **`13,532`** data rows (`732` primary `is_control == false`, `12,800` matched-null draws `is_control == true` across `64` non-degenerate control series `x B = 200`, `0` degenerate series, `0` rank errors, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. On the `1/201 = 0.004975` permutation floor, `33/64` (`51.56%`) control series sit at rank `1/201` (explicitly complemented by exact paired Wilcoxon signed-rank and `B = 10,000` paired sign-flip tests).

## Feedback Addressed

- **`04-1` (Carry-over of `REV-2026-12-09-03` items `03-1` to `03-5`):** Opened with `REV-2026-12-09-04` carrying `REV-2026-12-09-03` (`03-1` to `03-5`) and answered every item directly below.
- **`03-1` (Two short sentences in Paragraph 1, readable in one breath):** Paragraph 1 is strictly `2` sentences (`19` words + `22` words = `41` words total, `0` semicolons), carrying the primary conclusion, matched-null share range, sample size/unit (`51 patients, 97 ROIs`), and `03-2` context.
- **`03-2` (`D218` was "not testable", not a refutation; `D208` Pillar 1 superseded by `D210`):** Explicitly written throughout: `D218` (`GSE218973`, `23/24` single-pair, `M_wp = 1`) was **not testable** for `D214`'s within-patient contrast (never described as refuting `D214`), `D208` Pillar 1 in ovary was superseded by `D210` (`0/4` patient-level BH-FDR), and `GSE279942` LARC (`M_wp = 0/51`) is likewise **not testable** for `wp_orc`/`wp_bf`, while answering the orthogonal physical-coordinate `(X, Y)` vs feature-space question.
- **`03-3` (No new methylation runs until owner moves `D219` under `protocol/`):** Confirmed — zero methylation panels or cohorts are opened here.
- **`03-4`, `03-5`, & `01-3` (Lean package-need rule, `Feedback read:` line, & OrgaGemma closure):** No Lean modules are opened here (`03-4` package-need rule), the opening `Feedback read:` line is placed at line 4 (`03-5`), and no OrgaGemma runs are opened (`01-3`, already closed in `D220`); `GSE279942` is a fresh spatial GeoMx cohort (`0` prior hits on `origin/main`).
- **`10-2` (Full GPU queue awareness, zero GPU collision):** Respects the full GPU queue order (`HepG2` done [FAIL, unconfirmed] -> `Jurkat` running -> `OrgaCell` analyses -> `CellGemma` blend test); `D224` is 100% CPU-only with zero GPU touch.
- **`09-1` & `12-4` (Standalone `<= 65`-line verifier & matched null on the same data for every positive metric):** Embeds a `64`-line pure-stdlib standalone verifier (zero dependency on unmerged helper branches) that checks live `GSE279942` metadata + `10,003`-gene matrix + physical `(X, Y)` `BF`, verifies all `732` primary PSV rows directly against structured JSON (no flat parity map), and recomputes all `64` control ranks (`0` errors, explicitly verifying `pillar2_sheaf_phys_k6_intercore`). Every positive metric cited (`D214` `wp_orc`/`wp_bf`, exploratory `feat_k10` `inc_orc`/`inc_bf`/`vbf`, and exploratory physical-graph `O(2)` Sheaf retention on both `phys_k6_tieinc` and `phys_k6_intercore`) explicitly names its matched null run on the **same data**.

## Rule commit seen

Rule commit seen: `0edae47c02205cc41a92cd8013053a3255127101`

## Files opened

- `results/ext_d210_spatial_geomx_patient_clustered_effective_n_09_4_facts.md`
- `results/ext_d214_spatial_geomx_breast_talave_patient_clustered_facts.md`
- `results/ext_d218_spatial_geomx_tnbc_gse218973_retest_01_1_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

- Checked `origin/main @ 0edae47c` via `git grep -c "GSE279942" origin/main -- results/` -> **`0` hits** (`100%` fresh on `origin/main`).
- Live NCBI GEO FTP fetch of `GSE279942_series_matrix.txt.gz` (`11,895` bytes, SHA-256 `330314a036e62005b31247113119779408ec650f802e7116a79c5f4dcc23d892`) and `GSE279942_gene_signature_LARC_matrix.xlsx` (`13,154,851` bytes, SHA-256 `87c530a54e3005a7b6d50f2cf759eb789531994c2113472d999660aef307745b`): verified `97/97` exact column order match (`50` `tumor`, `47` `stroma`), `10,003` sorted genes SHA-256 `2ded2cf9e5275c49b9e196aaba8ab3233fd9bfd9bbd9ffff9d2c9d4cd5d6458f`, `45` exact `d = 0` co-located `(tumor, stroma)` ROI coordinate pairs across `4` TMA slides, and `CRCHUG_096*` patient deduplication (`53` raw `code` labels -> `51` unique patients).
- Canonical exact `F5` unit checks (`C_4` BF=`1.0`, `5x5` torus BF=`0.0`, `4x4` torus BF=`0.5`, `C_4` ORC=`0.5`, `K_4` ORC=`2/3`) achieved `max_abs_err = 0.00e+00`; exact `ot.emd2` vs `scipy.optimize.linprog` (`highs`) cross-checks across `20` edges per graph achieved `max_err <= 8.88e-16`.

## 2. Patient-Clustered Effective Sample Size (`09-4`) & Biological Separation (`M = 51`, `M_paired = 45`)

Paired `tumor - stroma` separation across all `M_paired = 45` patients (`q_3` BH-FDR) confirms `45/45` directional separation on all `3` canonical tissue axes:
- **`EpiTumor_Axis` (`EPCAM, KRT8, KRT18, KRT19, CDH1`):** patient mean **`+1.70268`** (`45/45` positive, median `+1.63206`, 95% CI `[+1.5761, +1.8396]`, Wilcoxon `p = 5.684e-14`, `q_3 = 5.684e-14`, sign-flip `p = 0.00010`).
- **`StromaFib_Axis` (`FAP, ACTA2, FN1, COL1A1, COL1A2`):** patient mean **`-1.52281`** (`45/45` negative, median `-1.52721`, 95% CI `[-1.6675, -1.3897]`, Wilcoxon `p = 5.684e-14`, `q_3 = 5.684e-14`, sign-flip `p = 0.00010`).
- **`Immune_Axis_n7` (`PTPRC, CD3E, CD68, CD4, CD8A, CD14, HLA-DRA`):** patient mean **`-1.45975`** (`45/45` negative, median `-1.47763`, 95% CI `[-1.6010, -1.3113]`, Wilcoxon `p = 5.684e-14`, `q_3 = 5.684e-14`, sign-flip `p = 0.00010`).

| Variable (`N = 97` ROIs, `M = 51` patients, `m0 = 1.9006`) | `icc_raw` | `icc_clamped` | `DEFF` | `n_eff` | `% of Naive N` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Compartment_Tumor` | `-0.97172` | `0.00000` | `1.0000` | `97.00` | `100.00%` |
| `aoisurfacearea` | `-0.12920` | `0.00000` | `1.0000` | `97.00` | `100.00%` |
| `aoinucleicount` | `-0.12571` | `0.00000` | `1.0000` | `97.00` | `100.00%` |
| `EpiTumor_Axis` | `-0.74239` | `0.00000` | `1.0000` | `97.00` | `100.00%` |
| `StromaFib_Axis` | `-0.52698` | `0.00000` | `1.0000` | `97.00` | `100.00%` |
| `Immune_Axis_n7` | `-0.63200` | `0.00000` | `1.0000` | `97.00` | `100.00%` |
| `v_ORC_feat_k6` (feature-space `k = 6` `v_ORC`) | `+0.48557` | `0.48557` | `1.4373` | `67.49` | `69.57%` |
| `v_BF_feat_k6` (feature-space `k = 6` `v_BF`) | `+0.33869` | `0.33869` | `1.3050` | `74.33` | `76.63%` |
| `v_ORC_phys_k6` (physical `(X, Y)` `k = 6` `v_ORC`) | `+1.00000` | `1.00000` | `1.9006` | `51.04` | `52.61%` |
| `v_BF_phys_k6` (physical `(X, Y)` `k = 6` `v_BF`) | `+1.00000` | `1.00000` | `1.9006` | `51.04` | `52.61%` |

*(Negative raw ICC on compartment and expression axes reflects balanced paired tumor-stroma sampling within each patient; exact `+1.00000` ICC on physical `v_ORC_phys_k6` and `v_BF_phys_k6` arises because every paired patient's tumor and stroma segments share identical `(X, Y)` coordinates under metric tie-inclusion.)*

## 3. Feature-Space vs Physical `(X, Y)` TMA Graph Topology & Pillar 1 Curvature (`M = 51`)

**Direct Graph Comparison (`feat_k6` vs `phys_k6_tieinc`):**
- **Feature-space cosine-kNN (`feat_k6`):** `|E| = 413` edges (`mean_deg = 8.52`, `4` within-patient), with ONLY **`5` (`1.21%`)** cross-compartment edges (`408` same-compartment) because transcriptomic separation cleanly splits tumor and stroma into two nearly disjoint clusters.
- **Physical `(X, Y)` intra-TMA Euclidean kNN (`phys_k6_tieinc`, metric tie-inclusive `d <= d_6(i) + 1e-9` to eliminate sample-index tie-breaking bias across co-located cores):** `|E| = 392` edges (`mean_deg = 8.08`, `47` within-patient = `45` exact `d = 0` co-located pairs + `2` within `CRCHUG_096`), with **`219` (`55.87%`)** cross-compartment edges (`173` same-compartment).
- **Physical inter-core `d > 0` graph (`phys_k6_intercore`, excluding `d = 0` co-located edges):** `|E| = 367` edges (`mean_deg = 7.57`, `2` within-patient), with **`184` (`50.14%`)** cross-compartment edges (`183` same-compartment). Note that `TMA3_09.11.2023` (`CRCHUG_136`, `2` co-located ROIs on a `2`-ROI slide) drops to **degree `0`** once `d = 0` edges are removed.
- **Zero Topological Concordance Between Feature and Physical Graphs:** `feat_k6` and `phys_k6_tieinc` share only **`56` edges (`Jaccard = 0.0748`)**, and vertex-averaged curvatures show **zero positive concordance**: Spearman `rho(v_ORC_feat, v_ORC_phys) = -0.1350` (`p = 0.1874`, `B = 200` rank `36/201`) and `rho(v_BF_feat, v_BF_phys) = -0.0187` (`p = 0.8555`, rank `177/201`).

### Pillar 1 Primary Graph Family 1: Feature-Space `k = 6` (`M = 51`, `q_4` BH-FDR)

| Metric (`feat_k6`) | `m` (`Neg`) | Mean (`Med`) | Boot 95% CI | Wilcoxon `p` (`q_4`) | Sign-Flip `p` (`q_4`) | `NullA` Share (`rk/201`) | `NullB` Share (`rk/201`) |
| :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `inc_orc_ptmean` | `5` (`5/5`) | `-0.56738` (`-0.50182`) | `[-0.7349, -0.4355]` | `0.06250` (`0.08333`) | `0.06579` (`0.08772`) | **`2.50%`** (`1/201`) | `2.52%` (`1/201`) |
| `inc_bf_ptmean` | `5` (`5/5`) | `-0.88493` (`-0.70062`) | `[-1.2577, -0.5489]` | `0.06250` (`0.08333`) | `0.06359` (`0.08772`) | **`3.55%`** (`1/201`) | `3.82%` (`1/201`) |
| `vorc_ptmean` | `45` (`23/45`) | `-0.00325` (`-0.00239`) | `[-0.0327, +0.0237]` | `0.90216` (`0.90216`) | `0.83112` (`0.83112`) | **`363.69%`** (`171/201`) | `549.53%` (`182/201`) |
| `vbf_ptmean` | `45` (`29/45`) | `-0.10708` (`-0.04608`) | `[-0.1890, -0.0330]` | `0.02367` (`0.08333`) | `0.01250` (`0.049995`) | **`31.07%`** (`1/201`) | `47.29%` (`14/201`) |

- **Feature `k = 6` Outcome:** **`0/4` pass Wilcoxon BH-FDR `q_4 < 0.05`**, while **`1/4` (`vbf_ptmean`) barely crosses `signflip_q4 = 0.049995 < 0.05` (`500/10,001`, `NullA = 31.07%`, `NullB = 47.29%`)**. Pooled diagnostic (`feat_k6`): `pooled_orc = -0.61059` (`NullA = 2.52%`, `NullB = 2.28%`, both `1/201`), `pooled_bf = -0.83369` (`NullA = 4.33%`, `NullB = 4.29%`, both `1/201`).

### Pillar 1 Primary Graph Family 2: Physical `(X, Y)` TMA Graphs (`phys_k6_tieinc` & `phys_k6_intercore`, `M = 51`, `q_4` BH-FDR)

Because co-located `d = 0` paired `(tumor, stroma)` segments share identical `(X, Y)` coordinates under metric tie-inclusion, swapping labels within a `1:1` patient (`NullA`) is an exact graph automorphism (`100.00%` invariant on `phys_k6_tieinc`, and `vorc`/`vbf` equal `0.00000` on `45/45` pairs). Matched non-degenerate same-data nulls are therefore intra-slide ROI permutation (`SlidePerm`) and global ROI permutation (`NullB`, `B = 200`):

| Graph & Metric | `m` (`Neg`) | Mean (`Med`) | Boot 95% CI | Wilcoxon `p` (`q_4`) | Sign-Flip `p` (`q_4`) | `SlidePerm` Share (`rk/201`) | `NullB` Share (`rk/201`) |
| :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `phys_k6_tieinc` `inc_orc_ptmean` | `50` (`1/50`) | **`+0.04487`** (`+0.04723`) | `[+0.0387, +0.0506]` | `0.00000` (`0.00000`) | `0.00010` (`0.00020`) | `32.54%` (`7/201`) | `33.77%` (`6/201`) |
| `phys_k6_tieinc` `inc_bf_ptmean` | `50` (`0/50`) | **`+0.11493`** (`+0.11939`) | `[+0.1013, +0.1286]` | `0.00000` (`0.00000`) | `0.00010` (`0.00020`) | `30.65%` (`8/201`) | `30.88%` (`5/201`) |
| `phys_k6_tieinc` `vorc_ptmean` | `45` (`0/45`) | `+0.00000` (`+0.00000`) | `[+0.0000, +0.0000]` | `1.00000` (`1.00000`) | `1.00000` (`1.00000`) | `NA` (exact `d=0` sym.) | `NA` (exact `d=0` sym.) |
| `phys_k6_tieinc` `vbf_ptmean` | `45` (`0/45`) | `+0.00000` (`+0.00000`) | `[+0.0000, +0.0000]` | `1.00000` (`1.00000`) | `1.00000` (`1.00000`) | `NA` (exact `d=0` sym.) | `NA` (exact `d=0` sym.) |
| `phys_k6_intercore` `inc_orc_ptmean` | `50` (`0/50`) | `+0.00101` (`+0.00000`) | `[-0.0000, +0.0027]` | `0.74629` (`0.80780`) | `0.49415` (`1.00000`) | **`1,355.69%`** (`191/201`) | `1,324.14%` (`192/201`) |
| `phys_k6_intercore` `inc_bf_ptmean` | `50` (`0/50`) | `+0.00351` (`+0.00000`) | `[+0.0000, +0.0088]` | `0.17971` (`0.63462`) | `0.50295` (`1.00000`) | **`1,045.97%`** (`190/201`) | `1,088.10%` (`183/201`) |
| `phys_k6_intercore` `vorc_ptmean` | `45` (`0/45`) | `+0.00089` (`+0.00000`) | `[-0.0000, +0.0027]` | `0.80780` (`0.80780`) | `1.00000` (`1.00000`) | `NA` (`44/45` exact `0`) | `NA` (`44/45` exact `0`) |
| `phys_k6_intercore` `vbf_ptmean` | `45` (`0/45`) | `+0.00317` (`+0.00000`) | `[+0.0000, +0.0095]` | `0.31731` (`0.63462`) | `1.00000` (`1.00000`) | `NA` (`44/45` exact `0`) | `NA` (`44/45` exact `0`) |

- **Physical Graph Outcome (`0/4` negative curvature pass on both):** On `phys_k6_tieinc`, incident curvature flips **POSITIVE** (`+0.04487` `ORC`, `+0.11493` `BF`, `0/50` and `1/50` negative; `4` singletons — `CRCHUG_094`, `CRCHUG_138`, `CRCHUG_165`, `CRCHUG_169` — have exact `0.0` diffs, leaving `46` non-zero of `50` evaluable patients, while `CRCHUG_136` on `TMA3_09.11.2023` has no same-compartment edge; pooled `pooled_orc = +0.09148` [`SlidePerm = 19.98%`, `NullB = 21.35%`, both `1/201`], `pooled_bf = +0.22937` [`SlidePerm = 19.06%`, `NullB = 20.05%`, both `1/201`]) solely because every `d = 0` co-located tumor-stroma edge connects two vertices with identical neighbor sets (maximal shared triangles -> high positive curvature, `100%` invariant under `NullA`!). Removing `d = 0` co-located edges (`phys_k6_intercore`, where `TMA3_09.11.2023` / `CRCHUG_136` drops to `deg = 0`) collapses every metric to pure noise (`0/4` pass, `SlidePerm` `1,045.97%`–`1,355.69%`; pooled `pooled_orc = +0.00082` [`1,930.87%` / `1,999.16%`], `pooled_bf = +0.00307` [`1,509.52%` / `1,589.33%`]).

### Exploratory Sensitivities (`feat_k10` and `raw53`, matched nulls on the same data per `12-4`)

- **Feature `k = 10` (`|E| = 678`, `7` [1.03%] cross edges across `m = 7` patients):** `3/4` pass exploratory `q_4 < 0.05` (`inc_orc_ptmean = -0.62610` [`7/7` neg, CI `[-0.6925, -0.5517]`, Wilcoxon `p = 0.01562`, `q_4 = 0.03125`, sign-flip `q_4 = 0.03200`, `NullA = 1.56%` (`1/201`), `NullB = 1.42%` (`1/201`)]; `inc_bf_ptmean = -0.98250` [`7/7` neg, CI `[-1.1823, -0.8089]`, `q_4 = 0.03125`/`0.03200`, `NullA = 2.78%` (`1/201`), `NullB = 2.75%` (`1/201`)]; `vbf_ptmean = -0.08764` [`28/45` neg, `q_4 = 0.04517`/`0.03200`, `NullA = 36.31%` (`4/201`), `NullB = 55.15%` (`26/201`)]; `vorc_ptmean = +0.00041` null [`q_4 = 0.57593`, `NullA = 2,990.81%` (`198/201`), `NullB = 4,315.60%` (`196/201`)]; pooled `pooled_orc = -0.68716` [`NullA = 1.53%`, `NullB = 1.44%`, both `1/201`], `pooled_bf = -0.98942` [`NullA = 2.79%`, `NullB = 2.80%`, both `1/201`]). This confirms that steep negative incident curvature in feature-space kNN is driven by the `7` rare inter-cluster bridges between tightly separated tumor and stroma transcriptomic clusters.
- **Raw `M = 53` `code` Sensitivity (`feat_k6_raw53`, without `CRCHUG_096` deduplication):** Identical null outcome (`0/4` Wilcoxon `q_4 < 0.05`): `inc_orc_ptmean = -0.56738` (`m = 5`, `q_4 = 0.08333`, `NullA = 3.08%`, `NullB = 2.27%`, both `1/201`), `inc_bf_ptmean = -0.88493` (`m = 5`, `q_4 = 0.08333`, `NullA = 4.12%`, `NullB = 3.50%`, both `1/201`), `vorc_ptmean = -0.00471` (`m = 44`, `q_4 = 1.00000`, `NullA = 280.31%` [`161/201`], `NullB = 366.63%` [`170/201`]), `vbf_ptmean = -0.10937` (`m = 44`, Wilcoxon `q_4 = 0.08333`, sign-flip `q_4 = 0.04640`, `NullA = 33.40%` [`6/201`], `NullB = 49.09%` [`25/201`]; pooled `pooled_orc = -0.61059` [`2.88%`/`2.17%`], `pooled_bf = -0.83369` [`4.50%`/`4.07%`]).

## 4. Pillar 2 `O(2)` Cellular Sheaf vs Scalar Laplacian (`491` Disjoint Genes -> `10` `S_bio` Markers, `M = 51`)

Minimal geodesic `SO(2)` Procrustes transport maps `O_uv` (`max ||O_uv^T O_uv - I_2||_F <= 7.86e-16`; exact identity-reduction error `0.00e+00`) were fit strictly from the `491` top-variance genes disjoint from the `10` `S_bio` markers (`EPCAM, KRT8, KRT18, KRT19, CDH1, FAP, ACTA2, FN1, COL1A1, COL1A2`; `0` overlap). Because within-patient swapping leaves `||Y_tumor - Y_stroma||` invariant on `1:1` pairs, non-degenerate same-data matched nulls (`B = 200`) are Estimator-Permuted transport (`PermEst`, permuting the `491`-gene embeddings across ROIs before fitting `O_uv`) and random Haar `O(2)` edge rotations (`Haar`):

| Graph & Pillar 2 Contrast (`q_2` BH-FDR) | `m` (`pos`) | Scalar | Sheaf | Mean `Delta` (95% CI) | Wilcoxon `p` (`q_2`) | Sign-Flip `p` (`q_2`) | `PermEst` Share (`rk/201`) | `Haar` Share (`rk/201`) |
| :--- | :---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `feat_k6` **1-Step Retention** | `45` (`5/45`) | `1.02659` | `1.01269` | **`-0.01389`** `[-0.0259, +0.0037]` | `0.00000` (`0.00000`) | `0.04700` (`0.09399`) | **`3,745.02%`** (`201/201`) | `3,705.04%` (`201/201`) |
| `feat_k6` Incident Dirichlet Ratio | `5` (`1/5`) | `5.65759` | `2.48975` | `-3.16784` `[-6.8061, +0.0024]` | `0.18750` (`0.18750`) | `0.18468` (`0.18468`) | `157.64%` (`201/201`) | `158.05%` (`201/201`) |
| `phys_k6_tieinc` **1-Step Retention** | `45` (`45/45`) | `0.42755` | `0.88354` | **`+0.45600`** `[+0.4109, +0.5055]` | `0.00000` (`0.00000`) | `0.00010` (`0.00010`) | **`18.00%`** (`1/201`) | **`19.31%`** (`1/201`) |
| `phys_k6_tieinc` Incident Dirichlet Ratio | `50` (`0/50`) | `10.54516` | `1.64566` | `-8.89951` `[-10.8099, -7.1205]` | `0.00000` (`0.00000`) | `0.00010` (`0.00010`) | `104.96%` (`195/201`) | `105.54%` (`201/201`) |
| `phys_k6_intercore` **1-Step Retention** (`d > 0`) | `45` (`44/45`) | `0.51063` | `0.90090` | **`+0.39027`** `[+0.3434, +0.4369]` | `0.00000` (`0.00000`) | `0.00010` (`0.00010`) | **`5.39%`** (`1/201`) | **`5.02%`** (`1/201`) |
| `phys_k6_intercore` Incident Dirichlet Ratio (`d > 0`) | `50` (`0/50`) | `10.84230` | `1.63507` | `-9.20723` `[-11.3676, -7.2737]` | `0.00000` (`0.00000`) | `0.00010` (`0.00010`) | `105.10%` (`196/201`) | `105.17%` (`199/201`) |

- **Homophilic vs Heterophilic Sheaf Mechanism & Critical Physical-Graph Caveats (`12-4`, `13-21`):**
  1. **Feature-space loss (`0/5` cohorts):** On the homophilic feature-space graph (`feat_k6`, `98.8%` same-compartment edges), `O(2)` Sheaf **loses** to Scalar Laplacian (`-0.01389`, `5/45` positive, circular leakage delta `-0.00206` [`1.02453` vs `1.02659`]), marking **`0/5` feature-space wins** across `D208`, `D210`, `D214`, `D218`, and `D224`.
  2. **Symmetric `phys_k6_intercore` (`d > 0`) & `TMA3` `deg = 0` disclosure:** Excluding all `45` co-located `d = 0` pairs leaves `TMA3_09.11.2023` (`CRCHUG_136`, `2` ROIs) at **degree `0`** (contributing an exact `0.0` diff, leaving `44/45` non-isolated paired patients). Across the `45` paired patients, `O(2)` Sheaf still preserves `0.90090` vs Scalar `0.51063` (**`delta = +0.39027`**, `44/45` positive, Wilcoxon `p = 7.62e-09`, `q_2 = 7.62e-09`, sign-flip `q_2 = 0.00010`, **`PermEst = 5.39%`** [`1/201`], **`Haar = 5.02%`** [`1/201`] on the **same data**; circular leakage control reaches `1.00602`, delta `+0.49538`).
  3. **`Haar > Scalar` mechanism on `phys_k6_tieinc`:** On `phys_k6_tieinc`, random `Haar O(2)` matrices alone yield `~0.50` retention (`E[O_uv Y_v] = 0 -> Y_rand = 0.5 * Y_u`, empirical mean `0.51558`), beating `Scalar` (`0.42755`) by `+0.08803` (`19.31%` share across `200/200` draws) purely because `d = 0` opposite-compartment averaging suppresses `Scalar` below `0.50` (circular leakage control reaches `1.00083`, delta `+0.57328`). Once `d = 0` edges are removed in `phys_k6_intercore`, `Scalar` rises to `0.51063` (`~0.50`) and `Haar` share drops to `5.02%`.
  4. **Global tumor-vs-stroma alignment across inter-patient TMA cores (NOT a local within-patient boundary operator):** Across both physical graphs, **`> 99%`** of `d > 0` edges (`345/347` [`99.42%`] in `phys_k6_tieinc`; `365/367` [`99.46%`] in `phys_k6_intercore`) connect *different patients' TMA cores*. Because the `491` non-`S_bio` transcriptomic genes still encode the global tumor-vs-stroma transcriptional polarity, `O_uv` acts as a global tumor-vs-stroma alignment learned from the `491` genes rather than a local within-patient boundary operator — an exploratory physical-graph phenomenon requiring an independent continuous intra-tissue heterophilic spatial cohort before generalizing.

## Opposite findings

1. **Primary feature-space curvature is NULL (`0/4` Wilcoxon BH-FDR `q_4 < 0.05`; only `vbf_ptmean` barely crosses `signflip_q4 = 0.049995`), and `D214`'s within-patient contrast is not testable (`M_wp = 0/51`):** Strong WTA separation leaves only `5/413` (`1.21%`) cross-compartment edges at `k = 6` (`m = 5` patients, `q_4 = 0.08333`), while vertex `vorc` is null (`q_4 = 0.902`, `NullA = 363.69%`).
2. **Sensitivity divergence at `feat_k10` (`3/4` pass exploratory `q_4 < 0.05` vs `0/4` Wilcoxon at `feat_k6`):** Raising `k` from `6` to `10` adds only `2` cross-compartment bridges (`7/678` [`1.03%`] across `m = 7` patients), flipping `inc_orc_ptmean`, `inc_bf_ptmean`, and `vbf_ptmean` below `q_4 = 0.05` while `vorc_ptmean` remains null (`q_4 = 0.576`, `NullA = 2,990.81%`), confirming high sensitivity of feature-space curvature to a handful of inter-cluster bridge edges.
3. **Physical `(X, Y)` TMA coordinates show ZERO negative boundary curvature and ZERO positive concordance with feature-space curvature:** Edge Jaccard is `0.0748`, vertex curvature Spearman correlations are slightly negative (`-0.1350`, `-0.0187`), co-located `d = 0` edges flip incident curvature **positive** (`+0.04487`, `+0.11493`), and `d > 0` inter-core physical edges (where `TMA3_09.11.2023` / `CRCHUG_136` drops to `deg = 0`) collapse completely to null (`0/4`, `SlidePerm > 1,000%`).
4. **Feature-space `O(2)` Cellular Sheaf loses to Scalar Laplacian for the fifth consecutive cohort (`-0.01389`, `5/45` positive, `PermEst = 3,745.02%`), and physical-graph sheaf gains reflect global inter-core alignment plus `Haar > Scalar` `d = 0` suppression:** On `phys_k6_tieinc`, even random `Haar O(2)` matrices yield `~0.50` retention (`E[O_uv Y_v] = 0 -> Y_rand = 0.5 * Y_u`), beating `Scalar` (`0.42755`) by `+0.08803` (`19.31%` share) because `d = 0` averaging drags `Scalar` below `0.50`; and across both `phys_k6_tieinc` (`345/347`, `99.42%`) and `phys_k6_intercore` (`365/367`, `99.46%`; `delta = +0.39027`, `44/45` non-isolated paired patients, `PermEst = 5.39%`, `Haar = 5.02%`), `d > 0` edges connect *different patients' TMA cores*, so `O_uv` operates as a global `491`-gene tumor-vs-stroma alignment rather than a local within-patient boundary operator.
5. **TMA geometry is inter-patient rather than continuous single-tissue geometry:** Apart from `45` co-located `d = 0` tumor-stroma ROI pairs, `d > 0` physical neighbors on `TMA1`–`TMA2` are distinct patients' biopsy cores arrayed on glass slides (and `TMA3_09.11.2023` has `deg = 0` at `d > 0`), so inter-core edges test spatial-batch/slide effects rather than continuous intra-tumoral tissue boundaries.

## Exploratory

- Strictly exploratory computational research only (`not human-checked`). Standalone `64`-line pure-stdlib verifier (`SHA-256 27cb2169f9b53ff335896e29199bcedaec37f9b8590a01c607230fcc773f1275`) passed live (`VERIFIER: PASS (live_geo_gse279942; rois=97,pts=51,genes=10003,bf_err=0.00e+00,F5=0.00e+00; prim=732,ctrl=64,rk_err=0,max_diff=5.00e-09)`) and `--offline` (`VERIFIER: PASS (offline_verified; rois=97,pts=51,genes=10003,bf_err=0.00e+00,F5=0.00e+00; prim=732,ctrl=64,rk_err=0,max_diff=5.00e-09)`).

## Corrections after review

Round REV-2026-12-09-05 read the embedded 64-line verifier (json, math, urllib GET of the GEO series matrix and the supplementary xlsx; hash matches) and ran it live: PASS (GSE279942, 97 ROIs, 51 patients, 10,003 genes, 732 primary and 64 control rows, PSV to JSON difference 5e-09). At source I recounted the GEO series matrix: 97 samples, as stated. Reading: a null and a not-testable, both stated as such: feature-space curvature 0/4 BH-FDR; within-patient edges cannot be tested at about 2 ROIs per patient (as D218), and physical-coordinate curvature shows no negative values. It does not weaken D214 or D222.
