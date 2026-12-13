# Pre-registration: OrgaGemma v3.1 (v3 rows plus one calibration step per source) against US SEER data at diagnosis (Hudock 2023)

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only. No clinical claim.
This file is committed alone, before the source file is downloaded.

## Why
OrgaGemma v3 failed its registered test against a Japanese autopsy registry (gain +0.003, 95 % interval
[−0.034, +0.040]; `results/orgagemma_v3_sites_20261208_facts.md`). By that pre-registration v3 is not retouched on
that source and a further version needs another fresh source. An exploratory look at the two used sources
(`protocol/AMENDMENTS.md`, 2026-12-08, 06:20 UTC) suggested why: each source has its own level for each site
(autopsy finds more lung, less brain and bone), which a no-model profile taken from the source knows and the model
cannot. The owner asked on 2026-12-08 for improvement loops with realistic, even modest, goals.

**Modest goal of v3.1:** on a third source, never used here, with the site levels learnt on the other primaries of
that source, be closer to the source than a profile that carries no primary-specific information.

## The model, frozen
- Rows: `results/orgagemma_v3_metastatic_rows.psv` (sha256 `5ceb64bb…`), unchanged since the v3 test. The
  colorectum row is the sum of the colon and rectum patient counts.
- Calibration step, fixed in `sim/orgagemma_v31_sites.py` (sha256 `2d84b49c…`): for a primary p and a site s,
  factor = geometric mean, over the OTHER tested primaries q that keep site s, of
  (source share of q at s + 0.001) / (v3 share of q at s + 0.001); shares are over the kept sites of q.
  Calibrated row of p = v3 row of p times its factors, renormalised. The source row of p is never used for p.
- No weight is set by hand. Nothing is fitted to the new source outside this leave-one-primary-out step, which
  uses exactly the rows the no-model profile uses.

## The source
Hudock NL, et al. Commun Med 2023;3:76, doi:10.1038/s43856-023-00304-x, PMC10224927, CC BY 4.0. Supplementary
Data 3 (`43856_2023_304_MOESM4_ESM.xlsx`). As described by its information sheets: SEER*Stat 8.4.0 rate session,
SEER 9 registries (November 2020 submission), malignant cases, diagnoses 2010-2018, ages 0 to 84, filter
"SEER Combined Mets at DX-<site> (2010+) = Yes". Sheets `Liver Met`, `Lung Met`, `Bone Met`, `Brain Met`.

## What has been read so far
- Of the source: the layout of the four sheets and the labels of 14 blocks, reported by a screening agent that
  relayed no site value. The agent says it saw some result sentences and all-cancer totals while screening; none
  reached the writer. The writer has not downloaded or opened the file.
- The same agent screened other papers (Chen 2021, Singh 2020, Zhang 2026, Huang 2020, Parker, Knapp) and relayed
  their layouts and cohort sizes only. They are not used here.
- The two used sources (Hara 2025, Riihimäki 2018), from which the calibration idea came, and MSK-MET, the model's
  own source.

## What is tested
- **Primaries, by exact block label:** oesophagus `Esophagus`; stomach `Stomach`; colorectum `Colon and Rectum`;
  liver `Liver and Intrahepatic Bile Duct`; pancreas `Pancreas`; lung `Lung and Bronchus`; skin melanoma
  `Melanoma of the Skin`; breast `Breast`; corpus uteri `Corpus Uteri`; ovary `Ovary`; prostate `Prostate`;
  bladder `Urinary Bladder`; kidney `Kidney and Renal Pelvis`. A primary is tested if its block exists in each of
  the four sheets and it has at least 100 source records over its kept sites. Expected: 13. **Fewer than 10
  testable primaries: no verdict**, and that is reported as such.
