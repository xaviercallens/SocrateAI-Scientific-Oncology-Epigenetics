# L1 epigenetics: what is established, what is a hypothesis, what each adds to the clonal core

Drafted 2026-11-28 by a language model, not reviewed by a human. Hypothesis generation only.

## Sources and reading

| Source | Tier | Reading |
|---|---|---|
| Horvath 2013, Genome Biology, PMID:24138928, DOI:10.1186/gb-2013-14-10-r115 | L | abstract only |
| Jaiswal et al 2014, NEJM, PMID:25426837, DOI:10.1056/NEJMoa1408617 | L | abstract only |
| Coombs et al 2017, Cell Stem Cell, PMID:28803919, DOI:10.1016/j.stem.2017.07.010 | L | abstract only |
| Allegra et al 2023, Cells, PMID:37830606, DOI:10.3390/cells12192392 | L | abstract only; a review |
| Hanahan 2022, PMID:35022204, DOI:10.1158/2159-8290.CD-21-1059 | L | abstract only |
| Gadaleta et al 2022, J Pathol, PMID:35362092, DOI:10.1002/path.5902 | L | abstract only; breast |
| Willenbrink et al 2020, J Am Acad Dermatol, PMID:32387665, DOI:10.1016/j.jaad.2020.03.126 | L | abstract only; skin |
| Questa et al 2020, Genes Dev, PMID:32001513, DOI:10.1101/gad.333245.119 | L | abstract only; plant FLC locus, an analogy for read-write silencing, not a human result |
| Bonsu et al 2026 (model G2), doi 10.1016/j.bpj.2026.03.013, and Haerter et al 2014, doi 10.1093/nar/gkt1235 | X | cited as stated in `program/MODEL.md`; not retrieved in this run, recalled, unretrieved |

## Topic table

| Topic | Established (retrieved abstract) | Hypothesis | What it would add to the clonal core |
|---|---|---|---|
| Methylation maintenance and drift | abnormal methylation is a feature of cancer cells, and ageing brings comparable epigenetic changes; the idea that this explains part of age-related risk rests on that overlap (PMID:37830606, review) | association only: drift raises r or g in a tissue-specific way; maintenance noise sets a rate (no retrieved causal source) | a state e(t) with a drift rate per tissue, coupled to r or g |
| Collaborative maintenance model (G2) | not retrieved here (tier X); the mean-field reduction is our own (`program/MODEL.md`) | well-mixed reduction keeps the behaviour that matters | a small ODE for u, h, m whose output is a drift rate |
| PRC2 spreading and read-write memory | a plant locus shows H3K27me3 spreading and read-write feedback maintaining silencing, with reactivation probability tied to replication (PMID:32001513; plant, analogy only) | the same feedback gives metastable silenced states in human stem cells | bistable states per locus; clone-level switching as an extra transition |
| Epigenetic clocks | a multi-tissue clock built on 8,000 samples, near zero in embryonic and induced pluripotent stem cells, age acceleration in 20 cancer types in 6,000 cancer samples (PMID:24138928) | association only: clock acceleration in normal tissue marks higher r or g (the retrieved abstract shows acceleration in cancer samples, not a causal link to r or g) | a measurable covariate for e(t); not a cause |
| Field cancerisation | molecularly altered cells in histologically normal tissue near tumours are described in breast and skin, with p53-mutated clonal fields in sun-exposed skin (PMID:35362092, PMID:32387665) | the field is the set of initiated clones, so its size ties to r and g | observable for the clone count N(t); a link between layer 2 organ cards and the core |
| Clonal haematopoiesis (CH) | somatic mutations in blood, rare before age 40 and rising with age; mostly DNMT3A, TET2, ASXL1; associated with higher haematological cancer risk (hazard ratio 11.1, 95% CI 3.9 to 32.6) and all-cause mortality (PMID:25426837); in 8,810 patients with non-haematological cancers, CH in 25%, linked to age, prior radiotherapy, tobacco, with PPM1D and TP53 tied to prior chemotherapy (PMID:28803919) | CH gives observed growth of visible clones in blood, survivors only, with no r or rho; it is a different quantity from the fitted C2 g (E47, C-068) and not a direct readout of it | the only place where clone growth is observed directly, as growth of surviving visible clones; E22 (C-042) and E47 (C-068) show that the blood growth did not replace the fitted g for cancer deaths in C2 |

Numbers above are from retrieved abstracts, tier L, abstract only.

## What each would add, and how to test it

| Addition | Parameter it changes | Held-out target | Identifiability warning |
|---|---|---|---|
| Methylation drift state e(t) | r or g gets a factor exp(beta e(t)) | cancer incidence in a cohort with serial arrays and later cancer (slot l1_epigenetic_state next data request) | age drives both e(t) and incidence; without serial data beta is confounded with age |
| PRC2 switching | extra transition between clone types | none yet; a locus-level assay in clones | no age-incidence data separates it from g |
| Clock acceleration as covariate | multiplier on g, tested against Period shape | cohort with clock and outcome | clock is trained on age, so acceleration is partly noise around age (this sentence is the drafter's reading, tier X, not stated in a retrieved abstract) |
| Field size | N(t) to compare with r and g | pathology or sequencing of normal tissue by age | sampling bias near tumours (the abstracts describe peri-tumoral tissue) |
| CH state | tissue-specific g for blood | longitudinal deep sequencing | already measured; the rest needs solid-tissue analogues |

## Limits

No claim here is a mechanism shown in the repository. The G2 model is a mean-field reduction that is not fitted to data (`program/MODEL.md`). Nothing here concerns a person.

## Round 2 addition: ageing, germline and immune interplay

Drafted 2026-11-28 by a language model, not reviewed by a human. Hypothesis generation only.

| Link | Status | What it would add to the clonal core | Source and tier |
|---|---|---|---|
| Immune-cell epigenetic ageing reduces surveillance | hypothesis | a link from e(t) to clearance c, and so to net g | reviews on immunosenescence name epigenetic dysregulation as one hallmark (PMID:40846970, PMID:40232041, abstracts only, L); the link to clone growth is not shown |
| Germline epigenetic silencing of a repair gene (for example promoter methylation versus pathogenic variant) | recalled, unretrieved | a second route to the same r increase as a germline class | tier X |
| Clock acceleration differing by germline class | hypothesis | a test of whether e(t) differs in carriers before cancer | tier X; data request: serial methylation in carrier cohorts |

Nothing here changes the earlier statement: the retrieved clock and drift papers show associations only.

Status reading (repair round 2): the PRIOR on `l1_epigenetic_state` means the concept is named and sourced (clock, drift and clonal-haematopoiesis associations). It does not mean a modelling prior: no retrieved source links drift or acceleration to r or g.
