# Loop D155 Facts — Molecular Co-Expression Discrete Ricci Curvature (`Ollivier-Ricci W_1`, `Balanced Forman`, `Forman-2`) vs Network Entropy ($H_{\text{net}}$, $S_{\text{vN}}$) Across `5` Real Human Cohorts (`METABRIC`, `CPTAC-LUAD`, `CPTAC-PAAD`, `CCLE`, `GTEx v8` `52` Native Organs) with `1,000` Degree-Preserving Maslov–Sneppen Nulls (`24-3` Redesign) (`ext/D155`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-06. **PSV Filter (`21-3`):** `ext_d155_molecular_ricci_vs_entropy_200_null_summary.psv` carries a lowercase boolean column `is_control` (`true`/`false`) separating Maslov–Sneppen degree-preserving null graphs and cultured-cell-line controls (`is_control == true`: `part_a_maslov_sneppen_null_200` `1,000` rewired graphs = `5` cohorts × `200` draws, plus `GTEx_2_Cultured_Lines` in `part_b_sandhu_vs_gtex52` and `part_b_gtex_54_tissues`) from real biological cohort and native-organ rows (`is_control == false`); filter `is_control == false` before aggregating primary biological metrics. **Explicit `24-3` Pivot Statement:** Per `FEEDBACK-REV-2026-12-06-02.md` (`24-3`), this package **does NOT add an eighth flat 5-gene curated axis** to the `D136`–`D152` cross-cohort transfer template; instead it redesigns the question around **graph-geometric Discrete Ricci Curvature and Network Entropy** on a canonical **`40`-gene human oncology signaling & hallmark interactome** (`100%` complete across all `5` live sources) as a direct empirical test of **Baptista et al. (*Nature Communications* 2024)** and **Sandhu et al. (*Scientific Reports* 2015)**. **Opening Headline:** Against `200` exact degree-preserving Maslov–Sneppen rewired null graphs per cohort (`1,000` nulls in PSV, `F2` max degree diff `0`, `F3` Forman-1 exact drift `0.00e+00`), real human co-expression networks clear empirical `p < 0.05` (floor `1/201 = 0.00498`, BH-FDR multiplicity adjusted across `25` tests) in **`5/5`** cohorts on **Ollivier-Ricci `W_1`**, **`5/5`** cohorts on **Balanced Forman**, **`5/5`** cohorts on **Forman-2 (triangles)**, and **`5/5`** cohorts on **Spectral von Neumann Entropy $S_{\text{vN}}$**. On the fixed pan-cohort 40-gene signaling backbone (`156` edges, platform-invariant within-sample rank weights per `23-1`), Baptista's High-Prolif (`Q4`) vs Low-Prolif (`Q1`) curvature–entropy sign reversal occurs in **`2/4`** cancer cohorts for weighted Forman-Ricci and **`0/4`** for weighted Ollivier-Ricci; relative to `GTEx v8` `52` native healthy organs, tumor cohorts show higher median $H_{\text{net}}$ in **`2/4`**, higher weighted Forman-Ricci in **`0/4`**, and higher weighted Ollivier-Ricci in **`4/4`**. Pure exploratory research; zero clinical or dosing statements; zero NHANES access.
> **Feedback read:** REV-2026-12-06-02 (off-main `origin/feedback/REV-2026-12-06-02`, plus off-main `REV-2026-12-06-01` and merged `REV-2026-12-05-10`..`07` at `8146672`) — changed: **`FEEDBACK-REV-2026-12-06-02.md`, `24-3`** ("The curated-axis family has answered its own question; do not add an eighth axis to it." / "(b) a change of design that could succeed"): retired the flat 5-gene cross-cohort transfer template and redesigned around `40`-gene signaling-network Discrete Ricci Curvature vs Network Entropy against `1,000` degree-preserving Maslov–Sneppen nulls; **`FEEDBACK-REV-2026-12-06-02.md`, `24-1`** ("Every reported row is computed from its own data." / "add a self-check that fails when two rows of a summary table share an observed value but not a null."): added programmatic `Part B1` self-check `F6` (`check_no_duplicate_summary_rows_24_1`, `25` rows checked, `0` violations); **`FEEDBACK-REV-2026-12-06-02.md`, `24-2`** ("Put every number you test in the PSV."): stored ALL `1,000` Maslov–Sneppen null draws (`5 × 200`), ALL `54` individual GTEx tissues (`52` native + `2` cultured flagged), and ALL cohort/stratum summary rows directly in `ext_d155_molecular_ricci_vs_entropy_200_null_summary.psv` with exact recomputation parity (`F7: rank_mismatches = 0`); **`FEEDBACK-REV-2026-12-06-01.md`, `23-1`..`23-4`**: `REV-2026-12-06-02` placed first, platform-scale-invariant within-sample rank weights eliminate cross-platform offset bias (`23-1`), and `200`-draw degree-preserving nulls run per cohort (`23-2`); not changed: `FEEDBACK-REV-2026-12-06-02.md`, `24-4` (conformal arms on fresh drugs, no conformal interval benchmark in this network-curvature package), `FEEDBACK-REV-2026-12-06-02.md`, `24-5` (Lean theorem naming, no `.lean` file), `22-1`..`22-3` (`#142`-specific).