- **Sites.** Liver, lung, bone, brain. A primary's own organ is dropped (liver for liver, lung for lung).
- **Counts.** For a primary and a site, the sum of the `Count` cells of its block over ages and years.
- **Measure.** Total-variation distance (TV) between profiles renormalised over the kept sites. Per primary:
  1. gain against the no-model profile = TV(mean of the other tested primaries' source profiles, source row)
     − TV(calibrated v3 row, source row); this is the comparator of the v2 and v3 tests;
  2. gain against the calibrated common row = TV(the same calibration applied to the mean of the v3 rows, the
     same for every primary, source row) − TV(calibrated v3 row, source row).
- **Verdict.** For each of the two gains: mean over the tested primaries, 95 % percentile-bootstrap interval over
  primaries, 10,000 draws, seed 0. **PASS if both lower bounds are above 0. Otherwise FAIL.** No other analysis
  changes the verdict. The second condition is there so that the calibration alone cannot pass.

## Reported, not gates
- The plain v3 rows against the no-model profile (the form of the failed v3 test), and calibrated minus plain.
- The factors learnt per primary and site; the mean distance between calibrated row and source row.
- Gain, source profile and number of source records per primary, with the primaries that lose.
- Parse checks per sheet: number of blocks, years per block (9 expected), `Count` cells per year (85 expected). A
  column counted twice for every block would not change any profile.

## Preflight (rule and result in `protocol/AMENDMENTS.md`, 2026-12-08)
`sim/orgagemma_v31_preflight.py` (sha256 `f8e5b342…`), 2,000 simulated worlds per kind, decision **REGISTRABLE**
by the rule fixed before the run:
- nothing primary-specific to find, or a model with nothing primary-specific (five kinds of null world): the test
  passes at most 3.8 % of the time with 13 primaries, 4.0 % with 10;
- a source that follows the model, with its own site levels and the disagreement seen on the used sources: the
  test passes 90.7 % of the time with 13 primaries, 80.3 % with 10;
- 1.5 times that disagreement: 65 %; twice: 44 %; three of thirteen primaries answering to another disease: 34 %.

On four sites the two used sources gave calibrated gains of +0.035 (autopsy registry) and +0.16 (Swedish
registry); neither is a test. The simulated alternative sits between them (+0.10). If the new source behaves like
the autopsy registry, the chance of a pass is well under 90 %. A failure therefore leaves open a small real gain.

## What follows, fixed now
- **PASS:** v3.1 (v3 rows plus this calibration step) becomes OrgaGemma's metastatic layer, with its limit said
  each time: it needs the site levels of the source it is applied to, and it was tested on four sites at
  diagnosis. v2 and plain v3 stay marked as failed. The v4 loop opens: one more piece of information per patient
  (a driver gene or the subtype), goal +0.01 of AUROC over "primary alone" on patients never used, registered
  before any look.
- **FAIL:** v3.1 is not claimed to be better than a profile without primary-specific information. No retouch on
  this source. Three independent sources will then have been used; a further version needs a new idea and a fourth
  fresh source. v4 does not open by this file; opening it anyway is the owner's decision.
- Either way the per-primary table is published.

## Limits known now
- SEER records metastases present at diagnosis, to four sites only; MSK-MET counts metastases at any time. Sites
  that appear late (brain, bone) can be rarer in SEER; the calibration step absorbs a level common to all
  primaries, not a difference that depends on the primary.
- v3.1 is not a stand-alone predictor: it borrows the site levels from the source it is tested on. The
  comparators borrow the same rows.
- The calibration idea came after seeing the failed v3 test and the two used sources. That is why it is tested on
  a third source, once.
- Labels differ a little: SEER's kidney block includes the renal pelvis; colon and rectum are one block; SEER
  counts cases, with no first-primary rule stated; ages 85 and over are absent.
- 13 primaries at most; the first comparator is built from the source itself, a strong comparator.
- A pass does not test OrgaGemma's "escape" score or any mechanism.

## Order
1. This file is committed alone.
2. Download of the supplementary file into its own directory; sha256 recorded.
3. One run: `python3 -I -B sim/orgagemma_v31_sites.py --run <43856_2023_304_MOESM4_ESM.xlsx> results/orgagemma_v31_seer_20261208.json`.
   If the parser stops (layout different from the description), the parser is corrected without reading any site
   value, the correction is committed, and this is said in the facts file.
4. A facts file whatever the result.
