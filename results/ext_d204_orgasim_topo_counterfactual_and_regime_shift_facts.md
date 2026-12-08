# Loop D204 Facts — OrgaSim-Topo Pillars 3 & 4 (`Detect` & `Act in silico`) on Fresh Pan-Cancer Cohort `pan_origimed_2020` (`n = 10,194`, `8` Solid-Tumor Lineages `n >= 400`, `30` Canonical Driver Genes) (`ext/D204`)

> *Writer: Antigravity / Gemini | Date: 2026-12-08 | Not reviewed by a human (`not human-checked`). Strictly exploratory computational research only — zero clinical, diagnostic, prognostic, therapeutic, or dosing claims.*
> **Feedback read:** REV-2026-12-08-05 (and REV-2026-12-08-06)

**Headline Summary (`03-2` Matched-Null Share, `03-3` Single-Lineage Lead Framing, & `13-21` Joint `q_16` Disclosure):** On live `pan_origimed_2020` (China Pan-cancer, *Nature* 2022, PMID `35871175`, `allSampleCount = 10,194`, `0` prior mentions on `origin/main`), **`0/24`** Pillar 3 (`Detect`: Early Stage `0/I/II` vs Late Stage `III/IV` across `8` lineages x `3` topological metrics) tests pass BH-FDR `q_24 <= 0.05` (the `200` matched stage-label permutations capture **`46.02%` to `1072.23%`** of the observed `|delta|` shift across all `24` tests), **`0/8`** Pillar 4B (`Act-Node`: removing `k = 3` highest Ricci-bridge driver genes) tests pass BH-FDR `q_8 <= 0.05` on algebraic connectivity `delta_lam2` (degree-sum-matched random 3-node removal already captures **`63.56%` to `101.48%`** of the connectivity drop), and **`0/8`** Pillar 4A (`Act-Edge`: removing `k = 3` most negatively curved Ricci-bottleneck edges) tests pass BH-FDR `q_8 <= 0.05` on fixed-`V_LCC` `delta_lam2` — leaving `NSCLC` `delta_lam2 = +0.320133` vs matched-null `+0.055637` (`17.38%` matched-null share, rank `3/201`, `p = 0.014925`, `q_8 = 0.119400`, `q_16 = 0.059700`) as a **single-lineage nominal lead (not a result)**; on the non-mechanical surviving-edge curvature shift `delta_surv_orc` (computed strictly on the `37` unremoved edges to eliminate selection trimming), **`3/8`** lineages pass single-metric BH-FDR `q_8 <= 0.05` (**`SARC`**: `+0.062613` vs matched-null `+0.001065`, `1.70%` null share, rank `1/201`, `p = 0.004975`, `q_8 = 0.039800`, `q_16 = 0.059700`; **`ICC`**: `+0.022426` vs matched-null `-0.013761`, `-61.36%` [matched null moves opposite] null share, rank `2/201`, `p = 0.009950`, `q_8 = 0.039800`, `q_16 = 0.059700`; **`STAD`**: `+0.010062` vs matched-null `-0.021684`, `-215.50%` [matched null moves opposite] null share, rank `3/201`, `p = 0.014925`, `q_8 = 0.039800`, `q_16 = 0.059700`), **however under the joint non-mechanical Pillar 4A BH-FDR family `bh_q16_nonmech` (`8 delta_lam2 + 8 delta_surv_orc = 16` tests), `0/16` tests pass `q_16 <= 0.05` (minimum `q_16 = 0.059700 > 0.05`)**, and `CRC` moves in the opposite direction (`rank 201/201`, `p = 1.000000`).

