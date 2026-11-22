# References and their status

**Compiled 2026-11-17** by a language model. Status column: **read** = file
read in this session; **abstract** = title and the opening of the abstract
only; **news** = secondary web report; **memory** = recalled by the model,
not opened — verify before any use. Nothing here was checked by a human.

## 1. Our own repositories

| Item | Status | Used for |
|---|---|---|
| This repository: `README.md`, `INSTRUCTIONS.md`, result logs | read | Baseline, rules, verdicts |
| `xaviercallens/SocrateAI-Numerica` — README, owner brainstorm, evidence index, operating-model gates | read | Solve / Certify / Audit, tiers, Elenchus gates |
| `xaviercallens/AutoevolveAI` — README (first 120 lines), `CLAUDE.md`, `anse/astrophysics/elenchus_vetting.py` (first 70 lines) | read, local checkout at `2b39a12`, behind `origin` | Strict Lean gate, GWAYA gate, control battery |
| `xaviercallens/rusty-SUNDIALS` | not opened; described via Numerica's evidence index | Solver |
| `xaviercallens/SocrateAI-Scientific-Genetic` (`rust_solver/genetics.rs`, Paper E) | not opened; location from Numerica `docs/03_phase0_results.md` | Structure-preserving integrators |

## 2. Our Zenodo records (as listed in Numerica's evidence index; not opened)

- 10.5281/zenodo.24216837 — validated enclosure of Robertson's problem [C]
- 10.5281/zenodo.24131124 — partial census of bistability, 754 exact rational witnesses [C]
- 10.5281/zenodo.23247730 — kernel-checked DESI DR2 BAO enclosures [A/C]
- 10.5281/zenodo.24051700 — lonely-runner counterexample; Lean scale lesson
- 10.5281/zenodo.23525664 — Paper E, edition of record

## 3. 2026 literature found in this session

| Topic | Reference | Status |
|---|---|---|
| LLM extraction, numeric fields weak | 10.1186/s12874-025-02729-5 ; 10.1017/rsm.2025.10030 | abstract |
| Trial-level surrogacy, 2026 | 10.1002/cncr.70220 ; 10.1016/j.ejca.2026.116602 ; 10.1186/s12885-026-15914-6 ; 10.1016/j.esmogo.2026.100368 | abstract |
| AI biomarkers tested in randomised trials | 10.1016/j.annonc.2026.05.708 ; 10.64898/2026.10.21.26366092 ; 10.1016/S1470-2045(26)00247-0 ; 10.64898/2026.04.23.26351499 | abstract |
| EZH2 and DNA methylation crosstalk | 10.1038/s41467-026-69308-0 | abstract |
| Survival tabular foundation models | arXiv 2610.22242, 2607.09577, 2603.29475, 2601.22259 | title |
| Survival treatment-effect benchmark | arXiv 2603.05483 | title |
| Predictive versus causal performance of tabular foundation models | arXiv 2611.11381 | title |
| Valid adaptive testing for LLM discovery | arXiv 2610.11289 | title |
| How research agents fail | arXiv 2608.14905, 2605.08956 | title |
| Tazemetostat withdrawal, March 2026 | pharmacytimes.com, targetedonc.com reports | news |
| NHS-Galleri primary endpoint missed | ascopost.com (June 2026) | news |
| FDA draft guidance, MRD and CR in myeloma, January 2026 | targetedonc.com, onclive.com reports | news; guidance itself not opened |
| EZH2 inhibition and myeloid risk | 10.1158/1078-0432.ccr-26-2216 | title only, via an aggregator |

## 3b. Biological study and references — Aurélia Callens

Aurélia Callens (AgoraAI Education & Bioinformatics Initiative, co-author in
`CITATION.cff`) was named by the owner on 2026-11-17 for the biological study and its
references. **Clarified by the owner the same day: she is a biology student
who learns with the project**; a French course built on the project's work
is in `cours/`. Her signed readings and checks are recorded as a student's,
in `cours/CARNET.md`; they are human readings but not expert review. **Her study and reference
list are not in this repository yet** and were not read in this session.
An AI-written draft prepared for her to correct is in
`docs/ETUDE-BIOLOGIQUE-G1.md`, with a primer in `docs/INITIATION-Aurelia.md`;
neither is her work nor reviewed by her.
When supplied they go in `data/` or `paper/` with their own status rows here,
and they take precedence over the memory-recalled candidates of §4 as the
input to milestone G1.

