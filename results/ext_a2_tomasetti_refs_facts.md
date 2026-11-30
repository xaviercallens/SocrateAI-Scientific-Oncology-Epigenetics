Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Package A2 (Reference List Behind the Tomasetti & Vogelstein 2015 Stem-Cell Table)

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no personal risk figure, no instruction to a person. Zero memory-recalled citations; zero anti-bot or paywall bypass.

## Rule commit seen

Rule commit seen: b5f3c61932a133953b6396b734eaea081327118c

## Files opened

Package A2 is `blind: no`. Repository files opened in order:
1. `program/PARALLEL-SESSION-PROTOCOL.md` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
2. `sim/ext_pr_check.py` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
3. `program/parallel/A2.md` (on branch `ext/A2-tomasetti-references`)
4. `results/ext_parallel_tracks_abc_scaffold.md`
5. `results/unitval_design_screen.md` (read-only verification of U6 source list)

No file under `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/`, `protocol/`, or `/mnt/data` was modified or read.

## Deliverables written

- `results/ext_a2_tomasetti_refs.psv` — Exact 8-column PSV (`organ|quantity|value_in_table|cited_reference|pmid_or_doi|access_path|retrieved_date|from_figure`) containing the 5 verified stem-cell biology references from the open-access main article XML (`PMC4446723`) plus an explicit `BLOCKED_ACCESS` record for the 31 organ rows whose primary derivations reside exclusively inside the paywalled/anti-bot-gated Science 2015 Supplementary Materials PDF.
- `results/ext_a2_tomasetti_refs_facts.md` — This hand-back provenance, search, and counter-evidence log.

## Provenance table (`source | where | value | access | [V]/[M]`)

All primary open-access documents were retrieved on `2026-11-30`. Every row has `from_figure=no`.

| Source ID | Where | Value / Bibliographic Fact | Access Path | Status |
|---|---|---|---|---|
| PMID:25554788 / PMC4446723 / DOI:10.1126/science.1260825 (Tomasetti & Vogelstein 2015) | Main text XML (`ref R1..R31`) | 31 main-article references verified verbatim; stem-cell biology citations in main text are R24 (`PMID:23345422`), R25 (`PMID:19209183`), R26 (`PMID:10841502`), R27 (`PMID:11689955`), R28 (`PMID:20887898`). Organ-by-organ Table S1 derivations are NOT in the main XML (`tables=0`) | NCBI PMC OA XML (`PMC4446723`) | `[V]` from_figure=no |
| arXiv:1501.05035v4 (Tomasetti & Vogelstein, author-provided manuscript, updated 2016-02-17) | Full PDF (`51,061` chars, 18 pages, 12 references) | Author-provided companion manuscript (*Musings on the theory...*): confirms 31 data points reduce to 25 cancer subtypes (`Pearson r = 0.80 [0.59-0.91], P < 1.8e-6`) and shows null correlation between stem-cell divisions and atomic-bomb radiation EAR/ERR (`Preston 2007`); does **not** reproduce the 31-organ Table S1 primary reference list (defers to *Supplementary Materials in Tomasetti et al., 2015*) | arXiv open-access API & PDF (`https://arxiv.org/pdf/1501.05035v4`) | `[V]` from_figure=no |
| PMID:28336671 / PMC5852673 / DOI:10.1126/science.aaf9011 (Tomasetti, Li & Vogelstein 2017) | Main text XML (`Table 1`, 34 refs) | 69-country replication; defers per-organ stem-cell derivation citations to supplementary materials (not embedded in PMC OA XML) | NCBI PMC OA XML (`PMC5852673`) | `[V]` from_figure=no |
| PMID:27853514 / PMC5089134 (2016 research note on Tomasetti & Vogelstein 2015) | Main text XML (`17` refs, `tables=0`) | Notes Table S1 values were retrieved online from ref 1 supplementary material; does not reprint the per-organ primary reference bibliography | NCBI PMC OA XML (`PMC5089134`) | `[V]` from_figure=no |

## Search record

