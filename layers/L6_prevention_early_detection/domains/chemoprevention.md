Drafted 2026-11-28 by a language model, not reviewed by a human.

# Domain: chemoprevention (slot l6_chemoprevention)
Population-level evidence only. No drug, dose or decision is given for a person. Format follows `../GRADING.md`. Reuses `docs/ASPIRINE-NON-CONCLUANT.md` and the aspirin reviews `results/aspirin_principles_review.md` and `results/aspirin_non_cancer_elderly_review.md`, which are themselves abstract-only readings by a language model, with PMIDs accepted provisionally by the owner and the human check still open (ledger `human` = none). Items below marked "this run" were re-retrieved on 2026-11-28; items marked "repository" come from those files and are [X] by this run's rule until re-retrieved.

## Evidence
| Item | Benefit as printed | Harm as printed | Design, certainty | Tier |
|---|---|---|---|---|
| Low-dose aspirin, adults 70 and over without cardiovascular disease (ASPREE), cancer outcomes | 19,114 participants, median 4.7 years: no significant difference in all incident cancers (HR 1.04, 0.95-1.14) or solid cancers (HR 1.05) | higher risk of incident cancer that had metastasised (HR 1.19, 1.00-1.43) or was stage 4 at diagnosis (HR 1.22, 1.02-1.45); higher risk of death for cancers presenting at stage 3 (HR 2.11, 1.03-4.33) or stage 4 (HR 1.31, 1.04-1.64); post hoc and secondary endpoints, the authors suggest caution in this age group | randomised, R; a secondary prespecified endpoint, the stage and death results are subgroup-like | [L] this run PMID:32778876 |
| ASPREE, people with diabetes, metformin and aspirin | metformin use associated with lower cancer incidence HR 0.68 (0.51-0.90) in 2,045 participants with diabetes | among metformin users randomised to aspirin, cancer mortality HR 2.53 (1.18-5.43) against placebo, interaction P = 0.11 (not significant) | randomised comparison for aspirin, observational for metformin, post hoc | [L] this run PMID:36857596 |
| US Preventive Services Task Force 2022, aspirin for cardiovascular prevention, colorectal secondary outcome | review also assessed colorectal incidence and mortality; abstract gives only the cardiovascular grades: small net benefit with moderate certainty at 40-59 years with 10-year cardiovascular risk of 10 percent or more (grade C, individual decision); no net benefit when starting at 60 or more (grade D) | bleeding is the principal harm and drives the grades; no figure in the abstract; populations exclude people at increased bleeding risk | guideline with systematic review and microsimulation | [L] this run PMID:35471505 |
| Aspirin and colorectal cancer, model reading | three blind randomised placebo-era trials show no fall in new cancers at the size the calibrated model needs; the late-effect and age-dependent variants are not separated from a constant effect of about 0.80 | not a harm analysis | computed in this repository, consistency reads with disclosed forking paths | [C] C-081, C-085, C-086, C-088, C-089 |
| Adenoma compartment | model fails the observed recurrence (0.37-0.45 best against 0.49-0.61); the line stops | model row: harms not assessed | computed | [C] C-087, C-090 |
| Balanced aspirin evidence outside cancer (repository) | secondary prevention in vascular disease: net benefit by the Antithrombotic Trialists; primary prevention: small vascular gain | major bleeding rises, and steeply with age in cohorts of vascular disease; modelled numbers needed for stomach protection in the repository review | repository review, abstract-only; the PMIDs there were not re-retrieved here | [X] repository, X-011 |
| Mechanism (COX-2, PGE2, 15-PGDH, PIK3CA) | biological rationale for an effect on growth of initiated clones | model row: harms not assessed | repository review, abstract-only; preclinical and observational | [X] repository |

## Certainty
For primary prevention of cancer by aspirin the randomised evidence retrieved is inconclusive in adults 70 and older and shows a signal of harm in later stages (unexpected, secondary, to be treated as a hypothesis). The repository model result is inconclusive, not refuted and not confirmed (`docs/ASPIRINE-NON-CONCLUANT.md`). The cardiovascular guideline grades show that benefit and bleeding are close in several strata, which is why this layer keeps both at equal weight.

## Harms
Bleeding (not quantified in the abstracts retrieved this run), the stage-4 and cancer-death signals in ASPREE, and the age gradient of bleeding in the repository review. Other agents (statins, metformin, tamoxifen and aromatase inhibitors in breast cancer prevention, finasteride, vitamin D) were not retrieved for this layer: harms unquantified [X].

## Populations studied
Australian and US community-dwelling adults 70 and over (ASPREE), US guideline populations aged 40 and over without cardiovascular disease, mostly White participants in the older trials (stated in the repository files for the trials, not re-checked). Extension to other ages, ancestries and to people with prior polyps is not supported by these sources.

## Time to benefit
Earlier trials suggested a delayed cancer benefit (cited inside the ASPREE abstract as background); ASPREE followed 4.7 years. The repository pipeline could not separate a late effect from a constant effect.

## Absolute change
Not computed. The Women's Health Study, ASCEND and JPPP bounds and the events needed are in the repository ledger (C-086: 192-704 control cancers per period for a 5-year effect).

## What remains unknown
1. Cancer incidence by age strata in aspirin trials (X-015: no age-defined stratum with control counts found).
2. Mendelian-randomisation reading of PTGS2 and HPGD variants, independent of published ratios.
3. Endpoint other than incidence: metastasis and cancer death (stage compartment needed).
4. Other agents (NSAIDs, sirolimus, vitamin D): screened as designs in X-012, X-013, X-014, X-016, no model run.
5. Target-trial emulation with start-of-use windows.
