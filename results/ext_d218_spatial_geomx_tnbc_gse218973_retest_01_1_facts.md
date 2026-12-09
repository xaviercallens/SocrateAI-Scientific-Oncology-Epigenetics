Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.
> **Feedback read:** REV-2026-12-09-02 (carrying REV-2026-12-09-01: 01-1 to 01-5; also acknowledging REV-2026-12-08-12 and 10-2)

# Loop D218 Facts — Independent Breast GeoMx DSP TNBC (`GSE218973`, `M = 24` Patients, `N = 50` ROIs) Patient-Clustered Curvature, Sheaf & Public GEO Capacity Audit (`01-1`) (`ext/D218`)

## 1. Executive Assessment (`01-1`, `09-3`, `12-3`)

**`D214` (`GSE339236`, `M = 15`) is an unconfirmed lead (`D208` ovary Pillar 1 was superseded by `D210`); on independent breast GeoMx TNBC `GSE218973` (`M = 24` patients, `N = 50` ROIs, `n_eff_kish = 23.15`, `0` overlap), primary `k = 6` curvature is NULL (`0/4` BH-FDR `q_4 < 0.05`, `NullA` `29.17%`–`121.25%`).** Because `23/24` patients carry one pair, `D214`'s within-patient contrast is untestable (`M_wp = 1`), exploratory `k = 10` flips `2/4` incident metrics negative (`NullA` `14.32%`/`14.29%`), and `O(2)` Sheaf is null (`0/1`, `NullA` `1,014.83%`).

