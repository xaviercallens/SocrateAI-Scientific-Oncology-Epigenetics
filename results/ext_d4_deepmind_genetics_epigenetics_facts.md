Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, provenance, live search record, and opposing findings for Stream D4 (`results/ext_d4_deepmind_genetics_epigenetics.json`).
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Strictly population genetics, protein structural biology, and public benchmark reference data: zero clinical claims, zero treatment guidance, zero personal risk figures, and zero models fitted.

# Hand-Back Facts: Stream D4 (DeepMind AlphaFold DB v6, gnomAD v4, Open Targets v4, ClinVar, AlphaGenome Atlas Links & PGS Catalog Multi-Ancestry Cancer Benchmarks)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D4 is `blind: no` (primary database & API retrieval extending Stream D1 `PR #22` across untested L1 genetics and epigenetic-machinery slots). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `results/ext_d1_deepmind_driver_biology_facts.md` (Stream D1 format, provenance, and 15 somatic drivers to avoid duplication)
2. `layers/unit_validation/GATE.md` (verified `UNTESTED` status of `l1_germline_susceptibility`, `l1_polygenic_score_input`, `l1_pharmacogenomic_modifiers` and `TESTED-FAIL` status of `l1_epigenetic_state`)
3. `program/PARALLEL-SESSION-PROTOCOL.md` and `sim/ext_pr_check.py` (parallel-session protocol & PR gate rules)

