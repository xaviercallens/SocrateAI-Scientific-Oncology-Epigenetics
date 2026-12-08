# Pre-registration: OrgaGemma v4 (the tumour subtype added to the primary) on held-out MSK-MET patients

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only. No clinical claim.
This file is committed alone, before any metastatic site is read together with a subtype.

## Why
The registered pass of v3.1 (`results/orgagemma_v31_seer_20261208_facts.md`) opened the v4 loop: one more piece
of information per patient. The owner asked on 2026-12-08 for loops with realistic, even modest, goals.

**Modest goal of v4:** inside a primary, where the primary alone says nothing, the subtype ranks patients for a
metastatic site at least 0.01 of AUROC better than chance, on patients never fitted.

## The model, frozen
`sim/orgagemma_v4.py` (sha256 `4205d249…`).
- Extra information: the column `SUBTYPE` of MSK-MET (41 primary-subtype pairs over the 18 v3 primaries; 13
  primaries have at least two subtypes). Chosen from column names and sizes only. Columns that describe the
  sequenced sample or count metastases are not used: they would leak the outcome.
- For a patient of primary p and subtype t, the score for a site is
  (training patients of t with the site + 20 × share of the site in the training patients of p) / (training
  patients of t + 20). A subtype unseen in training gets the primary's share.
- "Primary alone": the share of the site in the training patients of p.
- Nothing is fitted on the test patients. No weight is set by hand.

## The data
MSK-MET (cBioPortal `msk_met_2021`, ODbL), `data_clinical_sample.txt` (sha256 `ff04df09…`): the 15,330 patients of
the 18 v3 primaries with a recorded distant metastasis in one of the six v3 sites. Split fixed by a hash of the
patient identifier (salt `orgagemma-v4-split-20261208`): 4,675 test patients, 10,655 training patients. No patient
meets two primary rules.

## What has been read so far
- Column names; the number of patients per primary, per subtype and per side of the split.
- The site shares per primary over all patients (the v3 rows, published).
- **Never: a metastatic site together with a subtype.**
- The article that published these patients (Nguyen et al., Cell 2022) describes differences of metastatic
  pattern between tumour types and subtypes. The writer knows this. A pass would therefore not be a discovery:
  it would measure a size, on patients set aside.

## What is tested
- **Sites.** Liver, distant lymph node, lung, bone, peritoneum, brain. A primary's own organ is left out (liver
  for liver, lung for lung).
- **Measure.** For each site, AUROC of the v4 score over pairs of test patients **of the same primary** (one with
  the site, one without; ties count half). "Primary alone" gives exactly 0.5 there. Primaries with a single
  subtype stay in the count, with 0.5 for each of their pairs. Gain = mean over the six sites of (AUROC − 0.5).
- **Verdict.** 95 % percentile-bootstrap interval over test patients, 10,000 draws, seed 0. **PASS if the gain is
  at least +0.01 and the lower bound is above 0. Otherwise FAIL.** No other analysis changes the verdict.

## Reported, not gates
- **The earlier goal.** The v3 and v3.1 pre-registrations announced "+0.01 of AUROC over primary alone". Read
  with all primaries together, that goal is out of reach by construction (first preflight: +0.004 expected when
  the subtype matters). It is not changed: the pooled gain is reported as "reached" or "not reached".
- AUROC within the primary per site; per primary with at least two subtypes among its test patients (sites with
  at least 10 patients with and 10 without).
- The table of the 41 pairs: training and test patients, share for the primary, v4 score, per site.

## Preflights (rules and results in `protocol/AMENDMENTS.md`, 2026-12-08)
Simulated worlds keep the real patients (primary, subtype, split) and draw their sites; tau is the spread of the
subtype shift on the log-odds scale (0.35: a typical subtype has odds about 1.4 times above or below its primary).
- First design, all primaries together (`sim/orgagemma_v4_preflight.py`, sha256 `0ff5a1f9…`): **NOT REGISTRABLE**.
- Second design, within the primary (`sim/orgagemma_v4_within_preflight.py`, sha256 `24c9e1c1…`): **REGISTRABLE**.
  The null passes in 0 of 1,000 worlds. tau 0.35: 400 of 400 worlds pass (expected gain +0.026). tau 0.25: 97 %.
  tau 0.15: 38 %.
- The effect size is an assumption, not a cited estimate; this is said in the rule. A weak real effect would
  fail most of the time.
- Two designs were studied before any data was read; there is no third.

## What follows, fixed now
- **PASS:** the v4 rows (primary × subtype), refitted on all patients with the same rule
  (`--write`, `results/orgagemma_v4_subtype_rows.psv`), are added to OrgaGemma with this label each time:
  "validated on held-out patients of the same centre; not tested on another source", and with the two sizes
  (gain within the primary; pooled gain). Next loop: the subtype rows against a fresh source that records
  histology, registered before any look.
- **FAIL:** the v4 rows are not added and the subtype is not claimed to help. No other piece of information is
  tried on this test set without the owner's word, because the test set would be used twice.
- Either way the tables are published.

## Limits known now
- An internal hold-out of one centre, not an external validation. The test patients' sites were already counted
  per primary in the v3 rows; here both arms are fitted on the training patients only.
- Pairs are counted, so large primaries weigh most (lung, colon, breast, pancreas, prostate); prostate, kidney,
  oesophagus, gallbladder and mesothelioma have a single subtype and can only pull the result towards 0.5.
- The subtype labels are the centre's own (histology, receptors, microsatellite status); some may be known only
  after diagnosis.
- AUROC measures ranking, not whether the shares are right.
- A pass does not test OrgaGemma's "escape" score or any mechanism.

## Order
1. This file is committed alone.
2. One run: `python3 -I -B sim/orgagemma_v4.py --run <data_clinical_sample.txt> results/orgagemma_v4_subtype_20261208.json`.
3. A facts file whatever the result.
4. After a pass only: `--write`.
