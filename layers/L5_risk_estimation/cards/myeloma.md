Drafted 2026-11-28 by a language model, not reviewed by a human.

# L5 model card specification: multiple myeloma

Status reading: manifest PRIOR, with a specification and retrieved context only. **Owner to review l5_risk_myeloma (lower to DESIGNED if the bar is read strictly):** the retrieved item is a 2025 review of MGUS and smouldering-myeloma stratification schemes; the named models are recalled and unretrieved (tier X). Tiers: [L] retrieved, [X] recalled and unretrieved. **No personal risk is produced by this card or by any model built from it before VALIDATED_EXTERNAL on the target population (layers/POLICY.md, rule 4).** Population-level specification only.

> Repair note r1: the manifest status of l5_risk_myeloma is PRIOR with 9 PMID or DOI entries, of which 2 are not used in the layer 2 slot of the same cancer. Sources shared with layer 2 describe exposure or epidemiology, not prediction, and count once. Two or fewer independent entries: the PRIOR rests on thin independent support; owner may lower it.

## 1. Outcome and population
Two outcomes: (a) incident MGUS in a general population over 40, (b) progression from MGUS or smouldering myeloma to active myeloma or related disorders. Myeloma incidence is low (global age-standardised 1.78 per 100,000) with a precursor ladder that makes a multistate model natural [L, PMID:35843248].

## 2. Candidate inputs
| Input | Evidence read | Tier |
|---|---|---|
| Age, sex, region | global registry pattern, higher in men over 50 in rising countries | L, PMID:35843248 |
| Serum M-protein concentration | significant predictor of MGUS progression at 20 years | L, PMID:11856795 |
| Free light chain level and ratio (kidney-adjusted) | new reference intervals from 75,422 screened people | L, PMID:40440024 |
| Isotype (IgG, IgA, IgM, light chain) | relative risks of different related disorders | L, PMID:11856795 |
| Marrow plasma-cell percentage, cytogenetic lesions | progression risk varies with tumour burden and cytogenetics | L, PMID:40702148 |
| Body mass index | overweight RR 1.12, obese RR 1.21 for incidence | L, PMID:21354783 |
| Immune microenvironment markers | early immune changes in precursors | L, PMID:33409501 |
| Family history, ancestry, occupation | recalled, unretrieved | X |

## 3. Existing published models (not validated for this repository)
- Risk staging in established myeloma: R-ISS (4,445 patients, 11 trials) and R2-ISS (10,843 patients, 16 trials; training set 7,072) predict survival after diagnosis, not the chance of getting myeloma [L, PMID:26240224, PMID:35605179]. Their validation was within the original publications' data and is not a validation here.
- MGUS and SMM progression-risk models: a 2025 review covers risk stratification schemes across clonal plasma cell disorders [L, PMID:40702148, abstract only]; the individual named models (for example Mayo 20-2-20) are recalled, unretrieved [X].

## 4. Proposed model class (from the methods stack)
- Multistate model, with states none, MGUS, SMM, myeloma, death, estimated with interval censoring because the time of MGUS onset is unknown.
- Bayesian hierarchical model to partially pool across isotypes and screening centres.
- Gradient-boosted survival model on M-protein, light chains, marrow and cytogenetics as a benchmark; conformal intervals.
- Mechanistic layer-2 prior: r from MGUS prevalence by age, rho from progression rates.
- Failure modes to declare: detection bias in clinical MGUS series (people tested because of symptoms), lead-time and length bias in screening, kidney-function effects on light chains.

## 5. Validation requirements
Calibration of progression probabilities at 5 and 10 years; discrimination with time-dependent AUC; decision-curve analysis that counts harms of labelling and surveillance; subgroup by sex, ancestry, kidney function; temporal split; external validation in an independent screening cohort, with a recorded human reviewer; TRIPOD+AI.

## 6. Outputs with uncertainty
Stratum-level progression hazards with credible intervals. No individual-level output.

## 7. Data needed
Population-screening cohorts with long follow-up (the iStopMM design is the reference [L, PMID:34001889]), serial M-protein and free light chains, registry linkage, aggregated only into the repository.

## 8. Explicit statement
Until VALIDATED_EXTERNAL, no personal risk is produced, shown or implied by this card.
