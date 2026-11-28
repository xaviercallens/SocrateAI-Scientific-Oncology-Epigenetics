# Family card: diets, fasting and energy restriction

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_alt_diet_fasting_energy` (PRIOR in the manifest).

## Lever mapping
m(t) through insulin, IGF-1 and glucose; g claimed from animal data. In the repository's own tests the metabolic terms were not retained on cancer death (E14, E19, E35, E23; `docs/TRAITEMENTS-ALTERNATIFS.md` section 4), so the mapping to g is a hypothesis with a stated tension.

## Sources (retrieved in this run, abstract only, tier L)
| PMID | What the abstract reports |
|---|---|
| 32576828 | DIRECT, 131 patients, HER2-negative breast cancer: fasting-mimicking diet around neoadjuvant chemotherapy; no difference in toxicity; radiological response odds ratio 3.168 (P = 0.039); per-protocol pathological response odds ratio 4.109 (P = 0.016); phase 2 |
| 33179154 | DIRECT quality-of-life analysis: scores fell in both arms and recovered; per-protocol adherent patients had better functioning scores |
| 34487222 | ERGO2 diet diaries: caloric and carbohydrate goals met by 20 patients; leptin and insulin fell; control group ate less than expected, complicating interpretation. This is a secondary analysis; the primary survival result was not retrieved |
| 33261052 | ERGO2 MR-spectroscopy subtrial, 50 randomised: ketogenic diet with intermittent fasting plus re-irradiation, metabolism measured |
| 35608580 | MA.32, metformin versus placebo, breast cancer: incidence rates of invasive disease-free survival events 2.78 versus 2.74 per 100 patient-years in the ER/PgR-positive group (no difference); futility declared in ER/PgR-negative |

Repo review (tier X here): ketogenic ERGO2 primary negative, metformin null in STAMPEDE and MAST, WHI low-fat diet secondary signal, CALERIE markers (`docs/litterature-alternatifs/regimes.md`, `docs/litterature-par-cancer/regimes-energie.md`, `docs/litterature-par-cancer/jeune.md`).

## Evidence level
E2 on tumour response (DIRECT, phase 2, non-significant on a primary-type endpoint per repo review); E1 null for metformin; E4 for observational diet associations.

## Harms (equal weight)
Malnutrition and cachexia risk in pancreatic and other wasting cancers (repo review, tier X). Dexamethasone omission in the DIRECT fasting arm is a protocol feature, not a safety result. Substitution of diet for treatment: see the substitution row in `LEVERS.md`.

## Interactions
Calorie and protein restriction can change drug exposure and tolerance: hypothesis, no retrieved source. Antioxidant megadoses: see `traditional_plants_systems.md` and the ATBC rows in `repurposed.md`.

## Refuting observation
A replicated null on pathological response in a larger randomised trial refutes the tumour-response signal. A surrogate (insulin, leptin) shift with no change in any hard endpoint is a refutation of the m(t) to cancer path, as already seen for metformin in MA.32.

## Data requests
Randomised trials with recurrence or survival endpoints; serial insulin, IGF-1, glucose, ketones with tumour dynamics.

## Status
PRIOR retained: five retrieved sources, abstract only.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
