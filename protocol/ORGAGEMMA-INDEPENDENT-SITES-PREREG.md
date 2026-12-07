# Pre-registration: OrgaGemma metastatic-site rows against an independent registry

Written 2026-12-06 by a language model (Claude), **before the independent source was downloaded or
any of its numbers were read by this session**. Not human-checked. Owner approval of the test: « Oui
... OrgaGemma : j'ai proposé de le tester sur une source indépendante, avec des règles publiées
avant » (2026-12-06). Preflight: `docs/PROPOSITIONS-MODELES.md` section 13 and
`sim/orgagemma_indep_preflight.py`.

## Blinding disclosure
- A screening sub-agent read parts of candidate sources (abstracts, a supplement) to check coverage
  and licence; it was told not to report any number or site order and reported none.
- This session knows MSK-MET's profiles (they are in the repository) and may know published
  metastasis patterns from model training. It has not read the chosen source's tables.

## Source (chosen by written criteria: independent of MSK-MET/MSKCC/GENIE, open licence, >= 4 of 5
primaries, >= 4 of 6 sites, machine-readable)
Riihimäki M, Thomsen H, Sundquist K, Sundquist J, Hemminki K. Clinical landscape of cancer
metastases. *Cancer Med* 2018;7(11):5534-42. doi:10.1002/cam4.1697, PMID 30328287, PMC6246954,
CC BY 4.0. Swedish Cancer Registry linked to the Patient and Cause of Death registers, 1987-2012;
unit = patient with a recorded metastasis at the site, at any time. Tables 2 (men) and 3 (women),
read from `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6246954/fullTextXML`. The file's MD5
is recorded at download; the extracted count table is committed with attribution.

## Models scored (frozen now)
- **`OrgaGemma_v2_MSKMET_full_rows` (primary arm):** for each primary, its full 6-sink MSK-MET
  profile as stored in `results/ext_d30_10organ_adversarial_countertests.json` (CT-07,
  `upgraded_d30_10organ_empirical_gbody`). No hand-set proxy, no dropped sink. Proposed v2 of
  OrgaGemma's metastatic layer; frozen by this commit and never tuned on this source.
- `OrgaGemma_v1_D27_rows` (reported): the 18 edges of
  `results/ext_d27_orgagemma_multi_organ_atlas.json`, missing edges = 0.
- Rivals, no model: `NoModel_LOO_source` = mean of the source's profiles of all OTHER primaries in
  Tables 2-3 (strongest no-model baseline; the analogue of the leave-one-out observed mean);
  `NoModel_MSKMET_pooled` = MSK-MET pooled 6-sink profile, same for every primary.

## Mappings (fixed now)
- Primaries: Pancreas <- pancreas; Colon <- colon if reported separately, else colorectum; Lung <-
  lung (all histologies); Liver <- liver (HCC cannot be separated: disclosed); Esophagus <-
  oesophagus only (MSK-MET's row is "Esophagogastric": disclosed mismatch). Blood_Marrow excluded
  (not solid-tumour metastasis).
- Sites: Liver_Met <- liver; Lung_Met <- lung (pleura excluded; sensitivity analysis: lung +
  pleura); Bone_Met <- bone; Peritoneum_Met <- peritoneum; Brain_Met <- nervous system (includes
  meninges: disclosed). Lymph_Node_Met: not in the source, dropped for every primary.
- Own-organ sink dropped: Liver_Met for the liver primary, Lung_Met for the lung primary (a
  registry does not code spread within the organ of origin as a metastasis). So 5 sinks for
  pancreas, colon, oesophagus; 4 for lung and liver.
- Counts: men (Table 2) + women (Table 3), summed. If a cell is suppressed or blank, it is 0 and
  this is reported.

## Statistic and decision (owner's threshold form; applying it to OrgaGemma is the writer's reading)
- Per primary p, on its kept sinks, profiles renormalised to sum 1:
  `d_p = TV(NoModel_LOO_source, source_p) - TV(model_p, source_p)`, where TV = total variation
  distance (half the L1 distance). Positive = the model is closer than the no-model baseline.
- **PASS for `OrgaGemma_v2_MSKMET_full_rows` if the 95 % paired bootstrap interval of mean(d_p) over
  the 5 primaries (10,000 draws, seed 0) has its lower bound above 0. Otherwise FAIL.** No other
  condition.
- Reported, not gates, strongest comparator first: v2 minus `NoModel_LOO_source`; v2 minus
  `NoModel_MSKMET_pooled`; v1 minus `NoModel_LOO_source`; v1 minus v2; number of primaries with
  d_p > 0 beside the mean; the same with Spearman instead of TV; the lung + pleura sensitivity.
- Preflight expectation (simulated, truth = MSK-MET rows): v2 power >= 0.93 when the source has
  >= 30 patients per primary, false pass <= 0.005; v1 power ~0, so a v1 FAIL is expected.

## What a result would mean
- v2 PASS: the per-primary specificity of MSK-MET's site profiles reappears in an independent
  population registry better than a no-model profile. It says nothing about OrgaGemma's escape
  score, its lattice, or any clinical use. Research only.
- Estimand differs: MSK-MET counts sequenced metastatic samples by biopsy site; the registry counts
  patients with a coded metastasis. A FAIL may come from this difference, not only from the model.
- Five primaries only: the bootstrap over 5 units is coarse (126 distinct resamples).

## Procedure
1. Commit this file alone. 2. Commit the parser and scorer with a self-test on synthetic tables
(table structure may be inspected with every digit masked). 3. Download once, record MD5, run once,
commit the facts file whatever the result.
