# Family card: traditional and alternative systems, one section per system

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice, no dose, no ranking. Extends `traditional_plants_systems.md` (which stays the overview and holds the dangerous-preparation list and herb-drug rows) with one slot per system. Equal rigour with the conventional cards: same ladder, same harm column, same refuting observation. Sources are PubMed abstracts retrieved in round 1 or 2, tier L, abstract only, unless marked X.

Slots: `l3_trad_tcm`, `l3_trad_ayurveda`, `l3_trad_unani`, `l3_trad_kampo`, `l3_alt_homeopathy`, `l3_alt_mistletoe`, `l3_alt_hyperthermia`, `l3_alt_cannabinoids`, `l3_alt_ketogenic`.

Reading rule for every system: absence of a retrieved human trial is E0, not evidence of no effect. A preparation tested in one trial says nothing about another preparation of the same system. The harm column is filled even where the benefit column is empty.

## 1. Traditional Chinese medicine (slot `l3_trad_tcm`)
Lever: unmapped for most preparations; claims in the literature are m(t), c and g_tumour. One randomised trial with a hard endpoint (Huaier).
- PMID:29802174 (round 1): Huaier granule after curative resection of hepatocellular carcinoma, 1044 patients, 2:1 versus no further treatment: recurrence-free survival HR 0.67 (0.55 to 0.81); open label, no placebo. E2.
- PMID:33498883: systematic review of randomised trials published 2013 to 2018 with a Jadad score of 3 or more, 1845 patients, 15 complementary therapies, two studies each for several; the authors list TCM among therapies with effects and name TCM among those with adverse effects (electroacupuncture, laser moxibustion and TCM). Outcomes and effect sizes are not in the abstract. E3 at best.
- PMID:24817897: overview of 27 systematic reviews on cancer pain; Chinese herbal medicine plus cancer therapy and compound kushen injection among interventions with possibly beneficial effects; evidence low or moderate. Symptom endpoint.
Repo review (tier X): berberine adenoma RR 0.77, injections of Chinese origin of low quality (`docs/litterature-par-cancer/traditionnels-plantes.md`).
Harms: aristolochic-acid carcinogen signature in liver tumours (PMID:38355797, 35646530, 29209916, see overview); PC-SPES adulteration (PMID:12208892); herb-drug interaction (St John's wort rows in `combinations_interactions.md`); adverse effects named in 33498883.
Refuting observation: a placebo-controlled replication of Huaier with null recurrence-free survival; an assay-verified product batch below contaminant limits refutes the harm claim for that batch only.
Data request: assay-verified batches linked to outcomes; placebo-controlled trials; prospective herb exposure registries.

## 2. Ayurveda (slot `l3_trad_ayurveda`)
Lever: none mapped. Human efficacy sources: none. Retrieved: harm and preclinical only.
- PMID:15598918: 70 Ayurvedic products bought in Boston, 20 % contained lead, mercury or arsenic.
- PMID:35237422: 42 over-the-counter preparations in Chandigarh, heavy metals in all.
- PMID:31404528: review of in vivo preclinical evidence for withaferin A, a constituent of Withania somnifera, framed in Ayurvedic and Unani folk medicine; animal and cell evidence only, E5.
- PMID:33498883: one study of Ayurveda among the randomised trials reviewed; no endpoint or effect in the abstract.
Harms: contamination (above). Level: E0 for human tumour outcomes, E5 for withaferin A, H for contamination.
Refuting observation: a controlled trial with assay-verified preparations and a tumour endpoint is needed before any lever is written; assay values below limits refute the contamination claim for that product only.
Status: DESIGNED (inputs, outputs and acceptance written); the sources do not support a PRIOR for efficacy.

## 3. Unani medicine (slot `l3_trad_unani`)
Lever: none mapped. The only retrieved item names Unani as one of two folk-medicine origins of withaferin A (PMID:31404528, preclinical review, E5). No human study, no harm source. Evidence level E0.
Data request: any controlled human study, any product assay. Status: DESIGNED, no source claimed beyond the preclinical review.

## 4. Kampo (slot `l3_trad_kampo`)
Lever: symptom and h reduction for the examples in the repository (oxaliplatin neuropathy, oral mucositis); tumour lever none shown.
- PMID:17804870 (2007): review of pharmacogenomics of Kampo-derived natural products including shikonin, tumour cell line cytotoxicity; preclinical, E5, abstract only.
- Repo review (tier X, not retrieved): Ninjin'yoeito for oxaliplatin neuropathy, an open-label phase 2, 52 randomised and 40 analysed, 20 per arm (PMID:32232692, grade 2 or worse neuropathy 10 % versus 55 %; the abstract was retrieved in repair round 2 and these figures match, tier L for these numbers; the trial's secondary survival endpoints were not significant); hangeshashinto for mucositis, a 90-patient double-blind phase 2 (PMID:25983022, abstract retrieved in repair round 2, tier L: primary endpoint not met, incidence of grade 2 or worse mucositis 48.8 % versus 57.4 %, P = 0.41; duration 5.5 versus 10.5 days, P = 0.018, a secondary reading) (`docs/litterature-par-cancer/traditionnels-plantes.md`).
Harms: none itemised in the retrieved abstract; interaction with oral anticancer agents not retrieved. Level: E5 retrieved, E3 repo-review only. Refuting observation: an effect on neuropathy that disappears in a blinded replication of the same preparation.
Status: DESIGNED. Only one retrieved source, preclinical.