## Live Multi-Omics Cohort Provenance (`15-3`) & `40`-Gene Signaling Interactome

- **Canonical `40`-gene human oncology interactome (`6` modules, `100%` complete across all `5` live sources):** Proliferation/Cell-Cycle (`7`: `MKI67`, `TOP2A`, `CDK1`, `CCNB1`, `BIRC5`, `UBE2C`, `PCNA`), EMT/Adhesion/Stroma (`7`: `CDH1`, `EPCAM`, `VIM`, `FN1`, `ZEB1`, `COL1A1`, `FAP`), Ribosome/Translation (`6`: `RPL3`, `RPL4`, `RPL5`, `RPS3`, `RPS6`, `EEF1A1`), Immune/Antigen/Checkpoint (`7`: `PTPRC`, `CD68`, `CD8A`, `CD74`, `HLA-DRA`, `B2M`, `STAT1`), DNA-Damage/p53/Stress (`6`: `TP53`, `MDM2`, `CDKN1A`, `ATM`, `CHEK2`, `PARP1`), RTK/PI3K/MAPK/Hippo (`7`: `EGFR`, `ERBB2`, `KRAS`, `PIK3CA`, `AKT1`, `MAPK1`, `YAP1`).
- **Live API Provenance (`15-3`, `User-Agent: Python-urllib/3.11`, `PYTHONHASHSEED = 0`):**
  - `METABRIC_BRCA` (`brca_metabric` / `brca_metabric_mrna`): **`1980`** complete-case samples out of `2509` (`529` excluded for missing mRNA); paginated clinical fetch (`clinicalDataType=PATIENT`, `pageSize=10000`) returned **`51528`** rows across `6` page(s) (`truncated = False`, `1974` non-NC `CLAUDIN_SUBTYPE` labels).
  - `CPTAC_LUAD` (`luad_cptac_2020` / `luad_cptac_2020_mrna`): **`110`** / `110` (`0` excluded).
  - `CPTAC_PAAD` (`paad_cptac_2021` / `paad_cptac_2021_mrna`): **`140`** / `140` (`0` excluded).
  - `CCLE` (`ccle_broad_2019` / `ccle_broad_2019_rna_seq_mrna`): **`1156`** / `1739` (`583` excluded).
  - `GTEx v8` (`/api/v2/expression/medianGeneExpression`, `datasetId=gtex_v8`, `log2(TPM+1)`): strictly **`52` native healthy human organs** separated from **`2` cultured cell lines** (`Cells_Cultured_fibroblasts`, `Cells_EBV-transformed_lymphocytes`, flagged `is_control = true` in PSV).

## Part A — Cohort Co-Expression Curvature vs `200` Degree-Preserving Maslov–Sneppen Nulls (`1,000` Null Graphs in PSV, `23-2`, `24-1`, `24-2`)

Every cohort graph has strictly matched size (`40` nodes, exact top-20% = **`156` edges**). Forman-1 (`4 - d_u - d_v`) is mathematically invariant under Maslov–Sneppen rewiring (`F3: max drift = 0.00e+00` across `1,000` nulls), proving that any lift in **Ollivier-Ricci `W_1`**, **Balanced Forman**, **Forman-2**, or **Spectral von Neumann Entropy $S_{\text{vN}}$** measures higher-order modular/triangle geometry strictly beyond degree sequence. Multiplicity across all `25` tests (`5` cohorts × `5` metrics) is adjusted via BH-FDR (`q_BH`).

