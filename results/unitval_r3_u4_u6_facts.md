Written 2026-11-29 by a language model; not human-checked.

# Unit validation round 3: retrieved facts for U4 and U6

Retrieval only: no model, no verdict. Files written: `results/unitval_r3_u4.json`, `results/unitval_r3_u6.json`, this file. Only what was read in this run is reported. Numbers come from text or tables, never from a figure (two values come from the text of figure legends and are marked).

Sources of text: Europe PMC REST (search with abstracts; `fullTextXML` for open-access articles) and the PubMed tools (full text of PMC author manuscripts, article metadata). According to PubMed, the articles read through the PubMed tools are: Tomasetti 2015 ([10.1126/science.1260825](https://doi.org/10.1126/science.1260825)), Luebeck 2019 ([10.1158/0008-5472.CAN-18-1682](https://doi.org/10.1158/0008-5472.CAN-18-1682)), Hannum 2013 ([10.1016/j.molcel.2012.10.016](https://doi.org/10.1016/j.molcel.2012.10.016)), Heinke 2022 ([10.1016/j.cels.2022.05.001](https://doi.org/10.1016/j.cels.2022.05.001)), Weinstein 1984 ([10.1111/1523-1747.ep12261462](https://doi.org/10.1111/1523-1747.ep12261462)), Catlin 2011 ([10.1182/blood-2010-08-303537](https://doi.org/10.1182/blood-2010-08-303537)).

Downloads are in `/mnt/data/xdev-cache/tmp/claude-1000/-home-<user>-SocrateAI-Scientific-Oncology-Epigenetics/e9d37158-00e1-4a47-89a4-f6d4381c7ee5/scratchpad/dl_r3` (XML and search JSON) and `/mnt/data/xdev-cache/tmp/claude-1000/-home-<user>-SocrateAI-Scientific-Oncology-Epigenetics/e9d37158-00e1-4a47-89a4-f6d4381c7ee5/scratchpad/dl_r3_tv` (Tomasetti attempts), read with `python3 -I`. The scratch space is temporary.

## Part A (U4): DNA methylation at Polycomb-target and bivalent sites with age

### What the rows are

One row per (article, direction): 26 rows from 22 articles. Counts of rows: rise 22, fall 3, no change 1. Rows are not independent studies; see groups below.

Almost every statement is an enrichment statement: among the sites that gain methylation with age, Polycomb-target or bivalent sites are over-represented. That is weaker than "methylation at Polycomb-target sites rises at rate x". No article read gives a rate per year for a Polycomb-defined site set, except the pre-selected sets of Yang 2016 and Teschendorff 2020.

### Where each statement sits

| PMID | Study | Direction | Where |
|---|---|---|---|
| 20219944 | Teschendorff 2010 | rise | abstract (odds ratio 5.3 [3.8-7.4]) |
| 20219945 | Rakyan 2010 | rise | abstract |
| 27716309 | Yang 2016 | rise | abstract; results, "Construction of the epiTOC model" |
| 32580750 | Teschendorff 2020 | rise | background, methods, discussion |
| 24138928 | Horvath 2013 | rise | results, "What is known about the 353 clock CpGs?"; legend of Additional file 9 |
| 23034122 | Horvath 2012 | rise | abstract; results, "Consensus module analysis with WGCNA" |
| 34196129 | Voisin 2021 | rise | abstract; results on enrichment of regions |
| 39242518 | Seale 2024 | rise | abstract; results, "Aging is associated with widespread changes..." |
| 39242518 | Seale 2024 | fall (weak Polycomb-repressed state) | same results section |
| 27654999 | Slieker 2016 | rise | abstract; results on variable positions |
| 27654999 | Slieker 2016 | fall (weak Polycomb-repressed regions, 3.7-fold) | results on variable positions |
| 29848354 | Slieker 2018 | rise | abstract; results, "Gain-aDMPs are tissue-specific..." |
| 28056824 | Xu 2017 (children) | rise (bivalent start sites) | abstract; results, "Characterization of da-DMSs and ia-DMSs" |
| 28056824 | Xu 2017 (children) | fall (bivalent enhancers) | same results section |
| 39118140 | Jain 2024 | rise (colon, lung) | abstract; results, "Enrichment of CpG sites within genomic features" |
| 42448427 | Oliveros 2026 | rise (multiple tissues) | abstract |
| 42448427 | Oliveros 2026 | no change (gonads) | abstract |
| 34796338 | Shchukina 2021 | rise | abstract |
| 25404168 | Reynolds 2014 | rise | results, "Characterization of Hyper and Hypo Age-dMS" |
| 24034465 | Day 2013 | rise | results on chromatin landscapes; discussion Table 5 |
| 25271306 | Fernandez 2015 | rise | results, "Hypermethylated CpG sites during aging..." |
| 23028473 | Watson 2012 | rise | abstract |
| 24196486 | Johnson 2014 | rise | abstract |
| 37463750 | Senapati 2023 | rise | abstract |
| 24973978 | Noreen 2014 | rise | abstract; results on lifestyle-modulated methylation |
| 31829249 | Yamashita 2019 | rise | abstract |

### The loss and no-change side

Searched with the same effort as the gain side: two mirrored Europe PMC abstract searches (gain terms: 13 hits; loss, stable or no-change terms: 29 hits), one search by solid tissue (24 hits), one for negative wording (59 hits), and a keyword search for both directions in each full text.

- No article read reports a fall, or no change, at Polycomb-target CpG islands or bivalent promoters in a healthy adult somatic tissue.
- Three "fall" rows exist, all for other Polycomb-related classes: the weak Polycomb-repressed chromatin state in adult blood (Seale 2024; Slieker 2016) and bivalent enhancers in children's blood (Xu 2017). Each sits in an article that also reports a rise at Polycomb CpG islands or bivalent promoters.
- One "no change" row: Oliveros 2026, abstract, "but not in the gonads". The abstract does not say which gonad, nor whether methylation is flat or falls. Full text not available.
- Jain 2024 analysed nine tissues and states the repressed-Polycomb enrichment for colon and lung only. Nothing was read about the other seven; this is a missing statement, not a "no change".
- Slieker 2016 also says both gain and loss variable positions "were enriched for polycomb repressed regions".
- Horvath 2013: clock sites that fall with age "show no significant relationship" to Polycomb targets.

### Independence

Groups are connected components of shared authors among the listed articles, computed from Europe PMC author strings (name collisions possible).

- Group A: Teschendorff 2010, Yang 2016, Teschendorff 2020 (Teschendorff; Widschwendter and Beck also on 2010 and 2016) and Rakyan 2010 (Rakyan and Leslie are authors of Yang 2016). Yang 2016 and Teschendorff 2020 use the Hannum blood data and the same pre-selected sites.
- Group B: Horvath 2013, Horvath 2012, Voisin 2021 (Horvath co-author), Seale 2024 (Voisin, Eynon), Slieker 2016 (van den Berg, shared with Horvath 2012), Slieker 2018, Xu 2017 (Bonder, Wijmenga, Zhernakova, shared with Slieker 2016). The links between the Horvath, Voisin and Slieker sub-groups are thin (one or two shared authors).
- Jain 2024 and Oliveros 2026 have no shared author but both use GTEx: possible data overlap, not checked.
- Singletons by author: Shchukina 2021, Reynolds 2014, Day 2013, Fernandez 2015, Watson 2012, Johnson 2014, Senapati 2023, Noreen 2014, Yamashita 2019.
- Shared data sets beyond those named above were not checked. Several studies reuse public data (Horvath 2013, Watson 2012, Johnson 2014).

### Circular or weak rows

- Yang 2016 and Teschendorff 2020: sites were selected for gaining methylation with age (selection criterion 3 in Yang 2016). Not a test of direction.
- Horvath 2013: the statement concerns clock sites.
- Xu 2017: childhood (birth to 8 years).
- Teschendorff 2010 and Yamashita 2019 mix healthy and diseased samples (`healthy` false). `healthy` is null where the cohort status was not read.

### Candidates with no Polycomb statement, or excluded

- Hannum 2013 (23177740), full text read: no statement on Polycomb, H3K27me3 or bivalent sites.
- Luebeck 2019 (30291105), full text read: drift is defined on CpG islands, with probes pre-selected for low methylation "to select for positive drift"; no Polycomb statement.
- Maegawa 2017 (28912502), Johansson 2013 (23826282), Christensen 2009 (19680444): no keyword hit. Bell 2012 (22532803): H3K27me3 only in a methods sentence.
- Maegawa 2010 (20107151): mouse. Mozhui 2017 (28249716): mouse methylation data.
- Dozmorov 2015 (25880792): re-analysis of published lists; abstract ties the PRC2 signature to regions hypermethylated with age.
- Masika 2026 (42265112): abstract only, species and tissues not stated. Tharakan 2020 (32147700): no direction in the abstract. Ramirez 2025 (40457411): about smoking. Adelman 2019 (31085557): histone marks, not DNA methylation.
- Heyn 2012 (22689993) and Zhou 2018 (29610480): not read.

## Part B (U6): stem-cell numbers and division rates

### The table

`/mnt/data/xdev-cache/elenchus-geo/tomasetti/tomasetti-vogelstein-table-s1.tsv` is machine readable (31 rows; columns: lifetime incidence, total cells, total stem cells, stem-cell divisions per year, per lifetime, LSCD). It is a GitHub gist transcription (`gist_lmmx.json` in the same directory), not the publisher's file. It holds no references.

**The primary reference behind each table entry could not be obtained.** The per-tissue derivations and references are in the supplementary materials of PMID 25554788. Attempts: PubMed full-text tool (main text only); PMC supplement PDF (automated-access interstitial "Preparing to download", not bypassed); Europe PMC copy of the same PDF (HTTP 403); Europe PMC `supplementaryFiles` ("not open access"); science.org supplement (HTTP 403); a university copy of the article (five pages, main text only). `cited_reference` is therefore null for every organ.

Consequence for `cited_by_table`: false only where the article was published after 2 January 2015 (Nicholson 2018, Stamp 2018, Lee-Six 2018, Mitchell 2022, Gabbutt 2022, Heinke 2022); null (unknown) for Baker 2014, Teixeira 2013, Catlin 2011 and Weinstein 1984.

### Values by organ

| Organ | Table: stem cells | Table: divisions per year | Measured stem cells | Measured divisions per year |
|---|---|---|---|---|
| Colon | 2.0e8 | 73 | 5e7 to 1e8 (converted) | null |
| Blood | 1.35e8 | 12 | 50,000 to 200,000 | at most 1 to 2 (symmetric divisions) |
| Liver | 3.01e9 | 0.9125 | null | null |
| Lung | 1.22e9 | 0.07 | null | null |
| Epidermis (basal cell carcinoma row) | 5.82e9 | 7.6 | null | null |
| Small intestine | 1.0e8 | 36 | null | null |
| Duodenum | 4.0e6 | 24 | null | null |
| Oesophagus | 846,000 | 17.4 | null | null |

### Where each measured item sits, and conversions

- Colon, stem cells per crypt: Nicholson 2018 (29779891), results "Inference of Stem Cell Number and Replacement Rate": 5 to 10 (95% credible interval, mean 7). Baker 2014 (25127143), abstract: five to six. Stamp 2018 (29748033), abstract: about 5; highlights: 5 to 7. Gabbutt 2022 (34980912), results: 5.8 ± 1.7.
- Colon, conversion to an organ total: 5 to 10 per crypt × "approximately 10 million crypts" (Stamp 2018, introduction, citing Potten and Loeffler 1990, PMID 2100251) = 5e7 to 1e8. The crypt count is a cited round figure from a review.
- Colon, divisions: none measured. Nicholson 2018, discussion: relating replacement to division frequency is "impossible" for lack of human cell-cycle data. Related quantities, not the same: replacements per crypt per year 0.65 to 2.7 (Nicholson, results); loss/replacement about 0.6 per year (Stamp, results 3.2; 0.52 in the text of a figure legend); 1.1 ± 0.8 replacements per stem cell per year (Gabbutt, results). Baker 2014 quotes a crypt-base division "around once per 2–3 days" from another reference.
- Blood, stem cells: Lee-Six 2018 (30185910), abstract: 50,000 to 200,000; results: 90% credibility interval 44,000 to 215,000; one man aged 59. Mitchell 2022 (35650442), abstract: 20,000 to 200,000.
- Blood, divisions: Mitchell 2022, results: "at most 1–2 divisions per year" (symmetric, from telomere loss). Lee-Six 2018, results: 2 to 20 months between symmetric divisions. Catlin 2011 (21343613), abstract: once every 40 weeks (range 25 to 50). The last two are intervals; the sources state no rate per year, so the main value is null and the reciprocals (0.6 to 6; 1.04 to 2.08 per year) are given in a field marked as computed here.
- Liver: Heinke 2022 (35649419), abstract only: no number usable (average hepatocyte age under 3 years; diploid birth rate more than 7-fold the polyploid one).
- Airway: Teixeira 2013 (24151545), results: basal-cell loss/replacement 1 ± 0.5 per year in non-smokers, 1.8 ± 0.4 in smokers; "the total cell division rate is not accessible". Airway basal cells may not be the cells behind the table's lung row.
- Epidermis: Weinstein 1984 (6725985), abstract: cell cycle of the proliferative compartment 311 h; turnover time 39 days. Proliferative cells, not stem cells; no conversion in the source (8760/311 = 28.2 per year is computed here and marked).
- Small intestine: Gabbutt 2022, results: 6.5 ± 1.0 stem cells per gland; 0.79 ± 0.5 replacements per stem cell per year. No crypt count found, so no organ total.
- Not in the table: endometrium, Gabbutt 2022: 8.6 ± 2.9 stem cells per gland.

### Units warning

The table's blood entry (1.35e8 stem cells, 12 divisions per year) and the measured values (5e4 to 2e5 active stem cells, at most 1 to 2 symmetric divisions per year) may not define "stem cell" in the same way; the table's definition could not be read. The same holds for every organ.

## Could not be obtained

- Supplementary materials of Tomasetti and Vogelstein 2015 (references behind every table entry).
- Full texts: Heinke 2022, Weinstein 1984, Oliveros 2026 (no PMC); Teschendorff 2010, Rakyan 2010, Catlin 2011, Johnson 2014 (Europe PMC REST returned HTTP 500 for these manuscripts; abstracts used, PubMed full-text tool not called for them).
- Any human measurement for oesophagus or duodenum; any human organ total of stem cells other than colon and blood; any measured division rate per stem cell per year outside blood.

## Retrieval log

| PMID | Article | Route | What was read |
|---|---|---|---|
| 25554788 | Tomasetti 2015 | PubMed full text (PMC4446723); disk TSV; web attempts | main text; table TSV; supplement not obtained |
| 29779891 | Nicholson 2018 | Europe PMC XML (PMC5989058) | keyword passages |
| 25127143 | Baker 2014 | Europe PMC XML (PMC4471679) | abstract, results passages, Table 1 text |
| 29748033 | Stamp 2018 | Europe PMC XML (PMC6013780) | abstract, introduction, results passages, reference 19 |
| 34980912 | Gabbutt 2022 | Europe PMC XML (PMC9110299) | keyword passages |
| 30185910 | Lee-Six 2018 | Europe PMC XML (PMC6163040) | abstract, results passages |
| 35650442 | Mitchell 2022 | Europe PMC XML (PMC9177428) | abstract, results passages |
| 21343613 | Catlin 2011 | PubMed metadata | abstract |
| 35649419 | Heinke 2022 | PubMed metadata | abstract |
| 6725985 | Weinstein 1984 | PubMed metadata | abstract |
| 24151545 | Teixeira 2013 | Europe PMC XML (PMC3804062) | results passages |
| 23177740 | Hannum 2013 | PubMed full text (PMC3780611) | full text |
| 30291105 | Luebeck 2019 | PubMed full text (PMC6359943) | full text |
| 24138928, 32580750, 27716309, 27654999, 29848354, 28056824, 39118140, 39242518, 34196129, 24973978, 23034122, 25404168, 24034465, 25271306, 34796338, 31829249 | see Part A | Europe PMC XML | abstract and keyword sentences with section titles |
| 28912502, 23826282, 19680444, 22532803 | Maegawa 2017, Johansson 2013, Christensen 2009, Bell 2012 | Europe PMC XML | keyword search only |
| 20219944, 20219945, 23028473, 24196486, 42448427, 37463750, 25880792, 28249716, 42265112, 32147700, 40457411, 31085557 | see Part A | Europe PMC search | abstract |
| — | Europe PMC searches: four topic searches for Part A (gain, loss or no change, solid tissues, negative wording), two look-ups of named candidates, one for Part B (0 hits); one PubMed search for Part B (0 hits); three web searches for the supplement | | titles and abstracts |

## Summary

1. U4: 26 rows from 22 articles; 22 rise, 3 fall, 1 no change. Every article read that speaks about Polycomb-target CpG islands or bivalent promoters in healthy tissue reports a gain with age.
2. The three "fall" rows concern weak Polycomb-repressed states (adult blood, two articles) and bivalent enhancers (children's blood); the one "no change" is the gonads, from an abstract only.
3. Statements are enrichments among gaining sites, not rates; two named sources (Yang 2016, Teschendorff 2020) pre-select gaining sites, and Hannum 2013 and Luebeck 2019 make no Polycomb statement at all.
4. Independence is limited: two author-linked groups hold 11 of the 22 articles; two more share GTEx.
5. U6: the references behind the table entries were not obtained (supplement blocked for automated access everywhere tried), so `cited_reference` is null and `cited_by_table` is known only by publication date.
6. Measured organ totals exist for colon (5e7 to 1e8, with a cited round crypt count; table 2e8) and blood (5e4 to 2e5; table 1.35e8).
7. A measured division rate exists only for blood (at most 1 to 2 symmetric divisions per year; table 12); colon, airway and small intestine give replacement rates, which the sources say cannot be converted to division rates.
8. Liver, epidermis, oesophagus, duodenum: no usable independent human value was obtained.