## 5. Homeopathy (slot `l3_alt_homeopathy`)
Lever: none. No cancer-outcome source was retrieved. The retrieved review concerns anxiety, including anxiety linked to cancer: eight randomised studies, contradictory, underpowered or insufficiently reported; adverse effects limited to temporary worsening of symptoms (PMID:16815519, 2006, abstract only). The overview of cancer-pain systematic reviews lists homeopathy (Traumeel) among interventions with possibly beneficial effects at low or moderate evidence level (PMID:24817897).
Harm: direct harm not shown; delay or substitution of effective care is the harm channel, with the same substitution caveat as elsewhere (PMID:28922780, observational, residual confounding, curable disease, alternative medicine in general, not homeopathy specifically).
Level: E0 for tumour endpoints; symptom endpoints E3 at best. Refuting observation for any symptom claim: a blinded trial with a placebo remedy and a pre-registered symptom endpoint.
Status: DESIGNED. No PRIOR: no cancer-specific source.

## 6. Mistletoe (Viscum album) (slot `l3_alt_mistletoe`)
Lever: symptom and quality of life; survival effect unresolved; tumour lever none shown.
- PMID:19729932 (2009): systematic review, 18 trials, over 6,800 participants, mostly low internal quality, no meta-analysis possible; findings inconsistent on life expectancy; quality of life appeared improved; one serious adverse event related to mistletoe, non-serious local reactions at injection sites, allergic reactions rare.
- PMID:35239008 (2022): meta-analysis for cancer-related fatigue, 12 randomised trials, 1494 participants: standardised mean difference -0.48 (-0.82 to -0.14), high heterogeneity, most studies at high risk of bias; seven non-randomised studies, odds ratio 0.36. Two authors list the Society for Cancer Research (Arlesheim) as an affiliation; its remit was not checked here (tier X); recorded as a possible interest to check.
- PMID:24817897: Viscum album plus cancer treatment gave inconsistent results for cancer pain.
Repo review (tier X): mistletoe survival null HR 1.13 (`docs/litterature-alternatifs/plantes.md`).
Harms: local reactions, rare allergy; interaction with immunotherapy not retrieved. Level: E3 for fatigue and quality of life, E2 to E4 and inconsistent for survival. Refuting observation: a blinded, placebo-controlled trial with a fatigue endpoint and a fixed preparation showing no difference.
Status: PRIOR: three retrieved sources, abstract only, symptom endpoints.

## 7. Hyperthermia (slot `l3_alt_hyperthermia`)
Lever: radio- and chemo-sensitisation of the heated region (a g_tumour term on the volume, mapping assumption); hyperthermia is a physical treatment used inside conventional regimens, placed here because it sits outside the three main families.
- PMID:27455134 (2016, review): an updated analysis of the EORTC-ESHO randomised phase 3 trial reports improved long-term overall survival with regional hyperthermia plus neoadjuvant chemotherapy added to surgery and postoperative radiation in high-risk soft tissue sarcoma. The authors appear to be investigators of that trial (not stated in the abstract, tier X), so the summary is not independent. E2 (single trial, summarised secondhand).
- PMID:34477028 (2021): meta-analysis, only two studies of 2860 screened, 536 patients: chemoradiotherapy plus hyperthermia versus chemoradiotherapy alone in locally advanced cervical cancer; 5-year overall survival HR 0.67 (0.47 to 0.96), local relapse-free survival HR 0.74 (0.49 to 1.12), no difference in acute or chronic toxicity. E2, two studies.
Harms: toxicity not different in the cervical pair; burns and pain from heating are recalled, unretrieved, tier X.
Refuting observation: a randomised replication in another site with equal heat delivery and no survival or local-control gain; a benefit that does not scale with measured temperature would refute the sensitisation reading.
Status: PRIOR: two retrieved sources, both with design limits stated.

