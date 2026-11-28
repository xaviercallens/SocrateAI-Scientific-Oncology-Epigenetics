# L1 ontology: hallmarks and pathways mapped to model parameters

Drafted 2026-11-28 by a language model, not reviewed by a human. Hypothesis generation only.

## Sources

| Source | Tier | Reading |
|---|---|---|
| Hanahan and Weinberg 2011, Cell, PMID:21376230, DOI:10.1016/j.cell.2011.02.013 | L | abstract only; lists six capabilities, two emerging (energy metabolism, immune evasion), enabling genome instability and inflammation, tumour microenvironment |
| Hanahan 2022, Cancer Discovery, PMID:35022204, DOI:10.1158/2159-8290.CD-21-1059 | L | abstract only; proposes phenotypic plasticity, non-mutational epigenetic reprogramming, polymorphic microbiomes, senescent cells |
| Meza et al 2008, PNAS, PMID:18936480, DOI:10.1073/pnas.0801151105 | L | abstract only; two-phase age incidence from a multistage clonal model |

The hallmark list itself is a heuristic (the 2022 abstract calls it "a heuristic tool"). The mapping below is not in these papers. It is this repository's proposal. Every row carries a flag.

## Flags

- **ASSUMED**: the mapping is our reading; no retrieved source states it.
- **SUPPORTED-QUALITATIVE**: a retrieved abstract names the capability or process; the parameter mapping is still ours.
- **TESTED-C2**: a repository test acted on this site (ledger id given).

## Mapping

| Hallmark or process | Site | Direction | Flag | Note |
|---|---|---|---|---|
| Sustaining proliferative signalling | g | up | SUPPORTED-QUALITATIVE (PMID:21376230) | more divisions per loss; also raises the number of cells at risk for rho |
| Evading growth suppressors | g, rho | up | SUPPORTED-QUALITATIVE | loss of a gatekeeper is read as clone creation (r) in the Meza reading, PMID:18936480 |
| Resisting cell death | g | up | SUPPORTED-QUALITATIVE | lowers the loss term |
| Enabling replicative immortality | rho | up | ASSUMED | conversion needs unlimited division; mapping to rho not tested |
| Genome instability | r, rho | up | SUPPORTED-QUALITATIVE | mutation supply; separates from division count only with mutation data |
| Evading immune destruction | clearance (g down when intact) | up when evaded | SUPPORTED-QUALITATIVE | in C2 clearance is folded into g; not separable from growth slowing without immune data (slot l1_immune_layer) |
| Tumour-promoting inflammation | g, r | up | SUPPORTED-QUALITATIVE | inflammation is named as fostering hallmark functions |
| Inducing angiogenesis | lag, g (late) | shortens lag | ASSUMED | after conversion; C2 has no explicit stage |
| Activating invasion and metastasis | lag, stage transitions | outside C2 | ASSUMED | slot l1_metastasis_progression, EMPTY |
| Reprogramming energy metabolism | g | up | SUPPORTED-QUALITATIVE | growth support; no separate parameter |
| Phenotypic plasticity, disrupted differentiation | r, g | up | SUPPORTED-QUALITATIVE (PMID:35022204) | plasticity may add transitions between clone types; not in C2 |
| Non-mutational epigenetic reprogramming | r, g, new state e | up | SUPPORTED-QUALITATIVE (PMID:35022204) | see `EPIGENETICS.md` |
| Senescent cells in the microenvironment | g, c | either | SUPPORTED-QUALITATIVE (PMID:35022204) | direction depends on context; not fixed here |
| Polymorphic microbiomes | r, g (tissue specific) | either | SUPPORTED-QUALITATIVE (PMID:35022204) | organ-specific; belongs to layer 2 |
| Dated exposure (tobacco, UV, infection, others) | Period on r, g or rho | model input | TESTED-C2 where a ledger row exists (C-068 for the C2 core; exposure rows are in `program/CLAIMS.psv`) | which site an exposure acts on is a model reading, not shown mechanism |
| Clone growth measured in blood | g | compare | TESTED-C2 (C-042, C-068) | measured 0.069 per year did not replace the fitted g in C2 |

## Rules for extending the table

1. A row needs a site, a direction and a flag. A row with a retrieved source says which abstract.
2. A direction that depends on tissue is written "either" until a layer-2 card fixes it.
3. A row that cannot be separated from another on available data says so in the note. Identifiability is the rule, not the exception (`HYBRID_ML.md`).
4. Nothing in this table is a statement about a person.

Known silences of this ontology (normal-tissue clonal selection, the intrinsic-risk debate, mutational signatures, tumour evolution and metastatic seeding, spatial and single-cell data) are listed with their DESIGNED slots in `README.md`, section "Known silences and slot meaning". They are recalled, unretrieved, tier X, and no row above should be read as covering them.

## Round 2 rows (added; existing rows unchanged)

| Row | Site | Direction | Flag | Source and tier |
|---|---|---|---|---|
| Germline pathogenic variant in a DNA repair or tumour suppressor gene | r up, or initiated count n0 above zero, or rho up | up | assumption; site not identified by penetrance data | penetrance by gene, sex and age observed in carriers (PMID:31337882, abstract only, L); site choice is tier X |
| Measured polygenic score | r multiplier (small), possibly g | either by score | assumption | PMID:36649146, abstract only, L |
| Pharmacogene metabolizer class | none of r, g, rho, clearance, lag; a toxicity modifier read by layer 3 | not applicable | not a carcinogenesis parameter | PMID:31745289, PMID:40536615, abstract only, L |
| Cancer cachexia | none; downstream state c(t) after lag | not applicable | outside the clonal core | PMID:21296615, PMID:34445197, abstract only, L |
| Immune ageing (immunosenescence) | clearance c down with age, so net g up | up (reading only) | assumption; not separable from growth change | PMID:40846970, PMID:40232041, abstract only, L; reviews, not measurements |
| Prior cancer and its treatment | r shift for a second primary; no site for recurrence | up (hypothesis) | assumption; confounded by surveillance | PMID:36345911 (childhood cohort only), abstract only, L |

## Rows missing from the first version (added in repair round 2)
Processes that layers 2, 4 and 6 depend on (cervix, liver, nasopharynx, stomach, breast, lymphoma). All are tier X: recalled, unretrieved here, and every mapping is ASSUMED. They are data requests for retrieval, not findings.

| Process | Site | Direction | Flag | Layers that depend on it |
|---|---|---|---|---|
| Infection-driven carcinogenesis (HPV, HBV, HCV, EBV, Helicobacter pylori, KSHV): chronic infection and inflammation, viral oncoproteins | r up (chronic inflammation, cell turnover), rho up (viral oncogenes), possibly clearance down | up | ASSUMED, tier X | L2 cervix, liver, nasopharynx, stomach; L6 infection and vaccination domain |
| Hormone-driven proliferation (oestrogen, androgen exposure over the life course) | r up and g up in hormone-responsive tissue | up | ASSUMED, tier X | L2 breast, endometrium, ovary, prostate; L6 reproductive and hormonal domain |
| Chromosomal instability and aneuploidy | r, rho up; heterogeneity for resistance | up | ASSUMED, tier X | L3 resistance; L2 several |
| Telomere crisis and replicative senescence escape | rho up at the crisis checkpoint | up | ASSUMED, tier X (a more specific form of "replicative immortality" above) | L2 several |
A row type for processes that act on r through chronic inflammation does not exist in C2; the first row above is the place-holder.
