---
name: karpathy-autoresearch-and-external-discovery
description: >-
  Run Karpathy-style single-axis autoresearch hypothesis tournaments (e.g. 21-hypothesis
  OrgaGemma / CellGemma / OrgaSim-Topo sweeps) strictly inside training splits without
  hold-out or closed-cohort leakage, and discover non-cBioPortal external cohorts across
  NCBI GEO, Zenodo, EBI BioStudies/ArrayExpress, and DepMap with provenance forensics.
---

# Karpathy Autoresearch & Multi-Repository External Discovery

Use this skill when proposing or evaluating architectural pivots (`OrgaGemma`, `CellGemma` prudent residual blends, `OrgaSim-Topo`) or when searching for fresh institution-external datasets outside public cBioPortal.

## 1. Karpathy-Style `autoresearch` Tournament Rules

1. **Strict Split Hygiene (`EXPLORATORY, not a registered test`):**
   - Run all $K$ hypotheses (`H01`..`H21`) **exclusively inside the frozen training split** via deterministic $5$-fold patient cross-validation.
   - **Never** read or score held-out internal test patients (e.g. `#285` hold-out) or closed external cohorts (`01-3` / `D220`) during hypothesis search.
2. **One Change Per Hypothesis:**
   - Start from frozen baseline `H00`. Each hypothesis `H01`..`H_{K-1}` alters **one** mechanism at a time across five orthogonal pivot families:
     - **Anatomical / Vascular Physics Priors** (portal, caval, Batson plexus, coelomic Markov flow, adaptive Empirical-Bayes pseudocounts);
     - **Prudent Confidence-Filtered Residual Blending** (`Base + w · g(conf) · Δ`, `w ∈ [0.05, 0.25]`, variance-reduction SNR check);
     - **Panel-Invariant Domain-Shift Features** (within-primary rank-quantiles of TMB/FGA, canonical binary pathway axes);
     - **Seed-and-Soil Niche Compatibility & Epistasis** (target-organ healthy expression ceilings, pairwise driver interactions);
     - **Compositional & Calibration Formulations** (multinomial site coupling, hierarchical organ trees, OOF temperature/isotonic post-calibration).
3. **Four-Clause Pre-Stated Keep / Discard Gate:**
   - Fix numeric thresholds **before** `H01` runs. Keep `H_k` iff all four hold out-of-fold:
     1. Discrimination gain $\Delta \text{AUROC}_{\text{within}} \ge \tau_{\text{auc}} > 0$ over `H00`;
     2. Proper-scoring gain $\Delta \text{Brier} \le -\tau_{\text{brier}} < 0$ over `H00`;
     3. **Murphy Reliability-to-Resolution Guard:** $\Delta \text{Reliability} \le 0.25 \cdot \max(\Delta \text{Resolution}, 0)$ (blocks cross-institution calibration blow-up);
     4. **Same-Data Matched Null (`12-4`):** empirical $p_{\text{emp}}$ over $B \ge 200$ within-stratum feature-shuffle draws passes BH-FDR $q_K \le 0.05$ with matched-null share $< 35\%$.
4. **Zero-Bias Forward Synthesis (`H_K`):**
   - Evaluate any combination of `KEPT` hypotheses by applying the keep-selection rule **inside each $4/5$ training fold** before scoring the $1/5$ validation fold.

## 2. Multi-Repository External Discovery Beyond cBioPortal

When public cBioPortal is exhausted for an endpoint, systematically query all four open repositories **without peeking at outcomes**:

1. **NCBI GEO (`eutils.ncbi.nlm.nih.gov` + `ftp.ncbi.nlm.nih.gov/geo/`):**
   - Filter `gse[ETYP]`, `Homo sapiens`, sample-count floor (`n >= 200` or `n >= 400` for enhancer methylation), inspect `series_matrix.txt.gz` `!Sample_characteristics_ch1` and supplementary processed matrices (`.csv.gz`, `.txt.gz`, `.dcc.gz`).
2. **Zenodo REST API (`https://zenodo.org/api/records`):**
   - **Mandatory `07-1` Institution-Overlap Forensics:** Inspect `metadata.creators[*].affiliation` and `description` before labeling any Zenodo clinicogenomic deposit "external" (flag MSK-affiliated deposits explicitly as `MSK_OVERLAP_EXCLUDED`).
3. **EBI BioStudies / ArrayExpress (`https://www.ebi.ac.uk/biostudies/api/v1/search`):**
   - Search human metastatic / spatial / epigenomic accessions (`E-MTAB-*`) and verify open-access matrix files.
4. **Prospective Registration Before Execution (`01-2` / `03-3`):**
   - Commit a simulated-power preflight (`is_simulated_preflight = true`) and a standalone protocol (`1` question, `1` threshold, matched null $B = 1{,}000$, zero pooling across distinct tumor types) under `protocol/` **before** reading outcome-linked molecular matrices.

## 3. Verification Checklist

- Paragraph 1 obeys `03-1`: at most **two short sentences** ($\le 48$ words total, $0$ semicolons), naming any reused merged cohort in Sentence 1 (`01-4`).
- Every primary and `is_control=true` draw in `_facts.md` appears in `*_summary.psv` (`24-2`), verified by a standalone `<= 115`-line stdlib verifier (`09-1`).
- **Proposals Are Not Registrations (`11-2`):** Protocol proposals drafted in `results/` (e.g., `D234` cohorts, `D235` `n = 4,675` MSK-MET hold-out) are **strictly read-only (`0` outcomes read)** until the owner places them under `protocol/`. Always test curated feature panels against zero-feature instability baselines AND `B = 200` frequency-matched random panels (`10-4`, `#335`, `11-4`).
- **External Transfer & Recovery Honesty (`03-1`, `03-2`, `03-3`):** Explicitly name any transductive target-cohort alignment in Paragraph 1 alongside the source-only baseline, eliminate part-whole target overlap, and open known literature properties with `"recovers"` plus citation.
- **Wave-End Learning:** Record newly discovered pitfalls in `LL.md` and refresh portable skills via `lessons-learned-curator` at the close of every wave.