Zero existing repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d4_deepmind_genetics_epigenetics.json` — Live-retrieved `[V]` primary dataset covering **30 human genes** (`12` CpG-methylation/Polycomb/H3K36me3 epigenetic-machinery proteins bridging `MODEL.md`/`MODEL-H.md`/`U4`/`F4`; `12` canonical germline cancer-susceptibility TSGs for `l1_germline_susceptibility`; `6` oncology pharmacogenes for `l1_pharmacogenomic_modifiers`), **9 GRCh38-verified variants** with gnomAD v4 cross-ancestry allele frequencies and AlphaGenome Atlas deep-links, and **5 PGS Catalog cancer PRS benchmarks** (`l1_polygenic_score_input`).
- `results/ext_d4_deepmind_genetics_epigenetics_facts.md` — This hand-back provenance, summary, search log, and counter-evidence report.

## Master Summary Tables (`[V]` retrieved live on `2026-12-02`)

### Table 1 — DeepMind AlphaFold DB v6, gnomAD v4 Constraint, Open Targets v4, Reactome v98 & ClinVar (`n = 30`)

| Gene | Group | UniProt (aa) | AFDB v6 Entry | Global pLDDT | Very Low `<50` | PAE Mean | gnomAD `pLI` | `LOEUF` | OT Drugs | Reactome | ClinVar Total (`P`/`LP`/`VUS`) |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `DNMT1` | `Epigenetic_Machinery` | `P26358` (1616) | `AF-P26358-F1` (v6) | 77.81 | 20.7% | 18.6 A | 1 | 0.164 | 2 | 7 | 1811 (14/9/707) |
| `DNMT3B` | `Epigenetic_Machinery` | `Q9UBC3` (853) | `AF-Q9UBC3-F1` (v6) | 72.56 | 32.1% | 21.49 A | 1 | 0.405 | 0 | 5 | 998 (46/25/321) |
| `TET1` | `Epigenetic_Machinery` | `Q8NFU7` (2136) | `AF-Q8NFU7-F1` (v6) | 46.47 | 71.9% | 26.86 A | 1 | 0.139 | 0 | 1 | 298 (15/1/215) |
| `TET3` | `Epigenetic_Machinery` | `O43151` (1795) | `AF-O43151-F1` (v6) | 51.88 | 64.7% | 26.62 A | 1 | 0.197 | 0 | 2 | 640 (29/49/409) |
| `SETD2` | `Epigenetic_Machinery` | `Q9BYW2` (2564) | `AF-Q9BYW2-F1` (v6) | 43.34 | 77.7% | 27.01 A | 1 | 0.173 | 0 | N/A | 1693 (56/37/859) |
| `EZH2` | `Epigenetic_Machinery` | `Q15910` (746) | `AF-Q15910-F1` (v6) | 76.25 | 20.6% | 17.67 A | 1 | 0.271 | 3 | 10 | 846 (78/39/275) |
| `SUZ12` | `Epigenetic_Machinery` | `Q15022` (739) | `AF-Q15022-F1` (v6) | 71.00 | 30.9% | 21.23 A | 1 | 0.292 | 0 | 11 | 306 (64/28/133) |
| `EED` | `Epigenetic_Machinery` | `O75530` (441) | `AF-O75530-F1` (v6) | 86.50 | 17.0% | 10.48 A | 1 | 0.257 | 0 | 10 | 226 (27/12/90) |
| `UHRF1` | `Epigenetic_Machinery` | `Q96T88` (793) | `AF-Q96T88-F1` (v6) | 79.75 | 14.2% | 22.48 A | 1 | 0.163 | 0 | 2 | 100 (9/2/63) |
| `IDH1` | `Epigenetic_Machinery` | `O75874` (414) | `AF-O75874-F1` (v6) | 95.88 | 0.0% | 4.68 A | 1.27e-08 | 0.957 | 8 | 5 | 524 (29/4/285) |
| `IDH2` | `Epigenetic_Machinery` | `P48735` (452) | `AF-P48735-F1` (v6) | 91.88 | 7.5% | 7.89 A | 0.923 | 0.528 | 4 | 4 | 360 (39/11/157) |
| `KDM6A` | `Epigenetic_Machinery` | `O15550` (1401) | `AF-O15550-F1` (v6) | 69.88 | 35.0% | 23.85 A | 1 | 0.155 | 0 | 7 | 1840 (274/80/637) |
| `BRCA1` | `Germline_TSG` | `P38398` (1863) | `AF-P38398-F1` (v6) | 41.59 | 80.4% | 27.59 A | 5.52e-38 | 0.928 | 0 | 28 | 16172 (4398/582/2651) |
| `BRCA2` | `Germline_TSG` | `P51587` (3418) | **HTTP_404_ABSENT** | N/A | UniProt:3.0% | N/A | 3.32e-49 | 0.824 | 0 | 14 | 22230 (5647/806/4423) |
| `PALB2` | `Germline_TSG` | `Q86YC2` (1186) | `AF-Q86YC2-F1` (v6) | 53.81 | 62.0% | 26.48 A | 1.95e-21 | 0.918 | 0 | 10 | 6990 (1429/472/2840) |
| `ATM` | `Germline_TSG` | `Q13315` (3056) | **HTTP_404_ABSENT** | N/A | UniProt:0.0% | N/A | 2.93e-81 | 0.875 | 0 | 28 | 19975 (3432/1431/8478) |
| `CHEK2` | `Germline_TSG` | `O96017` (543) | `AF-O96017-F1` (v6) | 76.19 | 23.9% | 19.47 A | 3.14e-25 | 1.252 | 2 | 8 | 4837 (954/414/2149) |
| `MLH1` | `Germline_TSG` | `P40692` (756) | `AF-P40692-F1` (v6) | 77.31 | 20.2% | 21.51 A | 0.482 | 0.528 | 0 | 7 | 6559 (1765/526/2210) |
| `MSH2` | `Germline_TSG` | `P43246` (934) | `AF-P43246-F1` (v6) | 85.31 | 4.5% | 14.09 A | 0.000295 | 0.593 | 0 | 7 | 8678 (2178/517/2367) |
| `MSH6` | `Germline_TSG` | `P52701` (1360) | `AF-P52701-F1` (v6) | 77.06 | 18.8% | 18.31 A | 1.72e-20 | 0.855 | 0 | 4 | 10941 (2168/576/4604) |
| `PMS2` | `Germline_TSG` | `P54278` (862) | `AF-P54278-F1` (v6) | 71.00 | 29.9% | 22.99 A | 2.76e-18 | 0.937 | 0 | 6 | 6343 (991/351/2816) |
| `CDKN2A` | `Germline_TSG` | `P42771` (156) | `AF-P42771-F1` (v6) | 76.31 | 12.8% | 12.05 A | 0.768 | 0.696 | 0 | 10 | 1772 (223/84/741) |
| `VHL` | `Germline_TSG` | `P40337` (213) | `AF-P40337-F1` (v6) | 84.44 | 13.1% | 14.04 A | 0.0325 | 0.885 | 0 | 7 | 2291 (447/164/867) |
| `PTEN` | `Germline_TSG` | `P60484` (403) | `AF-P60484-F1` (v6) | 83.00 | 17.1% | 10.72 A | 0.338 | 0.597 | 0 | 12 | 4324 (1097/474/1656) |
| `DPYD` | `Pharmacogene` | `Q12882` (1025) | `AF-Q12882-F1` (v6) | 96.12 | 0.4% | 4.97 A | 5.14e-35 | 1.100 | 2 | 1 | 768 (50/145/321) |
| `UGT1A1` | `Pharmacogene` | `P22309` (533) | `AF-P22309-F1` (v6) | 91.00 | 2.3% | 7.67 A | 7.29e-10 | 1.087 | 0 | 5 | 512 (97/49/240) |
| `TPMT` | `Pharmacogene` | `P51580` (245) | `AF-P51580-F1` (v6) | 94.94 | 2.9% | 4.15 A | 0.00335 | 0.781 | 0 | 3 | 76 (15/0/22) |
| `NUDT15` | `Pharmacogene` | `Q9NV35` (164) | `AF-Q9NV35-F1` (v6) | 92.75 | 2.4% | 6.21 A | 3.27e-05 | 1.287 | 0 | 2 | 99 (65/2/21) |
| `CYP2D6` | `Pharmacogene` | `P10635` (497) | `AF-P10635-F1` (v6) | 94.44 | 0.2% | 4.49 A | 2.32e-20 | 1.481 | 0 | 6 | 393 (27/1/63) |
| `CYP2C19` | `Pharmacogene` | `P33261` (490) | `AF-P33261-F1` (v6) | 94.19 | 0.0% | 5.79 A | 9.95e-27 | 1.794 | 0 | 5 | 709 (19/1/55) |

> [!WARNING] **Large-Protein >2,700 aa AFDB v6 Absence (`BRCA2` & `ATM`) & Intrinsic Disorder (`BRCA1`, `SETD2`, `TET1`, `TET3`, `PALB2`):**
> `BRCA2` (`P51587`, `3,418 aa`) and `ATM` (`Q13315`, `3,056 aa`) both exceed the 2,700 aa AlphaFold DB v6 monomer ceiling and returned HTTP 404 (logged transparently as upstream absences). Five retrieved AFDB v6 proteins exceed `60%` Very Low (`<50`) pLDDT disorder: **`BRCA1`** (`80.4%`, global `41.59`, PAE `27.59 A`), **`SETD2`** (`77.7%`, global `43.34`, PAE `27.01 A`), **`TET1`** (`71.9%`, global `46.47`, PAE `26.86 A`), **`TET3`** (`64.7%`, global `51.88`, PAE `26.62 A`), and **`PALB2`** (`62.0%`, global `53.81`, PAE `26.48 A`). Do NOT apply whole-protein rigid docking or global structural folding comparisons to these disordered proteins; restrict analyses to ordered domains (e.g., `BRCA1` RING/BRCT, `SETD2` SET/SRI, `TET1`/`TET3` dioxygenase cores).

### Table 2 — GRCh38-Verified Canonical Variants, AFDB v6 CA pLDDT, gnomAD Cross-Ancestry Allele Frequencies & AlphaGenome Atlas Links

*(Live AlphaGenome AVI API status: `BLOCKED_ACCESS` because `ALPHAGENOME_API_KEY` is unset; zero AVI scores invented. All 9 GRCh38 `+`-strand reference bases were verified live via Ensembl REST `sequence/region/human`.)*

| Gene / Variant | rsID | Verified GRCh38 VCF (`+` strand) | CA pLDDT | NFE | AFR | EAS | SAS | AMR | Deep-Link |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `IDH1` R132H | `rs121913500` | `chr2:208248388:C>T` | 96.56 | 0.003% | — | — | — | — | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr2:208248388:C%3ET&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `IDH2` R140Q | `rs121913502` | `chr15:90088702:C>T` | 89.56 | 0.010% | 0.002% | 0.019% | — | — | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr15:90088702:C%3ET&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `EZH2` Y646N | `rs267601395` | `chr7:148811636:A>T` | 95.38 | — | — | — | — | — | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr7:148811636:A%3ET&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `CHEK2` 1100delC | `rs555607708` | `chr22:28695869:G>-` | N/A | 0.216% | 0.026% | — | — | — | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr22:28695869:G%3E-&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `DPYD` c.1905+1G>A (*2A) | `rs3918290` | `chr1:97450058:C>T` | N/A | 0.500% | 0.058% | — | 0.290% | 0.170% | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr1:97450058:C%3ET&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `DPYD` D949V | `rs67376798` | `chr1:97082391:T>A` | 97.25 | 0.605% | 0.118% | — | 0.062% | 0.170% | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr1:97082391:T%3EA&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `NUDT15` R139C (*3) | `rs116855232` | `chr13:48045719:C>T` | 96.06 | 0.293% | 0.091% | 10.130% | 7.081% | 3.574% | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr13:48045719:C%3ET&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `TPMT` Y240C (*3C) | `rs1142345` | `chr6:18130687:T>C` | 98.75 | 4.227% | 5.503% | 1.369% | 1.885% | 5.051% | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr6:18130687:T%3EC&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |
| `CYP2C19` c.681G>A (*2) | `rs4244285` | `chr10:94781859:G>A` | N/A | 14.800% | 17.710% | 31.190% | 33.220% | 13.010% | [AlphaGenome Atlas](https://deepmind.google.com/science/alphagenome/atlas?q=chr10:94781859:G%3EA&m=variant&lItems=avi,section:RNA_SEQ,section:SPLICE_JUNCTIONS,section:DNASE,section:CHIP_TF) |

### Table 3 — PGS Catalog Live Multi-Ancestry Cancer PRS Benchmarks (`l1_polygenic_score_input`)

| PGS ID | Trait | Variants | Primary Pub | Total Evals | European Eval | African Eval | East Asian Eval |
|---|---|---:|---|---:|---|---|---|
| `PGS000004` | Breast cancer | 313 | PMID:30554720 | 113 | `PPM000004` (n=29,751: AUROC=0.63, OR=1.61) | `PPM020279` (n=10,717: AUROC=0.579) | `PPM018546` (n=8,001: C-index=0.582) |
| `PGS000662` | Prostate cancer | 269 | PMID:33398198 | 40 | `PPM001365` (n=199,969: AUROC=0.833) | `PPM001366` (n=2,633: AUROC=0.679) | `PPM018702` (n=308: AUROC=0.72) |
| `PGS000055` | Colorectal cancer | 76 | PMID:29917119 | 3 | none retrieved | none retrieved | `PPM018698` (n=332: AUROC=0.65) |
| `PGS000070` | Lung cancer | 19 | PMID:31326317 | 8 | `PPM020283` (n=1,202: AUROC=0.726) | none retrieved | `PPM015575` (n=19,546: OR=2.36) |
| `PGS000079` | Melanoma | 24 | PMID:33579919 | 3 | `PPM000199` (n=417,136: OR=1.44) | none retrieved | none retrieved |

## Provenance table (`source | where | value | access | [V]/[M]`)

| Source ID | Where (Endpoint) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| UniProtKB REST API | `rest.uniprot.org/uniprotkb/search` (`reviewed:true AND organism_id:9606`) | 30 canonical human accessions, sequence lengths, UniProt annotated disorder %, AFDB cross-refs | Python `urllib` (`timeout=20`, rate-limited) | `[V]` from_figure=no |
| DeepMind AlphaFold DB v6 | `alphafold.ebi.ac.uk/api/prediction/{acc}` + mmCIF `_atom_site.B_iso_or_equiv` + PAE JSON | Full AFDB v6 pLDDT fractions, PAE mean/`<5A` % for 28/30 proteins; CA pLDDT at catalytic/hotspot sites (`89.56`–`98.75`); verified HTTP 404 absence for `BRCA2` & `ATM` | Python `urllib` (`timeout=35`, downloads in external scratch dir) | `[V]` from_figure=no |
| gnomAD v4 GraphQL (`GRCh38`) | `gnomad.broadinstitute.org/api` (`gene.gnomad_constraint`, 6 batches of 5) | `pLI`, `oe_lof`, `oe_lof_upper` (`LOEUF`), `obs_lof`/`exp_lof`, `oe_mis`, `mis_z`, `flags` for all 30 genes | Python `urllib` (`timeout=30`, `1.5s` sleep) | `[V]` from_figure=no |
| Ensembl GRCh38 REST API | `lookup/symbol`, `variation/human/{rsid}?pops=1`, `sequence/region/human`, `vep/human/hgvs` | 30 `ENSG` IDs; exact `+`-strand GRCh38 ref/alt & gnomADg cross-ancestry AFs for 9 canonical variants | Python `urllib` (`timeout=20`, rate-limited) | `[V]` from_figure=no |
| Open Targets Platform v4 | `api.platform.opentargets.org/api/v4/graphql` | Top disease & cancer scores, tractability buckets, clinical candidate counts, safety liabilities for 30 genes | Python `urllib` (`timeout=25`) | `[V]` from_figure=no |
| Reactome v98 | `reactome.org/ContentService` (`database/version`, `mapping/UniProt/{acc}/pathways`) | DB version `98`; per-gene human pathway counts (`1` to `28`; `SETD2` transient `None` logged) | Python `urllib` (`timeout=20`) | `[V]` from_figure=no |
| NCBI ClinVar E-utilities | `eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar` | Per-gene Total / Pathogenic / Likely pathogenic / VUS counts (`TPMT` `76` to `BRCA2` `22,230`) | Python `urllib` (`timeout=20`, `0.38s` sleep) | `[V]` from_figure=no |
| PGS Catalog REST API | `pgscatalog.org/rest/score/{id}`, `performance/search?pgs_id={id}&limit=100`, `score/search?trait_id=EFO_0000756` | 5 cancer PRS scores (`PGS000004`, `PGS000662`, `PGS000055`, `PGS000070`, `PGS000079`) and ancestry-stratified `PPM` evaluations | Python `urllib` (`timeout=35`) | `[V]` from_figure=no |
| AlphaGenome Atlas | Verified URL synthesis (`alphagenome_atlas_url`) | 8 clickable GRCh38 SNV deep-links (`CHEK2` 1100delC is an indel; live AVI API `BLOCKED_ACCESS` without key) | URL synthesis only; zero AVI scores invented | `[V]` URLs / `BLOCKED_ACCESS` API |

## Search record
All live queries ran on `2026-12-02` with polite rate-limiting, zero paywall/login/anti-bot bypasses, and transparent error logging:
1. **AlphaFold DB v6 retry & coverage audit:** On pass 1, `CYP2D6` (`P10635`, `497 aa`) and `BRCA2` (`P51587`, `3,418 aa`) hit transient HTTP 500; on pass 2 retry, `CYP2D6` succeeded cleanly (`HTTP 200`, `AF-P10635-F1` v6), whereas `BRCA2` and `ATM` (`Q13315`, `3,056 aa`) both confirmed `HTTP 404` (>2,700 aa ceiling).
2. **Ensembl live verification caught two memory-candidate traps before commitment:** (a) Initial test of `PGS000066` returned **Triglycerides (TG)** instead of Melanoma — immediately replaced via live `/rest/score/search?trait_id=EFO_0000756` with `PGS000079` (Melanoma, `24` variants, `PMID:33579919`); (b) initial candidate `rs121913469` failed our live Ensembl GRCh38 reference-base check (`ref=T`) and Ensembl VEP revealed it is `ERBB2` L755P on chr17 — immediately replaced via live VEP `NP_004447.2:p.Tyr646Asn` with **`rs267601395`** (`chr7:148811636:A>T`, Ensembl sequence verified `ref=A`).
3. **`BLOCKED_ACCESS` / misses:** Live AlphaGenome AVI scoring requires `ALPHAGENOME_API_KEY` (`BLOCKED_ACCESS`); `SETD2` Reactome UniProt mapping returned a transient non-200 (`null` preserved honestly rather than imputed).

## Opposite findings
Counter-evidence, structural caveats, and ancestry/constraint paradoxes retrieved with equal effort:
1. **The Post-Reproductive Germline Constraint Paradox (`l1_germline_susceptibility`):** In gnomAD v4, **10 of 12 Epigenetic Machinery proteins** exhibit extreme germline LoF intolerance (`pLI >= 0.9999`, `LOEUF 0.139–0.405`: `DNMT1`, `DNMT3B`, `TET1`, `TET3`, `SETD2`, `EZH2`, `SUZ12`, `EED`, `UHRF1`, `KDM6A`), reflecting embryonic/developmental lethality. By stark contrast, **0 of 12 canonical adult-onset Germline Cancer TSGs** have `pLI > 0.90` (`BRCA1` `pLI=5.5e-38, LOEUF=0.928`; `BRCA2` `pLI=3.3e-49, LOEUF=0.824`; `PALB2` `LOEUF=0.918`; `ATM` `pLI=2.9e-81, LOEUF=0.875`; `CHEK2` `LOEUF=1.252`; `MSH2` `LOEUF=0.593`; `MSH6` `LOEUF=0.855`; `PMS2` `LOEUF=0.937`; `VHL` `LOEUF=0.885`; `PTEN` `LOEUF=0.597`). Because hereditary adult cancers manifest predominantly after peak reproductive age, none of these 12 genes passes a `pLI > 0.90` filter (`0/12`), so a `pLI` filter alone would not flag them as a prior for adult cancer predisposition genes.
2. **Severe Cross-Ancestry Portability Decay & Evaluation Skew in PGS Catalog (`l1_polygenic_score_input`):**
   - For **`PGS000004`** (Breast cancer 313-SNP, `113` evaluations), `77/113` evaluations are European (`PPM000004`: `AUROC 0.63`, `OR 1.61`), whereas African ancestry evaluations drop sharply (`PPM005171`: `AUROC 0.55`, `OR 1.26`; `PPM002000`: `AUROC 0.571`, `OR 1.27`; `PPM020279`: `AUROC 0.579`) and Hispanic evaluations drop to `AUROC 0.55` (`OR 1.30`, `PPM005174`).
   - For **`PGS000662`** (Prostate cancer 269-SNP multi-ancestry, `40` evaluations), European `AUROC 0.833` (`PPM001365`) contrasts with African `AUROC 0.579–0.679` (`PPM015482`, `PPM001366`).
   - For **`PGS000079`** (Melanoma), `3/3` evaluations are European-only (zero non-European validation data); for **`PGS000055`** (Colorectal), only `3` total evaluations exist (`1` East Asian). This is consistent with the concern behind `layers/POLICY.md` Rule 4, which forbids any universal uncalibrated PRS transfer into `L5_risk_estimation`.
3. **Extreme Ancestry Divergence in Oncology Pharmacogene Allele Frequencies (`l1_pharmacogenomic_modifiers`):** All 6 pharmacogenes are structurally well-ordered (`pLDDT 91.0–96.1`, `<3%` disorder) and LoF-tolerant (`LOEUF 0.78–1.79`), yet canonical reduced-function alleles differ by **1–2 orders of magnitude across populations**: `NUDT15 R139C (*3)` (`rs116855232`, CA pLDDT `96.06`) reaches `10.13%` in East Asian and `7.08%` in South Asian genomes vs `0.293%` in Non-Finnish European (`34.6x` lower) and `0.092%` in African (`110x` lower); conversely, `DPYD *2A` (`rs3918290`) reaches `2.43%` in Finnish vs `0.058%` in African (`42x` lower) and `0%` reported in EAS; `TPMT *3C` (`rs1142345`, CA pLDDT `98.75`) is `5.50%` in African vs `1.37%` in East Asian. Any European-only pharmacogenomic panel misses dominant alleles in Asian and African populations.
4. **Chromatin-Machinery Structural & Druggability Asymmetry:** While `IDH1` (`95.88`, `8` clinical candidates), `IDH2` (`91.88`, `4`), and `EZH2` (`76.25`, `3`) are ordered enzymes with clinical candidates, the H3K36me3 writer tested in SocrateAI (`SETD2`, `77.7%` disordered) and DNA demethylases (`TET1` `71.9%`, `TET3` `64.7%`) are predominantly disordered with `0` clinical candidates — matching D1's finding for `TET2` and `ASXL1`.
5. **ClinVar VUS burden in germline TSGs depends on how VUS is counted:** Table 1 counts a record as VUS only when ClinVar's aggregate classification is `clinsig vus` (`BRCA1` `2,651`, `BRCA2` `4,423`, `ATM` `8,478`, `MSH6` `4,604`). Counting every record whose clinical significance includes 'uncertain significance' (`GENE[gene] AND "uncertain significance"[clinical significance]`, E-utilities esearch re-run `2026-12-02`) gives `BRCA1` `8,038`, `BRCA2` `13,638`, `ATM` `12,265`, `MSH6` `7,288`. Pathogenic counts are `4,398`, `5,647`, `3,432`, `2,168`. So under the Table 1 definition VUS are fewer than pathogenic in `BRCA1` and `BRCA2` and more in `ATM` and `MSH6`; under the broad definition VUS exceed pathogenic in all four. Totals: `BRCA1` `16,172`, `BRCA2` `22,230`, `ATM` `19,975`, `MSH6` `10,941`. The earlier wording ('outnumber pathogenic assertions by large margins', 'ATM 10,000+ VUS') held only under the broad definition and is withdrawn as a general statement.

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Next integration steps for the main session:** (1) Populate `layers/L1_general_biology` `PRIOR` references for `l1_germline_susceptibility`, `l1_polygenic_score_input`, and `l1_pharmacogenomic_modifiers` using the verified `[V]` identifiers above (with explicit post-reproductive constraint & cross-ancestry portability caveats); (2) pair `DNMT3B`/`SETD2`/`EZH2`/`SUZ12`/`EED` structural domain maps with `MODEL-H.md` and `F4` (`AdultPolycombLock`) priors; (3) once `ALPHAGENOME_API_KEY` is provisioned, append quantitative AVI scores for all verified GRCh38 SNVs across Streams D1 and D4.

## Corrections after review (2026-12-02)
- Line 'fails completely (0/12 sensitivity)' reworded to the plain count (0 of 12 genes with `pLI > 0.90`); no judgement on sensitivity.
- 'directly proves why POLICY Rule 4...' reworded to 'consistent with the concern behind Rule 4'.
- Opposite finding 5 rewritten: the VUS statement now states both definitions and the exact counts. Cause of the first review mismatch: the original text used the broad definition while Table 1 uses the `clinsig vus` property (a three-fold difference for `BRCA1`). Both were re-queried live on 2026-12-02; P, LP and totals match Table 1 exactly.
