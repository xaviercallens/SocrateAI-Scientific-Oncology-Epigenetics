Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, live institutional MCP tool provenance, empirical genomics cross-validation, search record, and opposing findings for Stream D6 (`results/ext_d6_mcp_disprot_intact_cbioportal.json`).
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Zero clinical guidance, zero NHANES data, zero model fits, zero verdicts.

# Hand-Back Facts: Stream D6 (Live Institutional MCP `IntAct`/`DisProt` & `OLS4` + `cBioPortal` `MSK-MET 2021` Cross-Validation of DeepMind AlphaFold DB v6 & L1 Drivers)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D6 is `blind: no` (live institutional MCP & empirical repository cross-validation extending D1 and D4). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `results/ext_d1_deepmind_driver_biology.json` (15 D1 somatic drivers UniProt IDs & AFDB v6 `<50` pLDDT)
2. `sim/ext_pr_check.py` and `program/PARALLEL-SESSION-PROTOCOL.md`
3. `origin/ext/owner-pinned-biomed-mcp-config:.agents/plugins/socrateai-biomed-mcp/mcp_config.json` (read-only via `git show` for exact institutional MCP URLs)

Zero existing repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d6_mcp_disprot_intact_cbioportal.json` — Live `[V]` dataset combining: (i) experimental **DisProt** disorder cross-validation across all **45 SocrateAI proteins** (15 D1 + 30 D4; `18/45` curated experimental DisProt matches); (ii) **EMBL-EBI IntAct/DisProt MCP** (`25` live tools) physical PPI counts, curated complexes, and `feature_disorder_overlap` across 18 hubs; (iii) **EMBL-EBI OLS4 MCP** (`12` live tools) CURIE grounding; and (iv) **cBioPortal Public REST API** empirical somatic mutation frequencies across **`25,775` sequenced tumors** in `MSK-MET 2021` (`PMID:35120664`, `41,045` live mutation calls across 16 key genes).
- `results/ext_d6_mcp_disprot_intact_cbioportal_facts.md` — This hand-back report.

## Master Cross-Validation Tables (`[V]` live `2026-12-02`)

### Table 1 — AlphaFold DB v6 Predicted Disorder (`<50` pLDDT) vs Experimental DisProt Ground Truth (`18/45` Curated Matches)

| Gene | Stream | UniProt | DisProt ID | AFDB v6 `<50` | DisProt Experimental | Diff (AFDB − DisProt) | DisProt Regions |
|---|---|---|---|---:|---:|---:|---:|
| `DNMT3A` | D1 | `Q9Y6K1` | `DP03946` | 32.0% | 3.8% | +28.2% | 5 |
| `SF3B1` | D1 | `O75533` | `DP01863` | 24.0% | 35.4% | -11.4% | 3 |
| `TP53` | D1 | `P04637` | `DP00086` | 29.8% | 37.7% | -7.9% | 63 |
| `NOTCH1` | D1 | `P46531` | `DP01104` | 26.6% | 5.1% | +21.5% | 2 |
| `KRAS` | D1 | `P01116` | `DP03860` | 2.1% | 18.0% | -15.9% | 4 |
| `APC` | D1 | `P25054` | `DP00519` | ABSENT (>2700aa) | 20.5% | N/A | 22 |
| `ARID1A` | D1 | `O14497` | `DP04139` | 73.9% | 65.8% | +8.1% | 2 |
| `EZH2` | D4 | `Q15910` | `DP01817` | 20.6% | 24.9% | -4.3% | 14 |
| `SUZ12` | D4 | `Q15022` | `DP04258` | 30.9% | 36.5% | -5.6% | 12 |
| `UHRF1` | D4 | `Q96T88` | `DP01651` | 14.2% | 9.8% | +4.4% | 7 |
| `KDM6A` | D4 | `O15550` | `DP03627` | 35.0% | 2.1% | +32.9% | 2 |
| `BRCA1` | D4 | `P38398` | `DP00238` | 80.4% | 83.2% | -2.8% | 17 |
| `BRCA2` | D4 | `P51587` | `DP01869` | ABSENT (>2700aa) | 6.9% | N/A | 1 |
| `PALB2` | D4 | `Q86YC2` | `DP04326` | 62.0% | 16.4% | +45.6% | 14 |
| `CHEK2` | D4 | `O96017` | `DP01797` | 23.9% | 28.7% | -4.8% | 10 |
| `MLH1` | D4 | `P40692` | `DP03062` | 20.2% | 4.1% | +16.1% | 2 |
| `VHL` | D4 | `P40337` | `DP00287` | 13.1% | 100.0% | -86.9% | 54 |
| `PTEN` | D4 | `P60484` | `DP03296` | 17.1% | 18.6% | -1.5% | 10 |

### Table 2 — EMBL-EBI IntAct/DisProt MCP Live Physical PPI Hubs, Complexes & `feature_disorder_overlap`

| Gene | UniProt | IntAct Interactions (MI >= 0.45, broad) | Complexes | Sample Curated Complexes | MCP `feature_disorder_overlap` |
|---|---|---:|---:|---|---|
| `DNMT3A` | `Q9Y6K1` | 92 | 5 | CRL4-DCAF8 E3 ubiquitin ligase complex, CUL4B variant,  | — |
| `DNMT3B` | `Q9UBC3` | 62 | 5 | DNA (cytosine-5)-methyltransferase 3B complex, TCL1A:DN | — |
| `DNMT1` | `P26358` | 129 | 5 | HMGB3:EDF1:PLEK:HMGB1:EIF4B:DNMT1:HMGB2:MAP4:CALD1:FAM5 | not in DisProt |
| `TET2` | `Q6N021` | 50 | 5 | OGT:TET2:THAP6:THAP11:HCFC1R1, OGT:TET2:THAP6:THAP11:HC | — |
| `SETD2` | `Q9BYW2` | 28 | 5 | SAP18:NKTR:RNPS1:RSBN1L:SETD2:NFKBIL1:GPATCH8:ACIN1, C1 | — |
| `EZH2` | `Q15910` | 272 | 5 | Polycomb repressive complex 2.1, EZH2-RBBP7-PCL1-PALI1  | 0/0 overlap (0 fully dis.) |
| `SUZ12` | `Q15022` | 179 | 5 | Polycomb repressive complex 2.1, EZH1-RBBP7-PCL1-PALI1  | — |
| `EED` | `O75530` | 196 | 5 | Polycomb repressive complex 2.1, EZH1-RBBP7-PCL1-PALI1  | — |
| `UHRF1` | `Q96T88` | 50 | 4 | ZNF622:UHRF1, EIF1AY:EIF1AX:ZNF622:UHRF1 | — |
| `ASXL1` | `Q8IXJ9` | 38 | 4 | PR-DUB complex, ASXL2:ASXL1:KDM1B:BAP1 | — |
| `TP53` | `P04637` | 1482 | 5 | SAGA complex, KAT2A variant, SAGA complex, KAT2B varian | 8/11 overlap (4 fully dis.) |
| `NOTCH1` | `P46531` | 157 | 5 | CSL-NOTCH1-MAML transcriptional activation complex, CCN | 20/20 overlap (2 fully dis.) |
| `KRAS` | `P01116` | 103 | 5 | SHOC2-KRAS-PPP1CA complex, GTPase KRAS - Son of sevenle | — |
| `BRCA1` | `P38398` | 311 | 5 | BRCA1-A complex, BRCA1-B complex | 9/21 overlap (0 fully dis.) |
| `BRCA2` | `P51587` | 230 | 5 | BRCA1-PALB2-BRCA2 homologous recombination DNA repair c | — |
| `PALB2` | `Q86YC2` | 110 | 5 | BRCA1-PALB2-BRCA2 homologous recombination DNA repair c | — |
| `ATM` | `Q13315` | 119 | 5 | MRN double-strand break repair complex, BRCA1-PALB2-BRC | — |
| `ARID1A` | `O14497` | 153 | 5 | SWI/SNF ATP-dependent chromatin remodeling complex, ACT | — |

### Table 3 — cBioPortal `MSK-MET 2021` (`25,775` Sequenced Tumors, `PMID:35120664`) Live Empirical Somatic Frequencies

| Gene | Entrez ID | Mutated Sample Frequency | Mutated / Sequenced Samples | Total Mutation Calls |
|---|---:|---:|---:|---:|
| `TP53` | 7157 | **48.30%** | 12,450 / 25,775 | 13,367 |
| `KRAS` | 3845 | **21.13%** | 5,446 / 25,775 | 5,523 |
| `APC` | 324 | **14.13%** | 3,643 / 25,775 | 5,441 |
| `PIK3CA` | 5290 | **13.89%** | 3,581 / 25,775 | 4,163 |
| `ARID1A` | 8289 | **9.82%** | 2,530 / 25,775 | 3,205 |
| `FAT1` | 2195 | **5.74%** | 1,480 / 25,775 | 2,032 |
| `SETD2` | 29072 | **4.05%** | 1,043 / 25,775 | 1,259 |
| `BRCA2` | 675 | **3.99%** | 1,028 / 25,775 | 1,340 |
| `NOTCH1` | 4851 | **3.97%** | 1,024 / 25,775 | 1,286 |
| `TET2` | 54790 | **2.49%** | 643 / 25,775 | 751 |
| `ASXL1` | 171023 | **2.49%** | 641 / 25,775 | 723 |
| `BRCA1` | 672 | **2.34%** | 602 / 25,775 | 695 |
| `DNMT3A` | 1788 | **1.77%** | 457 / 25,775 | 493 |
| `IDH1` | 3417 | **1.23%** | 317 / 25,775 | 323 |
| `EZH2` | 2146 | **0.99%** | 255 / 25,775 | 288 |
| `IDH2` | 3418 | **0.59%** | 152 / 25,775 | 156 |

### Table 4 — EMBL-EBI OLS4 MCP Live Ontology Grounding (`searchClasses`)

| Query Term | Top Canonical CURIE | Label | Ontology |
|---|---|---|---|
| `polygenic risk score` | `EFO:0030082` | polygenic risk score | `efo` |
| `pharmacogenomics` | `SNOMED:1255984008` | Pharmacogenomics (qualifier value) | `snomed` |
| `somatic mutation` | `SNOMED:124975008` | Somatic mutation (finding) | `snomed` |
| `DNA methylation` | `mesh:D019175` | DNA Methylation | `mesh` |
| `clonal hematopoiesis` | `mesh:D000082182` | Clonal Hematopoiesis | `mesh` |
| `intrinsically disordered` | `OBA:2044880` | amount of major intrinsically disordered Notch2-binding receptor 1 in blood serum | `oba` |

## Provenance table (`source | where | value | access | [V]/[M]`)

| Source ID | Where (Endpoint / Tool) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| EMBL-EBI IntAct/DisProt MCP | `https://www.ebi.ac.uk/intact/mcp` (`initialize`, `tools/list`, `intact_interactions`, `intact_complex`, `feature_disorder_overlap`) | `25` live tools; broad MI>=0.45 PPI counts & complexes for 18 hubs; `feature_disorder_overlap` for `TP53` (`8/11`), `BRCA1` (`9/21`), `NOTCH1` (`20/20`), `APC` (`10/12`), `EZH2` (`0/0`), `DNMT1` (absent) | Streamable-HTTP JSON-RPC 2.0 MCP (`2026-12-02`) | `[V]` from_figure=no |
| EMBL-EBI OLS4 MCP | `https://www.ebi.ac.uk/ols4/api/mcp` (`initialize`, `tools/list`, `searchClasses`) | `12` live tools; grounded CURIEs `EFO:0030082`, `SNOMED:1255984008`/`NCIT:C20050`, `SNOMED:124975008`, `mesh:D019175`, `mesh:D000082182` | Streamable-HTTP JSON-RPC 2.0 MCP (`2026-12-02`) | `[V]` from_figure=no |
| DisProt REST API | `https://disprot.org/api/{acc}` (all 45 D1+D4 accessions) | `18/45` experimental DisProt entries (`DP00086`..`DP04326`), `27/45` HTTP 404 (not curated) | Python `urllib` (`HTTP 200`/`404`) | `[V]` from_figure=no |
| cBioPortal Public REST API | `cbioportal.org/api/studies/{id}` & `molecular-profiles/msk_met_2021_mutations/mutations/fetch` | Study counts (`msk_met_2021` `25,775`, `msk_impact_2017` `10,945`, `luad_tcga` `566`, `coadread_tcga` `594`) + `41,045` live somatic calls across 16 genes | Python `urllib` (`HTTP 200`) | `[V]` from_figure=no |

