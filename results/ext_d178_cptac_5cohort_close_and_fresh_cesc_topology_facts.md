# Loop D178 Facts — Formal Written Close of the 5-Cohort `CPTAC` Stoichiometric Buffering & Random-Panel OOS-Ablation Family (`05-3`) and Pre-Declared Directional Forman–Ricci Curvature & Epigenetic-Silencing Tests on Fresh Unique Human `TCGA-CESC` (`cesc_tcga_pan_can_atlas_2018`, `n = 290` Patients, `0` Prior `ext_d*` Mentions) (`ext/D178`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d178_cptac_5cohort_close_and_fresh_cesc_topology_summary.psv` holds `1351` rows with lowercase boolean `is_control` (`true`/`false`): `951` primary rows (`is_control == false`, covering Part A `5`-cohort CPTAC synthesis & power tables plus ALL `907` complete `TCGA-CESC` gene rows) and `400` expression-matched random same-size null control rows (`is_control == true`: `200` Test 1 curvature draws + `200` Test 2 epigenetic-silencing draws; `0` duplicate key rows per `24-1`); filter `is_control == false` before aggregating primary metrics. All multi-test families apply `multiplicity (BH-FDR multiple-testing correction)`. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-05 (carried forward by REV-2026-12-07-06 / `06-1`; both feedback memos were read from their off-main feedback branches and are intentionally omitted from `## Files opened` because they are not yet on `origin/main @ 06983b0`) — changed: **`05-2`**: pre-declared the exact directional tail BEFORE execution for every Part B test (Test 1: `one-sided upper: Delta_kappa_F2(mRNA - Meth) > 0, P(null >= obs)`; Test 2: `one-sided lower: rho(Meth, mRNA) < 0, P(null <= obs)`), recorded in both JSON `pre_declared_tail_05_2` and this report, explicitly classifying any opposite-tail outcome as `exploratory (opposite tail of declared direction)`; **`05-3`**: synthesized and recomputed all `5` CPTAC cohorts (`luad_cptac_2020, paad_cptac_2021, brca_cptac_2020, gbm_cptac_2021, brain_cptac_2020`) directly from merged `origin/main @ 06983b0` (`D172`, `D175`, `D176`), wrote the formal writer-side close (not an owner decision) with exact `LL-15` paired noncentral-`t` `MDE_80` / `N_req` bounds, and explicitly named the ONE remaining testable CPTAC question (catalytic kinase-substrate phosphosite pairs predicting matched substrate phosphorylation in an unseen CPTAC cohort); **`05-4`**: explicitly stated in the freshness line below that `cesc_tcga_pan_can_atlas_2018` has `0` prior mentions across all `539` `ext_d*` files on `origin/main @ 06983b0` AND is unique to this package in this round; not changed: **`05-1`** (requires instantiating a Lean 4 theorem at a reported value or labeling it as an algebraic lemma; `D178` is an empirical Python multi-omics and graph-topology package containing zero `.lean` files, so `05-1` does not apply to this package).

## Rule commit seen

Rule commit seen: `06983b0b66da381de1787b559b961937525c2335`

## Files opened

- `results/ext_d172_cptac_proteogenomic_cna_buffering_oos.json`
- `results/ext_d172_cptac_proteogenomic_cna_buffering_oos_summary.psv`
- `results/ext_d175_fresh_3cohort_cptac_cna_buffering_and_topology.json`
- `results/ext_d175_fresh_3cohort_cptac_cna_buffering_and_topology_summary.psv`
- `results/ext_d176_fresh_cptac_phosphoproteome_multimodal_ablation.json`
- `results/ext_d176_fresh_cptac_phosphoproteome_multimodal_ablation_summary.psv`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Part A (`05-3`) — Formal Written Close of the `5`-Cohort `CPTAC` Stoichiometric CNA-Buffering & `32`-Gene OOS-Ablation Family (`D172`, `D175`, `D176`)

