# Loop D175 Facts — Cross-Organ **Recovery** of Obligate-Complex Stoichiometric DNA CNA-to-Protein Buffering and New Matched-Density Forman–Ricci 2-Simplex Curvature Test (`Δκ_F2 = κ_F2(Protein) - κ_F2(mRNA)`) Across Three 100% Fresh Human `CPTAC` Cohorts (`brca_cptac_2020`, `gbm_cptac_2021`, `brain_cptac_2020`; `0` Prior `ext_d*` Mentions) vs `B = 200` Expression-Matched Nulls (`ext/D175`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-07. **PSV Filter (`21-3` & `24-2`):** `ext_d175_fresh_3cohort_cptac_cna_buffering_and_topology_summary.psv` holds `6261` rows with lowercase boolean `is_control` (`true`/`false`): `5061` primary rows (`is_control == false`, including ALL `314` obligate-complex gene rows and ALL `2205` non-complex background gene rows for both Part A buffering and Part B topology) and `1200` expression-matched random same-size gene-set null control rows (`is_control == true`: `600` `partA_buffering_matched_null_draw` and `600` `partB_topology_matched_null_draw`; `0` duplicate key rows per `24-1`); filter `is_control == false` before aggregating primary metrics. All multi-test families apply `multiplicity (BH-FDR multiple-testing correction)`. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-07-03 (carried forward by REV-2026-12-07-04 / `04-1`) — changed: **`03-2`**: explicitly placed the word **recovery** in both the title and the VERY FIRST headline sentence of Part A (treating obligate-complex stoichiometric CNA-to-protein buffering as a known biological association [Goncalves et al. 2017] recovered across `3` previously unused human CPTAC organs: `brca_cptac_2020`, `gbm_cptac_2021`, `brain_cptac_2020`, `0` prior `ext_d*` mentions on `origin/main`), AND explicitly stated in the opening paragraph what would be required for the owner to call a result **new** (specifically tested in Part B's matched-density Forman–Ricci 2-simplex curvature shift `Δκ_F2 = κ_F2(Protein) - κ_F2(mRNA)`); **`03-4`**: placed the `B = 200` expression-matched random same-size gene-set null comparison in the VERY FIRST headline sentence of BOTH Part A and Part B; **`04-1`**: answered all four `REV-2026-12-07-03` items (`03-1`..`03-4`) explicitly here; not changed: **`03-1`** (asks to close or power-analyze the CCLE mutation-plus-RNA family from `D168`/`D170`; `D175` studies three fresh human CPTAC proteogenomic cohorts with zero CCLE cell-line data); **`03-3`** (asks to tie any new Lean module to a reported number in a merged package; `D175` is a Python proteogenomics/topology package with zero `.lean` files).

## Rule commit seen

Rule commit seen: `8ccb6612fed560edad6372bd96ca6abb5ec6546c`

## Files opened

- `results/review-feedback/FEEDBACK-REV-2026-12-07-03.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-07-04.md`
- `results/ext_d172_cptac_proteogenomic_cna_buffering_oos_facts.md`
- `results/ext_d172_cptac_proteogenomic_cna_buffering_oos.json`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Part A Executive Headline (`03-2` Explicit Recovery Framing + `03-4` Random-Gene Null FIRST) — 3-Organ Independent **Recovery** of Obligate-Complex Stoichiometric DNA CNA Buffering

- **HEADLINE (`03-2` Recovery & `03-4` Matched-Null FIRST):** Across **`3` 100% fresh human CPTAC proteogenomic cohorts** (`brca_cptac_2020` `n = 122`, `gbm_cptac_2021` `n = 98`, `brain_cptac_2020` `n = 173`; `0` prior `ext_d*` mentions across `527` `origin/main` files), Part A is an independent cross-organ **recovery** of known obligate-complex stoichiometric CNA-to-protein buffering (Goncalves et al. 2017; previously recovered on reused `luad_cptac_2020` in `D172`): obligate multi-subunit complexes (`314` total complete 3-way gene-cohort observations; `293/314` = `93.3%` positive) achieve a 3-cohort mean **`buffering_index = +0.2547`** (pooled gene mean `+0.2477`, median `+0.2205`) against **`mean +0.1019` (`SD = 0.0072`)** for **`B = 200` expression-matched random same-size non-complex gene sets** (**p <= 1/201 (0.00498, floor set by B=200)**; pooled two-sided MWU vs `2205` non-complex background gene observations [mean `+0.0829`]: `p = 5.369e-55`).
- **What Would Be Required for the Owner to Call a Result New (`03-2`):** Because Part A confirms a published post-transcriptional attenuation mechanism (`ρ(CNA, mRNA) - ρ(CNA, Protein) > 0` in obligate complexes) even though all `3` CPTAC cohorts are 100% unseen in this repository, Part A remains a **recovery**. For the owner to treat an empirical result here as **new**, it must test a structural/topological prediction not reducible to univariate buffering, survive **`B = 200` expression-matched random same-size gene-set nulls** on matched-density graphs across unseen organs, and pass BH-FDR multiplicity correction — which is tested directly in **Part B** below.

