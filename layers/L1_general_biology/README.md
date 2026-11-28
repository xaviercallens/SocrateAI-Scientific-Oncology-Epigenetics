# L1 General biology: the shared mechanistic scaffold

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure and hypothesis generation only. Policy: `../POLICY.md`. No diagnosis, no treatment, no risk figure for a person.

Sources and tiers: the C2 core is tier C (ledger C-068, C-042, `program/CLAIMS.psv`). Literature statements are tier L when the abstract was retrieved in this run (PubMed, abstract only, stated each time). Anything else is tier X.

## Scope

L1 holds what every cancer shares: how an initiated clone arises, grows and converts, and which biological processes move those numbers. It does not hold organ detail (layer 2), treatment effects (layer 3), assays (layer 4), risk (layer 5) or prevention (layer 6).

## State variables

| Variable | Meaning | Unit | Where it lives |
|---|---|---|---|
| r | rate of initiated cells appearing | per year | `cellmodel/clonal_expansion.py` |
| g | net growth of an initiated clone (division minus loss minus conversion) | per year | same |
| rho | conversion of a clone cell to a first malignant cell | per year | same |
| lag | years from first malignant cell to the endpoint of the fit (death, self-reported diagnosis or registry incidence; see the endpoint table below) | years | same |
| Period | dated multiplier on r, g or rho | none | same |
| clearance c | extra loss of clone cells by immune or other removal; folded into g in C2 | per year | slot `l1_immune_layer` (net-growth reading only) |
| e(t) | epigenetic state (planned): drift of methylation, silencing, clone-level epigenetic variation | per tissue | slot `l1_epigenetic_state`, EMPTY of fits |
| m(t) | microenvironment and ageing state (planned) | per tissue | slot `l1_microenvironment_ageing` |

Only r, g, rho and lag are fitted anywhere today. The rest are named places, not estimates.

### Endpoint of each fit (added in repair round 2)
| Fit | Endpoint | Data | Consequence |
|---|---|---|---|
| g about 0.088 to 0.0906 per year (C-042, C-068) | death from cancer | NHANES 1999-2014 linked mortality, self-reported survey, about 1,000 cancer deaths | lag absorbs post-diagnosis survival, treatment and detection; g is a net rate for a death endpoint |
| organ fits by self-reported diagnosis (C-048, C-049, C-040) | cancer told by the person | NHANES 1999-2014 questionnaire | a detection and recall endpoint, not registry incidence |
| colorectal engine (C-085 and the S3 rows) | registry incidence | SEER colorectal age-incidence | descriptive of incidence under screening; the adenoma compartment line stopped (C-087, C-090) |
"lag" in the table above means years from the first malignant cell to the endpoint of the fit (death, diagnosis told by the person, or registry incidence), not always "onset". An incidence-based reading in layers 2 and 5 is therefore not the same quantity as a death-based fit. The C2 hazard is a death hazard fitted on survey data; it is not offered as a layer 5 incidence feature until an incidence fit exists.

### What the FITTED status of `l1_clonal_core` rests on
The free-fit value of g (0.0906) is reported inside C-068, a row whose verdict is a refutation of fixing g at the blood-clone growth. No ledger row records the free fit as a separate result. FITTED here means a descriptive age-curve fit on a death endpoint, not a mechanism test and not a discriminating result.

## What the existing C2 core does and does not claim

Does: gives the exact hazard by age for the two-stage clonal expansion model (Moolgavkar-Venzon-Knudson), with dated exposures that multiply r, g or rho. The slot status FITTED means a descriptive fit of age curves with g free (about 0.088 to 0.0906 per year, C-042, C-068). It is not a mechanism test: the test E47 (C-068, REFUTED, likelihood ratio 18.64 against a bar of 3.84) rejected fixing g at the growth measured in blood clones (E22, C-042) against the free fit, so within C2 the clone-growth reading of g is refuted and the fit stays descriptive. C-068 is cited as the refutation, not as support for the reading.

Does not claim: that g is a biological mechanism rather than a net rate; that a better-fitting site (r, g or rho) identifies where an exposure acts; that blood-clone growth applies to solid-tumour precursors; anything about a person. Only three combinations of the underlying biology are identifiable from age at onset (r, g, rho); individual division, death and mutation rates are not. The two-phase shape of age incidence (an exponential phase, then a linear phase) is described for colorectal and pancreatic data in a retrieved abstract (PMID:18936480, Meza 2008, tier L, abstract only).

