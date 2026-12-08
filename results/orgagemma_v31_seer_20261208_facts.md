# OrgaGemma v3.1 (v3 rows plus one calibration step per source) against US SEER data at diagnosis (Hudock 2023): PASS; on this source the v3 rows alone do as well, the calibration step adds nothing

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only, no clinical use.

- Rules: `protocol/ORGAGEMMA-V31-SEER-PREREG.md` (`827163d`), committed alone before the source file was downloaded.
- Preflight: REGISTRABLE (`protocol/AMENDMENTS.md`, 2026-12-08, 06:53 UTC).
- Code: `sim/orgagemma_v31_sites.py` (sha256 `2d84b49c…`), written from the layout only and committed before the
  download; it read the real file at the first attempt, no correction. Model rows:
  `results/orgagemma_v3_metastatic_rows.psv` (sha256 `5ceb64bb…`), unchanged since the v3 test.
- Result: `orgagemma_v31_seer_20261208.json` (with the extracted counts); log `orgagemma_v31_seer_20261208_log.txt`.
  Run once, 2026-12-08 06:54 UTC.
- Source: Hudock NL, et al. Commun Med 2023;3:76, doi:10.1038/s43856-023-00304-x, PMC10224927, CC BY 4.0,
  Supplementary Data 3, file `43856_2023_304_MOESM4_ESM.xlsx`, sha256 `528cdcfd…`. SEER 9 registries, diagnoses
  2010-2018, ages 0 to 84, metastasis recorded at diagnosis.
- Parse checks, as expected: in each of the four sheets 14 blocks, 9 years per block, 85 `Count` cells per year.
  In each sheet the 13 tested blocks add up exactly to the `All Sites` block (55,104 liver, 39,953 lung, 50,380
  bone, 20,719 brain): every count was read once.

## Verdict (pre-registered): PASS
13 primaries, four sites (liver, lung, bone, brain), own organ dropped. Total-variation gain, mean over primaries,
95 % bootstrap interval (10,000 draws, seed 0). Both conditions had to hold.

| condition | mean gain | 95 % interval | primaries positive |
|---|---|---|---|
| 1. calibrated v3 row against the no-model profile | **+0.147** | [+0.105, +0.198] | 13/13 |
| 2. calibrated v3 row against the calibrated common row | **+0.144** | [+0.096, +0.200] | 13/13 |

| primary | gain (1) | gain (2) | source records (kept sites) |
|---|---|---|---|
| Prostate | +0.382 | +0.399 | 10,299 |
| Pancreas | +0.280 | +0.280 | 17,425 |
| Lung | +0.158 | +0.190 | 58,492 |
| Kidney | +0.145 | +0.152 | 7,415 |
| Colorectum | +0.141 | +0.141 | 20,679 |
| Skin melanoma | +0.135 | +0.111 | 2,870 |
| Stomach | +0.129 | +0.127 | 4,559 |
| Corpus uteri | +0.118 | +0.082 | 1,800 |
| Breast | +0.117 | +0.148 | 13,379 |
| Bladder | +0.115 | +0.097 | 2,027 |
| Ovary | +0.095 | +0.062 | 2,027 |
| Liver | +0.050 | +0.035 | 2,904 |
| Oesophagus | +0.041 | +0.042 | 4,237 |

No primary loses. All 13 expected primaries were testable.

## Reported, not gates
| comparison | mean | 95 % interval | primaries positive |
|---|---|---|---|
| **plain v3 rows** against the no-model profile (the form of the failed v3 test) | +0.157 | [+0.105, +0.216] | 13/13 |
| calibrated minus plain | −0.010 | [−0.028, +0.007] | 6/13 |

- Mean distance between calibrated row and source row: 0.124.
- Factors learnt, about the same for every primary: brain × 0.52, bone × 0.87, liver × 0.89, lung × 1.02.

## What this says, and what it does not
- **The primary-specific patterns of the v3 rows are found in a US population registry**, for every primary
  tested. This is the first registered pass of OrgaGemma's metastatic layer.
- **The calibration step is not what makes the pass.** On this source the plain v3 rows are as close as the
  calibrated ones (difference −0.010, interval across 0). The step mattered on the autopsy registry only, and that
  was an exploratory look. Its usefulness is therefore not shown by this test; its harmlessness here is.
- The plain v3 figure on this source is a reported number, not a registered pass of plain v3: the registered test
  of plain v3 (autopsy registry) stays a FAIL.
- The picture over the three sources (only the last line is a registered pass): autopsy registry in Japan, plain
  v3 +0.003 (FAIL), with calibration +0.058 (exploratory); Swedish registry, plain v3 +0.175 (exploratory, source
  used for v2); SEER, v3.1 +0.147 (PASS), plain v3 +0.157 (reported).

## What follows, by the pre-registration
- v3.1 (v3 rows plus the calibration step) becomes OrgaGemma's metastatic layer, with its limit said each time:
  it needs the site levels of the source it is applied to, and it was tested on four sites at diagnosis.
- v2 and plain v3 stay marked as failed.
- The v4 loop opens: one more piece of information per patient (a driver gene or the subtype), goal +0.01 of
  AUROC over "primary alone" on patients never used, registered before any look.

## Limits
- SEER and MSK-MET are both US clinical records. The test shows agreement between a referral centre and a
  population registry in one country, not across countries or kinds of record. To the writer's knowledge New York
  is not among the SEER 9 registries, so few patients should be shared; this was not checked.
- Metastases at diagnosis, four sites, ages 0 to 84. Nothing is tested for lymph nodes, peritoneum or late spread.
- The first comparator is the mean of 12 other primaries' rows; a few very distinctive primaries (prostate with
  bone, pancreas and colorectum with liver) carry much of the mean, but all 13 gains are positive.
- The calibration idea came after seeing the failed v3 test and the two used sources.
- A screening agent saw some result sentences of the source's article before the rules were written; it relayed
  none.
- A pass does not test OrgaGemma's "escape" score or any mechanism.

## Multiplicity and null (added after review, REV-2026-12-08-08)
- One registered primary verdict (the gain over the comparator across the 13 primaries); no correction applies to a
  single verdict. The 13 per-primary gains and the comparison with plain v3 are descriptive and not corrected.
- The AUROC reference is the comparator named above (mean of the 12 other primaries' rows), not a random-row null. No
  shuffled-row control was run, so how much of the +0.147 any set of rows drawn from other primaries would give is
  measured only by that comparator.