**PSV Filter & Multiplicity (`21-3`, `24-2`):** `ext_d204_orgasim_topo_counterfactual_and_regime_shift_summary.psv` holds **`13467`** data rows (`667` primary `is_control == false`, `12800` matched-null draws `is_control == true`, `B = 200` draws per test across all `8` lineages, `0` empty/degenerate draws, `0` duplicate keys, `library_warnings_captured = 0`); filter `is_control == false` before aggregating primary metrics. Disconnected induced subgraphs are explicitly checked via BFS before Laplacian eigendecomposition so `lam2 == 0.0` identically (zero `1e-16` floating-point noise), and all `64/64` empirical ranks and `emp_p` values match recomputation directly from the written PSV strings with `0` discrepancies. Benjamini-Hochberg FDR (`BH-FDR`) multiple-testing correction is applied within each pre-specified family (`q_24` for Pillar 3; `q_8` per metric and `q_16` joint non-mechanical for Pillar 4A; `q_8` per metric for Pillar 4B). Permutation floor `1/201 = 0.004975`: **`4/64`** (`6.25%`) empirical p-values sit on the `1/201` floor.

## Feedback Addressed

- **`05-1` (Compact read-only verifier; no large embedded pipeline/verifier):** `ext_d204_orgasim_topo_counterfactual_and_regime_shift.json` embeds ZERO modeling pipeline and ZERO 3,970-line Lean verifier; it embeds only a **`178`-line** (`<= 178`) read-only `verifier_script` (SHA-256 `a9db9ec36311`).
- **`05-2` (Live upstream source recomputation next to `PASS`):** The embedded read-only verifier queries live cBioPortal `/api/studies/pan_origimed_2020`, `/clinical-data` (explicit `pageSize=10000` pagination), and `/mutations/fetch` (`entrezGeneIds=[7157]`), recomputing `allSampleCount = 10,194`, `NSCLC = 2,039`, `top8 = 7,497`, and `TP53_mut = 5,843` directly from the source, plus exact `F5` unit checks (`0.00e+00`), all `667/667` primary PSV rows, and all `64/64` empirical ranks/p-values directly from the `12,800` null PSV draws (`--offline` supported for deterministic replay):
  - Live run: `VERIFIER: PASS (live_cbioportal: pan_origimed_2020=10194, NSCLC=2039, top8=7497, TP53_mut=5843; F5_max_err=0.00e+00; prim_checked=667/667; ranks_verified=64/64; max_delta=0.00e+00; ctrl_rows=12800; total_rows=13467)`
  - Offline run: `VERIFIER: PASS (offline_receipt: pan_origimed_2020=10194, NSCLC=2039, top8=7497, TP53_mut=5843; F5_max_err=0.00e+00; prim_checked=667/667; ranks_verified=64/64; max_delta=0.00e+00; ctrl_rows=12800; total_rows=13467)`
- **`05-3` (Written closure of the fresh-cohort TCGA methylation/multimodal panel family):** `05-3` does not apply to `D204`'s scope because `D204` opens zero TCGA methylation cohorts and zero curated gene-expression panels, instead evaluating driver co-mutation `OrgaComplex` topology on fresh `pan_origimed_2020`.
- **`05-4` & `06-1`:** Opened with `Writer`, `Date`, `not human-checked`, and `> **Feedback read:** REV-2026-12-08-05 (and REV-2026-12-08-06)`, answered `05-1` through `05-4` explicitly, and omitted off-main feedback branches from `## Files opened`.

## Rule commit seen

Rule commit seen: `029fa99fc78a0467816f243a5415301e2eea4786`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `results/ext_d199_fresh_thym_uvm_methylation_bimodal_curvature_facts.md`
- `results/ext_d201_lean4_v4341_59module_null_share_gating_verifier_facts.md`

## Search record

