Written 2026-11-30 by Antigravity (Gemini); not human-checked.
Package B2 (blind: yes) — Hand-back facts and provenance record for blind re-extraction of aspirin-track provisional PMIDs and sampled round-3 unit values.

# Package B2 Hand-Back Facts: Blind Re-Extraction of Provisional PMIDs and Sampled Unit Values

## Rule commit seen: `b5f3c61932a133953b6396b734eaea081327118c`
Output of `git rev-parse origin/main` at start of package B2: `b5f3c61932a133953b6396b734eaea081327118c`.

## Files opened
Listed in exact chronological order, strictly enforcing the blind protocol:

**Phase 1 — BEFORE blind freeze commit `2bede7d0f3a41d9f1a91f621312a0e791e2d00a7` (`ext(B2): freeze blind PubMed/PMC re-extraction of aspirin-track trials and 11 unitval_r3 targets before reading prior files`):**
1. `program/PARALLEL-SESSION-PROTOCOL.md` (binding protocol)
2. `.claude/skills/parallel-data-audit/SKILL.md` (binding skill)
3. `results/ext_parallel_tracks_abc_scaffold.md` (row B2)
4. `program/parallel/B2.md` (task brief for package B2)
5. `docs/ASPIRINE-NON-CONCLUANT.md` (named study list only, as directed by `program/parallel/B2.md`)
6. Redacted key/PMID metadata scan only of `results/unitval_r3_u3.json`, `results/unitval_r3_u4.json`, `results/unitval_r3_u5.json`, `results/unitval_r3_u6.json`, `results/unitval_r3_u9.json` via an automated Python redactor that replaced every numeric value and data string with `<NUM>`/`<STR>` prior to display, so zero previously extracted values were seen before freeze commit `2bede7d0f3a41d9f1a91f621312a0e791e2d00a7`.
7. External primary sources only (saved outside repository tree in scratch): NCBI E-utilities PubMed XML and PMC JATS XML (`PMC3713531`, `PMC6433466`, `PMC7936068`, `PMC6425757`, `PMC7675103`, `PMC10425318`, `PMC7670136`, `PMC5989058`, `PMC4471679`, `PMC12611758`, `PMC8854701`, `PMC4891873`).

No prior facts file (`s3i`, `s3f`), no unredacted prior numeric table, no ledger file, no analysis script, and no design document was opened during Phase 1.

**Phase 2 — ONLY AFTER blind freeze commit `2bede7d0f3a41d9f1a91f621312a0e791e2d00a7`:**
8. `results/s3i_age_stratified_facts.md`
9. `results/s3f_vitamin_d_fulltext_facts.md`
10. Unredacted sampled entries of `results/unitval_r3_u3.json`, `results/unitval_r3_u4.json`, `results/unitval_r3_u5.json`, `results/unitval_r3_u6.json`, `results/unitval_r3_u9.json` (read strictly to compile `results/ext_b2_discrepancies.md`).
11. Targeted NCBI PubMed `efetch` verification of the three additional provisional PMIDs revealed in Phase 2 (`25475110`, `29909377`, `37380191`).