| Fresh CPTAC Cohort (`n` 3-Way Tumors) | `n` Complex (`n` Bg) | `mean ρ(CNA, mRNA)` | `mean ρ(CNA, Prot)` | `mean ρ(mRNA, Prot)` | `mean Buffering` (`Med`, `SD`) | `% Pos` | Bg Mean (`MWU p`, `q_3`) | `B=200` Matched Null (`Mean ± SD`, `Max`) | Matched Null `p` (`q_3`) |
| :--- | :--- | ---: | ---: | ---: | :--- | ---: | :--- | :--- | :--- |
| `brca_cptac_2020` (`n=122`) | `82` (`549`) | `+0.3693` | `+0.0451` | `+0.0682` | **`+0.3242`** (`+0.3197`, `0.1947`) | `95.1%` | `+0.0865` (`5.49e-22`, `q=8.23e-22`) | `+0.1167 ± 0.0164` (max `+0.1619`) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) |
| `gbm_cptac_2021` (`n=98`) | `117` (`883`) | `+0.3788` | `+0.0738` | `+0.2183` | **`+0.3050`** (`+0.2717`, `0.1842`) | `96.6%` | `+0.0958` (`2.54e-30`, `q=7.63e-30`) | `+0.1152 ± 0.0129` (max `+0.1536`) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) |
| `brain_cptac_2020` (`n=173`) | `115` (`773`) | `+0.1578` | `+0.0228` | `+0.2918` | **`+0.1349`** (`+0.1416`, `0.1126`) | `88.7%` | `+0.0656` (`9.89e-11`, `q=9.89e-11`) | `+0.0737 ± 0.0085` (max `+0.0971`) | p <= 1/201 (0.00498, floor set by B=200) (`q=0.00498`) |
| **POOLED (`3` Fresh Organs, `n=393`)** | **`314` (`2205`)** | `+0.2954` | `+0.0476` | `+0.2060` | **`+0.2547`** (gene `+0.2477`) | **`93.3%`** | `+0.0829` (`5.37e-55`) | `+0.1019 ± 0.0072` (max `+0.1272`) | **p <= 1/201 (0.00498, floor set by B=200)** |

### 2. Part B Executive Headline (`03-4` Random-Gene Null FIRST) — New `OrgaComplex` Pillar 1/3 Topological Test: Matched-Density Forman–Ricci 2-Simplex Curvature Shift (`Δκ_F2 = κ_F2(Protein) - κ_F2(mRNA)`)