## 4. Candidate models for milestone G1 — all from memory, to verify

These are starting points for the prior-art screen, not citations.

- Dodd, Micheelsen, Sneppen, Thon (2007), *Cell* — nucleosome-modification
  feedback model of epigenetic memory; bistability needs cooperative,
  non-local recruitment.
- Models of DNA-methylation maintenance with collaborative recruitment
  (Otto and Walbot 1990; Haerter, Lövkvist, Dodd, Sneppen 2014).
- Polycomb / H3K27me3 spreading and memory models (Angel, Song, Dean, Howard
  2011 on vernalisation; later PRC2 read-write models).
- Chemical reaction network theory for multistationarity (Feinberg;
  Craciun and Feinberg) — the theory behind the census method.

### 4b. Retrieved in the G1 screen, 2026-11-17 (abstract only)

Full table with classification: `results/g1_prior_art_screen.md` §3.

- Dodd et al. 2007, 10.1016/j.cell.2007.02.053 — confirmed as recalled.
- Angel et al. 2011, 10.1038/nature10241 — confirmed as recalled.
- Haerter, Lövkvist, Dodd, Sneppen, *Nucleic Acids Res* — found by Consensus
  only (listed there as 2013).
- Movilla Miangolarra, Howard 2024, 10.1088/1478-3975/ad942c.
- Menon, Howard 2022, 10.1007/978-1-0716-2481-4_19.
- Chen, Al-Radhawi, Sontag 2020, 10.1080/15592294.2020.1805686.
- Utsey, Keener 2020, 10.1007/s11538-020-00765-4.
- Qüesta et al. 2020, 10.1101/gad.333245.119.
- Giaroli, Rischter, Millán, Dickenstein 2019, 10.3934/mbe.2019381 (control).
- Via Consensus: Sood and Zhang 2020 *Phys Rev E*; Sneppen and Ringrose 2019
  *Nat Commun*; Berry, Dean, Howard 2017 *Cell Systems*; Lövkvist et al. 2021
  *eLife*; Lövkvist and Howard 2021 *Biochem Soc Trans*; Zagkos et al. 2018
  *J Theor Biol*.
- Via alphaXiv, title and truncated abstract: arXiv 2405.10184; 1002.1600.
- Still memory only: Otto and Walbot 1990.

### 4c. Read in full by the agent in G1b, 2026-11-17

Locations quoted in `results/g1b_fulltext_reading.md`.

- Micheelsen, Mitarai, Sneppen, Dodd 2010, arXiv 1002.1600 (*Phys Biol* 7:026010).
- Jost 2014, arXiv 1401.2749 (supplement not opened).
- Movilla Miangolarra, Howard 2024, arXiv 2407.06019.
- Bruno, Campos, Fu, Del Vecchio, Williams 2024, arXiv 2405.10184 (ranked pages).
- Haerter et al., PMID 24288373, 10.1093/nar/gkt1235 (abstract).
- Zagkos et al. 2021, 10.1016/j.exger.2021.111623; Ghimire and Joh 2025,
  10.3390/ijms26104751; Grácio et al. 2013, 10.1371/journal.pone.0060240 (abstracts).

## 5. Methods literature — from memory, to verify

- Lohner's method and Taylor-model validated integration; CAPD, VNODE-LP.
- Radii-polynomial approach to computer-assisted proofs.
- Ketcheson, relaxation Runge–Kutta methods.
- Cohen-Steiner, Edelsbrunner, Harer (2007) stability theorem (cited in the
  Lean file header as imported, not proved).
