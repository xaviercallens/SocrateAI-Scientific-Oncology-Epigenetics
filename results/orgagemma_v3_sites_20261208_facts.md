# OrgaGemma v3 metastatic-site rows against a Japanese autopsy registry (Hara 2025): FAIL; v3 is no closer than a no-model profile, and clearly closer than v2

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only, no clinical use.

- Rules: `protocol/ORGAGEMMA-V3-SITES-PREREG.md` (`44c5e64`), committed before the source file was downloaded.
- Preflight: REGISTRABLE (`protocol/AMENDMENTS.md`, 2026-12-08).
- Code: `sim/orgagemma_v3_sites.py` (sha256 `b6608836…`), committed before the download; it read the real file at
  the first attempt, no correction. Model rows: `results/orgagemma_v3_metastatic_rows.psv` (sha256 `5ceb64bb…`).
- Result: `orgagemma_v3_sites_20261208.json` (with the extracted counts); log `orgagemma_v3_sites_20261208_log.txt`.
  Run once, 2026-12-08 06:17 UTC.
- Source: Hara A, et al. Oncology 2025;103:655-666, doi:10.1159/000542684, PMC12324694, CC BY-NC 4.0. File
  `Supplementary_material-Suppl.1-s1.xlsx`, sha256 `ffa58f88…`. Parse check: 76 rows, 48 organ columns, 3,648
  cells read, and in all 3,648 the bracket value equals count over autopsies.

## Verdict (pre-registered)
v3 row against the no-model profile (mean of the other tested primaries' source rows), total-variation gain,
mean over 16 primaries, 95 % bootstrap interval (10,000 draws, seed 0):

**+0.003, interval [−0.034, +0.040]. The lower bound is below 0: FAIL.** v3 is closer for 9 of 16 primaries.

| primary | gain | source records (kept sites) | MSK-MET patients |
|---|---|---|---|
| Ovary | +0.127 | 6,337 | 1,053 |
| Gallbladder | +0.089 | 8,070 | 144 |
| Colon | +0.082 | 15,290 | 1,862 |
| Thyroid | +0.078 | 2,460 | 339 |
| Pancreas | +0.076 | 30,666 | 1,551 |
| Prostate | +0.046 | 7,095 | 1,353 |
| Corpus uteri | +0.024 | 2,873 | 833 |
| Rectum | +0.020 | 8,364 | 707 |
| Kidney | +0.017 | 5,816 | 307 |
| Stomach | −0.017 | 37,729 | 398 |
| Breast | −0.040 | 9,485 | 1,604 |
| Lung | −0.057 | 46,366 | 3,284 |
| Testis | −0.077 | 672 | 292 |
| Bladder | −0.084 | 5,343 | 447 |
| Liver | −0.114 | 24,831 | 431 |
| Oesophagus | −0.123 | 10,682 | 223 |

Tested by the rule: the 15 expected primaries and the testis (row C62 exists). Mesothelioma is not tested: the
source has no row with code C45.

## Reported, not gates
| comparison (TV gain) | mean | 95 % interval | primaries positive |
|---|---|---|---|
| v3 minus no-model profile (the verdict) | +0.003 | [−0.034, +0.040] | 9/16 |
| v3 minus the pooled profile of its own rows | +0.038 | [+0.008, +0.068] | 10/16 |
| **v2 minus no-model profile**, 9 shared primaries | −0.118 | [−0.186, −0.045] | 1/9 |
| v3 minus no-model profile, the same 9 | +0.002 | [−0.054, +0.057] | 5/9 |
| **v3 minus v2**, the same 9 | **+0.121** | [+0.038, +0.204] | 6/9 |
| v3 minus no-model profile, seven sites (pleura, adrenal added) | −0.017 | [−0.047, +0.014] | 6/16 |

- **v2 is clearly worse than a no-model profile on this source** (8 of 9 primaries lose).
- **The three v3 changes help:** v3 is closer than v2 by 0.12 on average (interval above 0). Reported, not a gate.
- v3's primary-specific rows do better than v3's own average row: the model does carry primary-specific
  information that this source shares. It does not carry more than the source's own average carries.

## What the profiles show (the writer's reading after the result, not a test)
- The source puts far more weight on the lung than MSK-MET does, for nearly every primary (oesophagus 0.47
  against 0.22; breast 0.32 against 0.17; prostate 0.30 against 0.13; pancreas 0.28 against 0.17), and less on
  brain and bone (breast bone 0.25 against 0.36; prostate bone 0.42 against 0.59).
- Three known reasons, all named before the run: the source counts direct invasion with metastasis (the lung
  column is "trachea, bronchus, lungs", next to the oesophagus); autopsy finds lung deposits that clinical
  follow-up misses; the source's authors say brain and bone are under-ascertained at autopsy.
- A no-model profile built from the source itself knows these source-wide levels. The model cannot: it brings
  MSK-MET's levels. This is the systematic disagreement that the preflight named as not simulated.
- The oesophagus loses again, as against the Swedish registry: here the row is no longer mixed with the stomach,
  so the earlier explanation (mixed row) is not enough. Squamous cancer in Japan against adenocarcinoma at MSK, and
  invasion of the airways, are candidates.

## What follows, by the pre-registration
- v3 is not claimed to be better than a no-model profile. No retouch of v3 on this source.
- A further version needs another fresh source. The v4 loop (one more piece of information per patient) does not
  open.

## Limits
- 16 primaries, five sites. The no-model profile comes from the source itself: a strong comparator.
- Autopsy, invasion counted, Japan, 1993-2021, against sequenced patients of one US centre: populations, disease
  stage and counting all differ.
- MSK-MET rows for gallbladder (144 patients), oesophagus (223), testis (292) and kidney (307) are small.
- A screening agent saw some frequencies of the source before the rules were written; it reported none.
- The source's licence is non-commercial: the extracted counts in the result file are for research, with
  attribution; the spreadsheet is not redistributed.