- **HEADLINE (`03-4` / `05-3` Random-Panel Null FIRST & Formal Writer-Side Close):** Synthesizing all **`5` distinct human CPTAC cohorts** (`luad_cptac_2020, paad_cptac_2021, brca_cptac_2020, gbm_cptac_2021, brain_cptac_2020`) directly from merged `origin/main @ 06983b0` (`max recompute delta = 4.60e-09`): (1) **CNA Buffering Recovery (`4` CNA+mRNA+Protein cohorts, total `n = 502` tumors, `393` obligate-complex subunit observations)** attains pooled cohort-mean buffering **`+0.2841`** (gene-pooled mean `+0.2727`, median `+0.2560`, `372/393` = `94.7%` positive) against **`+0.1122` (`SD = 0.0066`)** for **`B = 200` expression-matched random same-size non-complex gene sets** (**p <= 1/201 (0.00498, floor set by B=200)**; `4/4` cohorts individually at the `1/201` floor; pooled MWU vs `2771` background observations [mean `+0.0899`]: `p = 1.485e-78`); and (2) **OOS `32`-Gene Abundance-Panel Ablations (`4` cohorts [`luad`, `paad`, `brca`, `gbm`], `8` tasks total)** show **`0/8` tasks beating `B = 200` random same-size `32`-gene panels** after BH-FDR (`0/12` contrasts in `D172` `q_12`, `0/16` contrasts in `D176` `q_16`), with pooled `N = 8` reverse-ablation panel excess over random `32`-gene nulls **`+0.01495`** (`median = +0.00660`, `SD = 0.03098`, wins `5/8`, exact Wilcoxon `p = 0.31250`, `q_6 = 0.37500`, `MDE_80 = ±0.03581`) and forward-ablation panel excess **`+0.00161`** (`median = -0.00511`, `SD = 0.02424`, wins `3/8`, exact Wilcoxon `p = 0.94531`, `q_6 = 0.94531`, `MDE_80 = ±0.02802`).
- **Formal Written Close (`05-3`; Writer-Side Methodological Close, Not an Owner Decision):** Across **`5` CPTAC cohorts**, the stoichiometric CNA-buffering recovery (`4/4` cohorts) and gene-level `32`-gene abundance-panel OOS-ablation family (`0/8` tasks exceeding random panels after BH-FDR) is **FORMALLY CLOSED IN WRITING**. No further gene-level CPTAC CNA-buffering or bulk `32`-gene abundance-panel OOS-ablation sweeps are warranted.
- **ONE Remaining Testable CPTAC Question (`05-3`):** Whether catalytic kinase-substrate phosphosite pairs (rather than gene-level averaged abundance panels) predict matched substrate phosphorylation above expression- and variance-matched random phosphosites in an unseen CPTAC cohort (ucec_cptac_2020 or lusc_cptac_2021).

#### Part A1 — `4`-Cohort CPTAC Obligate-Complex CNA Buffering Recovery Table (`D172` + `D175`, Recomputed from `origin/main` PSVs)

| CPTAC Cohort (`Source`, `n` Tumors) | `n` Complex (`n` Bg) | `mean Buffering` (`Med`, `SD`) | `% Pos` | Bg Mean (`MWU p`, `q_4`) | `B=200` Matched Null (`Mean ± SD`, `Max`) | Matched Null `p` (`q_4`) |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| `luad_cptac_2020` (`D172`, `n=109`) | `79` (`566`) | **`+0.3721`** (`+0.3563`, `0.1327`) | `100.0%` | `+0.1172` (`1.699e-29`, `q=3.399e-29`) | `+0.1431 ± 0.0138` (max `+0.1802`) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) |
| `brca_cptac_2020` (`D175`, `n=122`) | `82` (`549`) | **`+0.3242`** (`+0.3197`, `0.1947`) | `95.1%` | `+0.0865` (`5.490e-22`, `q=7.320e-22`) | `+0.1167 ± 0.0164` (max `+0.1619`) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) |
| `gbm_cptac_2021` (`D175`, `n=98`) | `117` (`883`) | **`+0.3050`** (`+0.2717`, `0.1842`) | `96.6%` | `+0.0958` (`2.542e-30`, `q=1.017e-29`) | `+0.1152 ± 0.0129` (max `+0.1536`) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) |
| `brain_cptac_2020` (`D175`, `n=173`) | `115` (`773`) | **`+0.1349`** (`+0.1416`, `0.1126`) | `88.7%` | `+0.0656` (`9.893e-11`, `q=9.893e-11`) | `+0.0737 ± 0.0085` (max `+0.0971`) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) |
| **POOLED (`4` Cohorts, `n=502`)** | **`393` (`2771`)** | **`+0.2841`** (gene `+0.2727`, med `+0.2560`, SD `0.1830`) | **`94.7%`** | `+0.0899` (`1.485e-78`) | `+0.1122 ± 0.0066` (max `+0.1353`) | **p <= 1/201 (0.00498, floor set by B=200)** |

