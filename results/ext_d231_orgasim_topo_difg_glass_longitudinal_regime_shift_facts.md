Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-09 (09-1, carrying 08-1, 07-1, 06-1..06-5, 05-1..05-5) — changed: computed live difg_glass longitudinal primary-to-first-recurrence regime shifts (145 RNA-seq paired patients: 104 IDHwt, 34 IDHmut; 274 WES+CNA paired patients: 142 IDHwt, 97 IDHmut) with 0/24 tests passing joint BH-FDR q_24 <= 0.05 against B = 200 exact within-patient sign-flip permutations (0 new GeoMx spatial-curvature cohorts per 05-3/06-2; 0 new EPIC methylation cohorts per 06-1, noting D226 AML GSE190931 passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %; 0 new Lean #66 modules per 05-4/06-4 with 65 modules on origin/main after D225; all rankings and the 1/201 = 0.004975 floor explicitly labeled exploratory per 06-3; zero mechanistic citation of the unrun #316 blend test per 06-4); not changed: Retained paired patient exchangeability, exact B1@B2 == 0 Hodge, W1 Ollivier-Ricci, Balanced Forman, O(d) Procrustes sheaf, and Baptista curvature-entropy definitions because origin/main invariants remain unchanged.

Across 145 RNA-paired and 274 WES+CNA-paired difg_glass longitudinal patients, 0/24 regime-shift tests pass joint BH-FDR q_24 <= 0.05. RNA co-expression is 0/12 nominal while WES+CNA IDHwt ORC (-0.0539, p=0.0050) is an unconfirmed lead.

# Loop D231 Facts — OrgaSim-Topo Pillar 3 Longitudinal Primary-to-Recurrence Topological Regime-Shift Detection on Live `difg_glass` (`n = 145` RNA-Paired, `n = 274` WES+CNA-Paired Patients) (`ext/D231`)

## Feedback Addressed & Compliance Disclosures (`09-1`, `08-1`, `07-1`, `06-1`..`06-5`, `05-1`..`05-5`)

- **`05-1` / `03-1` (Opening Two Short Sentences):** Sentence 1 has `18` words, Sentence 2 has `15` words (`33` words total `<= 45`, `2` sentences, `0` semicolons).
- **`05-3` / `06-2` (Spatial Curvature Line Stopped):** `0` new GeoMx spatial-curvature cohorts or packages added.
- **`06-1` (Methylation Line):** `0` third EPIC methylation cohort added; `D226` paediatric AML `GSE190931` "passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %".
- **`05-4` / `06-4` (Lean Line & Unrun `#316` Blend):** `0` Lean `#66` modules added (`65` modules on `origin/main` after `D225`); unrun `#316` blend test is never cited as mechanistic support (at most distant analogy).
- **`06-3` (Exploratory Rankings & Permutation Floor):** All `24` detector rankings and the `2/24` tests at the `1/201 = 0.004975` permutation floor are strictly **exploratory** (rankings are not formal superiority tests).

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

- Verified `0` prior hits for `difg_glass` on `origin/main`; queried live cBioPortal `/studies/difg_glass` (`allSampleCount = 693`, `329` unique patients ALL with `>= 2` samples, `difg_glass_tpm = 355`, `difg_glass_sequenced = 629`, `difg_glass_cna = 629`), paginated `clinicalDataType=SAMPLE` (`15654` rows, `pageSize=10000`) and `clinicalDataType=PATIENT` (`2237` rows, `pageSize=10000`).
- **Strictly Paired Longitudinal Patients (`0` duplicate patient sampling, `1` `Tumor Primary` + `1` `First Recurrence` per patient):** RNA-seq TPM yields `145` paired patients (`104` `IDHwt`, `34` `IDHmut`, `7` missing `IDH_STATUS`, `0` `IDHwt<->IDHmut` switches); WES+CNA (`difg_glass_cnaseq`) yields `274` paired patients (`142` `IDHwt`, `97` `IDHmut`, `35` missing `IDH_STATUS`, `0` switches), with `121` patients paired in both modalities.
- **30-Gene Canonical Glioma Panel:** Verified `30/30` genes in `difg_glass_rna_seq_mrna` (`10650` complete values, transformed via `log2(TPM + 1)`), `30/30` in `difg_glass_mutations` (`1676` total calls), and `28/30` carrying non-zero high-level `|CNA| >= 2` calls in `difg_glass_cna` (`784` calls; `IDH1` and `MLH1` are diploid `0` everywhere). MMR hypermutation genes show recurrence increases across paired WES+CNA samples (`MSH2`: `1->8`, `MSH6`: `1->17`, `MLH1`: `3->14`).
- **PSV Filter & Exact Invariants (`24-1`, `24-2`, `F5`):** `ext_d231_orgasim_topo_difg_glass_longitudinal_regime_shift_summary.psv` stores `5210` rows (`410` primary `is_control == false`, `4800` within-patient sign-flip permutation draws `is_control == true` across `24` series x `B = 200`, `0` duplicate primary keys, `0` library warnings). Exact `F5` checks pass (`C_4` `BF` `0.00e+00`, `ORC` `0.00e+00`, `K_4` `ORC` `0.00e+00`, `4x4`/`5x5` torus `BF` `0.00e+00`/`0.00e+00`), and ALL `12` primary `TP`/`R1` `k = 6` graphs satisfy non-planarity (`|E| >= 109 > 84`) and exact Hodge `max(|B1 @ B2|) == 0`.

## 1. Pillar 3 (`Detect in silico`) Longitudinal Regime-Shift Results (`R1 - TP`, `B = 200` Paired Patient Sign-Flip Nulls)

- **Multiplicity Summary (`m = 24` Joint Family & `m = 12` Within-Modality):** Joint BH-FDR (`q_24 <= 0.05`) passes in **`0/24`** tests (`0/12` RNA-seq `q_12`, `2/12` WES+CNA `q_12`, `2/24` on the `1/201 = 0.004975` floor). Scalar vs Sheaf `d_lap` vs `d_shf` shifts (`Pooled` RNA `-0.062128` vs `-0.044329`; `IDHwt` WES+CNA `-0.198993` vs `-0.186780`) confirm `O(8)` Sheaf tracks Scalar closely. At nominal `p <= 0.05`, **`0/12`** RNA-seq tests and **`4/12`** WES+CNA tests are nominally flagged, leaving `IDHwt` somatic co-alteration `d_orc = -0.053886` (`p = 0.004975`, `q_12 = 0.029851`, `q_24 = 0.059701`, `|abs|` null share `24.90%`) strictly as an **exploratory nominal lead**.
- **Auxiliary Patient-Level Paired Weighted RNA Topology (`n = 145`):** On the pooled `k = 6` backbone using within-sample rank weights (`D155` formula), paired `R1 - TP` shifts are null (`H_net` mean `0.000114`, `t = 0.316`; `wFRC` mean `-0.027953`, `t = -1.061`; `wBF` mean `0.002168`, `t = 0.814`).

| Modality | Stratum | Detector | `Obs (R1-TP)` | Null Mean | Null SD | `null/obs` | `|null|/|obs|` | Rank (`/201`) | `p_emp` | `q_12` | `q_24` |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `rna` | `Pooled` | `d_orc` | `0.008941` | `-0.000707` | `0.011291` | `-7.91%` | `104.39%` | `91/201` | `0.452736` | `0.791045` | `0.703151` |
| `rna` | `Pooled` | `d_bf` | `0.038660` | `-0.003184` | `0.053747` | `-8.24%` | `110.12%` | `96/201` | `0.477612` | `0.791045` | `0.703151` |
| `rna` | `Pooled` | `d_shf` | `-0.044329` | `-0.003267` | `0.033384` | `7.37%` | `61.15%` | `40/201` | `0.199005` | `0.791045` | `0.597015` |
| `rna` | `Pooled` | `d_bap` | `0.008464` | `-0.000724` | `0.011139` | `-8.56%` | `108.90%` | `96/201` | `0.477612` | `0.791045` | `0.703151` |
| `rna` | `IDHwt` | `d_orc` | `-0.007806` | `-0.000567` | `0.013071` | `7.26%` | `129.42%` | `106/201` | `0.527363` | `0.791045` | `0.703151` |
| `rna` | `IDHwt` | `d_bf` | `-0.048515` | `-0.002699` | `0.053999` | `5.56%` | `91.38%` | `80/201` | `0.398010` | `0.791045` | `0.703151` |
| `rna` | `IDHwt` | `d_shf` | `-0.041077` | `-0.001514` | `0.045018` | `3.69%` | `88.81%` | `76/201` | `0.378109` | `0.791045` | `0.703151` |
| `rna` | `IDHwt` | `d_bap` | `-0.009591` | `-0.000554` | `0.012986` | `5.78%` | `104.53%` | `81/201` | `0.402985` | `0.791045` | `0.703151` |
| `rna` | `IDHmut` | `d_orc` | `-0.006331` | `-0.001946` | `0.022783` | `30.74%` | `288.85%` | `162/201` | `0.805970` | `0.879240` | `0.841012` |
| `rna` | `IDHmut` | `d_bf` | `-0.020277` | `-0.007156` | `0.082405` | `35.29%` | `322.23%` | `155/201` | `0.771144` | `0.879240` | `0.841012` |
| `rna` | `IDHmut` | `d_shf` | `0.003311` | `0.001131` | `0.042683` | `34.15%` | `1041.28%` | `189/201` | `0.940299` | `0.940299` | `0.940299` |
| `rna` | `IDHmut` | `d_bap` | `-0.007072` | `-0.001985` | `0.023180` | `28.06%` | `262.98%` | `154/201` | `0.766169` | `0.879240` | `0.841012` |
| `coalt` | `Pooled` | `d_orc` | `-0.005789` | `0.001108` | `0.015467` | `-19.15%` | `212.53%` | `144/201` | `0.716418` | `0.716418` | `0.841012` |
| `coalt` | `Pooled` | `d_bf` | `-0.147686` | `-0.008358` | `0.060959` | `5.66%` | `32.68%` | `6/201` | `0.029851` | `0.119403` | `0.238806` |
| `coalt` | `Pooled` | `d_shf` | `-0.230790` | `-0.002329` | `0.117863` | `1.01%` | `41.37%` | `12/201` | `0.059701` | `0.143284` | `0.286567` |
| `coalt` | `Pooled` | `d_bap` | `-0.007772` | `0.001012` | `0.014835` | `-13.02%` | `151.38%` | `121/201` | `0.601990` | `0.656716` | `0.760408` |
| `coalt` | `IDHwt` | `d_orc` | `-0.053886` | `-0.001392` | `0.016825` | `2.58%` | `24.90%` | `1/201` | `0.004975` | `0.029851` | `0.059701` |
| `coalt` | `IDHwt` | `d_bf` | `-0.099700` | `-0.003937` | `0.094506` | `3.95%` | `72.78%` | `59/201` | `0.293532` | `0.440299` | `0.703151` |
| `coalt` | `IDHwt` | `d_shf` | `-0.186780` | `-0.005292` | `0.085964` | `2.83%` | `35.28%` | `8/201` | `0.039801` | `0.119403` | `0.238806` |
| `coalt` | `IDHwt` | `d_bap` | `-0.053871` | `-0.001345` | `0.016708` | `2.50%` | `24.76%` | `1/201` | `0.004975` | `0.029851` | `0.059701` |
| `coalt` | `IDHmut` | `d_orc` | `-0.035425` | `0.001460` | `0.027346` | `-4.12%` | `61.77%` | `34/201` | `0.169154` | `0.307036` | `0.597015` |
| `coalt` | `IDHmut` | `d_bf` | `-0.128810` | `0.007689` | `0.138000` | `-5.97%` | `85.82%` | `68/201` | `0.338308` | `0.451078` | `0.703151` |
| `coalt` | `IDHmut` | `d_shf` | `0.066532` | `0.004798` | `0.107386` | `7.21%` | `127.99%` | `103/201` | `0.512438` | `0.614925` | `0.703151` |
| `coalt` | `IDHmut` | `d_bap` | `-0.034703` | `0.001426` | `0.027667` | `-4.11%` | `63.74%` | `36/201` | `0.179104` | `0.307036` | `0.597015` |

## Opposite findings

1. **Bulk RNA-Seq 30-Gene Pathway Co-Expression Topology Shows ZERO Regime Shift Between Primary and First Recurrence (`0/12` nominal `p <= 0.05`, `0/12` `q_12 <= 0.05`):** Across `Pooled` (`n = 145`), `IDHwt` (`n = 104`), and `IDHmut` (`n = 34`), matched within-patient sign-flip permutations capture `61.15%` to `1041.28%` `|abs|` null share, consistent with bulk pathway co-expression homeostasis.
2. **`IDHmut` Is the Worst / Opposite-Sign Stratum Across Both Modalities (`0/8` nominal `p <= 0.05`, Sheaf Frustration Flips Positive):** Unlike `IDHwt` (`d_shf = -0.041077` RNA, `-0.186780` WES+CNA), `IDHmut` sheaf frustration moves positive in both RNA (`0.003311`, `p = 0.940299`, `|abs|` null share `1041.28%`) and WES+CNA (`0.066532`, `p = 0.512438`, `|abs|` null share `127.99%`), while `IDHwt` RNA `d_orc` (`-0.007806`) flips negative opposite to `Pooled` RNA `d_orc` (`0.008941`).
3. **Zero Tests Clear Joint BH-FDR Under Exact Patient-Level Exchangeability (`0/24` `q_24 <= 0.05`):** Although `IDHwt` WES+CNA `d_orc` (`p = 0.004975`) and `d_bap` (`p = 0.004975`) reach `q_12 = 0.029851` within WES+CNA alone (`2/12`), both fail joint `q_24 <= 0.05` (`q_24 = 0.059701`) and share closely coupled variation because `H_vn` shifts by only `-0.000015`.

## Exploratory

- Strictly exploratory computational oncology graph-topology research (`not human-checked`; single cohort `difg_glass`, pure NumPy + stdlib, `PYTHONHASHSEED=0`, fixed seed `20261209`, `0` library warnings). Embedded `111`-line verifier (`SHA-256 f867adf0c46d9598c2095565fdd2cac6854843b55bbca4b5c7d5d8c25cfb80e0`) passed live (`VERIFIER: PASS (live_cbioportal_difg_glass; f5=0.00e+00; prim=410; ctrl=24x200; bh_q24_pass=0/24; diff=4.68e-08)`) and `--offline` (`VERIFIER: PASS (offline_verified; f5=0.00e+00; prim=410; ctrl=24x200; bh_q24_pass=0/24; diff=4.68e-08)`).

## Corrections after review

Round `REV-2026-12-09-10`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal: `difg_glass` `allSampleCount = 693` and `329` patients.
- **Recomputed, correct.** Benjamini-Hochberg over the 24 `p_emp` of the table gives the printed `q_24` to within `1e-5`. `0/24` pass.
- **Honest reading.** This is a null: no topological regime shift between primary and first recurrence is shown, in RNA or in mutations plus copy number. The IDH-wild-type WES+CNA curvature row (`p = 0.005`, `q_24 = 0.060`) is one of 24 tests and is not a lead until it is tested on another longitudinal cohort. The within-patient sign-flip null is the right null for paired data.
- **Not re-run:** the curvature computations, the pairing of samples and the 200 sign flips.
