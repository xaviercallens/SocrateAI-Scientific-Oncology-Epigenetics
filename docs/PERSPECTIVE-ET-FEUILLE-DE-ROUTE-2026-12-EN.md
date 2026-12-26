# Looking back after three weeks, and a roadmap for the era of more capable models (December 2026)

*English translation of `docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12.md`, written on 2026-12-13 by a language model (Claude), at the request of the head of the laboratory (Socrate AI Lab, which its head describes as an independent association). Not human-checked; the translation has not been checked by a human either. If the two versions differ, the French one is the reference. Research only: no diagnostic or therapeutic recommendation, no health advice. Each figure points to a file of the repository. **Sections 3 to 6 are proposals and bets: nothing in them is measured, and nothing is promised.** This document agrees with `docs/JOURNAL-SOCRATE-2026-12.md`.*

## 1. What three weeks actually produced

**A loop that runs end to end**, more than results. Write the rule. Freeze the code by its hash (sha256). Run once. Analyse once. Compare with chance. Publish a failure like a success. Write what comes next. This loop survived machine restarts, a stuck computation (diagnosed, corrected by amendment, relaunched), and the errors of the model that writes (corrected in writing in `protocol/AMENDMENTS.md`).

**Small, dated results that can be compared with one another.** The words: the **blend** is the observed mean corrected by a small share of the model's prediction; **matched chance** is the same measurement with a randomly drawn object that resembles the real one.

| Track | What holds | What does not hold | Files |
|---|---|---|---|
| CellGemma (effect of a silenced gene) | gene-specific information in K562, HepG2 and Jurkat (up to +0.047 against another gene); blend +0.0067 (K562) and +0.0086 (Jurkat) | four tests in a row: primary CD4+ −0.0069 (no better than chance); iPSC −0.0093 (better than chance, below the observed mean); iPSC with three contexts −0.0358; and the replay with a length guard or another decoder, which changes nothing | `results/jurkat_cellgemma_20261209_facts.md`, `results/cellgemma_blend_prior_20261210_facts.md`, `results/cellgemma_cd4_blend_20261211_facts.md`, `results/cellgemma_ipsc_blend_20261212_facts.md`, `results/cellgemma_ipsc_ctx3_20261212_facts.md`, `results/guard_replay_20261213_facts.md` |
| Latent space of CellGemma | rho +0.046 at the last layer, better than chance (p 0.001) | worse than the text alone (0.094); nothing at the middle layer | `results/cellgemma_latent_probe_20261213_facts.md` |
| OrgaCell (tissue sections) | **measured** signatures: gene-specific information in spleen and liver | **predicted** signatures: no signal in tissue (thymus p 0.975; liver p 0.25) | `results/orgacell_tissue_match_20261207_facts.md`, `results/orgacell_tcell_predicted_20261209_facts.md` |
| OrgaGemma (metastases) | v4 +0.042 and v5 +0.029 AUROC, held-out patients | v3 (FAIL against an autopsy registry); for v4, the share that any added label would give is not measured; for v5 (D235), random panels reproduce a median share of 26.7 % of the gain | `results/orgagemma_v4_subtype_20261208_facts.md`, `results/orgagemma_v5_holdout_d235_20261210_facts.md`, `results/orgagemma_v3_sites_20261208_facts.md`, `results/random_panel_share_synthesis_20261210_facts.md` |
| Co-mutation geometry (D234, statement P1) | pass in two colorectal cohorts (+0.343 and +0.034); SYSUCC holds against random panels (p 0.015) | colorectal TCGA not distinguishable from random panels (p 0.060); **breast: FAIL**, difference 0.000 | `results/d234_colorectal_replication_20261212_facts.md`, `results/d234_p1_panel_null_20261212_facts.md`, `results/d234_p1_third_cancer_20261213_facts.md` |
| Statistics and dual model (E26) | the statistical model agrees with the cell model (concordance 0.7956 and 0.7935) | the dual model improves neither | `results/dual_model_log.txt` |
| Replay of 2026 papers | five genes confirmed against chance; figure reproduced (98 genes); neural signature 0.741 against 0.530 for random panels | the statement "MR1 mRNA expression was not affected": not confirmed (about 27 % less) | `results/mait_enterococcus_replay_20261212_facts.md`, `results/mait_nb_replay_20261213_facts.md`, `results/nrts_replay_20261213_facts.md` |

**The underlying lesson.** The model's knowledge is **real but weaker than an observed mean** as soon as one leaves the K562 and Jurkat lines. This is not a verdict on the approach. It is a measurement of the starting point, cleanly taken.