**Design Disclosure, Normalization Scale, Multiplicity & PSV Filter (`09-4`, `13-21`, `24-2`):** Live NCBI GEO `GSE218973` (`GPL32896`, TNBC NanoString GeoMx DSP protein panel; `0` prior hits on `origin/main`) provides `50` ROIs (`25` Tumour, `25` Stroma) across `M = 24` unique patients (`23` patients with `1` Tumour + `1` Stroma = `2` ROIs; `1` patient `TN25` with `2` Tumour + `2` Stroma = `4` ROIs; `M_paired = 24/24`; exact Kish effective patient count `n_eff_kish = 50^2 / (23*4 + 1*16) = 2500 / 108 = 23.148148`, `m0 = 2.08`). Comparing `GSE218973_TNBC_QC_raw.csv.gz` (`68` probes = `62` endogenous + `3` housekeeping [`GAPDH`, `Histone H3`, `S6`] + `3` negative-IgG [`Ms IgG1`, `Ms IgG2a`, `Rb IgG`]) against `GSE218973_TNBC_norm.csv.gz` (`62/62` endogenous proteins, `0` housekeeping and `0` negative-IgG remaining; `52/52` exact overlap with `D214` plus `10` apoptosis/cell-death targets) confirms that `TNBC_norm` is already log2-normalized (`min = -3.1487`, `median = 6.5235`, `max = 16.6472`, `25` entries `< 0`; Pearson `r = 0.8279` vs `log2(QC_raw + 1)`), so primary features are z-score standardized directly across `50` ROIs without an invalid second log transform, and an exploratory `log2(QC_raw + 1)` sensitivity (`0/4` pass) is audited alongside `k = 10` (`2/4` pass) and `N = 48` QC-clean (`0/4` pass, excluding `2` QC-flagged ROIs `8_Tumour` [TN16] and `18_Tumour` [TN39]). Multiplicity is controlled by Benjamini-Hochberg `BH-FDR` within pre-specified families (`q_4` across the `4` Pillar 1 metrics; `q_2` across the `2` Pillar 2 sheaf metrics; `q_3` across the `3` biological domain axes). `ext_d218_spatial_geomx_tnbc_gse218973_retest_01_1_summary.psv` contains **`7,755`** data rows (`555` primary `is_control == false`, `7,200` matched-null draws `is_control == true` across `36` null series `x B = 200`, `0` degenerate draws, `0` rank errors, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary values. On the `1/201 = 0.004975` permutation floor, **`10/36` (`27.78%`)** control series sit at rank `1/201` (explicitly complemented by exact paired Wilcoxon signed-rank and `B = 10,000` paired sign-flip tests).

## Feedback Addressed

- **`02-1` & `01-5` (Carry-over of `REV-2026-12-09-01` & `Feedback read:` line):** Opened with `REV-2026-12-09-02` carrying `REV-2026-12-09-01` (`01-1` to `01-5`) and answered every item explicitly.
- **`01-1` (`D214` is a lead, not a finding; name an independent breast GeoMx cohort in Sentence 1 or stop):** Answered directly in Sentence 1 and throughout: `D214` (`GSE339236`, `M = 15`) is an unconfirmed lead, `D208` Pillar 1 in ovary was superseded by `D210`, and `GSE218973` (`M = 24` TNBC patients, `N = 50` ROIs) is tested here as the sole independent processed public GEO breast cancer GeoMx protein cohort. Section 5 documents the exact Go/Stop boundary across all `22` live GEO breast GeoMx series (`GSE295858` raw `.dcc.gz` WTA vs stopping the processed protein line).
- **`01-2` (Commit enhancer methylation protocol alone before running):** No methylation panels opened here; addressed in a separate standalone prospective protocol package.
- **`01-3` (Close OrgaGemma v4 external line in writing):** No OrgaGemma v4 runs opened here; acknowledged that `D206`, `D212`, and `D216` evaluate the same `1,088` patients with three nulls representing one result, requiring written closure separately.
- **`01-4` (State what is new against any reused sample):** Zero sample reuse here — `GSE218973` (`M = 24`, `N = 50`, `GPL32896`) has `0` overlap with `D214`'s `GSE339236` (`M = 15`, `N = 410`, `GPL37244`) and `0` prior hits on `origin/main`.
- **`12-1`, `12-3`, `12-4`:** `D208` Pillar 1 is explicitly marked superseded by `D210`; Paragraph 1 is strictly two short sentences (`<= 90` words); EVERY positive metric cited (prior `D214` `wp_orc`/`wp_bf`, exploratory `k = 10` `inc_orc`/`inc_bf`, and Pillar 2 Dirichlet ratio) is paired with a matched null run on the **same data**.
- **`09-1` & `10-2`:** Standalone `64`-line verifier uses stdlib + `numpy` only (zero dependence on unmerged `#293`/`#294` helpers), recomputes live from `GSE218973`, and verifies all `555` primary PSV rows directly against structured JSON fields (zero flat parity-map indirection) plus all `36` `is_control == true` empirical ranks (`0` errors). Pure CPU exploratory package; respects `10-2` Spot GPU queue order without touching GPU jobs.

## Rule commit seen: `f5051f75bc18e04125d6315627d7ddcc4f349115`

- `origin/main` commit `f5051f75bc18e04125d6315627d7ddcc4f349115` (Merge pull request #306).

## Files opened

- `results/ext_d214_spatial_geomx_breast_talave_patient_clustered.json`
- `results/ext_d214_spatial_geomx_breast_talave_patient_clustered_facts.md`
- `results/ext_d210_spatial_geomx_patient_clustered_effective_n_09_4_facts.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

- Checked `origin/main @ f5051f75` via `git grep -E "GSE218973|GSE295858" origin/main -- results/` -> **`0` hits** (`100%` fresh).
- Live NCBI GEO FTP fetch of `GSE218973_series_matrix.txt.gz` (`23,227` bytes, SHA-256 `effbff2b872ebc0cb9c35d628ff8f14ce0898d498495083b717a394089109168`), `GSE218973_TNBC_norm.csv.gz` (`18,699` bytes, SHA-256 `f12df9c74d62aee670139fe655d26cebea65e9c460e7b1e2ea54365a72b3e0c4`), and `GSE218973_TNBC_QC_raw.csv.gz` (`10,769` bytes, SHA-256 `7c8dd7c6a13f787e9b96c2bd4d4d3ca00f0f44ade5046d042c8f0c3335fc5b98`): verified `50/50` exact sample-title set match (aligned by title because `TNBC_norm` orders `1..25_Tumour` then `1..25_Stroma` while series matrix pairs `1_Tumour, 1_Stroma, ...`), `62/62` sorted endogenous proteins SHA-256 `c34c02577ff6f93e0946cbe6a652c0d86ed1f29e5b93f096916f1cc0c7263122`, and `2` QC-flagged ROIs (`8_Tumour` [GSM6761361, TN16] and `18_Tumour` [GSM6761381, TN39]: `Low Surface Area,Low Nuclei Count`).
- Live NCBI E-utilities `db=gds` `esearch` + `esummary` for `Homo sapiens[Organism] AND gse[ETYP] AND ("GeoMx"[All Fields] OR "Digital Spatial Profiler"[All Fields]) AND ("breast"[All Fields] OR "TNBC"[All Fields] OR "mammary"[All Fields])`: **`22`** series total; audited all top multi-ROI cohorts live on NCBI GEO FTP (`GSE295858`, `GSE335314`, `GSE335330`, `GSE295927`, `GSE354772`, `GSE299880`, `GSE339269`/`GSE339236`, `GSE328332`, `GSE218973`).

## 2. Patient-Clustered Effective Sample Size (`09-4`) & Biological Separation Check (`M = 24`)

Exact `F5` Balanced Forman unit checks pass with `max_abs_err = 0.0` (`C_4 = 1.0`, `5x5` torus `= 0.0`, `4x4` torus `= 0.5`). Exact paired Tumour minus Stroma biological domain separation (`M = 24`, `q_3` BH-FDR) confirms strong underlying compartment biology (`0` of `24` patients invert `EpiTumor_Axis`):
- **`EpiTumor_Axis` (`EpCAM`, `PanCk`):** patient mean **`+1.32032`** (`24/24` positive, median `+1.30436`, 95% CI `[+1.1036, +1.5429]`, Wilcoxon `p = 1.19e-07`, `q_3 = 3.58e-07`, sign-flip `p = 0.00010`).
- **`StromaFib_Axis` (`FAP-alpha`, `SMA`, `Fibronectin`):** patient mean **`-0.69216`** (`23/24` negative, median `-0.74454`, 95% CI `[-0.8505, -0.5156]`, Wilcoxon `p = 2.26e-06`, `q_3 = 3.40e-06`, sign-flip `p = 0.00010`).
- **`Immune_Axis_n19` (same `19` immune markers as `D214`):** patient mean **`-0.16504`** (`15/24` negative, median `-0.16887`, 95% CI `[-0.3153, -0.0239]`, Wilcoxon `p = 0.02486`, `q_3 = 0.02486`, sign-flip `p = 0.03990`).

| Variable (`N = 50` ROIs, `M = 24` patients, `m0 = 2.08`) | `icc_raw` | `icc_clamped` | `DEFF` | `n_eff` | `% of Naive N` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Compartment_Tumour` | `-0.92593` | `0.00000` | `1.0000` | `50.00` | `100.00%` |
| `EpiTumor_Axis` | `-0.36434` | `0.00000` | `1.0000` | `50.00` | `100.00%` |
| `StromaFib_Axis` | `+0.21638` | `0.21638` | `1.2337` | `40.53` | `81.06%` |
| `Immune_Axis_n19` | `+0.20539` | `0.20539` | `1.2218` | `40.92` | `81.84%` |
| `v_ORC_k6` (vertex-avg `ORC`) | `+0.01984` | `0.01984` | `1.0214` | `48.95` | `97.90%` |
| `v_BF_k6` (vertex-avg `BF`) | `+0.02229` | `0.02229` | `1.0241` | `48.82` | `97.65%` |

*(Negative raw ANOVA ICC on `Compartment_Tumour` and `EpiTumor_Axis` reflects exact balanced `1:1` Tumour–Stroma pairing within every patient; Kish cluster effective patient count is `n_eff_kish = 23.148148` because `23` patients have `2` ROIs and `TN25` has `4`.)*

## 3. Pillar 1 Patient-Clustered Boundary Curvature (`k = 6` Primary & Exploratory Sensitivities)

**Structural Topology Limitation (`01-1`):** On `k = 6` symmetric cosine-kNN (`E = 197` edges, mean degree `7.88`, `53` cross-compartment, `144` same-compartment; `13` within-patient cross edges, `2` within-patient same edges), ONLY **`1/24`** patient (`TN25`, `2` Tumour + `2` Stroma) has both within-patient cross and same edges (descriptive `TN25` only: `wp_orc = -0.60169`, `wp_bf = -0.87698`; zero patient-level inference!). Thus `GSE218973` cannot test `D214`'s `wp_orc`/`wp_bf` within-patient edge contrast (`D214`: `-0.21338` / `-0.52459`, both `q_6 = 0.00073`, `NullA` `6.40%` / `8.70%` on `GSE339236` same-data nulls), and directly tests the `m = 4` patient-clustered incident and vertex curvature contrasts (`1` vote/patient, `M = 24`):

| Pillar 1 Primary `k = 6` (`M = 24`, `q_4` BH-FDR) | Mean (`Med`) | `Neg/24` | Boot 95% CI | Wilcoxon `p` (`q_4`) | Sign-Flip `p` (`q_4`) | `NullA` Share (`rk/201`) | `NullB` Share (`rk/201`) |
| :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: |
| `inc_orc_ptmean` (incident cross − same `ORC`) | `-0.07122` (`-0.04416`) | `15/24` | `[-0.1467, +0.0021]` | `0.10738` (`0.22508`) | `0.08009` (`0.24518`) | **`29.17%`** (`4/201`) | `32.03%` (`5/201`) |
| `inc_bf_ptmean` (incident cross − same `BF`) | `-0.12186` (`-0.15181`) | `13/24` | `[-0.2706, +0.0226]` | `0.16881` (`0.22508`) | `0.12259` (`0.24518`) | **`40.62%`** (`12/201`) | `47.35%` (`16/201`) |
| `vorc_ptmean` (Tumour − Stroma `v_ORC`) | `-0.03050` (`-0.07220`) | `17/24` | `[-0.0889, +0.0336]` | `0.12084` (`0.22508`) | `0.35796` (`0.47729`) | **`81.44%`** (`62/201`) | `125.71%` (`108/201`) |
| `vbf_ptmean` (Tumour − Stroma `v_BF`) | `-0.04873` (`-0.09983`) | `17/24` | `[-0.1923, +0.1100]` | `0.24053` (`0.24053`) | `0.55064` (`0.55064`) | **`121.25%`** (`106/201`) | `190.91%` (`144/201`) |

- **Primary `k = 6` Outcome:** **`0/4` pass BH-FDR `q_4 < 0.05`** (consistent with `D214` and `D210`, where `inc_orc`, `inc_bf`, `vorc`, and `vbf` also all failed patient-level BH-FDR!).
- **Pooled Edge Diagnostic (`k = 6`, not primary):** `pooled_orc = -0.05467` (`NullA = 40.98%`, rank `10/201`; `NullB = 39.21%`, rank `6/201`) and `pooled_bf = -0.07454` (`NullA = 65.85%`, rank `49/201`; `NullB = 72.55%`, rank `54/201`).

### Exploratory Sensitivities (`07-2`, `12-4` — explicitly exploratory, matched nulls run on the same data)

- **`k = 10` Sensitivity (matching `D214`'s `k = 10`; `E = 311` edges, `87` cross, `224` same; descriptive `TN25` `wp_orc = -0.50430`, `wp_bf = -1.21999`):** **`2/4` incident metrics pass exploratory `q_4 < 0.05`** with same-data matched nulls (`NullA` & `NullB`, `B = 200`):
  - `inc_orc_ptmean`: **`-0.10427`** (`18/24` neg, Wilcoxon `p = 0.00178`, `q_4 = 0.00356`, sign-flip `p = 0.00100`, `q_4 = 0.00200`, `NullA` **`14.32%`** [rank `1/201`], `NullB` **`12.28%`** [rank `1/201`]).
  - `inc_bf_ptmean`: **`-0.27418`** (`18/24` neg, Wilcoxon `p = 0.00057`, `q_4 = 0.00227`, sign-flip `p = 0.00030`, `q_4 = 0.00120`, `NullA` **`14.29%`** [rank `1/201`], `NullB` **`14.93%`** [rank `1/201`]).
  - Vertex metrics remain NULL at `k = 10`: `vorc_ptmean = -0.02426` (`q_4 = 0.14335`/`0.28977`, `NullA = 78.43%` [rank `65/201`], `NullB = 92.05%` [rank `72/201`]); `vbf_ptmean = -0.09188` (`q_4 = 0.14318`/`0.21105`, `NullA = 60.23%` [rank `45/201`], `NullB = 73.95%` [rank `51/201`]). Pooled `k = 10`: `pooled_orc = -0.09706` (`NullA = 21.85%`, `NullB = 13.65%`, both rank `1/201`), `pooled_bf = -0.25052` (`NullA = 18.90%`, `NullB = 16.81%`, both rank `1/201`).
- **QC-Clean Sensitivity (`N = 48` excluding `8_Tumour` & `18_Tumour`, `k = 6`, `E = 192`, `40` cross, `152` same; `TN25` `wp_orc = -0.50000`, `wp_bf = -0.72917`):** **`0/4` pass BH-FDR `q_4 < 0.05`** (`inc_orc_ptmean = -0.06774` [`m = 23`, 95% CI `[-0.1273, -0.0100]`, Wilcoxon `p = 0.06504`, nominal `signflip_p_10k = 0.03790`, Wilcoxon `q_4 = 0.19598`, sign-flip `q_4 = 0.15158` (`q_4` null), `NullA = 25.99%`, rank `1/201`]; `inc_bf_ptmean = -0.11202` [`m = 23`, 95% CI `[-0.2331, +0.0037]`, Wilcoxon `p = 0.09799`, `signflip_p_10k = 0.08499`, `q_4 = 0.19598`/`0.16998`, `NullA = 37.57%`, rank `4/201`]; `vorc_ptmean = +0.00706` [`m = 22`, `q_4 = 1.00000`/`0.78922`, `NullA = 292.70%`, rank `156/201`]; `vbf_ptmean = -0.03528` [`m = 22`, `q_4 = 0.72612`/`0.77499`, `NullA = 144.16%`, rank `123/201`]).
- **`log2(QC_raw + 1)` Sensitivity (`N = 50`, `62` endogenous proteins from `TNBC_QC_raw.csv.gz`, `k = 6`, `E = 220`, `54` cross, `166` same; `TN25` `wp_orc = -0.52143`, `wp_bf = -1.58571`):** **`0/4` pass BH-FDR `q_4 < 0.05`** (`inc_orc_ptmean = -0.06523` [`m = 19`, 95% CI `[-0.1362, -0.0040]`, nominal `wilcoxon_p = 0.03607`, `signflip_p_10k = 0.06439`, `q_4 = 0.12041`/`0.12939` (`q_4` null), `NullA = 27.35%`, rank `4/201`]; `inc_bf_ptmean = -0.14803` [`m = 19`, 95% CI `[-0.3050, -0.0142]`, `wilcoxon_p = 0.06021`, `signflip_p_10k = 0.06469`, `q_4 = 0.12041`/`0.12939` (`q_4` null), `NullA = 28.48%`, rank `4/201`]; `vorc_ptmean = -0.02598` [`m = 24`, `q_4 = 0.62309`/`0.59974`, `NullA = 111.39%`, rank `91/201`]; `vbf_ptmean = -0.03721` [`m = 24`, `q_4 = 0.62309`/`0.59974`, `NullA = 156.24%`, rank `126/201`]).

## 4. Pillar 2 `O(2)` Cellular Sheaf vs Scalar Laplacian (`57` Disjoint Estimator Proteins -> `5` `S_bio` Markers, `k = 6`, `M = 24`)

Minimal geodesic `SO(2)` Procrustes transport maps `O_uv` (`max ||O_uv^T O_uv - I_2||_F = 9.43e-16`; exact identity-reduction error `0.0`) were estimated strictly from the `57` non-`S_bio` endogenous proteins (`0` overlap with `S_bio = (EpiTumor_Axis, StromaFib_Axis)`):

| Pillar 2 Contrast (`M = 24`, `q_2` BH-FDR) | Scalar Mean | Sheaf Mean | Mean `Delta` (`pos/24`) | Wilcoxon `p` (`q_2`) | Sign-Flip `p` (`q_2`) | `NullA` Share (`rk/201`) | Haar `O(2)` Share (`rk/201`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **1-Step Contrast Retention (`Sheaf - Scalar`)** | `0.79214` | `0.79104` | **`-0.00110`** (`12/24`) | `0.78984` (`0.78984`) | `0.97250` (`0.97250`) | **`1,014.83%`** (`201/201`) | `24,078.92%` (`201/201`) |
| Incident Cross/Same Dirichlet Ratio (`Sheaf - Scalar`) | `2.53428` | `1.32826` | `-1.20602` (`2/24`) | `0.00001` (`0.00002`) | `0.00010` (`0.00020`) | `16.72%` (`1/201`) | `151.91%` (`201/201`) |

- **Pillar 2 Outcome:** **`0/1` positive for `O(2)` Sheaf beating Scalar Laplacian on 1-step retention** (`0/4` across `D208`, `D210`, `D214`, `D218`). Circular in-sample leakage diagnostic (fitting `O_uv` directly on `S_bio`) produces an artifactual `+0.18241` retention gain (`0.97454` vs `0.79214`; `0/1` real disjoint hits), demonstrating why strict `57`-vs-`5` feature disjointness is mandatory.

## 5. Live 22-Series Public GEO Breast GeoMx Capacity Audit & `01-1` Go/Stop Decision

Live `esearch` across NCBI GEO returned `22` human breast GeoMx series: ONLY **`2`** are processed breast cancer GeoMx protein cohorts with paired patient+compartment labels (`GSE339236` = `D214` [`M = 15`, `N = 410`]; `GSE218973` = `D218` [`M = 24`, `N = 50`, single-pair for `23/24` patients]). Among all remaining cohorts: `GSE354772` (`N = 724`, `124` donors) is normal breast tissue (non-cancer); `GSE299880` (`N = 529`) lacks Tumor/Stroma labels; `GSE328332` (`N = 189`) exposes `5` slides without patient IDs; `GSE339269` is `D214`'s SuperSeries; and the ONLY **`4`** independent multi-ROI-per-compartment breast cancer GeoMx series are GeoMx WTA RNA in raw `.dcc.gz` tarballs (`GSE295858`: **`M = 24` paired TNBC patients, `N = 980` PanCK+/PanCK- ROIs, `23/24` multi-ROI in both compartments, `40.83` ROIs/patient, `550.23 MB` `GSE295858_RAW.tar` raw `.dcc.gz` only**; plus companion `GSE295927` [`N = 444`, `12` patients] and pregnancy-TNBC `GSE335314` [`N = 899`, `23` samples] / `GSE335330` [`N = 917`, `23` samples]).
- **Explicit `01-1` Go/Stop Boundary:** **STOP** the processed public GEO breast GeoMx protein curvature line here (`0/4` primary `k = 6` on `GSE218973`, no third processed breast GeoMx protein cohort exists on GEO). Any further test of `D214`'s `wp_orc`/`wp_bf` lead requires switching modality to raw `.dcc.gz` + `.pkc` GeoMx WTA RNA parsing on **`GSE295858`** (`M = 24`, `N = 980`).

## Opposite findings

1. **Primary `k = 6` Pillar 1 curvature is NULL on `GSE218973` (`0/4` BH-FDR `q_4 < 0.05`, `NullA` shares `29.17%`–`121.25%`):** Despite strong Tumour–Stroma protein separation (`EpiTumor_Axis +1.320`, `StromaFib_Axis -0.692`), patient-level incident and vertex `ORC`/`BF` do not pass FDR at `k = 6`, in `N = 48` QC-clean (`0/4`), or in `log2(QC_raw + 1)` (`0/4`).
2. **Severe `k`-neighborhood sensitivity (`0/4` at `k = 6` vs `2/4` at `k = 10`):** Increasing `k` from `6` to `10` (`25%` of all `50` vertices per neighborhood) flips `inc_orc_ptmean` (`-0.10427`, `q_4 = 0.00356`, `NullA = 14.32%`) and `inc_bf_ptmean` (`-0.27418`, `q_4 = 0.00227`, `NullA = 14.29%`) to nominal significance, warning that cohort-level incident curvature on small `N = 50` graphs is sensitive to neighborhood density.
3. **Pillar 2 `O(2)` Cellular Sheaf fails to beat Scalar Laplacian for the fourth consecutive cohort (`-0.00110`, `12/24` positive, `q_2 = 0.78984`, `NullA = 1,014.83%`):** Even though transport lowers the incident cross/same Dirichlet ratio (`1.32826` vs `2.53428`, `q_2 = 0.00002`, `NullA = 16.72%`, Haar `O(2) = 151.91%`), 1-step retention is indistinguishable from Scalar Laplacian diffusion while Haar random rotations destroy retention (`24,078.92%` relative magnitude).

## Exploratory

- Strictly exploratory computational research only (`not human-checked`). Standalone `64`-line verifier (`SHA-256 904fc9986404957728f66a7a6994e507e0359f673c0016c5e2b7431539ab9e3c`) passed live (`live_geo_gse218973`, `bf_err = 0.00e+00`, `F5 = 0.00e+00`, `prim = 555`, `ctrl = 36`, `rk_err = 0`, `max_diff = 5.00e-09`) and `--offline`.

## Corrections after review

Round REV-2026-12-09-03 read the embedded 64-line verifier (json, math, urllib GET of two NCBI GEO files; hash matches) and ran it live: PASS (GSE218973, 50 ROIs, 24 patients, 62 endogenous proteins, 555 primary and 36 control rows, PSV to JSON difference 5e-09). At source I recounted the GEO series matrix: 50 samples, as stated. Reading: this answers 01-1 as asked: an independent breast GeoMx cohort, and the first sentence says D214 is an unconfirmed lead. The retest is null (0/4 BH-FDR). It is a weak test of D214: 23 of 24 patients have a single pair, so D214's within-patient contrast cannot be run (M_wp = 1); the package says so. The result is therefore 'not testable here', not 'D214 refuted'. The k = 10 exploratory flips are exploratory only.
