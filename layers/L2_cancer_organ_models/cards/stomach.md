Drafted 2026-11-28 by a language model, not reviewed by a human.

Research infrastructure and hypothesis generation only. Nothing here is a diagnosis, a treatment, a risk figure for a person or an instruction to a person. Sources were retrieved from PubMed in this run; every reading was of the abstract only, never the full text, and is marked as such. Tiers: [L] cited and retrieved, [X] unverified (recalled or assumed), [C] computed and audited, [A] kernel-checked.

# Stomach (gastric adenocarcinoma): cancer-organ card, layer 2

Slot: l2_stomach. Target status of this card: PRIOR. No fit exists in this repository for gastric cancer.

## 1. Cell of origin and organ

- Gastric adenocarcinoma arises in gastric epithelium. Precursor states are atrophic gastritis, gastric intestinal metaplasia and dysplasia, grouped as gastric premalignant conditions, which carry an increased risk of progression to adenocarcinoma [L, PMID:40072510].
- Infection with Helicobacter pylori is strongly associated with gastric cancer [L, PMID:32205420].

## 2. Drivers and epigenetic programmes

A molecular evaluation of 295 primary gastric adenocarcinomas proposed four subtypes [L, PMID:25079317, abstract only]:

| Subtype | Features |
|---|---|
| Epstein-Barr virus positive | recurrent PIK3CA mutations, extreme DNA hypermethylation, amplification of JAK2, CD274 (PD-L1) and PDCD1LG2 (PD-L2) |
| Microsatellite unstable | elevated mutation rate, mutations in genes for targetable oncogenic signalling proteins |
| Genomically stable | enriched for the diffuse histology; RHOA mutations or fusions of RHO-family GTPase-activating proteins |
| Chromosomal instability | marked aneuploidy, focal amplification of receptor tyrosine kinases |

The extreme hypermethylation of the EBV subtype is the one epigenetic programme retrieved; other epigenetic findings (for example CDH1 promoter methylation in diffuse cancer) are recalled, unretrieved [X].

## 3. Established exposures

| Exposure | Retrieved evidence | Source |
|---|---|---|
| H. pylori infection | eradication reduced gastric cancer incidence in healthy infected adults (RR 0.54, 95 % CI 0.40-0.72), mainly East Asian trials, which also bears on causal weight | PMID:32205420 |
| Other exposures (salt-preserved food, smoking, alcohol, family history, EBV) | recalled, unretrieved [X] | none |

Attributable fraction of H. pylori: not retrieved. Do not infer it from the RR above; the trial effect is the effect of treatment in an infected cohort, not a population attributable fraction.

## 4. Age, sex, geography, stage

- In the US, incidence is 2- to 13-fold higher in non-White individuals, notably early-generation immigrants from high-incidence regions; US 5-year survival is 36 %, because few cases are diagnosed early [L, PMID:40072510].
- Age-specific incidence by sex, and stage distribution by region: not retrieved; requested in section 8.

## 5. Subtypes that behave differently

- Molecular subtypes above, with distinct immune and mutational profiles [L, PMID:25079317].
- Histological split (intestinal and diffuse) is referenced through the genomically stable group, enriched for diffuse histology [L, PMID:25079317]. The Lauren classification itself is recalled, unretrieved [X].
- Cardia versus non-cardia location behaves differently [X, recalled, unretrieved].

## 6. Mapping to layer-1 parameters

| Parameter | Proposed reading for stomach | What is assumption |
|---|---|---|
| r (initiation) | rate of acquiring a driver state in gastric stem or progenitor cells, raised by H. pylori inflammation | that infection acts through r and not through g; the eradication trial shows an effect on incidence but not through which parameter |
| g (net growth) | clonal expansion of metaplastic or dysplastic fields | field cancerisation may make g depend on field extent [X] |
| rho (conversion) | dysplasia to invasive cancer | single rate; EBV and MSI subtypes may have different rho [X] |
| clearance | immune control; EBV and MSI tumours are immune-rich (PD-L1 axis, high mutation load) | which side of clearance the subtypes sit on is a hypothesis |
| lag | years from field change to diagnosis; endoscopic detection shortens it | lag set by detection programme in some countries [X] |

## 7. Repository material

- No gastric fit. docs/MODELE-DUAL.md line 179 lists a consensus reference on individualised starting age of gastric cancer screening; it was not retrieved in this run (tier X here).
- cellmodel/tissues.json has no stomach entry. docs/MODELE-BIOLOGIQUE.md gives the reference model.

## 8. Data that would fill the slot

1. Registry incidence by age and sex for cardia and non-cardia separately, by region and migrant status.
2. Stage distribution under screening and no-screening regimes.
3. H. pylori prevalence and eradication timing in cohorts with later cancer.
4. Serial endoscopy cohorts of atrophy and intestinal metaplasia for g and rho.

## 9. What would refute the mapping

- Incidence curves for non-cardia cancer that continue to rise with age at the same slope in eradicated and non-eradicated cohorts (r would not carry the infection effect).
- Cohort data showing that metaplasia extent does not predict incidence (field-based g would fail).
- Subtype-specific incidence curves that coincide (the idea that subtypes differ in rho would fail).

## Sources

| PMID | DOI | Reading | Tier |
|---|---|---|---|
| 25079317 | 10.1038/nature13480 | TCGA molecular classification; abstract only | L |
| 40072510 | 10.14309/ajg.0000000000003350 | ACG guideline on premalignant conditions; abstract only | L |
| 32205420 | 10.1136/gutjnl-2020-320839 | H. pylori eradication meta-analysis; abstract only | L |
