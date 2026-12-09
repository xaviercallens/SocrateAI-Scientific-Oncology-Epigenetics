Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked). Simulated synthetic power and Type-I preflight only — ZERO human cohort outcomes evaluated.
> **Feedback read:** REV-2026-12-09-10 (10-1..10-5) — changed: committed Phase-2 OrgaSim-Topo prospective protocol specification (SHA-256 22cc2dcc6698fb62) across 3 untouched cBioPortal studies (bll_target_gdc n=989, coadread_dfci_2016 n=619, ccrcc_sjuh_2023 n=943) with plain baselines (UnweightedEdgeBetweenness, ExprDissim_Cut, Scalar_Laplacian, Binary_NoTopo) as the primary null (10-1), 50/50 split counterfactual rule disclosing D232's full-graph top-3 selection (10-2), LL-16 matched random 30-gene panels flagging share >= 50.0% (10-4), and B=200 simulated power/Type-I calibration with zero human outcomes evaluated (10-3); not changed: zero GeoMx spatial-curvature cohort added (05-3/06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4/06-4; 65 modules on origin/main after D225), and zero mechanistic citation of the unrun #316 blend test (06-4)

In simulated n=600-1000 cohorts (B=200), 50/50-split ORC minus UnweightedEdgeBetweenness holds null Type-I <= 0.030 (vs 1.000 unsplit random-null pass) and reaches 0.915 power at n=1,000. O(4) Sheaf minus Scalar hits >= 0.970 power at n >= 600, with zero human outcomes evaluated.

# Loop D234 Facts — Prospective Phase-2 Protocol Proposal & Simulated Power/Type-I Preflight for `OrgaSim-Topo` (`NOT RUN ON HUMAN COHORTS`, `ext/D234`)

## Rule commit seen: `f188cb07fba13641f8293075f5fe76c0cf240fb4`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `sim/comutation_topology.py`
- `sim/vendor_orgacell/spatial_pipeline_spec.py`
- `results/ext_d219_preregistration_geo_epic_n400_enhancer_01_2.json`
- `results/ext_d230_orgasim_topo_cll_broad_2022_hodge_ricci_sheaf_flow.json`
- `results/ext_d231_orgasim_topo_difg_glass_longitudinal_regime_shift.json`
- `results/ext_d232_orgasim_topo_crc_sysucc_2022_counterfactual_conformal.json`
- `results/ext_d233_orgasim_topo_metmap500_fgw_ot_conformal_xenograft.json`

## Search record

### 1. Zero Human Outcomes Evaluated & Live Metadata-Only Check of 3 Fresh Phase-2 Cohorts (`10-3`)
- **Strict Zero-Outcome Boundary:** This package is a prospective protocol proposal awaiting owner promotion into `protocol/` (`human_outcomes_evaluated = 0`, `expression_rows_downloaded = 0`, `mutation_rows_downloaded = 0`, `clinical_rows_downloaded = 0`).
- **Live cBioPortal Metadata Only (`0` Prior Mentions on `origin/main`):**
  - `bll_target_gdc` (`B-Lymphoblastic Leukemia/Lymphoma (TARGET GDC, 2025)`): `allSampleCount = 989`, `sequencedSampleCount = 739`, `cnaSampleCount = 294`, `origin/main` hits = `0`, modalities = `P1_P2_P3_multiomic`.
  - `coadread_dfci_2016` (`Colorectal Adenocarcinoma (DFCI, Cell Reports 2016)`): `allSampleCount = 619`, `sequencedSampleCount = 619`, `cnaSampleCount = 0`, `origin/main` hits = `0`, modalities = `P1_P3_mutation_coalteration`.
  - `ccrcc_sjuh_2023` (`Renal Cell Carcinoma (St. James, Clin Cancer Res 2023)`): `allSampleCount = 943`, `sequencedSampleCount = 943`, `cnaSampleCount = 0`, `origin/main` hits = `0`, modalities = `P1_P3_mutation_coalteration`.
