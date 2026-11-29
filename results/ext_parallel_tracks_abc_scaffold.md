Drafted 2026-11-29 by a language model, not reviewed by a human.

# Parallel Tracks A, B, and C — Value-Free Operational Scaffold (Ontology-Grounded)

Research infrastructure and hypothesis generation only. Binding policy: `layers/POLICY.md`. No diagnosis, no treatment advice, no dose, no personal risk figure, no instruction to a person.

- **Main commit anchored (Rule 2):** `1d04a3ef33b3f664404a5f8b309065de073ffad8` (`v1.8.1`, 2026-11-29)
- **Branch (Rule 3):** `ext/p4-parallel-protocol-tracks-abc`
- **Role boundary (Rule 1):** Value-free scaffold and live-verified ontology vocabulary grounding only. Zero numerical outcomes extracted, zero models fitted, zero verdicts rendered, zero NHANES outcome reads (Rule 6), zero edits to ledger or manifests.

---

## Track A — External Open-Access Aggregate Data Targets (Ontology-Grounded Checklist)

Each item below delivers a separate `results/ext_a_<id>.md` + `results/ext_a_<id>_provenance.psv` (10 columns: `item_id|source|table_or_figure|row_or_locator|access_path|retrieved_date|from_figure|tier|main_commit_sha|notes`). Strictly open-access / authorized aggregate tables only (Rule 7).

| ID | Target Data Needed | Grounded Ontology Terms (Live-Verified Tier L Existence) | Provenance & Guardrail Requirements |
|---|---|---|---|
| **A1** | Blood clone prevalence by age band in general-population cohorts outside UK Biobank (`TOPMed`, `Tohoku`, `Iceland`, `All of Us`, `Geisinger`) | `MONDO:0100542` (*clonal hematopoiesis*) | Separate general-population cohorts from patient cohorts (addressing U2b/U2c C-098 non-replication on MSK-IMPACT); record VAF detection threshold, sequencing depth, age-band width (LL-12), and DUO consent scope (`DUO:0000006` / `DUO:0000007`); aggregate tables only (Rule 7). |
| **A2** | Reference list from Tomasetti & Vogelstein supplement (stem-cell divisions by organ) | `CL:0000037` (*hematopoietic stem cell*), relevant `UBERON` organ CURIEs | Retrieve primary reference list from open-access publisher supplement or PMC without paywall bypass; map each organ entry to canonical `UBERON` + `CL` CURIEs and log missing/paywalled items as `BLOCKED_ACCESS` (Rule 5 & 7). |
| **A3** | Naive T-cell counts by decade stratified by cytomegalovirus (CMV) status | `CL:0000898` (*naive T cell*), `MONDO:0005132` (*cytomegalovirus infection*) | Require exact decade or 5-year band boundaries, sex stratification if reported (LL-12), cell-surface gating markers (`CD4+`/`CD8+`), and `from_figure` flag if digitized from plots (Rule 4). |
| **A4** | Per-donor somatic clone data in normal oral epithelium (Lawson 2025) and normal oesophagus with donor age | `UBERON:0002424` (*oral epithelium*), `UBERON:0001976` (*epithelium of esophagus*), `SO:0001777` (*somatic_variant*) | Retrieve published open supplementary tables (per-donor summary/aggregate only); record donor age, smoking/alcohol covariates if published, clone-size/VAF cutoff, and sequencing panel. |
| **A5** | Aspirin: WHS Appendix Table 2 and ASPREE Figure 3 by age band | `CHEBI:15365` (*acetylsalicylic acid*) | Explicitly set `from_figure=yes` for ASPREE Figure 3 readings (Rule 4) and `from_figure=no` for WHS Appendix Table 2; record exact age strata, follow-up window, and endpoint (incidence vs mortality). |
| **A6** | C-reactive protein (CRP) tables by age and sex excluding chronic diseases | `EFO:0004458` (*C-reactive protein measurement*) | Strictly non-NHANES published reference tables (or pre-registered protocol only; **never** cross NHANES outcomes with exposures under Rule 6); record assay sensitivity (hs-CRP vs standard), exact exclusion criteria, and sex/band width (LL-12). |

---

## Track B — Independent Blind Verifications & Planted-Fault Audits

