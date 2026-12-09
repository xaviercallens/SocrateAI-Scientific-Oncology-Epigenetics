Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-09 (09-1, carrying REV-2026-12-09-08: 08-1; REV-2026-12-09-07: 07-1; REV-2026-12-09-06: 06-1..06-5; REV-2026-12-09-05: 05-1..05-5) — changed: D232 Act-Edge clears q_16 <= 0.05 in 4/4 strata for delta_lam2 (p_emp = 0.00498..0.00995, floor 1/201 = 0.004975) and CoAlteration_Topo_Features reaches cov=0.900 matched W/Marg = 0.4177 (vs DriverCount_Baseline 0.4911, DriverBinary_NoTopo 0.4336) using C0 cov=0.900 width denominator; not changed: zero GeoMx spatial-curvature package added (05-3, 06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4, 06-4; 65 modules on origin/main after D225), all rankings/permutation-floor hits are labelled exploratory (06-3), and the unrun #316 blend test is never cited as mechanistic support (06-4).

Exploratory crc_sysucc_2022 (n=1015) Act-Edge counterfactuals pass q_16 <= 0.05 in 4/4 strata for connectivity drop (4/17 tests on 1/201 floor, unrankable). Matched 0.900-coverage TMB conformal W/Marg reaches 0.4177 vs 0.4911 count baseline.

# Loop D232 Facts — Exploratory OrgaSim-Topo Pillar 4 In Silico Driver/Edge Counterfactuals & Matched-Coverage Conformal Uncertainty on Live `crc_sysucc_2022` (`n = 1015`, `ext/D232`)

## Rule commit seen: `a1f25493ffe3c34d5957dd5b940262c64787d7a4`
- `origin/main` merge commit `a1f2549` (65 Lean modules on `origin/main` after `D225`).

## Files opened
- `INSTRUCTIONS.md`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `sim/comutation_topology.py`
- `sim/vendor_orgacell/spatial_pipeline_spec.py`
- `results/ext_d134_real_spatial_conformal_overcover_audit.json`
- `results/ext_d154_spatial_discrete_ricci_a2_ipr_breast.json`
- `results/ext_d220_orgagemma_v4_external_line_closure_01_3.json`
- `results/ext_d226_geo_epic_enhancer_methylation_registered_run.json`
- `results/ext_d227_spatial_geomx_oral_gse324769_intratissue_xy.json`
- `results/ext_d228_orgagemma_v5_karpathy_autoresearch_21_hypotheses.json`
- `results/review-feedback/FEEDBACK-REV-2026-12-06-01.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-06-02.md`

## Search record

### 1. Live `crc_sysucc_2022` Provenance, API Pagination (`15-3`, `13-24`) & Exact `F5` / `B1 @ B2 == 0` Invariants
- **Zero Overlap & Live API Scope (`15-3`, `13-24`, `23-3`):** Checked `origin/main` via `git grep -i crc_sysucc_2022` (`0` hits; 0 overlap with TCGA, MSK-MET, OrigiMed, `D204`, `D220`, or `#285`). Live cBioPortal study `crc_sysucc_2022` reports `allSampleCount = 1015`, `crc_sysucc_2022_sequenced = 1015`, and `crc_sysucc_2022_cna = 1015` (`SAMPLE_COUNT == 1` for every patient: `1015` unique patients). Paginated clinical endpoints (`User-Agent: Python-urllib/3.11`, `pageSize=10000`) fetched `clinicalDataType=PATIENT` (`1` page, `9637` rows, `truncated=False`) and `clinicalDataType=SAMPLE` (`2` pages, `17477` rows, `truncated=False`). Exact live counts: `METASTASIS_AT_DIAGNOSIS` `252` Yes / `763` No, `MSI_STATUS` `76` MSI / `939` MSS, `PRIMARY_TUMOR_LOCATION` `695` Left-Sided / `320` Right-Sided, and valid `TMB_NONSYNONYMOUS` on all `1015` patients.
- **30-Gene Driver Panel & Exact Topological Checks:** Resolved all `30` canonical CRC driver Entrez IDs via `/api/genes/fetch` (`2975` nonsynonymous somatic mutations; `1202` high-level CNAs `|val| >= 2` [`743` amplifications, `459` deletions]; `903/1015` patients altered in >= 1 panel gene). Exact `F5` Ricci unit tests pass (`C_4` BF=`1.0`, `C_4` ORC=`0.5`, `5x5 Z^2` torus BF=`0.0`, `4x4 Z^2` torus BF=`0.5`, `K_4` ORC=`0.666667`, `max_abs_error = 1.11e-16`). Every stratum `MI-k5` co-alteration graph (`V = 30`) is connected, strictly non-planar (`|E| = 99..110 > 3V - 6 = 84`), and satisfies exact chain-complex boundary `max |B1 @ B2| = 0`.
- **Descriptive `MSI` Graph (`n = 76`) & PSV Accounting (`24-2`, `24-1`):** Descriptive `MSI` co-alteration graph carries `|E| = 100` edges, `50` triangles, `lam2_orig = 2.43281`, `mean_orc = +0.05588`, `mean_bf = -0.51425`, and `max |B1 @ B2| = 0`. The summary PSV `ext_d232_orgasim_topo_crc_sysucc_2022_counterfactual_conformal_summary.psv` stores `4037` rows (`237` primary `is_control == false`, `3800` matched-null draws `is_control == true`, `0` duplicate keys, `0` degenerate draws, `library_warnings_captured = 0`).