- **Exact `F5` Unit Checks & PSV Accounting (`24-1`, `24-2`):** `C_4` BF=`1.0`, `C_4` ORC=`0.5`, `4x4` torus BF=`0.5`, `5x5` torus BF=`0.0`, `K_4` ORC=`0.666667` (`max_abs_error = 1.11e-16`). `ext_d234_orgasim_topo_phase2_baseline_null_split_prereg_summary.psv` holds `4317` rows (`117` primary `is_control == false`, `4200` simulated null draws `is_control == true` across `21` series x `B = 200`, `0` duplicate keys, `library_warnings_captured = 0`).

### 2. Prospective Phase-2 Protocol Specification (`phase2_protocol_spec`, SHA-256 `22cc2dcc6698fb62`)
- **Test P1 (`10-2` Retrospective Disclosure of `D232` & Phase-2 `50/50` Split Rule):** `D232` built an unweighted 30-gene `MI-k5` co-alteration graph on all patients per stratum, ranked edges ascending by `(ORC, BF, edge)`, and deleted the top `k = 3` most negatively ORC-curved edges on the same unsplit graph (`4/4` `delta_lam2` vs matched random, `0/8` surviving-edge `delta_surv_orc`). Phase-2 replaces this with a deterministic `50/50` patient split (`Half A` selection by sorted `PATIENT_ID` even index, `Half B` evaluation by odd index), builds weighted graph `G_A` and `G_B`, selects top `k = 3` most negatively weighted-ORC edges (`R_ORC`) and top `k = 3` highest unweighted-edge-betweenness edges (`R_EB`) strictly on `Half A`, evaluates `delta_lam2` and `delta_surv_orc` strictly on `Half B`, and defines the **PRIMARY TEST (`10-1`)** as `Delta_ORC_vs_UnweightedBetweenness = delta_lam2(ORC_HalfA -> HalfB) - delta_lam2(UnweightedEdgeBetweenness_HalfA -> HalfB)` (equivalently `Drop_ORC - Drop_EB > 0`, tested by `Half B` patient bootstrap, alongside secondary `B = 200` degree-sum-matched random edge nulls on `Half B`).
- **Test P2 (`10-1` + `10-4` Boundary, Sheaf, & Matched Random Panel):** Primary comparisons directly on the same data: (P2a) `RicciFlow_Cut - ExprDissim_Cut` (top-`20%` boundary recall and Fiedler ARI); (P2b) `O(d)_Sheaf - Scalar_Laplacian` (`E_lap - E_sheaf` and `K=3` contrast on `Half B` using `Half A` Procrustes `O(d)` maps); (P2c) `LL-16` curated `30`-gene panel vs `B = 200` expression-matched (or alteration-frequency-matched) random `30`-gene panels across quantile bins, reporting `p_emp` and `#335` `matched_null_share_pct` (flagged when `>= 50.0%`).
- **Test P3 (`10-1` + `24-4` Conformal Topology Delta):** Primary test is `Delta_matched_W_over_Marg = W/Marg(Topo) - W/Marg(Binary_NoTopo)` at exact matched `cov = 0.900` (`matched_width / matched_width(C0)`), requiring paired fold/bootstrap 95% CI strictly `< 0` (`CI_hi < 0`) and joint `Winkler(Topo) < Winkler(Binary_NoTopo)`.

### 3. Simulated Calibration & Power Preflight (`B = 200` Synthetic Draws per Cell, `is_simulated = true`)