## 8. Cannabinoids (slot `l3_alt_cannabinoids`)
Lever: symptom (pain, appetite, nausea) with a claimed tumour effect shown in animals; none shown in humans.
- PMID:35093949 (2022): review of dronabinol, nabilone, CBD and nabiximols; data support pain, seizure disorders, appetite, spasticity and nausea and vomiting; for the treatment of cancer the data are "much less compelling". Narrative review, abstract only. E3 for symptoms, E0 for tumour outcomes.
Repo review (tier X): cannabis during nivolumab with lower response, OR 3.13 (1.24 to 8.1), n = 140 (PMID:30670598); prospective observational, faster progression (PMID:32872248); glioblastoma pilot (PMID:33623076). These are observational and not retrieved here; they carry the harm direction for combination with immunotherapy.
Harms: possible interaction with checkpoint therapy (observational, tier X); psychoactive effects of THC-dominant products recalled, unretrieved, tier X. Refuting observation: a prospective cohort adjusted for stage and performance status showing no response difference.
Status: DESIGNED. One retrieved source; the harm direction rests on repo-review sources at tier X.

## 9. Ketogenic diet (slot `l3_alt_ketogenic`)
Lever: m(t) (insulin, IGF-1, ketone bodies); tumour g_tumour claimed in animals. Related to `diet_fasting_energy.md`; this section adds the ketogenic arm only.
- PMID:34487222: ERGO2 diet-diary analysis, ketogenic diet with intermittent fasting; caloric and carbohydrate goals met by 20 patients; leptin and insulin fell. Secondary analysis; the survival result was not retrieved. E3.
- PMID:33261052: ERGO2 magnetic-resonance-spectroscopy subtrial, 50 randomised, metabolism measured. E3.
- PMID:41005305 (2025): in mice, a ketogenic diet slowed glioma progression through gut-microbiota butyrate and microglia; abolished by antibiotics or germ-free conditions. E5.
- PMID:39639257 (2024): a consensus framework for future research of ketogenic metabolic therapy in glioblastoma; it proposes a protocol and gives no patient outcome data. Not evidence of effect.
Harms: malnutrition and weight loss in cachexia, adherence burden (repo review, tier X); no retrieved harm count. Level: E3 and E5 only; no randomised survival endpoint retrieved.
Refuting observation: a randomised trial with a recurrence or survival endpoint showing no difference at verified ketosis; or tumour response independent of the glucose-ketone index.
Status: PRIOR in the manifest on four retrieved sources (two human metabolic secondary analyses, one mouse study, one consensus framework with no patient data). "Knowledge state" is not a status defined in `../../POLICY.md`, and the earlier wording is withdrawn. Under the L3 PRIOR rule (`../README.md`, repair round 2, item 4) the slot has two human sources, both secondary analyses with metabolic endpoints, and none on tumour outcome: needs owner decision to lower to DESIGNED.

## Cross-system points
- Every section carries the substitution caveat: the only retrieved quantitative harm of substituting alternative for conventional care is PMID:28922780 (HR 2.50 for death, observational, residual confounding, curable disease, four cancers pooled), and it does not apply to use alongside treatment.
- Interaction and contamination are product-level facts, not system-level facts (`traditional_plants_systems.md`).
- Per-cancer coverage is in `../MATRIX.md`: for most cancers no system has a retrieved source.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.

## Harm (summary heading added in repair round 2)
Per system, the harm fields are as in `traditional_plants_systems.md`: product-level contamination (Ayurveda surveys), adulteration (PC-SPES), aristolochic-acid signatures, interaction, substitution of effective care. Mistletoe and hyperthermia: local reactions as recorded in their sections; harms unquantified in the retrieved abstracts otherwise. Source author affiliations were checked for the mistletoe and hyperthermia rows only; the same check is open for every other row (`../README.md`, item 5).