### 2. Part A — Pillar 4 `Act-Edge` & `Act-Node` *In Silico* Counterfactual Perturbations (`B = 200` Degree-Sum-Matched Nulls)

| Stratum (`n`, `|E|`, `lam2_0`) | Mode (`k = 3` Targets) | Metric | Observed (`deg_sum`, `tol`) | Null Mean (`SD`) | Matched Null Share (`Rank/201`) | `p_emp` (`q_8` / `q_16`) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| `MSS_Left` (`677`, `103`, `2.1004`) | `Act_Edge` (`SMAD4-MSH2;ERBB2-MYC;AXIN2-PMS2`) | `delta_lam2` | `-0.62992` (`36`, `tol=0`) | `-0.16559` (`0.11940`) | `26.3%` (`2/201`) | `0.00995` (`0.01990` / `0.03184`) |
| `MSS_Left` (`677`, `103`, `2.1004`) | `Act_Edge` (`SMAD4-MSH2;ERBB2-MYC;AXIN2-PMS2`) | `delta_surv_orc` | `-0.00862` (`36`, `tol=0`) | `-0.00664` (`0.00336`) | `77.1%` (`138/201`) | `0.68657` (`0.68657` / `0.68657`) |
| `MSS_Left` (`677`, `103`, `2.1004`) | `Act_Node` (`BRAF;PMS2;GNAS`) | `delta_lam2` | `-0.23695` (`17`, `tol=0`) | `-0.32283` (`0.16143`) | `136.2%` (`138/201`) | `0.68657` (`0.68657` / `0.68657`) |
| `MSS_Left` (`677`, `103`, `2.1004`) | `Act_Node` (`BRAF;PMS2;GNAS`) | `delta_surv_orc` | `+0.00656` (`17`, `tol=0`) | `+0.00778` (`0.00370`) | `118.5%` (`123/201`) | `0.61194` (`0.68657` / `0.68657`) |
| `MSS_Right` (`262`, `109`, `2.0725`) | `Act_Edge` (`RNF43-POLE;CTNNB1-ERBB2;AXIN2-GNAS`) | `delta_lam2` | `-0.76999` (`40`, `tol=0`) | `-0.15234` (`0.13916`) | `19.8%` (`1/201`) | `0.00498` (`0.01990` / `0.02653`) |
| `MSS_Right` (`262`, `109`, `2.0725`) | `Act_Edge` (`RNF43-POLE;CTNNB1-ERBB2;AXIN2-GNAS`) | `delta_surv_orc` | `-0.00040` (`40`, `tol=0`) | `-0.00576` (`0.00269`) | `1438.4%` (`5/201`) | `0.02488` (`0.03317` / `0.05686`) |
| `MSS_Right` (`262`, `109`, `2.0725`) | `Act_Node` (`PMS2;GNAS;MYC`) | `delta_lam2` | `-0.29230` (`15`, `tol=2`) | `-0.24537` (`0.19029`) | `83.9%` (`73/201`) | `0.36318` (`0.48425` / `0.44700`) |
| `MSS_Right` (`262`, `109`, `2.0725`) | `Act_Node` (`PMS2;GNAS;MYC`) | `delta_surv_orc` | `+0.01404` (`15`, `tol=2`) | `+0.01245` (`0.00393`) | `88.7%` (`72/201`) | `0.35821` (`0.48425` / `0.44700`) |
| `Metastatic_M1` (`252`, `99`, `2.0833`) | `Act_Edge` (`APC-AMER1;APC-CTNNB1;ATM-MSH6`) | `delta_lam2` | `-0.57756` (`48`, `tol=0`) | `-0.11136` (`0.10379`) | `19.3%` (`2/201`) | `0.00995` (`0.01990` / `0.03184`) |
| `Metastatic_M1` (`252`, `99`, `2.0833`) | `Act_Edge` (`APC-AMER1;APC-CTNNB1;ATM-MSH6`) | `delta_surv_orc` | `-0.00290` (`48`, `tol=0`) | `-0.01020` (`0.00289`) | `352.1%` (`4/201`) | `0.01990` (`0.03184` / `0.05307`) |
| `Metastatic_M1` (`252`, `99`, `2.0833`) | `Act_Node` (`ATM;AXIN2;MLH1`) | `delta_lam2` | `-0.41484` (`15`, `tol=2`) | `-0.21701` (`0.14686`) | `52.3%` (`19/201`) | `0.09453` (`0.37811` / `0.16805`) |
| `Metastatic_M1` (`252`, `99`, `2.0833`) | `Act_Node` (`ATM;AXIN2;MLH1`) | `delta_surv_orc` | `+0.01199` (`15`, `tol=2`) | `+0.00931` (`0.00538`) | `77.6%` (`60/201`) | `0.29851` (`0.48425` / `0.44700`) |
| `NonMetastatic_M0` (`763`, `110`, `1.9035`) | `Act_Edge` (`KRAS-PIK3CA;SMAD4-BRAF;SMAD2-SMAD3`) | `delta_lam2` | `-0.64524` (`40`, `tol=0`) | `-0.13639` (`0.11186`) | `21.1%` (`1/201`) | `0.00498` (`0.01990` / `0.02653`) |
| `NonMetastatic_M0` (`763`, `110`, `1.9035`) | `Act_Edge` (`KRAS-PIK3CA;SMAD4-BRAF;SMAD2-SMAD3`) | `delta_surv_orc` | `-0.00012` (`40`, `tol=0`) | `-0.00479` (`0.00273`) | `3984.9%` (`13/201`) | `0.06468` (`0.07392` / `0.12935`) |
| `NonMetastatic_M0` (`763`, `110`, `1.9035`) | `Act_Node` (`BRAF;SMAD3;MYC`) | `delta_lam2` | `-0.68758` (`17`, `tol=0`) | `-0.23417` (`0.16138`) | `34.1%` (`1/201`) | `0.00498` (`0.03980` / `0.02653`) |
| `NonMetastatic_M0` (`763`, `110`, `1.9035`) | `Act_Node` (`BRAF;SMAD3;MYC`) | `delta_surv_orc` | `+0.01336` (`17`, `tol=0`) | `+0.01160` (`0.00314`) | `86.9%` (`62/201`) | `0.30846` (`0.48425` / `0.44700`) |

