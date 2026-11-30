Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Package A4 (Per-Donor Mutant Share of Normal Epithelium with Donor Age)

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no personal risk figure, no instruction to a person. Values and provenance only; zero models fitted and zero verdicts rendered.

## Rule commit seen

Rule commit seen: b5f3c61932a133953b6396b734eaea081327118c

## Files opened

Package A4 is `blind: no`. Repository files opened in order:
1. `program/PARALLEL-SESSION-PROTOCOL.md` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
2. `sim/ext_pr_check.py` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
3. `program/parallel/A4.md` (on branch `ext/A4-normal-epithelium-donors`)
4. `results/ext_parallel_tracks_abc_scaffold.md`
5. `results/unitval_design_screen.md` (used to verify candidate epithelium studies and PMIDs)

No file under `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/`, `protocol/`, or NHANES data was modified or tabulated.

## Deliverables written

- `results/ext_a4_epithelium_donors.json` — Complete per-donor open-access normal-epithelium tables from Coorens 2025 (stomach, 30 donors: 12 non-cancer healthy donors + 18 gastric-cancer adjacent-normal donors kept apart) and Yamaguchi 2022 (endometrium, 32 donors), plus verified access status and cohort-level summaries for Lawson 2025 (oral epithelium), Martincorena 2018 (oesophagus), Martincorena 2015 (eyelid skin), Yokoyama 2019 (oesophagus), and Lee-Six 2019 (colon).
- `results/ext_a4_epithelium_donors_facts.md` — This hand-back provenance, search, and counter-evidence log.

## Provenance table (`source | where | value | access | [V]/[M]`)

All primary files were retrieved on `2026-11-30`. Every value has `from_figure=no`.

| Source ID | Where (Table / Locator) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| PMID:40108450 / PMC11981919 / DOI:10.1038/s41586-025-08708-6 (Coorens 2025, normal stomach epithelium) | `41586_2025_8708_MOESM1_ESM.xlsx` (`Supp Table 1 - Cohort`, `Table 2 - WGS`, `Table 6 - Drivers`) | All 30 donors (`12` non-cancer/transplant ages `23-75` + `18` gastric cancer patients ages `30-85`), exact WGS glands sampled and driver-positive glands per donor — e.g., healthy donors `PD45518` (23y: `0/4`), `PD40297` (24y: `0/8`), `PD41754` (31y: `1/4 = 0.25`), `PD41757` (54y: `1/5 = 0.20`), `PD41753` (67y: `6/10 = 0.60`), `PD42787` (75y: `5/20 = 0.25`) | CC-BY Springer ESM `https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-08708-6/MediaObjects/41586_2025_8708_MOESM1_ESM.xlsx` | `[V]` from_figure=no (computed from primary tables) |
| PMID:35177608 / PMC8854701 / DOI:10.1038/s41467-022-28568-2 (Yamaguchi 2022, normal endometrium) | `41467_2022_28568_MOESM7_ESM.zip` (`source_data_07`, `source_data_08`) | All 32 donors (`S1`–`S32`, ages `21` upwards) with exact driver burden per gland, age, cumulative menstrual cycles, parity, clinical indication, and cancer flag (e.g., `S1` age 21: `0.3678`; `S2` age 22: `0.1693`) | CC-BY Springer ESM `https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-28568-2/MediaObjects/41467_2022_28568_MOESM7_ESM.zip` | `[V]` from_figure=no (verbatim source data) |
| PMID:41062696 / PMC12611758 / DOI:10.1038/s41586-025-09584-w (Lawson 2025, oral epithelium) | Data Availability + `MOESM3..MOESM9.xlsx` (`MOESM5` `dNdScv_output_oral_epithelium`) | Cohort `N=1,042` TwinsUK donors (median 68y, range 21-91y, 79% female, 37% smokers, 332 twin pairs, `341,682` mutations, `49` selected genes: `46` oral + `3` blood contamination). **Donor-level age metadata is controlled by TwinsUK (`EGAC00001000274`, `EGAD00001015618-1015623`)** -> `BLOCKED_ACCESS` for per-donor ages; top 15 CC-BY oral `dNdScv` genes included from `MOESM5` | NCBI PMC OA XML (`PMC12611758`) + CC-BY Springer ESMs (`MOESM3..MOESM9`) | `[V]` from_figure=no |
| PMID:30337457 / PMC6298579 / DOI:10.1126/science.aau3879 (Martincorena 2018, normal oesophagus) | Results text | 9 healthy organ donors aged 20-75y, `844` samples, `8,919` coding mutations, `14` selected genes, `2,055` `NOTCH1` coding mutations (~120/cm2; `25-42%` of cells overall; `30-80%` in middle-aged/older donors); `TP53` ~35/cm2 (`dN/dS` ~150 truncating, ~50 missense); global 74-gene `dN/dS` `2.2` missense, `8.6` truncating. Per-donor Table S1 on PMC `/bin/` -> `BLOCKED_ACCESS` | NCBI PMC OA XML (`PMC6298579`) | `[V]` from_figure=no |
| PMID:25999502 / PMC4471149 / DOI:10.1126/science.aaa6806 (Martincorena 2015, normal eyelid skin) | Results text | 4 donors aged 55-73y, `234` biopsies, `~20%` of normal skin cells with `NOTCH1` driver, `0.27` driver mutations/cell, `2-6` coding mutations/Mb/cell. Per-donor supplement on PMC `/bin/` -> `BLOCKED_ACCESS` | NCBI PMC OA XML (`PMC4471149`) | `[V]` from_figure=no |