## Interfaces

| To | What L1 hands over | What L1 asks back |
|---|---|---|
| Layer 2 (organ models) | core code, tissue constants in `cellmodel/tissues.json`, the ontology table | per-organ r, g, rho, lag with the data that fixed them; organ-specific mechanisms that break the generic form |
| Layer 3 (treatments) | where a mechanism acts (r, g, rho, clearance, lag) as a typed site | which treatment hypotheses need a site L1 lacks (for example, a resistance state) |
| Layer 5 (risk) | simulator `simulate_onset`, hazard as a population-level feature, SBI scaffold | held-out discrimination and calibration of any L1 feature (policy rule 4 applies there) |
| Layer 4 (diagnostics) | lag as the window a test can act in, as a hypothesis | assay sensitivity by clone size |

Machine-readable form: the slot ids and `depends_on` in `manifest.json`. A new slot depends on the slot whose output it consumes.

## How a new mechanism is added and tested

1. Name the site: does it act on r, g, rho, clearance, lag, or add a state? Write it in `ONTOLOGY.md` with an assumption flag.
2. Write the extension as a function that returns a Period or a new state equation, in `sim/layers_*` or `cellmodel/` extensions (owner gate for `cellmodel/`).
3. Write a self-test with synthetic data where the truth is known: the code recovers what was planted, and a null case (mechanism off) returns no effect.
4. State the held-out target and the margin before reading it (rule P0 and the `gt7-mechanism-loop` skill give the procedure). Improvement is judged against `l1_clonal_core` on the same held-out data.
5. Check identifiability (see `HYBRID_ML.md`): can the new term be separated from g, r or rho with the data on offer? If not, the output is a net reading and says so.
6. Update the slot through an updates file. Statuses above PRIOR come only from a ledger row written by the main session.

## Files

| File | Content |
|---|---|
| `ONTOLOGY.md` | hallmarks and pathways mapped to r, g, rho, clearance, lag; assumption flag per row |
| `EPIGENETICS.md` | methylation, PRC2, clocks, field cancerisation, clonal haematopoiesis: established, hypothesis, what each would add |
| `HYBRID_ML.md` | neural and universal differential equations, SBI, Bayesian calibration; identifiability traps |
| `../../sim/layers_l1_hybrid_sketch.py` | runnable sketch: ABC recovery of g from synthetic age-incidence data |

Links: `../../program/MODEL.md` (the transcription of the methylation maintenance model G2), `../../cellmodel/README.md`, `../../docs/MODELE-BIOLOGIQUE.md`, `../../docs/IMMUNITE-FACTEURS.md`.

## Known silences and slot meaning (added in repair round 1)
PRIOR for an L1 slot means "named and sourced as a concept", not "a prior for r or g". The epigenetic-state slot rests on association papers (a clock, drift, clonal haematopoiesis, a review), none of which shows that drift or acceleration raises r or g. The immune-layer slot rests on two repository documents written by a language model and no retrieved abstract in this run; its tier is X.

The layer is silent on topics a sceptical reader will ask about. Each is recalled, unretrieved, tier X until sources are retrieved, and has a DESIGNED slot with a data request (see `manifest.json`):
| Silence | Why it matters for r and field cancerisation | Slot |
|---|---|---|
| Somatic mutation and positive selection in normal tissue (skin, oesophagus, endometrium and others) | the only observable constraint on initiated clone counts and growth in healthy tissue | `l1_normal_tissue_clonal_selection` |
| Stem-cell division number and the intrinsic-risk argument, with the critiques of it | an alternative explanation of organ differences that the organ cards touch through C-048 | `l1_intrinsic_risk_debate` |
| Mutational signatures as a measured exposure record | links exposure to r without relying on a self-reported history | `l1_mutational_signatures` |
| Metastatic seeding and tumour evolution | most cancer deaths; the core stops at the first malignant cell | `l1_metastasis_progression` (EMPTY, existing) and `l1_tumour_evolution_models` |
| Spatial and single-cell data | clone geometry, microenvironment | `l1_spatial_single_cell` |

## Round 2 extension: germline, survivorship, cachexia, ageing and immune competence

Drafted 2026-11-28 by a language model, not reviewed by a human. Added in round 2 to close a named gap: L1 had no germline slot and no survivorship slot that other layers could depend on. These are interface slots and state definitions. No fit exists for any of them. Nothing here is a statement about a person.