- **Exploratory Multiplicity & Floor Disclosure (`06-3`):** At `B = 200` draws, the attainment floor is `1/201 = 0.004975` (`q_16` floor `16/(k*201)`). Across all `17` permutation-tested hypotheses (`16` Part A + `1` Part B), `4/17` sit on the `1/201` floor (`2` `Act_Edge` `delta_lam2` + `1` `Act_Node` `delta_lam2` + `1` Part B `CoAlteration_Topo_Features`) and cannot be ranked against each other. Under `Act_Edge`, `4/4` strata clear `q_16 <= 0.05` on algebraic connectivity shift `delta_lam2`, whereas surviving-edge `delta_surv_orc` clears `q_16 <= 0.05` in `0/4` strata (`MSS_Right` `p_emp = 0.02488`, `Metastatic_M1` `p_emp = 0.01990` uncorrected only; near-zero `delta_surv_orc` denominators inflate share ratios). Under `Act_Node`, `1/4` stratum (`NonMetastatic_M0` `delta_lam2 = -0.68758`, `p_emp = 0.00498`, `q_16 = 0.02653`) clears `q_16 <= 0.05`, while `delta_surv_orc` clears `0/4` strata.

### 3. Part B — Pillar 2 `Predict` Matched-Coverage (`cov = 0.900`) Split-Conformal `log1p(TMB)` Audit (`24-4`)