## Search record

All queries were executed via NCBI PubMed & PMC E-utilities (`<= 2 req/s`, `2026-11-30`, terms of use `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`) and CC-BY Springer Nature ESM URLs (`static-content.springer.com/esm/`).

- **Verified open-access per-donor datasets obtained:**
  1. Coorens 2025 (`PMID:40108450`, `PMC11981919`) — `MOESM1_ESM.xlsx` downloaded cleanly; full 30-donor table reconstructed directly from Supplementary Tables 1, 2, and 6.
  2. Yamaguchi 2022 (`PMID:35177608`, `PMC8854701`) — `MOESM7_ESM.zip` (Source Data) downloaded cleanly; full 32-donor table extracted directly from `source_data_07` & `source_data_08`.
- **Lawson 2025 (`PMID:41062696`, `PMC12611758`) explicit check for donor-level age:**
  - Downloaded and inspected all 7 open CC-BY supplementary Excel files (`MOESM3` through `MOESM9`) and read the full Data Availability & Code Availability sections in `PMC12611758.xml`.
  - Confirmed that `MOESM9` maps only CRAM/EGA sample accessions (`EGAN...` / `PD...`) without donor ages, and Data Availability states verbatim: *"Data access for EGAD00001015618..1015623 is managed by TwinsUK (EGAC00001000274)... Patient metadata are managed by TwinsUK."* Therefore per-donor ages for Lawson 2025 are **not** publicly available (`BLOCKED_ACCESS_CONTROLLED_TWINSUK_EGA`).
- **`BLOCKED_ACCESS` entries (zero paywall/login/anti-bot bypass):**
  1. Martincorena 2018 (`PMC6298579`) and Martincorena 2015 (`PMC4471149`) Science supplementary Excel Table S1 files on PMC `/bin/` returned an anti-bot HTML challenge -> `BLOCKED_ACCESS` (not bypassed).
  2. Yokoyama 2019 (`PMID:30602793`, `DOI:10.1038/s41586-018-0811-x`, oesophagus) and Lee-Six 2019 (`PMID:31645730`, `DOI:10.1038/s41586-019-1672-7`, colon) and Moore 2021 (`PMID:34433962`, `DOI:10.1038/s41586-021-03822-7`) have no PMC ID -> `BLOCKED_ACCESS` (paywalled, not bypassed).

## Opposite findings

Contrary, null, and complicating biological findings retrieved with equal effort:
1. **Cancer-protective / benign positive selection decoupling driver share from malignancy:** In Martincorena 2018 (`PMC6298579`), `NOTCH1` is mutated in `30-80%` of middle-aged and older normal oesophageal epithelium (`25-42%` overall across 9 donors) versus only `~10%` of oesophageal squamous cell carcinomas (ESCCs)—implying `NOTCH1`-mutant clones dominate normal tissue yet appear *less* likely to progress to ESCC than `NOTCH1`-wildtype cells. Similarly, in Martincorena 2015 (`PMC4471149`), the largest clones in normal sun-exposed skin carried activating `FGFR3` mutations associated with benign seborrheic keratosis rather than invasive cSCC.
2. **Marked inter-donor heterogeneity and zero-driver older donors:** In Coorens 2025 (`MOESM1` normal stomach), several middle-aged healthy donors had `0` driver-mutated glands across sampled WGS glands (`PD41752` age 55: `0/5`; `PD42794` age 53: `0/9`), and even among gastric-cancer patients `PD41759` (age 59) had `0/23` driver-mutated normal glands and `PD42789` (age 52) had `0/16`—while younger healthy donor `PD41754` (age 31) already had `1/4` (`25%`) and `PD41753` (age 67) had `6/10` (`60%`), exceeding older donor `PD42787` (age 75, `5/20 = 25%`). In Martincorena 2015, a single donor contributed `39%` of all `NOTCH2` mutations (`q = 0.0005` inter-individual heterogeneity).
3. **Blood-clone contamination in buccal swabs:** Lawson 2025 (`PMC12611758`) explicitly found that 3 of 49 positively selected genes in buccal swabs (`DNMT3A`, `TET2`, `FOXP1`) originated from infiltrating blood leukocytes (clonal haematopoiesis) rather than oral epithelium, proving that unadjusted bulk buccal mutant share can conflate epithelial and haematopoietic clones.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- **Bridge to C3 (per-gene selection `dN/dS` in normal tissue):** `Lawson2025_MOESM5.xlsx` (already retrieved under CC-BY) contains full `dNdScv` output tables for **both** normal oral epithelium (`dNdScv_output_oral_epithelium`, top 15 included in `results/ext_a4_epithelium_donors.json`) and normal blood (`dNdScv_output_blood`), which can serve a future C3 package without needing TwinsUK per-donor ages.
- Open question for the owner / main session: because Coorens 2025 normal stomach (`12` healthy donors, ages `23-75`) is completely open-access at per-donor gland level while Lawson 2025 donor ages require a TwinsUK EGA application (`EGAC00001000274`), should the main session evaluate Coorens 2025 non-cancer donors as a second open glandular epithelium alongside endometrium for `U3`?
