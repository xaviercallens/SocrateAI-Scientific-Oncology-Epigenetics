Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hand-back facts, live NCBI PubMed + PMC Open-Access extraction, search record, and opposing findings for Stream D7 (`results/ext_d7_u1_normal_tissue_clocks.json`), addressing Unit `U1 FAIL` (`l1_mutational_signatures`) and `cellmodel/` Peto's paradox scaling.
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Values only; zero models fitted, zero verdicts rendered, zero clinical advice.

# Hand-Back Facts: Stream D7 (Empirical Normal-Tissue Somatic Mutation Clocks & Lifespan Scaling for `U1` / `l1_mutational_signatures`)

## Rule commit seen: 22d4bb204a06f31ee8e859745a3f14d894b10b61

## Files opened
Stream D7 is `blind: no` (open-access empirical literature retrieval to explain and guide a revised unit design for `U1 FAIL`). Repository files opened read-only at `22d4bb204a06f31ee8e859745a3f14d894b10b61`:
1. `layers/unit_validation/GATE.md` (verified `U1 FAIL` wording: linear in 11 tissue groups vs exponential fit in single differentiated hepatocytes & B lymphocytes)
2. `cellmodel/README.md` (line 116 Peto's paradox / comparative-biology hook)
3. `sim/ext_pr_check.py` and `program/PARALLEL-SESSION-PROTOCOL.md`

Zero existing repository files or protected paths were modified; zero NHANES files were accessed.

## Deliverables written
- `results/ext_d7_u1_normal_tissue_clocks.json` — Live-resolved NCBI PubMed + PMC Open-Access extraction across **9 landmark normal-tissue somatic mutation studies** (`6/9` full OA XML bodies, `3/9` verbatim PubMed abstracts with transparent `BLOCKED_ACCESS` full-text logging).
- `results/ext_d7_u1_normal_tissue_clocks_facts.md` — This hand-back provenance, synthesis, search log, and counter-evidence report.

## Summary of Live-Verified Studies (`[V]` retrieved `2026-12-02`)

| Study Key | Verified PMID | Verified DOI | Journal (Year) | Access Route |
|---|---|---|---|---|
| `Moore_2021_Nature_29Tissues` | `PMID:34433962` | `10.1038/s41586-021-03822-7` | Nature (2021) | `BLOCKED_ACCESS` (abstract only) |
| `Abascal_2021_Nature_NanoSeq` | `PMID:33911282` | `10.1038/s41586-021-03477-4` | Nature (2021) | `BLOCKED_ACCESS` (abstract only) |
| `Cagan_2022_Nature_16Mammals` | `PMID:35418684` | `10.1038/s41586-022-04618-z` | Nature (2022) | `PMC9021023` (OA body) |
| `Brunner_2019_Nature_Liver` | `PMID:31645727` | `10.1038/s41586-019-1670-9` | Nature (2019) | `PMC6837891` (OA body) |
| `Brazhnik_2020_SciAdv_Hepatocytes` | `PMID:32064334` | `10.1126/sciadv.aax2659` | Science advances (2020) | `PMC6994209` (OA body) |
| `LeeSix_2019_Nature_ColonCrypts` | `PMID:31645730` | `10.1038/s41586-019-1672-7` | Nature (2019) | `BLOCKED_ACCESS` (abstract only) |
| `Fabre_2022_Nature_CH` | `PMID:35650444` | `10.1038/s41586-022-04785-z` | Nature (2022) | `PMC9177423` (OA body) |
| `Machado_2022_Nature_Lymphocytes` | `PMID:35948631` | `10.1038/s41586-022-05072-7` | Nature (2022) | `PMC9402440` (OA body) |
| `Mitchell_2022_Nature_HSC_Phylogeny` | `PMID:35650442` | `10.1038/s41586-022-04786-y` | Nature (2022) | `PMC9177428` (OA body) |

## Provenance table (`source | where | value | access | [V]/[M]`)

All values below are verbatim from NCBI PubMed XML abstracts or PMC Open-Access XML bodies (`from_figure=no`):

| Source ID | Where | Verbatim Quantitative Finding | Access Path | Status |
|---|---|---|---|---|
| `PMID:35650442` / `PMC9177428` (Mitchell 2022 *Nature*, `3,579` HSC/MPP colonies, `10` humans 0–81y) | PMC OA XML Body | Point mutations accumulate **strictly linearly** at **`16.8` substitutions/cell/yr** (`95% CI 16.5–17.1`) and **`0.71` indels/cell/yr** (`0.65–0.77`); telomere attrition **`30.8` bp/yr** (`13.2–48.4`, bounding symmetric divisions to `1–2/yr`); driver entry `2.0e-3` (ABC) to `3.6–10.0e-3` (`dN/dS`) per HSC/yr | NCBI PMC OA XML | `[V]` from_figure=no |
| `PMID:35948631` / `PMC9402440` (Machado 2022 *Nature*, `717` normal B & T lymphocyte colonies) | PMC OA XML Body | **Linear age slopes across ALL lymphocyte types** (`P=1e-4` age×cell interaction): HSPCs **`16`** (`13–19`), naive B **`15`** (`12–18`), memory B **`17`** (`6–28`), naive T **`22`** (`19–25`), memory T **`25`** (`17–32`) SNVs/cell/yr; **differentiation step-jump** in memory B **`+1,034`** (`604–1,465`) & memory T **`+277`** (`5–549`) extra SNVs over HSPCs via AID/SHM (`SBS9`, `SBS7a`, `SBS8`, `SBS17b`); within-donor SD explodes `70` (HSPC) -> `820` (memory B) & `592` (memory T) (`P<1e-16`); `SBS1` = `14%` in HSPCs/naive | NCBI PMC OA XML | `[V]` from_figure=no |
| `PMID:32064334` / `PMC6994209` (Brazhnik 2020 *Sci Adv*, `48` single hepatocytes, `12` donors 5m–77y, SCMDA) | PMC OA XML Body | Single differentiated hepatocytes: `357–5,206` SNVs/cell (excluding `4` extreme outliers `20,557–37,897` SNVs/cell); median **`1,222 ± 855`** (`<=36y`, `n=21`) vs **`4,054 ± 1,168`** (`>=46y`, `n=23`, `P=1.22e-9`); exponential fit `R=0.892, P=1.16e-6`; **considerably lower mutation frequencies in liver stem cells (LSCs) and organoids** | NCBI PMC OA XML | `[V]` from_figure=no |
| `PMID:31645727` / `PMC6837891` (Brunner 2019 *Nature*, `482` microdissections, `5` normal + `9` cirrhotic livers) | PMC OA XML Body | Linear Signature 5 accumulation: **`33`/yr/diploid genome** (`95% CI -17` to `84`, `p=0.18`; between-individual SD `13`/yr); cirrhosis adds **`+1,251`** (`95% CI 233–2,268, p=0.02`) extra substitutions independent of age; exogenous signature activity varies up to **10-fold** between adjacent cirrhotic nodules; `20–25%` mature hepatocytes multinuclear | NCBI PMC OA XML | `[V]` from_figure=no |
| `PMID:35418684` / `PMC9021023` (Cagan 2022 *Nature*, `208` intestinal crypts, `56` individuals, `16` mammalian species) | PMC OA XML Body & Abstract | Across **~30-fold lifespan** and **~40,000-fold body-mass** variation, somatic mutation rate/yr scales **strongly inversely with lifespan**, leaving end-of-lifespan burden varying by only **~3-fold**; colibactin mutagenesis in **`21%`** of human crypts vs `0.6%` of non-human crypts (`P=7e-14`); APOBEC `2%` (`n=9`) human crypts | NCBI PMC OA XML | `[V]` from_figure=no |
| `PMID:33911282` (Abascal 2021 *Nature*, NanoSeq `<5` errors/billion bp) | PubMed XML Abstract | Differentiated blood & colon cells show similar mutation loads/signatures to stem cells despite far more divisions; **post-mitotic non-dividing neurons & polyclonal smooth muscle accumulate somatic mutations at a constant linear rate throughout life without cell division**, at similar rates to mitotically active tissues | NCBI PubMed XML (`full text BLOCKED_ACCESS`) | `[V]` from_figure=no |
| `PMID:34433962` (Moore 2021 *Nature*, `29` human soma & germline cell types) | PubMed XML Abstract | Ubiquitous `SBS1` and `SBS5/40` account for majority of acquired mutations in most cell types with substantial absolute/relative variation; lowest rate in spermatogonia; `SBS18` (oxidative) + exogenous signatures restricted to subsets | NCBI PubMed XML (`full text BLOCKED_ACCESS`) | `[V]` from_figure=no |
| `PMID:31645730` (Lee-Six 2019 *Nature*, normal colorectal crypts) | PubMed XML Abstract | Morphologically normal colorectal crypts accumulate ubiquitous endogenous mutations linearly with age alongside patchy exogenous/colibactin exposures | NCBI PubMed XML (`full text BLOCKED_ACCESS`) | `[V]` from_figure=no |
| `PMID:35650444` / `PMC9177423` (Fabre 2022 *Nature*, longitudinal CH) | PMC OA XML Body | `92.4%` of tracked late-life CH clones expand at constant exponential rate; `TET2` prevalence `+6.8%/yr (P=0.00037)`, splicing `+5.4%/yr (P=0.025)` | NCBI PMC OA XML | `[V]` from_figure=no |

## Search record
All studies were resolved live on `2026-12-02` via NCBI E-utilities (`esearch` -> `efetch db=pubmed` -> `efetch db=pmc` using the live-returned PMCID, never recalled from memory):
1. **Self-correction caught during execution:** A preliminary script with recalled PMC IDs (`PMC8416609`, `PMC8081674`, `PMC9007710`) returned unrelated papers on NCBI — immediately discarded and replaced with live PubMed `esearch` + verified PMID/PMCID resolution (`PMC9021023`, `PMC6837891`, `PMC6994209`, `PMC9402440`, `PMC9177428`, `PMC9177423`).
2. **`BLOCKED_ACCESS` (zero paywall bypass):** `Moore 2021` (`PMID:34433962`), `Abascal 2021` (`PMID:33911282`), and `Lee-Six 2019` (`PMID:31645730`) have no NCBI PMC full-text record (`NO_PMC`) and Europe PMC timed out on probe; verbatim PubMed XML abstracts were retrieved cleanly and logged.

## Opposite findings
Counter-evidence directly challenging both naive linear-clock assumptions AND naive cell-division-only carcinogenesis models (`U1` & `U6`):
1. **Post-mitotic mutagenesis challenges cell-division-only mutation accumulation (`Abascal 2021` `PMID:33911282`):** Non-dividing neurons and smooth muscle accumulate somatic mutations linearly throughout life at rates comparable to dividing tissues, and mature blood/colon cells match their stem cells despite extra divisions. Thus **cell division count alone (Tomasetti–Vogelstein `U6`) does not appear to be the sole determinant of somatic mutation rate** — endogenous DNA damage/repair (`SBS5`) operates largely independently of mitosis.
2. **Differentiated cells & diseased microenvironments break single-rate linear clocks (`Brazhnik 2020`, `Brunner 2019`, `Machado 2022`):**
   - Single differentiated hepatocytes (`PMC6994209`) exhibit an exponential age fit (`R=0.892`) with extreme outliers (`20,557–37,897` SNVs/cell) and much higher mutation burden than liver stem cells;
   - Cirrhosis (`PMC6837891`) injects `+1,251` age-independent substitutions and up to 10-fold nodule-to-nodule exogenous variation;
   - Memory B cells (`PMC9402440`) show a `+1,034`-SNV differentiation step-jump and 11.7× higher within-donor variance (`SD 820` vs `70`) from germinal-center AID (`SBS9`), **even though their chronological age slope (`17/yr`) stays linear and identical to HSPCs (`16/yr`)**!
3. **Human-specific microbiome genotoxin breaks cross-species universality (`Cagan 2022` `PMC9021023`):** While endogenous `SBS1`/`SBS5` mutation rates scale inversely with lifespan across 16 mammals, `21%` of human colorectal crypts carry colibactin (`pks+ E. coli`) signatures vs `0.6%` across 15 non-human mammals (`P=7e-14`), showing that human environmental/microbial exposures overlay substantial non-clock heterogeneity on colon initiation `r`.

## Exploratory
Not requested, exploratory (cannot change any frozen rule):
- **Concrete proposal for revising Unit `U1` (`l1_mutational_signatures`):** Rather than testing a single pooled "all tissues linear" hypothesis (which conflates `SBS1`/`SBS5` clocks with AID differentiation jumps and cirrhotic/oxidative bursts), split `U1` into:
  - **`U1a` (Endogenous Clock Linearity in Stem/Clonal Units):** Test linear age accumulation of `SBS1`/`SBS5` specifically in stem-cell colonies / clonal crypts (`Mitchell 2022`, `Machado 2022` HSPCs/naive, `Cagan 2022` human crypts), with explicit recognition that `SBS5` is time-dependent rather than strictly division-dependent (`Abascal 2021`).
  - **`U1b` (Differentiation & Exposure Step-Jump / Non-Linearity):** Explicitly model AID (`SBS9` `+1,034` SNVs in memory B cells), oxidative/metabolic stress in differentiated hepatocytes, and colibactin/cirrhosis bursts as discrete exposure `Period` / step terms on initiation `r` in `cellmodel/exposures.py` rather than inflating the background linear slope.

## Corrections after review (2026-12-02)
- PMID `35650444` was labelled `Mitchell_2022_Nature_HSC`; it is Fabre 2022 (*Nature*, longitudinal clonal haematopoiesis). Mitchell 2022 is PMID `35650442` (already listed separately). Label fixed in this file and in the JSON (the original search query string is kept as run).
- 'refutes' / 'does NOT govern' reworded to 'challenges' / 'does not appear to be the sole determinant': these are interpretations, not findings of the retrieval.
