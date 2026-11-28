# Family card: traditional plants and traditional medicine systems (TCM, Ayurveda, others)

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_traditional_plants_tcm` (PRIOR in the manifest). Equal rigour with the conventional cards: same ladder, same harm column.

## Lever mapping
Claimed levers in the literature are m(t), c and g. No retrieved human study measures the lever itself. The only family-level mapping with a retrieved hard endpoint is a single open-label randomised trial (Huaier). For most preparations the honest lever is "unmapped".

## Sources (retrieved in this run, abstract only, tier L unless stated)
| PMID | What the abstract reports | Direction |
|---|---|---|
| 29802174 | Huaier granule after curative resection of hepatocellular carcinoma, 1044 patients randomised 2:1 to Huaier or no further treatment: mean recurrence-free survival 75.5 versus 68.5 weeks, HR 0.67 (0.55 to 0.81); recurrence-free rate 62.39 % versus 49.05 %; overall survival rate 95.19 % versus 91.46 % (P = 0.0207, a secondary endpoint); extrahepatic recurrence 8.60 % versus 13.61 %; the authors' conclusion says the study 'prove[s] the effectiveness' of the granule; no adverse-event figure in the abstract (harms unquantified in the retrieved abstract); funding not in abstract (PubMed lists 'Research Support, Non-U.S. Gov't') [L, abstract re-retrieved in repair round 2] | benefit signal on the primary endpoint in a phase IV open-label trial; no placebo (control was no treatment); a gap of 7 weeks in mean RFS next to a large HR is worth reading in the full text |
| 12208892 | PC-SPES lots made 1996 to mid-1999 contained diethylstilbestrol and indomethacin, later lots less; warfarin also identified | harm: adulteration explains part of the activity |
| 15879791 | Randomised phase II of PC-SPES versus diethylstilbestrol; abstract not available | unread |
| 38355797 | Whole-genome analysis of 494 hepatocellular carcinomas: aristolochic-acid-associated indel and doublet signatures found | harm: carcinogen signature in tumours |
| 35646530 | 1256 liver cancer samples: 5.10 % aristolochic acid I adduct positive; 8.41 % of 107 sequenced cases with the dominant signature; adult mice showed little liver tumorigenesis; conclusion: not the main cause in adults | harm, with size limited |
| 29209916 | Commentary: the A:T to T:A substitution is not specific to aristolochic acid; exposure history is needed to attribute it | caution on attribution |
| 15598918 | 70 Ayurvedic products bought in Boston, 2003: 20 % contained lead, mercury or arsenic, with intake above regulatory standards if used as labelled | harm: contamination |
| 35237422 | 42 over-the-counter Ayurvedic preparations in Chandigarh, 2017: heavy metals detected in all; mercury above the limit in 29, arsenic in 6, lead in 2 | harm: contamination |
| 15260917, 15350151 | Reviews: St John's wort induces CYP3A4 and P-glycoprotein, lowers SN-38 in irinotecan patients, listed as contraindicated with irinotecan and imatinib | harm: herb-drug interaction |
| 28922780 | 281 patients choosing alternative medicine alone versus matched conventional treatment: HR for death 2.50 (1.88 to 3.27); observational association with residual confounding (performance status, tumour biology, reasons for refusal); applies to alternative medicine used instead of conventional treatment in curable disease, four cancers pooled, not to use alongside treatment | harm: substitution (association, not a causal effect) |

Repo review (tier X here): berberine adenoma RR 0.77, PSK/lentinan older trials, mistletoe null HR 1.13, injections of Chinese origin of low quality (`docs/litterature-par-cancer/traditionnels-plantes.md`, `docs/litterature-alternatifs/plantes.md`).

## Systems status
- TCM: one retrieved trial (Huaier). Everything else repo review only.
- Ayurveda: retrieved sources are contamination surveys only; no retrieved efficacy study (E0).
- Other systems (Kampo, Unani, Indigenous, African, Amazonian): no source retrieved in this run; E0 and recorded as a data request, not as absence of effect.

## Harm channel (same fields as every family; repair round 2)
| Field | What is held | Kind of evidence |
|---|---|---|
| Acute | Huaier trial: harms unquantified in the retrieved abstract | trial level |
| Late | harms unquantified in the retrieved abstracts | none |
| Second cancer | aristolochic-acid signature in tumours (PMID:38355797, 35646530); attribution of the signature is disputed (PMID:29209916) | product-level, tumour sequencing |
| Interaction | CYP3A4 and P-glycoprotein induction by one herb, lowers SN-38 (PMID:15260917, 15350151) | reviews |
| Substitution or delay | HR 2.50 for death when alternative medicine replaced all conventional treatment in curable disease (association, PMID:28922780) | observational |
| Contamination or adulteration | PC-SPES lots with diethylstilbestrol and indomethacin (12208892); heavy metals in Ayurvedic products (15598918, 35237422) | product surveys of other products than those tested for benefit |
These are hypotheses for the harm channel. The harm rows are product-level facts, not trial-level harm rates, and cannot be compared with trial adverse-event rates in conventional cards.

## Evidence mix
Efficacy sources: 1 trial (Huaier, 29802174) plus one unread abstract (15879791). Harm or caution sources: 9 rows above (counting the two interaction reviews as one row). The mix is harm-heavy because the retrieval for traditional systems found product surveys faster than trials; this is a retrieval fact, not a measure of the systems. Conventional cards are not counted the same way yet (to do in `MATRIX.md`).

## Evidence level
E2 (Huaier, open label); E0 for most; H for the harm rows.

## Refuting observation
A placebo-controlled replication of Huaier with null recurrence-free survival refutes the benefit mapping. A contamination assay below limits in a standardised product refutes the product-level harm claim for that product only.

## Data requests
Assay-verified product batches linked to outcomes; placebo-controlled trials; prospective herb exposure registries with drug levels.

## Status
PRIOR in the manifest, rests on one benefit trial and harm or contamination sources that do not test the same products. Under the L3 PRIOR rule (`../README.md`, repair round 2, item 4) the benefit lever has one source: needs owner decision to lower. Read as a harm-channel PRIOR only.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
