Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-09 (09-1, carrying REV-2026-12-09-08: 08-1; REV-2026-12-09-07: 07-1; REV-2026-12-09-06: 06-1..06-5; REV-2026-12-09-05: 05-1..05-5) — changed: across 484 preclinical MetMap500 xenograft cell lines (5 organs), matched_w_over_marg is recomputed directly as matched_width / matched_width(C0) at cov=0.900 (GeneExpr_Mut_Ridge 0.9658..1.0524, >1.0 in 3/5 organs; OrgaSim_Entropic_FGW_OT 0.9551..1.0819), GeneExpr_Mut_Ridge clears q_10 <= 0.05 in 5/5 organs (Delta_R2 +0.0277..+0.0654), standalone OrgaSim_Entropic_FGW_OT clears 0/5 (Delta_R2 -0.0046..-0.0004; q_5/q_10 floor 1/201 = 0.004975), and the verifier checks 100% of primary PSV rows; not changed: zero GeoMx spatial-curvature package added (05-3/06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4/06-4; 65 modules on origin/main after D225), all rankings/permutation-floor hits are labelled exploratory (06-3), and the unrun #316 blend test is never cited as mechanistic support (06-4).

Exploratory MetMap500 xenograft models (n=484 CCLE lines, not clinical) pass q_10 <= 0.05 in 5/5 organs for GeneExpr_Mut_Ridge (5 on 1/201 floor, unrankable) vs 0/5 for OrgaSim_Entropic_FGW_OT (0 on floor). Standalone FGW trails Ridge on 5/5 organs.

# Loop D233 Facts — Exploratory OrgaSim-Topo Pillar 2B Pure-NumPy Entropic FGW OT & Matched-Coverage Conformal Xenograft Tropism on Preclinical `MetMap500` + `ccle_broad_2019` (`n = 484`, `ext/D233`)

## Rule commit seen: `a1f25493ffe3c34d5957dd5b940262c64787d7a4`
- `origin/main` merge commit `a1f2549` (65 Lean modules on `origin/main` after `D225`).

## Files opened
- `INSTRUCTIONS.md`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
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

### 1. Preclinical Scope Disclosure, `MetMap500` + `ccle_broad_2019` Provenance & Pure-NumPy Sinkhorn FGW Diagnostics
- **Explicit Preclinical Boundary (Zero Reopening of `D220` / `#285` & Zero Drug Overlap):** Broad `MetMap500` (Jin et al., Nature 2020) measures barcoded human cancer cell-line xenograft homing in immunodeficient mice; these are **NOT human clinical metastasis cohorts**, do NOT reopen closed clinical `D220` (`n = 1,088` non-MSK patients), and test *in silico* organ-tropism predictability free of host-organ parenchyma admixture. Strictly `0` drug-treatment assays were fetched (`0/48` overlap with `D107`–`D156` CCLE drugs).
- **Live Figshare + cBioPortal Join (`n = 484`):** Fetched Figshare `24009293` (`MetMap 500 met potential.xlsx`, `158481` bytes, SHA-256 `c5081591464b6bc2...`, `488` cell lines x `5` organs: brain, lung, liver, bone, kidney) and `24009257` (`MetMap cell line annotation.xlsx`, `80715` bytes, SHA-256 `a4e0f7658591a833...`, `895` rows, `488` `in_metmap500 == 1`). Joined by exact `CCLE_name` to live cBioPortal `ccle_broad_2019` (`allSampleCount = 1739`, `ccle_broad_2019_rna_seq_mrna = 1156`, `ccle_broad_2019_sequenced = 1570`): `484` cell lines across `22` lineages (`298` primary, `186` metastasis origin; `4` MetMap500 lines absent from RNA-seq: `BECKER_CENTRAL_NERVOUS_SYSTEM, CHL1_SKIN, LC1SQSF_LUNG, SKMEL2_SKIN`). Complete `484 x 30 = 14520` RNA-seq `log1p(TPM/RSEM)` entries and `1690` nonsynonymous somatic mutations across the `30`-gene metastasis/EMT/metabolic/adhesion panel.
- **Pure-NumPy Entropic FGW Diagnostics (`D114`/`D118`) & PSV Accounting (`24-2`, `24-1`):** Across all `5` folds, batched Sinkhorn projection achieves max marginal error `2.18e-13` and `0` Frank-Wolfe upper-envelope violations (entropic `self_fgw_max = 1.10e+00` at `eps = 4.0`). The summary PSV `ext_d233_orgasim_topo_metmap500_fgw_ot_conformal_xenograft_summary.psv` stores `4419` rows (`419` primary `is_control == false`, `4000` within-lineage permutation draws `is_control == true`, `0` duplicate keys, `0` degenerate draws, `library_warnings_captured = 0`).