| Cohort | Metric (`tail`) | Observed | Null Median | Null IQR `[Q25, Q75]` | Null 95th/5th Pct | Rank (`/201`) | Empirical `p` | `q_BH` (`m=25`) | Outcome |
| :--- | :--- | ---: | ---: | :--- | ---: | ---: | ---: | ---: | :--- |
| `METABRIC_BRCA` | `orc_mean` (`upper`) | `+0.18302` | `+0.14533` | `[+0.14283, +0.14743]` | `+0.15081` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `METABRIC_BRCA` | `bfrc_mean` (`upper`) | `+0.03781` | `-0.51571` | `[-0.53953, -0.49313]` | `-0.45727` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `METABRIC_BRCA` | `frc2_mean` (`upper`) | `-1.05769` | `-7.80769` | `[-8.09615, -7.57692]` | `-7.11538` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `METABRIC_BRCA` | `s_vn_entropy` (`lower`) | `+0.91900` | `+0.92081` | `[+0.92075, +0.92087]` | `+0.92060` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `METABRIC_BRCA` | `fiedler_ipr` (`upper`) | `+0.05061` | `+0.07992` | `[+0.06618, +0.11236]` | `+0.27526` | `#201/201` | `1.00000` | `1.00000` | NULL (`p>=0.05`) |
| `CPTAC_LUAD` | `orc_mean` (`upper`) | `+0.17063` | `+0.12196` | `[+0.11886, +0.12432]` | `+0.13101` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `bfrc_mean` (`upper`) | `+0.01267` | `-0.51022` | `[-0.53926, -0.48368]` | `-0.44402` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `frc2_mean` (`upper`) | `-0.83333` | `-7.98718` | `[-8.27564, -7.58333]` | `-7.17949` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `s_vn_entropy` (`lower`) | `+0.92658` | `+0.92900` | `[+0.92882, +0.92910]` | `+0.92854` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_LUAD` | `fiedler_ipr` (`upper`) | `+0.10292` | `+0.10226` | `[+0.07347, +0.16277]` | `+0.39240` | `#99/201` | `0.49254` | `0.58635` | NULL (`p>=0.05`) |
| `CPTAC_PAAD` | `orc_mean` (`upper`) | `+0.12517` | `+0.07454` | `[+0.07176, +0.07734]` | `+0.08187` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_PAAD` | `bfrc_mean` (`upper`) | `-0.04887` | `-0.63966` | `[-0.67057, -0.61583]` | `-0.56728` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_PAAD` | `frc2_mean` (`upper`) | `-1.73077` | `-8.65385` | `[-8.88462, -8.36538]` | `-7.96154` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_PAAD` | `s_vn_entropy` (`lower`) | `+0.95501` | `+0.95730` | `[+0.95721, +0.95738]` | `+0.95708` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CPTAC_PAAD` | `fiedler_ipr` (`upper`) | `+0.04664` | `+0.06649` | `[+0.05660, +0.08940]` | `+0.24765` | `#198/201` | `0.98507` | `1.00000` | NULL (`p>=0.05`) |
| `CCLE` | `orc_mean` (`upper`) | `+0.19076` | `+0.13269` | `[+0.13030, +0.13538]` | `+0.13897` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CCLE` | `bfrc_mean` (`upper`) | `+0.08206` | `-0.51473` | `[-0.54724, -0.49024]` | `-0.45657` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CCLE` | `frc2_mean` (`upper`) | `+0.03205` | `-7.81410` | `[-8.16026, -7.52564]` | `-7.06410` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CCLE` | `s_vn_entropy` (`lower`) | `+0.92184` | `+0.92448` | `[+0.92436, +0.92456]` | `+0.92419` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `CCLE` | `fiedler_ipr` (`upper`) | `+0.05246` | `+0.07752` | `[+0.06447, +0.11718]` | `+0.18803` | `#196/201` | `0.97512` | `1.00000` | NULL (`p>=0.05`) |
| `GTEx_52_Native_Organs` | `orc_mean` (`upper`) | `+0.27551` | `+0.17587` | `[+0.17421, +0.17812]` | `+0.18198` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `GTEx_52_Native_Organs` | `bfrc_mean` (`upper`) | `+0.33053` | `-0.32431` | `[-0.34219, -0.29937]` | `-0.25957` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `GTEx_52_Native_Organs` | `frc2_mean` (`upper`) | `+3.88462` | `-5.98077` | `[-6.28365, -5.62019]` | `-5.11538` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `GTEx_52_Native_Organs` | `s_vn_entropy` (`lower`) | `+0.89376` | `+0.89784` | `[+0.89770, +0.89794]` | `+0.89749` | `#1/201` | `0.00498` | `0.00622` | PASS (`q<0.05`) |
| `GTEx_52_Native_Organs` | `fiedler_ipr` (`upper`) | `+0.08210` | `+0.10920` | `[+0.07565, +0.18522]` | `+0.34877` | `#137/201` | `0.68159` | `0.77454` | NULL (`p>=0.05`) |