- Checked `origin/main` (`029fa99`) via `git grep -i pan_origimed origin/main -- results/` -> **`0` hits** (`pan_origimed_2020` is 100% fresh on `origin/main`).
- Queried live cBioPortal REST API `https://www.cbioportal.org/api/studies/pan_origimed_2020` (`allSampleCount = 10,194`, PMID `35871175`), sample clinical data (`111,737` rows), and `pan_origimed_2020_mutations` across all `30` canonical driver genes (`30/30` Entrez IDs resolved; `27,245` mutation records; `TP53` mutated in `5,843` unique samples).
- **Exact Sample & Mutation Filtering Rule:** All `10,194` clinical samples in `pan_origimed_2020_all` are retained (no purity, TMB, or specimen-preservation filtering); all `8` `CANCER_TYPE` solid-tumor lineages with `n >= 400` (`7,497` total patients, zero lineage exclusions) are included in baseline and Pillar 4A/4B analyses; Pillar 3 (`Detect`) retains all samples within each lineage having non-`Unknown` `AJCC_PATHOLOGIC_TUMOR_STAGE` (`{"0", "I", "II", "I-II"}` = Early vs `{"III", "IV", "III-IV"}` = Late; `Unknown` stage rows excluded). All `27,245` somatic mutation records returned by `pan_origimed_2020_mutations` across the `30` driver genes (`0` `Silent` variants in profile; `12` variant classes: `Missense_Mutation` 15,861, `Nonsense_Mutation` 3,853, `Frame_Shift_Del` 2,755, `Splice_Site` 1,230, `Frame_Shift_Ins` 1,132, `In_Frame_Del` 771, `5'Flank` 738, `Splice_Region` 725, `In_Frame_Ins` 152, `Translation_Start_Site` 18, `Nonstop_Mutation` 9, `Unknown` 1) are collapsed to a binary sample-by-gene matrix (`23,724` unique mutated `(sample, gene)` pairs; no additional variant-class filtering) before computing pairwise Pearson `phi` and selecting the fixed edge budget `m = 40` strictly positive (`phi > 0`, co-occurrence `>= 1`) co-mutation links per graph (verified every All/Early/Late split across all `8` lineages has `>= 41` strictly positive pairs, avoiding density confounders).

## Exact `F5` Curvature Unit Checks & Baseline `OrgaComplex` 2-Complexes

Exact Topping Def. 1 Balanced Forman (`(len(s4i) + len(s4j)) / (gmax * dmax)`) and exact integer min-cost max-flow Ollivier-Ricci `W_1` (`alpha = 0.5`, computed via `(scale - cost) / scale` with `scale = 2 * lcm(d_u, d_v)`) achieve **`0.00e+00`** max error across all `5/5` canonical graphs: `C_4` BF=`+1.0` (`0.00e+00`), `C_4` ORC=`+0.5` (`0.00e+00`), `5x5 Z^2 torus` BF=`0.0` (`0.00e+00`), `4x4 Z^2 torus` BF=`+0.5` (`0.00e+00`), and `K_4` ORC=`+2/3` (`0.00e+00`). All `8/8` real organ `OrgaComplex` 2-complexes satisfy Hodge boundary exactness `||B1 @ B2||_F == 0.00e+00`.

| Lineage | `n` | `V_LCC` Size | Triangles | `beta_1` | `norm(B1@B2)` | `lambda_2(LCC)` | Mean BF | Mean ORC `W_1` | Neg-ORC Edges |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `NSCLC` (Non Small Cell Lung Cancer) | 2039 | 18 | 27 | `2` | `0.00e+00` | `0.537759` | `-0.015417` | `+0.174479` | 3 |
| `CRC` (Colorectal Carcinoma) | 1225 | 18 | 37 | `0` | `0.00e+00` | `0.747002` | `+0.040714` | `+0.164619` | 1 |
| `HCC` (Liver Hepatocellular Carcinoma) | 1133 | 28 | 5 | `8` | `0.00e+00` | `0.178834` | `-0.130952` | `-0.003542` | 16 |
| `STAD` (Gastric Cancer) | 866 | 19 | 33 | `1` | `0.00e+00` | `0.802380` | `+0.087798` | `+0.180789` | 5 |
| `ESCA` (Esophageal Carcinoma) | 610 | 28 | 2 | `11` | `0.00e+00` | `0.280542` | `-0.376875` | `-0.083646` | 22 |
| `SARC` (Soft Tissue Sarcoma) | 571 | 25 | 6 | `10` | `0.00e+00` | `0.258246` | `-0.348750` | `-0.067500` | 21 |
| `ICC` (Intrahepatic Cholangiocarcinoma) | 555 | 26 | 13 | `4` | `0.00e+00` | `0.163704` | `-0.111786` | `+0.049881` | 17 |
| `PAAD` (Pancreatic Cancer) | 498 | 22 | 20 | `1` | `0.00e+00` | `0.278112` | `-0.112946` | `+0.096071` | 16 |

