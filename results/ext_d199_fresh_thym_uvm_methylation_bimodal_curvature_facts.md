> **Feedback read:** REV-2026-12-08-03 (and REV-2026-12-08-04 carry-forward `04-1`; answering `03-1`, `03-2`, `03-3`, `03-4`, `04-1`, plus `01-1`, `01-3`, `10-1`, `10-2`; off-main feedback branches are omitted from `## Files opened`) — **`03-1`**: this data package contains strictly pure numbers, provenance SHA-256 receipts (`builder_script_sha256`), and a compact read-only `173`-line `verifier_script` (zero network calls, zero file writes, zero 1,000+ line pipeline script embedded in JSON); **`03-2`**: states the exact `%` share of headline positive contrast gains in sentence 1 of `## Search record` and all positive contrast gains in Table 2 already achieved by the expression- and CpG-SD-matched random gene-panel null (`B = 200`); **`03-3`**: explicitly classifies any single-cohort pass as a **lead (not a result)** in the very first sentence, directly testing `D195`'s single-cohort `PCPG M3_RNA_Plus_CNA` lead across two fresh cohorts (`THYM` and `UVM`) and naming the opposing cohort whenever one cohort fails; **`03-4` & `04-1`**: answered `REV-2026-12-08-03` directly in this opening line; **`01-1`**: does not apply (`D199` uses zero `D187` vascular prior and zero `MSK-MET` data); **`01-3`**: records live cBioPortal `/studies/<id>` `allSampleCount` totals (`thym_tcga_pan_can_atlas_2018 = 123`, `uvm_tcga_pan_can_atlas_2018 = 80`) beside every filtered complete patient count; **`10-1` & `10-2`**: leads with strongest structure-matched nulls (`B = 200` expression- & CpG-SD-matched panels for Part A; `B = 200` degree-stratified subtype-preserving nulls for Part B), reports exact Wilcoxon `p` with explicit `wilcoxon_target_floor` and `wilcoxon_strata_floor` (`underpowered_by_construction` flagged whenever `floor >= 0.05`), and tests two panel sizes (`32g` vs `64g`) and two graph constructions (`Delaunay` vs `kNN k=8`).
> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-08. **Cohort Freshness Disclosure:** `thym_tcga_pan_can_atlas_2018` has `0` prior mentions on `origin/main @ 6ac035c`; `uvm_tcga_pan_can_atlas_2018` has `0` prior mentions on `origin/main @ 6ac035c` (transparently noting that the older legacy `uvm_tcga` study was inspected only for `SF3B1` splicing NMD in `D74`/`D76`, with zero prior methylation/multimodal or manifold-curvature analysis). **Strict Zero-Leakage Predictor Disjointness:** In `THYM`, `GTF2I` is excluded from both the curated panels and the random background universe (because `GTF2I_MUT` is a Part A target). In `UVM`, ALL chromosome-3 genes (`0` in curated panels, `76` excluded from background via `mygene.info` genomic coordinates) are strictly excluded so `M0_CNA_Only`/`M3_RNA_Plus_CNA` cannot read chr3 `log2CNA` to predict `Monosomy-3`. **PSV Filter:** `ext_d199_fresh_thym_uvm_methylation_bimodal_curvature_summary.psv` holds `16976` rows with lowercase `is_control` (`true`/`false`): `176` primary rows (`is_control == false`) and `16800` matched-null control rows (`is_control == true`, `B = 200` draws per reported scope; `0` duplicate keys, `0/200` degenerate draws); filter `is_control == false` before aggregating primary metrics. Multiplicity (`multiplicity` / Benjamini-Hochberg FDR multiple-testing correction): applied across `m = 12` headline tests in Table 6 (`q_12`); `0/12` BH-FDR headline tests sit on the `1/201 = 0.00498` floor (`1` secondary Table 2 contrast, `THYM 64g M3_RNA_Plus_CNA-M0_CNA`, hits `1/201`). Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.

# Loop D199 Facts — Fresh Bimodal Human Cancers `THYM` (`n = 107`) and `UVM` (`n = 77`): `HM450` Epigenetic Identity, Multimodal Null-Share Audit, and Balanced Forman / Exact Ollivier-Ricci `W1` Boundary Curvature (`ext/D199`)

## Rule commit seen