| Synthetic Regime | `n` (`Half A / B`) | Primary Contrast (`Mean +/- SD`) | Null Type-I / Power (`p <= 0.05`) | Unsplit Inflation / `MDE_80` | Status |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `R0_Null_Baseline_Only` (`ctrl`) | `300` (`150/150`) | `Drop_ORC-EB +0.0012` (`0.0119`) | Type-I `0.045` | Unsplit rnd `1.000` | `CALIBRATED_NULL` |
| `R0_Null_Baseline_Only` (`ctrl`) | `600` (`300/300`) | `Drop_ORC-EB -0.0002` (`0.0050`) | Type-I `0.030` | Unsplit rnd `1.000` | `CALIBRATED_NULL` |
| `R0_Null_Baseline_Only` (`ctrl`) | `1000` (`500/500`) | `Drop_ORC-EB -0.0001` (`0.0034`) | Type-I `0.020` | Unsplit rnd `1.000` | `CALIBRATED_NULL` |
| `R1_Planted_Weighted_Bridge` | `300` (`150/150`) | `Drop_ORC-EB +0.0302` (`0.0339`) | Power `0.605` (Unw `0.620`) | `MDE_80=+0.0844` | `UNDERPOWERED` |
| `R1_Planted_Weighted_Bridge` | `600` (`300/300`) | `Drop_ORC-EB +0.0314` (`0.0222`) | Power `0.740` (Unw `0.570`) | `MDE_80=+0.0552` | `UNDERPOWERED` |
| `R1_Planted_Weighted_Bridge` | `1000` (`500/500`) | `Drop_ORC-EB +0.0294` (`0.0134`) | Power `0.915` (Unw `0.665`) | `MDE_80=+0.0332` | `REGISTRABLE` |
| `R0_Isotropic_Stalk` (`ctrl`) | `300` (`150/150`) | `E_lap-E_shf -0.0934` (`0.0203`) | Type-I `0.000` | `NA` | `CALIBRATED_NULL` |
| `R0_Isotropic_Stalk` (`ctrl`) | `600` (`300/300`) | `E_lap-E_shf -0.0447` (`0.0091`) | Type-I `0.000` | `NA` | `CALIBRATED_NULL` |
| `R0_Isotropic_Stalk` (`ctrl`) | `1000` (`500/500`) | `E_lap-E_shf -0.0270` (`0.0053`) | Type-I `0.000` | `NA` | `CALIBRATED_NULL` |
| `R2_Planted_Heterophilic_Od_Sheaf` | `300` (`150/150`) | `E_lap-E_shf -0.0017` (`0.0233`) | Power `0.095` | `MDE_80=+0.0421` | `UNDERPOWERED` |
| `R2_Planted_Heterophilic_Od_Sheaf` | `600` (`300/300`) | `E_lap-E_shf +0.0502` (`0.0160`) | Power `0.970` | `MDE_80=+0.0304` | `REGISTRABLE` |
| `R2_Planted_Heterophilic_Od_Sheaf` | `1000` (`500/500`) | `E_lap-E_shf +0.0697` (`0.0097`) | Power `1.000` | `MDE_80=+0.0238` | `REGISTRABLE` |
| `R0_Conformal_Null` (`ctrl`) | `300` (`5`-fold) | `dW/M +0.0046` (`0.0167`) | Type-I `0.060` | `MDE_80=-0.0415` | `CALIBRATED_NULL` |
| `R0_Conformal_Null` (`ctrl`) | `600` (`5`-fold) | `dW/M +0.0015` (`0.0088`) | Type-I `0.035` | `MDE_80=-0.0219` | `CALIBRATED_NULL` |
| `R0_Conformal_Null` (`ctrl`) | `1000` (`5`-fold) | `dW/M +0.0013` (`0.0065`) | Type-I `0.040` | `MDE_80=-0.0163` | `CALIBRATED_NULL` |
| `R3_Planted_Topo_Conformal` | `300` (`5`-fold) | `dW/M -0.1334` (`0.0397`) | Power `0.925` | `MDE_80=-0.0987` | `REGISTRABLE` |
| `R3_Planted_Topo_Conformal` | `600` (`5`-fold) | `dW/M -0.1349` (`0.0234`) | Power `1.000` | `MDE_80=-0.0581` | `REGISTRABLE` |
| `R3_Planted_Topo_Conformal` | `1000` (`5`-fold) | `dW/M -0.1364` (`0.0199`) | Power `1.000` | `MDE_80=-0.0494` | `REGISTRABLE` |

- **Exploratory Multiplicity & Synthetic Boundary (`06-3`):** All synthetic power/Type-I checks are exploratory design simulations reporting uncorrected single-regime empirical rates (`0` multiplicity claim on unrun cohorts; `B = 200` draws give standard binomial SE `0.015` around `alpha = 0.05`, while prospective cohort testing specifies BH-FDR `q <= 0.05`).

## Opposite findings

