Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, live `S1` target access/CI audit, and `S2` Site-Specific Lung vs Pooled All-Cancer synthetic AlphaEvolve Round 3 power & rival-separation study (`results/ext_d10_s1_s2_results.json`).
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Zero NHANES, SEER, or clinical outcome data touched; zero models fitted to real data.

# Hand-Back Facts: Stream D10 (`S1` Target Full-Text Access Audit + `S2` Site-Specific Lung vs Pooled All-Cancer Synthetic `F2v2` vs `constrelax` Power Study)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D10 is `blind: no` (`S1` bibliographic audit + 100% synthetic `S2` power simulation). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `docs/AMELIORATIONS-VUE-GLOBALE.md` (§2 `S1` & `S2` priorities, §6 recommended order)
2. `sim/targets.py` (exact `V1`/`V2` target values, intervals, and ±30% declared tolerances)
3. `sim/ext_pr_check.py` and `program/PARALLEL-SESSION-PROTOCOL.md`

Zero existing repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d10_s1_s2_results.json` — Live NCBI PubMed + PMC OA retrieval for all 5 `G-T7` smoking-cessation & aspirin targets (`S1`) plus complete synthetic `S2` site-specific lung (`HR_65 = 8.43x`) vs pooled all-cancer (`HR_65 = 2.21x`) `F2v2_ExcessWashout` vs `constrelax` Asimov LR separation sweep.
- `results/ext_d10_s1_s2_facts.md` — This hand-back report.

## Part A (`S1`) — Live Open-Access Audit of All 5 `G-T7` Target Publications

| Study | Verified PMID | Verified DOI | Journal (Year) | Open-Access Full-Text Status |
|---|---|---|---|---|
| `Reitsma_2020_AnnATS_49Cohorts` | `PMID:32603182` | `10.1513/AnnalsATS.201909-659OC` | Annals of the American Thoracic Society (2020) | `BLOCKED_ACCESS` (NO_PMC; abstract only) |
| `Fry_2013_RegulToxicol_106Blocks` | `PMID:23764305` | `10.1016/j.yrtph.2013.06.001` | Regulatory toxicology and pharmacology : RTP (2013) | `BLOCKED_ACCESS` (NO_PMC; abstract only) |
| `Rothwell_2012_Lancet_Aspirin` | `PMID:22440946` | `10.1016/S0140-6736(11)61720-0` | Lancet (London, England) (2012) | `BLOCKED_ACCESS` (NO_PMC; abstract only) |
| `Pirie_2013_Lancet_MillionWomen` | `PMID:23107252` | `10.1016/S0140-6736(12)61720-6` | Lancet (London, England) (2013) | `PMC3547248` (OA full text) |
| `Park_2024_JAMANetwOpen_Korea` | `PMID:38319658` | `10.1001/jamanetworkopen.2023.54958` | JAMA network open (2024) | `PMC10848071` (OA full text) |

**Key `S1` Access Finding:** Exactly **2 of 5** targets (`Pirie 2013` `PMC3547248`, `Park 2024` `PMC10848071`) have open-access full text in NCBI PMC (already partially tapped in `sim/targets.py` `V2`), whereas the **3 core `V1` targets** (`Reitsma 2020`, `Fry 2013`, `Rothwell 2012`) have **`NO_PMC` (`BLOCKED_ACCESS` behind publisher paywalls)**—meaning replacing Fry 2013's declared ±30% tolerances on `halflife_u50` (`6.98` y) and `halflife_o70` (`12.99` y) with published full-text CIs strictly requires institutional library access by the owner/human reader (zero paywall bypass attempted).

## Part B (`S2`) — Synthetic Site-Specific Lung vs Pooled All-Cancer Power & Rival Separation (`F2v2_ExcessWashout` vs `constrelax`)

| Regime | Implied `HR(age 65)` | Events | `FIM` Cond. | Asimov `LR` vs `C2` | Approx P0 Power vs `C2` | Asimov `LR` Sep. vs 1-Param `constrelax` |
|---|---:|---:|---:|---:|---:|---|
| `Pooled_AllCancer_e2_1.25x` | `2.21x` | 180 | `17190.42` | **0.741** | **0.138** | `0.013` (`d=0.0303`) |
| `Pooled_AllCancer_e2_1.25x` | `2.21x` | 500 | `17190.42` | **2.059** | **0.300** | `0.035` (`d=0.0303`) |
| `Pooled_AllCancer_e2_1.25x` | `2.21x` | 1,200 | `17190.42` | **4.941** | **0.604** | `0.085` (`d=0.0303`) |
| `Pooled_AllCancer_e2_1.25x` | `2.21x` | 3,000 | `17190.42` | **12.352** | **0.940** | `0.213` (`d=0.0303`) |
| `SiteSpecific_Lung_e2_1.75x` | `8.43x` | 180 | `2926.12` | **3.158** | **0.428** | `0.064` (`d=0.0303`) |
| `SiteSpecific_Lung_e2_1.75x` | `8.43x` | 500 | `2926.12` | **8.771** | **0.842** | `0.178` (`d=0.0303`) |
| `SiteSpecific_Lung_e2_1.75x` | `8.43x` | 1,200 | `2926.12` | **21.052** | **0.996** | `0.426` (`d=0.0303`) |
| `SiteSpecific_Lung_e2_1.75x` | `8.43x` | 3,000 | `2926.12` | **52.629** | **1.000** | `1.065` (`d=0.0303`) |

## Provenance table (`source | where | value | access | [V]/[M]`)

| Source ID | Where | Value(s) | Access Path | Status |
|---|---|---|---|---|
| NCBI PubMed & PMC E-utilities | `efetch.fcgi` (`db=pubmed`, `db=pmc`) for `32603182, 23764305, 22440946, 23107252, 38319658` | Verified `NO_PMC` for `32603182/23764305/22440946`; full OA XML retrieved for `PMC3547248` (`Pirie 2013`) & `PMC10848071` (`Park 2024`, 3 tables) | Python `urllib` (`HTTP 200`) | `[V]` from_figure=no |
| Synthetic `S2` Asimov Sweep | Scratch `run_d10_s1_targets_and_s2_lung_p0.py` (`n_syn=1,800`, `beta=1.5`) | Site-specific lung drops `FIM` cond `5.9x` (`17,190 -> 2,926`) and drops `LR_vs_C2` `P0 >= 0.80` floor to `500` lung deaths (`pwr=0.842`), YET `sep_vs_constrelax` remains `0.178` (`500` ev) to `1.065` (`3,000` ev) | Local Python 3.12.13 (`numpy 2.5.5`, `scipy 1.18.1`) | `[V]` from_figure=no |

## Search record
All live NCBI queries and synthetic simulations executed on `2026-12-02`:
1. Verified live PubMed metadata & PMC links for all 5 `G-T7` targets (`HTTP 200`); transparently logged `BLOCKED_ACCESS` (`NO_PMC`) for `Reitsma 2020`, `Fry 2013`, and `Rothwell 2012` (zero paywall bypass).
2. Executed 8-point synthetic Asimov sweep (`2` smoking-RR regimes × `4` event tiers) comparing `F2v2_ExcessWashout` against both `C2` (`beta=0`) and its mandatory 1-parameter rival `constrelax` (`exp(-d*(u - s1 - 5))`) on identical synthetic cohorts.

## Opposite findings
Critical negative quantitative discovery for `S2` and `S5`:
1. **Site-specific lung cohorts solve detection vs `C2` (`500` lung deaths suffices, `pwr = 0.842`), BUT CANNOT separate `F2v2` (`(A/T)^beta`) from 1-parameter `constrelax` (`exp(-d*t)`) even at `3,000` lung deaths!** Across `3,000` synthetic lung cancer deaths (`HR_65 = 8.43x`), `F2v2` crushes `C2` (`Asimov LR = 52.63`, `pwr = 1.000`), yet the best-fitting 1-parameter constant-rate relaxation rival (`d = 0.0365/yr`) tracks `F2v2` so closely that the expected likelihood-ratio separation is only **`1.065`** (`< 3.84`). Scaling linearly, separating `F2v2` from `constrelax` on mortality alone requires **`>10,800` site-specific lung deaths** (`~3,000 × 3.84 / 1.065`)!
2. **`S1` full-text blocker remains open for `Fry 2013`:** Because `PMID:23764305` is behind a publisher paywall (`NO_PMC`), whether Fry's `"age"` strata (`<50` vs `70+`) denote age at quitting or attained age and what their published 95% CIs are still requires human/institutional PDF access.
3. **Asimov separation is an optimistic ceiling:** Real cohorts have smoking-intensity confounding, recall error on quit age `s1`, and competing mortality, which will further shrink `sep_vs_constrelax` below `1.065`.

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Strategic recommendation for `S5` (`AMELIORATIONS-VUE-GLOBALE.md`):** Do NOT attempt a single-cohort mortality test (~500–3,000 deaths) hoping to separate `F2v2`/`logage` from `constrelax`—it is mathematically underpowered by an order of magnitude (`sep = 0.18–1.07`). Instead, test the quiescent-reserve cellular hypothesis (`F2`) directly on **healthy ex-smoker epithelial sequencing (`U3`, Yoshida 2020)** or on **mega-cohort pooled lung meta-tables (`>10,000` lung deaths, e.g., Pirie 2013 + Park 2024 + Reitsma 2020)**.