## Pillar 3 — `Detect` (`in silico` Stage Early `0/I/II` vs Late `III/IV` Topological Regime Shift, `B = 200` Matched Stage-Label Permutations)

Two-sided empirical ranks on `abs(Late - Early)` against `200` exact sample-size-preserving stage-label permutations (`is_control = true`). Null share reports `100 * mean(abs(null_delta)) / abs(obs_delta)`. **`0/24`** tests pass nominal `p <= 0.05` or BH-FDR `q_24 <= 0.05`.

| Lineage | Early / Late `n` | `Delta Mean ORC` (Null Share, Rank, `p`, `q_24`) | `Delta Mean BF` (Null Share, Rank, `p`, `q_24`) | `Delta L_1 Gap` (Null Share, Rank, `p`, `q_24`) |
| :--- | :---: | :--- | :--- | :--- |
| `NSCLC` | 910 / 1045 | `+0.100179` (`59.13%`, r=`41/201`, p=`0.203980`, q24=`0.699360`) | `+0.017894` (`618.10%`, r=`186/201`, p=`0.925373`, q24=`0.940299`) | `+0.139575` (`112.03%`, r=`94/201`, p=`0.467662`, q24=`0.772608`) |
| `CRC` | 347 / 810 | `-0.054327` (`91.91%`, r=`78/201`, p=`0.388060`, q24=`0.772608`) | `-0.098992` (`117.04%`, r=`103/201`, p=`0.512438`, q24=`0.772608`) | `-0.025310` (`1072.23%`, r=`189/201`, p=`0.940299`, q24=`0.940299`) |
| `HCC` | 453 / 508 | `-0.056339` (`109.17%`, r=`94/201`, p=`0.467662`, q24=`0.772608`) | `-0.090298` (`125.50%`, r=`109/201`, p=`0.542289`, q24=`0.772608`) | `+0.166237` (`53.04%`, r=`26/201`, p=`0.129353`, q24=`0.699360`) |
| `STAD` | 191 / 582 | `+0.143115` (`46.02%`, r=`14/201`, p=`0.069652`, q24=`0.699360`) | `+0.153671` (`71.78%`, r=`55/201`, p=`0.273632`, q24=`0.772608`) | `+0.141156` (`113.20%`, r=`92/201`, p=`0.457711`, q24=`0.772608`) |
| `ESCA` | 225 / 340 | `+0.010833` (`523.86%`, r=`178/201`, p=`0.885572`, q24=`0.940299`) | `-0.186458` (`58.56%`, r=`33/201`, p=`0.164179`, q24=`0.699360`) | `-0.033164` (`333.36%`, r=`165/201`, p=`0.820896`, q24=`0.940299`) |
| `SARC` | 117 / 368 | `-0.209583` (`65.92%`, r=`26/201`, p=`0.129353`, q24=`0.699360`) | `-0.281855` (`98.18%`, r=`90/201`, p=`0.447761`, q24=`0.772608`) | `-0.155855` (`133.77%`, r=`110/201`, p=`0.547264`, q24=`0.772608`) |
| `ICC` | 154 / 298 | `-0.102083` (`61.18%`, r=`39/201`, p=`0.194030`, q24=`0.699360`) | `-0.137083` (`86.84%`, r=`73/201`, p=`0.363184`, q24=`0.772608`) | `+0.216933` (`55.84%`, r=`29/201`, p=`0.144279`, q24=`0.699360`) |
| `PAAD` | 241 / 219 | `-0.053472` (`134.96%`, r=`117/201`, p=`0.582090`, q24=`0.776120`) | `-0.081567` (`166.25%`, r=`125/201`, p=`0.621891`, q24=`0.785547`) | `-0.039486` (`650.77%`, r=`186/201`, p=`0.925373`, q24=`0.940299`) |

## Pillar 4A — `Act-Edge` (`k = 3` Ricci-Bottleneck Edge Surgery vs `B = 200` Unique Degree-Sum-Matched 3-Edge Removals)

