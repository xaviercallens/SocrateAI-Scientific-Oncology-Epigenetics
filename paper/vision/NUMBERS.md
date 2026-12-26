# Vision paper: each number and the file it comes from

*Written 2026-12-13 by a language model (Claude). Not human-checked. Research only: no clinical claim, no medical advice. Updated the same day by a second language-model session (an independent checker): rows added for the numbers it added to the paper, section 10 lists what it corrected.*

This table is for the checker of `paper/vision/en/vision_en.tex` and `paper/vision/fr/vision_fr.tex`. The two papers carry the same numbers; the French one writes decimals with a comma. Paths are relative to the repository root. For the five replays of 2026-12-13 the source is a facts file on a branch that is **not merged**: read it with `git show origin/<branch>:<path>`.

Rounding: the paper rounds the file value to the digits shown. Where the paper says "about", the file value is given.

## 1. Method and layers (sections 2 and 3)

| Number in the paper | What it is | Source file |
|---|---|---|
| +0.0035 | goal of the blend tests | `results/cellgemma_blend_prior_20261210_facts.md`; `goal` in `results/cellgemma_blend_secondary_jurkat_first_run_20261210.json` |
| 95 % | level of the bootstrap intervals | same facts files |
| 30 genes, 10,000 random lists | size of the matched random panels in the signature replays | `results/nrts_replay_20261213_facts.md` |
| GSE320009 | GEO series whose count matrix is pinned by hash | `results/mait_enterococcus_replay_20261212_facts.md` |
| 150 knockdowns | evaluation knockdowns of the blend tests (K562, CD4+, iPSC) | `results/cellgemma_blend_prior_20261210_facts.md`, `results/cellgemma_cd4_blend_20261211_facts.md`, `results/cellgemma_ipsc_blend_20261212_facts.md` |
| 37 claims, 24 cohorts | data rows (comment and header lines excluded) | `ontology/data/claims.psv`, `ontology/data/cohorts.psv` |
| 14 values of theta | rows of the solver table | `results/switch_dynamics_20261212_log.txt` |
| 44 theorems | `theorem`/`lemma` declarations: MethylationHistone 5, MethylationInvariance 9, MethylationNecessity 7, MethylationRegion 7, MethylationSwitch 7, MethylationThreshold 3, ToySwitch 6 (`git grep -c -E '^(theorem\|lemma) ' -- lean`) | `lean/Methylation*.lean`, `lean/ToySwitch.lean`; also `docs/FRAMEWORK-SOCRATE-2026-12.md` |
| 79 | `theorem`/`lemma` declarations on verdict arithmetic (same command) | `lean/VerdictArithmetic.lean` |
| four run-time checks | C1 to C4 | `results/switch_dynamics_20261212_log.txt` |

## 2. Results table and section 4