#### Part A2 — `4`-Cohort, `8`-Task CPTAC OOS Panel-Ablation Synthesis & Exact Paired Noncentral-`t` Power Table (`LL-15` Bracket `[0.5/k, 5.5/k]`; Reverse Ablation FIRST per `02-1`)

| Scope (`N` Tasks) | Contrast (`D172` + `D176` `origin/main`) | Mean `Δρ` (`Med`) | Paired `SD` | Wins (`>0`) | Exact Wilcoxon `p` (`q_BH`, `m=6`) | Exact `MDE_80` (`α=0.05`) | `N_req(+0.02)` (`Pwr@N`) | `N_req(+0.05)` (`Pwr@N`) |
| :--- | :--- | :--- | ---: | :--- | :--- | ---: | :--- | :--- |
| `pooled_cptac_8tasks` (`N=8`) | `Reverse_Ablation__raw_delta_rho` | `+0.06276` (`+0.06229`) | `0.03011` | `8/8` | `0.00781` (`q=0.02344`) | **`±0.03481`** | `20` (`36.8%`) | `6` (`97.9%`) |
| `pooled_cptac_8tasks` (`N=8`) | `Reverse_Ablation__excess_over_rand32` | `+0.01495` (`+0.00660`) | `0.03098` | `5/8` | `0.31250` (`q=0.37500`) | **`±0.03581`** | `21` (`35.2%`) | `6` (`97.3%`) |
| `pooled_cptac_8tasks` (`N=8`) | `Forward_Ablation__raw_delta_rho` | `+0.04119` (`+0.04167`) | `0.02557` | `7/8` | `0.01562` (`q=0.02344`) | **`±0.02956`** | `15` (`47.9%`) | `5` (`99.7%`) |
| `pooled_cptac_8tasks` (`N=8`) | `Forward_Ablation__excess_over_rand32` | `+0.00161` (`-0.00511`) | `0.02424` | `3/8` | `0.94531` (`q=0.94531`) | **`±0.02802`** | `14` (`52.0%`) | `5` (`99.8%`) |
| `pooled_cptac_8tasks` (`N=8`) | `DualAlpha_over_Iso__raw_delta_rho` | `-0.01172` (`-0.00993`) | `0.00794` | `0/8` | `0.01562` (`q=0.02344`) | **`±0.00917`** | `4` (`100.0%`) | `3` (`100.0%`) |
| `pooled_cptac_8tasks` (`N=8`) | `DualAlpha_over_Iso__excess_over_rand32` | `-0.00901` (`-0.00649`) | `0.00896` | `1/8` | `0.01562` (`q=0.02344`) | **`±0.01036`** | `4` (`100.0%`) | `3` (`100.0%`) |
| `D172_4tasks` (`N=4`) | `Reverse_Ablation__excess_over_rand32` | `+0.02425` (`+0.01174`) | `0.04110` | `2/4` | `0.62500` (`q=0.62500`) | **`±0.08745`** | `36` (`10.8%`) | `8` (`39.1%`) |
| `D172_4tasks` (`N=4`) | `Forward_Ablation__excess_over_rand32` | `-0.01671` (`-0.01110`) | `0.01229` | `0/4` | `0.12500` (`q=0.37500`) | **`±0.02616`** | `6` (`59.5%`) | `3` (`99.9%`) |
| `D172_4tasks` (`N=4`) | `DualAlpha_over_Iso__excess_over_rand32` | `-0.01281` (`-0.01391`) | `0.01019` | `0/4` | `0.12500` (`q=0.37500`) | **`±0.02169`** | `5` (`74.1%`) | `3` (`100.0%`) |
| `D176_4tasks` (`N=4`) | `Reverse_Ablation__excess_over_rand32` | `+0.00565` (`+0.00660`) | `0.01787` | `3/4` | `0.62500` (`q=0.62500`) | **`±0.03802`** | `9` (`34.4%`) | `4` (`94.7%`) |
| `D176_4tasks` (`N=4`) | `Forward_Ablation__excess_over_rand32` | `+0.01993` (`+0.01918`) | `0.01802` | `3/4` | `0.25000` (`q=0.37500`) | **`±0.03835`** | `9` (`34.0%`) | `4` (`94.4%`) |
| `D176_4tasks` (`N=4`) | `DualAlpha_over_Iso__excess_over_rand32` | `-0.00521` (`-0.00358`) | `0.00670` | `1/4` | `0.25000` (`q=0.37500`) | **`±0.01425`** | `4` (`96.6%`) | `3` (`100.0%`) |

