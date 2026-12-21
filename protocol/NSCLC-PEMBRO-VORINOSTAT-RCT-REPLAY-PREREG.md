# Loop 13 Pre-Registration — Randomized Phase 2 Metastatic NSCLC Trial of Pembrolizumab ± Vorinostat (`GSE343570` / `NCT02638090`)

*Written 2026-12-20 by a language model (Antigravity / Gemini). Not human-checked. `Feedback read: REV-2026-12-14-07`. Committed and locked **before** reading a single numeric expression count from `GSE343570_batch01.rsem.count.txt.gz` (preflight checked only file SHA-256, column headers, sample-to-GSM mapping, and boolean symbol presence). Research only; no clinical, diagnostic, prognostic, or therapeutic claim. No tier promoted.*

---

## 1. Source Study, Clinical Trial Context & Scientific Motivation

- **Public Dataset:** NCBI GEO [`GSE343570`](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE343570) (*"Pembrolizumab with or without vorinostat in first-line metastatic non-small cell lung cancer: a randomized phase 2 trial"*, Moffitt Cancer Center; contributors Andreas Saltos, Xiaoqing Yu, Amer Beg; public release `2026-09-22`). Companion Zenodo releases (`2026-09-25` / `2026-09-29`): `doi:10.5281/zenodo.22944774` and `doi:10.5281/zenodo.23048035` (Sandhya Prabhakaran / `MathOnco/NSCLC_PembroVorinostat_ClinicalTrial`).
- **Clinical Trial Provenance (`NCT02638090`, live-verified via ClinicalTrials.gov API v2):**
  - First-line treatment-naive Stage IV metastatic NSCLC (`PD-L1 >= 1%`), randomized parallel assignment: **Arm A** = Pembrolizumab monotherapy (`200 mg` IV Q3W) vs **Arm B** = Pembrolizumab + **Vorinostat** (oral pan-HDAC epigenetic inhibitor). Prior Phase I/Ib study: Gray *et al.*, *Clin. Cancer Res.* 2019 (`PMID:31409616`, `doi:10.1158/1078-0432.CCR-19-1305`); ASCO final abstract: Saltos *et al.*, *JCO* 2023 `41(16_suppl):9125`.
  - Posted Phase II clinical endpoints (ClinicalTrials.gov results posted `2025-05-04`): **ORR `41%`** (Arm B) vs **`28%`** (Arm A), yet median **PFS `4.3` months** (`95% CI 2.8–9.4`, Arm B) vs **`4.5` months** (`95% CI 2.1–9.3`, Arm A).
- **Why this deepens `AureliaDB` + `OncoGraph`:**
  1. First **randomized human clinical trial** of **epigenetic drug (HDACi vorinostat) + anti-PD-1 (pembrolizumab)** in our ledger, directly addressing Direction 1 (treated immunotherapy patients) and Direction 4 (NSCLC lung cancer extension).
  2. Directly tests whether adding a pan-HDAC inhibitor amplifies Cycle-1 (days 14–21) on-treatment immune/antigen-presentation remodeling over anti-PD-1 alone — and contrasts HDACi (`vorinostat`) against our Loop 11 DNMT1 inhibitor (`GSK-3484862`) on `ISG_IFN_12`, `MHCI_APM_6`, and `CTA_DEMETH_8`.
  3. Zero-tuning external transfer test of **all** accumulated frozen `OncoGraph` panels (`LICENSE_4`, `CYT_8`, `ISG_IFN_12`, `MHCI_APM_6`, `STROMA_6`, `WNT_9`, `CTA_DEMETH_8`) against **plain `CD274` (PD-L1 mRNA) baseline** and **2,000 expression-decile-matched random panels**.

---

## 2. Input Data, Checksums, Normalization & Patient Deduplication