| Number in the paper | What it is | Source file |
|---|---|---|
| +0.0067, [+0.0039, +0.0095] | K562 blend gain and interval | `results/cellgemma_blend_prior_20261210_result.json` (`blend_gain`), `..._facts.md` |
| +0.0017, p = 0.005 | K562 matched null (random-gene priors) | same (`matched_null`) |
| 180 | reference knockdowns of the observed mean | `results/cellgemma_blend_prior_20261210_facts.md` |
| 0.1 | blend weight fixed beforehand | same |
| +0.0086, [+0.0056, +0.0118] | Jurkat blend gain and interval | `results/cellgemma_blend_secondary_jurkat_first_run_20261210.json` (`blend_minus_loo`), `..._facts.md` |
| -0.0011 | Jurkat, blend with a wrong knockdown | same (`wrong_knockdown_blend_minus_loo`) |
| -0.0069, [-0.0110, -0.0027] | CD4+ blend gain and interval | `results/cellgemma_cd4_blend_20261211_result.json`, `..._facts.md` |
| -0.0070, p = 0.43 | CD4+ matched null | same (`matched_null`) |
| -0.0093, [-0.0140, -0.0044] | iPSC blend gain and interval | `results/cellgemma_ipsc_blend_20261212_result.json`, `..._facts.md` |
| -0.0146, p = 0.005 | iPSC matched null | same |
| -0.0358, [-0.0488, -0.0219], weight 0.2, 80 knockdowns, validation weight 0 | iPSC, three contexts | `results/cellgemma_ipsc_ctx3_20261212_result.json` (`blend_gain`, `gated_cv_descriptive`), `..._facts.md` |
| -0.0424; +0.0066, [+0.0045, +0.0088] | iPSC, one context on the same 80 knockdowns; three contexts minus one | same (`one_context_blend_gain`, `three_minus_one_context`) |
| 152 knockdowns, leave-one-out mean, outputs already seen | Jurkat design | `results/cellgemma_blend_secondary_jurkat_first_run_20261210.json` (`n`), `..._facts.md` |
| -0.0006, [-0.0021, +0.0009] | CD4+, length guard minus no guard | `results/guard_replay_20261213_facts.md` |
| 15,553 genes; -0.0367, [-0.0562, -0.0173]; -0.0073 | CD4+, second analysis of the decoders (named as such): decoder named in advance, and the registered decoder on the same genes | `results/guard_replay_20261213_facts.md` (section "Seconde analyse"), `results/decoder_replay_cd4_20261213_result.json` |
| 392 genes, 76,636 pairs | latent probe size | `results/cellgemma_latent_probe_20261213_facts.md` |
| +0.0458, [+0.0316, +0.0641], p = 0.001 | latent probe, last layer | `results/cellgemma_latent_probe_20261213_result.json` (`layers.last`) |
| -0.0043, p = 0.63 | latent probe, middle layer (registered FAIL for that layer) | same (`layers.middle`: `rho`, `perm_p_one_sided` 0.631) |
| 0.0003 | random vectors | same (`baselines.random_vectors`) |
| 0.0937 | text baseline (hashed character 3-grams) | same (`baselines.text_hashed_3gram`) |
| 0.07 to 0.27, 0.88, 0.74, 0.72 | power in the topology simulation | `README.md` (section I); `paper/en/body_en.tex` |
| 30 genes, three lines removed | D234 design | `results/d234_colorectal_replication_20261212_result.json` (`panel_genes`, `selected_orc_edges_half_a`) |
| +0.343, [+0.227, +0.442], 1,015 patients | D234, SYSUCC | `results/d234_colorectal_replication_20261212_result.json`, `..._facts.md` |
| +0.034, [+0.004, +0.118], 534 patients | D234, TCGA colorectal | same |
| 200 random panels; p = 0.015; p = 0.060 | D234 P1 against matched random panels | `results/d234_p1_panel_null_20261212_result.json`, `..._facts.md` |
| 0.000, [0.000, 0.000], 965 patients, p = 0.70 | D234, breast | `results/d234_p1_third_cancer_20261213_result.json` (`matched_null.empirical_p_one_sided` 0.697), `..._facts.md` |
| 0.9574, 1.0372 | exact thresholds of the switch | `results/threshold_log.txt` |
| two end states at 1.03, 1.00, 0.97; one at 0.95 and at ten lower values; largest theta run 1.03 (below the upper threshold 1.0372, which no run brackets) | solver | `results/switch_dynamics_20261212_log.txt` |
| 10^-8, 10^-10 | tolerances of the solver limitation and of the interpolated run | `results/switch_dynamics_20261212_log.txt`, `results/switch_dynamics_20261212b_log.txt` |
| 10,655 fitted, 4,675 held out | OrgaGemma split | `results/orgagemma_v4_subtype_20261208_facts.md` |
| +0.042, [+0.035, +0.049], goal +0.01 | OrgaGemma v4 | `results/orgagemma_v4_subtype_20261208.json`, `..._facts.md` |
| +0.0088, [+0.0067, +0.0110] | OrgaGemma v4, all primaries pooled: earlier goal +0.01 not reached (reported, not a gate) | same (`earlier_goal_all_primaries_together`) |
| +0.029, [+0.020, +0.039] | OrgaGemma v5 | `results/orgagemma_v5_holdout_d235_20261210_result.json`, `..._facts.md` |
| 65 genes, +0.0055, [-0.0039, +0.0150] | curated genes minus instability alone | same |
| 0.57 | within-primary AUROC of v5 (0.5710) | same |
| 0.5 | AUROC of chance | definition |

## 3. Two earlier replays (section 5.1)

| Number in the paper | What it is | Source file |
|---|---|---|
| five genes, +1.50 and +1.28, p = 0.0001; 18 samples, one cell line in vitro | five genes named by the article, E. faecalis against E. coli | `results/mait_enterococcus_replay_20261212_facts.md` |
| about 27 %, -0.454, adjusted p = 1.0e-5, 98 genes | MR1 mRNA and the count-model replay | `results/mait_nb_replay_20261213_facts.md` |
| 0.741, 0.530, 0.0004, 30 genes, 10,000 lists | neural signature (NRTS) | `results/nrts_replay_20261213_result.json`, `..._facts.md` |