Fixed-`V_LCC` algebraic connectivity drop `delta_lam2_vlcc = lam2(V_LCC) - lam2_after(V_LCC)` is non-negative by Laplacian Rayleigh monotonicity and immune to leaf-cleavage artifacts (with explicit BFS connectivity checking setting `lam2_after = 0.0` identically on any disconnected subgraph). To prevent mechanical trimming bias (dropping the 3 lowest-ORC edges mechanically lifts the remaining global mean), `delta_surv_orc` measures curvature shift strictly on the `37` **surviving** edges (`mean(ORC_after(e) - ORC_before(e))` over `e not in S`), reported alongside global `delta_global_orc` and both per-metric `q_8` and joint non-mechanical `q_16` (`0/16` pass `q_16 <= 0.05`, min `q_16 = 0.059700`).

| Lineage | Removed `k=3` Edges | `Delta lam2(V_LCC)` vs Null (Share, Rank, `p`, `q_8`, `q_16`) | Non-Mech `Delta Surv ORC` vs Null (Share, Rank, `p`, `q_8`, `q_16`) | Global `Delta ORC` vs Null (Rank, `q_8`) |
| :--- | :--- | :--- | :--- | :--- |
| `NSCLC` | `TP53-KEAP1, KRAS-LRP1B, KRAS-KEAP1` | `+0.320133` vs `+0.055637` (`17.38%`, r=`3/201`, p=`0.014925`, q8=`0.119400`, q16=`0.059700`) | `-0.015916` vs `-0.022504` (`141.39%`, r=`35/201`, p=`0.174129`, q8=`0.199005`, q16=`0.253279`) | `+0.010431` vs `-0.019376` (r=`1/201`, q8=`0.013267`) |
| `CRC` | `RB1-BRCA2, RB1-FAT1, BRCA2-NOTCH1` | `+0.198363` vs `+0.089293` (`45.02%`, r=`16/201`, p=`0.079602`, q8=`0.305141`, q16=`0.181947`) | `-0.040046` vs `-0.018605` (`46.46%`, r=`201/201`, p=`1.000000`, q8=`1.000000`, q16=`1.000000`) | `-0.026751` vs `-0.017026` (r=`184/201`, q8=`0.915423`) |
| `HCC` | `PIK3CA-IDH1, LRP1B-TERT, STK11-NRAS` | `+0.057066` vs `+0.060859` (`106.65%`, r=`58/201`, p=`0.288557`, q8=`0.329779`, q16=`0.329779`) | `+0.005695` vs `-0.019304` (`-338.97%` [matched null moves opposite], r=`12/201`, p=`0.059701`, q8=`0.119402`, q16=`0.181947`) | `+0.033947` vs `-0.010610` (r=`3/201`, q8=`0.023880`) |
| `STAD` | `EGFR-RNF43, NF1-RNF43, PTEN-RNF43` | `+0.802380` vs `+0.245443` (`30.59%`, r=`34/201`, p=`0.169154`, q8=`0.305141`, q16=`0.253279`) | `+0.010062` vs `-0.021684` (`-215.50%` [matched null moves opposite], r=`3/201`, p=`0.014925`, q8=`0.039800`, q16=`0.059700`) | `+0.033730` vs `-0.016439` (r=`2/201`, q8=`0.019900`) |
| `ESCA` | `RB1-PTEN, FBXW7-FAT1, BRAF-PTEN` | `+0.150798` vs `+0.101808` (`67.51%`, r=`46/201`, p=`0.228856`, q8=`0.305141`, q16=`0.281669`) | `+0.009122` vs `-0.020842` (`-228.49%` [matched null moves opposite], r=`15/201`, p=`0.074627`, q8=`0.119403`, q16=`0.181947`) | `+0.040628` vs `-0.007697` (r=`6/201`, q8=`0.034115`) |
| `SARC` | `TP53-NF1, KRAS-TERT, KRAS-FAT1` | `+0.118194` vs `+0.071941` (`60.87%`, r=`30/201`, p=`0.149254`, q8=`0.305141`, q16=`0.253279`) | `+0.062613` vs `+0.001065` (`1.70%`, r=`1/201`, p=`0.004975`, q8=`0.039800`, q16=`0.059700`) | `+0.092275` vs `+0.003470` (r=`1/201`, q8=`0.013267`) |
| `ICC` | `KRAS-RNF43, RB1-NOTCH1, BRCA2-SETD2` | `+0.082814` vs `+0.050642` (`61.15%`, r=`43/201`, p=`0.213930`, q8=`0.305141`, q16=`0.281669`) | `+0.022426` vs `-0.013761` (`-61.36%` [matched null moves opposite], r=`2/201`, p=`0.009950`, q8=`0.039800`, q16=`0.059700`) | `+0.062281` vs `-0.007050` (r=`1/201`, q8=`0.013267`) |
| `PAAD` | `APC-NF1, FBXW7-NFE2L2, NF1-NOTCH1` | `+0.278112` vs `+0.115454` (`41.51%`, r=`75/201`, p=`0.373134`, q8=`0.373134`, q16=`0.398010`) | `+0.007089` vs `-0.004305` (`-60.72%` [matched null moves opposite], r=`20/201`, p=`0.099502`, q8=`0.132669`, q16=`0.199004`) | `+0.030098` vs `-0.001560` (r=`4/201`, q8=`0.026533`) |