### 2. Five-Fold Lineage-Stratified OOF Prediction & Matched-Coverage `cov = 0.900` Conformal Envelopes (`24-4`)

| Organ (`n = 484`) | Arm | `R^2` (`Delta vs Lin`) | `Spearman rho` | Nom `@0.10` (`Cov`, `Width`, `Winkler`, `W/Marg`) | Matched `@0.900` (`Cov`, `Width`, `Winkler`, `W/Marg`) | Within-Lin Null (`p_emp`, `q_5` / `q_10`) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `brain` | `C0_NoModel_Marginal` | `-0.0024` (`NA`) | `-0.0423` | `0.8842`, `3.6882`, `4.8079`, `1.0000` | `0.9000`, `3.7958`, `4.9151`, `1.0000` | `NA` |
| `brain` | `Lineage_Raw_Unshrunk` | `+0.0477` (`NA`) | `+0.1488` | `0.9235`, `4.2088`, `5.5423`, `1.1412` | `0.9000`, `3.8094`, `5.0270`, `1.0036` | `NA` |
| `brain` | `Lineage_Only` | `+0.0630` (`NA`) | `+0.1518` | `0.9256`, `4.3370`, `5.6328`, `1.1759` | `0.9000`, `3.7636`, `5.0547`, `0.9915` | `NA` |
| `brain` | `GeneExpr_Mut_Ridge` | `+0.1048` (`+0.0418`) | `+0.2027` | `0.9256`, `4.2355`, `5.3736`, `1.1484` | `0.9000`, `3.8337`, `4.8636`, `1.0100` | `dR2=-0.0010`, `rk 1/201`, `p=0.00498` (`q5=0.00498` / `q10=0.00995`) |
| `brain` | `OrgaSim_Entropic_FGW_OT` | `+0.0620` (`-0.0010`) | `+0.1397` | `0.9256`, `4.2553`, `5.5897`, `1.1538` | `0.9000`, `3.7818`, `5.0702`, `0.9963` | `dR2=-0.0033`, `rk 105/201`, `p=0.52239` (`q5=0.65299` / `q10=0.58043`) |
| `brain` | `OrgaSim_FGW_Plus_Ridge` | `+0.1050` (`+0.0420`) | `+0.2009` | `0.9256`, `4.2279`, `5.3725`, `1.1463` | `0.9000`, `3.8151`, `4.8464`, `1.0051` | `NA` |
| `lung` | `C0_NoModel_Marginal` | `-0.0063` (`NA`) | `-0.0468` | `0.8906`, `4.0004`, `4.8766`, `1.0000` | `0.9000`, `4.0481`, `4.9303`, `1.0000` | `NA` |
| `lung` | `Lineage_Raw_Unshrunk` | `+0.0747` (`NA`) | `+0.2799` | `0.9133`, `4.4229`, `5.6451`, `1.1056` | `0.9000`, `4.1883`, `5.4879`, `1.0346` | `NA` |
| `lung` | `Lineage_Only` | `+0.0913` (`NA`) | `+0.2857` | `0.9132`, `4.2929`, `5.5888`, `1.0731` | `0.9000`, `4.0039`, `5.2549`, `0.9891` | `NA` |
| `lung` | `GeneExpr_Mut_Ridge` | `+0.1451` (`+0.0538`) | `+0.3404` | `0.9174`, `4.2451`, `5.3063`, `1.0612` | `0.9000`, `3.9098`, `4.8716`, `0.9658` | `dR2=-0.0014`, `rk 1/201`, `p=0.00498` (`q5=0.00498` / `q10=0.00995`) |
| `lung` | `OrgaSim_Entropic_FGW_OT` | `+0.0905` (`-0.0007`) | `+0.2767` | `0.9112`, `4.3173`, `5.5890`, `1.0792` | `0.9000`, `4.0615`, `5.3210`, `1.0033` | `dR2=-0.0032`, `rk 95/201`, `p=0.47264` (`q5=0.65299` / `q10=0.58043`) |
| `lung` | `OrgaSim_FGW_Plus_Ridge` | `+0.1455` (`+0.0542`) | `+0.3403` | `0.9174`, `4.2541`, `5.3101`, `1.0634` | `0.9000`, `3.8888`, `4.8686`, `0.9607` | `NA` |
| `liver` | `C0_NoModel_Marginal` | `-0.0108` (`NA`) | `-0.0224` | `0.8760`, `4.0034`, `5.5484`, `1.0000` | `0.9000`, `4.2070`, `6.1614`, `1.0000` | `NA` |
| `liver` | `Lineage_Raw_Unshrunk` | `+0.0663` (`NA`) | `+0.2838` | `0.9132`, `4.7164`, `6.1915`, `1.1781` | `0.9000`, `4.4669`, `5.8690`, `1.0618` | `NA` |
| `liver` | `Lineage_Only` | `+0.0887` (`NA`) | `+0.2769` | `0.9070`, `4.5176`, `6.1198`, `1.1284` | `0.9000`, `4.3475`, `5.9224`, `1.0334` | `NA` |
| `liver` | `GeneExpr_Mut_Ridge` | `+0.1540` (`+0.0654`) | `+0.3400` | `0.9029`, `4.5297`, `5.7498`, `1.1315` | `0.9000`, `4.4273`, `5.6400`, `1.0524` | `dR2=-0.0011`, `rk 1/201`, `p=0.00498` (`q5=0.00498` / `q10=0.00995`) |
| `liver` | `OrgaSim_Entropic_FGW_OT` | `+0.0841` (`-0.0046`) | `+0.2714` | `0.9049`, `4.4947`, `6.1338`, `1.1227` | `0.9000`, `4.3453`, `5.9209`, `1.0329` | `dR2=-0.0033`, `rk 145/201`, `p=0.72139` (`q5=0.72139` / `q10=0.72139`) |
| `liver` | `OrgaSim_FGW_Plus_Ridge` | `+0.1549` (`+0.0662`) | `+0.3415` | `0.9029`, `4.5249`, `5.7491`, `1.1303` | `0.9000`, `4.4230`, `5.6397`, `1.0513` | `NA` |
| `bone` | `C0_NoModel_Marginal` | `-0.0086` (`NA`) | `-0.0358` | `0.9237`, `4.6303`, `5.2245`, `1.0000` | `0.9000`, `4.4338`, `5.1337`, `1.0000` | `NA` |
| `bone` | `Lineage_Raw_Unshrunk` | `-0.0101` (`NA`) | `+0.1742` | `0.9174`, `5.2699`, `6.6011`, `1.1381` | `0.9000`, `4.8629`, `6.2000`, `1.0968` | `NA` |
| `bone` | `Lineage_Only` | `+0.0161` (`NA`) | `+0.1620` | `0.9194`, `5.2881`, `6.6071`, `1.1421` | `0.9000`, `4.8061`, `6.1920`, `1.0840` | `NA` |
| `bone` | `GeneExpr_Mut_Ridge` | `+0.0438` (`+0.0277`) | `+0.2131` | `0.9277`, `5.2688`, `6.5004`, `1.1379` | `0.9000`, `4.6045`, `5.9480`, `1.0385` | `dR2=-0.0019`, `rk 1/201`, `p=0.00498` (`q5=0.00498` / `q10=0.00995`) |
| `bone` | `OrgaSim_Entropic_FGW_OT` | `+0.0157` (`-0.0004`) | `+0.1602` | `0.9194`, `5.2837`, `6.6117`, `1.1411` | `0.9000`, `4.7970`, `6.1952`, `1.0819` | `dR2=-0.0038`, `rk 85/201`, `p=0.42289` (`q5=0.65299` / `q10=0.58043`) |
| `bone` | `OrgaSim_FGW_Plus_Ridge` | `+0.0434` (`+0.0273`) | `+0.2134` | `0.9277`, `5.2669`, `6.5005`, `1.1375` | `0.9000`, `4.6021`, `5.9486`, `1.0380` | `NA` |
| `kidney` | `C0_NoModel_Marginal` | `-0.0000` (`NA`) | `+0.0079` | `0.9071`, `4.0115`, `4.6481`, `1.0000` | `0.9000`, `3.9804`, `4.6142`, `1.0000` | `NA` |
| `kidney` | `Lineage_Raw_Unshrunk` | `+0.0226` (`NA`) | `+0.1920` | `0.9195`, `4.1819`, `5.3786`, `1.0425` | `0.9000`, `3.9639`, `5.0917`, `0.9959` | `NA` |
| `kidney` | `Lineage_Only` | `+0.0506` (`NA`) | `+0.1840` | `0.9256`, `4.2468`, `5.2909`, `1.0586` | `0.9000`, `3.7975`, `4.9132`, `0.9541` | `NA` |
| `kidney` | `GeneExpr_Mut_Ridge` | `+0.0848` (`+0.0342`) | `+0.2736` | `0.9256`, `4.3276`, `5.2255`, `1.0788` | `0.9000`, `3.8444`, `4.8360`, `0.9658` | `dR2=-0.0020`, `rk 1/201`, `p=0.00498` (`q5=0.00498` / `q10=0.00995`) |
| `kidney` | `OrgaSim_Entropic_FGW_OT` | `+0.0497` (`-0.0009`) | `+0.1823` | `0.9215`, `4.2496`, `5.2912`, `1.0593` | `0.9000`, `3.8018`, `4.9161`, `0.9551` | `dR2=-0.0035`, `rk 102/201`, `p=0.50746` (`q5=0.65299` / `q10=0.58043`) |
| `kidney` | `OrgaSim_FGW_Plus_Ridge` | `+0.0792` (`+0.0286`) | `+0.2694` | `0.9277`, `4.3213`, `5.2407`, `1.0772` | `0.9000`, `3.8731`, `4.8629`, `0.9731` | `NA` |

