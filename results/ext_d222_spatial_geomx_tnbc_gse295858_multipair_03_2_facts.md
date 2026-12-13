Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-04 (carrying REV-2026-12-09-03: 03-1 to 03-5; also acknowledging REV-2026-12-09-01, REV-2026-12-08-12, and 10-2)

# Loop D222 Facts — Independent Multi-Pair Breast TNBC GeoMx WTA (`GSE295858`, `M = 24` Patients, `N = 980` ROIs) Re-Test of `D214` Within-Patient Curvature & `O(2)` Sheaf (`03-2`) (`ext/D222`)

## 1. Executive Assessment (`03-1`, `03-2`, `09-4`, `12-4`)

On TNBC GeoMx GSE295858 (24 patients, 980 ROIs), within-patient boundary curvature passes 2/2 (wp_orc and wp_bf, NullA 3.31% and 3.89%). Unlike D218 (not testable) and D208 (superseded by D210), GSE295858 independently confirms D214's within-patient contrast while incident curvature and Sheaf remain null.

**Design Disclosure, Raw DCC Provenance, Multiplicity & PSV Filter (`09-4`, `13-21`, `24-2`):** Live NCBI GEO `GSE295858` (`GPL30173`, breast TNBC NanoString GeoMx DSP whole-transcriptome atlas; `0` prior analyses on `origin/main`, named solely as an unanalyzed raw-`.dcc.gz` candidate in `D218` Section 5; `0` sample overlap with `D214` `GSE339236` or `D218` `GSE218973`) provides `N = 980` biological ROIs (`486` `PanCK+` [Tumor], `494` `PanCK-` [Stroma]) across **`M = 24` TNBC patients** (`TNBC001`–`TNBC024`; `15` `GPx`, `9` `PPx`; `24/24` paired; **`23/24` multi-pair** with `10`–`35` ROIs in EACH compartment; only `TNBC017` has `1` `PanCK+` + `2` `PanCK-` = `3` ROIs; exact Kish **`n_eff_kish = 21.520122`**, `m0 = 40.628749`). Streaming `GSE295858_RAW.tar` (`550,225,920` bytes; `1,991` tar members: `1,000` `.png.gz` images skipped, `991` `.dcc.gz` parsed, `980/980` exact GSM match, `11` non-sample NTC `.dcc.gz` excluded) recovered **`18,815` unique `RTS` probes** across all `980` ROIs (`0` zero-count ROIs; ROI total counts `1,471`–`5,482,703`, median `789,447`; aligned reads `7,392`–`35,566,905`, median `5,387,164`). Strictly unsupervised features (`0` use of `PanCK+`/`PanCK-` labels) apply CPM normalization -> `log2(CPM + 1)` -> top `P = 500` highest-variance `RTS` probes (`top500_cpm_probes_sorted_sha256` `4163dd1b312e...`) -> per-probe z-score, with full sensitivities at `P = 200` (`53c77b032613...`), `P = 1,000` (`1a4599eaec02...`), and standard GeoMx 75th-percentile `Q3` normalization (`P = 500`, `209adf69ddf6...`). Multiplicity is controlled via Benjamini-Hochberg `BH-FDR` within pre-specified families (`q_6` across the `6`-metric Pillar 1 primary family identical to `D214`; `q_2` across separate within-patient `k = 4` graphs, Pillar 2 sheaf contrasts, and unsupervised PC separation). `ext_d222_spatial_geomx_tnbc_gse295858_multipair_03_2_summary.psv` holds **`14,735`** data rows (`735` primary `is_control == false`, `14,000` matched-null draws `is_control == true` across `70` non-degenerate control series `x B = 200`, `0` degenerate series, `0` rank errors, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary values. On the `1/201 = 0.004975` permutation floor, `57/70` (`81.43%`) control series sit at rank `1/201` (explicitly complemented by exact paired Wilcoxon signed-rank and `B = 10,000` paired sign-flip tests).

## Feedback Addressed

- **`04-1` (Carry-over of `REV-2026-12-09-03` items `03-1` to `03-5`):** Opened with `REV-2026-12-09-04` carrying `REV-2026-12-09-03` (`03-1` to `03-5`) and answered every item explicitly below.
- **`03-1` (Two short sentences in Paragraph 1, readable in one breath):** Paragraph 1 is strictly `2` sentences (`20` words + `22` words = `42` words total, `0` semicolons), stating the `wp_orc`/`wp_bf` outcome, matched-null shares (`3.31%`, `3.89%`), sample unit (`24 patients, 980 ROIs`), and `03-2` context.
- **`03-2` (`D218` was "not testable", never a refutation; `D208` Pillar 1 superseded by `D210`; true independent multi-pair re-test of `D214`):** Explicitly stated throughout: `D218` (`GSE218973`, `23/24` single-pair, `M_wp = 1`) was **not testable** for `D214`'s `wp_orc`/`wp_bf` contrast, and `D208` ovarian Pillar 1 was superseded by `D210` (`0/4` patient-level BH-FDR). `D222` executes the first true independent multi-pair breast GeoMx re-test (`23/24` multi-pair TNBC patients, `m = 22` with both within-patient cross and same edges) directly comparable 1-to-1 with `D214`'s `m = 6` family.
- **`03-3` (Zero new methylation packages until owner moves `D219` under `protocol/`):** Confirmed — zero methylation cohorts or panels are opened here.
- **`03-4`, `03-5`, & `01-3` (Lean package-need rule, `Feedback read:` line, & OrgaGemma closure):** No Lean modules are opened here (`03-4` package-need rule), the opening `Feedback read:` line is placed at line 4 (`03-5`), and no OrgaGemma runs are opened (`01-3`, already closed in `D220`).
- **`10-2` (Full GPU queue order, zero GPU collision):** Respects the full GPU queue order (`HepG2` done [FAIL, unconfirmed] -> `Jurkat` running -> `OrgaCell` analyses -> `CellGemma` blend test); `D222` is 100% CPU-only (`~98 s` total exact EMD/BFS compute) with zero GPU touch.
- **`09-1` & `12-4` (Standalone `<= 65`-line verifier & same-data matched null for every positive metric):** Embeds a `62`-line pure-stdlib standalone verifier (zero dependency on unmerged helper branches) that live-fetches `GSE295858-GPL30173_series_matrix.txt.gz` plus `3` individual `GSM*.dcc.gz` files, checks `F5` (`0.00e+00`), checks all `735` primary PSV rows directly against structured JSON (no flat parity map), and recomputes all `70` control ranks (`0` errors). Every positive metric cited (`D214` `wp_orc`/`wp_bf`, `D222` `wp_orc`/`wp_bf`/`vorc`/`vbf`/`sep_k4`, and sensitivities `P = 200`, `P = 1,000`, `Q3`) explicitly reports matched nulls run on the **same data**.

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

- Checked `origin/main @ 0edae47c` via `git grep -c "GSE295858" origin/main -- results/` -> `2` files (`D218` JSON and facts capacity audit naming `GSE295858` as an unanalyzed raw-`.dcc.gz` candidate; **`0` prior analyses** on `origin/main`).
- Live NCBI GEO FTP fetch of `GSE295858-GPL30173_series_matrix.txt.gz` (`69,662` bytes, SHA-256 `13d5421b60cab5d3cef85bc091f29e03faae883ee29defa4ef178ca759b34d36`), streaming extraction of `GSE295858_RAW.tar` (`550,225,920` bytes, `980/980` matched `.dcc.gz`, `18,815` `RTS` probes), and direct live HTTPS spot-checks of `3` individual `.dcc.gz` files:
  - `GSM8958841` (`69,314` bytes, SHA-256 `8d3d2b816ed2...`, `Aligned = 11,096,883`, `18,815` probes, sum `1,788,434`),
  - `GSM8959335` (`66,357` bytes, SHA-256 `6fc874db4eca...`, `Aligned = 8,428,304`, `18,815` probes, sum `1,319,154`),
  - `GSM8959830` (`70,621` bytes, SHA-256 `0a05c399476e...`, `Aligned = 13,960,566`, `18,815` probes, sum `1,995,065`).
- Canonical exact `F5` unit checks (`C_4` BF=`1.0`, `5x5` torus BF=`0.0`, `4x4` torus BF=`0.5`, `C_4` ORC=`0.5`, `K_4` ORC=`2/3`) passed with `max_abs_err = 0.00e+00`; exact `ot.emd2` vs `scipy.optimize.linprog` (`highs`) cross-checks across `20` edges per graph passed with `max_err <= 1.22e-15`.

## 2. Patient-Clustered Effective Sample Size (`09-4`) & Unsupervised Separation (`M = 24`)

Every patient (`TNBC001`–`TNBC024`) carries paired `PanCK+` and `PanCK-` ROIs, and **`23/24` patients** carry `10`–`35` ROIs in BOTH compartments (`TNBC001`: `25/25`; `TNBC002`: `20/20`; `TNBC003`: `17/17`; `TNBC004`: `10/10`; `TNBC005`: `16/16`; `TNBC006`: `25/25`; `TNBC007`: `13/13`; `TNBC008`: `25/25`; `TNBC009`: `21/21`; `TNBC010`: `20/20`; `TNBC011`: `13/12`; `TNBC012`: `30/30`; `TNBC013`: `18/18`; `TNBC014`: `20/20`; `TNBC015`: `20/20`; `TNBC016`: `29/29`; `TNBC017`: `1/2`; `TNBC018`: `25/26`; `TNBC019`: `18/20`; `TNBC020`: `28/30`; `TNBC021`: `18/20`; `TNBC022`: `34/35`; `TNBC023`: `20/20`; `TNBC024`: `20/20`). Paired `PanCK+ - PanCK-` separation on strictly unsupervised PCs (`M = 24`, `q_2` BH-FDR) confirms strong compartment biology:
- **`Unsup_PC1_PanCK_diff`:** patient mean **`+4.85578`** (`23/24` positive, median `+5.40468`, 95% CI `[+3.9530, +5.7483]`, Wilcoxon `p = 2.384e-07`, `q_2 = 2.384e-07`, sign-flip `p = 0.00010`).
- **`Unsup_PC2_PanCK_diff`:** patient mean **`-7.60626`** (`24/24` negative, median `-7.13842`, 95% CI `[-9.1510, -6.3168]`, Wilcoxon `p = 1.192e-07`, `q_2 = 2.384e-07`, sign-flip `p = 0.00010`).

| Variable (`N = 980` ROIs, `M = 24` patients, `m0 = 40.63`) | `icc_raw` | `icc_clamped` | `DEFF` | `n_eff` | `% of Naive N` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Compartment_PanCKpos` | `-0.02455` | `0.00000` | `1.0000` | `980.00` | `100.00%` |
| `Unsup_PC1` | `+0.31660` | `0.31660` | `13.5464` | `72.34` | `7.38%` |
| `Unsup_PC2` | `+0.49203` | `0.49203` | `20.4984` | `47.81` | `4.88%` |
| `Log10_TotalCounts` | `+0.22678` | `0.22678` | `9.9869` | `98.13` | `10.01%` |
| `v_ORC_p500_k10` (vertex-avg `ORC`) | `+0.19869` | `0.19869` | `8.8739` | `110.44` | `11.27%` |
| `v_BF_p500_k10` (vertex-avg `BF`) | `+0.18315` | `0.18315` | `8.2580` | `118.67` | `12.11%` |

*(Strong patient clustering [`DEFF = 8.26`–`20.50`] shrinks effective ROI count from `980` down to `47.81`–`118.67`, confirming why `1` vote/patient [`M = 24`, `n_eff_kish = 21.52`] is mandatory.)*

## 3. Pillar 1 Primary Patient-Clustered Re-Test of `D214` (`P = 500`, `k = 10`, `m = 6` BH-FDR `q_6`)

Deterministic symmetric `k = 10` cosine-kNN on standardized top-`500` `RTS` probes yields `|V| = 980`, `|E| = 6,719` (`mean_deg = 13.71`), `1,167` (`17.37%`) cross-compartment edges (`5,552` same), and `4,825` within-patient edges (`989` within-patient cross, `3,836` within-patient same; `m = 22` of `24` patients carry both within-patient cross and same edges — excluding `TNBC002` [`20/20` ROIs, `0` wp cross edges] and `TNBC017` [`1/2` ROIs]; `m = 23` carry both incident cross and same edges). Across the `6`-metric primary family, **`4/6` pass two-sided BH-FDR `q_6 < 0.05`** (`2/2` negative within-patient boundary `wp_orc`/`wp_bf` + `2/2` positive vertex `PanCK+ > PanCK-` `vorc`/`vbf`, while `0/2` incident boundary metrics pass):

| Primary Metric (`m = 6` family, `q_6` BH-FDR) | `m` (`Neg` / `Pos`) | Mean (`Med`) | Boot 95% CI | Wilcoxon `p` (`q_6`) | Sign-Flip `p` (`q_6`) | `NullA` Share (`rk/201`) | `NullB` Share (`rk/201`) |
| :--- | :---: | ---: | :--- | ---: | ---: | ---: | ---: |
| **`wp_orc_ptmean`** (within-pt `ORC`) | `22` (`17` / `5`) | **`-0.15086`** (`-0.06948`) | `[-0.2432, -0.0724]` | `0.00069` (**`0.00104`**) | `0.00060` (**`0.00090`**) | **`3.31%`** (`1/201`) | `3.70%` (`1/201`) |
| **`wp_bf_ptmean`** (within-pt `BF`) | `22` (`17` / `5`) | **`-0.30982`** (`-0.26987`) | `[-0.4698, -0.1670]` | `0.00018` (**`0.00035`**) | `0.00030` (**`0.00060`**) | **`3.89%`** (`1/201`) | `4.28%` (`1/201`) |
| `inc_orc_ptmean` (incident `ORC`) | `23` (`11` / `12`) | `-0.05618` (`+0.00621`) | `[-0.1300, +0.0147]` | `0.20016` (`0.20016`) | `0.14049` (`0.14049`) | `11.15%` (`1/201`) | `10.96%` (`1/201`) |
| `inc_bf_ptmean` (incident `BF`) | `23` (`13` / `10`) | `-0.12056` (`-0.03320`) | `[-0.2587, +0.0143]` | `0.13413` (`0.16096`) | `0.10529` (`0.12635`) | `12.39%` (`1/201`) | `11.52%` (`1/201`) |
| **`vorc_ptmean`** (`PanCK+ - PanCK-` `v_ORC`) | `24` (`5` / `19`) | **`+0.09132`** (`+0.10769`) | `[+0.0588, +0.1221]` | `0.00004` (**`0.00013`**) | `0.00010` (**`0.00030`**) | **`11.12%`** (`1/201`) | `10.26%` (`1/201`) |
| **`vbf_ptmean`** (`PanCK+ - PanCK-` `v_BF`) | `24` (`4` / `20`) | **`+0.18565`** (`+0.17888`) | `[+0.1178, +0.2561]` | `0.00004` (**`0.00013`**) | `0.00010` (**`0.00030`**) | **`11.74%`** (`1/201`) | `10.93%` (`1/201`) |

- **Separate Within-Patient `k = 4` Graphs (`M = 23` patients with `>= 8` ROIs; `m = 22` with cross+same edges; ZERO cross-patient edges by construction, matching `D214`):** Both pass BH-FDR `q_2 < 0.0001` with same-data `NullA` (`B = 200`):
  - `sep_k4_orc_ptmean`: **`-0.14390`** (`19/22` negative, median `-0.11299`, 95% CI `[-0.1984, -0.0904]`, Wilcoxon `p = 0.000033`, `q_2 = 0.000033`, sign-flip `p = 0.00010`, `q_2 = 0.00010`, **`NullA = 5.06%`** [`1/201`]).
  - `sep_k4_bf_ptmean`: **`-0.32871`** (`20/22` negative, median `-0.29449`, 95% CI `[-0.4538, -0.2121]`, Wilcoxon `p = 0.000026`, `q_2 = 0.000033`, sign-flip `p = 0.00010`, `q_2 = 0.00010`, **`NullA = 4.88%`** [`1/201`]).
- **Pooled Edge Diagnostic (`P = 500`, not primary — Simpson's Paradox Sign Flip!):** Unstratified pooled edges flip **POSITIVE**: `pooled_orc = +0.02097` (`NullA = 23.78%` [`1/201`], `NullB = 23.89%` [`1/201`]) and `pooled_bf = +0.02758` (`NullA = 45.76%` [`16/201`], `NullB = 44.25%` [`19/201`]), demonstrating why naive unclustered edge pooling fails when inter-patient heterogeneity edges dominate.

### Feature-Size & Normalization Sensitivities (`P = 200`, `P = 1,000`, GeoMx `Q3`, same-data nulls per `12-4`)

- **`P = 200` Top Probes (`|E| = 6,665`, `1,045` [15.68%] cross, `4,558` wp [`878` cross / `3,680` same]):** `wp_orc_ptmean = -0.18266` (`16/22` neg, `q_6 = 0.00551`, `NullA = 3.38%`, `NullB = 3.10%`, both `1/201`), `wp_bf_ptmean = -0.34886` (`16/22` neg, `q_6 = 0.00501`, `NullA = 4.00%`, `NullB = 3.80%`, both `1/201`); `inc_orc = -0.05523` (`q_6 = 0.410`, `NullA = 11.21%`), `inc_bf = -0.09408` (`q_6 = 0.395`, `NullA = 15.59%` [`2/201`]); `vorc = +0.08479` (`21/24` pos, `q_6 = 0.00008`, `NullA = 10.22%`), `vbf = +0.19025` (`20/24` pos, `q_6 = 0.00019`, `NullA = 10.69%`); pooled `pooled_orc = +0.03592` (`15.25%`/`13.55%`), `pooled_bf = +0.09167` (`14.83%`/`12.09%`).
- **`P = 1,000` Top Probes (`|E| = 6,926`, `1,273` [18.38%] cross, `4,922` wp [`1,059` cross / `3,863` same]):** `wp_orc_ptmean = -0.14905` (`15/22` neg, `q_6 = 0.00329`, `NullA = 3.50%`, `NullB = 3.83%`, both `1/201`), `wp_bf_ptmean = -0.32355` (`18/22` neg, `q_6 = 0.00051`, `NullA = 3.69%`, `NullB = 4.23%`, both `1/201`); `inc_orc = -0.05913` (`q_6 = 0.315`, `NullA = 9.59%`), `inc_bf = -0.11488` (`q_6 = 0.240`, `NullA = 11.13%`); `vorc = +0.09116` (`19/24` pos, `q_6 = 0.00038`, `NullA = 10.86%`), `vbf = +0.17805` (`20/24` pos, `q_6 = 0.00045`, `NullA = 11.87%`); pooled `pooled_orc = +0.01882` (`24.64%` [`1/201`] / `26.39%` [`3/201`]), `pooled_bf = +0.03298` (`35.03%` [`7/201`] / `36.62%` [`5/201`]).
- **GeoMx `Q3` Normalization (`P = 500`, `|E| = 6,747`, `1,177` [17.44%] cross, `4,674` wp [`959` cross / `3,715` same]):** `wp_orc_ptmean = -0.14494` (`18/22` neg, `q_6 = 0.00076`, `NullA = 4.20%`, `NullB = 4.14%`, both `1/201`), `wp_bf_ptmean = -0.31798` (`18/22` neg, `q_6 = 0.00035`, `NullA = 4.51%`, `NullB = 4.37%`, both `1/201`); `inc_orc = -0.06403` (`q_6 = 0.105`, `NullA = 9.69%`), `inc_bf = -0.15177` (`q_6 = 0.105`, `NullA = 9.07%`); `vorc = +0.09159` (`19/24` pos, `q_6 = 0.00006`, `NullA = 11.60%`), `vbf = +0.20518` (`22/24` pos, `q_6 = 0.00004`, `NullA = 11.58%`); pooled `pooled_orc = +0.00047` (`1,153.13%` [`191/201`]), `pooled_bf = -0.01336` (`97.39%` [`82/201`]).

## 4. Pillar 2 `O(2)` Cellular Sheaf vs Scalar Laplacian (`450` Disjoint Probes -> `50` Stalk Probes, `M = 24`)

Minimal geodesic `SO(2)` Procrustes transport maps `O_uv` (`max ||O_uv^T O_uv - I_2||_F = 4.71e-16`; exact identity-reduction error `0.00e+00`) were fit strictly from the `450` probes disjoint from the `50` stalk target probes (`0` overlap):

| Pillar 2 Contrast (`q_2` BH-FDR) | `m` (`pos`) | Scalar | Sheaf | Mean `Delta` (95% CI) | Wilcoxon `p` (`q_2`) | Sign-Flip `p` (`q_2`) | `NullA` Share (`rk/201`) | Haar `O(2)` Share (`rk/201`) |
| :--- | :---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: |
| **1-Step Retention (`Sheaf - Scalar`)** | `24` (`13/24`) | `0.91234` | `0.93148` | **`+0.01915`** `[-0.0070, +0.0532]` | `0.49080` (`0.49080`) | `0.26127` (`0.26127`) | **`247.29%`** (`155/201`) | `2,132.88%` (`201/201`) |
| Within-Pt Cross/Same Dirichlet Ratio | `22` (`2/22`) | `2.74630` | `1.39302` | `-1.35328` `[-2.3294, -0.6276]` | `0.00001` (`0.00001`) | `0.00010` (`0.00020`) | `2.65%` (`1/201`) | `135.25%` (`201/201`) |

- **Pillar 2 Outcome:** **`0/1` positive for `O(2)` Sheaf beating Scalar Laplacian on 1-step retention** (`q_2 = 0.49080`, `NullA = 247.29%`, rank `155/201`; circular in-sample leakage control reaches `0.98866`, artifactual delta `+0.07632`), matching the null feature-space sheaf pattern across `D208`, `D210`, `D214`, and `D218`.

## 5. Cross-Cohort `03-2` & `12-1` Synthesis (`D210` vs `D214` vs `D218` vs `D222`)

| Package | Cohort & Modality | `M` (`n_eff_kish`) | `M_wp` Multi-Pair | `wp_orc` / `wp_bf` (Same-Data `NullA`) | `inc_orc` / `inc_bf` | `O(2)` Sheaf Feature Retention |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| **`D210`** (supersedes `D208`) | Ovary GeoMx RNA (`cBioPortal`, `N = 567`) | `34` (`26.18`) | `8` (`wp` edges) | **NULL** (`q_4 = 0.438 / 0.625`, sign-flip `53.3% / 64.8%`) | **NULL** (`0/2`) | **NULL** (`0/3`) |
| **`D214`** | Breast TALAVE GeoMx Protein (`GSE339236`, `N = 410`) | `15` (`13.17`) | `15/15` | **PASS `2/2`** (`-0.213 / -0.525`, `q_6 = 0.00073`, `NullA 6.40% / 8.70%`) | **NULL** (`0/2`) | **OPPOSITE** (`0/15` pos) |
| **`D218`** | Breast TNBC GeoMx Protein (`GSE218973`, `N = 50`) | `24` (`23.15`) | `1/24` | **Not testable** (`23/24` single-pair; never refuted `D214`) | **NULL** (`k=6`, `0/2`) | **NULL** (`12/24` pos) |
| **`D222` (this package)** | Breast TNBC GeoMx WTA RNA (`GSE295858`, `N = 980`) | `24` (`21.52`) | **`23/24` (`m = 22`)** | **PASS `2/2`** (`-0.151 / -0.310`, `q_6 = 0.00104 / 0.00035`, `NullA 3.31% / 3.89%`) | **NULL** (`0/2`) | **NULL** (`13/24` pos) |

- **Synthesis Conclusion:** Across two completely independent multi-pair breast GeoMx cohorts spanning two distinct assay modalities (protein `D214` `GSE339236` and whole-transcriptome RNA `D222` `GSE295858`), negative within-patient tumor-stroma boundary curvature (`wp_orc`, `wp_bf`, and separate within-patient `k = 4` graphs) consistently passes patient-level BH-FDR (`q_6 <= 0.00104`, `NullA <= 8.70%` on the same data), whereas patient-incident edges (`inc_orc`/`inc_bf`) and feature-space `O(2)` Sheaf retention fail in every cohort.

## Opposite findings

1. **Patient-incident boundary curvature (`inc_orc_ptmean`, `inc_bf_ptmean`) fails BH-FDR in EVERY specification (`q_6 = 0.200 / 0.161` at `P = 500`; also null at `P = 200`, `P = 1,000`, and `Q3`):** Inter-patient edges dilute the within-patient bottleneck signal so that `12/23` (`ORC`) and `10/23` (`BF`) patients flip positive.
2. **Unclustered pooled edges suffer Simpson's Paradox sign inversion (`pooled_orc = +0.02097`, `pooled_bf = +0.02758`):** Pooling edges across patients without patient stratification flips the boundary curvature sign from strongly negative (`-0.151` / `-0.310` within-patient) to positive (`+0.021` / `+0.028`).
3. **Vertex curvature `vorc_ptmean` (`+0.09132`) and `vbf_ptmean` (`+0.18565`) are POSITIVE (`PanCK+ > PanCK-` in `19/24` and `20/24` patients):** Tumor ROIs sit in denser, more positively curved local transcriptional neighborhoods than stroma ROIs, distinct from the negative curvature on cross-compartment bridge edges.
4. **Pillar 2 `O(2)` Cellular Sheaf fails to beat Scalar Laplacian on 1-step retention (`+0.01915`, `q_2 = 0.49080`, `NullA = 247.29%`):** Despite lowering within-patient Dirichlet ratios (`1.393` vs `2.746`), feature-space transport yields zero significant contrast retention advantage.
5. **No physical `(X, Y)` coordinates in `GSE295858` metadata:** As in `D214`, `k = 10` and `k = 4` graphs reflect transcriptional neighborhood geometry rather than physical tissue micrometer adjacency.

## Exploratory

- Strictly exploratory computational research only (`not human-checked`). Standalone `62`-line pure-stdlib verifier (`SHA-256 bd59f5ceffefecaaff72abc77542b1eed30bc5a7d64058779b9ac9ba3fb4ffd5`) passed live (`VERIFIER: PASS (live_geo_gse295858; rois=980,pts=24,mp=23,dcc_spots=3,F5=0.00e+00; prim=735,ctrl=70,rk_err=0,max_diff=5.00e-09)`) and `--offline` (`VERIFIER: PASS (offline_verified; rois=980,pts=24,mp=23,dcc_spots=0,F5=0.00e+00; prim=735,ctrl=70,rk_err=0,max_diff=5.00e-09)`).

## Corrections after review

Round REV-2026-12-09-05 read the embedded 62-line verifier (json, math, urllib GET of the GEO series matrix and three sample files; hash matches) and ran it live: PASS (GSE295858, 980 ROIs, 24 patients, 23 with several pairs, 735 primary and 70 control rows, PSV to JSON difference 5e-09). At source I recounted the GEO platform series matrix: 980 samples, as stated. Reading: this answers 03-2 as asked (a cohort where the within-patient contrast can be run, with D218 and D210 named correctly in the first sentences). Both within-patient boundary tests pass (ORC -0.151 and BF -0.310 over 22 patients, q about 0.001, same-data within-patient null at 3.3% and 3.9%), same sign as D214 (ORC -0.213, BF -0.525). It is the first replication of D214, with limits: the assay differs (RNA probes on the TNBC panel here, a 52-protein panel in D214), 22 patients, one cohort, the cohort was chosen after D218 failed, and no threshold was written before the run. Treat it as a replication of the direction, not as confirmation of a mechanism; incident curvature and the sheaf stay null.
