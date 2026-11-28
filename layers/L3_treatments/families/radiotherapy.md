# Family card: radiotherapy

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure only; no advice. Slot: `l3_conventional_radiotherapy`.

## Lever mapping
Burden removal N and local kill (a g-down term on the irradiated volume). Harm channel h carries a dose-dependent late term on normal tissue.

> Repair note r1: independent-source count is two, not three. NSABP B-06 (12393820) is one of the trials pooled in the EBCTCG meta-analysis (22019144), so the two count as one source of benefit evidence; the second independent source is the heart-dose case-control study (23484825), which is harm evidence. All three are breast cancer. Head and neck, prostate, lung, brain and rectal radiotherapy are not retrieved. Read the slot as "breast radiotherapy". The owner may lower the family-level PRIOR (an update cannot).

## Sources (retrieved, abstract only, tier L)
| PMID | What the abstract reports |
|---|---|
| 22019144 | EBCTCG individual-patient meta-analysis, 10,801 women, 17 trials: radiotherapy after breast conservation reduced the 10-year risk of any first recurrence from 35.0 % to 19.3 % and the 15-year risk of breast cancer death from 25.2 % to 21.4 %; about one breast cancer death avoided by year 15 per four recurrences avoided by year 10; absolute benefits vary with patient characteristics |
| 23484825 | Case-control study, 2168 women: rates of major coronary events rose linearly with mean heart dose, 7.4 % per gray (95 % CI 2.9 to 14.5), no apparent threshold, starting within 5 years and continuing into the third decade |
| 12393820 | NSABP B-06: radiotherapy lowered ipsilateral recurrence; a marginal decrease in breast cancer death was partly offset by deaths from other causes |

## Evidence level
E1 for recurrence and breast cancer death (benefit). Harm evidence for the heart is E4 (case-control with dose reconstruction), tier L.

## Harms (equal weight)
Heart: linear in mean heart dose, no threshold, long latency (23484825). Other-cause deaths offsetting the gain (12393820). Second cancers: not covered by the retrieved abstracts (recalled, unretrieved, tier X). Acute skin and tissue effects: not retrieved.

## Interactions
Concurrent systemic agents change normal-tissue tolerance (hypothesis; recalled, unretrieved, tier X). Antioxidant supplements during radiotherapy: no retrieved human evidence; see `diet_fasting_energy.md`.

## Time pattern
Benefit in the first decade; harm term starts early and runs for decades. A model that nets them in one number hides the crossing.

## Refuting observation
The one-in-four ratio between avoided recurrences and avoided breast cancer deaths in the EBCTCG meta-analysis comes from the same data that suggested the N reading, and it follows from any mechanism that removes recurrence. It does not isolate N and is not used here as support or as a refutation. A refutation has to come from other data: unchanged local recurrence together with a survival gain, or the same burden-removal pattern failing at a different tumour site or endpoint. A heart-dose slope with a threshold would refute the linear harm term. Funding and interests: not recorded in this card (tier X).

## Data requests
Dose-volume histograms with long follow-up for cancer and non-cancer death; modern techniques that lower heart dose.

## Status
PRIOR in the manifest: three retrieved abstracts, two independent (benefit: EBCTCG with B-06 inside it, one benefit source; harm: heart-dose study), breast only. Under the L3 PRIOR rule (`../README.md`, repair round 2, item 4) the benefit side has one independent source. Needs owner decision to lower.


## Funding, interests and evidence mix (repair round 2, same fields for every family)
Funding and interests: not recorded for the rows of this card (tier X) unless a row says otherwise; to be filled from each retrieved abstract, with "funding not in abstract" where the abstract is silent. The rule applies to conventional and alternative rows alike (`../README.md`, item 5). Harm fields not itemised above read "harms unquantified in the retrieved abstract". Evidence mix (efficacy against harm sources) is the slot evidence list in `../manifest.json`; it is not yet tabulated per card.
