# Pre-registration: OrgaGemma v3 metastatic-site rows against a fresh independent source (Hara 2025, Japanese autopsy registry)

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only. No clinical claim.
This file is committed alone, before the source file is downloaded.

## Why
OrgaGemma v2 (full MSK-MET rows) failed narrowly against the Swedish registry (Riihimäki 2018): gain +0.112,
95 % interval [−0.008, +0.231], 4 of 5 primaries; the oesophagus lost because MSK-MET's row mixes oesophagus and
stomach. The owner asked on 2026-12-08 for a v3 loop with a realistic, even modest, goal.

**Modest goal of v3:** on a source never used here, be closer to the source than a no-model profile, with the
95 % interval of the mean gain above 0.

## The model, frozen
`results/orgagemma_v3_metastatic_rows.psv` (sha256 `5ceb64bb…`), built by `sim/orgagemma_v3.py` (sha256 `ebcb67a0…`)
from MSK-MET (cBioPortal `msk_met_2021`, ODbL). Three changes over v2, fixed before the source was chosen:
1. a row counts patients with a recorded distant metastasis at a site, not the sites of sequenced biopsies;
2. a primary is an anatomical site with its ICD-10 code (oesophagus without stomach, colon without rectum, liver
   with intrahepatic bile ducts);
3. every primary with at least 100 metastatic patients has a row (18 rows).
No weight is set by hand. Nothing in v3 was fitted to any independent source.

## The source
Hara A, et al. Oncology 2025;103:655-666, doi:10.1159/000542684, PMC12324694, CC BY-NC 4.0. Japanese nationwide
autopsy registry, 1993-2021, 332,195 autopsies, 76 primaries by ICD-10, 48 organs. File: supplementary spreadsheet
`Supplementary_material-Suppl.1-s1.xlsx` from the Europe PMC supplementary zip.

## What has been read so far
- Of the source: its layout, the labels and ICD-10 codes of 24 rows and their numbers of autopsies, reported by a
  screening agent that printed no site value. The agent says it saw some frequencies while screening; none reached
  the writer. The writer has not downloaded or opened the file.
- The v2 result against Riihimäki 2018, already published in this repository.
- MSK-MET, the model's own source.

## What is tested
- **Primaries.** A v3 primary is tested if the source has a row for each of its ICD-10 codes (column B, exact
  text) and at least 300 autopsies in total. Mapping, fixed in `sim/orgagemma_v3_sites.py` (sha256 `b6608836…`):
  oesophagus C15; stomach C16; colon = C18.0 + C18.2 + C18.4 + C18.6 + C18.7 + C18.8 (appendix left out); rectum
  C19_C20; liver C22; gallbladder C23; pancreas C25; lung C34; breast C50; corpus uteri C54; ovary C56; prostate
  C61; kidney C64; bladder C67; thyroid C73; and mesothelioma C45 and testis C62 if rows with exactly these codes
  exist. Expected: 15 primaries, 17 at most. The v3 skin melanoma row is not tested: the source has one row for all
  skin cancers.
- **Sites.** Liver, lung, bone, peritoneum, brain (source columns `m_Liver`, `m_Trachea.Bronchus.Lungs`,
  `m_Bone.Bone_marrow`, `m_Peritoneum.mesentery`, `m_Brain_N`). The source has no lymph-node column. A primary's
  own organ is dropped (liver for liver, lung for lung). Profiles are renormalised over the kept sites.
- **Measure.** Per primary, gain = TV(no-model profile, source row) − TV(v3 row, source row), where TV is the
  total-variation distance and the no-model profile is the mean of the other tested primaries' source profiles.
  This is the form of the v2 test.
- **Verdict.** Mean gain over the tested primaries; 95 % percentile-bootstrap interval over primaries, 10,000
  draws, seed 0. **PASS if the lower bound is above 0. Otherwise FAIL.** No other analysis changes the verdict.

## Reported, not gates
- v3 against the pooled profile of its own rows.
- On the primaries that v2 also has (oesophagus, colon, lung, liver, pancreas, breast, prostate, ovary, corpus
  uteri): v2 against the no-model profile, v3 against the no-model profile, v3 against v2.
- Seven sites: pleura and adrenal added (patient counts of the v3 file).
- Gain, source profile and number of source records per primary; parse checks (number of cells read, share of
  cells whose bracket value equals count over autopsies).

## Preflight (rule and result in `protocol/AMENDMENTS.md`, 2026-12-08)
`sim/orgagemma_v3_preflight.py`, 2,000 simulated worlds per kind, decision **REGISTRABLE** by the rule fixed
before the run:
- no primary-specific truth (four kinds of null world): the test passes at most 4.2 % of the time with 15
  primaries;
- a source that disagrees with the model as much as the Swedish registry disagreed with v2 (mean distance 0.168):
  the test passes 98.9 % of the time with 15 primaries (99.1 % with 17);
- 1.5 times that disagreement: 84 %; twice: 63 %; three of fifteen primaries answering to another disease: 57 %.

The test answers about a source that agrees with MSK-MET about as well as the Swedish registry did. A failure
leaves open a source that disagrees twice as much, or several mismatched primaries.

## What follows, fixed now
- **PASS:** v3 replaces v2 as OrgaGemma's metastatic layer (v2 kept, marked superseded). The v4 loop opens: one
  more piece of information per patient (a driver gene or the subtype), goal +0.01 of AUROC over "primary alone"
  on patients never used, registered before any look.
- **FAIL:** v3 is not claimed to be better than a no-model profile. No retouch of v3 on this source. A further
  version needs another fresh source. v4 does not open.
- Either way the per-primary table is published, with the primaries that lose.

## Limits known now
- The source counts direct invasion together with distant metastasis, at autopsy. Neighbouring organs (peritoneum
  for stomach, liver for gallbladder) are inflated compared with a clinical count.
- Japan: oesophageal cancer is mostly squamous there, MSK-MET's is mostly adenocarcinoma; stomach and liver cancers
  differ in cause and stage. A loss on such rows would be a mismatch of populations as much as of the model.
- The source's authors say brain and bone are under-ascertained at autopsy.
- 15 to 17 primaries; five sites; the no-model profile is built from the source itself, a strong comparator.
- A pass shows that MSK-MET's primary-specific patterns are found in another country and another kind of record.
  It does not test OrgaGemma's "escape" score or any mechanism.
- The source's licence is non-commercial: the extracted counts are stored for research with attribution; the file
  itself is not redistributed.

## Order
1. This file is committed alone.
2. Download of the supplementary zip into its own directory; sha256 recorded.
3. One run: `python3 -I -B sim/orgagemma_v3_sites.py --run <Suppl.1-s1.xlsx> results/orgagemma_v3_sites_20261208.json`.
   If the parser stops (layout different from the description), the parser is corrected without reading any site
   value, the correction is committed, and this is said in the facts file.
4. A facts file whatever the result.
