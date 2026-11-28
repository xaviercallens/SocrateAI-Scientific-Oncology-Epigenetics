# Other drugs against the aspirin principle: literature review

**Status: written by a language model, not human-checked.** Design-level review only. Not clinical advice. No effect size here is to be used for calibration.

**Evidence level.** Every claim below rests on a PubMed abstract or metadata record only. No full text was read. PMIDs marked (prior) are carried over from `results/aspirin_principles_review.md` and were not re-fetched in this session. PMIDs marked (new) were fetched in this session. Claims with no PMID are model reasoning, not literature.

## 0. The framework being applied

From `results/aspirin_principles_review.md` section 5 and `docs/PROPOSITIONS-MODELES.md` section 11. A drug is a candidate for a conditional multiplier on clone growth g if:

1. It lowers net growth or survival of already initiated clones, not mutation supply.
2. The benefit is delayed (years to decades) and limited by age or clone burden.
3. Response is conditional on tissue state.
4. Observational links are discounted for immortal-time and healthy-user bias.
5. The harm side is part of the model.
6. Immune clearance and growth slowdown cannot be separated in a net-growth fit.

Table rows follow the six items requested: (1) target and slot, (2) tissue-state condition, (3) delay and age limit, (4) evidence, (5) harm, (6) g-multiplier pattern and held-out test design.

## 1. Metformin

| Item | Content |
|---|---|
| (1) Target and slot | AMPK activation and mTOR inhibition, lowered insulin/IGF signalling (PMID 24520038, prior, review). Candidate slot: g (growth signalling) or none, if the effect is systemic via insulin. Not initiation r. |
| (2) Tissue-state condition | Unknown. MA.32 reported a 6% fall in CA 15-3 on metformin, independent of tumour characteristics and BMI (PMID 34485814, new): a biomarker response, not a predictor of outcome. No validated tissue predictor found. |
| (3) Delay and age limit | Not established. Adjuvant trial ran 5 years with median follow-up of 8 years (PMID 35608580, new). No age limit identified. |
| (4) Evidence | Randomised: MA.32, 3649 patients, ER/PgR+ invasive disease-free survival HR 1.01 (0.84-1.21), null (PMID 35608580, new). Same trial: new primary cancers HR 1.25 (0.94-1.68), no reduction (PMID 37695982, new). Colorectal adenoma recurrence, 1-year Japanese trial, RR 0.60 (0.39-0.92) for adenoma or polyp prevalence, small, single-country, short (PMID 26947328, new; abstract-only). Observational: effects of 20 to 94% in cancer risk traced to time-related biases; three studies avoiding the bias found no effect (PMID 23173135, new). Pancreatic survival: effect exaggerated by immortal-time bias (PMID 30848544, new); also PMID 26537119, 33453371 (prior). **Bias risk: high** (immortal time, comparison with second-line treatments, healthy user). |
| (5) Harm | In MA.32, grade 3 non-haematological events 21.5% vs 17.5% (P = .003), with diarrhoea, hypertension, irregular menses reported (PMID 35608580, new). Lactic acidosis not examined here. |
| (6) g-multiplier pattern, held-out test | The trial results are null on both recurrence and new primaries in a population with a 5-year exposure. A g multiplier is not supported at the incidence-endpoint level. A held-out test would need a population without diabetes, an incidence endpoint (adenoma recurrence at colonoscopy is an intermediate), exposure of 5 or more years, time-zero defined at first prescription, and a pre-set age band. The 1-year adenoma trial cannot discriminate g from r. |

## 2. Statins