## Search record
All queries executed on `2026-11-30` via NCBI E-utilities (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/`, NCBI disclaimer `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`) with zero paywall or anti-bot bypasses:

| Date | Endpoint | Query / IDs | Outcome |
|---|---|---|---|
| 2026-11-30 | NCBI `esearch` (`db=pubmed`) | Pass 1 exact-quoted `[Title]` queries for WHS 2005/2013, ASPREE 2018/2021, ASCEND, JPPP, Rothwell 2010–2012, VITAL 2019–2020, D-Health 2022, TUMORAPA, AFPPS, UKCAP, Liang 2022 | Dead end (0 hits for exact-quoted titles containing punctuation); succeeded for `ASPREE-XT` (`41609798`), `PHS` (`9556464`, `17164361`), `CONVERT` (`21792049`), `D-Health 2025` (`40096917`). |
| 2026-11-30 | NCBI `esearch` + `efetch` (`db=pubmed`) | Pass 2 unquoted author+journal+year queries across all 19 studies named in `docs/ASPIRINE-NON-CONCLUANT.md` plus meta-analysis comparators (`ASPREE_age_meta`, `VitD_meta_ca`) | Retrieved 40 PubMed XML records covering 100% of named trials (`15998890`, `23856681`, `30221595`, `32778876`, `41609798`, `30146931`, `25401325`, `9556464`, `20970847`, `21144578`, `22440946`, `30415629`, `33206192`, `35026158`, `40096917`, `22830463`, `21792049`, `12621133`, `18022173`). |
| 2026-11-30 | NCBI `efetch` (`db=pmc`) | `PMC7936068`, `PMC6425757`, `PMC7675103`, `PMC10425318`, `PMC7670136`, `PMC5989058`, `PMC4471679` | Full JATS XML (`body=True`) retrieved for all 7 articles; verbatim tables parsed cleanly. |
| 2026-11-30 | NCBI `efetch` (`db=pmc`) | `PMC2847747` (Teschendorff 2010), `PMC2847746` (Rakyan 2010), `PMC12856742` (Orchard 2026 ASPREE-XT) | `BLOCKED_ACCESS` (PMC returned stub XML with `body=False`, publisher restricts full-text XML distribution; relied strictly on PubMed abstracts). |
| 2026-11-30 | NCBI `efetch` (`db=pubmed`) | Paywalled/no-PMC trials (`15998890`, `30146931`, `25401325`, `9556464`, `20970847`, `21144578`, `22440946`, `35026158`, `40096917`, `22830463`, `21792049`, `12621133`, `18022173`, `29909377`) | `BLOCKED_ACCESS` for full text (no open-access PMC body); relied strictly on verbatim PubMed abstracts. |
| 2026-11-30 | NCBI `efetch` (`db=pubmed`) | Post-freeze verification of `25475110`, `29909377`, `37380191`, `32778876` | All 4 records verified verbatim (DOIs, PMCIDs, publication vs epub years, abstracts). |

## Opposite findings
Searched with equal effort across the same literature for conflicting trial directions and methodological counter-evidence:

1. **Aspirin cancer direction conflict (middle-aged/long-term benefit vs elderly harm/null):**
   - **Protective / late-benefit signal:** Rothwell 2010 (`PMID:20970847`, 20-y colon HR `0.76 [0.60–0.96]`), Rothwell 2011 (`PMID:21144578`, 20-y solid cancer death HR `0.80 [0.72–0.88]`), Rothwell 2012 (`PMID:22440946`, incidence >=3 y OR `0.76 [0.66–0.88]`), WHS 2013 post-trial >10 y CRC (`PMID:23856681`, HR `0.58 [0.42–0.80]`), JPAD `<65` subgroup (`PMID:29909377`, HR `0.67 [0.44–0.99]`).
   - **Opposite / null-to-harm signal:** WHS 2005 10-y trial (`PMID:15998890`, total cancer RR `1.01 [0.94–1.08]`, CRC RR `0.97 [0.77–1.24]`), PHS 1998 (`PMID:9556464`, CRC RR `1.03 [0.83–1.28]`), ASCEND 2018 (`PMID:30146931`, GI cancer `2.0%` vs `2.0%`, all cancer `11.6%` vs `11.5%`), ASPREE 2018/2021 (`PMID:30221595`, `PMID:32778876`: cancer mortality HR `1.31 [1.10–1.56]` / `1.35 [1.13–1.61]`, stage-4 incidence HR `1.22 [1.02–1.45]`, CRC mortality HR `1.77 [1.02–3.06]`), ASPREE-XT 2026 (`PMID:41609798`: 8.6-y overall incidence HR `0.98 [0.92–1.05]`, CRC HR `1.01 [0.84–1.21]`, cancer mortality HR `1.15 [1.03–1.29]`, with post-RCT mortality attenuating to HR `1.02 [0.83–1.25]`).
2. **Vitamin D cancer mortality direction conflict (VITAL vs D-Health):**
   - **VITAL (`PMID:30415629`, `PMID:33206192`):** Total invasive cancer null (HR `0.96 [0.88–1.06]`), but cancer death after excluding first 2 y lower (HR `0.75 [0.59–0.96]`) and advanced/fatal cancer lower (HR `0.83 [0.69–0.99]`; BMI `<25` HR `0.62 [0.45–0.86]`).
   - **D-Health (`PMID:35026158`, `PMID:40096917`):** Cancer incidence null (HR `1.02 [0.95–1.10]`), while cancer mortality moved in the **opposite** direction (HR `1.15 [0.96–1.39]`; excluding first 2 y HR `1.24 [1.01–1.54]`, `P=0.05`), potentially reflecting bolus monthly vs daily regimen or chance variation in vitamin-D-replete older cohorts.
3. **Sampled unit-table heterogeneity (`u5`, `u6`):**
   - In `Jia 2023` (`PMC10425318`), `naive_cd4` declines far less steeply with age (`37.75%` at 20–24 to `29.54%` at >=70) than `naive_cd8` (`29.76%` to `11.96%`), and the paper does not report CMV serostatus.
   - In `Nicholson 2018` (`PMC5989058`), the authors explicitly caution that human colon stem-cell cycle times remain unmeasured, preventing direct conversion from replacement rates (`0.65–2.7/crypt/y`) to cell-division rates.

## Exploratory
Observations beyond the package B2 request (cannot change any frozen rule):
- **ASPREE-XT 2026 (`PMID:41609798`, `PMC12856742`):** Notably, the elevated cancer mortality seen during the active ASPREE RCT (`HR 1.31` / `1.35`) did **not** persist into the post-RCT follow-up (`HR 1.02 [0.83–1.25]` among `14,907` participants without RCT cancer), while post-RCT cancer incidence was `HR 0.91 (0.82–1.01)` — consistent with no legacy mortality hazard after cessation.
- **Adenoma placebo recurrence baseline:** `docs/ASPIRINE-NON-CONCLUANT.md` line 16 summarizes placebo 3-year recurrence as `"49-61 %"`, whereas the two aspirin adenoma RCTs verified blind here reported `47%` (`AFPPS`, `PMID:12621133`) and `28.9%` (`UKCAP`, `PMID:18022173`), reflecting trial-to-trial heterogeneity in surveillance colonoscopy cohorts.