1. **Moderate-n Split Power Deficit (`n <= 600` in `R1`) & Unsplit Random-Null Circularity (`R0`):** In `R0_Null_Baseline_Only`, comparing unsplit `ORC` against degree-sum-matched random edges passes `1.000` (`n=300`), `1.000` (`n=600`), and `1.000` (`n=1000`) by bridge-selection circularity, whereas `50/50` split `ORC - UnweightedEdgeBetweenness` on `Half B` holds Type-I at `0.045`, `0.030`, and `0.020` (`R0` weighted edge-drop difference `-0.0002`). Conversely, benchmarking directly against `UnweightedEdgeBetweenness` reduces `R1_Planted_Weighted_Bridge` power below `0.80` at moderate sample sizes (`0.605` at `n=300`, `0.740` at `n=600`), reaching `REGISTRABLE` only around `n = 1,000` (`0.915`, unweighted binary contrast `0.620`/`0.570`/`0.665`).
2. **`O(4)` Procrustes Sheaf & Small-`n` Conformal Calibration Degrade at `n = 300`:** Fitting `4x4` orthogonal restriction maps on `Half A` (`n/2 = 150`) overfits noise (`R2` power `0.095` at `n=300`, becoming `REGISTRABLE` only for `n >= 600` at `0.970` and `1.000`), while `R0_Conformal_Null` at `n = 300` (`n_cal = 60/fold`) shows slight finite-sample quantile jitter (`type1 = 0.060` vs `0.035` at `n=600`).
3. **Modest Conformal Topology Deltas (`~0.016`) Lie Below `MDE_80` Even at `n = 1,000`:** In `R0_Conformal_Null`, `MDE_80` for `Delta_matched_W_over_Marg` is `-0.0219` at `n=600` (and `-0.0163` at `n=1000`), indicating that small gains like `D232`'s `-0.0158` would sit under `0.80` power unless module interactions add substantial nonlinear signal as in `R3` (`dW/M = -0.1349`, `power = 1.000`).
4. **Specified `P2a`/`P2c` Boundaries & Target Cohort Size Constraints:** `P2a` (`RicciFlow_Cut - ExprDissim_Cut`) and `P2c` (`LL-16` matched random `30`-gene panel share) are specified in the prospective protocol without separate synthetic power curves, only `bll_target_gdc` (`1/3`) supplies RNA-seq for `P2`, and `coadread_dfci_2016` (`619`) plus `bll_target_gdc` (`739`) fall below `n = 1,000` (so `P1` should be run unstratified across patients or explicitly flagged underpowered on smaller strata).

## Exploratory

All outputs in `ext_d234_orgasim_topo_phase2_baseline_null_split_prereg.json`, `ext_d234_orgasim_topo_phase2_baseline_null_split_prereg_summary.psv`, and `ext_d234_orgasim_topo_phase2_baseline_null_split_prereg_facts.md` are `not human-checked` prospective design and synthetic simulation artifacts (`cpu_only`, `is_simulated_preflight = true`, `human_outcomes_evaluated = 0`, runtime `253.70s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims, zero NHANES data, zero human outcome peeking, zero Lean #66 modules, zero new GeoMx packages, and zero edits outside `ext_d234_orgasim_topo_phase2_baseline_null_split_prereg_*`. Verifier receipts: live `VERIFIER: PASS (live_cbioportal_meta_3studies; f5=0.00e+00; psv=4317; prim=117; ctrl_series=21; diff=4.94e-11)`; offline `VERIFIER: PASS (offline_verified; f5=0.00e+00; psv=4317; prim=117; ctrl_series=21; diff=4.94e-11)`.

## Corrections after review

Round `REV-2026-12-09-11`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal: `bll_target_gdc` has `989` samples, `739` of them sequenced; `coadread_dfci_2016` has `619`; `ccrcc_sjuh_2023` has `943`.
- **What this is.** A proposal and a simulated preflight. No outcome was read on these cohorts. The simulation shows what round `REV-2026-12-09-10` suspected of `D232`: choosing the edges and testing them on the same graph passes a random-edge null every time (Type I `1.000`), while a 50/50 split holds it at `<= 0.030`. That is the useful finding of the package.
- **Not yet registered.** A protocol becomes registered only when the owner places it under `protocol/`. Until then, none of the three cohorts may be read for these outcomes.
- **Not re-run:** the simulations.