- **Count Matrix:** `GSE343570_batch01.rsem.count.txt.gz` (`3,526,982` bytes; SHA-256 `086131c655d60546e3a307ace98eb249b6fc37ee4ae8f01811b9b859ae39655d`; `60,627` Ensembl-symbol gene rows `ENSG..._SYMBOL` × `67` library columns).
- **Sample Metadata:** `GSE343570` GSM SOFT (`67` samples, exact `67/67` 1-to-1 match on `Library name: <col>`), representing **`45` unique patients**:
  - **Pre-treatment unique patients (`n = 33`):** `16` Arm A (`6 PR, 5 SD, 5 PD`), `17` Arm B (`9 PR, 5 SD, 3 PD`) → **`15 PR` vs `18 SD+PD`**.
  - **On-treatment unique patients (`n = 33`):** `18` Arm A (`6 PR, 6 SD, 6 PD`), `15` Arm B (`4 PR, 6 SD, 5 PD`) → **`10 PR` vs `23 SD+PD`**.
  - **Paired Pre→On unique patients (`n = 21`):** `10` Arm A (`4 PR, 2 SD, 4 PD`; `8/10` same anatomic site), `11` Arm B (`4 PR, 4 SD, 3 PD`; `9/11` same anatomic site) → **`8 PR` vs `13 SD+PD`**.
  - **Same-anatomic-site sensitivity pairs (`n = 17`):** `8` Arm A, `9` Arm B (excluding the `4` cross-site pairs: `P65` Lung→Liver, `P74` Soft Tissue→Lung, `P112` Lymph Nodes→Soft Tissue, `P127` Soft Tissue→Lymph Nodes).
- **Normalization & Deduplication Rule (frozen):**
  1. Per library, compute `CPM = 1e6 * count / sum(counts)` across all `60,627` rows, then `x = log2(CPM + 1.0)`. No cohort-wide z-scoring on paired contrasts (zero transductive leakage).
  2. **Patient-level deduplication (`P125`):** `P125` has two Cycle-1 on-treatment lung biopsies (`P125_ON-TX_Lung_PR_1` and `_2`). Average the two `log2(CPM + 1)` vectors before any statistical contrast so every patient contributes strictly **once** per timepoint.
  3. **Panel score:** unweighted arithmetic mean of `log2(CPM + 1)` across the panel's genes.

---

## 3. Frozen Gene Panels (`10` Panels, `100%` Present, `0` Duplicate Symbols)

No gene was chosen using `GSE343570`. All panels come verbatim from prior `OncoGraph` loops or canonical HDAC/checkpoint biology:

| Panel | Size | Origin | Genes |
| :--- | ---: | :--- | :--- |
| `LICENSE_4` | 4 | Loops 4, 8, 9, 10 | `CD40, CD40LG, CD4, HLA-DRA` |
| `CYT_8` | 8 | Loops 2, 4, 5, 7, 8, 9, 10 | `CD8A, CD8B, GZMA, GZMB, PRF1, IFNG, CXCL9, CXCL10` |
| `ISG_IFN_12` | 12 | Loop 11 | `IFIT1, IFIT2, IFIT3, ISG15, MX1, OAS1, RSAD2, IRF7, STAT1, STAT2, CXCL10, CCL5` |
| `MHCI_APM_6` | 6 | Loops 4, 11 | `HLA-A, HLA-B, HLA-C, B2M, TAP1, TAP2` |
| `MHCII_6` | 6 | Canonical APM | `HLA-DRA, HLA-DRB1, HLA-DPA1, HLA-DPB1, HLA-DQA1, CIITA` |
| `STROMA_6` | 6 | Loops 6, 7, 8, 10, 11 | `COL1A1, COL1A2, COL3A1, FAP, FN1, POSTN` |
| `WNT_9` | 9 | Loops 4, 5, 6, 7 | `AXIN2, LGR5, MYC, CCND1, LEF1, TCF7, NKD1, RNF43, ZNRF3` |
| `CTA_DEMETH_8` | 8 | Loop 11 | `MAGEA1, MAGEA3, MAGEA4, MAGEC2, CTAG1B, PRAME, SSX1, PAGE2` |
| `HDAC_PD_8` | 8 | Canonical HDACi PD | `CDKN1A, GADD45A, GADD45B, FOS, JUN, DUSP1, BTG2, DHRS2` |
| `CHECKPOINT_5` | 5 | Canonical ICB | `CD274, PDCD1, CTLA4, LAG3, TIGIT` |

