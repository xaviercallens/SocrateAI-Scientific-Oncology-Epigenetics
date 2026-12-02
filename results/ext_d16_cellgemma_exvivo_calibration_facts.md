Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, live Open Targets Platform GraphQL DepMap CRISPR essentiality calibration, native pseudobulk control provenance across all 7 CellGemma decoders (`k562`, `hepg2`, `tahoe`, `parse`, `tisch`, `sciplex`, `emeraldbay`), and strict `--controls-json` validator selftest (`5/5` planted faults caught) for Stream D16 (`results/ext_d16_cellgemma_exvivo_calibration.json`, `results/ext_d16_depmap_essentiality_panel.psv`, `results/ext_d16_native_controls_catalog.psv`).
Research infrastructure and virtual-cell calibration only (`layers/POLICY.md`). Zero clinical guidance, zero regimen advice, zero NHANES data, zero cancer mortality fitting.

# Hand-Back Facts: Stream D16 (`CellGemma` Ex-Vivo CRISPR Fitness Calibration + Native Pseudobulk Control Provenance)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D16 is `blind: no` (public Open Targets DepMap, NCBI PubMed/PMC/GEO, and Hugging Face CellGemma metadata verification). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `sim/ext_pr_check.py` (PR format and wording gate verification)

Local scratch ground-truth artifacts opened read-only (produced by prior verified loops D4/D5/D7/D11/D12):
1. `d12_payload/d12_panel_spec.json` (`45` perturbations across `7` decoders; `29` unique human genetic targets = `27` targets + `2` controls `OR1A1`, `GAPDH`)
2. `d12_payload/d12_cellgemma_phase2_runner.py` (`--controls-json` loading schema and D5 Prior Bridge thresholds)
3. `d5_cellgemma_audit.json` (`google/cellgemma-e4b` commit `6212145e0131d3744171739ea5232afc6aaa7c76`)
4. `d4_genetics_epigenetics.json`
5. `d11_encode_intact_exact.json`
6. `d7_u1_normal_tissue_clocks.json` (Fabre 2022 `PMID:35650444` cross-check)
7. `cellgemma_kg_sentences.json` (`19,881` protein-coding gene entries)

