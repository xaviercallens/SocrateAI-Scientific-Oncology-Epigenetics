# L3 cancer-by-modality matrix

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only. Not a ranking, not advice, no statement about any person. This file answers one question: for which cancer does this layer hold retrieved evidence about which modality, and where is it absent.

## How to read a cell

| Code | Meaning |
|---|---|
| `L:<PMID>` | abstract retrieved in the unit-l3 passes (round 1 and round 2), tier L, abstract only. The PMID is the main source; the family card names the endpoint, the design and the weakness |
| `R` | the repository's own review mentions the cancer and modality (`docs/litterature-par-cancer/`, `docs/litterature-alternatifs/`); not retrieved here, tier X |
| `-` | nothing retrieved and nothing in the repository reviews. This is "no source here", not "no effect" |
| `S` | the retrieved source is a surrogate, symptom or metabolic endpoint, or a model or animal study (evidence level E3 or E5); it says nothing on recurrence or survival |
| `H` | the retrieved source is harm evidence only |

A code is a pointer to a family card; it is not a statement of efficacy. Evidence levels (E0 to E5, H) are defined in `README.md`. Cancer names follow the L2 slots (`../L2_cancer_organ_models/manifest.json`).

## Matrix part 1: conventional modalities

| Cancer (L2 slot) | Surgery | Radiotherapy | Cytotoxic chemo | Targeted, hormonal, epigenetic | Checkpoint, cell therapy, bispecific | ADC, radioligand |
|---|---|---|---|---|---|---|
| Breast (`l2_breast`) | L:12393820 | L:22019144, L:23484825 (H) | L:22152853 | L:30516102, L:21802721 | S L:39207778 | L:36495879 |
| Prostate (`l2_prostate`) | L:28700844 | L:39413377 (SBRT) | background arm of L:35405085 | L:32343890, L:35405085 | - | L:34161051 |
| Colorectal (`l2_colorectal`) | R | L:33301740 (rectal) | L:26527776 | - | L:33264544 | - |
| Lung (`l2_lung`) | - | L:37478883 (SABR, phase 2) | - | - | L:37478883, L:39416776 (perioperative, network meta-analysis) | - |
| Pancreas (`l2_pancreas`) | R | - | R | R | - | - |
| Liver (`l2_liver`) | - | - | - | - | - | - |
| Stomach (`l2_stomach`) | R | - | R | R | - | - |
| Oesophagus (`l2_oesophagus`) | - | - | - | - | - | - |
| Ovary (`l2_ovary`) | R | - | R | R | - | - |
| Endometrium (`l2_endometrium`) | - | - | - | - | - | - |
| Cervix (`l2_cervix`) | - | L:19001332 (chemoradiotherapy) | in L:19001332 | - | - | - |
| Bladder (`l2_bladder`) | R | - | R | R | R | - |
| Kidney (`l2_kidney`) | - | L:38423047 (SABR, single arm) | - | - | - | - |
| Thyroid (`l2_thyroid`) | - | - | - | - | - | - |
| Melanoma (`l2_melanoma`) | R | - | - | S L:23805382 (model) | L:39282897, L:25667295 | - |
| Head and neck (`l2_head_neck`) | - | L:37164774 (non-randomised) | in L:37164774 | - | - | - |
| Glioma (`l2_glioma`) | - | L:15758009 | in L:15758009 (temozolomide) | - | - | - |
| Leukaemia (`l2_leukaemia`) | - | - | R | L:28273028 (CML), L:32786187 (AML) | R (CAR T, repo) | - |
| Lymphoma (`l2_lymphoma`) | - | L:33539742 (omission) | L:34904799, L:35830649, L:33539742 | - | L:36999993, L:36821768, L:36507690 | L:34904799, L:35830649 |
| Myeloma (`l2_myeloma`) | - | - | - | - | L:34388396, L:39778168 | - |
| Testicular germ cell (`l2_testicular_germ_cell`, EMPTY) | L:39269528 (small series) | - | L:33822655 (prognostic cohort), H L:29670654 | - | - | - |
| Neuroendocrine (`l2_neuroendocrine`, EMPTY) | - | - | - | - | - | L:34793718 |
| Sarcoma (`l2_sarcoma`, EMPTY) | - | - | - | - | - | - |
| Biliary (`l2_biliary`, EMPTY) | - | - | - | - | - | - |
| Anal (`l2_anal`, EMPTY) | - | - | - | - | - | - |
| Mesothelioma (`l2_mesothelioma`, EMPTY) | - | - | - | - | - | - |
| Skin, non-melanoma (`l2_skin_non_melanoma`, EMPTY) | - | - | - | - | - | - |
| MDS and MPN (`l2_mds_mpn`, EMPTY) | - | - | - | - | - | H L:34793718 (two MDS cases after a radioligand) |
| Paediatric solid (`l2_paediatric_solid`, EMPTY) | - | - | - | - | - | - |