- **Plain single-gene baseline (for `V4a`/`V4b`):** `CD274` (PD-L1 mRNA, since trial entry requires PD-L1 `>= 1%`). Primary comparison uses `Delta_AUROC = AUROC(panel) - max(0.50, AUROC(CD274))` (`LL-23` / `LL-40`).

---

## 4. Dual-Null Statistical Inference & Seeds

- **Fixed RNG seeds:** `SEED_PERM = 20261220`, `SEED_BOOT = 20261221`, `SEED_PANEL = 20261222`.
- **Null 1 (Patient-level permutation / exact paired sign-flip):**
  - Paired within-arm Pre→On shifts: **exact** enumeration of all `2^10 = 1,024` sign-flips (Arm A) and all `2^11 = 2,048` sign-flips (Arm B); pooled `n = 21` uses `B = 10,000` random sign-flips (`p_perm_two = (1 + sum(|null| >= |obs| - 1e-12)) / (B + 1)`).
  - Two-group contrasts (Arm B vs Arm A paired interaction `Δ_B − Δ_A`; Responder `PR` vs `SD+PD` AUROC or paired `Δ`): `B = 10,000` patient-label permutations.
  - **Confidence intervals & baseline comparisons:** `10,000`-draw paired patient bootstrap (`95%` percentile CI). For `V4a`/`V4b` vs `CD274`, paired bootstrap resamples patients stratified by response (`PR` / `non-PR`) so every draw is well-defined and computes `AUROC(panel) - max(0.50, AUROC(CD274))` (and also records raw `AUROC(panel) - AUROC(CD274)` as secondary if `AUROC(CD274) < 0.50`).
- **Null 2 (`B = 2,000` expression-decile-matched random gene panels):**
  - Background pool: all unique non-mitochondrial (`not MT-`) symbols with cohort mean `log2(CPM + 1) >= 0.5` across the 67 libraries, partitioned into `10` equal-count expression deciles.
  - For each named panel of size `k`, draw `2,000` random panels of exact size `k` matching the decile vector of the named panel (without replacement within each draw, deterministic seeded RNG).
  - Report `p_panel_two` (centered two-sided Phipson–Smyth around the null median or absolute magnitude for deltas, and `|AUROC - 0.5|` for AUROCs, plus upper-tail `p_panel_upper` and `matched_null_share_pct = 100 * (null_mean - chance) / (obs - chance)` where `chance = 0.0` for deltas and `0.50` for AUROCs).

---

## 5. Pre-Registered Claims & 4-Word Verdict Rules (`V0`–`V6`, `10` Claims)

Verdict vocabulary strictly restricted to `CONFIRMED`, `NOT CONFIRMED`, `REFUTED`, `INCONCLUSIVE` (`IM-03`):