- **HEADLINE (`03-4` / `LL-16` Named Obligate Complexes vs `B = 200` Expression-Matched Random Same-Size Gene Sets FIRST):** On exact matched-density (`5%` top positive Spearman edges; identical node set `V_c` and identical edge count `|E(G_Prot)| == |E(G_mRNA)|` in all `3` cohorts), obligate complex subunits show a 3-cohort mean node-level Forman–Ricci 2-simplex curvature shift of **`mean Δκ_F2(Prot - mRNA) = -8.7927`** (pooled gene mean `-10.0642`, median `-12.2775`, `123/314` = `39.2%` positive) against **`mean +4.9013` (`SD = 1.6350`)** for **`B = 200` expression-matched random same-size non-complex gene sets** (**p = 1.00000 (rank #201/201)**; pooled MWU vs `2205` background observations [mean `+3.7952`]: `p = 1.839e-09`), which does NOT consistently exceed the B = 200 expression-matched random same-size gene-set null (passing at empirical p < 0.05 in 0/3 organs; pooled p = 1.00000 (rank #201/201)).
- **Secondary Topological Readouts (Within-Set Induced `Δκ_F2`, Induced Edge Density Shift `Δd`, and Local Clustering Shift `ΔC`):** Across the `3` fresh organs, within-set induced edge Forman–Ricci shift `Δκ_F2_within` averages **`-21.6333`** (vs `B = 200` expression-matched null mean `+8.7807`, passing at `p < 0.05` in `0/3` cohorts), within-set edge density shifts by `mean Δd = -0.1033`, and local clustering coefficient shifts by `mean ΔC = +0.0122` (vs matched null `+0.0439`).

| Fresh CPTAC Cohort (`|V|`, `|E|` exact match) | `mean κ_F2(mRNA)` | `mean κ_F2(Prot)` | `mean Δκ_F2` (`Med`, `SD`, `% Pos`) | Bg `Δκ_F2` (`MWU p`, `q_3`) | `B=200` Matched Null `Δκ_F2` (`Mean ± SD`) | Matched Null `p` (`q_3`) | Within-Set `Δκ_F2` (Null Mean, `p`) | `ΔC` Clust (Null Mean, `p`) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `brca_cptac_2020` (`631`, `9938`) | `-11.392` | `-8.857` | **`+2.535`** (`+1.670`, `21.920`, `56.1%`) | `+6.568` (`1.13e-01`, `q=1.13e-01`) | `+5.598 ± 2.023` | p = 0.95025 (rank #191/201) (`q=1.00000`) | `+1.371` (`+8.594`, `0.9154`) | `-0.0204` (`+0.0315`, `0.9851`) |
| `gbm_cptac_2021` (`1000`, `24975`) | `-0.215` | `-21.739` | **`-21.524`** (`-26.302`, `42.987`, `29.1%`) | `+4.650` (`1.05e-08`, `q=3.14e-08`) | `+6.505 ± 3.816` | p = 1.00000 (rank #201/201) (`q=1.00000`) | `-38.801` (`+15.416`, `1.0000`) | `+0.0166` (`+0.0624`, `0.9552`) |
| `brain_cptac_2020` (`888`, `19691`) | `+11.841` | `+4.453` | **`-7.388`** (`-22.135`, `39.612`, `37.4%`) | `+0.850` (`2.06e-03`, `q=3.09e-03`) | `+2.601 ± 2.551` | p = 1.00000 (rank #201/201) (`q=1.00000`) | `-27.469` (`+2.332`, `1.0000`) | `+0.0405` (`+0.0378`, `0.4478`) |

### 3. Per-Complex-Family Breakdown Across All `3` Fresh CPTAC Organs (`m = 4` Within-Cohort BH-FDR)

| Cohort | Obligate Complex Family (`n` Genes) | `mean ρ(CNA,mRNA)` | `mean ρ(CNA,Prot)` | `mean Buffering` (`% Pos`) | Buffering MWU `p` (`q_4`) | `mean Δκ_F2` (`% Pos`) | `Δκ_F2` MWU `p` (`q_4`) | `mean ΔC` |
| :--- | :--- | ---: | ---: | :--- | :--- | :--- | :--- | ---: |
| `brca_cptac_2020` | `Ribosome_60S_RPL` (`36`) | `+0.3511` | `+0.0113` | `+0.3397` (`97.2%`) | `1.75e-11` (`q=6.99e-11`) | `+0.191` (`50.0%`) | `8.83e-02` (`q=3.04e-01`) | `-0.0651` |
| `brca_cptac_2020` | `Ribosome_40S_RPS` (`22`) | `+0.2955` | `+0.0125` | `+0.2830` (`90.9%`) | `1.16e-06` (`q=1.98e-06`) | `+0.070` (`50.0%`) | `1.52e-01` (`q=3.04e-01`) | `+0.0360` |
| `brca_cptac_2020` | `Proteasome_26S_PSM` (`17`) | `+0.4567` | `+0.0920` | `+0.3646` (`94.1%`) | `1.49e-06` (`q=1.98e-06`) | `+7.343` (`64.7%`) | `9.28e-01` (`q=9.28e-01`) | `-0.0150` |
| `brca_cptac_2020` | `Chaperonin_CCT` (`7`) | `+0.4833` | `+0.2077` | `+0.2755` (`100.0%`) | `6.13e-04` (`q=6.13e-04`) | `+10.657` (`85.7%`) | `5.35e-01` (`q=7.13e-01`) | `+0.0196` |
| `gbm_cptac_2021` | `Ribosome_60S_RPL` (`45`) | `+0.3402` | `+0.0680` | `+0.2721` (`95.6%`) | `2.06e-11` (`q=4.12e-11`) | `-45.918` (`0.0%`) | `2.77e-14` (`q=1.11e-13`) | `-0.1340` |
| `gbm_cptac_2021` | `Ribosome_40S_RPS` (`32`) | `+0.3571` | `+0.0235` | `+0.3336` (`96.9%`) | `3.54e-11` (`q=4.72e-11`) | `-38.742` (`9.4%`) | `1.13e-07` (`q=2.27e-07`) | `-0.1121` |
| `gbm_cptac_2021` | `Proteasome_26S_PSM` (`33`) | `+0.4632` | `+0.1208` | `+0.3424` (`100.0%`) | `1.26e-12` (`q=5.03e-12`) | `+12.802` (`72.7%`) | `1.12e-01` (`q=1.12e-01`) | `+0.2257` |
| `gbm_cptac_2021` | `Chaperonin_CCT` (`7`) | `+0.3279` | `+0.1186` | `+0.2093` (`85.7%`) | `2.26e-02` (`q=2.26e-02`) | `+52.172` (`100.0%`) | `3.80e-03` (`q=5.06e-03`) | `+0.5874` |
| `brain_cptac_2020` | `Ribosome_60S_RPL` (`43`) | `+0.1323` | `-0.0131` | `+0.1454` (`93.0%`) | `2.18e-06` (`q=8.71e-06`) | `-33.756` (`2.3%`) | `6.36e-14` (`q=1.85e-13`) | `-0.0035` |
| `brain_cptac_2020` | `Ribosome_40S_RPS` (`31`) | `+0.1231` | `+0.0092` | `+0.1138` (`77.4%`) | `1.03e-02` (`q=1.03e-02`) | `-31.768` (`3.2%`) | `6.65e-10` (`q=8.87e-10`) | `-0.0222` |
| `brain_cptac_2020` | `Proteasome_26S_PSM` (`34`) | `+0.2009` | `+0.0747` | `+0.1263` (`91.2%`) | `1.84e-03` (`q=2.45e-03`) | `+42.724` (`100.0%`) | `9.26e-14` (`q=1.85e-13`) | `+0.1420` |
| `brain_cptac_2020` | `Chaperonin_CCT` (`7`) | `+0.2578` | `+0.0520` | `+0.2059` (`100.0%`) | `1.04e-04` (`q=2.07e-04`) | `+19.149` (`100.0%`) | `2.96e-02` (`q=2.96e-02`) | `+0.0960` |

### 4. Live cBioPortal Provenance (`15-3`, `26-3`) & Verification Tally (`8/8` Falsifiable + `8/8` SymPy/Z3 Separate)

- **`brca_cptac_2020` (Breast (CPTAC BRCA 2020)):** `0` prior `ext_d*` mentions; `clinicalDataType = PATIENT` returned `2849` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = SAMPLE` returned `1432` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `log2CNA ∩ mRNA ∩ Protein = 122` tumors (`82` complete complex + `549` complete non-complex background = `631` nodes); expression matching: complex mean `7.74`, matched-null mean `6.08 ± 0.14` vs overall background `4.39` (`shift = +1.69`).
- **`gbm_cptac_2021` (Adult Brain GBM (CPTAC GBM 2021)):** `0` prior `ext_d*` mentions; `clinicalDataType = PATIENT` returned `1900` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = SAMPLE` returned `947` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `log2CNA ∩ mRNA ∩ Protein = 98` tumors (`117` complete complex + `883` complete non-complex background = `1000` nodes); expression matching: complex mean `19.59`, matched-null mean `18.65 ± 0.11` vs overall background `17.64` (`shift = +1.02`).
- **`brain_cptac_2020` (Pediatric Brain (CPTAC/CHOP 2020)):** `0` prior `ext_d*` mentions; `clinicalDataType = PATIENT` returned `4343` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `clinicalDataType = SAMPLE` returned `4815` rows across `1` page(s) (`pageSize = 10000`, `truncated = False`); `log2CNA ∩ mRNA ∩ Protein = 173` tumors (`115` complete complex + `773` complete non-complex background = `888` nodes); expression matching: complex mean `7.37`, matched-null mean `5.27 ± 0.12` vs overall background `4.14` (`shift = +1.13`).

| ID | Category | Check Description | Status |
| :--- | :--- | :--- | :--- |
| `F1` | Falsifiable (`counted`) | All 3 CPTAC cohorts (brca_cptac_2020, gbm_cptac_2021, brain_cptac_2020) have 0 prior ext_d* mentions on origin/main AND live paginated clinical-data (PATIENT & SAMPLE, truncated=False, 15-3) | `PASS` |
| `F2` | Falsifiable (`counted`) | Strict complex-vs-background gene disjointness and >= 500 100%-complete 3-way non-complex background genes plus >= 50 complete obligate complex genes in EVERY cohort | `PASS` |
| `F3` | Falsifiable (`counted`) | Expression-matching sanity in all 3 cohorts: KDE-matched random non-complex draws shift mean mRNA strictly above overall background (> +0.5 log2 units in every cohort) | `PASS` |
| `F4` | Falsifiable (`counted`) | Exact matched-density graph invariants (|E(G_Prot)| == |E(G_mRNA)|, symmetric, 0 diagonal in all 3 cohorts) AND sample-permutation null sentinel collapses mean buffering to |mean| < 0.05 | `PASS` |
| `F5` | Falsifiable (`counted`) | Exact parity between vectorized A@A Forman-Ricci 2-simplex curvature + local clustering and independent pure-Python set-intersection traversal across all 6 cohort graphs (max |diff| < 1e-12) | `PASS` |
| `F6` | Falsifiable (`counted`) | Programmatic 24-1 anti-duplicate PSV check (0 violations), lowercase is_control (21-3), and library_warnings_captured == 0 | `PASS` |
| `F7` | Falsifiable (`counted`) | Independent PSV-to-JSON disk recomputation across ALL 314 complex genes, 2205 background genes, 600 buffering nulls, and 600 Forman-Ricci nulls (max |delta| < 1e-5, 0 rank mismatches, 24-2) | `PASS` |
| `F8` | Falsifiable (`counted`) | Zero host paths in embedded script and valid 64-hex SHA-256 self-digest | `PASS` |
| `S1` | SymPy (`counted_in_falsifiable_tally=False`) | Augmented Forman-Ricci curvature kappa_F2 = 4 - deg(u) - deg(v) + 3*tri(u,v) on any edge of K_m equals m | `PASS` |
| `S2` | Z3 (`counted_in_falsifiable_tally=False`) | On any triangle-free edge (tri=0, deg>=1), Forman-Ricci curvature satisfies kappa_F2 <= 2 | `PASS` |
| `S3` | Z3 (`counted_in_falsifiable_tally=False`) | Triangle bound tri(u,v) <= min(deg(u)-1, deg(v)-1) implies kappa_F2(u,v) <= min(deg(u), deg(v)) + 1 | `PASS` |
| `S4` | SymPy (`counted_in_falsifiable_tally=False`) | Buffering index rho(CNA,mRNA) - rho(CNA,Protein) is exact antisymmetric difference | `PASS` |
| `S5` | Z3 (`counted_in_falsifiable_tally=False`) | Spearman bounds [-1, 1] guarantee buffering_index in [-2, 2] | `PASS` |
| `S6` | Z3 (`counted_in_falsifiable_tally=False`) | Local clustering coefficient C(u) = 2*e_N/(d*(d-1)) is strictly bounded in [0, 1] | `PASS` |
| `S7` | Z3 (`counted_in_falsifiable_tally=False`) | Empirical p = r/(B+1) at B=200 satisfies 1/201 <= p <= 1 for all 1 <= r <= 201 | `PASS` |
| `S8` | Z3 (`counted_in_falsifiable_tally=False`) | BH-FDR adjusted q_i = min(1, p_i*m/rank) satisfies p_i <= q_i <= 1 | `PASS` |

Totals: **`8/8` falsifiable checks PASS**; **`8/8` independent SymPy/Z3 algebraic specs PASS** (excluded from falsifiable tally). `library_warnings_captured = 0`. Sample-permutation null sentinel (`F4`, `brca_cptac_2020`): observed mean buffering `+0.3242` collapses to `+0.0246 ± 0.1368` under independent patient permutation. Pure-Python set-intersection Forman–Ricci & clustering parity (`F5`): `max |diff| = 0.00e+00` across all `6` graphs. Full PSV-to-JSON disk recomputation (`F7`): `max |delta| = 3.53e-10`, `rank_mismatches = 0`. Embedded script SHA-256: `e380553e940294da7c86d5261ead93695e0abe60743136926a91390c254b30a0`.

## Opposite findings

1. **Part A Is a Cross-Organ Recovery of a Known Biological Phenomenon (`03-2`), Not a New Mechanism:** Although all `3` CPTAC cohorts (`brca_cptac_2020`, `gbm_cptac_2021`, `brain_cptac_2020`) have `0` prior `ext_d*` mentions on `origin/main` and consistently confirm stoichiometric CNA-to-protein buffering (`293/314` = `93.3%` positive, mean `+0.2547` vs matched null `+0.1019`), post-transcriptional attenuation of copy-number alterations in obligate protein complexes was established by Goncalves et al. (2017) and previously recovered on `luad_cptac_2020` in `D172`.
2. **Part B Forman–Ricci Curvature Shift (`Δκ_F2`) Depends on Transcriptional Co-Regulation Baseline & Cohort Heterogeneity:** Because cytosolic ribosomal subunits (`RPL*`/`RPS*`) are already tightly co-transcribed at the mRNA level in bulk tumors (`complex mean κ_F2(mRNA)` ranges from `-11.39` to `+11.84`), the incremental Protein-minus-mRNA curvature shift `Δκ_F2` varies across organs (`brca_cptac_2020`: `+2.535` vs null `+5.598`; `gbm_cptac_2021`: `-21.524` vs null `+6.505`; `brain_cptac_2020`: `-7.388` vs null `+2.601`). Additionally, `brain_cptac_2020` pools multiple pediatric brain tumor histologies (`n = 173`), which increases genome-wide co-expression correlation variance.
3. **Ribosomal Expression Ceiling Bound for Non-Complex Matched Nulls:** Even with KDE expression-weighted sampling shifting matched-null mRNA means upward by `+1.02` to `+1.69` log2 units above overall background, cytosolic ribosomal transcripts sit at the extreme upper tail of human mRNA abundance, leaving a residual expression gap between complex subunits and non-complex background genes (transparently quantified per cohort above).

## Exploratory

- **Scope & Research-Only Notice:** `D175` is a `not human-checked`, strictly exploratory computational research package analyzing three live public human CPTAC proteogenomic cohorts (`brca_cptac_2020`, `gbm_cptac_2021`, `brain_cptac_2020`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims are made, and zero NHANES data were accessed. Runtime: `131.91s`.

## Corrections after review

*Round REV-2026-12-07-05, written by a language model (Claude); not a human review.*

- **Checked at source and correct:** none of `brca_cptac_2020`, `gbm_cptac_2021` or `brain_cptac_2020` appears in any `ext_d*` file on `main`; cohort sizes at cBioPortal (`brca` `122`, `gbm` `98` with log2CNA, mRNA and protein for `CCT2`, `brain` `173` with CNA, mRNA and protein); Part A recomputes from the `314` gene rows to a pooled gene buffering mean `+0.2477` (median `+0.2205`, `293/314` positive), per-cohort means `+0.3242`, `+0.3050`, `+0.1349`, background mean `+0.0829` over `2205` genes, and `+0.2547` is the mean of the three cohort means.
- **Part A is a recovery, as the package says:** a published association (obligate-complex protein buffering) reproduced in three more organs. It adds a cohort count, not a mechanism.
- **Part B is a null in the opposite direction, and "does not exceed" understates it.** The observed shift of Forman-Ricci curvature (`-8.79`) is below the random-set mean (`+4.90`) and below all `200` draws (`rank 201/201`) in `2` of `3` cohorts. The pre-declared direction (complexes above random) is not met; a lower-tail result was not pre-declared, so it is a description, not a finding. Not tested at the other tail.
- **Cohort overlap inside this round:** `D176` uses `brca_cptac_2020` and `gbm_cptac_2021` too; the "fresh" claim is true against `main`, not against each other.
- **Not re-run:** the curvature graphs and the `600` matched null draws from the raw matrices.
