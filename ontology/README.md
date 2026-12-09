# OncoGraph: one graph for oncology concepts, cohorts, claims and outside results

Research infrastructure. No clinical use, no treatment advice. Drafted 2026-12-09 by a language model; not reviewed by a human.

## What it does
- **Links** ontology concepts (MONDO, NCIT, UBERON, CL, CLO, SO, GO, CHEBI, NCBIGene), the cohorts and populations behind each test, this programme's claims (D206-D224, #285, CellGemma) and 19 results from the literature (PMIDs and DOIs read from PubMed on 2026-12-09).
- **Specialise or generalise** with the `IS_A` closure: `oncograph.py rollup <concept>`. A finding about triple-negative breast carcinoma is never silently promoted to "cancer": generalisation is reported as supported only when at least two child concepts each have supporting evidence.
- **Prevent leakage** with three rules over populations (`oncograph.py leak-check`):
  - R1 a replication must use a population with no known overlap with the original; an unknown pair is a warning, not a pass;
  - R2 train and test drawn from one population are labelled an internal hold-out, not external validation;
  - R3 several results on one evaluation sample count as one result (this is the D220 closure, now a query).
- **Neo4j**: `oncograph.py export-neo4j DIR` writes CSV files and `load.cypher`; `neo4j/queries.cypher` holds the same questions in Cypher. Neo4j Community (GPLv3) is enough. The Python graph answers the same questions without a database.

## Commands (standard library only)
    python3 -I ontology/oncograph.py selftest
    python3 -I ontology/oncograph.py validate
    python3 -I ontology/oncograph.py leak-check
    python3 -I ontology/oncograph.py rollup MONDO:0005494
    python3 -I ontology/ols.py check ontology/data/concepts.psv,results/ext_ontology_codes.psv   # re-verify CURIEs at EBI OLS4 and NCBI Gene

## Rules kept
- A CURIE counts as verified only when OLS4 or NCBI Gene returned it (`data/curie_check.psv`, 146 checked, none obsolete or missing). Anything else is `onco:*`, with no ontology claim.
- Edges marked `recalled` in `data/edges.psv` come from general knowledge, not from a cited abstract; check before use.
- External statements are paraphrases of abstracts, tier L (cited, not recomputed here). Limits are listed per result.
- `none_known` in `data/overlaps.psv` means no shared identifier was found, not that independence is proven. GSE218973 and GSE295858 (both 24-patient TNBC GeoMx) are `unknown`.

## Current output
`leak-check`: 0 errors, 0 warnings, 3 notes: #285 is an internal hold-out; D206, D212 and D216 share one evaluation sample (count once).

## Not done
- Live Neo4j load (no Docker here; export and Cypher are written but not run against a server).
- Intake cohorts from `layers/intake/COHORTS.psv` have no population yet (9 warnings in `validate`).
- Grounding of onco:* entries (K562, HepG2, HPV vaccination) to ontology terms.