| Claim | Contrast & Sample Unit | `CONFIRMED` rule | `REFUTED` rule |
| :--- | :--- | :--- | :--- |
| **`V0`** | Preflight integrity (`67` libs, `45` pts, `21` pairs, `10` panels) | Exact SHA-256, `67/67` GSM↔col match, `45`/`21`/`33`/`33` counts, `100%` panel genes, `0` NaN/neg | Any preflight check fails |
| **`V1a`** | Pooled Pre→On `CYT_8` & `LICENSE_4` (`n = 21` paired) | BOTH `delta > 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` (and `>= 1` `delta > 0` in `n = 17` same-site) | BOTH `delta < 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |
| **`V1b`** | Pooled Pre→On `ISG_IFN_12`, `MHCI_APM_6`, `MHCII_6` (`n = 21`) | `>= 2/3` `delta > 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` | `>= 2/3` `delta < 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |
| **`V2a`** | Vorinostat PD add-on `Δ_B − Δ_A` on `HDAC_PD_8` (`11` vs `10`) | `inter > 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` | `inter < 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |
| **`V2b`** | Vorinostat immune add-on `Δ_B − Δ_A` on 5 immune/APM panels (`11` vs `10`) | `>= 2/5` `inter > 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` | `>= 2/5` `inter < 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |
| **`V3`** | Vorinostat `CTA_DEMETH_8` derepression (`Δ_B` & `Δ_B − Δ_A`) | BOTH `Δ_B > 0` & `inter > 0`, each `p_perm_two < 0.05` & `p_panel_two < 0.05` | BOTH `Δ_B < 0` & `inter < 0`, each `p_perm_two < 0.05` & `p_panel_two < 0.05` |
| **`V4a`** | Pre-Tx `PR` vs `SD+PD` (`n = 33`: `15` vs `18`), `CYT_8`/`LICENSE_4` vs `CD274` | `>= 1/2` `AUROC > 0.65`, `p_perm_two < 0.05`, `p_panel_two < 0.05`, AND paired boot CI95 lo vs `max(0.50, CD274) > 0` | BOTH `AUROC < 0.35`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |
| **`V4b`** | On-Tx `PR` vs `SD+PD` (`n = 33`: `10` vs `23`), `LICENSE_4`/`CYT_8` vs `CD274` | `>= 1/2` `AUROC > 0.65`, `p_perm_two < 0.05`, `p_panel_two < 0.05`, AND paired boot CI95 lo vs `max(0.50, CD274) > 0` | BOTH `AUROC < 0.35`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |
| **`V5`** | Dynamic Pre→On `Δ_PR − Δ_nonPR` (`n = 21`: `8` vs `13`), `CYT_8`/`LICENSE_4`/`ISG_IFN_12` | `>= 1/3` `diff > 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` | `>= 2/3` `diff < 0`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |
| **`V6`** | Resistance axes `STROMA_6` & `WNT_9` (Pre & On, `non-PR` vs `PR`) | `>= 1/4` cells `AUROC(PR) < 0.35`, `p_perm_two < 0.05`, `p_panel_two < 0.05` | `>= 2/4` cells `AUROC(PR) > 0.65`, `p_perm_two < 0.05`, `p_panel_two < 0.05` |

*Any claim whose required group size falls `< 3` or yields a non-finite statistic evaluates to `INCONCLUSIVE`; otherwise `NOT CONFIRMED`.*

---

## 6. Exploratory Diagnostics (Non-Confirmatory, Reported Transparently)

1. Within-arm paired Pre→On shifts separately for **Arm A** (`n = 10`) and **Arm B** (`n = 11`) across all `10` panels.
2. **Same-anatomic-site sensitivity** (`n = 17` pairs: `8` Arm A, `9` Arm B) for pooled and Arm B − Arm A contrasts.
3. **Arm-stratified** Pre-Tx and On-Tx response AUROCs, plus alternative RECIST endpoints (`PR vs PD` excluding `SD`, and `PR+SD vs PD`).
4. **Loop 8 `I3a` continuation:** paired `LICENSE_4` and `CYT_8` expansion stratified by Pre-Tx `B2M`-low tertile (`<= 33rd` percentile) vs `B2M`-high.
5. **Single-gene pharmacodynamic & epigenetic regulator shifts** (`CD274, PDCD1, CTLA4, IFNG, CD8A, CD40, CD40LG, B2M, HLA-DRA, CDKN1A, DHRS2, HDAC1, HDAC2, HDAC3, HDAC6, EZH2, DNMT1, UHRF1, BRD9, MBD2, TMEM173, CGAS`).
6. **Library-complexity confound check:** total raw counts and detected genes (`>= 1` count) across Response (`PR` vs `SD+PD`) and Arm (`Arm B` vs `Arm A`).

---

## 7. Execution Command (One Run, One Analysis)

```bash
PYTHONHASHSEED=0 uv run --project aureliadb python -I -B sim/nsclc_pembro_vorinostat_rct_replay.py \
  --run /tmp/loop13_gse343570 \
  --out results/nsclc_pembro_vorinostat_rct_20261220_result.json \
  --facts results/nsclc_pembro_vorinostat_rct_20261220_facts.md
```