## Pillar 4B — `Act-Node` (`k = 3` Ricci-Bridge Driver Gene Removal vs `B = 200` Unique Degree-Sum-Matched 3-Node Removals)

Removing the `3` LCC genes (`deg >= 2`) with most negative mean incident ORC `W_1` vs `200` unique degree-sum-matched 3-node removals from `V_LCC`. **`0/8`** tests survive BH-FDR `q_8 <= 0.05` on either `delta_lam2` or `delta_surv_orc`; degree alone captures **`63.56%` to `101.48%`** of the connectivity drop. Negative matched-null shares on `delta_surv_orc` (`NSCLC`, `STAD`) are explicitly marked `[matched null moves opposite]`.

| Lineage | Removed `k=3` Genes | `Delta lam2(V_LCC minus S)` vs Null (Share, Rank, `p`, `q_8`) | Non-Mech `Delta Surv ORC` vs Null (Share, Rank, `p`, `q_8`) |
| :--- | :--- | :--- | :--- |
| `NSCLC` | `TP53, KRAS, KEAP1` | `+0.537759` vs `+0.351846` (`65.43%`, r=`99/201`, p=`0.492537`, q8=`0.980100`) | `+0.012241` vs `-0.006194` (`-50.60%` [matched null moves opposite], r=`27/201`, p=`0.134328`, q8=`0.268656`) |
| `CRC` | `KMT2D, CTNNB1, RB1` | `+0.747002` vs `+0.536618` (`71.84%`, r=`132/201`, p=`0.656716`, q8=`0.980100`) | `-0.008077` vs `-0.006744` (`83.50%`, r=`108/201`, p=`0.537313`, q8=`0.537313`) |
| `HCC` | `KRAS, KMT2D, NF1` | `+0.178834` vs `+0.123780` (`69.22%`, r=`109/201`, p=`0.542289`, q8=`0.980100`) | `+0.041089` vs `+0.035272` (`85.84%`, r=`84/201`, p=`0.417910`, q8=`0.477611`) |
| `STAD` | `APC, RNF43, IDH1` | `+0.802380` vs `+0.788381` (`98.26%`, r=`197/201`, p=`0.980100`, q8=`0.980100`) | `+0.009280` vs `-0.013437` (`-144.79%` [matched null moves opposite], r=`18/201`, p=`0.089552`, q8=`0.268656`) |
| `ESCA` | `FBXW7, BRAF, PTEN` | `+0.280542` vs `+0.277413` (`98.88%`, r=`197/201`, p=`0.980100`, q8=`0.980100`) | `+0.054333` vs `+0.029177` (`53.70%`, r=`38/201`, p=`0.189055`, q8=`0.302488`) |
| `SARC` | `KRAS, NF1, SETD2` | `+0.217322` vs `+0.220536` (`101.48%`, r=`141/201`, p=`0.701493`, q8=`0.980100`) | `+0.089506` vs `+0.045228` (`50.53%`, r=`8/201`, p=`0.039801`, q8=`0.268656`) |
| `ICC` | `CTNNB1, CDKN2A, BRCA2` | `+0.163704` vs `+0.104054` (`63.56%`, r=`123/201`, p=`0.611940`, q8=`0.980100`) | `+0.049851` vs `+0.032951` (`66.10%`, r=`21/201`, p=`0.104478`, q8=`0.268656`) |
| `PAAD` | `NF1, NOTCH1, BAP1` | `+0.278112` vs `+0.230448` (`82.86%`, r=`149/201`, p=`0.741294`, q8=`0.980100`) | `+0.014171` vs `+0.000634` (`4.47%`, r=`70/201`, p=`0.348259`, q8=`0.464345`) |

