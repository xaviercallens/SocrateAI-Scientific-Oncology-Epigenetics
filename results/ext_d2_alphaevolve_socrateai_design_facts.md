Written 2026-11-30 by Antigravity (language model); not human-checked.
Stream D2 hand-back facts, search record, provenance log, and opposing evidence for `results/ext_d2_alphaevolve_socrateai_design.md`.
Hypothesis-generation & architecture design only; zero fits on NHANES or cancer outcomes; no clinical claim or advice.

## Rule commit seen: 3674c03a9249a6bea529c9b8c23b0589cac4e137

## Files opened

Design package (`blind=False`; non-blind architecture package). Every file below was opened **read-only** from branch `ext/D2-alphaevolve-hypothesis-design` at commit `3674c03a9249a6bea529c9b8c23b0589cac4e137`. Zero files under `/mnt/data/...` (NHANES data) and zero unit-validation plan files, unit-validation reading scripts, or preflight log outputs were opened.

- `docs/AMELIORATIONS-VUE-GLOBALE.md` (S1–S6 priorities, §3 method rules, §5 anti-patterns, `C-073` logage preflight summary)
- `layers/unit_validation/GATE.md` (layer-1 slot statuses `U0`–`U9b`)
- `layers/unit_validation/UNITS.json` (machine-readable unit validation metadata and untestable observables)
- `program/PARALLEL-SESSION-PROTOCOL.md` (parallel-session boundaries, provenance rules, hand-back schema)
- `program/CLAIMS.psv` (verified ledger IDs `C-001`–`C-099`, `L-004`–`L-005`, `X-008`–`X-018`)
- `protocol/AMENDMENTS.md` (lines 1–800; audit trail, Lean dual-environment gate history, `G3`/`G4`/`E1`–`E5` deviations)
- `protocol/POWER-PREFLIGHT.md` (Rule P0 design-only simulation rules and 0.80 power bar)
- `sim/agegrowth_preflight.py` (`Hcum_age`, restart-safe LR, `brute` ODE check, P0 decision rule)
- `sim/cell_level_model.py` (`C2` TSCE closed form `roots`, `piece`, `Hcum`, `hazard`, `cumrate`, `START`)
- `sim/cell_fast_fit.py` (analytical Poisson linear-part profiling separating `LIN` and `CELL`)
- `sim/e47_threshold_preflight.py` (lines 1–120; `truth(0.088)`, `simulate`, P0 threshold calibration)
- `sim/gt7_logage.py` (`w_logage`, `w_const`, `_ode_H` DOP853 reference, profile-likelihood flatness rule, `NEGATIVE SHARE FLAG`)
- `sim/logage_preflight.py` (P0 design for `logage`, `former_grid`, `decide`)
- `sim/lean_gate_file.py` (dual-environment producer + examiner Lean gate, explicit imports, axiom whitelist)
- `sim/ext_pr_check.py` (parallel-session PR mechanical gate rules)
- `sim/check_ledger.py` (claim ledger validation rules R1–R7)
- `lean/MethylationSwitch.lean` (lines 1–120; Lean 4 targeted-import and simplex-invariant pattern)
- `cellmodel/clones.py` (birth-death clone survival, mean size, Poisson prevalence equation)

Files written (2 new files only, on branch `ext/D2-alphaevolve-hypothesis-design`):
- `results/ext_d2_alphaevolve_socrateai_design.md`
- `results/ext_d2_alphaevolve_socrateai_design_facts.md`

## Search record

All literature citations were live-verified on `2026-11-30` via pure Python `urllib.request` (`timeout=15`, rate-limited `0.35–0.45 s` between calls) against primary APIs: arXiv Atom API (`https://export.arxiv.org/api/query`), NCBI E-utilities PubMed (`esearch.fcgi` + `efetch.fcgi`), OpenAlex (`https://api.openalex.org/works`), and Crossref (`https://api.crossref.org/works`). Zero paywalls, logins, or anti-bot checks were bypassed.

### Query Log (Including Misses & Failures)