### 2. Part B (`05-2` Pre-Declared Directional Tests & `05-4` Unique Fresh Cohort) — Live Human `TCGA-CESC` (`cesc_tcga_pan_can_atlas_2018`, `n = 290` Unique Patients)

- **Freshness & Round-Uniqueness Line (`05-4`):** `cesc_tcga_pan_can_atlas_2018` — 0 prior mentions across all 539 ext_d* files on origin/main @ 06983b0; cohort is unique to this package in this round (not shared with any other round package).
- **HEADLINE (`03-4` / `LL-16` Random-Gene Null FIRST & `05-2` Pre-Declared Tails):** On exact matched-density `5%` positive-Spearman gene graphs (`|V| = 907` complete 3-layer genes, `|E(G_mRNA)| == |E(G_Meth)| == 20544`), (1) **Test 1 (`one-sided upper: Delta_kappa_F2(mRNA - Meth) > 0, P(null >= obs)`)** finds that **`66` Ribosomal subunits (`RPL`+`RPS`)** attain **`mean Δκ_F2(mRNA - Meth) = +71.1905`** (`median = +73.1735`, `SD = 40.5901`, `63/66` = `95.5%` positive) against **`mean +2.6491` (`SD = 3.2937`)** for **`B = 200` expression-matched random same-size background gene sets** (declared upper-tail **p <= 1/201 (0.00498, floor set by B=200)**, `q_2 = 0.00498`, MWU vs `750` background genes [mean `+5.5671`]: `p = 2.460e-28`; classification: **`supports declared upper tail (empirical p < 0.05)`**); and (2) **Test 2 (`one-sided lower: rho(Meth, mRNA) < 0, P(null <= obs)`)** finds that **`44` curated epigenetic-silencing / tumor-suppressor genes** attain **`mean ρ(Meth, mRNA) = -0.1922`** (`median = -0.1906`, `SD = 0.1919`, `36/44` = `81.8%` negative) against **`mean -0.0876` (`SD = 0.0269`)** for **`B = 200` expression-matched random same-size background gene sets** (declared lower-tail **p <= 1/201 (0.00498, floor set by B=200)**, `q_2 = 0.00498`, MWU vs `750` background genes [mean `-0.0788`]: `p = 8.409e-05`; classification: **`supports declared lower tail (empirical p < 0.05)`**).
- **Opposite-Tail Disclosure (`05-2`) & Secondary Readouts (Exploratory):** For Test 1, opposite (lower) tail empirical `p = 1.00000 (rank #201/201)` (explicitly exploratory only); within-set induced `Δκ_F2 = +108.8986`, induced density shift `Δd = +0.7977`, and local clustering shift `ΔC = +0.1400`. For Test 2, opposite (upper) tail empirical `p = 1.00000 (rank #201/201)` (exploratory only), and `mean ρ(CNA, mRNA) = +0.1608`. Secondary exploratory Proteasome+Chaperonin reference (`n = 47`): `mean Δκ_F2 = +5.8107` (`med = +1.5598`, MWU `p = 0.83776`, `mean ρ(Meth, mRNA) = +0.0223`).

| Pre-Declared Test (`m = 2` BH-FDR) | Declared Tail (`05-2`) | `n` Genes | Observed Mean (`Med`, `SD`) | Direction Count | Bg Mean (`MWU p`) | `B=200` Matched Null (`Mean ± SD`) | Declared-Tail `p` (`q_2`) | Classification |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- | :--- | :--- |
| Test 1: `Ribosome_RPL_RPS` (`Δκ_F2 = κ(mRNA) - κ(Meth)`) | Upper (`> 0`) | `66` | **`+71.1905`** (`+73.1735`, `40.5901`) | `63/66` (`95.5%` `>0`) | `+5.5671` (`2.460e-28`) | `+2.6491 ± 3.2937` | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) | `supports declared upper tail (empirical p < 0.05)` |
| Test 2: `Epigenetic_Silencing_Panel` (`ρ(Meth, mRNA)`) | Lower (`< 0`) | `44` | **`-0.1922`** (`-0.1906`, `0.1919`) | `36/44` (`81.8%` `<0`) | `-0.0788` (`8.409e-05`) | `-0.0876 ± 0.0269` | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) | `supports declared lower tail (empirical p < 0.05)` |