## Matrix part 2: traditional, alternative and supportive modalities

| Cancer | Plant or system (TCM, Ayurveda, Kampo, mistletoe) | Diet, fasting, ketogenic | Exercise | Mind-body, acupuncture | Repurposed drug | Hyperthermia | Cannabinoids |
|---|---|---|---|---|---|---|---|
| Breast | R | S L:32576828, S L:34487222 | - | S L:29998338 | L:35608580 (null) | - | - |
| Prostate | H L:12208892 (adulterated product) | R | - | - | - | - | - |
| Colorectal | R | R | L:40450658 | - | L:40961426 | - | - |
| Lung | R | - | - | S L:20818875 (palliative care) | - | - | R (observational, harm) |
| Liver | L:29802174 (Huaier), H L:38355797, H L:35646530 | - | - | - | - | - | - |
| Pancreas | R | R | - | - | - | - | - |
| Glioma | - | S L:41005305 (mouse), S L:33261052 (re-irradiation substudy) | - | - | - | - | R (pilot, repo) |
| Cervix | - | - | - | - | - | L:34477028 (two trials pooled) | - |
| Sarcoma (EMPTY) | - | - | - | - | - | L:27455134 (review) | - |
| Endometrium | - | R | - | - | - | - | - |
| Testicular germ cell | - | - | - | - | - | - | H R (association, low strength) |
| All solid tumours, symptom endpoints | S L:35239008 (mistletoe, fatigue), L:19729932 (mistletoe, quality of life) | - | - | S L:35834503, L:38781520 | - | - | S L:35093949 (review; cancer data "much less compelling") |
| Any, substitution of conventional care | H L:28922780 | - | - | - | - | - | - |

Cancers with no entry at all in part 2 (liver and cervix excepted above): oesophagus, stomach, ovary, bladder, kidney, thyroid, melanoma, head and neck, leukaemia, lymphoma, myeloma, biliary, anal, mesothelioma, skin, MDS and MPN, neuroendocrine, paediatric solid.

## Where evidence is absent (explicit list)

No retrieved source for any modality, in either part: oesophagus, thyroid, endometrium (diet only in the repository), anal, mesothelioma, non-melanoma skin cancer, biliary, paediatric solid tumours, MDS and MPN (harm signal only).

No retrieved source on radiotherapy for: lung beyond SABR plus immunotherapy phase 2, oesophagus, bladder, pancreas, liver, stomach, ovary, endometrium, thyroid, melanoma, leukaemia (total-body irradiation is not covered), myeloma, sarcoma, anal, biliary.

No retrieved source on surgery for most cancers: the surgical slot holds breast, prostate and one small testicular series only. Colorectal, lung, pancreas, stomach, liver surgery rest on the repository review at tier X.

No retrieved source for any traditional or alternative system on: ovary, pancreas, stomach, kidney, thyroid, head and neck, haematological cancers, sarcoma. Where the repository review mentions a plant for these (berberine in colorectal adenoma, Chinese injections in lung), it is tier X and listed under `R`.