| API | Query / Endpoint | HTTP Status | Hits | Notes / Failures |
|---|---|---:|---:|---|
| arXiv | `ti:"AlphaEvolve" AND au:Novikov` | 200 | 2 | Retrieved `arXiv:2506.13131v1` (AlphaEvolve) & `arXiv:2601.21096v1` (Magellan) |
| arXiv | `ti:"AI co-scientist" AND au:Gottweis` | 200 | 0 | **MISS:** title changed in v2 to `"Accelerating scientific discovery with Co-Scientist"` |
| arXiv | `all:"AI co-scientist" AND au:Gottweis` | 200 | 0 | **MISS:** same title update; resolved via `au:Gottweis` and `ti:"co-scientist"` below |
| arXiv | `au:Gottweis` & `ti:"co-scientist"` | 200 | 10 / 10 | Retrieved `arXiv:2502.18864v2` (`Accelerating scientific discovery with Co-Scientist`, Gottweis et al.) |
| arXiv | `ti:"Illuminating search spaces by mapping elites" AND au:Mouret` | 200 | 1 | Retrieved `arXiv:1504.04909v1` (Mouret & Clune 2015) |
| arXiv | `ti:"Interpretable Machine Learning for Science with PySR"` | 200 | 1 | Retrieved `arXiv:2305.01582v3` (Cranmer 2023) |
| arXiv | `ti:"Contemporary Symbolic Regression Methods and their Relative Performance"` | 200 | 1 | Retrieved `arXiv:2107.14351v1` (La Cava et al. 2021 SRBench) |
| arXiv | `ti:"Defining and Characterizing Reward Hacking"` | 200 | 1 | Retrieved `arXiv:2209.13085v2` (Skalse et al. 2022) |
| arXiv | `ti:"Scaling Laws for Reward Model Overoptimization"` | 200 | 2 | Retrieved `arXiv:2210.10760v1` (Gao et al. 2022) & `arXiv:2406.02900v2` (Rafailov et al. 2024) |
| arXiv | `ti:"Surprising Creativity of Digital Evolution"` | 200 | 1 | Retrieved `arXiv:1803.03453v4` (Lehman et al. 2018/2020) |
| arXiv | `ti:"Can LLMs Generate Novel Research Ideas"` | 200 | 1 | Retrieved `arXiv:2409.04109v1` (Si et al. 2024) |
| arXiv | `ti:"The AI Scientist" AND all:Sakana` | 200 | 2 | Retrieved `arXiv:2502.14297v3` (Beel et al. 2025) & `arXiv:2607.28631v1` (Ravideshik & Kejriwal 2026) |
| arXiv | `ti:"AI Scientist" AND (abs:hallucination OR abs:failure OR abs:limitations)` | 200 | 3 | Retrieved `arXiv:2604.26835v1` (HalluCiteChecker) & `arXiv:2606.04220v1` (Chauhan 2026) |
| PubMed | `Romera-Paredes[Author] AND FunSearch[Title/Abstract]` | 200 | 1 | `PMID:38096900` (`DOI:10.1038/s41586-023-06924-6`) |
| PubMed | `Abramson[Author] AND "AlphaFold 3"[Title/Abstract]` | 200 | 3 | `PMID:38718835` (`DOI:10.1038/s41586-024-07487-w`) + addendum `PMID:39604737` |
| PubMed | `Avsec[Author] AND AlphaGenome[Title/Abstract]` | 200 | 2 | `PMID:41606153` (`DOI:10.1038/s41586-025-10014-0`, Nature 2026) & `PMID:42779988` |
| PubMed | `Yoshida[Author] AND "bronchial epithelium"[Title/Abstract] AND 2020[PDAT]` | 200 | 1 | `PMID:31996850` (`DOI:10.1038/s41586-020-1961-1`) |
| PubMed | `Colom[Author] AND "oesophageal"[Title/Abstract] AND 2020[PDAT]` | 200 | 0 | **MISS:** US spelling (`esophageal`) in 2020 paper; resolved in next query |
| PubMed | `Colom[Author] AND esophageal[Title/Abstract] AND 2020[PDAT]` | 200 | 2 | `PMID:32424351` (`DOI:10.1038/s41588-020-0624-3`, Nat Genet 2020) |
| PubMed | `Colom[Author] AND "Mutant clones"[Title/Abstract] AND 2021[PDAT]` | 200 | 1 | `PMID:34646013` (`DOI:10.1038/s41586-021-03965-7`, Nature 2021) |
| PubMed | `Watson[Author] AND Blundell[Author] AND "clonal hematopoiesis"[Title/Abstract] AND 2020[PDAT]` | 200 | 1 | `PMID:32217721` (`DOI:10.1126/science.aay9333`, Science 2020) |
| PubMed | `Fabre[Author] AND Vassiliou[Author] AND "clonal haematopoiesis"[Title/Abstract] AND 2022[PDAT]` | 200 | 1 | `PMID:35650444` (`DOI:10.1038/s41586-022-04785-z`, Nature 2022) |
| PubMed | `Mitchell[Author] AND Campbell[Author] AND "haematopoiesis"[Title/Abstract] AND 2022[PDAT]` | 200 | 2 | `PMID:35650442` (`DOI:10.1038/s41586-022-04786-y`, Nature 2022) |
| PubMed | `Robertson[Author] AND "clonal hematopoiesis"[Title/Abstract] AND longitudinal[Title/Abstract]` | 200 | 2 | `PMID:35788175` (`DOI:10.1038/s41591-022-01883-3`, Nat Med 2022) |
| PubMed | `Rozhok[Author] AND DeGregori[Author] AND "aging"[Title/Abstract]` | 200 | 6 | `PMID:31034356` (eLife 2019), `PMID:28439564` (Trends Cancer 2016), `PMID:32821273` (Evol Appl 2020) |
| PubMed | `Martincorena[Author] AND "esophagus"[Title/Abstract] AND 2018[PDAT]` | 200 | 1 | `PMID:30337457` (`DOI:10.1126/science.aau3879`, Science 2018) |
| PubMed | `Teschendorff[Author] AND "Polycomb"[Title/Abstract] AND 2010[PDAT]` | 200 | 1 | `PMID:20219944` (`DOI:10.1101/gr.103606.109`, Genome Res 2010) |
| PubMed | `Rakyan[Author] AND "bivalent"[Title/Abstract] AND 2010[PDAT]` | 200 | 1 | `PMID:20219945` (`DOI:10.1101/gr.103101.109`, Genome Res 2010) |
| PubMed | `Woloshin[Author] AND Schwartz[Author] AND "C-reactive protein"[Title/Abstract] AND 2005[PDAT]` | 200 | 1 | `PMID:15829550` (`DOI:10.1056/NEJM200504143521525`, NEJM 2005; no abstract in PubMed XML, letter) |
| PubMed | `Ferrucci[Author] AND Blood[Journal] AND 2005[PDAT]` | 200 | 1 | `PMID:15572589` (`DOI:10.1182/blood-2004-07-2599`, Blood 2005; earlier title-phrase query had 0 hits due to phrase length) |
| PubMed | `Gutenkunst[Author] AND "Sloppy"[Title] AND 2007[PDAT]` | 200 | 2 | `PMID:17922568` (`DOI:10.1371/journal.pcbi.0030189`, PLoS Comput Biol 2007) |
| PubMed | `Simmons[Author] AND Simonsohn[Author] AND 2011[PDAT]` | 200 | 1 | `PMID:22006061` (`DOI:10.1177/0956797611417632`, Psychol Sci 2011; earlier strict-title query missed hyphenation) |
| PubMed | `Brunton[Author] AND Proctor[Author] AND Kutz[Author] AND 2016[PDAT]` | 200 | 2 | `PMID:27035946` (`DOI:10.1073/pnas.1517384113`, PNAS 2016 SINDy) |
| PubMed | `Udrescu[Author] AND Tegmark[Author] AND 2020[PDAT]` | 200 | 1 | `PMID:32426452` (`DOI:10.1126/sciadv.aay2631`, Sci Adv 2020 AI Feynman) |
| PubMed | Direct `efetch` on SocrateAI target PMIDs `32603182, 23764305, 22440946, 23107252, 38319658` | 200 | 5 | Verified abstracts of Reitsma 2020, Fry 2013, Rothwell 2012, Pirie 2013, Park 2024 |
| Crossref | 3 queries (`alphagenome`, `gelman_loken`, `colom_2021_nature`) | None | 0 | **FAILED (`BLOCKED_ACCESS` / network error):** Crossref API returned non-200/timeout; resolved cleanly via PubMed and OpenAlex |
| OpenAlex | `title.search:The statistical crisis in science,publication_year:2014` | 200 | 1 | Retrieved Gelman & Loken 2014 (`DOI:10.1511/2014.111.460`, American Scientist) |
| OpenAlex | `The Surprising Creativity of Digital Evolution Lehman Clune` | 200 | 3 | Verified journal publication `DOI:10.1162/artl_a_00319` (Artificial Life 2020) |