All open-access checks were run on `2026-11-30` via NCBI E-utilities (`https://pubmed.ncbi.nlm.nih.gov/disclaimer/`) and arXiv API (`https://arxiv.org/`):

- **Open-access copies inspected in full:**
  1. `PMC4446723.xml` (Tomasetti & Vogelstein, Science 2015) — confirmed `tables=0`, `31` main-article references only; `NIHMS686386-supplement-Supplementary_Materials.pdf` is linked only as an external supplement attachment.
  2. `arXiv:1501.05035v4` (author-provided companion manuscript by Tomasetti & Vogelstein, `3.15 MB` PDF) — downloaded cleanly via `arxiv.org/pdf/1501.05035v4`, extracted full text (`51,061` chars), confirmed it contains `12` methodological/radiation/alcohol references and explicitly defers per-organ stem-cell derivations to the Science 2015 Supplementary Materials.
  3. `PMC5852673.xml` (Tomasetti et al., Science 2017) — inspected full text and references; per-organ Table S1 bibliography not embedded in XML.
  4. PMC OA query `"Tomasetti" AND "Vogelstein" AND "stem cell divisions" AND ("Table S1" OR "crypts" OR "hepatocytes" OR "osteoblasts" OR "melanocytes") AND open access[filter]` -> 6 hits (`PMC4816383`, `PMC5089134`, `PMC4605730`, `PMC5989058`, `PMC8565797`, `PMC9675110`); inspected `PMC5089134.xml` (`tables=0`, does not reprint per-organ citations).
- **`BLOCKED_ACCESS` entry (zero paywall/anti-bot bypass):**
  - `NIHMS686386-supplement-Supplementary_Materials.pdf` (Tomasetti & Vogelstein, Science 2015 Supplementary Materials containing Table S1 primary references for all 31 tissue rows): PMC `/bin/` serves an anti-bot HTML challenge page and Science online is paywalled -> stopped immediately and reported honestly as `BLOCKED_ACCESS` per `program/parallel/A2.md`.

## Opposite findings

Methodological critiques and counter-evidence retrieved from open-access sources with equal effort:
1. **Sensitivity to simultaneous perturbation & non-identifiability of intrinsic vs extrinsic shares (`PMC5089134`):** Re-analysis of Tomasetti & Vogelstein's Table S1 demonstrated that cross-organ incidence variation is not informative about the absolute extrinsic/preventable share within any single organ, and emphasized substantial unresolved uncertainty in estimating stem-cell counts and division rates across distinct cell types, tissue damage, inflammation, and body size.
2. **Mouse extrapolation & circularity risk (flagged in `PMC4446723` main ref R28 and `results/unitval_design_screen.md`):** Main reference `R28` (`Snippert et al. 2010`, `PMID:20887898`) is a mouse Lgr5+ crypt-dynamics study, illustrating that even among main-text stem-cell references, cross-species mouse-to-human extrapolation enters the literature underpinning Table S1.
3. **Null correlation with radiation excess risk (`arXiv:1501.05035v4`):** Across 9 matched organs in Hiroshima/Nagasaki atomic-bomb survivor data (`Preston et al. 2007` Table 11), Tomasetti & Vogelstein themselves report **zero correlation** between lifetime stem-cell divisions and radiation Excess Absolute Risk (`Spearman rho = 0.13, P = 0.74`) or Excess Relative Risk (`Spearman rho = -0.17, P = 0.67`), highlighting that exogenous mutagenic sensitivity does not simply scale with estimated stem-cell division count.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- Open question for the owner / main session: because `NIHMS686386-supplement-Supplementary_Materials.pdf` is blocked by PMC's anti-bot challenge and Science's paywall, obtaining the 31-organ reference list cleanly requires either (a) a human browser download of the official Science/PMC supplementary PDF placed on the owner's local workspace or (b) direct institutional library access. Once the PDF is provided locally, an automated parser can immediately extract all 31 organ-to-PMID mappings into `results/ext_a2_tomasetti_refs.psv` and cross-audit them against `U6` human measurements (`Lee-Six 2018`, `Mitchell 2022`, `Nicholson 2018`, `Baker 2014`) to rule out circular citations.
