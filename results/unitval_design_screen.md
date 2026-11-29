Written 2026-11-29 by a language model; not human-checked. Design-only: no value of an observable is recorded.

# Design-only screen for units U3, U4, U5, U6, U9 (what exists, in which form, where)

Scope: `results/unitval_plan.md` and `layers/unit_validation/UNITS.json` (read, not changed). No model was run. No rule is proposed in final form here; the "proposed observable" paragraphs name what a rule could be frozen on. No clinical claim.

Sources: article identifiers, titles and abstracts are from PubMed (retrieved in this run through the PubMed connector); each PMID has its DOI link in the retrieval log at the end. NHANES facts are from the CDC documentation pages fetched in this run.

## How to read this file

- **Provenance codes.** `[V]` = seen in this run (PubMed record, PMC text searched by keyword, CDC page, or a file name on the owner's data disk). `[M]` = from the model's memory, not verified in this run; to be checked before a rule relies on it.
- **Access.** "PMC" = a PMC identifier exists and the full text was either retrieved or is retrievable. "PMC, abstract only returned" = PMC identifier exists but the connector returned only the abstract (publisher licence). "No PMC" = PubMed abstract only in this run; whether the publisher page is free to read was not checked.
- **Not blind.** The abstracts shown to the model in this run print headline values for several observables (for example PMIDs 30337457, 25999502, 31645730, 29432166, 30185910, 25127143, 29779891, 19342590, 26073943, 35649419, 6725985, 24661720, 1453878, 7534257, 30291105, 33657416, 40108450, 32350471). None is written here. As the plan already declares, these units will be consistency reads with frozen rules, not blind tests.
- **Full texts** were not read end to end: they were searched by keyword for repository accessions, data-availability statements, cohort size and age range only.
- Sample sizes and age ranges below describe the cohorts; they are not observables.

---

## U3. Positive selection of driver clones in normal epithelium by age (slot `l1_normal_tissue_clonal_selection`)

| Tissue | Citation, PMID | Observable and form | Sample, ages | Access | Downloadable data | What limits its use |
|---|---|---|---|---|---|---|
| Oral epithelium (buccal), blood | Lawson et al., Nature 2025; 41062696 | Driver mutations and selection per gene by duplex sequencing of single molecules; per-donor burden and driver counts against age (regression, figures) | 1,042 TwinsUK volunteers, 21 to 91 years, 79 % women, 332 twin pairs [V] | PMC | Supplementary tables per donor [M]; sequences under controlled access [M] | Organ not in the unit's list; twins are not independent; clones are far below the size the clone equation's detection threshold assumes, so "share of tissue" must be defined as mutant cell fraction; smoking and alcohol covariates |
| Oesophagus | Martincorena et al., Science 2018; 30337457 | Clones per area and share of cells mutant per driver gene, per donor (figures, supplementary tables [M]) | 9 deceased organ donors, 20 to 75 years [V] | PMC | Supplementary tables [M]; sequences at EGA, controlled [M] | 9 donors only: an age pattern rests on few points; values are printed in the abstract |
| Oesophagus | Yokoyama et al., Nature 2019; 30602793 | Number and size of driver-mutated clones against age, stratified by alcohol and smoking (regression, figures) | 682 micro-samples [V]; number of donors not read in this run | No PMC | Supplementary tables [M] | Many donors are oesophageal-cancer patients (non-cancerous epithelium); exposure and age are entangled; Japanese cohort |
| Skin (eyelid) | Martincorena et al., Science 2015; 25999502 | Driver density and share of cells mutant, per donor | 234 biopsies, 4 individuals [V] | PMC | Supplementary tables [M] | 4 donors of similar age: no age gradient; sun exposure dominates |
| Skin (several body sites) | Fowler et al., Cancer Discov 2021; 33087317 | Mutant clone density and selected genes by body site | Donor number and ages not read | PMC | Not checked | Body site and ultraviolet dose dominate over age |
| Skin (face, UK and Singapore) | King et al., Nat Genet 2023; 37537257 | Mutational burden and clones by country | Not read | PMC | Not checked | Contrast is between countries, not ages |
| Endometrium | Moore et al., Nature 2020; 32350471 | Driver mutations per gland regressed on age and parity; mutation burden per gland against age | Donor number and ages not read in this run | No PMC | Supplementary tables [M]; EGA controlled [M] | Parity and hormonal state are covariates; glands are clonal units (share of glands, not of cells) |
| Endometrium | Yamaguchi et al., Nat Commun 2022; 35177608 | Driver burden per gland against age and cumulative number of menstrual cycles (regression with interval; figures) | 1,311 glands, 37 women [V] | PMC | "Source data file" stated for each figure [V] | Some donors have endometriosis or other gynaecological conditions; ages of donors not read |
| Endometrium | Suda et al., Cell Rep 2018; 30110635 | Cancer-gene mutations and allele frequency in normal epithelium and single glands | 82 normal epithelium samples, 109 single glands [V] | No PMC | Not checked | No regression on age reported in the abstract; donors operated for gynaecological disease |
| Bladder | Lawson et al., Science 2020; 33004514 | Selected genes and clone sizes per donor (targeted, exome and genome) | 2,097 microbiopsies, 20 individuals [V]; 5 bladder-cancer patients also sampled (whether inside the 20 was not read) | No PMC | Supplementary tables [M] | Large heterogeneity between individuals reported; few donors per age |
| Urothelium | Li et al., Science 2020; 33004515 | Macroscopic clones in morphologically normal urothelium | Not read | No PMC | Not checked | Donors are urothelial-cancer patients with aristolochic-acid exposure: not healthy tissue |
| Liver | Brunner et al., Nature 2019; 31645727 | Driver share of clones and clone size, normal against cirrhotic | 482 microdissections, 5 normal and 9 cirrhotic livers [V] | PMC | Not checked | 5 normal livers: no age pattern possible |
| Liver | Ng et al., Nature 2021; 34646017 | Recurrent mutations in metabolism genes in chronic liver disease | 1,590 genomes, 34 livers [V] | No PMC | Not checked | Mostly diseased liver |
| Colon | Lee-Six et al., Nature 2019; 31645730 | Share of crypts with a driver; per-crypt burden | Hundreds of crypts, 42 individuals [V] | No PMC | Supplementary tables [M] | Same source family as U1 and U7 (not independent of them) |
| Bronchus | Yoshida et al., Nature 2020; 31996850 | Driver mutations per cell colony by age and smoking status | 632 colonies, 16 subjects [V] | PMC | Supplementary tables [M] | Smoking dominates the variance; few never-smokers per age |
| Stomach | Coorens et al., Nature 2025; 40108450 | Driver mutations per gland; burden per year | 238 microdissections, 30 individuals, 18 with gastric cancer [V] | PMC | Not checked | 12 donors without cancer; chronic inflammation as a covariate |
| Breast | Nishimura et al., Nature 2023; 37495687 | Clone histories in breast of cancer patients | Not read | PMC | Not checked | Not healthy breast |
| Breast | Zhu et al., Am J Hum Genet 2024; 39492056 | Variants in normal tissue adjacent to tumour | 43 patients [V] | PMC | Not checked | Adjacent-to-tumour tissue, not healthy. **No healthy-breast clone dataset by age was found by the searches of this run.** |
| Prostate | Grossmann et al., Cell Stem Cell 2021; 33657416 | Mutation accumulation per clone, spatial clone structure | 409 microdissections, 8 donors [V] | PMC | Not checked | 8 donors |
| 29 tissues (RNA) | Yizhak et al., Science 2019; 31171663 | Macroscopic clones detected in RNA sequences; burden by tissue and age | About 6,700 samples, 29 tissues [V] | PMC | Per-sample calls [M]; raw data controlled (dbGaP) [M] | Detects only large clones; expression-dependent |
| 9 organs | Li et al., Nature 2021; 34433965 | Clonal expansions across organs in the same donors | 1,737 biopsies, 5 donors [V] | No PMC | Not checked | 5 donors |
| 29 cell types | Moore et al., Nature 2021; 34433962 | Mutation burden and signatures per cell type, same individuals | Not read | No PMC | Not checked | Few individuals; on mutation rather than selection |
| Several | Abascal et al., Nature 2021; 33911282 | Single-molecule mutation burden in non-dividing and dividing cells | Not read | No PMC | Not checked | On mutation rate (U1), not selection |
| Review | Kakiuchi and Ogawa, Nat Rev Cancer 2021; 33627798 | Index of tissues and driver genes | — | No PMC | — | Secondary source; use only to find primaries |

**Proposed observable (to be frozen later).** Share of sampled epithelium (cells, or glands for glandular tissue) carrying a mutation in a positively selected gene, per donor, against donor age; the form test is whether the birth-death clone equation with one selection class reproduces the age pattern, tissue by tissue, with detection defined by the source's own threshold.

**Sources ranked by usability.**
1. Lawson 2025 (41062696): only cohort with enough donors across the adult age range to give at least four age bands; public full text. Needs a decision on whether oral epithelium may stand in the unit (the registry lists oesophagus, skin, endometrium, bladder, liver).
2. Endometrium: Yamaguchi 2022 (35177608, source data file stated) with Moore 2020 (32350471) as the second cohort.
3. Oesophagus: Martincorena 2018 (30337457) with Yokoyama 2019 (30602793); few healthy donors, exposure entangled with age.
4. Colon: Lee-Six 2019 (31645730), as a sensitivity only (shared with U1 and U7).
5. Bladder, liver, stomach, bronchus, skin, breast: too few healthy donors per age, or dominated by an exposure; expected outcome NOT ASSESSABLE by age for these tissues.

---

## U4. Epigenetic drift and clocks in healthy tissue (slot `l1_epigenetic_state`)

| Topic | Citation, PMID | Observable and form | Sample, ages | Access | Downloadable data | What limits its use |
|---|---|---|---|---|---|---|
| Multi-tissue clock | Horvath, Genome Biol 2013; 24138928 | Methylation age against age per tissue; coefficients of the predictor | About 8,000 samples, 82 datasets, 51 healthy tissues and cell types [V] | PMC | Predictor "freely available" [V]; underlying public array datasets [M] | A clock trained on age tracks age by construction: its rate per year is not an independent observable. The informative parts are the functional form in childhood and tissue deviations |
| Blood clock, entropy | Hannum et al., Mol Cell 2013; 23177740 | Per-donor methylation at about 450,000 sites with age; ageing-rate model; methylome entropy against age | 656 people, 19 to 101 years, whole blood [V] | PMC | GEO GSE40279, complete profiles [V] | Whole blood: cell-composition shifts with age mimic drift; one array platform |
| Drift in crypts | Gabbutt et al., Nat Biotechnol 2022; 34980912 | Fluctuating sites in single crypts and glands; inferred stem-cell number and replacement rate (model-based) | Not read | PMC | Uses GSE40279 for blood [V]; own crypt data location not read | Inference through the authors' model; belongs as much to U6 |
| PRC2 targets | Teschendorff et al., Genome Res 2010; 20219944 | Share of Polycomb-target sites gaining methylation with age (odds ratio; list of sites) | 261 postmenopausal women (blood) and 7 further datasets, over 900 samples [V] | PMC | GEO [M] | 27k array; women only in the discovery set; value printed in the abstract |
| Bivalent domains | Rakyan et al., Genome Res 2010; 20219945 | Age-associated regions in blood, replicated in sorted CD4 and CD14 cells and buccal cells | Not read in this run | PMC | Not checked | Small discovery cohort [M] |
| Mitotic clock | Yang et al., Genome Biol 2016; 27716309 | Mean methylation at Polycomb-target promoters unmethylated in fetal tissue, against age (tick rate) | Public datasets, several normal tissues | PMC | Site list and code [M] | Built on age-correlated sites: partly circular for an age test |
| Mitotic clocks compared | Teschendorff, Genome Med 2020; 32580750 | Estimated stem-cell divisions per year per tissue from methylation; comparison of clocks | Hannum blood 656; MESA sorted cells 214 and 1,202; others listed [V] | PMC | Datasets and accessions listed (GSE40279, GSE56046, GSE56581, GSE59065, GSE42861, GSE103186, GSE69914, E-MTAB-6450) [V]; code at Zenodo 10.5281/zenodo.2632938 [V] | Calibrated with assumed parameters; cross-check for U6 rather than a measurement |
| Late-replicating loss | Zhou et al., Nat Genet 2018; 29610480 | Methylation loss at a defined sequence context in late-replicating domains, with age and cell division | 39 tumours, 8 adjacent tissues, 343 further human genomes [V] | PMC | Public bisulfite genomes [M] | Mixed normal and tumour; whole-genome data are heavy |
| Variability with age | Slieker et al., Genome Biol 2016; 27654999 | Sites whose variance rises with age; Shannon entropy per individual against age | Large blood cohort (size not read) | PMC | Controlled access [M] | Controlled data; blood |
| Lifespan methylome | Johansson et al., PLoS One 2013; 23826282 | Share of sites changing with age, direction | 421 people, 14 to 94 years, white blood cells [V] | PMC | GEO [M] | Blood |
| Colon drift | Luebeck et al., Cancer Res 2019; 30291105 | Drift of CpG islands in normal colon against age (rate), then in neoplasia | 232 normal colorectal tissues [V] | PMC | GEO GSE113904 [V] | Some normal samples come from patients with neoplasia elsewhere in the colon [M]; biopsies mix crypts |
| Crypt methylation tags | Yatabe et al., PNAS 2001; 11517339 | Diversity of methylation patterns within single crypts against age | Not read | PMC | In the article only | Few loci, old method |
| Drift across species | Maegawa et al., Nat Commun 2017; 28912502 | Drift rate in blood by species, with age | Not read | PMC | Not checked | Human part is one of three species |
| Methylation entropy | Wang et al., Aging Cell 2024; 38566438; Chan et al., Aging 2025; 40096548 | Entropy per region or site against age | Not read | PMC | Not checked | Found by search; cohorts not examined |
| Other clocks | Levine 2018; 29676998; Horvath 2018; 30048243 | Phenotypic-age and skin-and-blood clocks | — | PMC | Coefficients public [M] | Same circularity as any clock |
| Large array set | Lehne et al., Genome Biol 2015; 25853392 | Per-donor 450k profiles | 2,687 individuals [V] | PMC | GEO [M] | Methods paper; ages not read |
| NHANES 1999-2002 | CDC DNAm page (fetched); users: 41445615, 41424138 | Twelve or more clock values per person, including a mitotic turnover measure, with age | Adults aged 50 and over; 2,320 analysed in 41445615 [V] | Public | `dnmepi.sas7bdat` public [V]; CpG-level file restricted [V]. Already on the owner's disk (`nhanes/dnam/`) [V] | Clock values only, not sites; ages 50+ and top-coded; **already read in earlier tests of this repository** (`sim/clock_vs_blood.py`, `sim/grimage_components.py`), so not an unread dataset |
| Review | Issa, J Clin Invest 2014; 24382386 | Concept of drift | — | PMC | — | Secondary |

**Proposed observable.** Not the rate of a clock (circular), but one of: (a) change per year of mean methylation at Polycomb-target promoter sites that are unmethylated in fetal tissue; (b) change per year of between-person variance or per-person entropy; both computed on per-donor public data with age, against what the layer's drift equation predicts (sign, monotonicity, and whether the rise is linear or saturating).

**Sources ranked by usability.**
1. Hannum GSE40279 (23177740): per-donor, 19 to 101 years, public, verified accession. Blood, so a cell-composition adjustment has to be part of the frozen rule.
2. Luebeck GSE113904 (30291105): normal colon, the organ of U7; verified accession.
3. Teschendorff 2020 dataset list (32580750) for replication in sorted cells and solid tissues.
4. NHANES clock file: public and on disk, but already read here and limited to ages 50+; sensitivity only.
5. Horvath 2013, PhenoAge and other clocks: not usable as a rate test.

---

## U5. Immune ageing (slot `l1_ageing_immune_competence`)

| Topic | Citation, PMID | Observable and form | Sample, ages | Access | Downloadable data | What limits its use |
|---|---|---|---|---|---|---|
| Thymic output | Douek et al., Nature 1998; 9872319 | Excision-circle content of T cells against age in healthy people (figure) | Not read | No PMC | Figure only [M] | Excision circles are diluted by peripheral division: not a direct output measure; would need digitising |
| Thymic involution model | Palmer et al., PNAS 2018; 29432166 | Exponential decline of T-cell production with age (model; the half-life is in the abstract and is not recorded here) | Model on published data | PMC | — | Secondary: it is a model of the same kind as the slot, not a measurement. Its primary sources are the ones to use |
| Thymus morphometry | Steinmann et al., Scand J Immunol 1985; 4081647 | Volume shares of thymic epithelium against age (figures or tables by age) | 204 persons, 1 month to 107 years; 136 whole thymuses at autopsy [V] | No PMC | In the article only | 1985 article, abstract only in this run; volumes, not output |
| Output and diversity | Naylor et al., J Immunol 2005; 15905594 | Excision circles, proliferation and receptor diversity by age group | Not read | No PMC | Not checked | Age groups, not a continuous series |
| Output estimate | Bains et al., J Immunol 2009; 19734223 | Thymic export per day by age from excision circles and proliferation (model-based) | Children to young adults [M] | No PMC | Not checked | Mostly childhood; model-based |
| Naive T maintenance | den Braber et al., Immunity 2012; 22365666 | Share of naive T cells made by thymus against peripheral division (labelling) | Few adults [M] | No PMC | Not checked | Small; adults only |
| Tissues by age | Thome et al., Sci Immunol 2016; 28361127 | Thymocyte share, recent emigrants and excision circles in lymphoid tissues by donor age | Organ donors, 3 months to 73 years [V] | PMC | Not checked | Number of donors not read |
| Excision-circle reference | Kwok et al., Front Immunol 2020; 32765500 | Reference intervals by age group in healthy people | Healthy individuals of several age groups (size not read) | PMC | Tables in the article | One laboratory; assay-specific units |
| Excision-circle reference | Shakerian et al. 2019; 31066250; Zhao et al. 2022; 34405301 | Reference values by age group | 521 children 0 to 18 years in 34405301 [V] | No PMC | In the articles | Children (34405301); abstract only |
| T-cell subsets, meta-analysis | Kulesh et al., Front Immunol 2025; 39931065 | Counts of 20 T-cell subpopulations against age, digitised from the literature into one database (individual and grouped data) | Systematic review; database updated July 2024 [V] | PMC | Database described as an Excel file; whether it is in the supplement was not checked | Heterogeneous gating across studies; the authors' fitted curves are a model |
| T and NK subsets | Jia et al., Phenomics 2023; 37589027 | T and NK subsets and differentiation states by age | 43,096 healthy individuals, 20 to 88 years [V] | PMC | Tables by age band expected; not checked | Health-check population in China; single centre network |
| Naive and memory reference | Xia et al., Clin Exp Immunol 2022; 35020890 | Reference ranges of naive and memory subsets by age | 309 healthy adults [V] | PMC, abstract only returned | In the article | One city |
| Age against cytomegalovirus | Wertheimer et al., J Immunol 2014; 24501199 | Absolute counts of naive and memory subsets regressed on age, by virus status | 152 virus-negative individuals, 21 to 101 years, plus virus-positive [V] | PMC | In the article | Shows that virus status must be a covariate |
| Lymphocyte reference | Bisset et al. 2004; 14962239; Valiathan et al. 2014; 24661720; Valiathan et al. 2016; 26808160; Roszczyk et al. 2024; 38812608; Sahmoudi et al. 2020; 32065027 | Reference ranges of T, B and NK counts by age group and sex | 100 adults and 50 adolescents (24661720); infants to 92 years in five groups (26808160); 145 adults (32065027) [V] | Mixed | In the articles | Small samples per band; values of 24661720 are in its abstract |
| Longitudinal | Lin et al., Immun Ageing 2016; 27547234 | Rates of change of lymphocyte subsets within persons | Not read | PMC | Not checked | Cohort size not read |
| Population immune profiles | Carr et al. 2016; 26878114 (670 healthy); Patin et al. 2018; 29476184 (1,000 healthy); Alpert et al. 2019; 30842675 (135, nine years) | Cell-subset composition with age as a covariate | As stated [V] | PMC for two; 29476184 no PMC | Per-donor data partly public [M] | Age range limited in 29476184 [M] |
| Repertoire | Qi et al. 2014; 25157137; Britanova et al. 2014; 24510963 | Receptor diversity against age | 39 donors, 6 to 90 years (24510963) [V] | 25157137 PMC | Sequences public [M] | Diversity, a different quantity from counts |
| NK function | Le Garff-Tavernier et al. 2010; 20477761; Phan et al. 2017; 27884732; Solana and Mariani 1999; 10433398; reviews 23660515, 35326467 | NK number, receptor expression and cytotoxicity by age group | 122 healthy donors in 27884732 [V] | Reviews in PMC; primaries no PMC | In the articles | Per-cell cytotoxicity assays differ between laboratories; no pooled table by age was found |
| NHANES blood counts | CDC `CBC` documentation (fetched); Hollowell et al. 2005; 15782774; Cheng et al. 2004; 15070217 | Lymphocyte percent (`LBXLYPCT`) and number (`LBDLYMNO`) per person with age; reference tables by age, sex and race for 1988-94 | Ages 1 year and over, every cycle [V] | Public | Per-person files public [V]; 1999-2002 blood-count files appear to be on disk (`LAB25`, `L25_B`: file names seen [V], content as blood counts [M]); `LBDLYMNO` is read by several `sim/` scripts [V] | **Answer to the question asked: yes, NHANES holds total lymphocyte counts by age, publicly.** It holds no naive T-cell count and no excision circles [M]. Total lymphocytes are a weak proxy for clearance; these files were already read in E42, E43 and E45 |

**Proposed observable.** The age pattern of the naive T-cell pool (absolute naive CD8 and CD4 counts by age band in healthy adults) and of thymic output markers, against the shape of the slot's multiplier k(age) (monotone decline; exponential against linear), with virus status and sex as declared covariates.

**Sources ranked by usability.**
1. Jia 2023 (37589027): largest healthy cohort with subsets across adult age; full text in PMC.
2. Kulesh 2025 (39931065): pooled digitised database across studies, as replication and for childhood.
3. Wertheimer 2014 (24501199): regression on age with the virus covariate separated.
4. Excision circles by age group (Kwok 2020, 32765500; Douek 1998 figure): thymic output proper, smaller and assay-bound.
5. NHANES total lymphocytes: public and large but a weak proxy and already read; sensitivity only.
6. Steinmann 1985 morphometry: usable only if the article's table can be obtained.

---

## U6. Stem-cell numbers and division rates by organ (slot `l1_intrinsic_risk_debate`)

| Organ | Citation, PMID | Observable and form | Sample | Access | Downloadable data | What limits its use |
|---|---|---|---|---|---|---|
| 31 tissues | Tomasetti and Vogelstein, Science 2015; 25554788 | Supplementary table: total cells, stem cells, divisions per stem cell per year and per lifetime, by tissue | 31 rows | PMC | Table already on the owner's disk as `tomasetti/tomasetti-vogelstein-table-s1.tsv` (header read only) [V] | Entries are literature estimates, several extrapolated from mouse [M]; the primary reference behind each entry is in the supplement and was not re-read; the table has already been used in this repository |
| 17 cancers, 69 countries | Tomasetti et al., Science 2017; 28336671 | Same stem-cell divisions, wider incidence data | — | PMC | Supplement [M] | Same estimates as above |
| Critique | Wu et al., Nature 2016; 26675728 | Argument on the extrinsic share | — | PMC | — | A critique of the inference, not a measurement |
| Blood | Lee-Six et al., Nature 2018; 30185910 | Number of active stem cells inferred from mutation phylogeny | One man aged 59, 140 colonies [V] | PMC | Not checked | One donor; model-based; range printed in the abstract |
| Blood | Mitchell et al., Nature 2022; 35650442 | Stem-cell population size and clonal structure across life | 3,579 genomes, 10 subjects, 0 to 81 years [V] | PMC | Not checked | Model-based |
| Blood | Catlin et al., Blood 2011; 21343613 | Replication rate of stem cells in vivo (model on marker data) | Not read | PMC | In the article | Indirect |
| Intestine (mouse) | Lopez-Garcia et al., Science 2010; 20929733 | Neutral drift of stem cells, replacement rate | Mouse | No PMC | — | Not human: cannot serve a human unit except as the origin of the method |
| Colon | Baker et al., Cell Rep 2014; 25127143 | Functional stem cells per crypt, replacement rate, crypt division rate, normal and polyposis | Not read | PMC | In the article | Values in the abstract; overlaps the U7 sources |
| Colon | Nicholson et al., Cell Stem Cell 2018; 29779891 | Stem cells per crypt, time to fixation, crypt fission | Not read | PMC | In the article | Already an input of U7 |
| Colon | Stamp et al., EBioMedicine 2018; 29748033 | Niche succession rate from mitochondrial clones across adult life | Not read | PMC | In the article | Model-based |
| Colon, small intestine | Gabbutt et al. 2022; 34980912; Yatabe et al. 2001; 11517339 | Stem-cell number and replacement from methylation | Not read | PMC | See U4 | Model-based |
| Colon, small intestine, liver | Blokzijl et al., Nature 2016; 27698416 | Mutations per stem cell per year by organ | Not read | PMC | Not checked | On mutation rate (U1); gives no division rate by itself |
| Airway | Teixeira et al., eLife 2013; 24151545 | Clone sizes of basal cells from mitochondrial mutations; neutral competition | Not read | PMC | In the article | Rate inferred through a model; smokers and non-smokers |
| Epidermis | Weinstein et al., J Invest Dermatol 1984; 6725985 | Cell-cycle duration and turnover of the proliferative compartment (labelling) | Volunteers, number not read | No PMC | In the article | Old kinetic method; the value is in the abstract; proliferative cells are not the same as stem cells |
| Epidermis (mouse) | Clayton et al., Nature 2007; 17330052 | Single progenitor model | Mouse | No PMC | — | Not human. **No direct human measurement of epidermal stem-cell number was found in this run** |
| Liver | Heinke et al., Cell Syst 2022; 35649419 | Hepatocyte birth rate by ploidy from carbon-14 dating | Not read | No PMC | Not checked | Hepatocyte renewal, not a stem-cell division rate |
| Method | Spalding et al., Cell 2005; 16009139 | Carbon-14 birth dating | — | No PMC | — | Method paper |
| Heart | Bergmann et al., Science 2009; 19342590; Cell 2015; 26073943 | Cardiomyocyte renewal per year by age | Not read | 19342590 PMC | In the articles | Not an epithelium; useful only as a low-turnover control |
| Fat, brain | Spalding et al. 2008; 18454136; 2013; 23746839; Bhardwaj et al. 2006; 16901981 | Turnover of fat cells and neurons | Not read | Two in PMC | In the articles | Low-turnover controls only |
| Whole body | Sender and Milo, Nat Med 2021; 33432173; Sender et al., PLoS Biol 2016; 27541692 | Cell number, mass and lifespan by cell type (tables) | Compilation | 27541692 PMC | Supplementary spreadsheets [M] | Turnover of differentiated cells, not stem-cell divisions; a compilation |
| Methylation-based | Teschendorff 2020; 32580750 | Estimated divisions per stem cell per year by tissue | See U4 | PMC | Zenodo [V] | An estimate, not a measurement |

**Proposed observable.** For each organ where a human measurement exists independently of the Tomasetti table, the pair (stem cells per unit, divisions or replacements per stem cell per year), compared with the table entry used behind r; the rule would be a tolerance factor per organ written before the measured values are read.

**Sources ranked by usability.**
1. Colon: Nicholson 2018, Baker 2014, Stamp 2018 (three human sources, full text in PMC). Not independent of U7.
2. Blood: Lee-Six 2018, Mitchell 2022, Catlin 2011.
3. Liver: Heinke 2022 (renewal, with the caveat on what divides).
4. Airway: Teixeira 2013.
5. Epidermis: Weinstein 1984 only; weak.
6. Heart, fat, brain: carbon-14 controls for the low end.
Before a rule is frozen: list, from the supplement of 25554788, the primary reference behind each of the table entries to be tested, to make sure the "independent" measurement is not the same article.

---

## U9. Inflammation markers by age in healthy people (slot `l1_microenvironment_ageing`)

| Marker | Citation or source, PMID | Observable and form | Sample, ages | Access | Downloadable data | What limits its use |
|---|---|---|---|---|---|---|
| CRP, NHANES 2015-2020 | CDC `HSCRP` documentation (fetched) | High-sensitivity CRP `LBXHSCRP` per person, with age and health questionnaires | Ages 1 year and over [V] | Public | Per-person files public [V]; these cycles are not among the files seen on the owner's disk [V] | Values below the detection limit are imputed (flag `LBDHRPLC`) [V]; age top-coded; "healthy" must be defined from questionnaires before reading |
| CRP, NHANES 1999-2010 | Files `LAB11`, `L11_B` on disk (names seen [V]; that they hold CRP is [M]); later cycles [M] | CRP `LBXCRP` per person | Public | Public | On disk for 1999-2002 at least [V] | Older, less sensitive assay [M]; **`LBXCRP` is already read by several `sim/` scripts**; not measured in 2011-2014 [M] |
| CRP distribution | Woloshin and Schwartz, N Engl J Med 2005; 15829550 | Distribution of CRP by age and sex in NHANES (table in a letter) | NHANES | No PMC; no abstract | In the letter | Letter; content not read |
| CRP distribution | Rifai and Ridker, Clin Chem 2003; 12651826 | Population distribution in apparently healthy men and women | Not read; no abstract | No PMC | In the article | Trial-screening cohorts [M] |
| CRP upper limit | Wener et al., J Rheumatol 2000; 11036829 | Upper reference limit by age, sex and race | More than 22,000 people aged 4 and over, NHANES III [V] | No PMC | In the article | Older assay; whole population rather than healthy |
| CRP and risk | Wong et al., Prev Cardiol 2001; 11828186 | Distribution by age in adults without coronary disease | 4,472 men, 5,212 women, 30 to 74 years [V] | No PMC | In the article | Ages 30 to 74 only |
| CRP by age | Hutchinson et al., Clin Chem 2000; 10894836 | Age-related values in the adult general population | Not read | No PMC | In the article | Abstract only |
| IL-6, CRP and others | Ferrucci et al., Blood 2005; 15572589 | IL-6, soluble receptor, IL-1ra, IL-18, CRP, fibrinogen by age group, before and after adjusting for cardiovascular risk and disease | 595 men, 748 women, 20 to 102 years, general population [V] | PMC, abstract only returned | Cohort data on application [M] | General population: the "healthy" reading is the adjusted model |
| IL-6, CRP | Puzianowska-Kuznicka et al., Immun Ageing 2016; 27274758 | IL-6 and CRP by age band, including a subgroup ageing without disease | Several thousand, 65 years and over [V] | PMC | Tables in the article | No one under 65 |
| Cytokines | Stowe et al., J Gerontol A 2010; 20018825 | Plasma cytokines against age and ethnicity | 1,411 people, 25 to 91 years [V] | PMC, abstract only returned | In the article | One community |
| Several markers | Morrisette-Thomas et al., Mech Ageing Dev 2014; 25011077 | Joint structure of inflammatory markers with age | Not read | PMC | Not checked | Same cohort as 15572589 [M] |
| IL-6, small series | Wei et al. 1992; 1453878 (55); Hager et al. 1995; 7534257 (59); Ershler et al. 1993; 8218595; Young et al. 1999; 10469050; Kim et al. 2012; 21487705 (208 women, 22 to 63) | IL-6 against age in healthy subjects (correlation or age groups) | As stated [V] | Two in PMC | In the articles | Small; old assays with many values below detection |
| Cytokines, elderly against adults | Valiathan et al. 2016; 26808160 | IL-6, TNF and others in two age groups | Not read | No PMC | In the article | Two groups only |
| Plasma proteome | Tanaka et al., Aging Cell 2018; 29992704 | 1,301 proteins against age in screened healthy people | 240 people, 22 to 93 years [V] | PMC | Supplementary tables [M] | Relative units; multiplicity |
| Plasma proteome | Lehallier et al., Nat Med 2019; 31806903 | 2,925 proteins across life, non-linear | Not read | PMC | Supplementary tables [M] | Not selected for health |
| Inflammatory clock | Sayed et al., Nat Aging 2021; 34888528 | Composite of circulating immune proteins against age | 1,001 people, 8 to 96 years [V] | PMC | Not checked | A clock: circular for an age test |
| Concept | Franceschi et al. 2000; 10911963 | "Inflamm-aging" | — | No PMC | — | Concept paper |

**Proposed observable.** Median and an upper percentile of high-sensitivity CRP by age band in adults who report no chronic disease, no current infection and no anti-inflammatory or hormone treatment, against the shape assumed for the slot's inflammation term (monotone rise with age; size of the rise relative to the between-person spread). IL-6 by age as a second marker.

**Sources ranked by usability.**
1. NHANES 2015-2020 high-sensitivity CRP: public, per person, large, and apparently not yet read in this repository; body-mass index and sex must be declared covariates in the rule.
2. Ferrucci 2005 (15572589) for IL-6 by age group with and without adjustment.
3. Wener 2000 and Woloshin 2005 tables as replication on older NHANES rounds.
4. Stowe 2010 and Puzianowska-Kuznicka 2016 as sensitivity.
5. Proteome studies and composite clocks: not suited to a simple frozen rule.

---

## Layer-1 slots with no unit yet: does a healthy-tissue observable exist?

Slots that already have a unit: `l1_clonal_core` (U0, U2, U7), `l1_mutational_signatures` (U1), `l1_normal_tissue_clonal_selection` (U3), `l1_epigenetic_state` (U4), `l1_ageing_immune_competence` (U5), `l1_intrinsic_risk_debate` (U6), `l1_microenvironment_ageing` (U9). The others:

- `l1_immune_layer`: partly. Clearance of initiated clones is not observed in healthy people; indirect observables exist (regression of benign clonal lesions such as naevi or cervical low-grade lesions; cancer rates under immunosuppression, which is cancer data).
- `l1_hallmarks_ontology`: no. It is a mapping, not a mechanism with an observable; only an internal consistency check applies.
- `l1_metastasis_progression`: no, by definition outside healthy tissue.
- `l1_ml_hybrid_scaffold`: no. A method; testable on synthetic data only.
- `l1_tumour_evolution_models`: no for tumours; the neutral-drift and phylogeny methods can be exercised on normal blood and crypts (already covered by U2, U6, U7).
- `l1_spatial_single_cell`: yes. Clone geometry in normal epithelium (spatial maps in 30337457, 33087317, 33657416, 35177608) gives clone-size and neighbour statistics.
- `l1_germline_susceptibility`: yes, partly. Normal tissue of carriers: crypt dynamics in polyposis carriers (25127143, 34980912 mention them); mutation burden in normal tissue of repair-deficient carriers [M].
- `l1_polygenic_score_input`: weak. In healthy people a score can only be tested against intermediate traits (blood counts, clonal haematopoiesis), not against the model's use of it.
- `l1_pharmacogenomic_modifiers`: yes. Enzyme activity by genotype in healthy volunteers is measurable (phenotyping studies) [M]; not screened here.
- `l1_survivorship_recurrence_second_primary`: no, by definition.
- `l1_cachexia`: weak. Muscle loss with age in healthy people exists as an observable, but it is not the mechanism of the slot.
- `l1_param_contract`: no. A contract of names and ranges; a schema check, not a biological test.

---

## Retrieval log (pmid | what was read)

"Abstract" means the PubMed record (title, journal, identifiers and the abstract, in most cases its first 400 to 1,100 characters as printed to the model). "PMC text, keyword search" means the PMC full text was retrieved and searched for accessions, data-availability wording, cohort size and age range; it was not read through.

| PMID | First author, year, journal | DOI | Unit | What was read |
|---|---|---|---|---|
| 25999502 | Martincorena 2015, Science | [10.1126/science.aaa6806](https://doi.org/10.1126/science.aaa6806) | U3 | abstract |
| 30110635 | Suda 2018, Cell Rep | [10.1016/j.celrep.2018.07.037](https://doi.org/10.1016/j.celrep.2018.07.037) | U3 | abstract |
| 30337457 | Martincorena 2018, Science | [10.1126/science.aau3879](https://doi.org/10.1126/science.aau3879) | U3 | abstract; PMC text (PMC6298579), keyword search |
| 30602793 | Yokoyama 2019, Nature | [10.1038/s41586-018-0811-x](https://doi.org/10.1038/s41586-018-0811-x) | U3 | abstract |
| 31171663 | Yizhak 2019, Science | [10.1126/science.aaw0726](https://doi.org/10.1126/science.aaw0726) | U3 | abstract |
| 31645727 | Brunner 2019, Nature | [10.1038/s41586-019-1670-9](https://doi.org/10.1038/s41586-019-1670-9) | U3 | abstract; PMC text (PMC6837891), keyword search |
| 31645730 | Lee-Six 2019, Nature | [10.1038/s41586-019-1672-7](https://doi.org/10.1038/s41586-019-1672-7) | U3 | abstract |
| 31996850 | Yoshida 2020, Nature | [10.1038/s41586-020-1961-1](https://doi.org/10.1038/s41586-020-1961-1) | U3 | abstract |
| 32350471 | Moore 2020, Nature | [10.1038/s41586-020-2214-z](https://doi.org/10.1038/s41586-020-2214-z) | U3 | abstract |
| 33004514 | Lawson 2020, Science | [10.1126/science.aba8347](https://doi.org/10.1126/science.aba8347) | U3 | abstract |
| 33004515 | Li 2020, Science | [10.1126/science.aba7300](https://doi.org/10.1126/science.aba7300) | U3 | abstract |
| 33087317 | Fowler 2021, Cancer Discov | [10.1158/2159-8290.CD-20-1092](https://doi.org/10.1158/2159-8290.CD-20-1092) | U3 | abstract |
| 33627798 | Kakiuchi 2021, Nat Rev Cancer | [10.1038/s41568-021-00335-3](https://doi.org/10.1038/s41568-021-00335-3) | U3 | abstract |
| 33657416 | Grossmann 2021, Cell Stem Cell | [10.1016/j.stem.2021.02.005](https://doi.org/10.1016/j.stem.2021.02.005) | U3 | abstract |
| 33911282 | Abascal 2021, Nature | [10.1038/s41586-021-03477-4](https://doi.org/10.1038/s41586-021-03477-4) | U3 | abstract |
| 34433962 | Moore 2021, Nature | [10.1038/s41586-021-03822-7](https://doi.org/10.1038/s41586-021-03822-7) | U3 | abstract |
| 34433965 | Li 2021, Nature | [10.1038/s41586-021-03836-1](https://doi.org/10.1038/s41586-021-03836-1) | U3 | abstract |
| 34646017 | Ng 2021, Nature | [10.1038/s41586-021-03974-6](https://doi.org/10.1038/s41586-021-03974-6) | U3 | abstract |
| 35177608 | Yamaguchi 2022, Nat Commun | [10.1038/s41467-022-28568-2](https://doi.org/10.1038/s41467-022-28568-2) | U3 | abstract; PMC text (PMC8854701), keyword search |
| 37495687 | Nishimura 2023, Nature | [10.1038/s41586-023-06333-9](https://doi.org/10.1038/s41586-023-06333-9) | U3 | abstract |
| 37537257 | King 2023, Nat Genet | [10.1038/s41588-023-01468-x](https://doi.org/10.1038/s41588-023-01468-x) | U3 | abstract; PMC text (PMC10484783), keyword search |
| 39492056 | Zhu 2024, Am J Hum Genet | [10.1016/j.ajhg.2024.10.005](https://doi.org/10.1016/j.ajhg.2024.10.005) | U3 | abstract |
| 40108450 | Coorens 2025, Nature | [10.1038/s41586-025-08708-6](https://doi.org/10.1038/s41586-025-08708-6) | U3 | abstract; PMC text (PMC11981919), keyword search |
| 41062696 | Lawson 2025, Nature | [10.1038/s41586-025-09584-w](https://doi.org/10.1038/s41586-025-09584-w) | U3 | abstract; PMC text (PMC12611758), keyword search |
| 11517339 | Yatabe 2001, Proc Natl Acad Sci U S A | [10.1073/pnas.191225998](https://doi.org/10.1073/pnas.191225998) | U4 | abstract |
| 20219944 | Teschendorff 2010, Genome Res | [10.1101/gr.103606.109](https://doi.org/10.1101/gr.103606.109) | U4 | abstract |
| 20219945 | Rakyan 2010, Genome Res | [10.1101/gr.103101.109](https://doi.org/10.1101/gr.103101.109) | U4 | abstract |
| 23177740 | Hannum 2013, Mol Cell | [10.1016/j.molcel.2012.10.016](https://doi.org/10.1016/j.molcel.2012.10.016) | U4 | abstract; PMC text (PMC3780611), keyword search |
| 23826282 | Johansson 2013, PLoS One | [10.1371/journal.pone.0067378](https://doi.org/10.1371/journal.pone.0067378) | U4 | abstract |
| 24138928 | Horvath 2013, Genome Biol | [10.1186/gb-2013-14-10-r115](https://doi.org/10.1186/gb-2013-14-10-r115) | U4 | abstract; PMC text (PMC4015143), keyword search |
| 24382386 | Issa 2014, J Clin Invest | [10.1172/JCI69735](https://doi.org/10.1172/JCI69735) | U4 | abstract |
| 25853392 | Lehne 2015, Genome Biol | [10.1186/s13059-015-0600-x](https://doi.org/10.1186/s13059-015-0600-x) | U4 | abstract |
| 27654999 | Slieker 2016, Genome Biol | [10.1186/s13059-016-1053-6](https://doi.org/10.1186/s13059-016-1053-6) | U4 | abstract; PMC text (PMC5032245), keyword search |
| 27716309 | Yang 2016, Genome Biol | [10.1186/s13059-016-1064-3](https://doi.org/10.1186/s13059-016-1064-3) | U4 | abstract |
| 28912502 | Maegawa 2017, Nat Commun | [10.1038/s41467-017-00607-3](https://doi.org/10.1038/s41467-017-00607-3) | U4 | abstract |
| 29610480 | Zhou 2018, Nat Genet | [10.1038/s41588-018-0073-4](https://doi.org/10.1038/s41588-018-0073-4) | U4 | abstract |
| 29676998 | Levine 2018, Aging (Albany NY) | [10.18632/aging.101414](https://doi.org/10.18632/aging.101414) | U4 | abstract |
| 30048243 | Horvath 2018, Aging (Albany NY) | [10.18632/aging.101508](https://doi.org/10.18632/aging.101508) | U4 | abstract |
| 30291105 | Luebeck 2019, Cancer Res | [10.1158/0008-5472.CAN-18-1682](https://doi.org/10.1158/0008-5472.CAN-18-1682) | U4 | abstract; PMC text (PMC6359943), keyword search |
| 32580750 | Teschendorff 2020, Genome Med | [10.1186/s13073-020-00752-3](https://doi.org/10.1186/s13073-020-00752-3) | U4 | abstract; PMC text (PMC7315560), keyword search |
| 34980912 | Gabbutt 2022, Nat Biotechnol | [10.1038/s41587-021-01109-w](https://doi.org/10.1038/s41587-021-01109-w) | U4 | abstract; PMC text (PMC9110299), keyword search |
| 38566438 | Wang 2024, Aging Cell | [10.1111/acel.14163](https://doi.org/10.1111/acel.14163) | U4 | abstract |
| 40096548 | Chan 2025, Aging (Albany NY) | [10.18632/aging.206220](https://doi.org/10.18632/aging.206220) | U4 | abstract |
| 41424138 | Xu 2026, Int J Environ Health Res | [10.1080/09603123.2025.2604163](https://doi.org/10.1080/09603123.2025.2604163) | U4 | abstract |
| 41445615 | Perez-Garcia 2025, medRxiv | [10.64898/2025.12.18.25342556](https://doi.org/10.64898/2025.12.18.25342556) | U4 | abstract |
| 4081647 | Steinmann 1985, Scand J Immunol | [10.1111/j.1365-3083.1985.tb01916.x](https://doi.org/10.1111/j.1365-3083.1985.tb01916.x) | U5 | abstract |
| 9872319 | Douek 1998, Nature | [10.1038/25374](https://doi.org/10.1038/25374) | U5 | abstract |
| 10433398 | Solana 1999, Exp Gerontol | [10.1016/s0531-5565(99)00008-x](https://doi.org/10.1016/s0531-5565(99)00008-x) | U5 | abstract |
| 14962239 | Bisset 2004, Eur J Haematol | [10.1046/j.0902-4441.2003.00199.x](https://doi.org/10.1046/j.0902-4441.2003.00199.x) | U5 | abstract |
| 15070217 | Cheng 2004, Lab Hematol | [None](https://doi.org/None) | U5 | abstract |
| 15782774 | Hollowell 2005, Vital Health Stat 11 | [None](https://doi.org/None) | U5 | abstract |
| 15905594 | Naylor 2005, J Immunol | [10.4049/jimmunol.174.11.7446](https://doi.org/10.4049/jimmunol.174.11.7446) | U5 | abstract |
| 19734223 | Bains 2009, J Immunol | [10.4049/jimmunol.0900743](https://doi.org/10.4049/jimmunol.0900743) | U5 | abstract |
| 20477761 | Le Garff-Tavernier 2010, Aging Cell | [10.1111/j.1474-9726.2010.00584.x](https://doi.org/10.1111/j.1474-9726.2010.00584.x) | U5 | abstract |
| 22365666 | den Braber 2012, Immunity | [10.1016/j.immuni.2012.02.006](https://doi.org/10.1016/j.immuni.2012.02.006) | U5 | abstract |
| 23660515 | Hazeldine 2013, Ageing Res Rev | [10.1016/j.arr.2013.04.003](https://doi.org/10.1016/j.arr.2013.04.003) | U5 | abstract |
| 24501199 | Wertheimer 2014, J Immunol | [10.4049/jimmunol.1301721](https://doi.org/10.4049/jimmunol.1301721) | U5 | abstract; PMC text (PMC3989163), keyword search |
| 24510963 | Britanova 2014, J Immunol | [10.4049/jimmunol.1302064](https://doi.org/10.4049/jimmunol.1302064) | U5 | abstract |
| 24661720 | Valiathan 2014, Immunobiology | [10.1016/j.imbio.2014.02.010](https://doi.org/10.1016/j.imbio.2014.02.010) | U5 | abstract |
| 25157137 | Qi 2014, Proc Natl Acad Sci U S A | [10.1073/pnas.1409155111](https://doi.org/10.1073/pnas.1409155111) | U5 | abstract |
| 26808160 | Valiathan 2016, Scand J Immunol | [10.1111/sji.12413](https://doi.org/10.1111/sji.12413) | U5 | abstract |
| 26878114 | Carr 2016, Nat Immunol | [10.1038/ni.3371](https://doi.org/10.1038/ni.3371) | U5 | abstract |
| 27547234 | Lin 2016, Immun Ageing | [10.1186/s12979-016-0079-7](https://doi.org/10.1186/s12979-016-0079-7) | U5 | abstract |
| 27884732 | Phan 2017, Hum Immunol | [10.1016/j.humimm.2016.11.006](https://doi.org/10.1016/j.humimm.2016.11.006) | U5 | abstract |
| 28361127 | Thome 2016, Sci Immunol | [10.1126/sciimmunol.aah6506](https://doi.org/10.1126/sciimmunol.aah6506) | U5 | abstract |
| 29432166 | Palmer 2018, Proc Natl Acad Sci U S A | [10.1073/pnas.1714478115](https://doi.org/10.1073/pnas.1714478115) | U5 | abstract; PMC text (PMC5828591), keyword search |
| 29476184 | Patin 2018, Nat Immunol | [10.1038/s41590-018-0049-7](https://doi.org/10.1038/s41590-018-0049-7) | U5 | abstract |
| 30842675 | Alpert 2019, Nat Med | [10.1038/s41591-019-0381-y](https://doi.org/10.1038/s41591-019-0381-y) | U5 | abstract |
| 31066250 | Shakerian 2019, Iran J Allergy Asthma Immunol | [None](https://doi.org/None) | U5 | abstract |
| 32065027 | Sahmoudi 2020, J Immunoassay Immunochem | [10.1080/15321819.2020.1728543](https://doi.org/10.1080/15321819.2020.1728543) | U5 | abstract |
| 32765500 | Kwok 2020, Front Immunol | [10.3389/fimmu.2020.01411](https://doi.org/10.3389/fimmu.2020.01411) | U5 | abstract; PMC text (PMC7378446), keyword search |
| 34405301 | Zhao 2022, Eur J Pediatr | [10.1007/s00431-021-04223-8](https://doi.org/10.1007/s00431-021-04223-8) | U5 | abstract |
| 35020890 | Xia 2022, Clin Exp Immunol | [10.1093/cei/uxab038](https://doi.org/10.1093/cei/uxab038) | U5 | abstract; PMC text requested (PMC8982966), only the abstract was returned |
| 35326467 | Brauning 2022, Cells | [10.3390/cells11061017](https://doi.org/10.3390/cells11061017) | U5 | abstract |
| 37589027 | Jia 2023, Phenomics | [10.1007/s43657-023-00106-0](https://doi.org/10.1007/s43657-023-00106-0) | U5 | abstract; PMC text (PMC10425318), keyword search |
| 38812608 | Roszczyk 2024, Cent Eur J Immunol | [10.5114/ceji.2024.136371](https://doi.org/10.5114/ceji.2024.136371) | U5 | abstract |
| 39931065 | Kulesh 2025, Front Immunol | [10.3389/fimmu.2025.1475871](https://doi.org/10.3389/fimmu.2025.1475871) | U5 | abstract; PMC text (PMC11808020), keyword search |
| 6725985 | Weinstein 1984, J Invest Dermatol | [10.1111/1523-1747.ep12261462](https://doi.org/10.1111/1523-1747.ep12261462) | U6 | abstract |
| 16009139 | Spalding 2005, Cell | [10.1016/j.cell.2005.04.028](https://doi.org/10.1016/j.cell.2005.04.028) | U6 | abstract |
| 16901981 | Bhardwaj 2006, Proc Natl Acad Sci U S A | [10.1073/pnas.0605177103](https://doi.org/10.1073/pnas.0605177103) | U6 | abstract |
| 17330052 | Clayton 2007, Nature | [10.1038/nature05574](https://doi.org/10.1038/nature05574) | U6 | abstract |
| 18454136 | Spalding 2008, Nature | [10.1038/nature06902](https://doi.org/10.1038/nature06902) | U6 | abstract |
| 19342590 | Bergmann 2009, Science | [10.1126/science.1164680](https://doi.org/10.1126/science.1164680) | U6 | abstract |
| 20929733 | Lopez-Garcia 2010, Science | [10.1126/science.1196236](https://doi.org/10.1126/science.1196236) | U6 | abstract |
| 21343613 | Catlin 2011, Blood | [10.1182/blood-2010-08-303537](https://doi.org/10.1182/blood-2010-08-303537) | U6 | abstract |
| 23746839 | Spalding 2013, Cell | [10.1016/j.cell.2013.05.002](https://doi.org/10.1016/j.cell.2013.05.002) | U6 | abstract |
| 24151545 | Teixeira 2013, Elife | [10.7554/eLife.00966](https://doi.org/10.7554/eLife.00966) | U6 | abstract |
| 25127143 | Baker 2014, Cell Rep | [10.1016/j.celrep.2014.07.019](https://doi.org/10.1016/j.celrep.2014.07.019) | U6 | abstract |
| 25554788 | Tomasetti 2015, Science | [10.1126/science.1260825](https://doi.org/10.1126/science.1260825) | U6 | abstract; PMC text (PMC4446723), keyword search |
| 26073943 | Bergmann 2015, Cell | [10.1016/j.cell.2015.05.026](https://doi.org/10.1016/j.cell.2015.05.026) | U6 | abstract |
| 26675728 | Wu 2016, Nature | [10.1038/nature16166](https://doi.org/10.1038/nature16166) | U6 | abstract |
| 27541692 | Sender 2016, PLoS Biol | [10.1371/journal.pbio.1002533](https://doi.org/10.1371/journal.pbio.1002533) | U6 | abstract; PMC text (PMC4991899), keyword search |
| 27698416 | Blokzijl 2016, Nature | [10.1038/nature19768](https://doi.org/10.1038/nature19768) | U6 | abstract |
| 28336671 | Tomasetti 2017, Science | [10.1126/science.aaf9011](https://doi.org/10.1126/science.aaf9011) | U6 | abstract |
| 29748033 | Stamp 2018, EBioMedicine | [10.1016/j.ebiom.2018.04.017](https://doi.org/10.1016/j.ebiom.2018.04.017) | U6 | abstract |
| 29779891 | Nicholson 2018, Cell Stem Cell | [10.1016/j.stem.2018.04.020](https://doi.org/10.1016/j.stem.2018.04.020) | U6 | abstract; PMC text (PMC5989058), keyword search |
| 30185910 | Lee-Six 2018, Nature | [10.1038/s41586-018-0497-0](https://doi.org/10.1038/s41586-018-0497-0) | U6 | abstract |
| 33432173 | Sender 2021, Nat Med | [10.1038/s41591-020-01182-9](https://doi.org/10.1038/s41591-020-01182-9) | U6 | abstract |
| 35649419 | Heinke 2022, Cell Syst | [10.1016/j.cels.2022.05.001](https://doi.org/10.1016/j.cels.2022.05.001) | U6 | abstract |
| 35650442 | Mitchell 2022, Nature | [10.1038/s41586-022-04786-y](https://doi.org/10.1038/s41586-022-04786-y) | U6 | abstract |
| 1453878 | Wei 1992, Life Sci | [10.1016/0024-3205(92)90112-3](https://doi.org/10.1016/0024-3205(92)90112-3) | U9 | abstract |
| 7534257 | Hager 1995, Fortschr Med | [None](https://doi.org/None) | U9 | abstract |
| 8218595 | Ershler 1993, Lymphokine Cytokine Res | [None](https://doi.org/None) | U9 | abstract |
| 10469050 | Young 1999, Clin Exp Immunol | [10.1046/j.1365-2249.1999.01003.x](https://doi.org/10.1046/j.1365-2249.1999.01003.x) | U9 | abstract |
| 10894836 | Hutchinson 2000, Clin Chem | [None](https://doi.org/None) | U9 | abstract |
| 10911963 | Franceschi 2000, Ann N Y Acad Sci | [10.1111/j.1749-6632.2000.tb06651.x](https://doi.org/10.1111/j.1749-6632.2000.tb06651.x) | U9 | abstract |
| 11036829 | Wener 2000, J Rheumatol | [None](https://doi.org/None) | U9 | abstract |
| 11828186 | Wong 2001, Prev Cardiol | [10.1111/j.1520-037x.2001.00570.x](https://doi.org/10.1111/j.1520-037x.2001.00570.x) | U9 | abstract |
| 12651826 | Rifai 2003, Clin Chem | [10.1373/49.4.666](https://doi.org/10.1373/49.4.666) | U9 | PubMed record; no abstract exists |
| 15572589 | Ferrucci 2005, Blood | [10.1182/blood-2004-07-2599](https://doi.org/10.1182/blood-2004-07-2599) | U9 | abstract; PMC text requested (PMC9828256), only the abstract was returned |
| 15829550 | Woloshin 2005, N Engl J Med | [10.1056/NEJM200504143521525](https://doi.org/10.1056/NEJM200504143521525) | U9 | PubMed record; no abstract exists |
| 20018825 | Stowe 2010, J Gerontol A Biol Sci Med Sci | [10.1093/gerona/glp198](https://doi.org/10.1093/gerona/glp198) | U9 | abstract; PMC text requested (PMC2844059), only the abstract was returned |
| 21487705 | Kim 2012, Age (Dordr) | [10.1007/s11357-011-9244-2](https://doi.org/10.1007/s11357-011-9244-2) | U9 | abstract |
| 25011077 | Morrisette-Thomas 2014, Mech Ageing Dev | [10.1016/j.mad.2014.06.005](https://doi.org/10.1016/j.mad.2014.06.005) | U9 | abstract |
| 27274758 | Puzianowska-Kuźnicka 2016, Immun Ageing | [10.1186/s12979-016-0076-x](https://doi.org/10.1186/s12979-016-0076-x) | U9 | abstract; PMC text (PMC4891873), keyword search |
| 29992704 | Tanaka 2018, Aging Cell | [10.1111/acel.12799](https://doi.org/10.1111/acel.12799) | U9 | abstract |
| 31806903 | Lehallier 2019, Nat Med | [10.1038/s41591-019-0673-2](https://doi.org/10.1038/s41591-019-0673-2) | U9 | abstract |
| 34888528 | Sayed 2021, Nat Aging | [10.1038/s43587-021-00082-y](https://doi.org/10.1038/s43587-021-00082-y) | U9 | abstract |
| 11341305 | Zietz 2001, Exp Clin Endocrinol Diabetes | [10.1055/s-2001-14833](https://doi.org/10.1055/s-2001-14833) | none | abstract; search hit, off topic or not used |
| 12401854 | Malaponte 2002, Nephrol Dial Transplant | [10.1093/ndt/17.11.1964](https://doi.org/10.1093/ndt/17.11.1964) | none | abstract; search hit, off topic or not used |
| 14626329 | Ford 2003, J Asthma | [10.1081/jas-120023497](https://doi.org/10.1081/jas-120023497) | none | abstract; search hit, off topic or not used |
| 15562888 | De Vera 2004, Ann Allergy Asthma Immunol | [10.1016/S1081-1206(10)61416-0](https://doi.org/10.1016/S1081-1206(10)61416-0) | none | abstract; search hit, off topic or not used |
| 15930481 | King 2005, J Am Coll Nutr | [10.1080/07315724.2005.10719461](https://doi.org/10.1080/07315724.2005.10719461) | none | abstract; search hit, off topic or not used |
| 17851660 | Barratt 2007, Semin Immunopathol | [10.1007/s00281-007-0089-9](https://doi.org/10.1007/s00281-007-0089-9) | none | abstract; search hit, off topic or not used |
| 24438728 | Bastien 2014, Prog Cardiovasc Dis | [10.1016/j.pcad.2013.10.016](https://doi.org/10.1016/j.pcad.2013.10.016) | none | abstract; search hit, off topic or not used |
| 25618583 | Chien 2015, J Formos Med Assoc | [10.1016/j.jfma.2012.10.020](https://doi.org/10.1016/j.jfma.2012.10.020) | none | abstract; search hit, off topic or not used |
| 25717098 | Rechavi 2015, Sci Transl Med | [10.1126/scitranslmed.aaa0072](https://doi.org/10.1126/scitranslmed.aaa0072) | none | abstract; search hit, off topic or not used |
| 26032326 | Hardcastle 2015, BMC Immunol | [10.1186/s12865-015-0101-4](https://doi.org/10.1186/s12865-015-0101-4) | none | abstract; search hit, off topic or not used |
| 26566232 | Ravkov 2017, Cytometry B Clin Cytom | [10.1002/cyto.b.21341](https://doi.org/10.1002/cyto.b.21341) | none | abstract; search hit, off topic or not used |
| 27028319 | Shete 2016, Scand J Immunol | [10.1111/sji.12422](https://doi.org/10.1111/sji.12422) | none | abstract; returned by citation lookup for "Valiathan 2016"; wrong article (rejected) |
| 27530271 | Tarazona 2017, Cancer Immunol Immunother | [10.1007/s00262-016-1882-x](https://doi.org/10.1007/s00262-016-1882-x) | none | abstract; search hit, off topic or not used |
| 28750660 | McPherson 2017, Genome Biol | [10.1186/s13059-017-1267-2](https://doi.org/10.1186/s13059-017-1267-2) | none | abstract; search hit, off topic or not used |
| 29948563 | Jin 2018, Dig Dis Sci | [10.1007/s10620-018-5150-0](https://doi.org/10.1007/s10620-018-5150-0) | none | abstract; search hit, off topic or not used |
| 30334372 | Garcia-Prat 2019, Cytometry B Clin Cytom | [10.1002/cyto.b.21728](https://doi.org/10.1002/cyto.b.21728) | none | abstract; search hit, off topic or not used |
| 31241713 | Levy 2019, Braz J Med Biol Res | [10.1590/1414-431X20198292](https://doi.org/10.1590/1414-431X20198292) | none | abstract; search hit, off topic or not used |
| 31409373 | Martin-Herranz 2019, Genome Biol | [10.1186/s13059-019-1753-9](https://doi.org/10.1186/s13059-019-1753-9) | none | abstract; search hit, not on topic |
| 32893964 | Devlin 2021, BJU Int | [10.1111/bju.15229](https://doi.org/10.1111/bju.15229) | none | abstract; search hit, off topic or not used |
| 32942171 | Zhang 2020, Public Health | [10.1016/j.puhe.2020.07.039](https://doi.org/10.1016/j.puhe.2020.07.039) | none | abstract; search hit, off topic or not used |
| 33197672 | Haghighatdoost 2021, Complement Ther Med | [10.1016/j.ctim.2020.102597](https://doi.org/10.1016/j.ctim.2020.102597) | none | abstract; search hit, off topic or not used |
| 33206062 | Hachmo 2020, Aging (Albany NY) | [10.18632/aging.202188](https://doi.org/10.18632/aging.202188) | none | abstract; search hit, off topic or not used |
| 35418684 | Cagan 2022, Nature | [10.1038/s41586-022-04618-z](https://doi.org/10.1038/s41586-022-04618-z) | none | abstract; cross-species mutation rates; not used in a table |
| 36866987 | Kavgacı 2023, Turk J Pediatr | [10.24953/turkjped.2021.5190](https://doi.org/10.24953/turkjped.2021.5190) | none | abstract; search hit, off topic or not used |
| 37606878 | Hariri 2024, Biol Trace Elem Res | [10.1007/s12011-023-03806-w](https://doi.org/10.1007/s12011-023-03806-w) | none | abstract; search hit, off topic or not used |
| 38272574 | Hariri 2024, Phytother Res | [10.1002/ptr.8124](https://doi.org/10.1002/ptr.8124) | none | abstract; search hit, off topic or not used |
| 39127756 | Gholami 2024, J Health Popul Nutr | [10.1186/s41043-024-00600-9](https://doi.org/10.1186/s41043-024-00600-9) | none | abstract; search hit, off topic or not used |
| 39946941 | Ryoo 2025, Chemosphere | [10.1016/j.chemosphere.2025.144194](https://doi.org/10.1016/j.chemosphere.2025.144194) | none | abstract; NHANES clock user, metals; not used |
| 40441879 | Perez-Garcia 2025, Eur Respir J | [10.1183/13993003.00293-2025](https://doi.org/10.1183/13993003.00293-2025) | none | abstract; NHANES clock user, respiratory disease; not used |
| 40562315 | Chen 2025, Ageing Res Rev | [10.1016/j.arr.2025.102811](https://doi.org/10.1016/j.arr.2025.102811) | none | abstract; search hit, off topic or not used |
| 41041305 | Ângelo-Dias 2025, Front Immunol | [10.3389/fimmu.2025.1634176](https://doi.org/10.3389/fimmu.2025.1634176) | none | abstract; search hit, off topic or not used |
| 41361212 | Boer 2025, Sci Rep | [10.1038/s41598-025-27212-5](https://doi.org/10.1038/s41598-025-27212-5) | none | abstract; search hit, off topic or not used |
| 41517936 | Jiang 2026, J Clin Lab Anal | [10.1002/jcla.70159](https://doi.org/10.1002/jcla.70159) | none | abstract; search hit, off topic or not used |
| 41622291 | Liu 2026, Sci Rep | [10.1038/s41598-026-37574-z](https://doi.org/10.1038/s41598-026-37574-z) | none | abstract; search hit, off topic or not used |

Returned by a search as a PMID only, record not opened: 8062274, 19641869, 7509044, 9685164, 20614616, 41474970, 43071194, 42098624, 42841693, 41473197, 41654001, 41147994, 41456481, 39888372, 40629698, 39849490, 38875515, 41873104.

Other things read in this run:

| Source | What was read |
|---|---|
| CDC NHANES `CBC_J` documentation page | Eligible ages and variable names only (`LBXLYPCT`, `LBDLYMNO`, `LBXWBCSI`, `LBXNEPCT`, `LBDNENO`) |
| CDC NHANES `HSCRP_J` documentation page | Eligible ages, variable name `LBXHSCRP`, assay principle, handling of values below the detection limit |
| CDC NHANES DNA methylation page | File names, cycles, public or restricted status, kinds of biomarker |
| Owner's data disk, `elenchus-geo/nhanes`, `nhanes/dnam`, `tomasetti` | File names only; header line of the Tomasetti table (column names) and its line count. No data value was read |
| Repository `sim/*.py` | A search for NHANES variable names, to know which variables earlier tests already read |

Searches that returned nothing useful: healthy breast epithelium clones by age (three queries); normal gastric epithelium (found only 40108450); methylation entropy with age (found 38566438 and 40096548, cohorts not examined); a pooled table of NK cytotoxicity by age; a meta-analysis of IL-6 by age in healthy people (hits were supplementation trials); human epidermal stem-cell number.

Not done: no bioRxiv, Consensus or Wiley search was run; data-availability statements were checked by keyword only for the 21 PMC texts listed, and for the Nature-family articles the statement was not present in the retrieved text; every `[M]` item remains to be checked.

## Summary (10 lines)

1. U3: the only cohort with enough healthy donors across adult ages is oral epithelium (Lawson 2025, 1,042 people, 21 to 91 years); it is outside the registry's organ list, so the owner has to decide whether it may stand in the unit.
2. U3: endometrium (Yamaguchi 2022 with source data, Moore 2020) and oesophagus (Martincorena 2018, Yokoyama 2019) follow; bladder, liver, stomach, bronchus and skin have too few healthy donors per age or are dominated by an exposure; no healthy-breast dataset by age was found.
3. U4: a clock's rate per year is circular (clocks are trained on age); the usable observables are Polycomb-target hypermethylation and variance or entropy against age, on per-donor public data.
4. U4: best sources are Hannum blood (GSE40279, 656 people, 19 to 101 years) and Luebeck normal colon (GSE113904, 232 tissues); both accessions were verified in the texts.
5. U5: naive T-cell counts by age exist in a large healthy cohort (Jia 2023, 43,096 people) and in a pooled digitised database (Kulesh 2025); excision-circle series by age are smaller and assay-bound; the Palmer 2018 model is secondary.
6. U5: NHANES does hold lymphocyte percent and number by age, publicly, but no naive T cells; those files were already read in E42, E43 and E45, so they can only be a sensitivity.
7. U6: the Tomasetti table is already on the owner's disk; independent human measurements exist for colon (three sources), blood (three) and, more weakly, liver, airway and epidermis; the primary reference behind each table entry must be listed before a rule is frozen.
8. U9: NHANES high-sensitivity CRP 2015-2020 is public, per person, and apparently not yet read here; IL-6 by age rests on Ferrucci 2005 (1,343 people, 20 to 102 years) and small series.
9. Of the twelve layer-1 slots without a unit, a healthy-tissue observable exists for `l1_spatial_single_cell`, `l1_germline_susceptibility` (partly), `l1_pharmacogenomic_modifiers` and, indirectly, `l1_immune_layer`; the others have none or only a schema check.
10. Limits of this screen: 152 PubMed records and 21 PMC texts (keyword search only) were read; abstracts showed some headline values to the model (none recorded); items marked [M] come from memory and are unverified; one citation lookup returned a wrong article (27028319) and was rejected.
