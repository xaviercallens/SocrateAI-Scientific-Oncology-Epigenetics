# Vision paper: each number and the file it comes from

*Written 2026-12-13 by a language model (Claude). Not human-checked. Research only: no clinical claim, no medical advice.*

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
| -0.0358, [-0.0488, -0.0219], weight 0.2, validation weight 0 | iPSC, three contexts | `results/cellgemma_ipsc_ctx3_20261212_result.json`, `..._facts.md` |
| -0.0006, [-0.0021, +0.0009] | CD4+, length guard minus no guard | `results/guard_replay_20261213_facts.md` |
| 392 genes, 76,636 pairs | latent probe size | `results/cellgemma_latent_probe_20261213_facts.md` |
| +0.0458, [+0.0316, +0.0641], p = 0.001 | latent probe, last layer | `results/cellgemma_latent_probe_20261213_result.json` (`layers.last`) |
| -0.0043 (figure 2 only) | latent probe, middle layer | same (`layers.middle`) |
| 0.0003 | random vectors | same (`baselines.random_vectors`) |
| 0.0937 | text baseline (hashed character 3-grams) | same (`baselines.text_hashed_3gram`) |
| 0.07 to 0.27, 0.88, 0.74, 0.72 | power in the topology simulation | `README.md` (section I); `paper/en/body_en.tex` |
| 30 genes, three lines removed | D234 design | `results/d234_colorectal_replication_20261212_result.json` (`panel_genes`, `selected_orc_edges_half_a`) |
| +0.343, [+0.227, +0.442], 1,015 patients | D234, SYSUCC | `results/d234_colorectal_replication_20261212_result.json`, `..._facts.md` |
| +0.034, [+0.004, +0.118], 534 patients | D234, TCGA colorectal | same |
| 200 random panels; p = 0.015; p = 0.060 | D234 P1 against matched random panels | `results/d234_p1_panel_null_20261212_result.json`, `..._facts.md` |
| 0.000, [0.000, 0.000], 965 patients, p = 0.70 | D234, breast | `results/d234_p1_third_cancer_20261213_result.json` (`matched_null.empirical_p_one_sided` 0.697), `..._facts.md` |
| 0.9574, 1.0372 | exact thresholds of the switch | `results/threshold_log.txt` |
| two end states at 1.03, 1.00, 0.97; one at 0.95 and at ten lower values | solver | `results/switch_dynamics_20261212_log.txt` |
| 10^-8, 10^-10 | tolerances of the solver limitation and of the interpolated run | `results/switch_dynamics_20261212_log.txt`, `results/switch_dynamics_20261212b_log.txt` |
| 10,655 fitted, 4,675 held out | OrgaGemma split | `results/orgagemma_v4_subtype_20261208_facts.md` |
| +0.042, [+0.035, +0.049], goal +0.01 | OrgaGemma v4 | `results/orgagemma_v4_subtype_20261208.json`, `..._facts.md` |
| +0.029, [+0.020, +0.039] | OrgaGemma v5 | `results/orgagemma_v5_holdout_d235_20261210_result.json`, `..._facts.md` |
| 65 genes, +0.0055, [-0.0039, +0.0150] | curated genes minus instability alone | same |
| 0.57 | within-primary AUROC of v5 (0.5710) | same |
| 0.5 | AUROC of chance | definition |

## 3. Two earlier replays (section 5.1)

| Number in the paper | What it is | Source file |
|---|---|---|
| five genes, +1.50 and +1.28, p = 0.0001 | autophagy-related panel, E. faecalis against E. coli | `results/mait_enterococcus_replay_20261212_facts.md` |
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

## 8. References

All DOIs of the reference list were resolved at Crossref on 2026-12-13 (title, first author, journal, volume and pages compared). The PMIDs of the seven replayed articles are those recorded in the facts files; they were not re-opened in PubMed for this paper.

## 9. Not sourced, or weaker than the rest

- The sentence "the launcher refuses to run a script whose hash differs" paraphrases the facts files ("frozen copy checked by the launcher"); the launcher code was not re-read for this paper.
- The reference to the authors of the first replayed article stating that their data allow no conclusion on a therapeutic benefit is taken from `docs/JOURNAL-SOCRATE-2026-12.md`, not from a re-reading of the article.
- GUDHI is not cited: no result quoted in the paper depends on it.
- The paper names the public repository without its account prefix, and prints no personal name and no address.