## Search record
All live MCP and REST calls ran on `2026-12-02` with explicit `User-Agent` and zero authentication bypasses:
1. Initial pass 1 against `embl-ebi-intact` MCP passed `query` instead of the exact schema field `accession`, and `ols4` passed `size` instead of `pageSize` (and omitted `text/event-stream` in `Accept` on a helper probe). Inspecting live `tools/list` JSON schemas fixed both cleanly (`100%` HTTP 200 on pass 2).
2. `CIViC` GET probe returned HTTP 404 (GraphQL requires POST; deferred cleanly to next wave).
3. `27/45` SocrateAI proteins returned HTTP 404 on DisProt (transparently logged as uncurated in DisProt rather than imputed as ordered).
4. IntAct MCP explicitly flagged `count_scope_note`: default `match="broad"` includes isoforms and free-text records (a superset of strict `id:` portal queries); preserved verbatim in JSON.

## Opposite findings
Major empirical counter-evidence and biophysical traps revealed by cross-validating DeepMind predictions against institutional MCP & clinical-sequencing repositories:
1. **The Conditional-Folding Hallucination Trap (`VHL`: AFDB `13.1%` vs DisProt `100.0%`, diff `-86.9%`):** AlphaFold DB v6 predicts `VHL` (`P40337`) as a highly ordered monomer (`pLDDT 84.44`, only `13.1%` `<50`), yet experimental DisProt (`DP00287`, `54` curated regions) documents `100.0%` monomer disorder! Because VHL is an obligate folding-upon-binding protein that only adopts its rigid structure inside the Elongin B/C complex (`VCB`), AlphaFold DB v6 implicitly hallucinates the holo-bound conformation from PDB complex templates. Conversely, `KRAS` (`AFDB 2.1%` vs `DisProt 18.0%`, diff `-15.9%`) has experimentally flexible switch loops despite high pLDDT.
2. **DisProt Curation Incompleteness & Reverse Discordance:** While `BRCA1` (`80.4%` vs `83.2%`), `EZH2` (`20.6%` vs `24.9%`), `SUZ12` (`30.9%` vs `36.5%`), `PTEN` (`17.1%` vs `18.6%`), and `CHEK2` (`23.9%` vs `28.7%`) agree within `~5%`, DisProt misses `27/45` SocrateAI proteins entirely — including massively AFDB-disordered chromatin drivers (`ASXL1` `81.5%`, `SETD2` `77.7%`, `TET2` `73.6%`, `TET1` `71.9%`, `TET3` `64.7%`) — and under-annotates partially studied proteins (`PALB2` `62.0%` vs `16.4%`; `KDM6A` `35.0%` vs `2.1%`). Neither AlphaFold pLDDT nor DisProt is a standalone ground truth.
3. **Disordered Regions Are Functional PPI Hubs, Not Inert Linkers (`feature_disorder_overlap` MCP):** Live IntAct/DisProt MCP overlap proves that **`20/20` (`100%`)** of scanned IntAct binding features in `NOTCH1`, **`10/12` (`83%`)** in `APC`, **`8/11` (`73%`)** in `TP53`, and **`9/21` (`43%`)** in `BRCA1` directly overlap experimentally disordered regions. Filtering out low-pLDDT segments discards core tumor-suppressor interaction interfaces.
4. **Normal-Tissue Selection vs Metastatic Tumor Frequency Inversion (`MSK-MET 2021`):** Although `NOTCH1` dominates normal esophageal epithelial clones (`12–80%` of cells, `wnon=575.82` in merged C3), across `25,775` advanced solid tumors in `MSK-MET 2021` **`NOTCH1` is mutated in only `3.97%` (`1,024/25,775`)**, far below `TP53` (`48.30%`), `KRAS` (`21.13%`), `APC` (`14.13%`), `PIK3CA` (`13.89%`), and `ARID1A` (`9.82%`). Similarly, canonical blood CHIP drivers appear at low rates in solid-tumor-dominated `MSK-MET` (`TET2` `2.49%`, `ASXL1` `2.49%`, `DNMT3A` `1.77%`), where part of `DNMT3A`/`TET2`/`ASXL1` calls may reflect infiltrating blood CHIP contamination unless matched-normal filtering is confirmed.

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Recommended next MCP queries:** Re-run `intact_interactions` with `match="exact_id"` for strict portal parity alongside `broad`, and add `msk_met_2021` primary-vs-metastatic sample-type stratification (`SAMPLE_TYPE` clinical attribute via cBioPortal `/clinical-data`) to supply empirical priors for `l1_metastasis_progression` (C4 Slot 2).