### Sources retrieved in this round (PubMed, abstract only unless stated, tier L)

| Source | PMID | DOI | Used for |
|---|---|---|---|
| "Cancer risks by gene, age, and gender in 6350 carriers of pathogenic mismatch repair variants", Genet Med (authors and year not recorded in this run) | 31337882 | not recorded in this run | germline: penetrance depends on gene, sex and age; prospective cohort of carriers |
| "Mortality by age, gene and gender in carriers of pathogenic mismatch repair gene variants", EClinicalMedicine | 37181409 | not recorded in this run | germline: mortality and ages at diagnosis in a surveilled carrier cohort (surveillance is part of the setting) |
| Mavaddat et al 2023, "Incorporating Alternative Polygenic Risk Scores into the BOADICEA Breast Cancer Risk Prediction Model", Cancer Epidemiol Biomarkers Prev | 36649146 | 10.1158/1055-9965.EPI-22-0756 | PRS: a rare-variant plus polygenic decomposition exists in a published model; small SNP-list changes shift the score mean |
| "Dutch Pharmacogenetics Working Group (DPWG) guideline for the gene-drug interaction of DPYD", Eur J Hum Genet | 31745289 | not recorded in this run | pharmacogenomics: a published guideline links DPYD deficiency to severe fluoropyrimidine toxicity |
| "Real-world study on fluoropyrimidine-related toxicity outcomes in cancer patients with selected DPYD variants", Int J Cancer | 40536615 | not recorded in this run | pharmacogenomics: variability of enzyme activity between variant carriers |
| Fearon et al 2011, "Definition and classification of cancer cachexia: an international consensus", Lancet Oncol | 21296615 | not recorded in this run | cachexia: consensus definition as a multifactorial syndrome with muscle loss |
| "Cancer Cachexia: Its Mechanism and Clinical Significance", Int J Mol Sci | 34445197 | not recorded in this run | cachexia: tumour-derived factors and cytokines named as mediators (a review) |
| "Immunosenescence and cancer: molecular hallmarks, tumor microenvironment remodeling, and ...", J Hematol Oncol | 40846970 | not recorded in this run | ageing: review linking immune ageing to surveillance and tumour microenvironment |
| "T-cell Senescence in the Tumor Microenvironment", Cancer Immunol Res | 40232041 | not recorded in this run | ageing: T-cell senescence in the microenvironment (a review) |
| "Incidence of second primary cancers among survivors of childhood cancer: A population-based study", Cancer Sci | 36345911 | not recorded in this run | survivorship: childhood cohort only, Osaka registry |
| "Clinical Care for People Who Survive Childhood Cancer: A Review", JAMA | 37750876 | not recorded in this run | survivorship: childhood cohort only; late effects are common |

Author names and years are given only where the retrieved record showed them. Where a title is all that was recorded, the row says so. Titles are from the retrieved records. Tier of every number inside those abstracts: not copied here, so no number from them is used below. Knudson two-hit reasoning, Lynch mechanism, UGT1A1 and sarcopenia thresholds are recalled, unretrieved, tier X.

### New state: germline profile G

A germline profile is a per-individual or per-stratum label that changes the parameters of the core before any exposure. It enters L1 as a typed modifier, never as a new fitted rate.

| Field | Meaning | Acts on | Flag |
|---|---|---|---|
| `gene_class` | pathogenic variant class (for example mismatch repair, BRCA1/2, TP53, APC) | r up, or an initiated-cell count n0 above zero at birth, or rho up | assumption: which site is a model reading (tier X); the penetrance by age, gene and sex is observed (PMID:31337882, tier L) |
| `prs_decile` or `prs_z` | measured polygenic component, with the score definition named | r (and possibly g) multiplier, small effect | assumption; the decomposition rare-variant plus polygenic is published for breast (PMID:36649146) |
| `pgx_class` | pharmacogene metabolizer class (DPYD, UGT1A1) | not a carcinogenesis parameter; a toxicity modifier read by layer 3 | tier L for DPYD (PMID:31745289, PMID:40536615), tier X for UGT1A1 |
| `ancestry_pc` | genetic ancestry axes, aggregated | calibration group, not a causal parameter | portability of scores across ancestries is a known limit, recalled, unretrieved, tier X |

Machine-readable version of the schema with a synthetic example: `../../results/layers_l1_germline_schema.json`. No identifiers, no real data.

