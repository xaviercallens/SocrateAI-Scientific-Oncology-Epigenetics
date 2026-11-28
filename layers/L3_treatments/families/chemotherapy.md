# Family card: cytotoxic chemotherapy

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_conventional_chemotherapy` (already PRIOR in the manifest; this card adds retrieved sources).

## Lever mapping
Kill of dividing cells: g down on sensitive clones, with selection pressure toward resistance (lever s, k; see `resistance_evolution.md`). Absolute gain scales with baseline risk, so the lever is a proportional multiplier, not an absolute shift.

> Repair note r1: the MOSAIC abstract was retrieved and read in repair round 1; its numbers are re-tiered L below. Both retrieved sources are adjuvant breast and colon; no haematological, germ-cell, ovarian or paediatric chemotherapy source was retrieved, so the PRIOR covers adjuvant solid-tumour chemotherapy only. The owner may decide to lower the slot (an update cannot).

## Sources (retrieved, abstract only, tier L)
| PMID | What the abstract reports |
|---|---|
| 22152853 | EBCTCG, 100,000 women, 123 randomised trials: gains correspond to about one-third breast cancer mortality reduction; absolute 10-year gain depends on absolute risk without chemotherapy; low absolute risk implies low absolute benefit; toxicities recorded. The abstract was read partly (interpretation section) |
| 26527776 | MOSAIC updated 10-year survival, 2,246 patients with resected stage II to III colon cancer: 10-year overall survival 71.7 % with FOLFOX4 versus 67.1 % with LV5FU2, HR 0.85, P = .043 in the whole population; stage II 78.4 % versus 79.5 %, HR 1.00 (P = .980); stage III 67.1 % versus 59.0 %, HR 0.80 (P = .016); mismatch-repair deficiency prognostic, BRAF mutation not prognostic for overall survival [L, abstract only, read in repair round 1] |

Repo review: `docs/litterature-par-cancer/conventionnels.md` rows on FOLFOX, IDEA (3 versus 6 months), FOLFIRINOX neoadjuvant, with diarrhoea grade 3 or more rates in some arms. Tier X in this card.

## Evidence level
E1 for survival in adjuvant settings with large trials.

## Harms (equal weight)
Acute and late toxicities are recorded as present in 22152853 (taxane, anthracycline and other toxicities) but not itemised in the retrieved text; the MOSAIC abstract reports no toxicity figures. Cumulative neuropathy and cardiac effects: recalled, unretrieved, tier X. Treatment-related deaths: not retrieved. The harm column is incomplete: harms unquantified in the retrieved abstracts.

## Interactions
Herb-drug and supplement interactions with cytotoxics (enzyme induction lowering exposure, for example irinotecan): see `combinations_interactions.md`.

## Refuting observation
The MOSAIC stage split (no benefit signal in stage II, benefit in stage III) is a case where the absolute-risk reading and the proportional reading give different predictions; it is a test case, not a verdict. A proportional benefit that varies strongly with absolute baseline risk in the opposite direction to the meta-analysis pattern would refute the multiplier reading. A response signature unrelated to proliferation markers would refute the kill mechanism.

## Data requests
Trial-level tables of proportional effect by biomarker and baseline risk, with grade 3 or more toxicity counts per arm.

## Status
PRIOR retained from the seed: two retrieved sources (EBCTCG read in part, MOSAIC abstract read), both adjuvant breast or colon. Needs owner decision whether PRIOR holds for a family-level chemotherapy slot.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
