# L3 Treatments: levers on the models, with evidence and harms

Drafted 2026-11-28 by a language model, not reviewed by a human. Research infrastructure and hypothesis generation only. Policy: `../POLICY.md`. This layer ranks nothing for patients, gives no dose, no advice and no individual figure. Individual questions belong to an oncology team.

Sources and tiers: [A] kernel-checked, [C] computed and audited, [L] cited and retrieved in this run (PubMed, abstract only, stated each time), [X] unverified (recalled, or taken from a repository review without being retrieved here). Repository reviews (`docs/TRAITEMENTS-PAR-CANCER.md`, `docs/TRAITEMENTS-ALTERNATIFS.md`, `docs/litterature-*/`) were written from abstracts by a language model and not checked by a human; what is read from them is marked "repo review".

## Scope

L3 asks one question for every treatment, conventional, traditional or alternative: through which term of the models does it act, how large and how fast is the effect in published data, what would refute that reading, and what harm does it carry. It holds no organ detail (L2), no assay detail (L4), no risk (L5) and no prevention plan (L6).

Equal rigour rule. Conventional, traditional and alternative families use the same table, the same evidence ladder and the same harm column. Benefits and harms get the same space. A family with no retrieved source says so; it is neither praised nor dismissed.

## Reading the symbols (added in repair round 1)
The lever symbols (g, N, c, r, s, k, m(t), h, b) are labels for a mapping assumption, not the fitted parameters of cell model C2. The fitted C2 g is a pre-diagnosis net growth of an initiated clone, inferred from NHANES age-at-death patterns (`program/TREATMENT-GOAL.md` section 2). Treatment papers report on-treatment tumour dynamics, a different quantity. E47 (C-068, likelihood ratio 18.64 against a bar of 3.84) refuted replacing the fitted g with a measured clone growth, so the two cannot be assumed to coincide. The mapping-validity gate G-T4 of `program/TREATMENT-GOAL.md` has not been passed. Every "g down" or "g up" in this layer therefore reads as "a post-diagnosis tumour growth term, written g_tumour here when the distinction matters", and an "N" is a clone mass step, never a C2 parameter. No row of this layer is a model statement about C2 until G-T4 is passed.

## Lever taxonomy

State variables come from `layers/L1_general_biology/README.md` (r, g, rho, lag, clearance c, e(t), m(t)). L3 adds the levers that only treatment creates.

| Lever | Symbol | What moves | Typical time pattern | Example families |
|---|---|---|---|---|
| Initiation | r | rate of new initiated cells | slow, builds over years, fades after stop | exposure removal; chemoprevention (L6 overlap) |
| Net clone growth | g | division minus loss of initiated or malignant clones | quick onset, quick offset if g only | cytotoxics, hormonal blockade, some repurposed drugs |
| Conversion | rho | initiated to malignant | slow | not isolated by any retrieved trial |
| Immune clearance | c | extra loss by immune removal | delayed response, possible long tail | checkpoint blockade, cell therapy |
| Burden removal | N | direct removal of clone mass or volume | step at the time of the act | surgery, local ablation, radiotherapy |
| Resistance | s, k | selection and switching between sensitive and resistant clones | response then regrowth; depends on schedule | targeted, hormonal, any kill agent |
| Microenvironment and host | m(t) | stroma, metabolism, inflammation, fitness | slow, weak, mostly surrogate | exercise, diet, mind-body |
| Detection and lag | lag | years from first malignant cell to detection | shifts timing, not biology | surveillance after treatment |
| Harm channel | h | toxicity, second cancers, competing risks, interaction, substitution of effective care | acute, late or both | all families |
| Behaviour and access | b | adherence, delay, refusal of effective care | one observational cohort reports excess deaths where alternative medicine replaced all conventional treatment in curable disease (association, residual confounding; PMID:28922780); no other retrieved source | alternative medicine used instead of conventional treatment (not alongside it) |

## How an effect is mapped to a lever