No source of any kind for: homeopathy with a cancer endpoint (the only retrieved homeopathy review is about anxiety, PMID:16815519), Unani medicine (only a preclinical review that names Unani as an origin, PMID:31404528), Ayurvedic efficacy in humans (contamination surveys only, PMID:15598918, PMID:35237422), ovarian and paediatric cytotoxic chemotherapy, gestational trophoblastic neoplasia beyond a review that found no randomised trial (PMID:26760424).

Absence is a data request, not a result. It does not say the modality fails, works or is harmless.

## Cross-layer dependencies

Slots in `manifest.json` now depend on the L2 slot for each cancer in which a retrieved source sits (see `results/layers_updates/l3_r2.json`). The rule is the one in `../POLICY.md` section 6: a family slot cannot exceed PRIOR while an L2 slot it depends on is EMPTY. Two families (germ cell inside chemotherapy of haematological and germ-cell cancer; neuroendocrine inside radioligand therapy) point to an EMPTY L2 slot and are therefore capped at PRIOR; no update here raises them.

| L3 slot | Depends on L2 slots |
|---|---|
| `l3_conventional_surgery` | `l2_breast`, `l2_prostate` |
| `l3_conventional_radiotherapy` | `l2_breast` |
| `l3_radiotherapy_non_breast` | `l2_prostate`, `l2_colorectal`, `l2_glioma`, `l2_cervix`, `l2_lung`, `l2_kidney`, `l2_head_neck` |
| `l3_conventional_chemotherapy` | `l2_breast`, `l2_colorectal` |
| `l3_chemotherapy_haematological_germ_cell` | `l2_leukaemia`, `l2_lymphoma`, `l2_testicular_germ_cell` |
| `l3_conventional_targeted_hormonal` | `l2_breast`, `l2_prostate`, `l2_leukaemia` |
| `l3_conventional_immunotherapy` | `l2_colorectal`, `l2_breast`, `l2_lymphoma` (and `l1_immune_layer`) |
| `l3_immunotherapy_long_term_tail` | `l2_melanoma`, `l2_lymphoma`, `l2_colorectal`, `l1_immune_layer` |
| `l3_adc` | `l2_breast`, `l2_lymphoma` |
| `l3_cart_bispecific` | `l2_lymphoma`, `l2_myeloma` |
| `l3_radioligand` | `l2_prostate`, `l2_neuroendocrine` |
| `l3_proton_sbrt` | `l2_prostate`, `l2_lung`, `l2_kidney` |
| `l3_traditional_plants_tcm` | `l2_liver` |
| `l3_alt_diet_fasting_energy` | `l2_breast` |
| `l3_alt_exercise_mindbody` | `l2_colorectal` |
| `l3_supportive_care` | `l2_lung` |
| `l3_repurposed_other` | `l2_breast` |
| new per-system traditional and alternative slots | see `families/traditional_systems_detail.md` |

## Data this matrix invites

A trial-level table per cancer and modality (effect, time pattern, harm counts) entered through `layers/intake/`; the cells marked `-` for oesophagus, thyroid, endometrium and the EMPTY L2 cancers are the first requests.

## Overlap and independence (repair round 2)
Generated from the evidence lists in `manifest.json` at the time of the repair. A PMID listed in two slots is one source used twice. "Unique" counts retrieved PMIDs that appear in no other L3 slot. A report that pools or updates another trial counts once; this table does not detect that, only shared identifiers.

| PMID | Slots that cite it |
|---|---|
| 12393820 | `l3_conventional_surgery`, `l3_conventional_radiotherapy` |
| 33264544 | `l3_conventional_immunotherapy`, `l3_immunotherapy_long_term_tail` |
| 36999993 | `l3_conventional_immunotherapy`, `l3_cart_bispecific` |
| 36821768 | `l3_immunotherapy_long_term_tail`, `l3_cart_bispecific` |
| 34904799, 35830649 | `l3_chemotherapy_haematological_germ_cell`, `l3_adc` |
| 39413377, 37478883, 38423047 | `l3_radiotherapy_non_breast`, `l3_proton_sbrt` |
| 29802174 | `l3_traditional_plants_tcm`, `l3_trad_tcm` |
| 24817897 | `l3_trad_tcm`, `l3_alt_mistletoe` |
| 12208892, 15260917, 28922780 | `l3_traditional_plants_tcm`, `l3_combination_interaction` |
| 34487222, 33261052 | `l3_alt_diet_fasting_energy`, `l3_alt_ketogenic` |
| 35608580 | `l3_alt_diet_fasting_energy`, `l3_repurposed_other` |
| 9920356 | `l3_repurposed_aspirin_nsaid`, `l3_combination_interaction` |

