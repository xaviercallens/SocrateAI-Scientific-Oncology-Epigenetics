# OrgaGemma v4 (the tumour subtype added to the primary) on 4,675 held-out MSK-MET patients: PASS within the primary (+0.042 of AUROC); the earlier pooled goal of +0.01 is not reached (+0.009)

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only, no clinical use.

- Rules: `protocol/ORGAGEMMA-V4-SUBTYPE-PREREG.md` (`63e5f77`), committed alone before any metastatic site was
  read together with a subtype.
- Preflights (`protocol/AMENDMENTS.md`, 2026-12-08): first design (all primaries together) NOT REGISTRABLE; second
  design (within the primary) REGISTRABLE. No third design.
- Code: `sim/orgagemma_v4.py` (sha256 `4205d249…`). Run once, 2026-12-08 07:26 UTC.
- Result: `orgagemma_v4_subtype_20261208.json`; log `orgagemma_v4_subtype_20261208_log.txt`.
- Data: MSK-MET `data_clinical_sample.txt` (sha256 `ff04df09…`, ODbL). 15,330 metastatic patients of the 18 v3
  primaries; 10,655 fitted, 4,675 set aside by a hash of the patient identifier. Internal hold-out of one centre.

## Verdict (pre-registered): PASS
AUROC of the v4 score over pairs of test patients of the same primary, where "primary alone" gives exactly 0.5;
gain = mean over the six sites of (AUROC − 0.5); 95 % bootstrap interval over test patients (10,000 draws, seed 0).

**Gain +0.042, interval [+0.035, +0.049]. Goal +0.01: reached, interval above 0.**

| site | AUROC of v4 within the primary | test patients with the site / scored |
|---|---|---|
| Liver | 0.563 | 2,236 / 4,545 |
| Brain | 0.561 | 807 / 4,675 |
| Lung | 0.559 | 1,514 / 3,637 |
| Bone | 0.528 | 2,024 / 4,675 |
| Distant lymph node | 0.527 | 1,681 / 4,675 |
| Peritoneum | 0.513 | 1,609 / 4,675 |

## Reported, not gates
**The earlier goal (+0.01 with all primaries together): not reached.** Pooled gain +0.0088, interval
[+0.0067, +0.0110]. The first preflight had said this goal was out of reach by construction.

| site | AUROC, primary alone | AUROC, v4 | gain |
|---|---|---|---|
| Liver | 0.748 | 0.760 | +0.012 |
| Distant lymph node | 0.720 | 0.728 | +0.008 |
| Lung | 0.701 | 0.723 | +0.022 |
| Bone | 0.790 | 0.792 | +0.002 |
| Peritoneum | 0.811 | 0.812 | +0.001 |
| Brain | 0.768 | 0.776 | +0.008 |

Per primary with at least two subtypes among its test patients (mean over the sites that can be scored):
breast 0.60 (472 test patients); corpus uteri 0.58 (248); stomach 0.57 (116); ovary 0.56 (325); testis 0.56 (111);
liver 0.55 (130); thyroid 0.54 (105); pancreas 0.53 (466); lung 0.53 (1,038); rectum 0.52 (198); colon 0.51 (581);
bladder 0.51 (135); skin melanoma 0.50 (108). Single values under 0.5 exist (stomach, bone: 0.41; lung,
peritoneum: 0.46): small numbers, not corrected for the number of comparisons.

Largest shifts learnt in training (share for the subtype against share for the primary):
neuroendocrine pancreas, liver 0.96 against 0.80, peritoneum 0.27 against 0.48; lobular breast, peritoneum 0.32
against 0.15, lung 0.15 against 0.38; triple-negative breast, lung 0.54 against 0.38, bone 0.69 against 0.79;
uterine leiomyosarcoma, lung 0.73 against 0.43; uterine serous, peritoneum 0.81 against 0.66; small-cell lung,
liver 0.48 against 0.31; squamous lung, brain 0.26 against 0.42; poorly differentiated thyroid, bone 0.60 against
0.43; hypermutated colon, liver 0.60 against 0.81. These agree with what clinicians describe; none was looked
at before the test.

## What this says, and what it does not
- **Inside a primary, the subtype carries real information about where metastases are**, on patients never
  fitted: about 4 points of AUROC above chance on average, 6 for liver, brain and lung, 1 for peritoneum.
- **It is a small refinement of the whole model**: with all primaries together the AUROC moves from about 0.756
  to 0.765. The primary itself does most of the work. The goal announced earlier (+0.01 pooled) is missed by a
  little, and that is reported as a miss.
- It is not a discovery: the article that published these patients describes such differences. The test gives a
  size on patients set aside.

## What follows, by the pre-registration
- The v4 rows (41 primary-subtype pairs), refitted on all patients with the same rule, are added:
  `results/orgagemma_v4_subtype_rows.psv` (sha256 `0aba3f80…`). Label to carry each time: **tested on held-out
  patients of the same centre (internal hold-out); not validated on another source** (wording changed after review of
  round REV-2026-12-08-08: the pre-registration text says "validated", which overstates an internal hold-out); gain within the primary +0.042; pooled gain +0.009.
- Next loop: the subtype rows against a fresh source that records histology, registered before any look.

## Limits
- One centre, internal hold-out. The test patients' sites had been counted per primary in the v3 rows; here both
  arms were fitted on the training patients only.
- Pairs are counted, so large primaries weigh most. Prostate, kidney, oesophagus, gallbladder and mesothelioma
  have one subtype and pull the result towards 0.5.
- Subtype labels are the centre's own; some may be known only after diagnosis.
- AUROC measures ranking, not whether the shares are right. The pulling strength (20 pseudo-patients) was fixed
  beforehand and not tuned.
- The effect size of the preflight was an assumption; the observed gain (+0.042) is above what the assumed effect
  gave in simulation (+0.026).

## Multiplicity and null (added after review, REV-2026-12-08-08)
- One registered primary test: the mean gain within the primary against the goal +0.01, with its interval above 0.
  There is no multiplicity correction because there is one verdict. The six per-site AUROCs, the pooled +0.009 and the
  per-primary readings are descriptive and not corrected.
- The reference for the AUROC is "primary alone", which gives exactly 0.5 by construction. No shuffled-subtype or
  random-feature null was run, so the share of the +0.042 that any added categorical label would give is not measured.
  A shuffled-subtype control within each primary would measure it; it is not done.
