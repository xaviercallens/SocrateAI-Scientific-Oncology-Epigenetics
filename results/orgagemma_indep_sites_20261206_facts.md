# OrgaGemma metastatic-site rows against an independent registry (Riihimäki 2018): v2 FAIL, narrowly

Written 2026-12-06 by a language model (Claude). Not human-checked. Research only, no clinical use.
Rules: `protocol/ORGAGEMMA-INDEPENDENT-SITES-PREREG.md` (`8ad661f`, committed before download).
Code: `sim/orgagemma_indep_sites.py` (`46863c1`, self-test 10/10, committed before the numbers
were read). Result: `orgagemma_indep_sites_20261206.json`, which includes the extracted counts.

Source: Riihimäki M et al. *Cancer Med* 2018;7:5534-42, doi:10.1002/cam4.1697, CC BY 4.0. These are
Swedish registry patients with a recorded metastasis, 1987-2012, men and women summed. Data file:
Europe PMC full-text XML, MD5 `0bd85829a7704e390776d76915f22e07`. Parsing check: for every site
used, the sum over primaries equals the table's "Total" row exactly.

## Verdict (pre-registered)
Primary arm `OrgaGemma_v2_MSKMET_full_rows` against the no-model leave-one-out profile (14 other
primaries in the source). Measure: total-variation gain, mean over 5 primaries, 95 % bootstrap
(10,000 draws, seed 0):

**+0.112, CI [−0.008, +0.231]. The lower bound is below 0, so the verdict is FAIL.**
v2 is closer than the no-model profile for 4 of 5 primaries:

| primary | gain (TV) | patients in source (kept sites) |
|---|---|---|
| Pancreas | +0.262 | 9,667 |
| Lung | +0.274 | 25,166 |
| Colon (source: colorectum) | +0.084 | 40,562 |
| Liver | +0.015 | 2,653 |
| Oesophagus | **−0.076** | 2,671 |

The one loss is the oesophagus. This is the mismatch disclosed in the rules: MSK-MET's row is
"Esophagogastric" and gives the peritoneum 0.24. In the Swedish oesophagus row the peritoneum is
0.04 of the kept sites; the source's separate stomach row has many peritoneal metastases. That
explanation is the writer's reading after the result, not a test.

## Reported, not gates (strongest comparator first)
| comparison (TV gain, mean of 5) | mean | 95 % CI | primaries positive |
|---|---|---|---|
| v2 minus no-model LOO (the verdict) | +0.112 | [−0.008, +0.231] | 4/5 |
| v2 minus MSK-MET pooled profile | +0.050 | [−0.118, +0.248] | 2/5 |
| **v1 (current D27 rows) minus no-model LOO** | −0.012 | [−0.205, +0.150] | 3/5 |
| **v1 minus v2** | **−0.124** | [−0.267, −0.024] | **0/5** |

- **The current OrgaGemma (v1) does no better than a no-model profile** (−0.012), as the preflight
  predicted. Its liver row, which omits the peritoneum, loses by 0.37.
- **The v2 correction is better than v1 on all 5 primaries** (CI above 0). Reported, not a gate.
- v2 does not clearly beat MSK-MET's own pooled profile (+0.050, 2/5).
- Spearman (coarse with 4-5 sites): v2 minus LOO +0.18 [−0.26, +0.72], 2/5 positive.
- Sensitivities do not change the verdict:
  - lung + pleura: v2 minus LOO +0.094 [−0.030, +0.219];
  - "Other" included in the pool: +0.110 [−0.010, +0.229].

## Limits
- Five primaries only (126 distinct bootstrap resamples).
- The two sources count different things. MSK-MET counts sequenced samples by biopsy site. The
  registry counts patients with a coded metastasis at any time.
- The source cannot separate HCC from other liver cancers. "Nervous system" includes the meninges.
  Lymph nodes are absent.
- A screening sub-agent saw parts of the source before the rules were written. It reported no
  number.
- No model was tuned on this source. Any v3, for example a separate oesophagus row, would need a
  new source.
