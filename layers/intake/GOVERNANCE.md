Drafted 2026-11-28 by a language model, not reviewed by a human.

# Governance of incoming data

Slot: `intake_privacy_federated`. This file describes options and a checklist. It is not legal advice; consent rules, data-protection law and ethics approval are decided by the data holder, the ethics body and qualified counsel. Policy rule 7: no data containing personal identifiers is ever committed to this repository; only aggregates and synthetic fixtures.

## 1. Sources and tiers
| source | what it supports | tier |
|---|---|---|
| PMID:36995759, scoping review of federated learning, privacy-enhancing technologies and data-protection law in medical research (abstract only) | federated learning reduces exposure but remains open to leakage attacks; the review reports that pairing it with differential privacy and secure multiparty computation is discussed as the route to data-protection compliance; its conclusions are a legal literature review, not a ruling | L, abstract only |
| PMID:36566312, review of Bayesian strategies in rare-disease trials (abstract only) | borrowing and adaptation as ways to combine prior information with sparse data; used in `ACTIVE_DESIGN.md` | L, abstract only |
| everything else in this file | general practice recalled by the author, unretrieved | X |

## 2. Consent
- Consent scope decides what a dataset can be used for. Record the scope for each cohort: broad research use, disease-specific, commercial use allowed or not, return of results, withdrawal route.
- Secondary use of trial data follows the trial's consent text and the sponsor's sharing terms (recalled, X).
- A cohort whose consent is silent on a use is treated as not available for that use until the data holder says otherwise.
- Recorded in `COHORTS.psv` column `governance`, and expanded in the filled template.

## 3. De-identification
| level | what it means here | in this repository |
|---|---|---|
| direct identifiers removed | names, addresses, record numbers, contact details | required before any data leaves the data holder |
| quasi-identifiers reduced | dates shifted or coarsened, rare categories pooled, geography coarsened | required for any shared table |
| small-cell suppression | counts below a threshold set by the data holder are suppressed or merged | required for aggregate tables |
| linkage risk | combinations of age, sex, diagnosis, date and place can re-identify | considered in each request |
De-identification lowers risk; it does not remove it, and genomic and methylation data are hard to de-identify (recalled, X).

## 4. Nothing identifying in git
- No individual-level records, no sample identifiers that map back to a person, no keys, no access tokens or credentials.
- Aggregates only: counts, rates, model coefficients, calibration tables, with small cells handled as in section 3.
- Raw data stay on the data holder's platform or a controlled workspace; the repository holds scripts and results.
- A pre-commit style check for obvious identifier patterns is a good future addition; today the loop's rule is that agents write only inside `layers/`, `results/layers_*` and `sim/layers_*`.

## 5. Where computation can run
| option | idea | strengths | limits | tier |
|---|---|---|---|---|
| central copy | data moved to one place | simple | highest exposure, often not permitted | X |
| trusted research environment | researchers work inside the holder's secure workspace and export checked aggregates | common for large cohorts; no raw export | output checking takes time; limited software | X |
| federated analysis | the analysis code travels to each site; sites return summaries or model updates | data stay local; allows several cohorts | leakage through updates remains possible; heterogeneity across sites; needs site engineering | L (PMID:36995759) |
| federated learning with differential privacy | noise added to updates so one person's presence changes outputs only by a bounded amount | formal privacy accounting | accuracy cost grows as the privacy budget tightens; rare subgroups suffer most | L (PMID:36995759, abstract) and X |
| secure multiparty computation | parties compute a joint result without revealing inputs | strong input protection | cost and engineering | L (PMID:36995759) |
| meta-analysis of site summaries | each site fits the same model, shares estimates and covariances | simple, widely accepted | needs a common protocol and harmonised variables | X |

Differential privacy has a budget epsilon; repeated queries spend it. A request names the budget and who tracks it. Epsilon values are set with the data holder, not guessed here.

## 6. Synthetic fixtures
Pipelines are built and tested on synthetic data before any real data are touched.
- Fixtures simulate the structure (age, sex, exposure, outcome times with censoring, missingness) from a stated generative model, so a script can be tested against a known truth.
- Fixtures are labelled synthetic in file names and headers, carry no real record, and live under `sim/` or `results/layers_*`.
- A fixture proves the code works; it carries no scientific claim. A fixture-derived number is never entered as evidence for a status above DESIGNED.
- Existing examples: `sim/layers_l4_ppv_table.py` (synthetic tests), `sim/layers_l1_hybrid_sketch.py`.

## 7. Governance checklist for an incoming dataset
| # | item | answer |
|---|---|---|
| 1 | data holder and contact path (not contacted by an autonomous run) | |
| 2 | consent scope covers this use | yes, no, unknown |
| 3 | ethics approval or exemption reference | |
| 4 | data-use agreement signed, by whom | |
| 5 | identifiers: what is removed, by whom | |
| 6 | where computation runs: central, TRE, federated | |
| 7 | privacy budget or output-checking rule | |
| 8 | small-cell rule | |
| 9 | what may leave the platform | |
| 10 | retention and deletion date | |
| 11 | data from outside the EU or UK subject to transfer rules | yes, no, unknown |
| 12 | synthetic fixture exists and the pipeline passes on it | |
| 13 | owner gate cleared (contact, personal information, status above PRIOR) | |
Any `unknown` stops the request at step 3 of the order in `README.md`.

## 8. What is deliberately absent
Legal interpretation, a template agreement, a statement that any named cohort will grant access, any instruction to a participant. These belong to the owner, the data holder and counsel.

## 9. Round 2 additions: submissions and settings outside high-income countries
| topic | statement | tier |
|---|---|---|
| form check | `sim/layers_intake_validate.py --submission FILE` rejects identifier-like columns and values, full dates, out-of-range values, wrong units and aggregate cells below the threshold unless suppressed; it checks form only | C-style tool, no ledger claim |
| synthetic fixture | `fixtures/synthetic_cohort_submission.psv` is a three-row synthetic table that passes the checker and exercises the pipeline; it describes no person | synthetic |
| individual-level tables | accepted inside the repository only as `kind=synthetic`; a real one is rejected by the checker (policy rule 7) | policy |
| community engagement and consent | the H3Africa AWI-Gen abstract describes community engagement, staff training and participant informed consent before data collection (PMID:29276616, abstract only) | L |
| international sharing | PCAWG reports data sharing across countries through compute clouds (PMID:32025007, abstract only) and EGA distributes data consented for specific approved uses with authorised access managed together with the data providers (PMID:26111507, abstract only) | L |
| data sovereignty and benefit sharing for populations that were under-represented in research | principles of this kind exist and matter for Africa, Latin America and Indigenous communities; the author recalls them and did not retrieve a source | X |
| local ethics bodies | the data holder's national or institutional ethics body decides; a repository row never replaces it | policy |