| Conformal Arm (`5`-Fold OOF, `n = 1,015`) | `R^2` (`Spearman rho`) | Nominal `@0.10` (`Cov`, `Winkler`, `W/Marg`) | Matched `@0.900` (`Cov`, `Width`, `Winkler`, `W/Marg`) | Shuffle Null (`R^2`, `Winkler`, `W/Marg`, `p_emp`) |
| :--- | ---: | ---: | ---: | ---: |
| `C0_NoModel_Marginal` | `-0.0118` (`-0.0338`) | `0.9103`, `4.4661`, `1.0000` | `0.9000`, `3.6471`, `4.4197`, `1.0000` | `NA` |
| `DriverCount_Baseline` | `+0.6548` (`+0.7296`) | `0.9094`, `2.8706`, `0.5110` | `0.9000`, `1.7909`, `2.7191`, `0.4911` | `NA` |
| `DriverBinary_NoTopo` | `+0.7075` (`+0.7355`) | `0.9202`, `2.6111`, `0.4738` | `0.9000`, `1.5813`, `2.4113`, `0.4336` | `NA` |
| `CoAlteration_Topo_Features` | `+0.7210` (`+0.7333`) | `0.9192`, `2.5363`, `0.4568` | `0.9000`, `1.5235`, `2.2795`, `0.4177` | `R2=-0.0061` (`sd=0.0053`), `Wink=4.9442`, `W/M=0.7508` (`rk 1/201`, `p=0.00498`) |

- **Matched-Coverage Contrasts (`24-4`, `13-21`):** Every arm strictly brackets `0.900` inside `alpha_grid = [0.04, 0.06, 0.08, 0.1, 0.12, 0.14, 0.16]`, and `matched_w_over_marg = matched_width / matched_width(C0)` uses `C0_NoModel_Marginal`'s exact `cov = 0.900` width (`3.6471`). At matched empirical coverage `0.900`, `CoAlteration_Topo_Features` reaches `Winkler = 2.2795` and `W/Marg = 0.4177` (`cov = 0.9000`), beating `DriverCount_Baseline` (`Winkler = 2.7191`, `W/Marg = 0.4911`, `cov = 0.9000`, `delta_R2 = +0.0662`, `delta_W/Marg = -0.0733`) and nearly tying `DriverBinary_NoTopo` (`Winkler = 2.4113`, `W/Marg = 0.4336`, `cov = 0.9000`, `delta_R2 = +0.0135`, `delta_W/Marg = -0.0158`). Against `B = 200` feature-shuffle nulls (`R^2` mean `-0.0061`, `sd = 0.0053`, `p_emp = 0.00498`), `CoAlteration_Topo_Features` lowers BOTH `matched_winkler` (`2.2795` vs null `4.9442`, `p_emp = 0.00498`) and `matched_w_over_marg` (`0.4177` vs null `0.7508`, `p_emp = 0.00498` on `1/201` floor).

## Opposite findings