### 3. Live cBioPortal Provenance (`15-3`, `26-3`) & Verification Tally (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **Live `cesc_tcga_pan_can_atlas_2018` Provenance (`User-Agent: Python-urllib/3.11`, `seed = 178202612`):** `clinicalDataType = PATIENT` returned `10956` rows across `2` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = SAMPLE` returned `5613` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`). 3-way sample intersection (`mRNA = 294`, `HM450 = 297`, `CNA = 293`): `290` samples -> **`290` unique patients (`1:1` deduplicated)**. Promoter catalog (`cesc_tcga_pan_can_atlas_2018_methylation_hm27_hm450_merge`): `22601` probes queried live on `cesc_tcga_pan_can_atlas_2018_methylation_hm450`. Complete 3-layer universe: **`907` genes** (`66` Ribosome + `47` Proteasome/Chaperonin + `44` Epigenetic-Silencing panel + `750` Background). Expression matching: Test 1 Ribosome mean `12.73` vs matched null `11.53` (overall bg `7.21`); Test 2 Epigenetic panel mean `6.91` vs matched null `7.07`.

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | cesc_tcga_pan_can_atlas_2018 has 0 prior ext_d* mentions on origin/main, live paginated clinical-data (PATIENT & SAMPLE, truncated=False, 15-3), and 1:1 unique patients | `PASS` |
| `F2` | Falsifiable (`counted`) | Part A exact origin/main D172/D175/D176 PSV-to-JSON recomputation parity (< 1e-5) and LL-15 bracketed [0.5/k, 5.5/k] noncentral-t MDE_80 finite across all 12 power rows | `PASS` |
| `F3` | Falsifiable (`counted`) | Strict gene-set disjointness (Ribosome, Proteasome/Chaperonin, Epigenetic panel, Background), >= 600 complete 3-layer CESC genes, and KDE expression-matching shifts matched null toward Ribosome | `PASS` |
| `F4` | Falsifiable (`counted`) | Exact matched-density graph invariants (|E(G_mRNA)| == |E(G_Meth)|, symmetric, 0 diagonal) AND sample-shuffle null sentinel collapses epigenetic rho(Meth, mRNA) to |mean| < 0.05 | `PASS` |
| `F5` | Falsifiable (`counted`) | Exact parity between vectorized A@A Forman-Ricci 2-simplex curvature + clustering and independent pure-Python set-intersection traversal across both CESC graphs (max |diff| < 1e-12) | `PASS` |
| `F6` | Falsifiable (`counted`) | Programmatic 24-1 anti-duplicate PSV check (0 violations), lowercase is_control (21-3), and library_warnings_captured == 0 | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent PSV-to-JSON disk recomputation across ALL CESC gene rows and ALL 400 matched-null draws (max |delta| < 1e-8, 0 rank mismatches, 24-2) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero host paths or identity tokens in embedded script, valid 64-hex SHA-256 self-digest, and byte-for-byte render_facts_md parity | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Augmented Forman-Ricci kappa_F2 = 4 - deg(u) - deg(v) + 3*tri(u,v) on K_m equals m | `PASS` |
| `S2` | Z3 (`counted_in_falsifiable_tally=False`) | On any triangle-free edge (tri=0, deg>=1), Forman-Ricci curvature satisfies kappa_F2 <= 2 | `PASS` |
| `S3` | Z3 (`counted_in_falsifiable_tally=False`) | Triangle bound tri(u,v) <= min(deg(u)-1, deg(v)-1) implies kappa_F2(u,v) <= min(deg(u), deg(v)) + 1 | `PASS` |
| `S4` | SymPy (`counted_in_falsifiable_tally=False`) | Paired noncentral-t noncentrality parameter delta*sqrt(N)/sd doubles exactly at 4*N | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical p = r/(B+1) at B=200 satisfies 1/201 <= p <= 1 for all 1 <= r <= 201 | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR adjusted q_i = min(1, p_i*m/rank) satisfies p_i <= q_i <= 1 | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Local clustering coefficient C(u) = 2*e_N/(d*(d-1)) lies strictly in [0, 1] | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | Spearman correlation bounds [-1, 1] guarantee buffering_index in [-2, 2] | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Sample-shuffle null sentinel (`F4`): observed epigenetic-panel `mean ρ(Meth, mRNA) = -0.1922` collapses to `-0.0141 ± 0.0714` under independent patient shuffling. Pure-Python brute-force Forman–Ricci & clustering parity (`F5`): `max |diff| = 0.00e+00`. Full PSV-to-JSON disk recomputation (`F7`): `max |delta| = 6.50e-10`, `rank_mismatches = 0`. Embedded script SHA-256: `4e2df4c58c8f2752ce3e99ecf16ef986ed7260229909505d591ac7d685861226`.

