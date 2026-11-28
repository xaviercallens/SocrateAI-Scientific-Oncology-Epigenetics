Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: glioma

Status reading: manifest PRIOR, with a specification and retrieved context only. **Needs owner decision to lower l5_risk_glioma to DESIGNED:** 1 source independent of layer 2, below the two-source bar. Read it as DESIGNED. Tiers: [L] retrieved, [X] recalled and unretrieved. **No personal risk is produced by this card or by any model built from it before VALIDATED_EXTERNAL on the target population (layers/POLICY.md, rule 4).** What follows is a specification and population-level scenario only.

> Repair note r1: the manifest status of l5_risk_glioma is PRIOR with 6 PMID or DOI entries, of which 1 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. With 1 independent entries this slot does not meet the two-independent-source bar and needs owner decision to lower to DESIGNED (an update cannot lower a status).

## 1. Outcome and population
Outcome: first incident diffuse glioma, by molecular type (IDH-mutant astrocytoma, oligodendroglioma, IDH-wildtype glioblastoma) in adults. Population baseline: malignant brain and CNS tumours about 6.89 per 100,000 per year, glioblastoma 51.5% of malignant tumours, higher in males for glioblastoma [L, PMID:39371035, abstract only]. Because the outcome is rare, absolute risks in a cohort are small and need very large samples.

## 2. Candidate inputs
| Input | Why | Evidence read | Tier |
|---|---|---|---|
| Age and sex | strongest baseline structure | registry pattern, PMID:39371035 | L |
| Genome-wide polygenic score | best retrieved discriminator | PRS-CS: OR per SD 1.93 for glioblastoma, R2 2.82%; trained on 10,346 cases and 14,687 controls by histology, 2,632 cases and 2,445 controls by molecular type; validated in 2 independent cohorts | L, PMID:38916140 abstract |
| Allergy and asthma history | inverse association | background statement only, no size | L, PMID:35029050 |
| Ionising radiation history (dose, age at exposure) | established factor | no size retrieved | L for direction, X for size |
| Pre-diagnostic plasma proteins (sTNFR2, sIL-2Ra, sIL-6R, sVEGFR2) | exploratory immune markers | 133 matched pairs; ORs 1.48 to 1.90; exposure time to diagnosis matters | L, PMID:35029050 |
| Mobile phone use | contested | OR 1.44 in one meta-analysis, mRR 1.01 in a graded review | L, PMID:28472042, PMID:39241333 |
| Rare germline syndromes | high penetrance in few families | recalled, unretrieved | X |

## 3. Existing published models (not validated for this repository)
- PRS-CS and PRS-CT glioma scores (Neuro-Oncology 2024): published in PMID:38916140; the abstract reports, for strata of the score, absolute risk of glioblastoma at age 60 of 0.107% in the 80th percentile versus 0.046% for average, and lifetime absolute risk 1.18% for glioma in the 95th percentile. These are the authors' modelled population strata, shown here as context only; they are not risk statements for any person and have not been validated by this repository. A preprint version exists (medRxiv, PMID:38260701) and is not counted as a separate source.
- No clinical absolute-risk calculator for glioma was retrieved. Any other named model is recalled, unretrieved [X].

## 4. Proposed model class (from the methods stack)
- Absolute-risk model: relative risk from the polygenic score and exposures, combined with registry baseline hazard and competing mortality (case-control plus registry design, as in the published score).
- Subtype-aware Bayesian hierarchical model with partial pooling across molecular types, because case counts by type are small.
- Conformal or Bayesian intervals on any stratum output; a mechanistic (r, g) prior from layer 2 when a fit exists.
- Failure modes to declare: transportability of scores across ancestries (training populations were mostly of European ancestry [X, recalled]); confounding by imaging intensity; changing classification after 2021.

## 5. Validation requirements (before any output beyond a specification)
Calibration (observed versus expected, by decile and by subtype); discrimination (AUC, C-index with intervals); decision-curve analysis against a "no stratification" strategy; subgroup performance by sex, age band and ancestry; temporal split because of the 2021 reclassification; external validation in an independent cohort, with a human reviewer recorded in the ledger; TRIPOD+AI reporting.

## 6. Outputs with uncertainty
Population stratum absolute risk with an interval, by subtype, for research analysis. No individual output. Output format: stratum, interval, calibration slope, data version.

## 7. Data needed
Biobank-linked cohorts with genotyping and registry-confirmed glioma by molecular type; radiation exposure histories; stored pre-diagnostic blood. Aggregates and synthetic fixtures only enter the repository (policy rule 7).

## 8. Explicit statement
Until VALIDATED_EXTERNAL, no personal risk is produced, shown or implied by this card.