- **Honest Organ-by-Organ & Matched `W/Marg = matched_width / matched_width(C0)` Summary (`06-3`, `24-4`):** At `B = 200` within-lineage permutations (`floor = 1/201 = 0.004975`), `GeneExpr_Mut_Ridge` passes `q_5 <= 0.05` and `q_10 <= 0.05` in **`5/5` organs** (`Delta_R2` `+0.0277` to `+0.0654`), with recomputed `matched W/Marg` spanning `0.9658` to `1.0524` (exceeding `1.0` in `3/5` organs vs `C0_NoModel_Marginal`'s exact `cov = 0.900` quantile width). Standalone `OrgaSim_Entropic_FGW_OT` (`Lineage_Only` + `6`-pathway FGW medoid kernel) exceeds `Lineage_Only` in `R^2` on `0/5` organs (`Delta_R2` `-0.0046` on `liver` to `-0.0004` on `bone`), clearing `q_10 <= 0.05` in **`0/5` organs** (`q_5 <= 0.05` in `0/5` organs; `matched W/Marg` `0.9551` to `1.0819`, exceeding `1.0` in `3/5` organs). Where `5` `GeneExpr_Mut_Ridge` and `0` `OrgaSim_Entropic_FGW_OT` draws sit on the `1/201` floor, they cannot be ranked (`06-3`).

## Opposite findings

1. **Linear 30-Gene Ridge Beats Standalone `OrgaSim_Entropic_FGW_OT` on `5/5` Organs:** Across every xenograft organ, `GeneExpr_Mut_Ridge` outperforms standalone `OrgaSim_Entropic_FGW_OT` on `OOF R^2` (`+0.1048` vs `+0.0620` brain; `+0.1451` vs `+0.0905` lung; `+0.1540` vs `+0.0841` liver; `+0.0438` vs `+0.0157` bone; `+0.0848` vs `+0.0497` kidney), and adding FGW features onto Ridge (`OrgaSim_FGW_Plus_Ridge`) gains `R^2` slightly in `3/5` organs while remaining near-tie with `GeneExpr_Mut_Ridge`.
2. **Conformal Widths Exceed `C0` (`W/Marg > 1.0`) in `3/5` Organs Due to Asymmetric `-4.5` Floor vs Symmetric Ridge Intervals:** Even after combining `22` lineages with `30` RNA+mutation features, `OOF R^2` spans `+0.0438` to `+0.1540`. Because `MetMap500` metastatic potentials are left-bounded near `-4.5` and strongly right-skewed, `C0_NoModel_Marginal`'s asymmetric `[alpha/2, 1-alpha/2]` quantiles naturally hug the dense left mode, whereas symmetric `y_hat +/- q_hat` Ridge intervals push half of their radius below the `-4.5` floor into empty space. Consequently, `matched_w_over_marg` spans `0.9658..1.0524` for `GeneExpr_Mut_Ridge` (`> 1.0` in `3/5` organs) and `0.9551..1.0819` for `OrgaSim_Entropic_FGW_OT` (`> 1.0` in `3/5` organs), wider than `C0` at matched `cov = 0.900` despite positive out-of-fold `R^2`.
3. **Unregularized vs Ridge-Shrunk Lineage Baseline:** Using unregularized sample tissue means (`Lineage_Raw_Unshrunk`: `+0.0477` brain, `+0.0747` lung, `+0.0663` liver, `-0.0101` bone, `+0.0226` kidney) overfits rare lineages and would spuriously credit any regularized arm with `+0.0152..+0.0280` free shrinkage gain; evaluating `Delta_R2` strictly against Ridge-shrunk `Lineage_Only` eliminates this confound.
4. **Preclinical Mouse Xenografts Do Not Model Human Clinical Metastasis:** Intracardiac barcoded cell-line pooling in immunodeficient mice lacks human adaptive immunity, stromal selection, and clinical treatment history; `MetMap500` provides zero evidence for `D220`'s closed `1,088` non-MSK patient cohorts.

## Exploratory

All outputs in `ext_d233_orgasim_topo_metmap500_fgw_ot_conformal_xenograft.json`, `ext_d233_orgasim_topo_metmap500_fgw_ot_conformal_xenograft_summary.psv`, and `ext_d233_orgasim_topo_metmap500_fgw_ot_conformal_xenograft_facts.md` are `not human-checked` exploratory research artifacts on preclinical `MetMap500` + `ccle_broad_2019` (`cpu_only`, `gpu_pr_ready == false`, runtime `244.80s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims, zero NHANES data, zero CCLE drug assays, zero touch of `D220` (`n = 1,088`) or `#285` (`4,675`), zero Lean #66 modules, zero new GeoMx packages, and zero edits outside `ext_d233_orgasim_topo_metmap500_fgw_ot_conformal_xenograft_*`. Verifier receipts: live `VERIFIER: PASS (live_metmap500_ccle; n=484; sk_err=2.78e-17; psv=4419; prim_checked=419; ctrl_series=20; max_diff=4.99e-11)`; offline `VERIFIER: PASS (offline_verified; n=484; sk_err=2.78e-17; psv=4419; prim_checked=419; ctrl_series=20; max_diff=4.99e-11)`.

## Corrections after review

Round `REV-2026-12-09-10`, written by a language model (Claude), not human-checked.

- **Scope.** MetMap500 measures the metastatic potential of cell lines in mice (Jin et al., Nature 2020). These are preclinical models, not patients, and the package says so.
- **Checked against the package's own table.** In each organ, the ridge row's `p = 0.00498` (`1/201`) is consistent with `q_5 = 0.00498` when all five organs are at the floor. The column `dR2` is the null mean of the gain over lineage, not the observed gain (observed `+0.0418` in brain, against a null mean of `-0.0010`).
- **Honest reading.** The geometric arm (entropic FGW transport) passes `0/5` and trails a 30-gene linear ridge in all five organs. Adding it to the ridge changes `R^2` by `-0.0056` (kidney) to `+0.0009` (liver). The geometric method adds nothing measurable. The ridge's own gain over lineage, `+0.028` to `+0.065` in `R^2`, is modest and comes from one preclinical dataset.
- **Not checked:** the Figshare files (not re-downloaded), the join to CCLE, the transport fits and the 200 within-lineage shuffles.