1. Record the published effect with endpoint, population, comparator, time pattern and the tier of the source (a retrieved abstract is [L]; a number seen only in a repo review is [X]).
2. List the competing readings of the effect and the observable that separates them. Time pattern is a hint only, never a proof. A step at the act is compatible with N, but also with a kill of a sensitive fraction (g_tumour) for chemotherapy and radiotherapy. A fast-on, fast-off effect is compatible with g_tumour, but also with a symptom effect. A delayed effect with a long tail is compatible with c, but also with a cure-fraction mixture, non-proportional hazards or responder heterogeneity, none of which changes c. An effect on a surrogate only (CRP, a clock, a count) is compatible with m(t) and claims nothing about cancer. Separating observables: resistant fraction before treatment, a biomarker dose-response, a held-out trial of another cancer.
3. Write the mapping as a hypothesis: lever, expected sign, expected time pattern, expected modifier (for example a biomarker subgroup).
4. Write the refuting observation before reading more data, and take it from a different dataset or endpoint than the one that suggested the lever. A lever chosen to fit a time pattern cannot be refuted by that same pattern. A mapping that no observation can refute is rejected.
5. A mapping is promoted only by the slot ladder in `../POLICY.md`; this layer never sets FITTED.

What refutes a mapping, by lever:

| Lever claimed | Refuting observation |
|---|---|
| g | effect persists unchanged long after stopping; effect with the wrong age or site pattern; a trial null where the model predicts a visible effect (C-085, C-088, C-089 style consistency reads) |
| N | no change in local recurrence; survival gain that appears before any plausible burden change |
| c | benefit with no dependence on any immune biomarker and no delayed tail |
| s, k | resistant fraction measured before treatment does not predict regrowth timing |
| m(t) | surrogate moves, hard endpoint does not (the repository already holds such cases: CRP, folate methylation, caloric restriction markers) |
| b | substitution cohort with matched stage shows no excess risk |

## Harm channel

Every family file has a harm section with the same fields: acute toxicity, late toxicity, second cancers, interaction, substitution or delay of effective care, and evidence tier of each. Harm enters the models as a separate output h and as competing-risk hazards, never as a negative benefit netted into one number. A benefit with no harm column filled is flagged incomplete.

## Interactions and resistance

Interactions: pharmacokinetic (enzyme and transporter induction or inhibition), pharmacodynamic (additive toxicity, bleeding, serotonergic), and nutritional (antioxidant against pro-oxidant therapy). Handling: `families/combinations_interactions.md`. Herb-drug rows are hypotheses with the direction taken from retrieved sources; the direction can differ between animal and human data and both are recorded.

Resistance: two or more clone types with different sensitivity, switching and cost of resistance, treatment schedule as input. Handling: `families/resistance_evolution.md`.

## Files

- `LEVERS.md`: one-table map from family to lever, time pattern, evidence level and harms.
- `families/*.md`: one card per family, 13 cards.
- Slots: `manifest.json` (changes go through `results/layers_updates/l3.json`).

## Evidence level used in the tables

| Level | Meaning |
|---|---|
| E1 | randomised, hard endpoint (survival, recurrence), replicated or meta-analysed |
| E2 | single randomised trial on a hard endpoint, or replicated with mixed results |
| E3 | randomised, surrogate, symptom or patient-reported endpoint |
| E4 | observational, with the usual confounding stated |
| E5 | animal, in vitro or model only |
| E0 | no retrieved human study |
| H | harm evidence only (the level applies to harm, not benefit) |

## Data this layer invites

Trial-level tables (effect, time pattern, subgroup, harm counts) in `layers/intake/`; contamination assays of traditional preparations; prospective herb-drug exposure registries; schedule-resolved tumour dynamics for resistance fits; trials of exercise, diet and mind-body with recurrence or survival endpoints.