## 4. Five replays of 2026-12-13 (section 5.2; branches not merged)

| Number in the paper | Source (branch : path) |
|---|---|
| 76 patients; AUC 0.48, null mean 0.50, 95th centile 0.64, p = 0.58; 18 of 13,281 genes, 25 in the article; 0.606, p = 0.067, 0.0001; AUC 0.82 not tested; 20 GB; pull request 459 | `replay/epigenetic-therapy-2026-12` : `results/epigenetic_therapy_replay_20261213_facts.md` |
| 17 samples, 5 non-responders; FDR < 0.01; 0.721; 10,000 panels, p = 0.0001; 3 of 3,003, p = 0.0010; 18 genes, 0.561, p = 0.016, p = 0.256; 31 of 44 genes; pull request 458 | `replay/immunotherapy-signature-pni-2026-12` : `results/immunotherapy-signature-pni_replay_20261213_facts.md` |
| 0.185, 0.519, threshold 0.50, two replicates; nine genes, +1.82, +0.44, 0.0001, 9 of 9, top 1 %; +2.84, +2.74, 0.413; pull request 454 | `replay/tumour-microbiome-2026-12` : `results/tumour_microbiome_hnscc_replay_20261213_facts.md` |
| 1,173 and 184 patients, 1,111 in the article; 2.4 points; odds ratio 1.28, p = 0.138; 1.99, p = 0.061; 3 of 6; 5.4 points, threshold 5, 0.4 point; pull request 455 | `replay/comutation-or-topology-2026-12` : `results/comutation_or_topology_replay_20261213_facts.md` |
| 1,000 splits; 0.618 and 0.006; 0.464 and 0.000; top 20 genes; 4.75 % and 7 %, 0.0475 and 0.0695; 62 % and 0.6 % (the same two shares, section 7); pull request 457 | `replay/perturbation-model-baseline-2026-12` : `results/cellfm_perturbation_model_replay_20261213_facts.md` |

The verdict words of table 3 are those of the facts files (French in the files, English as reported by the five agents).

## 5. Database (section 6 and figure 5)

| Number in the paper | What it is | Source file |
|---|---|---|
| 326 = 248 + 78 | experiments: first release and later rows (`exp_id` starting with `R_`) | `aureliadb/data/parquet/experiments.parquet`; `aureliadb/README.md` |
| 72 of 78 | later rows whose headline starts with `[auto:` | `aureliadb/data/parquet/experiments.parquet` (query in `paper/vision/figures/make_figures.py`, function `balance_data`) |
| 190, 57, 29, 26, 12, 9, 3 and their splits | outcome classes | `aureliadb/data/manifest.json` (`oreo_outcome_balance`); splits from the parquet file |
| "null by default overstates" | default rule | `aureliadb/README.md` |

## 6. Tracks (section 7) and limits (section 8)

| Number in the paper | What it is | Source file |
|---|---|---|
| 37,763 adults, 1,230 cancer deaths, hazard ratio 2.88 (2.38 to 3.49) | pooled survey, current smoker against never | `results/pooled_risk_factors_b_log.txt`; `docs/SYNTHESE-E1-E9.md` |
| 57 against a bar of 80; bar lowered to 50; first run uninformative, second run registered after it | control K1 of the pooled survey (E9, then E9-b) | `protocol/AMENDMENTS.md` (entry "2026-11-21 — E9 UNINFORMATIVE, then E9-b"); `results/pooled_risk_factors_b_log.txt` (line K1) |
| no diet nutrient; nothing beyond age, sex and tobacco improves the ranking | R4, P2 and P3 REFUTED | `results/pooled_risk_factors_b_log.txt` (PREDICTIONS, VERDICT) |
| power at most 0.49, not registrable | aspirin, S3c P0 | `docs/ASPIRINE-NON-CONCLUANT.md` |
| 0.359 | agreement of the 16-bit run with a reference | `docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12.md` (section 5) |
| fewer than twenty samples | 17 pretreatment samples; 18 samples | `replay/immunotherapy-signature-pni-2026-12` facts; `results/mait_enterococcus_replay_20261212_facts.md` |
| 16-bit, T4 | numeric setting of the GPU runs | `results/cellgemma_ipsc_ctx3_20261212_facts.md` |

## 7. Figures