## Part B — Direct Empirical Test of Baptista (*Nat. Commun.* 2024) & Sandhu (*Sci. Rep.* 2015)

### B1. Baptista (2024) Curvature–Entropy Correlation Across Proliferation Strata (`Prolif_6g` High `Q4` vs Low `Q1`)

| Cohort (`n_all` / `Q4` / `Q1`) | `ρ(FRC, H_net)` All | `ρ(FRC, H_net)` `Q4` vs `Q1` (`Δρ`, `p`, `q_BH`, Flip?) | `ρ(ORC, H_net)` All | `ρ(ORC, H_net)` `Q4` vs `Q1` (`Δρ`, `p`, `q_BH`, Flip?) | `ρ(Prolif_6g, H_net)` / `ρ(Prolif_6g, FRC)` / `ρ(Prolif_6g, ORC)` |
| :--- | ---: | :--- | ---: | :--- | :--- |
| `METABRIC_BRCA` (`1980` / `495` / `495`) | `+0.0794` | `+0.0258` vs `+0.3817` (`-0.3560`, `p=3.59e-09`, `q=1.436e-08`, `no-flip`) | `+0.3954` | `+0.5250` vs `+0.1919` (`+0.3331`, `p=1.062e-09`, `q=4.248e-09`, `no-flip`) | `-0.4464` / `+0.1760` / `-0.0576` |
| `CPTAC_LUAD` (`110` / `28` / `28`) | `+0.6646` | `+0.2490` vs `-0.0646` (`+0.3136`, `p=0.2593`, `q=0.2593`, `YES-FLIP`) | `-0.3916` | `+0.3065` vs `+0.3935` (`-0.0870`, `p=0.7256`, `q=0.7256`, `no-flip`) | `-0.7867` / `-0.8170` / `+0.7551` |
| `CPTAC_PAAD` (`140` / `35` / `35`) | `+0.4450` | `+0.0109` vs `-0.3751` (`+0.3860`, `p=0.105`, `q=0.14`, `YES-FLIP`) | `-0.3733` | `+0.1563` vs `+0.3675` (`-0.2112`, `p=0.3619`, `q=0.4825`, `no-flip`) | `-0.7425` / `-0.7435` / `+0.7095` |
| `CCLE` (`1156` / `289` / `289`) | `-0.3214` | `-0.2781` vs `-0.4599` (`+0.1818`, `p=0.0114`, `q=0.02279`, `no-flip`) | `+0.5175` | `+0.4724` vs `+0.5986` (`-0.1262`, `p=0.03344`, `q=0.06687`, `no-flip`) | `+0.0970` / `+0.1118` / `+0.0123` |

### B2. Sandhu (2015) Tumor Cohorts & Cultured Lines vs `GTEx v8` `52` Native Healthy Organs (`13-16` Cohort vs Sample Separation)

- **Cohort-unit level (`13-16`, `n = 5` real units + `1` cultured-line control; NEVER conflated with sample-level `p`):** `GTEx_52_Native_Organs` baseline medians: `H_net = 0.94986`, weighted Forman-Ricci `= -10.41759`, weighted Ollivier-Ricci `= +0.14343`. All `54` individual GTEx tissues (`52` native `is_control=false` + `2` cultured `is_control=true`) are stored verbatim in `ext_d155_molecular_ricci_vs_entropy_200_null_summary.psv`.