## Opposite findings

1. **Part A CPTAC `32`-Gene Abundance-Panel OOS-Ablations Show Zero Panel-Specific Lift Over Random Same-Size Gene Sets (`05-3`):** Across `4` CPTAC OOS cohorts (`8` tasks), `0/8` tasks beat `B = 200` random `32`-gene panels after BH-FDR; pooled reverse-ablation panel excess is `+0.01495` (`MDE_80 = ±0.03581`, `N_req(+0.02) = 21` tasks), forward-ablation excess is `+0.00161` (`MDE_80 = ±0.02802`, `N_req(+0.02) = 14` tasks), and Dual-Alpha excess over Isotropic Ridge is `-0.00901` (`wins = 1/8`). Meanwhile, Part A1 CNA buffering (`372/393` positive across `4/4` cohorts) is a recovery of a published mechanism (Goncalves et al. 2017), not a new mechanism.
2. **Part B `TCGA-CESC` Ribosomal Expression Ceiling & Single-Probe Promoter Methylation Limits:** Cytosolic ribosomal subunits (`mean log2-mRNA = 12.73`) sit above the non-complex background ceiling (matched-null mean `11.53` vs overall background `7.21`), so KDE expression matching narrows but cannot fully eliminate the abundance gap. Furthermore, mapping each gene to one deterministic promoter CpG probe (`TSS200`/`TSS1500`/`1stExon`/`5'UTR` priority) omits distal enhancer CpGs and gene-body methylation effects.
3. **Part B Pre-Declared Tail Discipline (`05-2`) & Cervical Tumor Purity Confounding:** Test 1 (`Δκ_F2 = +71.1905` vs matched null `+2.6491`, declared upper-tail `p <= 1/201 (0.00498, floor set by B=200)`) and Test 2 (`ρ(Meth, mRNA) = -0.1922` vs matched null `-0.0876`, declared lower-tail `p <= 1/201 (0.00498, floor set by B=200)`) are bulk `TCGA-CESC` tumor correlations that mix squamous vs adenocarcinoma histology, HPV integration state, and immune/stromal infiltration.

## Exploratory

- **Scope & Research-Only Notice:** `D178` is a `not human-checked`, strictly exploratory computational research package closing the `5`-cohort CPTAC buffering/ablation family in writing (`05-3`, writer-side close) and testing pre-declared directional topology and epigenetic-silencing hypotheses on fresh unique `TCGA-CESC` (`cesc_tcga_pan_can_atlas_2018`, `05-2`, `05-4`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `49.19s`.

## Corrections after review

*Round REV-2026-12-07-07, written by a language model (Claude); not a human review.*

- **Checked at source and correct:** Part A recomputes from `D172`, `D175`, `D176` on `main` (cohort means `+0.3721`, `+0.3242`, `+0.3050`, `+0.1349` give `+0.2841`; `79 + 314 = 393` complex-gene rows, `293 + 79 = 372` positive). Part B: `cesc_tcga_pan_can_atlas_2018` has `297` samples and `290` in the CNA ∩ mRNA ∩ HM450 intersection on cBioPortal; no earlier `ext_d*` file mentions it; `|E| = 20544` is `5 %` of `C(907,2)`; the gene rows recompute to the stated Test 1 (`+71.1905`, `63/66` positive, null `+2.6491 ± 3.2937`) and Test 2 (`-0.1922`, `36/44` negative, null `-0.0876 ± 0.0269`).
- **Reading (`05-3` close):** the close of the `CPTAC` family is the writer's, not an owner decision.
- **Part B is two known facts, not two findings.** Ribosomal genes are one co-regulated module: their mRNA graph has more triangles than their methylation graph by construction, and an expression-matched random set is not a co-regulated module. Promoter methylation anticorrelating with expression in silenced genes is established biology. Both pass their pre-declared tails; read them as recoveries.
- **Not re-run:** the curvature graphs and the `400` matched null draws from the raw matrices.
