Drafted 2026-11-28 by a language model, not reviewed by a human.

# L2 card: multiple myeloma and its precursors

Status target: PRIOR (sources retrieved, abstract-only). No fit exists in this repository for myeloma. Myeloma is the cancer in this unit with the clearest precursor ladder, so it is the best candidate for a multistate extension of layer 1. Tiers: [L] retrieved in this run, [X] recalled and unretrieved, [C] computed in the repository. Figures come from abstracts only.

## 1. Cell of origin and organ
- Clonal plasma cells in the bone marrow. Multiple myeloma always develops from an asymptomatic precursor: monoclonal gammopathy of undetermined significance (MGUS), then smouldering myeloma (SMM) [L, PMID:41571958, abstract only; PMID:25838344].
- Active disease is defined by the 2014 IMWG SLiM-CRAB criteria [L, PMID:41571958, abstract only]. A subset of formerly smouldering cases with at least 80% risk of progression within 2 years is now reclassified as myeloma [L, PMID:25838344, abstract only].

## 2. Drivers and epigenetic programmes (generic)
- Epigenetic alterations contribute to drug resistance through bone-marrow adhesion (cell adhesion-mediated drug resistance) [L, PMID:27411688, review abstract only].
- Early immune changes along the ladder: single-cell RNA sequencing of marrow from MGUS, SMM and myeloma shows increased NK cell abundance early, loss of GrK+ memory cytotoxic T cells as early as SMM, and MHC class II dysregulation in monocytes with T-cell suppression in vitro [L, PMID:33409501, abstract only]. This is direct evidence for a changing clearance term between stages.
- Chromosomal drivers (hyperdiploidy, IgH translocations, 1q gain, del(17p)): del(17p), LDH and 1q gain enter staging [L, PMID:35605179]; the origin events are recalled, unretrieved [X].

## 3. Exposures and attributable fractions
| Exposure | Figure | Tier and source |
|---|---|---|
| Overweight, obesity | incidence RR 1.12 (1.07-1.18) overweight and 1.21 (1.08-1.35) obese versus normal weight; mortality RR 1.15 (1.04-1.27) and 1.54 (1.35-1.76); 15 cohort studies on incidence | [L] PMID:21354783, abstract only; earlier meta-analyses PMID:17680557 and the umbrella review PMID:37139871 agree in direction |
| Country-level lifestyle factors | incidence and mortality associated with human development index, physical inactivity, overweight, obesity, diabetes | [L] PMID:35843248, abstract only; ecological |
| Premalignant state itself | progression of MGUS to myeloma or related disorders about 1% per year; cumulative 12% at 10 years, 25% at 20, 30% at 25; relative risk 7.3 versus the general population | [L] PMID:11856795, abstract only |
| Ionising radiation, pesticides, family history | recalled, unretrieved | X |

No population attributable fraction for myeloma was retrieved. The BMI relative risks together with an overweight prevalence could give one; not computed here.

## 4. Age and sex pattern, stage structure
- Global 2020: 176,404 cases (14% of 1,278,362 leukaemia, lymphoma and myeloma cases); age-standardised incidence 1.78 and mortality 1.14 per 100,000; highest in Australia and New Zealand (4.86), northern America (4.74), northern Europe (3.82), lowest in western Africa (0.81); rising incidence in men aged 50 or more in several countries; mortality decreasing overall [L, PMID:35843248, abstract only].
- MGUS occurs in up to 2% of people aged 50 or more in the Mayo series [L, PMID:11856795]. In Iceland, among 75,422 screened people aged 40 or more, 3,668 had MGUS (4.9% by simple division of the retrieved counts [C, arithmetic on L numbers]) [L, PMID:39721598, abstract only].
- Staging: R-ISS (4,445 patients, 11 trials) combines the International Staging System, chromosomal abnormalities by FISH and LDH into three groups [L, PMID:26240224]; R2-ISS (10,843 patients, 16 trials) adds 1q gain and was built because about 60% of patients were intermediate in R-ISS [L, PMID:35605179].

## 5. Subtypes that behave differently
Low-risk SMM is indolent like MGUS, whereas nearly half of high-risk SMM progress to symptomatic myeloma within 2 years [L, PMID:41571958]. Light-chain MGUS needs a revised free-light-chain definition [L, PMID:40440024]. IgM and light-chain-only precursors progress to different diseases (IgM lymphoma, Waldenstrom, amyloidosis: relative risks 2.4, 46.0 and 8.4 in the Mayo series, versus 25.0 for myeloma) [L, PMID:11856795].

## 6. Mapping to layer-1 parameters
| Parameter | Proposed reading | Status |
|---|---|---|
| r (initiation) | rate of appearance of a clonal plasma cell population; observable as MGUS prevalence by age | measurable, mapping ASSUMPTION |
| g (net growth) | growth of the clone between MGUS, SMM and myeloma; observable via M-protein trajectories | ASSUMPTION; blood-clone growth in the repository (`results/clone_growth_measured_log.txt`, C-042) is for stem-cell clones, not plasma cells |
| rho (conversion) | MGUS to myeloma at about 1% per year, apparently near constant over decades [L, PMID:11856795] | a constant rate read from one cohort; ASSUMPTION |
| clearance | immune surveillance lost along the ladder [L, PMID:33409501] | ASSUMPTION; see l1_immune_layer |
| lag | years to decades between MGUS and myeloma | ASSUMPTION |

## 7. Repository material
No myeloma fit. Core: `cellmodel/clonal_expansion.py`, `program/MODEL.md`; blood clone growth: `results/clone_growth_measured_log.txt` (C-042); immune layer: `docs/IMMUNITE-FACTEURS.md`.

## 8. What would fill the slot
Age-specific MGUS prevalence and myeloma incidence by sex, from the same population (the Icelandic screening cohort is the natural source); serial M-protein measures to estimate g; progression rates by sex, ancestry and M-protein level.

## 9. What would refute the mapping
- Age-specific MGUS prevalence combined with a constant conversion rate cannot reproduce the myeloma incidence curve by age: rho is not constant, or r is not age-linear.
- Screened and unscreened MGUS progression rates differ greatly, showing the clinical series are biased by detection.
- Immune changes in SMM do not track conversion hazard, undermining the clearance reading.