| Group (`is_control`, `n`) | Med `H_net` (`Δ` vs GTEx52, `r_rb`, `q_BH`) | Med Weighted `FRC` (`Δ` vs GTEx52, `r_rb`, `q_BH`) | Med Weighted `ORC` (`Δ` vs GTEx52, `r_rb`, `q_BH`) |
| :--- | :--- | :--- | :--- |
| `METABRIC_BRCA` (`false`, `n=1980`) | `0.93806` (`-0.01180`, `r=-0.838`, `q=2.589e-24`) | `-10.68454` (`-0.26695`, `r=-0.573`, `q=8.037e-12`) | `+0.14688` (`+0.00345`, `r=+0.359`, `q=1.628e-05`) |
| `CPTAC_LUAD` (`false`, `n=110`) | `0.95423` (`+0.00437`, `r=+0.116`, `q=0.2947`) | `-10.52632` (`-0.10873`, `r=-0.269`, `q=0.01474`) | `+0.15182` (`+0.00839`, `r=+0.754`, `q=2.626e-14`) |
| `CPTAC_PAAD` (`false`, `n=140`) | `0.96491` (`+0.01504`, `r=+0.859`, `q=1.694e-19`) | `-10.48342` (`-0.06583`, `r=-0.229`, `q=0.02516`) | `+0.15570` (`+0.01227`, `r=+0.947`, `q=3.776e-23`) |
| `CCLE` (`false`, `n=1156`) | `0.94501` (`-0.00485`, `r=-0.480`, `q=7.54e-09`) | `-10.63912` (`-0.22153`, `r=-0.175`, `q=0.03292`) | `+0.15404` (`+0.01061`, `r=+0.353`, `q=2.03e-05`) |
| `GTEx_2_Cultured_Lines` (`true`, `n=2`) | `0.94485` (`-0.00501`, `r=-0.327`, `q=0.478`) | `-10.94591` (`-0.52831`, `r=-0.885`, `q=0.02795`) | `+0.15505` (`+0.01162`, `r=+0.519`, `q=0.2544`) |

## Part B1 Falsifiable Checks & Part B2 Symbolic Identities (`8/8` SymPy/Z3, `counted_in_falsifiable_tally = False`)

- **Part B1 Falsifiable Checks (`8/8` PASS):**
  - `F1` (`all_40_genes_100pct_present_5_sources_and_156_matched_edges`): **PASS** — `edges=[156, 156, 156, 156, 156]`
  - `F2` (`maslov_sneppen_exact_degree_preservation_1000_nulls`): **PASS** — `max_deg_diff=0 across 1000 nulls`
  - `F3` (`forman1_exact_invariance_under_maslov_sneppen_1000_nulls`): **PASS** — `max_frc1_drift=0.00e+00`
  - `F4` (`gtex_strict_52_native_vs_2_cultured_separation`): **PASS** — `native=52, cultured=2`
  - `F5` (`cbioportal_clinical_pagination_non_truncated_15_3`): **PASS** — `rows=51528, pages=6, truncated=False`
  - `F6` (`anti_duplicate_summary_rows_check_24_1`): **PASS** — `checked=25, violations=0`
  - `F7` (`psv_recomputation_parity_all_25_ranks_and_gtex52_24_2`): **PASS** — `rank_mismatches=0, gtex_med_diff=2.44e-07`
  - `F8` (`zero_library_warnings_and_1000_ms_nulls_in_psv`): **PASS** — `warnings=0, null_rows=1000`
- **Part B2 SymPy/Z3 Symbolic Identities (`8/8` PASS, `counted_in_falsifiable_tally = False`):** `S1:MaslovSneppen_Forman1_sum_invariant(SymPy)=PASS`, `S2:Forman2_minus_Forman1_equals_3t(SymPy)=PASS`, `S3:BalancedForman_tree_nonpositive(Z3)=PASS`, `S4:BalancedForman_monotone_in_triangles(Z3)=PASS`, `S5:OllivierRicci_bounded_minus2_to_1(Z3)=PASS`, `S6:Normalized_entropy_uniform_equals_1(SymPy)=PASS`, `S7:Rank_weight_strictly_in_005_105(Z3)=PASS`, `S8:WeightedForman_isolated_edge_exact(Z3)=PASS`

## Opposite findings & limitations