| Item | Content |
|---|---|
| (1) Target and slot | HMG-CoA reductase; lower mevalonate-derived prenylation (RAS, Rho). Candidate slot: g, speculative. Nothing here suggests r. |
| (2) Tissue-state condition | None found. Not searched at full text. |
| (3) Delay and age limit | Unknown. Trial exposure was median 4 to 5 years. |
| (4) Evidence | Randomised, large: individual-participant-data meta-analyses of statin trials found cancer incidence RR 1.00 (0.96-1.04) over a median of about 5 years (PMID 21067804, new), 1.00 (0.95-1.06) overall and at no particular site (PMID 16214597, new), and no adverse effect on cancer incidence in either sex (PMID 25579834, new). Observational: lower cancer-specific mortality after diagnosis, HR about 0.8 (PMID 31069997, 25890842, prior). Contradicting secondary analysis of a trial: statin use over 3 years associated with higher adenoma risk, RR 1.39 (PMID 20403998, prior). **Bias risk: high** (healthy user, indication, immortal time). |
| (5) Harm | Not assessed in these abstracts beyond "no excess cancer". |
| (6) g-multiplier pattern, held-out test | The randomised data are flat for incidence at 5 years. A late effect cannot be excluded (a lag of decades is untested) but there is nothing to model. A test would need a long post-trial follow-up of an existing statin trial with site-specific cancer incidence at 15 or more years, and a tissue-state stratum. |

## 3. Celecoxib and other NSAIDs

| Item | Content |
|---|---|
| (1) Target and slot | COX-2 (celecoxib) or COX-1/2 (non-selective NSAIDs); lowers PGE2. Same slot as aspirin: g, plus an immune-clearance route not separable from g. |
| (2) Tissue-state condition | 15-PGDH level (sulindac and aspirin overcame low-15-PGDH resistance in mice, PMID 25503930, prior). In the adjuvant celecoxib trial, post hoc, ctDNA-positive patients had a better response (in the ctDNA-positive group a benefit with CI 0.40-0.96 was reported, point estimate not read; ctDNA-negative not significant, interaction P .41 and .33, so not a proven predictor; PMID 41343176, new). |
| (3) Delay and age limit | Adenoma prevention shown within 3 years (PMID 16943400, new). Incidence delay not tested. ASPREE reported lower colorectal incidence in non-aspirin NSAID users at baseline, HR 0.74 (0.56-0.98), observational within an RCT (PMID 40515653, prior); older participants, so age limit is not shown here. |
| (4) Evidence | Randomised: celecoxib reduced adenoma recurrence but with cardiovascular events (risk ratio 2.6 low dose, 3.4 high dose; PMID 16943400, new); combined APC and PreSAP hazard ratio for a composite cardiovascular endpoint 1.9 (1.1-3.1) (PMID 16943394, new). Adjuvant stage III colon cancer, 3 years of celecoxib added to chemotherapy: DFS not significantly improved; 5-year OS 84.3% vs 81.6%, HR 0.86 (0.72-1.04) (PMID 33821899, new). **Bias risk: low for adenoma and adjuvant trials; high for non-aspirin NSAID cohort data.** |
| (5) Harm | Cardiovascular events in a dose-related way (PMID 16943394, 16943400, new); hypertension and creatinine rise in adjuvant arm (PMID 33821899, new). Gastro-intestinal bleeding for non-selective NSAIDs (not re-checked here). |
| (6) g-multiplier pattern, held-out test | Adenoma-stage effect is compatible with a growth multiplier on small clones. The failed adjuvant trial is compatible with the "benefit vanishes with large clone burden" idea (item 4 of the framework) but also with simple lack of effect. A test would need a pre-specified tissue stratum (15-PGDH or ctDNA), a primary-prevention cohort of at least 10 years, and an endpoint of advanced adenoma or colorectal incidence. Cardiovascular events must be a competing outcome. |

## 4. mTOR inhibitors (sirolimus, everolimus)

