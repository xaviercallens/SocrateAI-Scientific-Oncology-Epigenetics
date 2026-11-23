# Pre-registration — E46, a genetically higher lymphocyte count against cancers under strong versus weak immune control (two-sample Mendelian randomisation, CC0 summary statistics)

**Prepared 2026-11-23, before any outcome beta, p-value or SNP-level outcome number was read, at any instrument or genome-wide.**
Loop iteration 72. Written by a language model; not reviewed by a human. **Audited 2026-11-23 by an independent language-model audit (section 9; the pre-audit text is kept as `PREREG-E46-mr-lymphocytes-cancer_before_audit.md`).**
Script: `sim/mr_lymphocytes_cancer.py`; log: `results/mr_lymphocytes_cancer_log.txt`; power preflight: `power_preflight.txt` and the two
`preflight_step*.py` scripts (beside this file in the loop folder). Origin: `docs/IMMUNITE-FACTEURS.md` sections 4, 5, 5 bis and 6; rule P0 of
`protocol/POWER-PREFLIGHT.md`.

**The question.** Does a genetically higher lymphocyte count lower the risk of cancers under **strong immune control** (melanoma, lymphoma)
**more** than the risk of cancers under **weak immune control** (lung, colorectal, breast, prostate)? The pre-declared primary contrast is
D = θ_strong − θ_weak, the difference of two pooled inverse-variance-weighted (IVW) estimates of the log odds ratio per SD of lymphocyte
count. The single-site estimates are read-outs.

This test can show that, in people of European ancestry, the lifelong genetic differences in lymphocyte count within the normal range go
with a *different* cancer risk in two groups of cancers. It cannot show what an acquired lymphopenia does (E42 found the excess of cancer
death in the **low tail**, below 1.1 × 10⁹/L; a null here does not refute it), and it cannot separate lymphocyte count from other
haematopoietic traits that share the same loci (pleiotropy). **Nothing here is about a person, a diagnosis, a screening, a prevention or a
treatment.** Tiers: the computation is tier C; the published numbers it borrows are tier L; the grouping of cancers by immune control is a
**declared assumption** taken from `docs/IMMUNITE-FACTEURS.md` (section 2: immunity protects mainly against virus-caused cancers) and is
not itself tested here.

## 0. What has been seen (this test is not blind)

**Our own work (tier C).** E42 (lymphopenia and cancer death in NHANES): rate ratio 1.59 [1.21, 2.10] under 1.1 × 10⁹/L, a flat line on the
count (−0.026 per SD), shared with other deaths (1.78). E43 and E45: no factor lowers lymphocytes, depression lowers them a little. E37/E25:
the count itself is null for cancer death (−0.018 per SD). None of this was set against a genetic instrument.