**Three technical causes were looked for, each with a rule written before. None explains the failure.**
- The 700-token limit does not cut the list: 700 tokens give about 330 to 347 genes, and the analysis keeps 250 (`results/decode_length_diagnostic_20261213_facts.md`).
- In CD4+, 42 % of the answers stop before 250 genes. Setting them aside leaves the gain at −0.0075 (`results/guard_replay_20261213_facts.md`).
- The decoder chosen in advance for primary immune cells does worse: −0.0367 against −0.0073 (same file, second analysis, named as such).

## 2. Why a weak result has value: it fixes a point on a curve

A gain of +0.007 has no use. **The test that produced it** has one: data frozen by hash, frozen split, written rule, chance control. This test can be replayed, unchanged, on the next model. Each registered test becomes a **slot of a frozen bench**. Each weak result is the first point of a progress curve.

| Today's result | What it would become with a better model or more data | To keep from now on |
|---|---|---|
| CD4+: no better than chance | the most demanding test of the bench: the day it passes, the model knows something about primary cells | data, split and rule frozen (done) |
| iPSC: better than chance, below the observed mean | a direct measurement of the remaining gap between "knowing" and "being useful" | the same, plus the raw decodes |
| three contexts are worth +0.0066 more than one, inside a test that fails (iPSC) | a usage recipe that carries over to any conditioned model | the test is finished: registered FAIL, the guard picks a zero weight |
| predicted signatures without signal in tissue | the gap that the next models must close; this is the real test of usefulness | the sections, the rules, the chance copies |
| co-mutation geometry: colorectal yes, breast no | a test on a cancer with a high mutation burden (lung, melanoma); it would be a new registered test, not a replay | the null by panels matched on mutation frequency and gene length (done for breast) |
| latent space below the text | the day a model's internal map beats the text, it adds something | the extracted representations and the text baseline (0.094) |

## 3. Better protocols (proposed version 2)

Each point comes from an observed defect, not from an abstract principle.

1. **A frozen bench, independent of the model.** A registry (`protocol/BENCH-REGISTRY`, to be created: it does not exist on 2026-12-13). One line per test: data hashes, split, rule, command, and the value obtained by each model tried. Replaying the bench on a new model becomes a command, not a project.
2. **Three mandatory comparisons, always the same**: against matched chance, against the wrong object (the prediction made for another gene), against a baseline without the model (for example the text alone, which reaches 0.094 in the latent probe). A result without all three is not read.
3. **Power before the run.** The CD4+ test was launched without knowing which gain it could detect. Rule P0 of the repository (power by simulation) must also apply to tests on a graphics card. First case applied: test G4 (five decodes instead of three, Jurkat) was judged registrable at 60 knockdowns before being registered: rejection under the null 0.020, power 1.000 at the expected effect and 0.887 at half of it (`results/cellgemma_g4_preflight_20261213_log.txt`, `protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md`). No G4 result is on `main` on 2026-12-13.
4. **A "seen or not seen" register.** For each dataset: date of public deposit against date of the model's release, and declared training sets. "Unseen by us" is not "unseen by the model".
5. **Sequential stopping written in advance.** Looking at one third and at two thirds with a corrected threshold would allow a clearly null test to stop early. To be registered before, never decided along the way.
6. **Guarded use.** Use the model only where a validation half shows that it helps (zero weight otherwise). On iPSC the guard picked a zero weight: it did no harm and brought nothing (`results/cellgemma_ipsc_ctx3_20261212_facts.md`).
7. **The null of the statistic under test, by default.** For any result on a gene panel, draw random panels matched on the very quantity under test.
8. **Search before writing "not computed"** (an error made and corrected on 2026-12-12).
9. **A replay uses a test at least as powerful as the paper's.** The first replay of the MR1 paper found 0 genes with a simple test; a negative-binomial test finds 98 (`results/mait_nb_replay_20261213_facts.md`).

## 4. Capturing data for the era to come

The cost of a run is paid once. What is kept decides what can be drawn from it later.

- **Keep everything a run produces**, not only its verdict: raw decoded texts, prompts and seeds, per-gene gains, control cells, and **internal representations** (hidden states). The per-knockdown gain was missing from the CD4+ result file: a replay was needed to separate short and long answers (`results/decode_length_diagnostic_20261213_facts.md`).
- **A single schema per record**: test identifier, code hash, data hash, model and version, numerical precision, date, result, controls. The knowledge graph (`ontology/`) carries the cohorts, the populations and the replication links. The AureliaDB database (`aureliadb/`) stores 326 experiments, of which 78 are read from `results/*_facts.md` (`aureliadb/README.md`).
- **Data that we do not have and that would change the scale**, in order of feasibility: (a) perturbations in primary cells and organoids, with real controls; (b) tissue sections paired with perturbations; (c) cohorts with follow-up, to link a score to the statistical model; (d) ex vivo measurements from a partner laboratory (`docs/PROPOSITION-CARNET-ET-EX-VIVO.md`). None is secured.
- **Open by default, without third-party data**: derived files, scripts, protocols and results are public; never someone else's raw matrix, never personal data.