| Item | Content |
|---|---|
| (1) Target and slot | mTORC1. Slot: g (and cell survival). Possibly immune-modulating (T cells), so net growth with immune effects are not separable. |
| (2) Tissue-state condition | Not found for prevention. In the mouse EGFR-mutant lung model, mTOR activation is an early event and rapamycin prevented tumour development (PMID 24931608, new; mouse only). |
| (3) Delay and age limit | Skin cancer effect appeared within 2 years and was maintained at 5 years in transplant recipients (PMID 30016177, new). Age limit not assessed. |
| (4) Evidence | Randomised, high-risk population: switch from calcineurin inhibitor to sirolimus in kidney transplant recipients with prior squamous cell carcinoma lengthened survival free of new SCC (hazard ratio 0.56, 0.32-0.98 for the main comparison; PMID 22830463, new); 5-year follow-up 22% vs 59% with new SCC (PMID 30016177, new). Meta-analysis of 5 randomised trials, 1499 patients: non-melanoma skin cancer RR 0.49 (0.32-0.76) (PMID 23167339, new). Another meta-analysis: sirolimus users had lower kidney cancer (IRR 0.40) and higher prostate cancer (IRR 1.85); no protection for other cancers (PMID 26108799, new). **Caveat: the comparator is a calcineurin inhibitor (cyclosporine) that itself raises skin cancer risk, so the effect may be partly removal of harm, as the authors of PMID 26108799 note.** Everolimus: no prevention trial found in my search. |
| (5) Harm | Serious adverse events 0.938 vs 0.250 per patient, and 23% discontinuation for adverse events in the sirolimus arm (PMID 22830463, new); stable graft function. |
| (6) g-multiplier pattern, held-out test | The best human randomised signal in this review for a growth-slot drug, in a single site (skin) and a single immunosuppressed population. It does not transfer to a general-population incidence model without an immunosuppression term. A test would need a second immunosuppressed cohort (heart or liver transplant, with site-specific skin and solid cancers), time zero at conversion, and a calcineurin-inhibitor-only comparator. The prostate signal is a warning for sign changes by site. |

## 5. Beta blockers

| Item | Content |
|---|---|
| (1) Target and slot | beta-adrenergic receptors; stress-axis signalling, possible immune and metastasis effects. Slot: none or metastasis, not g in an incidence model. |
| (2) Tissue-state condition | None established. In a perioperative colorectal biomarker trial, propranolol plus etodolac changed tumour transcription-factor activity (CREB and others) (PMID 32533792, new). |
| (3) Delay and age limit | Perioperative window of days to weeks; effect is on dissemination at surgery, not on slow clone growth. |
| (4) Evidence | Randomised: all small. Pancreatic resection trial closed early, 26 randomised, 9 treated, distant recurrence 11.1% vs 54.5%, no firm conclusion (PMID 40402347, new). Colorectal biomarker trial, 34 patients, recurrence 12.5% vs 33.3%, P = .239 (PMID 32533792, new). Systematic review of 7 RCTs: signal in perioperative use, inconclusive otherwise (PMID 40652143, new). Observational: cancer-specific mortality HR 0.89; after removing immortal-time-biased studies, overall survival HR 1.00 (PMID 26340056, 27179912, prior). **Bias risk: high.** |
| (5) Harm | Not reported in these abstracts beyond "no safety concerns" in a trial too small to say (PMID 40402347, new). |
| (6) g-multiplier pattern, held-out test | The pattern is perioperative and about spread; it does not look like a g multiplier. No held-out test is proposed within an incidence model. |

## 6. Vitamin D

| Item | Content |
|---|---|
| (1) Target and slot | Vitamin D receptor; differentiation and growth effects. Slot: g, weak. Not r. |
| (2) Tissue-state condition | Baseline 25-hydroxyvitamin D was too sparsely measured in the trials to conclude (PMID 37004841, new). |
| (3) Delay and age limit | VITAL follow-up of 5.3 years; cancer HR 0.96 (0.88-1.06) (PMID 30415629, prior). A lag longer than the trial is untested. In the IPD meta-analysis, daily dosing (not bolus) lowered cancer mortality by 12% and adults 70 years or older appeared to benefit most, post hoc (PMID 37004841, new). |
| (4) Evidence | Randomised: meta-analysis of vitamin D trials, cancer death RR 0.84 (0.74-0.95) (PMID 31405892, new); IPD meta-analysis of 14 RCTs, 104,727 participants, 2015 cancer deaths: cancer mortality fell 6%, not significant; subgroups post hoc (PMID 37004841, new). Incidence null in VITAL (PMID 30415629, prior). **Bias risk: low in trials; the mortality-versus-incidence mismatch suggests effect on progression or on case survival, not on initiation.** |
| (5) Harm | Not assessed in these abstracts. |
| (6) g-multiplier pattern, held-out test | The incidence null with a mortality signal is, if real, the pattern of a drug acting after clones exist (progression), which fits a g multiplier only if the model carries a mortality endpoint, which the repository's incidence model does not. A test would need cancer death at 10 or more years after randomisation by dosing schedule, with baseline 25-hydroxyvitamin D stratum pre-specified. |