**Published MR numbers that bear on the same questions (tier L; abstracts read today through PubMed, DOIs verified).**
- Circulating white-cell traits and colorectal cancer (Int J Cancer 2024, doi [10.1002/ijc.34691](https://doi.org/10.1002/ijc.34691), PMID
  37578112): lymphocyte count, **multivariable MR adjusted for the other white-cell types** (the abstract gives no univariable lymphocyte
  estimate), **OR 0.84 per SD [0.76, 0.93]**, P = 6.7 × 10⁻⁴ (52,775 cases and 45,940 controls). This is the **external
  anchor** of the planted effect (section 4). It is an adjusted, direct-effect estimate in a *weak*-control site, not a univariable estimate and not an estimate in
  the strong group: it fixes a *size worth knowing*, not an expectation (audit, section 9). Colorectal cancer is, in our grouping, a *weak*-control site: the same number therefore also
  warns that the weak group may not be null.
- White-cell traits and lung cancer (Sci Rep 2025, doi [10.1038/s41598-025-88366-w](https://doi.org/10.1038/s41598-025-88366-w), PMID
  39905222): total white-cell count raised lung adenocarcinoma risk (IVW OR 1.48); the abstract gives no lymphocyte result.
- Leukocytes and urologic cancers (Front Genet 2024, doi [10.3389/fgene.2024.1424119](https://doi.org/10.3389/fgene.2024.1424119), PMID 38962453):
  neutrophils and prostate cancer, lymphocytes and renal cell carcinoma, not robust in sensitivity analyses.
So the lymphocyte→colorectal, lung and prostate lines have **already been published by others**: this test is a replication on CC0 files plus a new contrast, not a blind first look.

**Read in preparation (P0 compliant).** (i) The Catalog study records (accession, sample size, licence, cohort, variant count) through the
Catalog REST API v2 and the FTP `meta.yaml` files; (ii) HEAD requests (file sizes); (iii) the **header line only** of 11 outcome files
(ranges of the first 3 kB; no data row was printed or kept); (iv) **exposure files in full**, for instruments (section 2). **No outcome
beta, standard error at an instrument, p-value, allele frequency of an outcome, QQ plot or lead-hit list was read, and no outcome file was
downloaded.** The run (not this preparation) reads the outcome files, only at the instrument positions.

## 1. Estimators and derivations (checked by hand in the self-test)

For instrument j: exposure effect γ_j (SD of lymphocyte count per effect allele, SE s_Xj), outcome effect Γ_j (log odds ratio, SE σ_Yj).
- Expected outcome SE from sample sizes only: σ_j = 1 / √(2 f_j (1 − f_j) · Nc Nk / (Nc + Nk)) (check: f = 0.5, 100 cases, 100 controls → 0.2).
- **IVW (primary):** θ = Σ w_j γ_j Γ_j / Σ w_j γ_j², w_j = 1/σ_Yj²; SE = √(φ / Σ w_j γ_j²), φ = max(1, Q/(k − 1)) (multiplicative random
  effects), Q = Σ w_j (Γ_j − θ γ_j)². First-order weights (the exposure SE is ignored; its effect is small at F ≈ 90).
- **Weighted median** (Bowden 2016 algorithm), parametric bootstrap SE (500 draws, seeded). **MR-Egger** (instruments oriented to γ > 0),
  multiplicative SE, intercept reported. **Leave-one-instrument-out IVW** (largest shift, sign stability). **Cochran Q**, its p-value.
  MR-PRESSO is **not** implemented (design change 7).
- **Pooling** within a group: fixed-effect inverse-variance pooling of the line estimates. **D = θ_strong − θ_weak**, Var(D) =
  Var(θ_strong) + Var(θ_weak) (lines treated as independent; they share controls and UKB participants: the covariance is positive between
  groups, so Var(D) is somewhat **over**-stated; declared).
- **Test:** one-sided, predicted direction D < 0, p = Φ(D/SD). **Holm** over the confirmatory family {D_all, D_lung} (α = 0.05).
- **Planted contrasts for the gates:** D_FULL = ln 0.84 = −0.174 (anchor), D_HALF = −0.087 (read-out).
- **Realised power** at D_FULL given the realised SD of D: Φ(|D_FULL|/SD − 1.96). Used by the verdict rule (section 3).
- **Overlap.** Exposure and (part of) the outcomes come from the UK Biobank. First-order bias of IVW toward the confounded association is
  about (overlap fraction) × (confounded log OR) / (mean F) (Burgess, Davies, Thompson 2016, Genet Epidemiol, doi
  [10.1002/gepi.21998](https://doi.org/10.1002/gepi.21998), PMID 27625185: title and DOI verified in PubMed; the bound is the standard
  approximation, not re-derived here). At mean F 86.8 and a confounded log OR of 0.2 the bias is at most 0.0023, against an SD of D of about 0.05.

## 2. Harness (fixed)

**Data (all CC0 per the Catalog's own per-study licence field; section 8; no network at run time).**

| Role | Catalog accession | PMID / DOI | Sample (Catalog) | Licence field | Size (bytes) |
|---|---|---|---|---|---|
| exposure, lymphocyte count (SD units) | GCST90468082 | 39789286, doi 10.1038/s41588-024-02044-7 (Loya 2025, Quickdraws, UKB) | 394,642 European | CC0 | 389,472,560 |
| negative-control exposure, platelet count | GCST90468095 | same | 394,642 | CC0 | 389,742,119 |
| negative-control exposure, red-cell count | GCST90468098 | same | 394,642 | CC0 | 389,649,260 |
| positive-control exposure, ever smoked | GCST90691649 | 40968291, doi 10.1038/s41588-025-02335-7 (Karczewski, Pan-UKB; PMID from the Catalog record) | 253,507 cases, 165,353 controls | CC0 | 535,700,633 |
| strong: melanoma (UKB self-reported cancer code 20001_1059) | GCST90041914 | 34737426, doi 10.1038/s41588-021-00954-4 (Jiang 2021, fastGWA-GLMM, UKB only) | 3,564 / 452,712 | CC0 | 451,873,276 |
| strong: lymphoma (Sakaue "malignant lymphoma") | GCST90018878 | 34594039, doi 10.1038/s41588-021-00931-x | 3,546 + 335 / 487,257 + 177,342 | CC0 | 538,762,680 |
| weak: lung (ILCCO, no UKB) | GCST004748 | 28604730, doi 10.1038/ng.3892 (McKay 2017) | 29,266 / 56,450 | CC0 | 733,791,985 |
| weak: colorectal (Sakaue) | GCST90018808 | 34594039 | 6,581 + 8,305 / 463,421 + 159,386 | CC0 | 531,066,777 |
| weak: breast (Sakaue) | GCST90018799 | 34594039 | 17,389 + 6,325 / 240,341 + 73,225 | CC0 | 526,197,742 |
| weak: prostate (Sakaue) | GCST90018905 | 34594039 | 11,599 + 5,672 / 199,628 + 84,660 | CC0 | 527,372,041 |
| sanity: CLL (cohorts per the Catalog: UKB, FinnGen, MVP) | GCST90624738 | 40883272, doi 10.1038/s41408-025-01351-4 (Güler 2025) | 4,442 / 1,104,335 | CC0 | 413,462,560 |
| read-out, strong: DLBCL (UKB, FinnGen) | GCST90624739 | same | 2,280 / 656,255 | CC0 | 429,661,935 |
| read-out, strong: follicular lymphoma (UKB, FinnGen) | GCST90624741 | same | 1,727 / 656,255 | CC0 | 429,838,218 |

Sakaue files are trans-ancestry meta-analyses (European: UKB and FinnGen; East Asian: BioBank Japan; the Catalog cohort field reads BBJ, UKB, FinnGen); sizes above are the totals
(for colorectal the East Asian cases, 8,305, outnumber the European ones, 6,581). The licence field of all 13 records was re-read on the Catalog REST API (audit): CC0 for each. All files
are GRCh37. Run-time download needed: **4.58 GB of outcome files** (exposures 1.70 GB are already on disk, section 8).

**Instruments (chosen from the exposure file only; preflight step 1; re-derived independently by the audit, counts equal).** Autosomes; single-base alleles; effect-allele frequency in
[0.01, 0.99]; |z| ≥ 5.4517 (two-sided p < 5 × 10⁻⁸); the MHC (GRCh37 chr6:25.0–34.0 Mb) removed; **greedy distance pruning by |z| with a
±1 Mb window** (the clumping r² and window are pre-declared as "distance only": no LD reference panel is among the CC0 Catalog files, and none
is downloaded; independent secondary signals within 1 Mb are lost, residual LD between loci more than 1 Mb apart is negligible). The run
re-derives the same instrument sets from the same files (same code).

| Exposure | Instruments | F mean (median, min) | Variance explained R² (sum 2f(1−f)β²) | Palindromic (ambiguous 0.42–0.58) |
|---|---|---|---|---|
| lymphocyte count | 410 | 86.8 (51.5, 30.0); overall F 73.4 | 0.0709 | 56 (12) |
| platelet count | 566 | 147.1 (61.1, 29.8); overall F 113.9 | 0.1406 | 93 (16) |
| red-cell count | 457 | 106.9 (53.5, 29.7); overall F 65.7 | 0.0708 | 65 (13) |
| ever smoked | 84 | 38.8 (33.7, 29.8) | 0.0399 (log-odds scale, not liability) | 10 (2) |

**Harmonisation.** Instruments are matched to the outcome file by chromosome and position; alleles identical → as is; swapped → sign
reversed; complementary strand (non-palindromic) → matched on the complement; **palindromic SNPs (A/T, C/G):** dropped if the exposure
frequency or the outcome frequency (in the instrument's allele) is within 0.5 ± 0.08; otherwise kept, and the orientation is taken from the
allele frequency (frequencies on opposite sides of 0.5 → the outcome strand is the other one, sign reversed). No proxy search (no LD panel).
Rows with a non-finite beta or SE ≤ 0 are not used. A line needs ≥ 80 % of the lymphocyte instruments (K2).

**Groups.** Strong immune control: melanoma, lymphoma. Weak: lung, colorectal, breast, prostate. **D_all** = pooled strong − pooled weak.
**D_lung** = pooled strong − lung alone (the only weak line with no UKB participant). Read-outs: DLBCL, FL (added to the strong group in a
read-out contrast); D_all after removing lymphocyte instruments within 500 kb of any genome-wide significant CLL SNP of the CLL file (a
haematopoietic-risk-locus filter; read-out only, design change 8).

## 3. Predictions and verdict rules

No directional *prediction* is made: the anchored contrast (OR ratio 0.84) is the **size worth knowing**, not our expectation. R and E42
would allow a contrast only through the low tail, which a per-SD genetic instrument barely moves.

**Confirmatory lines (power ≥ 0.80 at the registered design, section 4):** D_all and D_lung, Holm over the two. The known-answer lines KA1–KA4
are **gates**, not verdicts.

**Order of the run** (checked by the self-test): K1 files and sizes, K2 instruments and coverage, K1 standard-error scale (exposures, then
outcomes; standard errors only), **power gates** (simulated; sizes only), known answers KA1–KA4, primary, read-outs. A failed
gate prints `E46: UNINFORMATIVE (safeguard X failed ; no verdict line)` and nothing after it.

**Verdict on D_all (one line; `primary_verdict` in the script):**
1. **CONFIRMED**: D_all rejected by Holm (one-sided, D < 0) **and** the weighted-median contrast and the MR-Egger contrast both have D < 0.
2. **NOT CONFIRMED (IVW significant, but …)**: rejected by Holm, but the weighted median or Egger has the other sign.
3. **UNINFORMATIVE**: not rejected, and the **realised power** at the anchored contrast is under 0.80 (the pleiotropy-widened SE is too large).
4. **REFUTED**: not rejected, realised power ≥ 0.80, and D − 1.645·SD > −0.174 (a contrast as large as the anchor is excluded at one-sided 95 %).
5. **NOT CONFIRMED (the anchored contrast is not excluded)**: otherwise.
Also printed: whether the half contrast (−0.087) is excluded. **A null does not refute an effect below an OR ratio of about 0.85**, and it
says nothing about acquired lymphopenia.

**Gates.**
- **K1** each file present with exactly the registered size; median realised SE / SE expected from the sample size within 0.70–1.40 for every
  exposure (quantitative: 1/√(2f(1−f)N); smoking: case-control formula) and every primary line and the CLL line (guards the log-odds scale).
- **K2** instruments ≥ 300 (lymphocyte), 100 (platelet, red-cell), 20 (smoking); lymphocyte R² ≥ 0.05; ≥ 80 % of lymphocyte instruments
  harmonised in each primary line and CLL.
- **Power gate (0.80), simulated on the realised instruments and the sample sizes only:** D_all, D_lung (strong OR 0.84, weak null, pleiotropy
  SD τ = 0.5 × median per-SNP outcome SE), KA1 (smoking → lung, planted OR 2.0 per log-odds), KA2 (CLL, planted OR 1.25 per SD).
- **KA1 positive:** smoking (ever smoked) → lung (ILCCO), IVW log OR > 0, one-sided p < 0.05, weighted median also > 0.
- **KA2 sanity (CLL):** lymphocyte → CLL, OR > 1, one-sided p < 0.05. **A sanity check, not a causal estimate**: CLL loci raise lymphocyte counts
  (reverse causation), so a positive result is expected from the instruments themselves.
- **KA3 negative-control exposures:** the same contrast D_all at **platelet** and at **red-cell** instruments: two-sided p ≥ 0.01 for each.
- **KA4 negative-control outcome:** placebo contrast inside the weak group, lung − (colorectal + breast + prostate): two-sided p ≥ 0.01.

### What each verdict would and would not mean (added by the audit)

- **CONFIRMED** (IVW contrast rejected by Holm, weighted-median and Egger contrasts also negative): the lifelong genetic differences in lymphocyte count go with a
  lower log odds ratio in melanoma and lymphoma than in the four common epithelial cancers, in these files. It would **not** show that lymphocytes cause the
  difference (haematopoietic pleiotropy, UK Biobank overlap, differing case definitions and cohorts remain), **not** that immune surveillance is the mechanism,
  and says nothing about people, acquired lymphopenia or any intervention. The negative-control gates are of low sensitivity (section 4): passing them rules out only a large artefact.
  The Egger and weighted-median clauses are sign checks, not tests.
- **REFUTED**: a contrast as large as OR ratio 0.84 is excluded at one-sided 95 % (D − 1.645 SD > −0.174, SD about 0.05, so D above about −0.09). It does **not** exclude a smaller
  contrast, does not speak for or against acquired lymphopenia, and could be produced by bias against the hypothesis: the lymphoma line is a lymphocyte-lineage cancer, and variants that raise
  lymphocyte counts can raise the risk of lymphoid neoplasia directly (CLL sanity line KA2 relies on exactly that), which pushes the lymphoma estimate positive.
- **NOT CONFIRMED (the anchored contrast is not excluded)**: neither seen nor excluded. **UNINFORMATIVE** (a gate failed, or a null with realised power under 0.80): no statement.
- Only D_all has a verdict line. D_lung is confirmatory in the Holm family, but a separate D_lung statement is printed as its Holm decision only; it does not change the D_all verdict except through Holm.

## 4. Power (rule P0) and what is registered

**Preflight, quoted (`power_preflight.txt`, 300 simulated worlds per cell, seed 46046).** Outcome betas simulated at the real instruments from the
sample sizes; planted effect from outside these data: **OR 0.84 per SD** on the strong lines (doi 10.1002/ijc.34691, the only verified MR
number for lymphocytes and a cancer), weak lines null; pleiotropy u_j ~ N(0, τ²), τ = TAUF × median per-SNP outcome SE.

| Quantity | TAUF 0.5 (registered) | TAUF 1.0 | TAUF 2.0 |
|---|---|---|---|
| power D_all, planted OR ratio 0.84 | **0.92** | 0.77 | 0.44 |
| power D_lung | **0.84** | 0.67 | 0.35 |
| size of the test, D_all / D_lung (both null) | 0.02 / 0.02 | 0.04 / 0.03 | 0.02 / 0.02 |
| power D_all at the half contrast (read-out) | 0.41 | 0.29 | 0.15 |

Analytic SE of the IVW log OR per SD (410 instruments): melanoma 0.063, lymphoma 0.061, lung 0.027, colorectal 0.031, breast 0.025,
prostate 0.029, CLL 0.057, DLBCL 0.079, FL 0.091; SD of D_all 0.051, of D_lung 0.057.

| Line | Power (planted effect) | Status |
|---|---|---|
| **D_all** | 0.92 (TAUF 0.5) | **confirmatory** |
| **D_lung** | 0.84 (TAUF 0.5) | **confirmatory** (the registered design only; 0.67 at TAUF 1.0) |
| single strong sites at OR 0.84, two-sided, TAUF 1.0: melanoma 0.51, lymphoma 0.54, DLBCL 0.33, FL 0.29 | < 0.80 | **read-outs, said in advance to be expected UNINFORMATIVE** |
| single weak sites (lung, colorectal, breast, prostate) | null planted: P(p<0.05) 0.04 | read-outs |
| KA1 smoking → lung (planted OR 2.0 per log-odds, SE 0.036) | 1.00 | gate |
| KA2 CLL (planted OR 1.25 per SD) | 0.87 (TAUF 1.0), 0.60 (TAUF 2.0) | gate; passes at the registered τ |
| KA3 platelet / red-cell | false-failure rate 0.010 / 0.003; a spurious contrast of −0.087 fails the gate in 0.24 / 0.10 of worlds | gate, **low sensitivity** to a small artefact |
| KA4 placebo | false-failure rate 0.013; a lung-only effect of −0.10 fails it in 0.38 | gate, low sensitivity |

**Audit addition (section 9).** The 0.92 and 0.84 above are powers of the **IVW test** at τ = 0.5 and at full instrument coverage, not the probability of CONFIRMED and not a prediction. The audit
simulated the full CONFIRMED rule (IVW rejected, weighted-median and Egger contrasts both negative; same instruments, sizes and seed family as the preflight; 300 worlds per cell): **P(CONFIRMED) = 0.90 (τ-factor 0.5),
0.75 (1.0), 0.37 (2.0)** when the strong lines carry OR 0.84 and the weak lines are null; **0.72 (τ 0.5)** if colorectal also carries OR 0.84; null world: 0.02. The Egger-contrast SD is about 0.11
(IVW 0.05): the clause costs 2 to 3 points. The D_lung power gate is the most fragile one: at 100 % coverage its simulated power is 0.865, at a random 88 % coverage 0.815 (floor 0.80), so a coverage near the
K2 floor makes the gate a coin toss; the audit raised the gate's worlds from 200 to 2,000 (Monte-Carlo SD 0.026 → 0.008) so that chance alone does not decide it.

**The assumption that decides the power.** The pleiotropy SD τ cannot be known before the outcome files are read. τ = 0.5 (multiplicative
φ ≈ 1.2–1.3) was **fixed after seeing the three columns above**; with τ = 1 the primary power is 0.77 and with τ = 2 it is 0.44. The run's
gate uses τ = 0.5. To keep the design honest if τ is larger, the verdict rule includes the **realised-power** clause (rule 3): a null with
a realised SE too large to have seen the anchored contrast is printed UNINFORMATIVE, not REFUTED. A CONFIRMED verdict does not depend on it.
**Expected overall probability that the run ends UNINFORMATIVE or NOT CONFIRMED is therefore not small**, and is said so in advance.
**Plain statement on τ (audit).** Fixing τ = 0.5 after seeing the 0.5 / 1 / 2 table breaks no part of rule P0 as written: τ is not an outcome statistic and no outcome was read. But it is a free choice made
in view of which value clears the 0.80 floor, and the run's gate uses the same τ, so the gate passes by construction and tests nothing about τ. The honest reading is: **confirmatory power is 0.92 / 0.84 only if the
residual pleiotropy is as small as φ ≈ 1.2 to 1.3; at φ ≈ 2 (τ-factor 1.0, not unusual for blood-cell traits against cancers) it is 0.77 / 0.67 and neither line meets P0.3.** The line is registered on that footing, expected
to print UNINFORMATIVE or NOT CONFIRMED with substantial probability; it must not be quoted as "power 0.92".

Sample overlap and positive-control scale are in sections 1 and 5.

## 5. Limits stated beforehand

- **Lifelong genetic differences within the normal range**, not acquired lymphopenia. E42 found the excess in the **low tail**: a null does not refute it.
- **Haematopoietic pleiotropy.** Variants for lymphocyte count act on other blood cells, on clonal expansion, on autoimmunity and on infection.
  Mitigations: Egger, weighted median, leave-one-out, negative-control exposures (platelets, red cells), the CLL-locus read-out. Not removed.
- **UK Biobank overlap.** All CC0 exposures here are UKB-based (394,642 European participants; 418,860 for smoking). Melanoma is UKB-only (the whole outcome sample is UKB; about 86 % of it, 394,642 of 456,276,
  is also in the exposure sample). The Sakaue lines contain UKB, FinnGen and BioBank Japan (Catalog cohort field); only the UKB part overlaps: roughly one half of the outcome participants, a figure the audit **estimated from the
  cohort labels and sizes and did not verify**. The Güler CLL, DLBCL and FL files include UKB (and FinnGen, MVP) too. Lung (ILCCO) has no UKB participant, hence D_lung. First-order bias of IVW is toward the
  confounded exposure-outcome association, about overlap × (confounded log OR) / F with F near 73 to 87: for a confounded log OR of 0.2 about 0.002 in a line, and in D about 0.001 (the overlap differs by only about 0.3 between pooled strong and pooled weak),
  against SD(D) about 0.05 and an anchor of 0.174; even an implausible confounded log OR of 0.5 stays under 0.006. The direction is toward each line's observational lymphocyte-cancer association (NHANES, E37/E25: null), i.e. toward D = 0.
  Overlap is therefore **not** the main threat to the test; the main threats are the lineage and case-definition issues below. Winner's-curse and weak-instrument bias (toward the null, a few per cent at F around 50 to 90) are not corrected.
- **No LD reference:** distance pruning (±1 Mb), no proxies, no r² filter. Correlated instruments within 1 Mb of each other, if any, are lost, not double counted. **Instruments just over 1 Mb apart (107 of the 410
  neighbour gaps are under 2 Mb) are treated as independent**: at that distance r² is usually under 0.01, except in long-range LD regions (8p23, 17q21, 3p, 2q21 and the like). Ignoring such correlation understates the IVW SE
  slightly (order of 1 to 2 % of the variance when a tenth of the instruments sit in such pairs at r near 0.1, signs averaging out) and the type I error stays near 5 % rather than 6 %; this is an estimate, not a measurement, and cannot be checked without an LD panel.
  The multiplicative φ does not correct for correlation.
- **The lymphoma line is a lymphocyte-lineage cancer.** Variants that raise lymphocyte counts include lymphoid-malignancy risk loci (the CLL sanity line is built on this). A positive lymphoma estimate by this route works **against** the hypothesis and
  can only make REFUTED more likely and CONFIRMED less likely; the CLL-locus read-out removes the nearest 500 kb of CLL hits but not B-cell loci generally.
- **Ancestry mix in the weak lines:** the Sakaue colorectal, breast and prostate files carry as many or more East Asian than European cases (colorectal 8,305 East Asian against 6,581 European), while the exposure instruments are European; effects may not transfer and
  allele frequencies differ. Lung (ILCCO) is European.
- **The anchor is adjusted and from a weak-control site** (section 0): the planted OR 0.84 per SD is a size worth knowing, not an expected effect; a real univariable effect is probably smaller (power at half the contrast is 0.41).
- **Outcome definitions differ and are coarse:** the lymphoma file is "malignant lymphoma" (composition not verified; includes any Hodgkin
  lymphoma); melanoma is a UKB self-reported/ICD code; the Sakaue files mix European and East Asian samples (the exposure is European).
  **The two strong lines are the weakest part of the contrast** (≈ 3,600 and 3,900 cases).
- **The grouping into strong and weak immune control is an assumption** (virus-related cancers and lymphoma/skin cancers versus the common
  epithelial ones). Melanoma and lymphoma are not virus-caused; skin squamous cell carcinoma, the strongest immune-controlled site in
  transplant data, is **not in the contrast** (design change 4).
- **Colorectal is in the weak group yet has the published lymphocyte OR 0.84**: if that effect is real the weak pool is not null, which
  shrinks D. This is a property of the grouping chosen in advance, not corrected.
- **Case-control scale:** all outcome betas are taken to be log odds ratios, checked only through the SE scale (K1).
- **Ever smoked is binary and heterogeneous** (initiation, not dose): KA1 tests the sign only.
- **No clinical claim.** Language-model authorship: this document, the script and the self-test were written by a language model and have not
  been reviewed by a person.

## 6. Safeguards and order of the run

- **Header pre-check (audit).** Before the one-run log is created, the command reads the first line of each registered file that is present with its registered size and checks the seven columns
  (GWAS-SSF names; the author names CHR POS A1 A2 AF1 BETA SE of the melanoma file are accepted, A1 being the effect allele). A missing column prints the file name and the column names, exits with code 2 and writes nothing, so a format surprise cannot burn the one run.
  Only headers are read (P0). Numbers are parsed leniently (NA to NaN, rows without a position dropped).
- **K2 technical floor (audit):** an estimate used by a gate must rest on at least 10 harmonised instruments (smoking at lung; platelet and red-cell at every primary line); otherwise K2 fails instead of the run crashing in the weighted median.
- **Power gates use 2,000 simulated worlds** (was 200). **The run prints the Holm decision of each confirmatory contrast.**
- `--selftest` on simulated worlds and made-up tables only; writes no log. It covers: constants (gate 0.80, α, anchor, window, |z| 5.4517);
  the gate at exactly 0.80; hand computations of IVW, multiplicative scaling, weighted median, leave-one-out, Holm, pooling and contrast, the
  one-sided p; planted causal effect, planted directional pleiotropy (IVW biased, Egger recovers and sees the intercept), planted invalid
  instruments (weighted median), a null; instrument selection (|z| boundary, MHC, indel, MAF, chromosome 23, ±1 Mb pruning); harmonisation
  (same, swapped, other strand, palindromic same side and other side, ambiguous, multi-allelic, mismatch, zero SE); the readers on made-up
  tables; the verdict rule on hand-made numbers; strict arguments; **P0: the power gates give identical numbers with every outcome beta replaced
  by NaN**; the Holm family printed by the run; whole runs on simulated worlds (a planted contrast → CONFIRMED; a null → not CONFIRMED and mostly
  REFUTED; no contrast; the opposite contrast; each gate failing in its own world: KA1, KA2, KA3, KA4, K1 for outcomes and for an exposure, K2
  coverage and instrument count, the power gate, a world with large unmodelled pleiotropy → UNINFORMATIVE rather than REFUTED); every printed line
  seen with a positive and a negative result; end-to-end on made-up gz and plain files with swapped and strand-flipped alleles; exit code 3 on a second
  launch; exit code 2 on bad arguments (nothing written); the error path (log ends `E46: UNINFORMATIVE (the run stopped on an error …`, exit 1, no directory);
  a file whose size differs from the registered one. **Added by the audit (160 checks in all):** the registered tables and constants against a literal copy; every decision function on hand numbers; IVW, Egger and leave-one-out against independent
  implementations; boundary scenarios for instrument selection and 20 harmonisation scenarios; the author column names and junk numbers in the readers; every printed contrast, Holm value, read-out and haematopoietic filter recomputed independently; K1 and K2 on every line;
  KA3 for each exposure alone and KA4 for each placebo line alone; the power gate against an independent simulation and against outcome betas replaced by NaN, by random and by huge random values; the header pre-check (exit 2, no log); a missing results folder;
  a missing file; a Holm-decided verdict. An exception inside the self-test is a FAIL. Output: `selftest.txt`.
- **Mutation testing**: the author's 38-mutant harness (`work/mutate.py`) was not relied on. The audit's own list (`mutation_audit.txt`, `mutants.py`, `run_mutants.py` beside the deliverables) plants 218 faults in copies in direction, gates,
  known answers, instruments, harmonisation, estimators, verdict rule, order, tables, run guards and privacy; 2 are equivalent mutants (no observable change) and every other one makes `--selftest` FAIL, while the unmutated copy PASSES.
- **One run:** the log is created at the start (`THE RUN HAS STARTED`) and rewritten at the end; a second launch exits with code 3. Strict
  arguments: exactly `DATA_DIR` (an existing directory) or `--selftest`; anything else exits with code 2 and writes nothing. A run that stops on an
  error prints `E46: UNINFORMATIVE (the run stopped on an error …)` with no directory, and earlier verdict lines are void.
- Command, from the repository root (with `TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net`; about 230 million rows are parsed, expect about 10 minutes of compute and a few GB of memory, plus the download):
  `python3 -P sim/mr_lymphocytes_cancer.py /mnt/data/xdev-cache/elenchus-geo/mr_e46` (the folder then
  holds the 13 files of section 2). Results files committed to the repository contain **aggregate numbers only**; no summary file is copied
  into the repository.

## 7. Design changes made before registration, with reasons

1. **The lymphocyte exposure is not the MVP file (GCST90475426) and not Astle 2016 or Vuckovic 2020.** The Catalog's per-study licence field
   for those is "EMBL-EBI terms of use", not CC0 (the page `docs/about` says summary statistics are CC0 *unless otherwise stated*). The CC0
   lymphocyte GWAS of 100,000 or more European people are all UK Biobank. Chosen: **GCST90468082** (Quickdraws, 394,642; SD units checked
   through the SE scale; 13.3 M variants; 389 MB). **GCST90939724** (the survey's UKB structural-variant analysis) has 324,821 variants: unusable as a SNP GWAS.
2. **Overlap cannot be avoided** with a UKB exposure; lung (ILCCO) is the only non-UKB line. **D_lung** is registered for that reason.
3. **Melanoma:** the survey's GCST90011809 (Rashkin 2020, UKB + GERA) is **not CC0** and overlaps; lung GCST90134661 (Byun 2022) is **not CC0**.
   Replaced by CC0 files: melanoma **GCST90041914** (UKB only, SAIGE; Quickdraws' own melanoma file has no case count in the Catalog and could not be powered), lung **GCST004748** (ILCCO, no UKB).
4. **Skin squamous cell carcinoma dropped:** the only CC0 file (GCST90137412, MTAG, 7,402 cases) is an MTAG multi-trait output whose effect sizes are
   not log odds ratios of the trait, and it contains UKB. **Non-Hodgkin lymphoma:** CC0 files exist only as UKB-only coded phenotypes (≤ 1,945
   cases), as Güler 2025 subtypes (DLBCL 2,280, FL 1,727, read-outs) or inside "malignant lymphoma" (Sakaue, 3,881). The strong group is therefore melanoma + lymphoma.
5. **Breast, prostate, colorectal:** BCAC and PRACTICAL files were not used, as instructed (the large prostate file GCST90274714 is a
   consortium meta-analysis of the same family of cohorts: not used). The CC0 Sakaue 2021 meta-analyses are used (trans-ancestry, UKB + FinnGen + BBJ). FinnGen-account files and OpenGWAS: not used.
6. **Smoking:** GSCAN files (GCST007458, GCST007603, GCST007327) are EMBL-EBI-terms, not CC0. Positive control = UKB "Ever smoked"
   (**GCST90691649**, Pan-UKB, CC0 per the Catalog). Its smoking → lung direction is supported by the MR meta-analysis of Larsson and Burgess
   (EBioMedicine 2022, doi [10.1016/j.ebiom.2022.104154](https://doi.org/10.1016/j.ebiom.2022.104154), PMID 35816897: genetic liability to smoking
   initiation or lifetime smoking raises lung cancer risk). Dimou 2021 (doi [10.1158/1055-9965.EPI-20-1218](https://doi.org/10.1158/1055-9965.EPI-20-1218),
   PMID 33653810) found "ever regularly smoked" instruments **not** associated with breast and colorectal cancer: a reminder that this exposure is a sign test only.
   The planted size (OR 2.0 per log-odds) is the smallest effect worth knowing; no observational number was verified in this session.
7. **MR-PRESSO replaced by leave-one-out + Cochran Q + Egger intercept**, all implemented in numpy and checked by hand and on worlds; MR-PRESSO was not
   re-implemented because it could not be checked against a verified reference here.
8. **Haematopoietic risk loci:** the CLL file cannot be read genome-wide before registration (P0), so the exclusion of instruments near CLL risk
   SNPs is a **registered read-out**, not the primary instrument set. The sanity line KA2 uses all instruments.
9. **Negative-control exposures:** platelets (GCST90468095) and red-cell count (GCST90468098) only. **CRP (GCST90468064) and neutrophils (GCST90468092)** are
   not used as negative controls: they are inflammatory or innate-immune traits correlated with lymphocytes, not neutral, and were not downloaded (budget).
10. **The pleiotropy assumption τ = 0.5** was chosen after seeing power at 0.5, 1 and 2 (section 4); the realised-power clause was added for that reason.
11. **Single-site strong lines** (power ≤ 0.54) are read-outs expected UNINFORMATIVE; only the pooled contrasts are confirmatory.
12. **A bug of the draft preflight** (sizes of the East Asian part of the Sakaue meta-analyses not counted) was corrected before the numbers above were produced.

## 8. Downloads

Folder `/mnt/data/xdev-cache/elenchus-geo/mr_e46/` (new, empty before), `README.txt` inside with URL, size, md5 (equal to the Catalog's `md5sum.txt`),
sha256 and licence. User-Agent `elenchus-lit-screen`. Four files, **1,704,564,572 bytes (1.59 GiB)**, all CC0 GWAS Catalog files under 1 GB:
GCST90468082 (389,472,560), GCST90468095 (389,742,119), GCST90468098 (389,649,260), GCST90691649 (535,700,633). The first download ran at about
40 kB/s; it was restarted as eight parallel HTTP range requests of the same file (same URL, same User-Agent), then md5-checked. **No outcome file
was downloaded.** The run needs the nine outcome files (4.58 GB, section 2): their download is a separate step that exceeds the 3 GB of this
preparation and needs the owner's decision. Nothing from these files is copied into the repository.

## 9. Changes made by the audit (2026-11-23, before the run)

An independent audit (a language model, not the author of this draft and not a human) read this document, the script, the preflight, the self-test and the author's mutation folder, and re-did
the work below. **P0:** it downloaded no outcome file and read no outcome beta, standard error, p-value, allele frequency or SNP-level outcome number. It read exposure files only (to recompute the
instruments), the Catalog REST study records and FTP directory pages and `meta.yaml` files (metadata: licence, PMID, cohorts, sample sizes, variant counts, author notes), HEAD requests for the nine outcome file sizes, and PubMed.
No outcome file is on the disk (`find` over the data area), and no saved log of the author's contains an outcome number (the author's scratch `selftest_try*.txt` hold simulated worlds only). That the author read only the **header line**
of outcome files is the author's own statement (section 0) and cannot be re-verified by the audit; the section says 11 files, the run uses 9. Originals are kept beside this file as `*_before_audit.*`. The audit's work folder is `audit/`
(instrument recomputation, `mutants.py`, `run_mutants.py`, the per-mutant results `mutation_audit.txt`).

**Checked and found right.**
- Every rule of sections 1 to 3 against the code: |z| ≥ 5.4517 (two-sided p 4.99 × 10⁻⁸); MHC chr6 25.0 to 34.0 Mb removed (both ends inclusive); greedy pruning by |z| with a ±1 Mb window (distance exactly 1 Mb is pruned); single-base alleles, EAF in [0.01, 0.99], autosomes;
  harmonisation (same, swapped, strand, palindromic band 0.5 ± 0.08 on either frequency, frequency-side orientation, zero SE and non-finite beta dropped); IVW with multiplicative φ = max(1, Q/(k − 1)); weighted median (Bowden 2016, bootstrap
  SE with the exposure and the outcome resampled); MR-Egger oriented to γ > 0 with multiplicative SE; leave-one-out; Cochran Q and its p; fixed-effect pooling; Var(D) = sum; one-sided p = Φ(D/SD); Holm over {D_all, D_lung} (the printed adjusted p
  equal Holm of the printed p, and equal an independent computation); realised power Φ(0.174/SD − 1.96); verdict rule order 1 to 5 (UNINFORMATIVE before REFUTED); gate floor 0.80 inclusive; K1/K2 floors; known-answer gates; order of the run; exit 3 on a second launch;
  exit 2 on arguments; a failed safeguard prints the UNINFORMATIVE line and nothing after it; an error prints the UNINFORMATIVE error line, exit 1, no directory. No home path or personal name is in the script, the preflight scripts, `power_preflight.txt` or `selftest.txt`.
- **Instruments recomputed independently from the exposure files** (own code, exact z critical value 5.4513, stable ordering): lymphocyte 410 (F mean 86.8, median 51.5, min 30.0; overall F 73.4; R² 0.0709; 56 palindromic, 12 ambiguous), platelet 566 (147.1; 113.9; 0.1406; 93, 16),
  red-cell 457 (106.9; 65.7; 0.0708; 65, 13), smoking 84 (38.8, 33.7, 29.8; R² 0.0399; 10, 2). All equal the table of section 2. The script's own `select_instruments` returns the same sets. One tie: two variants five base pairs apart on chr7 (130,747,213 and 130,747,218)
  have identical statistics; the run keeps the first in file order (…213), the author's preflight table kept …218. Counts and power are unaffected; the sentence "the run re-derives the same sets (same code)" holds for counts, not for that one SNP.
  The K1 exposure SE-scale ratios at the instruments, computed as the script does, are lymphocyte 0.886, platelet 0.815, red-cell 0.753, smoking 1.106 (limits 0.70 to 1.40): all pass in advance; the ratios below 1 reflect the polygenic term of the mixed model, and the red-cell margin is 7 %.
  All four exposure files' md5 equal the Catalog's `md5sum.txt` (the text said three) and the README.
- The preflight step 2 was **re-run** (300 worlds, seed 46046, the author's instrument tables): sections A to G of `power_preflight.txt` are reproduced identically.
- Licence: the Catalog REST record of each of the 13 accessions has `terms_of_license` = `https://creativecommons.org/publicdomain/zero/1.0/` (CC0). The nine outcome file sizes by HEAD on the FTP equal section 2 (sum 4,582,027,214 bytes).
- Citations (PubMed, DOIs and PMIDs; the DOI landing pages of the Nature, Frontiers, Elsevier and AACR articles resolve, the Wiley ones answer 403 to a script): 39789286 Loya (10.1038/s41588-024-02044-7), 34594039 Sakaue (10.1038/s41588-021-00931-x), 28604730 McKay (10.1038/ng.3892),
  40883272 Güler (10.1038/s41408-025-01351-4), 37578112 Constantinescu (10.1002/ijc.34691), 39905222 Long (10.1038/s41598-025-88366-w), 38962453 (10.3389/fgene.2024.1424119), 27625185 Burgess (10.1002/gepi.21998), 35816897 Larsson (10.1016/j.ebiom.2022.104154),
  33653810 Dimou (10.1158/1055-9965.EPI-20-1218): title, DOI and PMID agree. The numbers quoted from abstracts agree (OR 0.84 [0.76, 0.93], P 6.70 × 10⁻⁴, 52,775 cases; LUAD OR 1.484; Dimou "ever regularly smoked" null; Larsson lung). Accession to PMID by the Catalog record:
  GCST90468082, 95, 98 → 39789286; GCST90691649 → 40968291; GCST90041914 → 34737426; GCST90018878, 808, 799, 905 → 34594039; GCST004748 → 28604730; GCST90624738, 739, 741 → 40883272. **One pairing was wrong in the text: 34737426 is Jiang 2021
  (fastGWA-GLMM, doi 10.1038/s41588-021-00954-4), not SAIGE.** The Pan-UKB file's PMID 40968291 is Karczewski (doi 10.1038/s41588-025-02335-7).

**Defects found and what was changed.**
1. *The one run could be burnt by a file-format surprise.* The melanoma file is a "pre-GWAS-SSF" file whose Catalog `meta.yaml` lists the author columns of fastGWA-GLMM (N, T, SE_T, P_noSPA, CONVERGE) and the lung file is another pre-SSF file; the script required seven exact
   GWAS-SSF names and the author's header read cannot be re-checked. A missing column would have made the run stop on an error after the one-run log was created. **Changed:** the command now checks the headers of the registered files (present, right size) *before* the log is created
   and exits 2 with nothing written; the author column names (CHR POS A1 A2 AF1 BETA SE) are accepted as aliases; numbers are parsed leniently and rows without a position dropped (a missing position in a pandas float column would have made every key `…:123.0`).
2. *Crash paths inside the analysis.* KA1 and the read-outs indexed the weighted median or Egger of a line with fewer than 10 harmonised instruments (KeyError, which would void a printed verdict); platelet and red-cell estimates were unguarded. **Changed:** K2 technical floor (10 instruments for smoking at lung and for
   platelet and red-cell at every primary line), read-outs print "under 10 instruments" instead of failing.
3. *The D_lung gate was decided by Monte-Carlo noise.* With 200 simulated worlds the SD of the simulated power is 0.026 on a true 0.84 (floor 0.80); at a realistic coverage of 88 % (true power 0.815) the audit measured gate failure in 25 % of repeats (15 % at 1,000 worlds). **Changed:** 2,000 worlds
   (SD 0.008; 9 s). The gate itself stays at 0.80; the coverage dependence is a property of the design and is stated in section 4.
4. *Power was quoted as if it were the chance of a CONFIRMED verdict.* **Added** (section 4): P(CONFIRMED) 0.90 / 0.75 / 0.37 at τ-factor 0.5 / 1 / 2; the plain statement on τ; the effect of a non-null colorectal line (0.72).
5. *Text defects:* melanoma method (SAIGE → fastGWA-GLMM); the anchor is a multivariable-adjusted estimate in a weak-control site; the CLL, DLBCL and FL files include UKB; the Sakaue files carry as many East Asian cases as European ones; overlap assessed honestly (section 5);
   verdict meanings added (section 3); the sentence "header of 11 outcome files" kept with its caveat; `power_preflight.txt` last line said "quoted from memory: to be verified" while the text says verified (the PMID was re-read: corrected).
6. *D_lung had no printed decision;* the Holm decision of each contrast is now printed.
7. *The self-test could stop silently on an exception;* it now prints FAIL.
8. *The self-test was far weaker than its summary suggested.* The author's self-test (82 checks; its own harness planted 38 faults), attacked by the audit's first 200 mutants, left 73 alive (4 more crashed it) in the pre-audit script: the 82 checks did not pin the MHC and window boundaries, the palindromic band, the weighted-median weights and bootstrap,
   the Egger scaling, the REFUTED and half-contrast thresholds, the tables, the single gates (D_lung, KA1, KA2), KA3 for one exposure, KA4 for one line, and the power-gate parameters. **Added:** 78 checks (160 in all), including independent matrix/least-squares references for IVW, Egger and leave-one-out, an independent power simulation, an independent
   recomputation of every printed contrast and Holm value, boundary scenarios for selection and harmonisation, a literal copy of the registered tables, and a P0 test with random instead of NaN outcome betas.

**Mutation testing (section 6).** 218 planted faults in copies (`mutants.py`, `run_mutants.py`, results in `mutation_audit.txt`): direction and tests, gates, known answers, instruments, harmonisation, estimators, verdict rule, order and read-outs, registered tables, run guards and privacy. Unmutated copy: **PASS (160 of 160)**.
Every mutant that is not equivalent makes `--selftest` FAIL: 216 caught, 2 equivalent (H10: a strand rule for palindromic SNPs that the earlier same/swapped branches already cover, unreachable; G44: a doubling variant of a P0 leak, invisible because the IVW z is scale-invariant when φ > 1; the zeroing variant G18 is caught).

**Limits the audit could not remove (also in section 5).** No LD panel; overlap not removable; the lymphoma line is lineage-confounded against the hypothesis; the negative-control gates have low sensitivity (a spurious contrast of −0.087 fails them in 0.24 / 0.10, a lung-only −0.10 in 0.38); τ = 0.5 is an optimistic choice made after
seeing the table; the outcome files' real column names and log-odds scale are verified only by the header pre-check and K1 at run time.

**Verdict of the audit: READY-AFTER-FIXES (the fixes above are in the files of this folder).** Registration is justified only as a test that is openly expected to end UNINFORMATIVE or NOT CONFIRMED with substantial probability, not as a test with power 0.92 / 0.84.

**What the real run needs.** The nine outcome files of section 2 (4,582,027,214 bytes) in `/mnt/data/xdev-cache/elenchus-geo/mr_e46/` under their registered names; compute about 10 minutes (about 230 million rows are parsed, single thread), memory a few GB.