## Round 2 additions (cancer-by-modality coverage)
- `MATRIX.md`: cancer-by-modality matrix with the retrieved source per cell and an explicit list of cancers with no evidence; table of L3 to L2 slot dependencies.
- `families/chemotherapy_haem_germ_cell.md`, `families/radiotherapy_non_breast.md`, `families/immunotherapy_long_term_tail.md`: the three slots that were EMPTY.
- `families/novel_conventional_modalities.md`: antibody-drug conjugates, CAR T and bispecifics, radioligand therapy, proton and stereotactic radiotherapy, one slot each.
- `families/traditional_systems_detail.md`: one slot per system (TCM, Ayurveda, Unani, Kampo, homeopathy, mistletoe, hyperthermia, cannabinoids, ketogenic diet).
- Cards total: 13 from round 1 plus 5 from round 2.
- Dependency rule added: a family slot lists the L2 slot of each cancer in which it holds a retrieved source (`MATRIX.md`, last table). The mapping rule and the lever symbols are unchanged.
- Coverage statement: a family-level PRIOR means "at least two retrieved sources for some cancers", not "evidence for all cancers"; the matrix says which.

## Repair round 2 (second critic pass)

**1. The lever column is a reader's label, not a test in C2.** Cell model C2 has no post-diagnosis state (`program/TREATMENT-GOAL.md` section 2.3). No lever in this layer can be tested by any model in the repository. Treat the "model lever" cells as hypotheses written for a future model with a treated state. The lever table is not a mapping onto C2 states.

**2. Lever classes.** Three kinds of effect are kept apart, because a proportional growth multiplier cannot produce all of them:
| Class | What it means | Example families | Observable that separates it |
|---|---|---|---|
| Growth term (g_tumour) | a rate change acting on surviving tumour | endocrine therapy, some targeted agents | effect fades after stopping; hazard ratio roughly constant |
| Burden step or kill fraction (N, kill) | a fraction of cells removed at an act or course | surgery, radiotherapy, many cytotoxic courses | step at the act; local recurrence changes |
| Cure-fraction mixture | micrometastatic disease eradicated or not, a share of patients never recur | adjuvant chemotherapy (MOSAIC stage III HR 0.80, stage II HR 1.00 as read in the chemotherapy card), haematological and germ-cell regimens | plateau of the survival curve; benefit tied to baseline risk |
Immune clearance (c), host (m(t)) and harm (h) are as in the lever table.

**3. Dependency rule (L3 to L2).** A family slot lists the L2 slot of a cancer when a retrieved source for that cancer exists. This is evidence presence, not model dependence. It says nothing about whether the L2 model could represent the treatment.

**4. One PRIOR rule for L3 (replaces the earlier mixed readings).** A family slot keeps PRIOR only if it holds at least two retrieved human sources on the slot's own question (the benefit lever, or the harm lever when the slot is a harm slot), counted as independent trials, not as reports, and not already counted as the support of another slot's PRIOR. Contamination and substitution surveys are harm evidence about other products or populations. They do not count as support for a benefit lever. "PRIOR for the knowledge state" is not a status defined in `../POLICY.md` and is not used. Under this rule the slots listed in `MATRIX.md` (section "Overlap and independence") need an owner decision to lower; an author cannot lower a status. The acceptance field of each carries the same note.

**5. Same fields for every family, harms and interests.** Every family file states, in the same words:
- Harm fields: acute, late, second cancer, interaction, substitution or delay of effective care, contamination or adulteration (where relevant). A field with no retrieved figure reads "harms unquantified in the retrieved abstract", for conventional and traditional families alike. The traditional-plants card holds product-level harm sources (surveys of products); the conventional cards hold trial-level harm lines. The two are not the same kind of evidence, and neither is netted against benefit.
- Funding and interests: sponsor, funding statement and author interests, taken from the retrieved abstract. If the abstract does not say, the field reads "funding not in abstract". Until each row is checked, the family file reads "funding and interests not recorded in this card (tier X)". The check applies to conventional and alternative rows alike; earlier, only mistletoe and hyperthermia sources were checked, which tilted the layer. Pivotal conventional trials are commonly industry-sponsored (recalled, tier X); that is a reason to record the field, not a verdict on any trial. Where the abstract states funding, it is recorded in the row (for example ALASCCA: Swedish Research Council and others, PMID:40961426).
- Evidence mix: the count of efficacy sources and harm sources of the family, stated in the "Evidence mix" line of the file.