## 7. SGLT2 inhibitors and GLP-1 receptor agonists

| Item | Content |
|---|---|
| (1) Target and slot | SGLT2 (renal glucose reabsorption); GLP-1 receptor. No established cancer-clone target; mediated through weight and insulin if at all. Slot: none identified. |
| (2) Tissue-state condition | None. |
| (3) Delay and age limit | Not applicable. |
| (4) Evidence | I found no randomised trial of cancer incidence as primary endpoint. A network meta-analysis reported a gynaecological tumour risk signal with tirzepatide and states it may be chance or bias (PMID 41310711, new). A meta-analysis in type 2 diabetes reports lower non-cardiovascular mortality RR 0.90 (0.81-0.99) for these classes, an overall mortality effect, not a cancer one (PMID 38211482, new). A search for cancer-specific evidence at depth was not done. **Evidence insufficient.** |
| (5) Harm | Signal for gynaecological neoplasms with tirzepatide, unconfirmed (PMID 41310711, new). |
| (6) g-multiplier pattern, held-out test | No site/time pattern available. Not a candidate. |

## 8. Ranked shortlist

**Best next candidate for the two-stage clonal expansion model:**

1. **Non-aspirin NSAIDs / celecoxib (COX-2).** Same slot as the aspirin work, so the structure, the 15-PGDH tissue-state idea and the competing-harm term already exist in the repository. Randomised adenoma data exist (PMID 16943400) and a randomised adjuvant null exists (PMID 33821899), giving a stage contrast. Weakness: the incidence-level randomised data are adenoma, not cancer; cardiovascular harm must be modelled. It adds little independence from the aspirin result (shared mechanism).
2. **Sirolimus (mTOR inhibitor), as a different-mechanism test.** Strongest randomised effect in this review (PMID 22830463, 23167339, 30016177) with a clear time structure. But the population is immunosuppressed with a harmful comparator, the site is skin, and the sign differs by site (prostate IRR 1.85; PMID 26108799). Usable only as a conditional model with an immunosuppression term. Treat as a design exercise, not a calibration source.
3. **Vitamin D**, only if the model gets a progression or mortality endpoint. Incidence null plus mortality hint (PMID 30415629, 31405892, 37004841).

**Do not model (evidence is biased observational or null):**

- **Metformin.** Observational effects were largely time-related bias (PMID 23173135, 30848544); the large randomised adjuvant trial is null for recurrence and new primaries (PMID 35608580, 37695982). Only a 1-year surrogate-endpoint signal remains (PMID 26947328).
- **Statins.** Randomised incidence is flat (PMID 21067804, 16214597, 25579834); the rest is observational and prone to healthy-user and immortal-time bias.
- **Beta blockers.** Perioperative, tiny trials, spread rather than growth (PMID 40402347, 32533792); observational signal vanishes after bias exclusion (PMID 27179912, prior).
- **SGLT2 inhibitors and GLP-1 agonists.** No cancer-incidence randomised evidence found.

## 9. Gaps

- Abstract-only throughout; no full text read. Tissue-state predictors were not searched at full-text depth.
- Several (prior) PMIDs were not re-fetched.
- Searches were one to two per drug, not systematic. Everolimus, SGLT2 and GLP-1 searches were thin; absence of evidence here means "not found", not "does not exist".
- ASPREE-type older-age data for statins and metformin were not searched.
- Harm sides for statins, beta blockers and vitamin D were not read in detail.