- **Baptista (2024) sign-reversal scope:** Across the `4` bulk tumor / cell-line cohorts on this `40`-gene signaling backbone, a full sign flip of `ρ(FRC, H_net)` between `Q4` High-Prolif and `Q1` Low-Prolif occurs in **`2/4`** cohorts (and **`0/4`** for `ρ(ORC, H_net)`). Bulk tumor cohorts differ from single-cell developmental differentiation trajectories where Baptista et al. (2024) originally reported negative-to-positive curvature–entropy transitions.
- **GTEx median-tissue vs individual-sample granularity (`13-16`):** `GTEx v8` provides `52` tissue-level median TPM profiles (`1` profile per native organ) whereas `METABRIC`, `CPTAC`, and `CCLE` provide individual tumor/cell-line samples; sample-level Mann–Whitney `q_BH` values reflect within-cohort individual variance versus inter-organ variance and must be interpreted alongside the `n = 5` cohort-unit medians (`13-16`). Moreover, `40` genes is a curated hallmark sub-network rather than a genome-wide protein-protein interaction graph.
- **Multiplicity & exploratory scope:** All `25` Part A Maslov–Sneppen tests, `4` Part B1 stratum-difference tests per curvature metric, and `5` Part B2 tumor-vs-GTEx tests per metric are explicitly adjusted via BH-FDR (`q_BH`).

## Rule commit seen

- `Rule commit seen: 814667236c9a4787b650f673ccf4c855f09be192`

## Files opened

- `results/ext_d152_crosscohort_hippo_mst_lats_nf2.json`
- `results/ext_d152_crosscohort_hippo_mst_lats_nf2_facts.md`
- `results/ext_d150_crosscohort_scale_shift_and_200_random_null_facts.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-10.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-09.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-08.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-05-07.md`
- `sim/ext_pr_check.py`
- `sim/writer_selfcheck.py`

## Search record

- Live public APIs queried with `User-Agent: Python-urllib/3.11`, `PYTHONHASHSEED = 0`, `seed = 20261206155`: cBioPortal REST API (`brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`, `ccle_broad_2019`, including paginated `clinicalDataType=PATIENT`, `pageSize=10000`) and GTEx Portal API v2 (`gtex_v8` median TPM across `52` native organs + `2` cultured cell lines).
- Read off-main feedback `FEEDBACK-REV-2026-12-06-02.md` (`origin/feedback/REV-2026-12-06-02`) and `FEEDBACK-REV-2026-12-06-01.md` (`origin/feedback/REV-2026-12-06-01`) via `git show` (omitted from `Files opened` because not yet on `origin/main`).

## Exploratory

- All outputs in `results/ext_d155_*` are `not human-checked` research-only exploratory outputs (`psv_row_count = 1068`, `library_warnings_captured = 0`, `script_sha256 = 470040568c9a8a73fd0d83a03a01abffcd5d693167d35a6e53c57937c17c9703`).

## Corrections after review (REV-2026-12-06-04)

Reviewer: a language model (Claude), not a human. Gate: `FORM OK`; writer self-check `0` blocking, `0` warnings.

- **Checked at source (live cBioPortal, exact):** `METABRIC` `1980` samples with mRNA, `CCLE` `1156`, `CPTAC-LUAD` `110`, `CPTAC-PAAD` `140`. **Recomputed from the PSV:** `METABRIC` `orc_mean` observed `+0.18302` against a null median `+0.14533` (rank `#1/201`, `p = 0.00498`); `fiedler_ipr` `+0.05061`, rank `#201/201`, `p = 1.0`; `CPTAC-LUAD` `orc_mean` `+0.17063`, rank `#1/201`; `fiedler_ipr` rank `#99/201`. Not re-run: the null generation and the `GTEx` tissue parts.
- **`p = 0.00498` is the smallest value `200` draws can give** (rank `1/201`), so the `PASS` rows are at the floor, not graded.
- **The null cannot separate curvature from clustering.** A degree-preserving rewiring destroys the triangles of a co-expression graph, so any curvature or entropy measure that rewards triangles will beat it. The table shows that the observed graphs are more clustered than rewired ones; it does not show that curvature adds anything over network entropy, which the title promises. Forman-1 is invariant by construction (`F3`).
- **`1,000` null graphs** are `200` per cohort for `5` cohorts, not `1,000` for each.