Zero repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d16_cellgemma_exvivo_calibration.json` — Complete live Open Targets DepMap essentiality panel for all `29/29` D12 genetic targets, pan-essential confounder guard spec for `calibration_slope_alpha`, live PubMed/PMC OA calibration anchors, live GEO/Hugging Face native control provenance for all `7/7` decoders, local `kg_sentences.json` semantic prior summaries, and `5/5` validator selftest report.
- `results/ext_d16_depmap_essentiality_panel.psv` — Pipe-separated table (`29` rows, `8` columns) mapping every D12 gene to Ensembl ID, D12 axis, Open Targets `isEssential`, exact `K562`/`myeloid` and `HepG2`/`liver` Chronos scores, confounder flag, and `kg_sentences.json` length.
- `results/ext_d16_native_controls_catalog.psv` — Pipe-separated catalog (`7` rows, `7` columns) covering all `45/45` D12 perturbations (`23` bundled in `controls_sample.json` + `22` requiring external `--controls-json`), exact verified decoder gene counts, public accessions/PMIDs, and verification status.
- `results/ext_d16_cellgemma_exvivo_calibration_facts.md` — This hand-back report.

## Verified Empirical Findings (`[V]` live `2026-12-02`)

### 1. Live Open Targets Platform GraphQL DepMap Essentiality (`dataVersion 26.09 (API 26.9.0)`)
- **Targets resolved & queried**: **`29/29`** unique human genetic targets in the D12 45-perturbation panel (`27` genetic/cytokine/TME targets + `2` negative-control genes `OR1A1`, `GAPDH`).
- **Exact cell-line Chronos coverage**: **`28/29`** genes have exact `K562` (`depmapId: ACH-000551`, hematopoietic tissue) AND exact `Hep G2` (`depmapId: ACH-000739`, liver) DepMap Chronos scores (`1,091–1,258` pan-cancer screens per gene). Only `UHRF1` (`ENSG00000276043`) has sparse coverage (`77` screens; `K562=NOT_REPORTED`, `HepG2=NOT_REPORTED`; myeloid median `-0.4474` over `15` screens; liver `-0.6939` over `1` screen).
- **Confounder classification across the 29 D12 genes**:
  - **`PAN_ESSENTIAL_CONFOUNDER` (`4/29`, all `ot_is_essential=True`)**: **`DNMT1`**, **`GAPDH`**, **`MYC`**, **`UHRF1`**. These MUST be excluded (`exclude_from_alpha_fit=True`) when regressing `calibration_slope_alpha` to prevent acute viability/cell-death collapse from distorting normal-tissue clonal growth rate calibration.
  - **`CONTEXT_SELECTIVE_DEPENDENCY` (`6/29`, `ot_is_essential=False`)**: **`ARID1A`**, **`CREBBP`**, **`EED`**, **`KMT2D`**, **`SETD2`**, **`SUZ12`**. Notably `EED` (`K562=-0.6435`, D12 `P2A_09`), `KMT2D` (`Hep G2=-0.7186`, D12 `P2A_15`), and `SUZ12` (`Hep G2=-0.5400`) cross the `-0.5` Chronos depletion threshold in specific lineages and require viability-covariate sensitivity checks.
  - **`NON_ESSENTIAL_CLEAN_ANCHOR` (`19/29`, `ot_is_essential=False`)**: `ASXL1`, `B2M`, `CD274`, `DNMT3A`, `DNMT3B`, **`EZH2`**, `GPNMB`, `HLA-A`, `IFNG`, `JAK1`, `JAK2`, `NOTCH1`, **`OR1A1`**, `PTGS1`, `PTGS2`, `RB1`, `STAT1`, **`TET2`**, **`TP53`**.

| Gene | Ensembl ID | OT `isEssential` | Screens (`n`) | Pan-Tissue Median Chronos | Exact `K562` (`ACH-000551`) | Exact `Hep G2` (`ACH-000739`) | Calibration Guard Flag |
|---|---|---|---:|---:|---|---|---|
| `MYC` | `ENSG00000136997` | `True` | 1258 | `-2.0709` | `-1.6553` | `-2.3022` | `PAN_ESSENTIAL_CONFOUNDER` |
| `GAPDH` | `ENSG00000111640` | `True` | 1258 | `-1.5174` | `-1.9746` | `-0.7694` | `PAN_ESSENTIAL_CONFOUNDER` |
| `DNMT1` | `ENSG00000130816` | `True` | 1258 | `-0.5942` | `-0.2513` | `-0.5617` | `PAN_ESSENTIAL_CONFOUNDER` |
| `UHRF1` | `ENSG00000276043` | `True` | 77 | `-0.4474` | `NOT_REPORTED (myeloid med -0.4474, n=15)` | `NOT_REPORTED (liver med -0.6939, n=1)` | `PAN_ESSENTIAL_CONFOUNDER` |
| `EED` | `ENSG00000074266` | `False` | 1258 | `-0.2492` | `-0.6435` | `-0.4144` | `CONTEXT_SELECTIVE_DEPENDENCY` |
| `KMT2D` | `ENSG00000167548` | `False` | 1258 | `-0.3538` | `-0.1147` | `-0.7186` | `CONTEXT_SELECTIVE_DEPENDENCY` |
| `SUZ12` | `ENSG00000178691` | `False` | 1258 | `-0.3937` | `-0.1370` | `-0.5400` | `CONTEXT_SELECTIVE_DEPENDENCY` |
| `SETD2` | `ENSG00000181555` | `False` | 1258 | `-0.4034` | `-0.4522` | `-0.4412` | `CONTEXT_SELECTIVE_DEPENDENCY` |
| `ARID1A` | `ENSG00000117713` | `False` | 1258 | `-0.2020` | `0.1106` | `0.0808` | `CONTEXT_SELECTIVE_DEPENDENCY` |
| `CREBBP` | `ENSG00000005339` | `False` | 1258 | `-0.0488` | `-0.0604` | `0.1467` | `CONTEXT_SELECTIVE_DEPENDENCY` |
| `EZH2` | `ENSG00000106462` | `False` | 1258 | `-0.0124` | `-0.0245` | `-0.1575` | `NON_ESSENTIAL_CLEAN_ANCHOR` |
| `DNMT3A` | `ENSG00000119772` | `False` | 1258 | `0.1696` | `-0.0193` | `0.2089` | `NON_ESSENTIAL_CLEAN_ANCHOR` |
| `DNMT3B` | `ENSG00000088305` | `False` | 1258 | `-0.0014` | `-0.0696` | `0.0814` | `NON_ESSENTIAL_CLEAN_ANCHOR` |
| `TET2` | `ENSG00000168769` | `False` | 1258 | `0.1125` | `0.0077` | `0.0408` | `NON_ESSENTIAL_CLEAN_ANCHOR` |
| `ASXL1` | `ENSG00000171456` | `False` | 1257 | `-0.0026` | `-0.0840` | `-0.2440` | `NON_ESSENTIAL_CLEAN_ANCHOR` |
| `TP53` | `ENSG00000141510` | `False` | 1258 | `0.2364` | `0.2229` | `1.0942` | `NON_ESSENTIAL_CLEAN_ANCHOR` |
| `NOTCH1` | `ENSG00000148400` | `False` | 1258 | `0.0073` | `-0.1130` | `0.0255` | `NON_ESSENTIAL_CLEAN_ANCHOR` |
| `OR1A1` | `ENSG00000172146` | `False` | 1091 | `-0.0212` | `-0.0768` | `-0.1638` | `NON_ESSENTIAL_CLEAN_ANCHOR` |

*(Full 29-gene table in `results/ext_d16_depmap_essentiality_panel.psv`.)*

### 2. Native Pseudobulk Control Provenance Across All 7 D12 Decoders (`45/45` Perturbations)
- **`23/45`** perturbations (`k562=18`, `tahoe=5`) use controls pre-bundled in `google/cellgemma-e4b` `controls_sample.json` (`100` cells each) — both live-verified `VALID` by our strict validator.
- **`22/45`** perturbations (`hepg2=9`, `parse=5`, `tisch=5`, `sciplex=2`, `emeraldbay=1`) require external native pseudobulk baselines via `--controls-json`. Every single one now has a live-verified public source:

| Decoder | D12 Perts | Bundled HF | Exact Output Genes | Vocab SHA-256 | Live-Verified Public Control Accession / PMID | Status |
|---|---:|---|---:|---|---|---|
| `k562` | 18 | `True` | 18,238 | `663a8c2327e6a73a` | HF:google/cellgemma-e4b@6212145e; PMID:35688146; PMCID:PMC9380471; GEO:NOT_DEPOSITED_IN_GEO_BY_PMID | `READY_BUNDLED_VERIFIED_LIVE` |
| `tahoe` | 5 | `True` | 19,720 | `3bc36786e5106489` | HF:google/cellgemma-e4b@6212145e; HF:tahoebio/Tahoe-100M@349e2a55; GEO:NOT_INDEXED_IN_GEO | `READY_BUNDLED_VERIFIED_LIVE` |
| `hepg2` | 9 | `False` | 18,238 | `663a8c2327e6a73a` | GEO:GSE264667 (n_samples=224, pdat=2024/05/05); PMID:40259084; PMCID:PMC13063516; Preprint_PMID:39005298 | `EXTERNAL_CONTROLS_VERIFIED_GEO` |
| `sciplex` | 2 | `False` | 18,947 | `bce971b9eb52ba5c` | GEO:GSE139944 (n_samples=4, pdat=2019/12/05); PMID:31806696; PMCID:PMC7289078 | `EXTERNAL_CONTROLS_VERIFIED_GEO` |
| `parse` | 5 | `False` | 18,330 | `3b5fe0a5d1568c26` | PMID:41510257; PMCID:PMC12776526; bioRxiv_PMID:41446101; HF:slaf-project/Parse-10M@93001c6a; GEO:NOT_INDEXED_IN_GEO | `EXTERNAL_CONTROLS_VERIFIED_HF_PUBMED` |
| `tisch` | 5 | `False` | 18,542 | `4276cc91a5799018` | PMID:36321662; PMCID:PMC9825603; PMID:33179754; GEO:GSE120575 (n_samples=48, pdat=2018/10/05); GEO:GSE145281 (n_samples=18, pdat=2020/02/14) | `EXTERNAL_CONTROLS_VERIFIED_GEO_WITH_CONCORDANCE_GATE` |
| `emeraldbay` | 1 | `False` | 19,860 | `67cb5295187648cf` | HF:tahoebio/EmeraldBay@752eb8f0; GEO:NOT_INDEXED_IN_GEO; PUBMED:NOT_INDEXED_IN_PUBMED | `EXTERNAL_CONTROLS_VERIFIED_HF` |

### 3. Live PubMed/PMC OA Clonal-Fitness & Perturb-Seq Calibration Anchors
| Anchor ID | PMID | PMCID | Citation | Calibration / Decoder Role |
|---|---|---|---|---|
| `REPLOGLE_2022_CELL_PERTURBSEQ` | `35688146` | `PMC9380471` | Replogle JM (2022) *Cell* | Genome-scale Perturb-seq in K562 & RPE1 (CellGemma k562/rpe1 decoder source & CRISPR viability reference) |
| `NADIG_2025_NATGENET_HEPG2_JURKAT` | `40259084` | `PMC13063516` | Nadig A (2025) *Nature genetics* | Transcriptome-wide Perturb-seq in HepG2 & Jurkat (CellGemma hepg2/jurkat decoder native control source; GEO GSE264667) |
| `NADIG_2024_BIORXIV_PREPRINT` | `39005298` | `PMC11244993` | Nadig A (2024) *bioRxiv : the preprint server for biology* | Companion preprint for HepG2/Jurkat genome-wide Perturb-seq atlas (GEO GSE264667) |
| `FABRE_2022_NATURE_CHIP_GROWTH` | `35650444` | `PMC9177423` | Fabre MA (2022) *Nature* | Longitudinal normal-blood CHIP clonal growth rates g (DNMT3A, TET2, ASXL1, TP53, SRSF2, SF3B1) without cancer mortality fitting |
| `SRIVATSAN_2020_SCIENCE_SCIPLEX3` | `31806696` | `PMC7289078` | Srivatsan SR (2020) *Science (New York, N.Y.)* | Sci-Plex3 single-cell chemical perturbation screen in A549, K562, MCF7 (CellGemma sciplex decoder native control source; GEO GSE139944) |
| `OESINGHAUS_2025_PARSE_10M_PBMC` | `41510257` | `PMC12776526` | Oesinghaus L (2025) *Research square* | Parse Biosciences 10M human PBMC cytokine dictionary (CellGemma parse decoder source; 12 donors x 90 cytokines) |
| `HAN_2023_NAR_TISCH2` | `36321662` | `PMC9825603` | Han Y (2023) *Nucleic acids research* | TISCH2 Tumor Immune Single-Cell Hub 2 (CellGemma tisch decoder TME clinical cohort source) |
| `SUN_2021_NAR_TISCH1` | `33179754` | `PMC7778907` | Sun D (2021) *Nucleic acids research* | TISCH Tumor Immune Single-Cell Hub original resource (companion TME baseline reference) |
| `EMERALDBAY_PUBMED_SEARCH` | `NOT_INDEXED` | `NOT_INDEXED` | `0 hits` | EmeraldBay single-cell cancer pharmacology screen (CellGemma emeraldbay decoder source; check PubMed indexing) |

- **`d7_u1_normal_tissue_clocks.json` Cross-Check**: Live PubMed confirms `PMID:35650444` (`PMC9177423`, `10.1038/s41586-022-04785-z`) is **Fabre et al. 2022 *Nature*** (*"The longitudinal dynamics and natural history of clonal haematopoiesis"* — `697` clones / `385` individuals / median `13` yr; `DNMT3A` & `TP53` ~`5%/yr`, `SRSF2 P95H` >`50%/yr`). Audit note: `d7_u1_normal_tissue_clocks.json` had assigned the label `Mitchell_2022_Nature_HSC` to `PMID:35650444` (Mitchell et al. 2022 is companion `PMID:35650442` / `PMC9177428`).

### 4. Local `cellgemma_kg_sentences.json` Semantic Prior Coverage
- **`29/29`** (`100%`) unique D12 genetic targets (`27` targets + `OR1A1`, `GAPDH`) are present in `cellgemma_kg_sentences.json` (`19,881` total entries), with lengths ranging from `382` chars (`GPNMB`, `17` triples) to `4,150` chars (`ARID1A`, `166` triples). Exact SHA-256 digests and top interaction partners are frozen in `ext_d16_cellgemma_exvivo_calibration.json`.

### 5. Native Controls Validator & Calibration Anchor Guard Self-Test (`5/5` Planted Faults Caught)
- Clean synthetic `hepg2` (`18,238` genes, `60` hepatic cells) + clean non-essential `alpha` regression panel (`DNMT3A`, `TET2`, `ASXL1`, `TP53`, `OR1A1`, with `GAPDH`/`DNMT1` explicitly excluded): **`VALID`**.
- Live Hugging Face `google/cellgemma-e4b` `controls_sample.json` (`k562` `18,238` genes / `100` cells; `tahoe` `19,720` genes / `100` cells): **`VALID`**.

| Planted Fault ID | Verdict | Error Code(s) Triggered | Fault Description |
|---|---|---|---|
| `F1_WRONG_GENE_COUNT` | **PASS (CAUGHT)** | `GENE_OVERLAP_MISMATCH` | Truncated hepg2 control gene list (18,200 vs required 18,238; 99.79% overlap < 100%) |
| `F2_CROSS_CONTEXT_MISMATCH_K562_TO_HEPG2` | **PASS (CAUGHT)** | `CROSS_CONTEXT_MISMATCH` | Feeding K562 controls (identical 18,238 gene vocab) into HepG2 decoder (tested both raw & metadata-spoofed) |
| `F3_PAN_ESSENTIAL_UNFLAGGED_IN_ALPHA` | **PASS (CAUGHT)** | `PAN_ESSENTIAL_UNFLAGGED_IN_ALPHA_REGRESSION` | Pan-essential GAPDH (K562=-1.9746) and DNMT1 (median=-0.5942) included unflagged in alpha regression |
| `F4_NAN_INF_CONTROL_VALUES` | **PASS (CAUGHT)** | `NON_FINITE_OR_NEGATIVE_EXPRESSION` | Injected NaN and Inf into HepG2 control expression vectors |
| `F5_INSUFFICIENT_CONTROL_CELLS` | **PASS (CAUGHT)** | `INSUFFICIENT_CONTROL_CELLS` | Supplied 32 HepG2 control cells (< 50 cell-count floor) |

## Provenance table (`source | where | value | access | [V]/[M]`)

| Source ID | Where (Endpoint / File) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| Open Targets Platform GraphQL v4 | `api.platform.opentargets.org/api/v4/graphql` (`dataVersion 26.09 (API 26.9.0)`) | Introspected `Target.depMapEssentiality` (`DepMapEssentiality`, `GeneEssentialityScreen`), `isEssential`, `hallmarks`, `pathways`, `tractability` for all `29/29` D12 genes (`1,091–1,258` screens; `UHRF1=77`) | Live Python `urllib` POST (`HTTP 200`) | `[V]` from_figure=no |
| NCBI E-utilities PubMed (`esearch` + `efetch`) | `eutils.ncbi.nlm.nih.gov/entrez/eutils/` | Verified `PMID:35688146` (`PMC9380471`), `PMID:40259084` (`PMC13063516`), `PMID:39005298`, `PMID:35650444` (`PMC9177423`), `PMID:31806696` (`PMC7289078`), `PMID:41510257` (`PMC12776526`), `PMID:36321662` (`PMC9825603`), `PMID:33179754` (`PMC7778907`); confirmed `0` PubMed hits for `EmeraldBay` | Live Python `urllib` GET (`HTTP 200`) | `[V]` from_figure=no |
| NCBI E-utilities GEO (`db=gds`) | `eutils.ncbi.nlm.nih.gov/entrez/eutils/` | Verified `GSE264667` (`224` samples, Nadig HepG2/Jurkat), `GSE139944` (`4` samples, Sci-Plex3), `GSE120575` (`48` samples) & `GSE145281` (`18` samples, TISCH ICI cohorts); confirmed `Tahoe-100M`, `Parse-10M`, `EmeraldBay` absent from GEO | Live Python `urllib` GET (`HTTP 200`) | `[V]` from_figure=no |
| Hugging Face Datasets & Model API | `huggingface.co/api/datasets/*` & `google/cellgemma-e4b@6212145e` | Verified live ungated repos `tahoebio/Tahoe-100M`, `tahoebio/EmeraldBay`, `slaf-project/Parse-10M`; fetched exact 7-decoder `mean_delta_global.json` gene vocabularies (`18,238–19,860`) and validated bundled `controls_sample.json` (`k562`, `tahoe`) | Live Python `urllib` GET (`HTTP 200`) | `[V]` from_figure=no |
| CellGemma Local KG (`kg_sentences.json`) | `scratch/cellgemma_kg_sentences.json` | `29/29` D12 targets verified (`382–4,150` chars) with deterministic SHA-256 digests | Local disk JSON read | `[V]` from_figure=no |
| D16 Validator Self-Test | `d16_controls_and_calibration.py` | Clean=`True`, BundledHF=`True`, Planted faults caught=`5/5` (`PASS`) | Local `.venv/bin/python` execution | `[V]` from_figure=no |

## Search record
All live network queries executed on `2026-12-02` via Python `urllib` with explicit `User-Agent`, zero credential bypasses, and NCBI E-utilities rate limiting (`0.38s` spacing):
1. Introspected Open Targets Platform GraphQL v4 (`meta`, `Target`, `DepMapEssentiality`, `GeneEssentialityScreen`, `CancerHallmark`, `Tractability`), resolved Ensembl IDs for all `29` unique D12 genetic targets, and queried `depMapEssentiality`, `isEssential`, `hallmarks`, `pathways`, and `tractability` for every target.
2. Queried NCBI PubMed (`db=pubmed`) for Replogle 2022, Nadig 2025/2024, Fabre 2022, Srivatsan 2020, Oesinghaus 2025 (Parse 10M PBMC), Han 2023 (TISCH2), Sun 2021 (TISCH1), and EmeraldBay; retrieved full XML metadata via `efetch`.
3. Queried NCBI GEO (`db=gds`) via `esearch` + `esummary` for `k562`, `hepg2` (`GSE264667`), `sciplex` (`GSE139944`), `parse`, `tisch` (`GSE120575`, `GSE145281`), `tahoe`, and `emeraldbay`.
4. Queried Hugging Face Datasets API (`tahoebio/Tahoe-100M`, `tahoebio/EmeraldBay`, `slaf-project/Parse-10M`) and pinned `google/cellgemma-e4b@6212145e0131d3744171739ea5232afc6aaa7c76` `decoders/*/mean_delta_global.json` and `controls_sample.json`.

## Opposite findings
1. **Pan-essential viability confounding breaks naive `calibration_slope_alpha` regression**: Four D12 targets (`MYC` median Chronos `-2.0709`, `K562=-1.6553`, `Hep G2=-2.3022`; `GAPDH` median `-1.5174`, `K562=-1.9746`, `Hep G2=-0.7694`; `DNMT1` median `-0.5942`, `Hep G2=-0.5617`; `UHRF1` `isEssential=True`, median `-0.4474`) are empirical Open Targets pan-essential genes. In CRISPR perturbation screens, knocking down pan-essential genes induces acute cell-death/metabolic-collapse transcriptional arrest (`MKI67`/`TOP2A` down, stress pathways up) that is **biologically distinct** from sub-lethal clonal selection dynamics in normal human tissues (`Fabre 2022` CHIP growth rates `g ~ +5%/yr` to `+50%/yr`). Including unflagged pan-essential genes when fitting `calibration_slope_alpha` biases `alpha` toward extreme viability collapse and must be mechanically blocked (`PAN_ESSENTIAL_UNFLAGGED_IN_ALPHA_REGRESSION`).
2. **Empirical falsification of the naive assumption that `EZH2` and `SETD2` are pan-essential**: Prior to querying Open Targets live, `EZH2` and `SETD2` were hypothesized as candidate pan-essential confounders alongside `DNMT1`/`UHRF1`/`MYC`/`GAPDH`. Live DepMap Chronos (`1,258` screens) directly refutes pan-essentiality for **`EZH2`** (`ot_is_essential=False`, pan-tissue median `-0.0124`, `K562=-0.0245`, `Hep G2=-0.1575`, only `6.6%` of screens `<= -0.5` — consistent with `EZH1` paralog buffering). Meanwhile, PRC2 core structural subunits **`EED`** (`K562=-0.6435`, `23.3%` screens `<= -0.5`) and **`SUZ12`** (`Hep G2=-0.5400`, `35.4%` screens `<= -0.5`) plus **`KMT2D`** (`Hep G2=-0.7186`, `31.2%` screens `<= -0.5`) and **`SETD2`** (`median=-0.4034`, `K562=-0.4522`, `Hep G2=-0.4412`, `33.4%` screens `<= -0.5`) show strong **context-selective** depletion despite `ot_is_essential=False`. Thus pan-essentiality cannot be guessed by complex membership — it must be checked per gene and per cell line!
3. **`TP53` exhibits opposite-sign / cell-line-dependent fitness (`+1.0942` in `Hep G2` vs `+0.2229` in `K562`)**: Because `Hep G2` is `TP53`-wild-type whereas `K562` is `TP53`-mutant, `TP53` CRISPR knockout produces a massive positive growth advantage (`+1.0942`) in `Hep G2` versus mild `+0.2229` in `K562` (and `~+5%/yr` in Fabre 2022 normal blood). Pooled cross-line `alpha` fitting without stratifying by baseline driver mutation state (`TP53` WT vs mutant) will introduce severe calibration bias.
4. **Identical `18,238`-gene vocabularies in `k562` and `hepg2` defeat gene-overlap-only control checks**: Both `k562` and `hepg2` decoders share the exact same `18,238` gene set (`sha256=663a8c2327e6a73a`). A naive `--controls-json` validator checking only `100%` gene overlap would silently accept `K562` myeloid controls fed into the `HepG2` hepatic decoder. Our validator closes this failure mode by enforcing BOTH explicit context metadata AND lineage-marker expression checks (`HBG1`/`GYPA`/`ALAS2`/`GATA1`/`KLF1` vs `ALB`/`FGB`/`FGA`/`HNF4A`/`AFP`), catching even metadata-spoofed cross-context leakage (`F2_CROSS_CONTEXT_MISMATCH_K562_TO_HEPG2`).
5. **Non-GEO repository fragmentation & missing `UHRF1` exact K562/HepG2 DepMap screens**: Three of the seven CellGemma training corpora (`Tahoe-100M`, `Parse-10M`, `EmeraldBay`) are not deposited in NCBI GEO (`0` GSE hits) and instead live on Hugging Face (`tahoebio/Tahoe-100M`, `slaf-project/Parse-10M`, `tahoebio/EmeraldBay`), while `EmeraldBay` has `0` PubMed hits as of `2026-12-02`. Additionally, `UHRF1` lacks exact `K562` and `Hep G2` screens in Open Targets DepMap (`77` total screens vs `1,258` for other genes), precluding line-specific Chronos adjustment for `P2A_07`.

## Exploratory
- **Pre-GPU Calibration Protocol for D12 Phase 2 (`--mode t4-4bit`)**:
  1. Before fitting `calibration_slope_alpha` from live CellGemma `residual_delta_prolif` outputs, run `validate_calibration_alpha_panel()` to exclude the `4` pan-essential confounders (`DNMT1`, `GAPDH`, `MYC`, `UHRF1`) and run a leave-one-out sensitivity check on context-selective genes (`EED` in `k562`, `KMT2D` in `hepg2`, `SETD2` in both).
  2. Anchor `calibration_slope_alpha` strictly to non-essential normal-tissue CHIP longitudinal growth rates (`Fabre 2022` `PMID:35650444`: `DNMT3A`, `TET2`, `ASXL1`, `TP53`) paired with Replogle/Nadig non-essential Perturb-seq perturbations and `OR1A1` negative control (`K562=-0.0768`, `Hep G2=-0.1638`), strictly upstream of the Freeze Wall (zero real cancer mortality or NHANES outcome tuning).
  3. Before passing any external `--controls-json` for the `22/45` non-bundled perturbations (`hepg2` from `GSE264667`, `sciplex` from `GSE139944`, `tisch` from `GSE120575`/`GSE145281`, `parse` from `slaf-project/Parse-10M`, `emeraldbay` from `tahoebio/EmeraldBay`), run `validate_native_controls_json()` to guarantee `100%` exact gene overlap, `>= 50` cells, finite non-negative log1p bounds, and zero cross-context mismatch.