| Figure | Values read from |
|---|---|
| 1 | diagram, no data |
| 2 | `results/cellgemma_blend_prior_20261210_result.json`, `results/cellgemma_blend_secondary_jurkat_first_run_20261210.json`, `results/cellgemma_jurkat_ctx_20261211_blend_secondary.json` (+0.0084), `results/cellgemma_cd4_blend_20261211_result.json`, `results/cellgemma_ipsc_blend_20261212_result.json`, `results/cellgemma_ipsc_ctx3_20261212_result.json`, `results/cellgemma_latent_probe_20261213_result.json`, `results/orgagemma_v4_subtype_20261208.json`, `results/orgagemma_v5_holdout_d235_20261210_result.json`, `results/d234_colorectal_replication_20261212_result.json`, `results/d234_p1_third_cancer_20261213_result.json` |
| 3 | `results/nrts_replay_20261213_result.json` (null stored as mean, sd and 95th centile only), `results/d234_p1_panel_null_20261212_result.json`, `results/d234_p1_third_cancer_20261213_result.json` |
| 4 | `results/switch_dynamics_20261212_log.txt`, `results/threshold_log.txt` |
| 5 | `aureliadb/data/parquet/experiments.parquet`, checked against `aureliadb/data/manifest.json` |

The plotted values are saved by the script in `paper/vision/figures/figure_values.json`.

Accessions quoted in table 3: GEO GSE281562, GSE289743, GSE307471 (same five facts files, in that order for the first three). Years 2011, 2025 and 2026 are publication or replay dates.

Figure 3 uses one x range for the three cohorts, computed from the data (saved as `cohort_x_range` in `figure_values.json`), so that every random panel is drawn. The first version used a fixed range of -0.5 to 0.5, which cut off 7 of the 200 TCGA colorectal random panels (those below -0.5).

## 8. References

All DOIs of the reference list were resolved at Crossref on 2026-12-13 (title, first author, journal, volume and pages compared), twice: by the writer and by the checker. The checker also opened the seven PMIDs of the replayed articles in PubMed (title, first author, journal and DOI agree with the reference list) and the GEO records GSE320009, GSE281562, GSE289743 and GSE307471 (each links to the stated PMID). The sentences quoted from the replayed articles in table 3 were found in their PubMed Central full texts.

## 9. Not sourced, or weaker than the rest

- The sentence on run scripts that refuse to start when a pinned hash differs was checked in the code for three of them (`sim/run_d234_replication.py`, `sim/run_d235_holdout.py`, `sim/t4_cellgemma_ipsc_ctx3.py`), not for every run script.
- The sentence of the authors of the *Enterococcus* article ("the present data do not support conclusions regarding therapeutic benefit or detriment") and the sentence "MR1 mRNA expression was not affected by E. faecalis" were read by the checker in the PubMed Central full text (PMC13506043, doi 10.1073/pnas.2617943123).
- The Lean files of the epigenetic switch and `VerdictArithmetic.lean` were found by name in the public formal-biology repository; their content was not compared with the copies here.
- GUDHI is not cited: no result quoted in the paper depends on it.
- The paper names the public repository without its account prefix, and prints no personal name and no address.

## 10. Corrections by the independent checker (2026-12-13)

Made by a second language-model session that did not write the paper. Not human-checked.

- **Figure 3** cut off 7 of 200 TCGA colorectal random panels (fixed x range); the range is now computed from the data.
- **Figure 2**: the two OrgaGemma rows have different baselines (primary alone; v4); the row labels now say so.
- **iPSC, three contexts**: the table and the text did not give the 80 knockdowns, and the French text said three contexts "change nothing"; the source gives +0.0066 [+0.0045, +0.0088] over one context. Both languages now give it.
- **Decoders**: the paper said the other decoders could not be evaluated; the facts file has a second, named analysis in which the decoder named in advance does worse (-0.0367). Added as a FAIL.
- **Latent probe**: the registered FAIL of the middle layer was only in figure 2; it is now in the table and the text.
- **OrgaGemma v4**: the earlier pooled goal (+0.01) is not reached (+0.0088); this was missing.
- **Epigenetic switch**: "a solver reproduces the thresholds" said more than the log. The runs bracket the lower threshold only (0.95 to 0.97); the largest theta run is 1.03, below the upper threshold. Abstract, text, table, caption and track 1 corrected.
- **Track 9**: the first registered run was UNINFORMATIVE (a control failed) and the numbers come from a second run registered after it, with a lowered bar; the refuted predictions of the same log were missing. Added. "Validates the pipeline" reworded.
- **Jurkat**: 152 knockdowns with a leave-one-out mean and outputs already seen, not the 180/150 design of K562; now said in the text.
- **Wording**: English "little of it has been reviewed by a human" aligned with the French "almost none"; the heading "Little human review so far" replaced by "No human check of the numbers so far"; "the first article" in track 8 replaced by a citation and the authors' own words.
- **Replays**: "3 of 3,003" now says the true labelling is included; the survival analysis of the bladder article is listed among the parts not replayed; the first replay is said to rest on one cell line in vitro.