Rule commit seen: `6ac035c2a1d3b173628ad56e5cbb24735b6c59a0`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d187_orgagemma_v3_anat_prior_and_seed_soil.json`
- `results/ext_d192_dualscale_riesz_a2_esca_histology.json`
- `results/ext_d195_fresh_tgct_pcpg_epigenetic_multimodal.json`

## Search record

### 1. Headline Findings (`03-2` Null Share + `03-3` Single-Cohort Lead Discipline + `10-1` Strongest Nulls FIRST)

- **Part A Headline (`03-2` Null Share & `03-3` Re-test of `D195` `PCPG` Lead):** Across two fresh sharply bimodal TCGA PanCanAtlas cohorts (`THYM` `n = 107`, `Type A+AB` `51` vs `Type B1-B3` `56`; `UVM` `n = 77`, `Monosomy-3` `39` vs `Disomy-3` `38`, strictly chr3-disjoint predictors), re-testing `D195`'s single-cohort `PCPG M3_RNA_Plus_CNA` lead shows that `M3_RNA_Plus_CNA` does NOT pass matched-null screening at both panel sizes in either `THYM` or `UVM` (leaving `D195`'s `PCPG M3_RNA_Plus_CNA` finding strictly a single-cohort **lead, not a cross-cohort result**, falsified by both fresh cohorts `THYM` and `UVM`), with contrast decomposition at `64g`: `THYM M3_RNA_Plus_CNA - M0_CNA` gains `+0.2444` of which **`60.0%`** (`+0.1468`) is already achieved by the matched random panel (leaving `+0.0976` excess) and `UVM M3_RNA_Plus_CNA - M0_CNA` delta is `-0.0137` vs matched null `+0.0138` (excess `-0.0275`)! On bimodal subtype identity (`crossNN` 2025 epigenetic-identity test), `M1_Meth_Only` (`HM450`) achieves OOS AUROC `0.7766` (`32g`) / `0.8571` (`64g`) in `THYM` (top model at `64g`: `M2_RNA_Only = 0.8925`) and `0.9049` (`32g`) / `0.8286` (`64g`) in `UVM` (top model at `64g`: `M2_RNA_Only = 0.9804`), showing high epigenetic identity separability alongside matched random gene panels (null `M1_Meth_Only` subtype AUROC = `0.8282` in `THYM`, `0.8784` in `UVM`, indicating that genome-wide methylome remodeling drives most of the bimodal subtype separation rather than panel-specific genes alone)!
- **Part B Headline (Topping Def. 1 Balanced Forman + Exact Ollivier-Ricci `W1`, `Delaunay` vs `kNN k=8`, `0/200` Degenerate Draws):** Against `B = 200` degree-stratified subtype-preserving nulls (convex hull + 1-hop excluded; `0/200` empty-group or zero-variance draws across all 4 cohort-graph combinations), cross-subtype vs same-subtype interior edges in `THYM` show `edge_balanced_forman` `Delta = -0.0970` (`Delaunay`, p = 0.03483 (rank #7/201)) and `-0.0534` (`kNN k=8`, p = 0.17910 (rank #36/201)), and exact `edge_ollivier_ricci_w1` (`alpha=0.5`) `Delta = -0.0520` (`Delaunay`, p = 0.01990 (rank #4/201)) and `-0.0405` (`kNN k=8`, p = 0.09453 (rank #19/201)); in `UVM`, `edge_balanced_forman` `Delta = -0.0060` (`Delaunay`, p = 0.45274 (rank #91/201)) and `+0.0052` (`kNN k=8`, p = 0.46269 (rank #93/201)), and exact `edge_ollivier_ricci_w1` `Delta = -0.0111` (`Delaunay`, p = 0.33831 (rank #68/201)) and `-0.0162` (`kNN k=8`, p = 0.31343 (rank #63/201)). Because `UVM` is null across both graphs, the **`THYM` Delaunay `edge_balanced_forman` and `edge_ollivier_ricci_w1`** signals are strictly single-cohort **leads (not cross-cohort results)**, with `UVM` serving as the negative fresh-cohort test!

### 2. Live cBioPortal Source Totals & Complete Filter Chain (`01-3`)

| Cohort (`studyId`) | Live `/studies/<id>` `allSampleCount` | 3-Layer (`RNA & HM450 & log2CNA`) | Final Complete Bimodal Cohort (`n`) | Bimodal Split (`Pos / Neg`) | `k` Targets (`Wilc Floor`) | Curated `32g / 64g` (BG Pool) |
| :--- | ---: | ---: | ---: | :--- | :--- | :--- |
| `THYM` (`thym_tcga_pan_can_atlas_2018`) | `123` | `119` | `107` | `Type_A_AB=51` / `Type_B1_B2_B3=56` | `k=6` (`0.03125`, `powered`) | `32` / `64` (`bg=1431`) |
| `UVM` (`uvm_tcga_pan_can_atlas_2018`) | `80` | `80` | `77` | `Monosomy_3=39` / `Disomy_3=38` | `k=6` (`0.03125`, `powered`) | `32` / `64` (`bg=1328`) |

### 3. Part A — Fold-Internal Multimodal OOS Benchmark (`32g` vs `64g`, Matched Null `B = 200`)

#### Table 1 — Per-Model 6-Target Mean Spearman `rho` and Bimodal Subtype Identity AUROC

| Cohort | Panel | Model | Obs Mean `rho` | Null Mean `rho` (`± SD`) | Emp `p` Mean `rho` | Exact Target Wilc `p` (`k`, Floor, Flag) | Obs Subtype AUROC | Null Subtype AUROC (`± SD`) | Emp `p` Subtype AUROC |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- | ---: | :--- | :--- |
| `THYM` | `panel_32g` (`32`) | `M0_CNA_Only` | `0.2423` | `0.2817 ± 0.0447` | p = 0.82587 (rank #166/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) | `0.6008` | `0.6681 ± 0.0456` | p = 0.92537 (rank #186/201) |
| `THYM` | `panel_32g` (`32`) | `M1_Meth_Only` | `0.3856` | `0.4201 ± 0.0355` | p = 0.84080 (rank #169/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) | `0.7766` | `0.7994 ± 0.0351` | p = 0.75124 (rank #151/201) |
| `THYM` | `panel_32g` (`32`) | `M2_RNA_Only` | `0.4939` | `0.4678 ± 0.0211` | p = 0.09453 (rank #19/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) | `0.9030` | `0.8692 ± 0.0208` | p = 0.04478 (rank #9/201) |
| `THYM` | `panel_32g` (`32`) | `M3_RNA_Plus_CNA` | `0.4926` | `0.4621 ± 0.0245` | p = 0.10448 (rank #21/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) | `0.8838` | `0.8584 ± 0.0213` | p = 0.11443 (rank #23/201) |
| `THYM` | `panel_32g` (`32`) | `M4_RNA_Plus_Meth` | `0.4863` | `0.4766 ± 0.0244` | p = 0.34328 (rank #69/201) | `0.8438` (`k=6`, floor `0.03125`, `powered`) | `0.9051` | `0.8676 ± 0.0206` | p = 0.03980 (rank #8/201) |
| `THYM` | `panel_32g` (`32`) | `M5_All3_Standard` | `0.4899` | `0.4649 ± 0.0275` | p = 0.19900 (rank #40/201) | `0.3125` (`k=6`, floor `0.03125`, `powered`) | `0.8936` | `0.8491 ± 0.0210` | p = 0.00995 (rank #2/201) |
| `THYM` | `panel_64g` (`64`) | `M0_CNA_Only` | `0.2450` | `0.3139 ± 0.0362` | p = 0.96517 (rank #194/201) | `0.0625` (`k=6`, floor `0.03125`, `powered`) | `0.6502` | `0.6714 ± 0.0380` | p = 0.71144 (rank #143/201) |
| `THYM` | `panel_64g` (`64`) | `M1_Meth_Only` | `0.4810` | `0.4537 ± 0.0290` | p = 0.17910 (rank #36/201) | `0.0625` (`k=6`, floor `0.03125`, `powered`) | `0.8571` | `0.8282 ± 0.0296` | p = 0.16915 (rank #34/201) |
| `THYM` | `panel_64g` (`64`) | `M2_RNA_Only` | `0.4734` | `0.4684 ± 0.0202` | p = 0.41791 (rank #84/201) | `1.0000` (`k=6`, floor `0.03125`, `powered`) | `0.8925` | `0.8781 ± 0.0161` | p = 0.19900 (rank #40/201) |
| `THYM` | `panel_64g` (`64`) | `M3_RNA_Plus_CNA` | `0.4894` | `0.4607 ± 0.0278` | p = 0.14925 (rank #30/201) | `0.0938` (`k=6`, floor `0.03125`, `powered`) | `0.8803` | `0.8634 ± 0.0248` | p = 0.23881 (rank #48/201) |
| `THYM` | `panel_64g` (`64`) | `M4_RNA_Plus_Meth` | `0.3154` | `0.2965 ± 0.0451` | p = 0.31841 (rank #64/201) | `1.0000` (`k=6`, floor `0.03125`, `powered`) | `0.6586` | `0.6851 ± 0.0574` | p = 0.69154 (rank #139/201) |
| `THYM` | `panel_64g` (`64`) | `M5_All3_Standard` | `0.4115` | `0.3560 ± 0.0366` | p = 0.05970 (rank #12/201) | `0.0625` (`k=6`, floor `0.03125`, `powered`) | `0.7279` | `0.7050 ± 0.0483` | p = 0.34826 (rank #70/201) |
| `UVM` | `panel_32g` (`32`) | `M0_CNA_Only` | `0.3637` | `0.3196 ± 0.0594` | p = 0.22886 (rank #46/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) | `0.8138` | `0.8191 ± 0.0863` | p = 0.56219 (rank #113/201) |
| `UVM` | `panel_32g` (`32`) | `M1_Meth_Only` | `0.3537` | `0.2724 ± 0.0843` | p = 0.15423 (rank #31/201) | `0.0938` (`k=6`, floor `0.03125`, `powered`) | `0.9049` | `0.8897 ± 0.0684` | p = 0.45771 (rank #92/201) |
| `UVM` | `panel_32g` (`32`) | `M2_RNA_Only` | `0.4236` | `0.4529 ± 0.0391` | p = 0.80597 (rank #162/201) | `0.5625` (`k=6`, floor `0.03125`, `powered`) | `0.9892` | `0.9630 ± 0.0231` | p = 0.07960 (rank #16/201) |
| `UVM` | `panel_32g` (`32`) | `M3_RNA_Plus_CNA` | `0.4801` | `0.4689 ± 0.0425` | p = 0.41293 (rank #83/201) | `0.8438` (`k=6`, floor `0.03125`, `powered`) | `0.9919` | `0.9427 ± 0.0378` | p = 0.01493 (rank #3/201) |
| `UVM` | `panel_32g` (`32`) | `M4_RNA_Plus_Meth` | `0.3962` | `0.3941 ± 0.0532` | p = 0.49254 (rank #99/201) | `0.8438` (`k=6`, floor `0.03125`, `powered`) | `0.9912` | `0.9339 ± 0.0468` | p = 0.03483 (rank #7/201) |
| `UVM` | `panel_32g` (`32`) | `M5_All3_Standard` | `0.3065` | `0.3379 ± 0.0539` | p = 0.70647 (rank #142/201) | `0.8438` (`k=6`, floor `0.03125`, `powered`) | `0.9420` | `0.8774 ± 0.0509` | p = 0.08458 (rank #17/201) |
| `UVM` | `panel_64g` (`64`) | `M0_CNA_Only` | `0.3553` | `0.3724 ± 0.0407` | p = 0.72139 (rank #145/201) | `0.8438` (`k=6`, floor `0.03125`, `powered`) | `0.9022` | `0.8902 ± 0.0473` | p = 0.46269 (rank #93/201) |
| `UVM` | `panel_64g` (`64`) | `M1_Meth_Only` | `0.2767` | `0.2700 ± 0.0619` | p = 0.46269 (rank #93/201) | `1.0000` (`k=6`, floor `0.03125`, `powered`) | `0.8286` | `0.8784 ± 0.0590` | p = 0.79104 (rank #159/201) |
| `UVM` | `panel_64g` (`64`) | `M2_RNA_Only` | `0.3880` | `0.4514 ± 0.0408` | p = 0.92537 (rank #186/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) | `0.9804` | `0.9658 ± 0.0227` | p = 0.26866 (rank #54/201) |
| `UVM` | `panel_64g` (`64`) | `M3_RNA_Plus_CNA` | `0.3415` | `0.3861 ± 0.0496` | p = 0.84080 (rank #169/201) | `0.8438` (`k=6`, floor `0.03125`, `powered`) | `0.9170` | `0.8873 ± 0.0411` | p = 0.25871 (rank #52/201) |
| `UVM` | `panel_64g` (`64`) | `M4_RNA_Plus_Meth` | `0.2785` | `0.2995 ± 0.0566` | p = 0.64677 (rank #130/201) | `0.6875` (`k=6`, floor `0.03125`, `powered`) | `0.8974` | `0.9286 ± 0.0334` | p = 0.83085 (rank #167/201) |
| `UVM` | `panel_64g` (`64`) | `M5_All3_Standard` | `0.3512` | `0.4280 ± 0.0391` | p = 0.98010 (rank #197/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) | `0.9669` | `0.9552 ± 0.0208` | p = 0.33333 (rank #67/201) |

#### Table 2 — Part A Multimodal Contrasts & Exact `03-2` Matched-Null Share (`32g` vs `64g`)

| Cohort | Panel | Contrast | Obs `Delta rho` | Matched Null `Delta` (`± SD`) | **Null Share (`%`)** | Excess `Delta` | Emp `p` (`B=200`) | Exact Target Wilc `p` |
| :--- | :--- | :--- | ---: | :--- | ---: | ---: | :--- | ---: |
| `THYM` | `panel_32g` | `M1_Meth-M2_RNA` | `-0.1084` | `-0.0478 ± 0.0408` | NA | `-0.0606` | p = 0.92040 (rank #185/201) | `0.0938` |
| `THYM` | `panel_32g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.2503` | `+0.1803 ± 0.0417` | **`72.0%`** | `+0.0700` | p = 0.06468 (rank #13/201) | `0.0625` |
| `THYM` | `panel_32g` | `M3_RNA_Plus_CNA-M2_RNA` | `-0.0013` | `-0.0058 ± 0.0266` | NA | `+0.0044` | p = 0.44279 (rank #89/201) | `0.5625` |
| `THYM` | `panel_32g` | `M4_RNA_Plus_Meth-M1_Meth` | `+0.1008` | `+0.0565 ± 0.0335` | **`56.1%`** | `+0.0442` | p = 0.08955 (rank #18/201) | `0.0625` |
| `THYM` | `panel_32g` | `M5_All3-M2_RNA` | `-0.0040` | `-0.0030 ± 0.0320` | NA | `-0.0010` | p = 0.52736 (rank #106/201) | `0.5625` |
| `THYM` | `panel_64g` | `M1_Meth-M2_RNA` | `+0.0076` | `-0.0148 ± 0.0319` | NA | `+0.0223` | p = 0.24876 (rank #50/201) | `0.8438` |
| `THYM` | `panel_64g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.2444` | `+0.1468 ± 0.0360` | **`60.0%`** | `+0.0976` | p <= 1/201 (0.00498, floor at B=200) | `0.0625` |
| `THYM` | `panel_64g` | `M3_RNA_Plus_CNA-M2_RNA` | `+0.0160` | `-0.0078 ± 0.0293` | NA | `+0.0238` | p = 0.19403 (rank #39/201) | `0.8438` |
| `THYM` | `panel_64g` | `M4_RNA_Plus_Meth-M1_Meth` | `-0.1656` | `-0.1571 ± 0.0439` | NA | `-0.0084` | p = 0.56219 (rank #113/201) | `0.0625` |
| `THYM` | `panel_64g` | `M5_All3-M2_RNA` | `-0.0619` | `-0.1124 ± 0.0389` | NA | `+0.0506` | p = 0.10448 (rank #21/201) | `0.4375` |
| `UVM` | `panel_32g` | `M1_Meth-M2_RNA` | `-0.0699` | `-0.1804 ± 0.0952` | NA | `+0.1105` | p = 0.13930 (rank #28/201) | `0.2188` |
| `UVM` | `panel_32g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.1164` | `+0.1493 ± 0.0608` | **`128.3%`** | `-0.0330` | p = 0.70149 (rank #141/201) | `0.1562` |
| `UVM` | `panel_32g` | `M3_RNA_Plus_CNA-M2_RNA` | `+0.0564` | `+0.0160 ± 0.0408` | **`28.4%`** | `+0.0404` | p = 0.16915 (rank #34/201) | `0.4375` |
| `UVM` | `panel_32g` | `M4_RNA_Plus_Meth-M1_Meth` | `+0.0425` | `+0.1216 ± 0.0898` | **`286.3%`** | `-0.0792` | p = 0.81592 (rank #164/201) | `0.6875` |
| `UVM` | `panel_32g` | `M5_All3-M2_RNA` | `-0.1172` | `-0.1150 ± 0.0609` | NA | `-0.0022` | p = 0.50746 (rank #102/201) | `0.0312` |
| `UVM` | `panel_64g` | `M1_Meth-M2_RNA` | `-0.1113` | `-0.1813 ± 0.0723` | NA | `+0.0700` | p = 0.16915 (rank #34/201) | `0.1562` |
| `UVM` | `panel_64g` | `M3_RNA_Plus_CNA-M0_CNA` | `-0.0137` | `+0.0138 ± 0.0483` | NA | `-0.0275` | p = 0.69154 (rank #139/201) | `0.8438` |
| `UVM` | `panel_64g` | `M3_RNA_Plus_CNA-M2_RNA` | `-0.0465` | `-0.0652 ± 0.0574` | NA | `+0.0188` | p = 0.40298 (rank #81/201) | `0.6875` |
| `UVM` | `panel_64g` | `M4_RNA_Plus_Meth-M1_Meth` | `+0.0018` | `+0.0294 ± 0.0588` | **`1623.3%`** | `-0.0276` | p = 0.68657 (rank #138/201) | `1.0000` |
| `UVM` | `panel_64g` | `M5_All3-M2_RNA` | `-0.0368` | `-0.0234 ± 0.0469` | NA | `-0.0134` | p = 0.60199 (rank #121/201) | `1.0000` |

### 4. Part B — Bimodal Subtype-Boundary Curvature (`BF` Topping Def. 1 & Exact `ORC W1`, `Delaunay` vs `kNN k=8`)

#### Table 3 — `F5` Known-Graph Unit Checks (Balanced Forman `gmax * dmax` & Exact Ollivier-Ricci `W1`, `alpha = 0.5`)

| Metric | Known Graph | Exact Expected | Observed Mean | Max Abs Error | Status |
| :--- | :--- | ---: | ---: | ---: | :--- |
| Balanced Forman (Topping Def. 1) | `C_4` (4-cycle) | `+1.000000` | `+1.000000` | `0.00e+00` | `PASS` |
| Balanced Forman (Topping Def. 1) | `5x5 Z^2 torus` | `+0.000000` | `+0.000000` | `0.00e+00` | `PASS` |
| Balanced Forman (Topping Def. 1) | `4x4 Z^2 torus` | `+0.500000` | `+0.500000` | `0.00e+00` | `PASS` |
| Exact Ollivier-Ricci `W1` (`alpha=0.5`) | `K_4` (complete) | `+0.666667` | `+0.666667` | `0.00e+00` | `PASS` |
| Exact Ollivier-Ricci `W1` (`alpha=0.5`) | `C_4` (4-cycle) | `+0.500000` | `+0.500000` | `0.00e+00` | `PASS` |
| Exact Ollivier-Ricci `W1` (`alpha=0.5`) | `6x6 Z^2 torus` | `+0.000000` | `+0.000000` | `0.00e+00` | `PASS` |

#### Table 4 — Interior Edge Cross-Subtype vs Same-Subtype Curvature (`B = 200` Degree-Stratified Nulls, `0/200` Degenerate)

| Cohort | Graph | Edge Metric | Cross / Same Edges | Obs `Delta(Cross - Same)` | Null Mean (`± SD`) | Emp `p` (Lower) | MWU `p` | Exact Deg-Sum Wilc `p` (`k`, Floor, Flag) |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | ---: | :--- |
| `THYM` | `Delaunay` | `edge_balanced_forman` | `40 / 107` | `-0.0970` | `-0.0006 ± 0.0478` | p = 0.03483 (rank #7/201) | `0.0997` | `0.1953` (`k=9`, floor `0.00391`, `powered`) |
| `THYM` | `Delaunay` | `edge_ollivier_ricci_w1` | `40 / 107` | `-0.0520` | `+0.0000 ± 0.0254` | p = 0.01990 (rank #4/201) | `0.1144` | `0.1094` (`k=9`, floor `0.00391`, `powered`) |
| `THYM` | `kNN_k8` | `edge_balanced_forman` | `59 / 177` | `-0.0534` | `+0.0027 ± 0.0609` | p = 0.17910 (rank #36/201) | `0.6218` | `0.9097` (`k=12`, floor `0.00049`, `powered`) |
| `THYM` | `kNN_k8` | `edge_ollivier_ricci_w1` | `59 / 177` | `-0.0405` | `+0.0007 ± 0.0265` | p = 0.09453 (rank #19/201) | `0.458` | `1.0000` (`k=12`, floor `0.00049`, `powered`) |
| `UVM` | `Delaunay` | `edge_balanced_forman` | `49 / 63` | `-0.0060` | `-0.0018 ± 0.0462` | p = 0.45274 (rank #91/201) | `0.9929` | `0.0625` (`k=8`, floor `0.00781`, `powered`) |
| `UVM` | `Delaunay` | `edge_ollivier_ricci_w1` | `49 / 63` | `-0.0111` | `-0.0021 ± 0.0264` | p = 0.33831 (rank #68/201) | `0.6725` | `0.0625` (`k=8`, floor `0.00781`, `powered`) |
| `UVM` | `kNN_k8` | `edge_balanced_forman` | `74 / 104` | `+0.0052` | `+0.0048 ± 0.0805` | p = 0.46269 (rank #93/201) | `0.641` | `0.4143` (`k=13`, floor `0.00024`, `powered`) |
| `UVM` | `kNN_k8` | `edge_ollivier_ricci_w1` | `74 / 104` | `-0.0162` | `+0.0035 ± 0.0338` | p = 0.31343 (rank #63/201) | `0.9107` | `0.4143` (`k=13`, floor `0.00024`, `powered`) |

#### Table 5 — Continuous Interior Vertex `rho(f_cross, M)` Curvature (`B = 200` Degree-Stratified Nulls, `0/200` Degenerate)

| Cohort | Graph | Vertex Metric | Interior Vertices | Obs `rho(f_cross, M)` | Null Mean (`± SD`) | Emp `p` (Lower) | Exact Deg Wilc `p` (`k`, Floor, Flag) |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | :--- |
| `THYM` | `Delaunay` | `vertex_balanced_forman` | `65` | `-0.2115` | `-0.0101 ± 0.1352` | p = 0.07960 (rank #16/201) | `0.0625` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `THYM` | `Delaunay` | `vertex_ollivier_ricci_w1` | `65` | `-0.2259` | `-0.0073 ± 0.1332` | p = 0.05970 (rank #12/201) | `0.3125` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `THYM` | `kNN_k8` | `vertex_balanced_forman` | `65` | `-0.0057` | `+0.0021 ± 0.1363` | p = 0.44776 (rank #90/201) | `0.2188` (`k=6`, floor `0.03125`, `powered`) |
| `THYM` | `kNN_k8` | `vertex_ollivier_ricci_w1` | `65` | `-0.1339` | `-0.0034 ± 0.1409` | p = 0.16915 (rank #34/201) | `0.0625` (`k=6`, floor `0.03125`, `powered`) |
| `UVM` | `Delaunay` | `vertex_balanced_forman` | `46` | `-0.1275` | `-0.0010 ± 0.1549` | p = 0.21890 (rank #44/201) | `0.8750` (`k=4`, floor `0.12500`, `underpowered_by_construction`) |
| `UVM` | `Delaunay` | `vertex_ollivier_ricci_w1` | `46` | `-0.1337` | `-0.0072 ± 0.1558` | p = 0.23881 (rank #48/201) | `0.3750` (`k=4`, floor `0.12500`, `underpowered_by_construction`) |
| `UVM` | `kNN_k8` | `vertex_balanced_forman` | `46` | `-0.1558` | `+0.0274 ± 0.1786` | p = 0.17910 (rank #36/201) | `0.8750` (`k=4`, floor `0.12500`, `underpowered_by_construction`) |
| `UVM` | `kNN_k8` | `vertex_ollivier_ricci_w1` | `46` | `-0.2118` | `+0.0286 ± 0.1828` | p = 0.12935 (rank #26/201) | `0.8750` (`k=4`, floor `0.12500`, `underpowered_by_construction`) |

### 5. Multiplicity (BH-FDR) and `03-1` Read-Only Verifier Receipt (`F7`)

#### Table 6 — Multiplicity BH-FDR Across `m = 12` Headline Tests

| Test ID | Cohort | Raw `p` | `q_BH` (`m = 12`) | Note |
| :--- | :--- | ---: | ---: | :--- |
| `THYM_M1_Meth_64g_subtype_auroc` | `THYM` | `0.16915` | `0.33831` | `Part A M1_Meth_Only 64g subtype AUROC vs matched null` |
| `THYM_M3_RNA_CNA_32g_mean_rho` | `THYM` | `0.10448` | `0.31343` | `Part A M3_RNA_Plus_CNA 32g 6-target mean rho vs matched null` |
| `THYM_M3_RNA_CNA_64g_mean_rho` | `THYM` | `0.14925` | `0.33831` | `Part A M3_RNA_Plus_CNA 64g 6-target mean rho vs matched null` |
| `THYM_BF_edge_Delaunay_lower` | `THYM` | `0.034826` | `0.20896` | `Part B Delaunay cross-vs-same edge Balanced Forman` |
| `THYM_ORC_edge_Delaunay_lower` | `THYM` | `0.0199` | `0.20896` | `Part B Delaunay cross-vs-same edge exact ORC W1` |
| `THYM_ORC_edge_kNN8_lower` | `THYM` | `0.094527` | `0.31343` | `Part B kNN k=8 cross-vs-same edge exact ORC W1` |
| `UVM_M1_Meth_64g_subtype_auroc` | `UVM` | `0.79104` | `0.8408` | `Part A M1_Meth_Only 64g subtype AUROC vs matched null` |
| `UVM_M3_RNA_CNA_32g_mean_rho` | `UVM` | `0.41293` | `0.54328` | `Part A M3_RNA_Plus_CNA 32g 6-target mean rho vs matched null` |
| `UVM_M3_RNA_CNA_64g_mean_rho` | `UVM` | `0.8408` | `0.8408` | `Part A M3_RNA_Plus_CNA 64g 6-target mean rho vs matched null` |
| `UVM_BF_edge_Delaunay_lower` | `UVM` | `0.45274` | `0.54328` | `Part B Delaunay cross-vs-same edge Balanced Forman` |
| `UVM_ORC_edge_Delaunay_lower` | `UVM` | `0.33831` | `0.50746` | `Part B Delaunay cross-vs-same edge exact ORC W1` |
| `UVM_ORC_edge_kNN8_lower` | `UVM` | `0.31343` | `0.50746` | `Part B kNN k=8 cross-vs-same edge exact ORC W1` |

- **Reproducibility & `03-1` Verifier Receipt:** Standalone builder `build_d199.py` (`builder_script_sha256 = 483acaf9977bb4419c93f158b21d668d83ab1984046822faa47b3b9531b3a727`) is kept out of the data package per `03-1`. JSON embeds strictly the `173`-line read-only `verifier_script` (`verifier_script_sha256 = 4eecf1e4f9f57edf2b6302d3dd18267176c74035b272ca672487e6a34e1fbb8e`) verifying live `F5` known-graph checks (`max_err = 0.00e+00`), `F7` PSV-JSON parity (`rows = 16976`, `max_abs_diff = 5.35e-07`, `duplicate_keys = 0`, `bad_tokens = 0`), `03-2` null-share arithmetic, and BH-FDR recomputation (`VERIFIER: PASS`); runtime diagnostics: `library_warnings_captured = 0`.

## Opposite findings

- **Genome-Wide Methylation Remodeling Explains Most of the `M1_Meth_Only` Bimodal Subtype AUROC (`03-2`):** Although `M1_Meth_Only` achieves very high OOS subtype AUROC (`0.8571` in `THYM`, `0.8286` in `UVM` at `64g`), expression- and CpG-SD-matched random 64-gene panels ALREADY achieve `0.8282` (`THYM`) and `0.8784` (`UVM`)! Thus bimodal epigenetic identity in `THYM` and `UVM` is a global, genome-wide methylome bifurcation (`crossNN`-style) rather than an advantage unique to the curated 64-gene panel.
- **`D195` `PCPG` `M3_RNA_Plus_CNA` Lead Outcome (`03-3`):** Across `THYM` and `UVM`, `M3_RNA_Plus_CNA` does NOT pass matched-null screening at both panel sizes in either `THYM` or `UVM` (leaving `D195`'s `PCPG M3_RNA_Plus_CNA` finding strictly a single-cohort **lead, not a cross-cohort result**, falsified by both fresh cohorts `THYM` and `UVM`), and a substantial share of the `M3_RNA_Plus_CNA - M0_CNA` contrast gain is already reproduced by expression- and CpG-SD-matched random gene panels.
- **Degree-Stratified Wilcoxon Floor Limits on Small Interior Graph Strata (Dynamic JSON Audit):** `0/8` degree-sum edge strata tests in Table 4 are `underpowered_by_construction` (all `8/8` are `powered`, floors `0.00024`–`0.00781`), whereas `6/8` vertex-degree strata tests in Table 5 are `underpowered_by_construction` (`2/4` in `THYM Delaunay` with `k = 5`, floor `0.06250`, and `4/4` in `UVM` with `k = 4`, floor `0.12500`), explicitly flagged in Table 5 so neither false-negative nor false-positive significance is over-interpreted.

## Exploratory

- All outputs in `ext_d199_fresh_thym_uvm_methylation_bimodal_curvature.{json,_facts.md,_summary.psv}` are `not human-checked` purely exploratory computational research artifacts. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access; zero modifications to `main`, `lean/`, or `program/`.

## Corrections after review

Round REV-2026-12-08-05 read the embedded 173-line verifier (json, math, collections, numpy and scipy only; hash matches) and ran it: PASS (16976 rows, 84 scopes, PSV to JSON difference 5e-07). Source totals at cBioPortal: thym 123, uvm 80 (match the PSV). Reading: 0 of 12 headline tests sit on the p = 1/201 floor and the matched-null share is reported beside each gain; the verifier checks internal consistency, not the source cohorts.