### Verified Source Provenance Table (`[V]` = Directly Retrieved & Verified on `2026-11-30`)

| Source | Where / Identifier | Key Verified Content Used in Design | Access Route | Status |
|---|---|---|---|---|
| Novikov et al. 2025 | `arXiv:2506.13131v1` (2025-06-16) | AlphaEvolve: evolutionary coding agent orchestrating LLM diffs with cascaded evaluators | arXiv Atom API | `[V]` |
| Romera-Paredes et al. 2024 | `PMID:38096900` / `DOI:10.1038/s41586-023-06924-6` (Nature) | FunSearch: pretrained LLM paired with systematic evaluator in function space to suppress confabulations | PubMed E-utilities | `[V]` |
| Gottweis et al. 2025 | `arXiv:2502.18864v2` (2025-02-26; upd. 2026-06-29) | Co-Scientist: multi-agent Gemini architecture with asynchronous compute scaling & tournament evolution | arXiv Atom API | `[V]` |
| Avsec et al. 2026 | `PMID:41606153` / `DOI:10.1038/s41586-025-10014-0` (Nature) | AlphaGenome: 1 Mb DNA sequence model predicting functional genomic/histone/splicing tracks at 1 bp resolution; matches/exceeds in 25/26 VEP evaluations | PubMed E-utilities | `[V]` |
| Abramson et al. 2024 | `PMID:38718835` / `DOI:10.1038/s41586-024-07487-w` (Nature) | AlphaFold 3: diffusion-based joint structure prediction for proteins, nucleic acids, small molecules, ions, modified residues | PubMed E-utilities | `[V]` |
| Mouret & Clune 2015 | `arXiv:1504.04909v1` (2015-04-20) | MAP-Elites: illuminating search spaces by mapping highest-performing solutions across behavioral descriptors | arXiv Atom API | `[V]` |
| Yoshida et al. 2020 | `PMID:31996850` / `DOI:10.1038/s41586-020-1961-1` (Nature) | 632 bronchial colonies, 16 subjects; smoking adds 1,000–10,000 mut/cell; near-normal long-telomere cells 4-fold more frequent in ex-smokers than current smokers | PubMed E-utilities | `[V]` |
| Colom et al. 2020 | `PMID:32424351` / `DOI:10.1038/s41588-020-0624-3` (Nat Genet) | Mouse esophageal lineage tracing; neighbor-dependent clonal competition reverts colliding equal-fitness clones toward homeostasis | PubMed E-utilities | `[V]` |
| Colom et al. 2021 | `PMID:34646013` / `DOI:10.1038/s41586-021-03965-7` (Nature) | Majority of nascent esophageal tumors purged by competitive mutant clones in surrounding normal epithelium | PubMed E-utilities | `[V]` |
| Martincorena et al. 2018 | `PMID:30337457` / `DOI:10.1126/science.aau3879` (Science) | Normal esophagus (9 donors, 20–75 y): `NOTCH1` (12–80% cells) and `TP53` (2–37%); `NOTCH1` higher in normal tissue than esophageal cancers | PubMed E-utilities | `[V]` |
| Watson et al. 2020 | `PMID:32217721` / `DOI:10.1126/science.aay9333` (Science) | Blood sequencing (~50,000 people): positive selection shapes CH; single-nucleotide fitness landscape & HSC count bounds | PubMed E-utilities | `[V]` |
| Fabre et al. 2022 | `PMID:35650444` / `DOI:10.1038/s41586-022-04785-z` (Nature) | 697 CH clones (385 people ≥55 y, median 13 y) + 1,731 colonies: 92.4% stable exponential in late life; 5%/yr (`DNMT3A`/`TP53`) to >50%/yr (`SRSF2` P95H); `DNMT3A` fast early/slow late, splicing late only, `TET2` all ages | PubMed E-utilities | `[V]` |
| Mitchell et al. 2022 | `PMID:35650442` / `DOI:10.1038/s41586-022-04786-y` (Nature) | 3,579 blood colonies (10 humans, 0–81 y): 17 mut/yr, 20,000–200,000 HSC/MPPs (<65 y) collapsing to 12–18 clones (30–60% hematopoiesis >75 y) | PubMed E-utilities | `[V]` |
| Robertson et al. 2022 | `PMID:35788175` / `DOI:10.1038/s41591-022-01883-3` (Nat Med) | 12-year longitudinal sequencing in older age: gene-specific HSPC fitness differences outweigh inter-individual variation | PubMed E-utilities | `[V]` |
| Rozhok & DeGregori 2016/2019 | `PMID:28439564` / `PMID:31034356` (`DOI:10.7554/eLife.39950`) | Aging-dependent somatic selection & microenvironment remodeling as drivers of age-dependent carcinogenesis beyond mutation accumulation | PubMed E-utilities | `[V]` |
| Teschendorff et al. 2010 | `PMID:20219944` / `DOI:10.1101/gr.103606.109` (Genome Res) | Stem-cell Polycomb target (PCGT) promoters gain methylation with age (`OR = 5.3 [3.8–7.4], P < 10^-10`) across tissues | PubMed E-utilities | `[V]` |
| Rakyan et al. 2010 | `PMID:20219945` / `DOI:10.1101/gr.103101.109` (Genome Res) | Aging-associated hypermethylation occurs predominantly at bivalent chromatin domain promoters across blood & buccal lineages | PubMed E-utilities | `[V]` |
| Ferrucci et al. 2005 | `PMID:15572589` / `DOI:10.1182/blood-2004-07-2599` (Blood) | 595 men, 748 women (20–102 y): CV risk/morbidity reduces age-CRP slope in men; sIL-6r rises significantly with age only in men | PubMed E-utilities | `[V]` |
| Woloshin & Schwartz 2005 | `PMID:15829550` / `DOI:10.1056/NEJM200504143521525` (NEJM) | US CRP distribution reference (letter; abstract absent in PubMed XML, full text not opened) | PubMed E-utilities | `[V]` |
| Reitsma et al. 2020 | `PMID:32603182` / `DOI:10.1513/AnnalsATS.201909-659OC` | 49 cohorts: lung cancer reducible RR remaining at 1, 5, 10, 15, 20 y quit = 81.4%, 57.2%, 36.9%, 26.7%, 19.7% | PubMed E-utilities | `[V]` |
| Fry et al. 2013 | `PMID:23764305` / `DOI:10.1016/j.yrtph.2013.06.001` | 106 RR blocks: lung excess half-life `H = 9.93 y` overall (`<50 y`: 6.98 y; `70+ y`: 12.99 y; females 7.92, males 10.71) | PubMed E-utilities | `[V]` |
| Rothwell et al. 2012 | `PMID:22440946` / `DOI:10.1016/S0140-6736(11)61720-0` | Daily aspirin trials: cancer deaths OR 0.85 (0.76–0.96), ≥5 y OR 0.63 (0.49–0.82); incidence ≥3 y OR 0.76 (0.66–0.88) | PubMed E-utilities | `[V]` |
| Park et al. 2024 | `PMID:38319658` / `DOI:10.1001/jamanetworkopen.2023.54958` | 2,974,820 Korean adults (196,829 cancers): complete quitters lung HR 0.58 (0.53–0.62); plateau-then-fall curve referenced in `C-075` | PubMed E-utilities | `[V]` |
| Gutenkunst et al. 2007 | `PMID:17922568` / `DOI:10.1371/journal.pcbi.0030189` (PLoS Comput Biol) | Systems biology ODE models universally exhibit sloppy parameter sensitivity spectra spanning decades | PubMed E-utilities | `[V]` |
| La Cava et al. 2021 | `arXiv:2107.14351v1` (SRBench, 2021-07-29) | 14 symbolic regression methods on 252 problems: ground-truth ODE/physics recovery remains fragile under noise & complexity | arXiv Atom API | `[V]` |
| Simmons et al. 2011 | `PMID:22006061` / `DOI:10.1177/0956797611417632` (Psychol Sci) | Undisclosed analytical flexibility pushes true false-positive rates far above nominal 0.05 | PubMed E-utilities | `[V]` |
| Gelman & Loken 2014 | `DOI:10.1511/2014.111.460` (American Scientist) | Garden of forking paths: data-dependent model-family selection invalidates nominal p-values even without explicit p-hacking | OpenAlex API | `[V]` |
| Lehman et al. 2018/2020 | `arXiv:1803.03453v4` / `DOI:10.1162/artl_a_00319` (Artificial Life) | Digital evolution systematically exploits bugs, simulator edge cases, and specification loopholes in fitness evaluators | arXiv + OpenAlex | `[V]` |
| Skalse et al. 2022 | `arXiv:2209.13085v2` (2022-09-27) | Formal characterization of reward hacking: almost no non-trivial proxy reward is mathematically unhackable | arXiv Atom API | `[V]` |
| Gao et al. 2022 | `arXiv:2210.10760v1` (2022-10-19) | Scaling laws for proxy over-optimization: optimizing an imperfect proxy beyond a threshold degrades ground-truth objective (Goodhart's Law) | arXiv Atom API | `[V]` |
| Si et al. 2024 | `arXiv:2409.04109v1` (2024-09-06) | Blind study (>100 researchers): LLM ideas rated slightly less feasible than human ideas; LLM self-evaluation fails and diversity collapses | arXiv Atom API | `[V]` |
| Beel et al. 2025 | `arXiv:2502.14297v3` (2025-02-20) | Independent audit of Sakana's AI Scientist: 42% experiment code failures, poor novelty classification, minimal code diffs (+8%), hallucinated numerical results | arXiv Atom API | `[V]` |
| Sakai et al. 2026 | `arXiv:2604.26835v1` (2026-04-29) | HalluCiteChecker: hallucinated citations remain an active failure mode in AI-scientist workflows | arXiv Atom API | `[V]` |
| Chauhan 2026 | `arXiv:2606.04220v1` (2026-06-02) | Publication bias ("null result gap" ~0.35 in cancer biology) amplified ~2.18x by 3-stage AI scientist retrieve-generate-evaluate pipelines | arXiv Atom API | `[V]` |

## Opposite findings

Equal search effort was devoted to empirical, theoretical, and biological evidence *against* evolutionary equation discovery, AI Co-Scientist automation, and each of the five candidate biological mechanisms:

1. **Evolutionary Overfitting, Reward Hacking & Goodhart's Law (`[V]`):**
   - Skalse et al. (`arXiv:2209.13085v2`) proved formally that narrower or approximate proxy reward functions are almost never unhackable; increasing proxy return can systematically decrease true return.
   - Gao et al. (`arXiv:2210.10760v1`) measured Goodhart scaling laws showing that aggressive optimization against an imperfect proxy degrades true objective performance past an optimum.
   - Lehman et al. (`arXiv:1803.03453v4`, `DOI:10.1162/artl_a_00319`) catalogued dozens of real cases where evolutionary algorithms exploited evaluator bugs, floating-point rounding, and simulator loopholes rather than solving the intended scientific problem.
   - *Design consequence:* Even inside our outcome-blind sandbox (`E0`–`E4`), evolutionary search can over-optimize healthy-tissue proxy scores or synthetic P0 `LR` scores if run indefinitely; hence MAP-Elites diversity preservation, strict parameter caps (`k_extra <= 2`), hard Freeze Walls, and mandatory human/independent `B3` review remain non-negotiable.

2. **Symbolic Regression Non-Identifiability & Sloppy ODE Manifolds (`[V]`):**
   - Gutenkunst et al. (`PMID:17922568`) proved that systems-biology ODE models universally display sloppy sensitivity spectra spanning decades—meaning many structurally distinct equations fit identical curves while leaving individual parameters unidentifiable.
   - La Cava et al. (`arXiv:2107.14351v1`, SRBench) demonstrated that symbolic regression methods frequently recover syntactically complex or wrong expressions on noisy ODE benchmarks even when achieving low predictive error.
   - *Design consequence:* Predictive accuracy on calibration targets is explicitly insufficient (confirming SocrateAI's `C-071`/`C-072` experience); Gate `E3` enforces Fisher rank and condition-number ceilings *before* any candidate enters the archive.

3. **AI Co-Scientist Hallucination, Flawed Execution & Publication-Bias Amplification (`[V]`):**
   - Beel et al. (`arXiv:2502.14297v3`) audited an autonomous AI Scientist system and documented a 42% experiment failure rate from coding errors, misclassified novelty, outdated/sparse citations, and hallucinated numerical outputs.
   - Si et al. (`arXiv:2409.04109v1`) found in a blind human study (>100 researchers) that LLM ideation agents suffer from unreliable self-evaluation and lack of idea diversity, with weaker feasibility than human experts.
   - Chauhan (`arXiv:2606.04220v1`) showed that AI scientists grounded in published literature inherit a substantial null-result gap (~0.35 in cancer biology) that can be amplified ~2.18x across retrieval, generation, and automated scoring, producing "confident rediscovery" and "replication laundering."
   - Sakai et al. (`arXiv:2604.26835v1`) highlighted ongoing citation hallucination risks in AI-generated research.
   - *Design consequence:* AI Co-Scientist tournaments in SocrateAI are restricted to **hypothesis-generation critique only**, never trusted for numerical results, self-approval, or unverified citations; every identifier requires live primary-API verification (`[V]`) and mechanical code/Lean verification (`E0`–`E3`).

4. **Multiple Testing & Forking-Paths Contamination (`[V]`):**
   - Simmons, Nelson & Simonsohn (`PMID:22006061`) and Gelman & Loken (`DOI:10.1511/2014.111.460`) showed that data-dependent model-family selection invalidates nominal statistical inference even when final parameters are estimated cleanly. This is the exact failure mechanism behind SocrateAI's `C-072` disclosure.

5. **Biological Counter-Evidence Against Candidate Families F1–F5 (`[V]`):**
   - *Against F1 (smooth late-life deceleration):* Fabre et al. (`PMID:35650444`) observed that **92.4%** of tracked CH clones in people aged ≥55 y expanded at a *stable* exponential rate over 13 years—meaning late-life deceleration is largely a contrast between early-life phylogenetic expansion and late-life rates (and specific to *DNMT3A*), not a uniform slowing of every clone after age 50.
   - *Against F2 (pure `(A/T)^beta` competitive washout):* Park et al. (`PMID:38319658`, `C-075`) exhibited a prolonged plateau followed by a rapid fall in lung cancer risk after cessation, which neither `C2` nor pure power-law `logage` reproduced; furthermore, Martincorena et al. (`PMID:30337457`) and Colom et al. (`PMID:34646013`) showed that certain normal-tissue mutant clones (*NOTCH1*) actually **suppress** tumorigenesis via cell competition—so mutant-clone burden is not monotonically pro-tumorigenic in all epithelia.
   - *Against F3 (inflammaging as causal clonal promoter):* Ferrucci et al. (`PMID:15572589`) showed much of the age-CRP association is confounded by cardiovascular risk factors and subclinical morbidity, and SocrateAI's own `E27` (`C-053`) showed inflammation is `SHARED` with (and stronger for) non-cancer mortality than cancer mortality.
   - *Against F4 (universal Polycomb hypermethylation):* Unit `U4` (`X-018`) documented non-universal behavior (gonads unchanged; pediatric bivalent enhancers losing methylation), and `G4h`–`G4l-b` (`C-015`–`C-020`) showed gene-body H3K36me3/transcription dynamics did not replicate cleanly across colon vs kidney cancer cell lines.
   - *Against F5 (fixed 3-class CH mixture generalizing to solid tumors):* Fabre et al. (`PMID:35650444`) noted ±5%/yr inter-clone variability even for the exact same driver mutation, and Mitchell et al. (`PMID:35650442`) reported only 22% of late-life expanding blood clones carried known driver mutations; moreover, blood-clone growth parameters need not transfer to solid-tumor precursors (`C-068`).

## Exploratory

Not requested, exploratory engineering notes surfaced while testing the standalone blueprint in scratch (zero edits made to repository files):

1. **Scalar-`T` Broadcast Edge Case (`0.0 * np.inf -> NaN`):** While building Gate `E0` in our scratch prototype (`test_d2_blueprint.py`), calling `np.maximum(T - lag, 0.0) + 0.0 * D["s0"]` with scalar `T` and never-smokers (`D["s0"] = np.inf`) triggered `RuntimeWarning: invalid value encountered in multiply` and produced `NaN` (because IEEE-754 defines `0.0 * inf = NaN`). Notice `sim/agegrowth_preflight.py` line 47 uses `np.maximum(T - lag, 0.0) + 0.0 * D["s0"] if np.ndim(T) == 0 else ...`; in its normal call paths `T` is passed as a 1D array, so the bug is dormant there, but any future caller passing scalar `T` with never-smokers would hit `NaN`. Replacing `+ 0.0 * s0` with `np.broadcast_to(np.maximum(T_arr - lag, 0.0), s0.shape).astype(float, copy=True)` eliminates this edge case cleanly. (Not a claim or patch to `sim/`; logged here for main-session awareness.)
2. **Segment-Boundary Discretization Guard:** During Gate `E2` scratch testing of candidate F1, splitting `[20, 40.01]` at cessation `s1 = 40` into a fixed number of substeps per segment created a `1.16e-4` finite-difference hazard artifact right at `T = s1 + lag`, causing `hf` to exceed `hc` by `1.16e-4`. Switching to an adaptive step-width rule (`step_yr` capped across segments) and explicitly checking hazard ordering strictly post-cessation eliminated the artifact while preserving `< 6.4e-4` relative agreement with `DOP853`.
3. **Analytical `ln r` Profiling Speedup for Gate `E3`:** Mirroring `sim/cell_fast_fit.py`, profiling out baseline rate `ln r` analytically (`r_hat = sum(y) / sum(sc * dH)`) inside Gate `E3`'s synthetic P0 loop reduced runtime by >5x while maintaining exact nested likelihood ratios (`neg_lr = 0`).
4. **Open Questions for the Owner:**
   - Should the main session implement the `E0`–`E3` evaluator skeleton as an optional development tool outside confirmatory `sim/` scripts (e.g., `tools/evo_sandbox/`), keeping `sim/` strictly reserved for frozen pre-registered analyses?
   - Which single candidate family (**F1** niche logistic deceleration, **F2** quiescent-reserve competitive washout, or **F5** 3-class gene-fitness mixture) has top priority for the next formal `PREREG` + Rule P0 preflight once Stream `A1`/`C1` population CH inputs are merged?