## 11. Added on 2026-12-13 (JEPA-X BioLM paragraph, section 3)
| Number | Value | Source |
|---|---|---|
| Functions of this repository in BioLM's B1 tasks | 11 (7 train, 3 validation, 1 external test; the twelfth task is from the Genetic repository) | the task file `biolm_b1_tasks.json` of the HiveMind run (sha256 `8adc3b97…`), listed in `docs/JEPA-BIOLM-INTEGRATION-2026-12.md` |
| BioLM B1 registered score | 78.3 (mean of 5 seeds; range 73.05–85.55), gate 89, NOT_MET | HiveMind `artifacts/experiments/E_JEPAX_BQ_B1_RESCORE_BIO_2026-12-13.json` (commit `3b04d81d`); recorded in `results/jepa_biolm_b1_external_20261213_facts.md` |
| BioLM start checkpoint score | 85.48 (mean of 5 seeds) | HiveMind re-score of `jepa_bio_v2_7b_p0.pt`, same 8 tasks |

## 12. Added on 2026-12-26 (Loops 17--21, `JEPA-Gene`, and live memory totals)

| Number | Value | Source |
|---|---|---|
| Live AureliaDB totals (2026-12-26) | 360 experiments, 2,575 edges | `aureliadb/data/manifest.json` (`graph`) |
| Live OncoGraph totals (2026-12-26) | 569 concepts, 99 cohorts, 76 claims, 65 external results, 1,577 edges (0 errors) | `python3 -I -B ontology/oncograph.py validate` + `leak-check` |
| Live Lean 4 inventory (2026-12-26) | 23 `.lean` files, 376 theorem declarations, 0 `sorry` (4 Dec-2026 drafts uncompiled on CPU VM, incl. 15 theorems in `lean/JepaGeneInvariants.lean`) | `python3 -I -B sim/jepa_leanlm_bridge.py --inventory` |
| Live NBI frozen bench registry | 49 slots, 46 SHA-256 digests verified, 26/26 firewall checks (`F1`--`F7` + `F3b`) | `protocol/NBI-BENCH-REGISTRY.psv`, `sim/nbi_architecture.py --audit --with-all` |
| Loop 17--19 highlights (`GSE341672`, `GSE325315`, `GSE350364`) | `TLS_CXCL13_6` TNBC→CAR-T plasma AUC `0.714`; cfRNA depth NR>R AUC `0.697`; pure epithelial `MHCI_APM_6` rises in `14/15` vaccine+pembro patients (`+0.616`, GPL24676 DiD `+0.763`; `468,930` QC cells) | `ontology/data/concepts.psv`, `ontology/data/edges.psv`, Loops 17--19 facts files on `main` |
| Loop 20 (`GSE324850` SCLC tarlatamab) | `46` DFCI patients (`177` draws + `10` healthy), baseline APEX `DLL3` vs Day-15 TFx clearance `r_part = +0.480`, AUC `0.839` vs `0.652`, `MIXED 6/10` | `results/sclc_tarlatamab_cfepigenome_20261225_facts.md`, `ontology/data/external_results.psv` |
| Loop 21 (`GSE330106` 4-HDACi, open `PR #539`) | `144` libraries, `NOT_CONFIRMED_SCIENTIFIC 0/8`, `H10` QC confirmed | `PR #539` (`improve/loop21-hdaci-zabadinostat-immune-tumor-2026-12-25`, unmerged) |
| `JEPA-DNA` reference metrics & hardware (`arXiv:2602.17162v4`) | `meQTL +6.77%`, Promoters `0.937`, TF binding `0.849`, ClinVar/BRCA1 zero-shot `0.527`; full continual pretraining `49.4--71.8 GiB`, frozen inference `1.00x` (`< 500 MiB` FP16) | Larey et al. `arXiv:2602.17162v4` Tables 1, 3, 4 (`ext:larey2026jepadna`); `docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md` |
| `JEPA-Gene` CPU scaffold & `NBI-DNA-1` gate | `12/12` self-tests (`sim/jepa_gene_scaffold.py`), primary `chr20--22` gate `delta_AUROC >= +0.030` vs plain `GC/CpG/k-mer` | `protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`, `sim/jepa_gene_scaffold.py` |