| PRIOR or FITTED slot | Retrieved PMIDs | Unique to the slot | Reading under the L3 PRIOR rule (`README.md`, repair round 2, item 4) |
|---|---|---|---|
| `l3_proton_sbrt` | 4 | 1 | rests mostly on sources shared with `l3_radiotherapy_non_breast`: needs owner decision to lower |
| `l3_adc` | 3 | 1 | two of three shared with the haematological chemotherapy slot: needs owner decision to lower |
| `l3_conventional_immunotherapy` | 3 | 1 | two of three shared; three diseases, one lever, `l1_immune_layer` is tier X: needs owner decision to lower |
| `l3_trad_tcm` | 3 | 1 | one trial shared with the plants slot, one review without effect sizes: needs owner decision to lower |
| `l3_traditional_plants_tcm` | 8 | 4 | one benefit trial; harm and contamination sources do not count for a benefit lever: needs owner decision to lower, or read as a harm-channel PRIOR |
| `l3_alt_ketogenic` | 4 | 2 | two human metabolic secondary analyses, one mouse study, one consensus framework: needs owner decision to lower |
| `l3_repurposed_other` | 1 (plus design-only ledger rows X-012 to X-016) | 0 | one retrieved source, shared: needs owner decision to lower |
| `l3_conventional_radiotherapy` | 3 | 2 | breast only; one independent benefit source: needs owner decision to lower |
| `l3_repurposed_aspirin_nsaid` (FITTED) | 2 | 1 | descriptive consistency reads; see its acceptance field |
| other PRIOR slots | 2 to 7 | 2 or more | meet the count; not checked for pooled or updated trial reports beyond shared identifiers |

A slot that is DESIGNED at the same count (for example `l3_trad_ayurveda`, four retrieved sources of which two are contamination surveys) is held to the same rule. The earlier mixed treatment of ketogenic, TCM and Ayurveda is replaced by this rule.

## Missing modalities and cancers, ranked by burden (repair round 2)
The first version of this matrix had no row for several modalities that carry much of curative cancer care. They are now EMPTY slots with a data request (`results/layers_updates/repair_r2.json`). The order below is by cancer burden as recalled, tier X (lung is the leading cause of cancer death worldwide in the recalled GLOBOCAN ordering; colorectal, liver, stomach, breast follow; not retrieved here).

| Rank by burden (recalled, tier X) | Gap | New EMPTY slot |
|---|---|---|
| 1 | lung: targeted therapy (EGFR, ALK, KRAS) and lung chemotherapy; lung surgery | `l3_lung_targeted_chemo` |
| 2 | liver and kidney: systemic therapy (VEGF, mTOR, other) | `l3_kidney_liver_systemic` |
| 3 | prostate and breast: androgen deprivation and aromatase inhibitors as named endocrine classes | `l3_endocrine_deprivation_ai` |
| 4 | haematopoietic stem-cell transplantation (leukaemia, myeloma, lymphoma); CLL and BTK inhibitors | `l3_stem_cell_transplant` |
| 5 | local ablation, embolisation, HIPEC (the README names local ablation as an N example) | `l3_local_ablation_hipec` |
| 6 | surgery for colorectal, lung, pancreas, stomach, liver (repository review only, tier X) | data request on `l3_conventional_surgery` |
The matrix gap list above ("no retrieved source") is a statement about this repository's retrieval, not about the effect of any modality.