Consumers (each layer decides in its own slots; this file does not edit them):

| Layer | What it reads from G | Condition |
|---|---|---|
| 2 organ models | per-organ r, rho multipliers by `gene_class`; carrier cohorts as a separate population with its own age curve | the carrier curve is fitted on carrier data, never obtained by scaling the general population |
| 3 treatments (toxicity) | `pgx_class` as a toxicity covariate on a treatment card | population-level scenario only; no dosing statement from this repository |
| 4 diagnostics | germline panel as an assay with sensitivity, variant-of-uncertain-significance rate and reporting rules | assay card, layer 4 |
| 5 risk | `prs_z` and `gene_class` as inputs to a risk model | policy rule 4: no individual figure before VALIDATED_EXTERNAL; calibration within ancestry group is required |
| 6 prevention | risk-stratified screening scenarios by `gene_class` | population scenarios with a harm and overdiagnosis analysis, policy rule 4 |

### New slots (round 2)

| Slot | Content | Status reached |
|---|---|---|
| `l1_germline_susceptibility` | hereditary syndromes as modifiers of r, n0, rho; penetrance by age, gene and sex as an observed target | PRIOR (two retrieved abstracts) |
| `l1_polygenic_score_input` | PRS as a measured covariate with score definition, ancestry and calibration limits | DESIGNED (one relevant retrieved abstract, so not PRIOR) |
| `l1_pharmacogenomic_modifiers` | DPYD, UGT1A1 as toxicity modifiers for layer 3 | PRIOR for DPYD (two retrieved abstracts); UGT1A1 is tier X |
| `l1_survivorship_recurrence_second_primary` | recurrence hazard after first treatment, second-primary hazard, late effects | DESIGNED (retrieved sources cover childhood cohorts only) |
| `l1_cachexia` | systemic wasting syndrome as a state c(t) in advanced disease, linking to survival and treatment tolerance | PRIOR (consensus definition plus a mechanism review, abstracts only) |
| `l1_ageing_immune_competence` | link from age to immune competence, hence to clearance c and to g | PRIOR as a concept only; see below |

### Survivorship, recurrence and second primaries

The C2 core stops at the first malignant cell and a lag to onset. A survivor has an onset that already happened. Three hazards follow, and each needs its own data:

| Hazard | Definition | What C2 can say | Data needed |
|---|---|---|---|
| Recurrence | return of the same cancer after a first treatment | nothing; no residual-clone state exists | stage, treatment class and time since treatment, from registries or trials |
| Second primary | a new, independent cancer | the general hazard from the core, plus a possible shift in r from shared exposure, germline class or treatment (a hypothesis) | linked registry records with first-cancer treatment class |
| Late effects (cardiac, endocrine and others) | non-cancer outcomes of treatment | out of scope for L1; recorded as outputs for layer 3 and 6 | follow-up cohorts |

The retrieved sources (PMID:36345911, PMID:37750876) concern survivors of childhood cancer only. They show that second primaries and late effects are studied in registries and cohorts. They are not evidence for adult survivors, for any rate, or for a shared mechanism. Identifiability trap: a second primary after a first is confounded by shared exposure, germline class, treatment and increased surveillance of survivors (detection bias). Without these covariates the excess cannot be assigned to treatment or to biology.

### Cachexia

Retrieved: a consensus definition as a multifactorial syndrome with ongoing skeletal muscle loss not fully reversed by nutritional support (PMID:21296615, abstract only, tier L), and a review naming cytokines and tumour-derived factors as mediators (PMID:34445197, abstract only, tier L). Model place: a state c(t) that begins after an advanced stage and feeds survival and treatment tolerance in layer 3. It is not a parameter of r, g or rho and the core does not model it. Acceptance for any use: predicts weight or muscle trajectories on held-out serial data, with the tumour burden covariate stated. Mediators and thresholds are not set here.

### Ageing and immune competence

Retrieved: two reviews relate immune ageing to weaker surveillance and a remodelled microenvironment (PMID:40846970, PMID:40232041, abstracts only, tier L). They support a named place, not a direction or size. In the model: age enters C2 through time only. A competence factor k(age) multiplying clearance c would let age act on g separately from time, but k and g are not separable from incidence data alone (see `HYBRID_ML.md`). The existing immune slot is tier X (documents written by a language model); this slot does not upgrade it. Interaction with the epigenetic state e(t) (immune cells carry their own epigenetic ageing) is a hypothesis, tier X.