1. **Binary Driver Indicators Carry Almost All TMB Signal Beyond Count (`DriverBinary_NoTopo` vs `CoAlteration_Topo_Features`):** Comparing `CoAlteration_Topo_Features` (`R^2 = +0.7210`, matched `@0.900` `Winkler = 2.2795`, `W/Marg = 0.4177`) against `DriverBinary_NoTopo` (`R^2 = +0.7075`, matched `@0.900` `Winkler = 2.4113`, `W/Marg = 0.4336`) and `DriverCount_Baseline` (`R^2 = +0.6548`, `W/Marg = 0.4911`) shows that the `7` fold-derived graph-topology summaries add only `delta_R2 = +0.0135` and `delta_W/Marg = -0.0158` over binary gene identities (`POLE`, MMR genes, `BRAF`).
2. **Skewed `log1p(TMB)` Artifact Makes Zero-Signal Shuffled Symmetric Widths `< 1.0` (`Winkler = 4.9442` > `C0` `4.4197`):** On right-skewed `log1p(TMB)`, `C0_NoModel_Marginal` uses asymmetric `[alpha/2, 1-alpha/2]` calibration quantiles (`Winkler = 4.4197`, `width = 3.6471`), whereas symmetric split conformal `mean +/- q_hat` on zero-signal shuffled features yields a narrower symmetric width (`null_mean W/Marg = 0.7508`) at the explicit cost of worse upper-tail miss penalties (`null_mean_matched_winkler = 4.9442` > `C0` `4.4197`). Consequently, `W/Marg < 1.0` alone cannot distinguish real signal from noise; joint improvement in BOTH `Winkler` and `W/Marg` over the shuffle null is required.
3. **`Act-Node` Bridge Removals & Surviving-Edge `delta_surv_orc` Fail Degree-Sum-Matched Nulls in Most Strata:** Unlike `Act-Edge` `delta_lam2` (`4/4` pass `q_16 <= 0.05`), `Act-Node` `delta_lam2` fails degree-sum-matched random 3-node removals in `3/4` strata (`MSS_Left` `p_emp = 0.68657`, `MSS_Right` `p_emp = 0.36318`, `Metastatic_M1` `p_emp = 0.09453`), and surviving-edge `delta_surv_orc` clears `q_16 <= 0.05` in `0/8` `(stratum, mode)` tests because removing high-degree hubs raises remaining edge curvature regardless of Ricci bridge score.
4. **Cross-Sectional `crc_sysucc_2022` Cohort Differences vs Prompt Estimates:** Live cBioPortal `crc_sysucc_2022` contains `1,015` patients (`252` M1 / `763` M0, `76` MSI / `939` MSS, `695` Left / `320` Right) rather than the smaller subset numbers, and `Act-Edge` / `Act-Node` graph perturbations are strictly *in silico* mathematical operations on co-alteration topology with zero therapeutic or causal biological claim.

## Exploratory

All outputs in `ext_d232_orgasim_topo_crc_sysucc_2022_counterfactual_conformal.json`, `ext_d232_orgasim_topo_crc_sysucc_2022_counterfactual_conformal_summary.psv`, and `ext_d232_orgasim_topo_crc_sysucc_2022_counterfactual_conformal_facts.md` are `not human-checked` exploratory research artifacts on public `crc_sysucc_2022` (`cpu_only`, `gpu_pr_ready == false`, runtime `105.66s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims, zero NHANES data, zero overlap with `D220` (`n = 1,088`) or `#285` (`4,675`), zero Lean #66 modules, zero new GeoMx packages, and zero edits outside `ext_d232_orgasim_topo_crc_sysucc_2022_counterfactual_conformal_*`. Verifier receipts: live `VERIFIER: PASS (live_crc_sysucc_2022; n=1015; F5=0.00e+00; psv=4037; ctrl_series=19; max_diff=4.75e-09)`; offline `VERIFIER: PASS (offline_verified; n=1015; F5=0.00e+00; psv=4037; ctrl_series=19; max_diff=4.75e-09)`.

## Corrections after review

Round `REV-2026-12-09-10`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal: `crc_sysucc_2022` `allSampleCount = 1015`.
- **Honest reading of the Act-Edge passes.** The facts file does not state how the three removed edges are chosen. In `D204`, Act-Edge means the three Ricci-bottleneck edges, the most negatively curved ones. Negatively curved edges are bridges between dense parts, and removing bridges lowers algebraic connectivity (`lambda_2`) more than removing random edges of the same degree sum, by construction. So the `4/4` passes of `delta_lam2` measure the selection rule, not tumour biology. The surviving-edge curvature test, which is less circular, passes `0/8`. A fair test would choose the edges on one half of the patients and measure the drop on the other half.
- **Conformal part.** The gain of the topology features over binary driver indicators is small (`W/Marg` `0.4177` against `0.4336`) and has no null. The package's own opposite finding 1 says that binary indicators carry almost all the signal.
- **Not re-run:** the graphs, the removals, the 200 matched nulls and the conformal fits.