## 5. Projection: what would count as progress, stated in numbers

Refutable expectations, so that the future can prove us wrong.

- **Next version of the model, same bench.** Does the blend go above zero on iPSC and CD4+ (interval above 0)? Today: −0.0093 and −0.0069.
- **Usefulness in tissue.** Do the predicted signatures reach a measurable share of the lead of the measured signatures? Today: 4.4 % in liver, not distinguishable from chance (`results/orgacell_tcell_predicted_20261209_facts.md`).
- **Latent space.** Does the internal geometry predict the similarity of effects beyond the text alone? Today: no, +0.046 against 0.094.
- **Co-mutation geometry.** Does the property hold outside the colon? Today: no on breast, untested elsewhere.
- **Top-down and bottom-up coupling.** Does a parameter of the cell model fixed from outside reveal, in the dual model, a gap that E26 did not see?
- **A larger machine.** The 4-bit version of the model does not reproduce the 16-bit version: median correlation 0.359, for a gate set at 0.95 (`results/t4_fidelity_20261204_facts.md`). The 4-bit outputs remain "unverified". The runs quoted here are in 16-bit; the repeatability of 16-bit is assumed, not measured (same file). A larger card would allow a comparison with full precision.

**What will not change with power**: a rule written before, a single run, a chance control, and the failure published. The more capable the models, the easier it becomes to be convincingly wrong. Rigour gains value; it does not lose any.

## 6. Three repositories, three roles

The three repositories are public (checked on 2026-12-13). The version of 2026-12-12 described the first one as private.

| Repository | What goes there | Examples |
|---|---|---|
| `SocrateAI-Scientific-Oncology-Epigenetics` | everything about cancer: models, results, test protocols | CellGemma on cell lines, OrgaGemma, D234, E26, `ontology/`, `aureliadb/` |
| `SocrateAI-Scientific-OrganonBiosymbolicum` | the **method**, reusable outside oncology: protocol, bench, anti-leak rules, generic tools | protocol addendum of December 2026 (rules A1 to A10), generic similarity probe |
| `SocrateAI-Scientific-Genetic` | the **formal biology**: mathematical statements checked by Lean on general biological objects | epigenetic switch (bistability, threshold, necessity) |

Sharing rule: a file goes where its statement stays true without the word "cancer". No third-party raw matrix and no personal data goes into any repository.

## 7. Limits of this document

Written by the model that did part of the work: this is not an outside view. Sections 3 to 6 are reasoned bets, not results. The projection assumes that better models and better data will exist and will be accessible to us; neither is guaranteed. The paper replays bear on public datasets, not on patients followed by the laboratory.

---

## 8. Update 2026-12-26: `JEPA-Gene` (`C2-DNA`) Horizon and `JEPA-DNA` / `JEPA-X²` / `LeJEPA` Convergence

*Added 2026-12-26 by a language model (Antigravity / Gemini). **Not human-checked.** Research only.*

Three new falsifiable expectations join Section 5, anchored in `arXiv:2602.17162v4` (`NVIDIA-BioNeMo/JEPA-DNA`, Apache-2.0) and late-December 2026 `HiveMind` receipts:

1. **DNA/Epigenetic sequence layer (`JEPA-Gene`, Plane A · `C2-DNA`, [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](../protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md)):** do frozen `NV-JEPA-DNA-NTv3/DNABERT2` embeddings (`< 500 MiB` FP16) beat the plain `GC + CpG O/E + k-mer` baseline by `>= +0.030` AUROC on held-out `chr20–22` **and** beat the exact ungrounded backbone? Otherwise, Guard **`F3b`** forces weight `0` and logs the honest failure.
2. **Engineering representation health (`HiveMind` Track 1, Plane C):** do deterministic `VICReg` + pairwise cosine `diversity_loss` + `SGDM`/`LeJEPA` unblock `E17_good_views` (`Gwaya2`) and `M4.2 RankMe > 20` inside `<= 6,656 MiB` WDDM (`8 GB`)?
3. **External human critique:** do the prepared review notes (including the 18-page physician brief and Loops 1–21 author-dialogue files) withstand independent medical and methodological critique?