## Opposite findings

1. **Pillar 3 Stage Regime Shift is completely null (`0/24`):** Across all `8` solid-tumor lineages (`7,497` patients), fixed-density 30-driver co-mutation topology does not shift significantly between Early (`0/I/II`) and Late (`III/IV`) stage above matched stage-label permutations (smallest nominal `p = 0.069652` in `STAD`, `q_24 = 0.699360`).
2. **Pillar 4B Node-Level Bridge Removal is explained by degree (`0/8` BH-FDR):** Removing `k = 3` negative-ORC bridge genes produces no `delta_lam2` excess over degree-sum-matched random 3-gene removals (matched null captures `63.56%-101.48%`; `SARC` is below null at `101.48%`, rank `141/201`). Only `SARC` reaches nominal `p = 0.039801` on `delta_surv_orc` (`50.53%` null share, `q_8 = 0.268656`, null after BH-FDR); `NSCLC` (`-50.60%` [matched null moves opposite]) and `STAD` (`-144.79%` [matched null moves opposite]) also fail BH-FDR.
3. **Colorectal Carcinoma (`CRC`) is a strong opposite finding in Pillar 4A:** Because `CRC` forms a dense 37-triangle co-mutation complex with only **`1` negative-ORC edge** at baseline, removing its 3 lowest-ORC edges damages positive-curvature cycles and reduces surviving-edge curvature more than any of the `200` degree-matched random removals (`delta_surv_orc = -0.040046` vs null `-0.018605`, rank **`201/201`**, `p = 1.000000`).
4. **Joint non-mechanical `q_16` (`0/16` pass) & mechanical trimming in `delta_global_orc` (`13-21`):** `7/8` lineages pass `q_8 <= 0.05` on `delta_global_orc`, but once the mechanical removal of the 3 lowest values is stripped out (`delta_surv_orc`), `3/8` lineages (`SARC`, `ICC`, `STAD`) pass single-metric BH-FDR `q_8 <= 0.05`, and under the joint non-mechanical Pillar 4A BH-FDR family `bh_q16_nonmech` (`8 delta_lam2 + 8 delta_surv_orc = 16` tests), **`0/16`** tests pass `q_16 <= 0.05` (minimum `q_16 = 0.059700 > 0.05`). On `delta_lam2`, `0/8` pass BH-FDR (`NSCLC` is a single-lineage nominal lead at `p = 0.014925`, `q_8 = 0.119400`, `q_16 = 0.059700`).

## Exploratory Scope & Limitations

This analysis is strictly **Exploratory** computational graph-topology research on a targeted clinical-sequencing panel (`pan_origimed_2020`, `30` canonical drivers, binary sample-level co-mutation presence/absence). Removing co-mutation edges or gene vertices is an abstract *in silico* structural perturbation of a statistical co-occurrence complex, not a biological, causal, pharmacological, or therapeutic intervention. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made.

## Corrections after review

Round REV-2026-12-08-07 read the embedded 178-line verifier (json, csv, math, urllib: cBioPortal GET and one mutations fetch POST; hash matches) and ran it: PASS (live pan_origimed_2020 = 10194 samples, NSCLC 2039, top-8 lineages 7497, TP53 mutated 5843; 667/667 primary rows; 64/64 ranks recomputed from the PSV; 13467 rows). Reading: 0 of 24 stage tests and 0 of 8 driver-removal tests pass BH-FDR, and the matched stage-label permutations capture 46% to 1072% of the observed shifts: a negative result, stated as such. The package says zero clinical claims; the words 'act in silico' and 'counterfactual' describe graph edits on a mutation network, not a model of treatment.