- LeanCert, verified interval arithmetic in Lean 4 (via Numerica's index, [L]).
- karpathy/autoresearch (structure adapted in `sim/autoresearch_loop.py`).

## Datasets used in G4e (records fetched from PubMed and GEO on 2026-11-20; papers not read)

- Yang X, Han H, De Carvalho DD, Lay FD, Jones PA, Liang G. Gene body
  methylation can alter gene expression and is a therapeutic target in
  cancer. *Cancer Cell* 2014;26(4):577–90. doi 10.1016/j.ccr.2014.07.028,
  PMID 25263941. Data: GEO GSE51810.
- Takeshima H, Yoda Y, Wakabayashi M, Hattori N, Yamashita S, Ushijima T.
  Low-dose DNA demethylating therapy induces reprogramming of diverse
  cancer-related pathways at the single-cell level. *Clin Epigenetics*
  2020;12(1):142. doi 10.1186/s13148-020-00937-y, PMID 32958049. Data: GEO
  GSE149255.
- Li H, Chiappinelli KB, Guzzetta AA, Easwaran H, et al., Ahuja N. Immune
  regulation by low doses of the DNA methyltransferase inhibitor
  5-azacitidine in common human epithelial cancers. *Oncotarget*
  2014;5(3):587–98. doi 10.18632/oncotarget.1782, PMID 24583822. Data: GEO
  GSE57342. (Record fetched from PubMed 2026-11-20; paper not read.)

## ENCODE files used in G4h (hg19 replicated peaks, untreated cells; downloaded 2026-11-20)

HCT116: H3K36me3 ENCFF108HPY, ENCFF506OSH; H3K27me3 ENCFF255ARD; H3K4me3
ENCFF982EZU, ENCFF699VYO; H3K9me3 ENCFF723YDW; H2AFZ ENCFF782UBH; H3K27ac
ENCFF282NVG; H3K4me1 ENCFF505EDN. Caco-2: H3K36me3 ENCFF190DNT; H3K27me3
ENCFF604KXO; H3K4me3 ENCFF876QHF. Source: the ENCODE Project,
encodeproject.org. Checksums (first 8 hex digits) in `sim/chromatin_lag.py`.

## Histone mark H3K36me3 and de novo methylation (G3.5, G4i; PubMed records checked 2026-11-20, abstracts only)

- Baubec T, Colombo DF, Wirbelauer C, et al. Genomic profiling of DNA
  methyltransferases reveals a role for DNMT3B in genic methylation.
  *Nature* 2015;520:243–7. doi 10.1038/nature14176. PubMed 25607372.
- Neri F, Rapelli S, Krepelova A, et al. Intragenic DNA methylation
  prevents spurious transcription initiation. *Nature* 2017;543:72–77.
  doi 10.1038/nature21373. PubMed 28225755.
- Bruno S, Williams RJ, Del Vecchio D. Epigenetic cell memory: the gene's
  inner chromatin modification circuit. *PLoS Comput Biol*
  2022;18:e1009961. doi 10.1371/journal.pcbi.1009961. PubMed 35385468.
  (A published model with a loop between histone marks and DNA
  methylation; cited, not rebuilt.)
- Bruno S, Schlaeger TM, Del Vecchio D. Epigenetic OCT4 regulatory
  network: stochastic analysis of cellular reprogramming. *NPJ Syst Biol
  Appl* 2024;10:3. doi 10.1038/s41540-023-00326-0. PubMed 38184707.
- Cho C-C et al. Histone modification–driven structural remodeling
  unleashes DNMT3B in DNA methylation. *Science Advances* 2025. Seen
  through a search engine only; DOI not retrieved; tier X until checked.

None of these was read in full text, and none by a human.

## Expression data (G4k; downloaded 2026-11-20, anonymous)

ENCODE gene quantifications (RSEM, GENCODE V29): HCT116 polyA plus RNA-seq
ENCSR000CWM, files ENCFF092ZUO, ENCFF906KQM; Caco-2 total RNA-seq
ENCSR469WPG, files ENCFF810HIG, ENCFF351WNJ. Gene names: HGNC complete set
(`hgnc_complete_set.txt`, public-download-files/hgnc). Checksum prefixes in
`sim/transcription_or_mark.py`. Experimental conditions of the RNA-seq
experiments not read by a human.

## SETD2 knockout time course (G4l; downloaded 2026-11-21, anonymous)

Li H-T, Jang HJ, Rohena-Rivera K, et al. RNA mis-splicing drives viral
mimicry response after DNMTi therapy in SETD2-mutant kidney cancer.
*Cell Rep* 42:112016, 2023. doi 10.1016/j.celrep.2023.112016 (PubMed
36662621, PMC10034851; full text read by the AI in parts, by keyword).
GEO GSE198674: methylation GSE198673 (series matrix), H3K36me3 peaks and
total RNA-seq GSE198670 (day 0). EPIC hg38 manifest: Zhou laboratory,
InfiniumAnnotationV1. GENCODE v29 basic. Checksum prefixes in
`sim/setd2_knockout.py`.


## Endocrine disruptors (E1, E2; 2026-11-21, anonymous downloads; abstracts only)

- van den Dungen MW, et al. *Toxicol In Vitro* 2017. doi 10.1016/j.tiv.2016.12.011 (PubMed 28011154). GEO GSE75133.
- Belova A, et al. *Environ Health* 2013. doi 10.1186/1476-069X-12-114 (24354733).
- Steliarova-Foucher E, et al. *Lancet Oncol* 2017. doi 10.1016/S1470-2045(17)30186-9 (28410997).
- Verloop J, et al. *Cancer Causes Control* 2010. doi 10.1007/s10552-010-9526-5 (20204493).
- Karalexi MA, et al. *Environ Pollut* 2021. doi 10.1016/j.envpol.2021.117376 (34380208).
- Harlid S, et al. *PLoS One* 2015. doi 10.1371/journal.pone.0118757 (25751399).
- Sol CM, et al. *Clin Epigenetics* 2022. doi 10.1186/s13148-022-01345-0 (36217170).
- NHANES public data files, cycles 2005-06 to 2013-14, US Centers for Disease Control and Prevention, wwwn.cdc.gov/Nchs/Data/Nhanes/Public.

## NHANES mortality linkage and epigenetic biomarkers (E4, E5; downloaded 2026-11-21, anonymous)

- National Center for Health Statistics. NHANES public-use Linked Mortality Files, follow-up to 31 December 2019 (ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality).
- National Center for Health Statistics. NHANES 1999-2002 DNA Methylation Array and Epigenetic Biomarkers, file `dnmepi` (wwwn.cdc.gov/nchs/nhanes/dnam). The documentation PDF was not read.

## Cancer mortality over calendar time (E14; abstract only, tier L)

- Siegel RL, Miller KD, Jemal A. Cancer statistics, 2020. CA Cancer J Clin 2020;70(1):7-30. doi 10.3322/caac.21590. Abstract read via PubMed, not the full text.

## Cell-level models (E17; abstracts, announcements and news pages only, tier L; searched 2026-11-21)

Mathematical model of the cell population that becomes a cancer:

- Hazelton WD, Clements MS, Moolgavkar SH. Multistage carcinogenesis and lung cancer mortality in three cohorts. Cancer Epidemiol Biomarkers Prev 2005;14(5):1171-81. doi 10.1158/1055-9965.EPI-04-0756. Abstract read via PubMed.
- Luebeck EG, Heidenreich WF, Hazelton WD, Paretzke HG, Moolgavkar SH. Biologically based analysis of the data for the Colorado uranium miners cohort. Radiat Res 1999;152(4):339-51 (PubMed 10477911). Abstract read via PubMed.

"Virtual cell" models learnt from single-cell measurements (none was run or tested here):

- Ahlmann-Eltze C, Huber W, Anders S. Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines. Nat Methods 2025;22(8):1657-61. doi 10.1038/s41592-025-02772-6. Summary read, not the full text.
- Arc Institute, Virtual Cell Challenge 2025 and 2026 (arcinstitute.org/news/virtual-cell-challenge-2026): prediction of the response of a cell's gene activity to gene knock-downs. The 2026 results could not be checked on a primary page: two searches disagreed on whether they are out.
- Google Research and Yale, C2S-Scale (research.google/blog, "Teaching machines the language of biology"): a language model reading each cell as a sentence of its most active genes; one drug hypothesis reported, as a preprint.
- Google DeepMind, AlphaGenome (Nature, January 2026) and AlphaGenome 2 (announced 11 November 2026; news item nature.com/articles/d41586-026-03673-0): from DNA sequence to gene regulation, by cell type in version 2. News pages read, not the papers.
- Anthropic, 2026 (anthropic.com/news/claude-science-ai-workbench; anthropic.com/research/claude-discovers-novel-enzyme-system): a general model used as a research agent in biology. No cell simulator found in these announcements.

## Factors placed on cell properties (E18; abstracts only, tier L)

- Cox LA. Dose-response modeling of NLRP3 inflammasome-mediated diseases: asbestos, lung cancer, and malignant mesothelioma as examples. Crit Rev Toxicol 2019;49(7):614-35. doi 10.1080/10408444.2019.1692779. Abstract read via PubMed.
- Luebeck EG, Moolgavkar SH, Liu AY, Boynton A, Ulrich CM. Does folic acid supplementation prevent or promote colorectal cancer? Results from model-based predictions. Cancer Epidemiol Biomarkers Prev 2008;17(6):1360-7. doi 10.1158/1055-9965.EPI-07-2878. Abstract read via PubMed.

## Alcohol and infections (E20; abstracts only, tier L)

- Rumgay H, Shield K, Charvat H, et al. Global burden of cancer in 2020 attributable to alcohol consumption: a population-based study. Lancet Oncol 2021;22(8):1071-80. doi 10.1016/S1470-2045(21)00279-5. Abstract read via PubMed.
- Rumgay H, Georges D, Huang Y, et al. Global burden of cancer attributable to infections in 2024: a worldwide incidence analysis. Lancet Oncol 2026;27(10):1237-48. doi 10.1016/S1470-2045(26)00307-4. Abstract read via PubMed.
- The spread of PSA testing in the United States around 1990 is stated from general knowledge; a PubMed search made for it returned nothing and no source was read (tier X).

## Clonal growth measured in people (E22)

- Fabre MA, de Almeida JG, Fiorillo E, et al. The longitudinal dynamics and natural history of clonal haematopoiesis. Nature 2022;606:335-42. doi 10.1038/s41586-022-04785-z. Supplementary Table 2 read and computed on (tier C for our numbers; the paper's own figures, read in a search summary, tier L).
- Mack TM, Pershad Y, et al. Letter in Haematologica 2025 on growth rates of clonal haematopoiesis from two blood draws (haematologica.org/article/view/11825); table `Mack_Pershad_s01.txt`, repository github.com/bicklab/mtp, commit 9530bb5, no licence stated. Table read and computed on; the letter itself read only in a search summary (tier L).
- Robertson NA, Latorre-Crespo E, Terradas-Terradas M, et al. Longitudinal dynamics of clonal hematopoiesis identifies gene-specific fitness effects. Nat Med 2022;28:1439-46. doi 10.1038/s41591-022-01883-3. Not computed on; cited (tier L).
- Weinstock JS, Gopakumar J, Burugula BB, et al. Aberrant activation of TCL1A promotes stem cell expansion in clonal haematopoiesis. Nature 2023;616:755-63. doi 10.1038/s41586-023-05806-1. Abstract read via PubMed (growth inferred from one time point; not used).
- Searched and not found (2026-11-21): a public table of solid-tissue premalignant clones, polyps or organoids measured individually over years in people.

## Body size, energy, and the topology of co-mutation (E23)

- Nunney L. Size matters: height, cell number and a person's risk of cancer. Proc R Soc B 2018;285:20181743. pmc.ncbi.nlm.nih.gov/articles/PMC6234890. Read in a search summary (tier L).
- Resting heart rate as a predictor of cancer mortality: a systematic review and meta-analysis. ncbi.nlm.nih.gov/pmc/articles/PMC8037294. Read in a search summary (tier L).
- Heart rate and risk of cancer death in healthy men. ncbi.nlm.nih.gov/pmc/articles/PMC3149594. Read in a search summary (tier L).
- Serum lactate dehydrogenase and mortality in a general-population cohort. pmc.ncbi.nlm.nih.gov/articles/PMC4815785. Read in a search summary (tier L).
- Zehir A, Benayed R, Shah RH, et al. Mutational landscape of metastatic cancer revealed from prospective clinical sequencing of 10,000 patients. Nat Med 2017;23:703-13. pmid 28481359. Data `msk_impact_2017` of the cBioPortal datahub (Open Database License), `data_mutations.txt` sha256 2623a33b…11dbbb3e; read and computed on (tier C for our numbers); not redistributed.
- Multiscale topology characterises dynamic tumour vascular networks (arXiv 2008.08667); Topological inference for organoids (arXiv 2609.27668); Identifying key genes in cancer networks using persistent homology (arXiv 2409.19115). Titles and summaries only (tier L); none computes the homology of a co-mutation complex against a null stratified by cancer type. Absence of such a study is not established.

## Work the extended cell-model module draws on (22 November 2026)

- R package `msce`, Hazard of Multi-Stage Clonal Expansion Models, CRAN, version 1.0.2 (2025): exact two-stage solution with piecewise constant parameters (after Heidenreich, Luebeck, Moolgavkar 1997) and a numerical multi-stage solution (after Little, Vineis, Li 2008). Description read in a search summary (tier L); no code copied or run.
- Brouwer AF, Meza R, Eisenberg MC. Parameter estimation for multistage clonal expansion models from cancer incidence data: a practical identifiability analysis. PLoS Comput Biol 2017. pmc.ncbi.nlm.nih.gov/articles/PMC5367820. And: Risk Anal 2017;37:1375-87. Search summaries (tier L).
- Dewanji A, Venzon DJ, Moolgavkar SH. A stochastic two-stage model for cancer risk assessment. II. The number and size of premalignant clones. Risk Anal 1989;9:179-87. Search summary (tier L).
- Watson CJ, Papula AL, Poon GYP, et al. The evolutionary dynamics and fitness landscape of clonal hematopoiesis. Science 2020;367:1449. doi 10.1126/science.aay9333. Code: blundelllab/ClonalHematopoiesis (Zenodo 10.5281/zenodo.3706791), not run. Search summary (tier L).
- Tomasetti C, Vogelstein B. Variation in cancer risk among tissues can be explained by the number of stem cell divisions. Science 2015. doi 10.1126/science.1260825. Its Table S1 was not found in a verified machine-readable form (community transcriptions only): no value used.
- Luebeck EG, Moolgavkar SH. Multistage carcinogenesis and the incidence of colorectal cancer. PNAS 2002; Kendall DG, Ann Math Stat 1948. Cited from memory of the field, not re-read.

## Couplings from below and the dual model (E25, E26)

Tier L. Read on 22 November 2026; full text where marked, otherwise abstract.

- Palmer et al. 2018, PNAS, doi 10.1073/pnas.1714478115 (full text) — thymic output falls as exp(-0.044 t); immune models of incidence.
- Brouwer, Meza, Eisenberg 2017, PLoS Comput Biol, doi 10.1371/journal.pcbi.1005431 (full text) — practical identifiability of multistage models.
- Watson et al. 2020, Science, doi 10.1126/science.aay9333; code github.com/blundelllab/ClonalHematopoiesis (GPL 3; notebooks read) — fitness of blood clones by variant.
- Mon Père et al. 2026, Cancer Discovery, doi 10.1158/2159-8290.CD-25-0990 — polyclonal competition in ageing blood.
- Cox 2019, Crit Rev Toxicol, doi 10.1080/10408444.2019.1692779 — inflammation-driven two-stage model.
- Zhu et al. 2024, Nat Commun, doi 10.1038/s41467-024-48649-8 (full text); package github.com/aet21/EpiMitClocks (GPL 2) — methylation counters of mitotic age.
- Cagan et al. 2022, Nature, doi 10.1038/s41586-022-04618-z (full text) — 47 substitutions per year in human colonic crypts; rates scale inversely with lifespan.
- Simonetto et al. 2023, PLoS Comput Biol, doi 10.1371/journal.pcbi.1010831 (full text) — adenoma growth below 0.08 per year against about twice that from incidence fits.
- R package msce 1.0.2 (C. Simonetto; GPL >= 2), cran.r-project.org/package=msce — test values of the exact two-stage model quoted; no code copied.
- Ng et al. 2023 (doi 10.1038/s41388-023-02802-7); Olafsson et al. 2020 (doi 10.1016/j.cell.2020.06.036); Lee-Six et al. 2019 (doi 10.1038/s41586-019-1672-7); Baker et al. 2014 (doi 10.1016/j.celrep.2014.07.019); Nicholson et al. 2018 (doi 10.1016/j.stem.2018.04.020); Mohammad Mirzaei et al. 2025 (doi 10.1158/0008-5472.CAN-25-0186); Luebeck et al. 2021 (doi 10.1371/journal.pcbi.1008961) — untested leads.
- Binuya et al. 2022, BMC Med Res Methodol, doi 10.1186/s12874-022-01801-8 — guidance on updating prediction models.
- Hippisley-Cox et al. 2025, Nat Commun, doi 10.1038/s41467-025-57990-5 — early-diagnosis algorithms with blood tests.
- Crowther et al. 2014, Statistics in Medicine — flexible parametric survival; Paolucci et al. 2023 — Bayesian updating; Nicolò et al. 2020; Eriksson et al. 2026 — hybrid models; Alagoz et al. 2026; He et al. 2024; Wang et al. 2024 — risk-based screening and starting age; Bansal et al. 2022 (doi 10.1177/0272989X211049213); Wolff et al. 2019 (doi 10.7326/M18-1376). Links in docs/MODELE-DUAL.md.
- NHANES telomere files TELO_A, TELO_B (CDC, public domain), downloaded 22 November 2026, not redistributed.

## Organs and stem cells (E24)

- Tomasetti and Vogelstein 2015, Science, doi 10.1126/science.1260825, Table S1, **in a community transcription** (GitHub gist lmmx/4ab13755925e068d2999, version 2116ab99; sha256 fbcd0cc0…58455e98b5). Not the official supplement; not checked against it; not redistributed. Tier L.