| ID | Audit Target | Blindness & Separation Protocol (Rules 1, 2, 8) | Expected Deliverable |
|---|---|---|---|
| **B1** | Independent recalculation of UK Biobank summary check | Recompute directly from primary published aggregate inputs / documented formula without copying prior intermediate values; report every numeric discrepancy (even rounding). | `results/ext_b_ukb_recalc_audit.md` |
| **B2** | Blind verification of provisional PubMed IDs and agent-extracted values (aspirin, series 3) | **Do not open** prior extraction tables first (Rule 8). Fetch primary PubMed/PMC sources independently, extract into blind PSV, then diff side-by-side and list all discrepancies without silent edits. | `results/ext_b_aspirin_s3_blind.md` + `_provenance.psv` + `_discrepancies.md` |
| **B3** | Independent planted-fault audit of `sim/agegrowth_preflight.py` (and subsequent registered test script if approved by owner) | Auditor strictly separate from author (`MANIFESTO.md` #4). On an isolated scratch copy (never modifying `sim/agegrowth_preflight.py`), plant faults: (1) outcome-column read leak, (2) wrong sign/flipped age slope, (3) suppressed optimiser restart, (4) broken null calibration threshold, (5) seed/checkpoint corruption. Verify detection on every fault. | `results/ext_b_audit_agegrowth_preflight.md` |

---

## Track C — Genetics & Value-Free Layer-1 Mechanism Test Plans

All ontology CURIEs in this section were verified live on `2026-11-29` via `biomed-ontology-hub` (OLS4 + Monarch Initiative v3) and logged in `results/ext_track_c_ontology_grounding.psv`. **Zero empirical parameter values are cited here.**

### C1. Gene-Stratified Blood Clone Growth (`l1_clonal_core`, extending U0/U2/U2b)
- **Motivation:** Current unit checks pool all clonal haematopoiesis (`MONDO:0100542`) drivers under a single growth rate `g`.
- **Target gene strata (verified `HGNC` + `GO`):**
  - Epigenetic methyltransferase / demethylase: `DNMT3A` (`HGNC:2978`, linked to `GO:0003886` *DNA (cytosine-5-)-methyltransferase activity*, `GO:0141119`), `TET2` (`HGNC:25941`), `ASXL1` (`HGNC:18318`)
  - RNA splicing factors: `SF3B1` (`HGNC:10768`), `SRSF2` (`HGNC:10783`), `U2AF1` (`HGNC:12453`) — pathway `GO:0000398` (*mRNA splicing, via spliceosome*)
- **Value-free plan requirements (LL-11, LL-12):** Pre-specify fixed age-band width (e.g. 10-year bands with explicit re-banding rule for 5-year tables), minimum VAF cutoff, separate gene-class growth curves vs pooled rival model, and a refuting row where gene stratification fails to improve held-out fit over a single-`g` model.

### C2. Value-Free Test-Plan Scaffolds for Untested Layer-1 Slots
No data read and no numeric thresholds fixed until owner pre-registration:

| L1 Slot | Mechanism Question | Primary Grounded Vocabularies | Required Pre-Registration Elements (before data) |
|---|---|---|---|
| `l1_germline_susceptibility` | Do high-penetrance germline pathogenic variants shift initiation `r` / `n0` versus conversion `rho` in age-incidence curves? | `MONDO`, `HGNC`, `SO` | Carrier vs non-carrier age-incidence curves by fixed band width (LL-12); sex-specific split; rival proportional-hazard scaling model; explicit refuting outcome. |
| `l1_polygenic_score_input` | Does a polygenic score act as a multiplicative baseline risk modifier without altering age-slope shape, and does calibration transfer across ancestries? | `EFO`, `HANCESTRO`, `DUO` | External calibration & discrimination by ancestry stratum; fixed decile/quintile bins; explicit refuting outcome for cross-ancestry drift or slope interaction. |
| `l1_pharmacogenomic_modifiers` | Do `DPYD` (`HGNC:3012`) and `UGT1A1` (`HGNC:12530`) metaboliser classes separate severe toxicity rates independently of tumour-effect levers? | `HGNC`, `CHEBI`, `HP` / `NCIT` | Research toxicity-rate comparison only (no dosing advice, `POLICY.md` §1); binary/graded toxicity endpoint defined before reading; rival unstratified null. |
| `l1_mutational_signatures` | Do clock-like (`SBS1`/`SBS5`) versus exogenous mutational signatures scale linearly with age across normal somatic tissues (`SO:0001777`)? | `SO`, `UBERON`, `CL` | Separate clock-like from exposure-driven signatures; specify tissue & cell type (`UBERON`/`CL`), band width or continuous trend statistic with uncertainty (LL-12), and linear vs accelerating rival. |

### C3. Per-Gene Selection in Normal Epithelia (Second Observable for `l1_normal_tissue_clonal_selection`, extending U3)
- **Target tissues (verified `UBERON`):** `UBERON:0001976` (*epithelium of esophagus*), `UBERON:0002424` (*oral epithelium*), `UBERON:0000397` (*colonic epithelium*).
- **Candidate positive-selection genes (verified `HGNC`):** `NOTCH1` (`HGNC:7881`), `TP53` (`HGNC:11998`) (additional tissue-specific genes to be grounded via `biomed-ontology-hub` prior to registration).
- **Observable (value-free):** Per-gene dN/dS or clone-size distribution slope versus donor age, contrasted against a neutral drift rival (`s = 0`), with explicit sequencing-depth / area normalization and refuting outcome before any donor table is inspected.

---

## Search & Verification Log (Rule 5)

- **Ontology queries run (2026-11-29 via `biomed-ontology-hub`):**
  - Monarch Initiative v3 (`search_entities`, `category=biolink:Gene`): 10/10 human genes resolved to canonical `HGNC` CURIEs (`NCBITaxon:9606`).
  - EMBL-EBI OLS4 (`search` + `get_term`): 10/10 non-obsolete terms verified (`MONDO`, `UBERON`, `CL`, `GO`, `CHEBI`, `EFO`, `SO`, `DUO`).
  - Failed/obsolete catch: `GO:0006306` (*DNA methylation*) confirmed `is_obsolete=true` in OLS4 and excluded from Track C active targets in favour of `GO:0003886` and `GO:0141119`.
- **Data reads performed:** **None** (strictly value-free scaffold; zero cohort/NHANES/clinical numbers extracted).
