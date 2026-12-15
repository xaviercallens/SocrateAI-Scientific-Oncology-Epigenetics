# Draft messages for external dialogue: Loops 1–4 replayed articles and independent oncology/bioinformatics peer review (EN and FR)

*Written 2026-12-15 by a language model (Antigravity / Gemini). Not human-checked. **Drafts: nothing has been sent.** The owner reads, edits, verifies every number against the linked facts files, and signs each message; the owner also chooses the sender name, affiliation and reply address (none is written here). Research only: nothing in these messages is medical advice or a claim about patients.*

*Rédigé le 2026-12-15 par un modèle de langage (Antigravity / Gemini). Non relu par un humain. **Brouillons : rien n'a été envoyé.** Le responsable relit, modifie, vérifie chaque chiffre dans les fichiers de faits liés et signe chaque message ; il choisit aussi le nom, l'affiliation et l'adresse de réponse (aucune n'est écrite ici). Recherche uniquement : aucun de ces messages n'est un conseil médical ni une affirmation sur des patients.*

Companion to [OUTREACH-REPLAY-MESSAGES-2026-12.md](OUTREACH-REPLAY-MESSAGES-2026-12.md) (which covers the first five replays, PRs `#467`–`#471`). This document adds:
1. Targeted bilingual (EN / FR) feedback drafts to the corresponding teams of **Improvement Loops 1–4** (PR `#485`).
2. Targeted bilingual (EN / FR) **external peer-review invitations** for independent clinical/translational oncologists, immuno-oncologists, and computational cancer biologists / reproducibility specialists.

## Rules for sending (for the owner)
1. Send only after reading the corresponding `results/*_facts.md` file. Numbers below are copied from those files and were not recomputed by a second human reader.
2. State plainly: a result labelled `NOT CONFIRMED` or `REFUTED` in our replay is **not** a blanket refutation of the authors' laboratory or clinical work; it reflects only what reproduces from the publicly deposited matrix under a pre-registered rule written before reading the contrast.
3. Contact the corresponding teams through the institutional correspondence channel printed on the journal/PMC article page (no email address is stored in this repository).
4. Share public links only (rules, frozen scripts, facts files, AureliaDB/OncoGraph records); ask for methodological corrections first.

## Common disclosure & offer (same framing as `OUTREACH-REPLAY-MESSAGES-2026-12.md`)

**EN.** We are a small independent research group in France. For every replay and cross-cohort test, we write and commit the decision rule and analysis script *before* inspecting contrast values, validate parsing and null calibration on control-only data, test against both sample/patient permutations and 2,000 expression-matched random gene panels, and record failures alongside successes in a public experiment database (`AureliaDB`) and anti-leakage ontology (`OncoGraph`). Much of the scripting and drafting is performed by language models under human direction and has had limited human review, so we are asking for your corrections and critique rather than endorsement. No co-authorship, exclusivity, or clinical claim is implied.

**FR.** Nous sommes un petit groupe de recherche indépendant en France. Pour chaque rejeu et test inter-cohortes, nous écrivons et horodatons la règle de décision et le script d'analyse *avant* de lire les contrastes, nous vérifions le parsing et la calibration du nul sur les témoins seuls, nous testons à la fois contre des permutations d'échantillons/patients et contre 2 000 panels aléatoires appariés sur l'expression, et nous consignons les échecs au même titre que les réussites dans une base publique (`AureliaDB`) et une ontologie anti-fuite (`OncoGraph`). Une grande partie du code et de la rédaction est produite par des modèles de langage sous direction humaine et encore peu relue par des humains : nous cherchons vos corrections et critiques plutôt qu'une approbation. Aucune co-signature, exclusivité ni portée clinique n'est impliquée.

---

# Part I — Targeted drafts to authors of Loops 1–4 (PR `#485`)

## 1. Qian et al., *Clinical and Translational Medicine* 2026 (Loop 1: BRD9 dual MYC/STAT1 programs in CRC)
- **Article**: Qian et al., *Clin Transl Med* (Dec 2026), "BRD9 coordinates tumour-intrinsic proliferation and immune evasion through MYC- and STAT1-dependent transcriptional programs and promotes immunotherapy resistance in colorectal cancer." **PMID `43159214`** | **`PMC13850867`** | **DOI `10.1002/ctm2.70944`**.
- **Corresponding team as printed**: Zheyu Yang & Maocai Luo (Department of General Surgery, Ruijin Hospital, Shanghai Jiao Tong University School of Medicine); Wei Cai (Department of General Surgery, Xinhua Hospital, Shanghai Jiao Tong University School of Medicine).
- **Our files**: `protocol/BRD9-CRC-DUAL-AXIS-REPLAY-PREREG.md`, `sim/brd9_crc_dual_axis_replay.py`, `results/brd9_crc_dual_axis_replay_20261214_facts.md`.

**EN — Subject:** Pre-registered replay of GSE324386 (BRD9-KO in MC38): KO specificity confirmed via Cdk4/Cdkn1b; two questions on basal vs IFN-γ RNA-seq

Dear Prof. Yang, Prof. Luo, Prof. Cai, and colleagues,

We read your *Clinical and Translational Medicine* study on BRD9 in colorectal cancer with great interest and performed a pre-registered replay limited strictly to the deposited MC38 bulk RNA-seq matrix (`GSE324386`: 4 *Brd9*-KO vs 18 WT, plus 4 *Limch1*-KO and 3 *Rad51d*-KO batch-matched controls). We did not replay your protein, ChIP, IFN-γ stimulation, FHD-609 PROTAC, or in vivo experiments.

[common disclosure]

What reproduced in `GSE324386`:
- *Brd9* knockdown is clearly confirmed (`log2FC -1.0504`, exact permutation `p = 0.000137`).
- Knockout specificity over batch-matched *Limch1*-KO and *Rad51d*-KO is confirmed (`9`-gene directional composite `+0.2057` vs `-0.0091` and `-0.0273`, exact `p = 0.0143` and `0.0286`), driven strongly by *Cdk4* downregulation (`-0.7121`, 9-gene BH `q = 0.00685`) and *Cdkn1b* upregulation (`+0.8512`, Welch `p = 0.0214`).

What did not confirm in the deposited basal matrix:
- Under our pre-registered dual-null test (sample permutation + 2,000 expression-matched random panels), the full MYC/cell-cycle composite (`+0.2728`, panel `p = 0.134`), the STAT1/IRF1/PD-L1 composite (`+0.0715`, perm `p = 0.287`, panel `p = 0.411`), and *Jak1/Jak2* stability (*Jak2* rose `+0.8017`, Welch `p = 0.00142`) did not meet our thresholds; in particular, *Myc* (`+0.224`) and *Cd274* (`+0.245`) did not decrease in basal MC38 RNA-seq.

Two questions:
1. Were the *STAT1*/*IRF1*/*PD-L1* transcriptional effects reported in the paper primarily measured under IFN-γ stimulation or in a human CRC line rather than in the basal MC38 samples deposited under `GSE324386`?
2. Would you be willing to share the exact DEG pipeline or IFN-γ-stimulated RNA-seq count matrix so we can re-run our script on the matching condition?

With thanks for making `GSE324386` public,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu pré-enregistré de GSE324386 (BRD9-KO dans MC38) : spécificité KO confirmée via Cdk4/Cdkn1b ; deux questions sur le RNA-seq basal vs IFN-γ

Chers Professeurs Yang, Luo, Cai et collègues,

Nous avons lu avec grand intérêt votre étude dans *Clinical and Translational Medicine* sur BRD9 dans le cancer colorectal, et réalisé un rejeu pré-enregistré limité strictement à la matrice RNA-seq publique MC38 (`GSE324386` : 4 *Brd9*-KO vs 18 WT, plus 4 *Limch1*-KO et 3 *Rad51d*-KO du même lot). Nous n'avons pas rejoué vos expériences protéiques, ChIP, de stimulation IFN-γ, de PROTAC FHD-609 ni in vivo.

[paragraphe commun]

Ce qui se reproduit dans `GSE324386` :
- La baisse de *Brd9* est nettement confirmée (`log2FC -1,0504`, `p` exact de permutation `0,000137`).
- La spécificité du KO par rapport aux contrôles *Limch1*-KO et *Rad51d*-KO est confirmée (composite 9 gènes `+0,2057` vs `-0,0091` et `-0,0273`, `p` exact `0,0143` et `0,0286`), portée par la baisse de *Cdk4* (`-0,7121`, `q = 0,00685`) et la hausse de *Cdkn1b* (`+0,8512`, Welch `p = 0,0214`).

Ce qui ne se confirme pas dans la matrice basale déposée :
- Sous notre double contrôle nul (permutations + 2 000 panels aléatoires appariés), le composite MYC/cycle cellulaire (`+0,2728`, `p` panel `0,134`), l'axe STAT1/IRF1/PD-L1 (`+0,0715`, `p` perm `0,287`) et la stabilité de *Jak1/Jak2* (*Jak2* augmente de `+0,8017`, `p = 0,00142`) ne franchissent pas nos seuils ; *Myc* (`+0,224`) et *Cd274* (`+0,245`) ne diminuent pas dans les échantillons basaux MC38.

Deux questions :
1. Les baisses transcriptionnelles *STAT1*/*IRF1*/*PD-L1* proviennent-elles principalement de conditions stimulées à l'IFN-γ ou de lignées humaines plutôt que des échantillons basaux MC38 déposés dans `GSE324386` ?
2. Pourriez-vous partager les paramètres exacts de votre analyse DEG ou la matrice RNA-seq sous IFN-γ afin que nous relancions notre script sur la condition correspondante ?

Avec nos remerciements pour le partage public de `GSE324386`,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## 2. Lusky et al., *Translational Lung Cancer Research* 2026 (Loop 2: Longitudinal blood transcriptomics under ICB in NSCLC)
- **Article**: Lusky F et al., *Transl Lung Cancer Res* 2026;15(11):347 (Nov 25, 2026), "Blood gene expression under immunotherapy as potential biomarker for immune checkpoint blockade in non-small cell lung cancer." **PMID `43141254`** | **`PMC13834787`** | **DOI `10.21037/tlcr-2026-1065`**.
- **Corresponding team as printed**: Petros Christopoulos, MD, PhD (Department of Thoracic Oncology, Thoraxklinik & NCT Heidelberg / TLRC-H / DKFZ, Heidelberg, Germany).
- **Our files**: `protocol/NSCLC-BLOOD-ICB-REPLAY-PREREG.md`, `sim/nsclc_blood_icb_replay.py`, `results/nsclc_blood_icb_replay_20261214_facts.md`.

**EN — Subject:** Pre-registered replay of GSE305086 (NSCLC blood ICB microarrays): baseline & 1LIO surge confirmed; two technical questions on CHTIO and Table 3

Dear Prof. Christopoulos and colleagues,

We read your *Translational Lung Cancer Research* study on longitudinal peripheral-blood transcriptomics under immunotherapy in NSCLC and replayed the publicly deposited microarray matrix (`GSE305086`, 173 human Affymetrix HG-U133 Plus 2.0 samples: 76 paired patients across `1LIO`, `CHTIO`, and `2LIO` plus 21 controls). We did not replay qPCR, lymphocyte-normalized expression, or PFS/OS/LTR analyses (not in the GEO file).

[common disclosure]

What reproduced strongly in `GSE305086`:
- **Baseline immune depression (R1)**: strongly confirmed across the 10 mapped immunological genes (`composite +0.5996`, permutation `p = 0.000500`, matched random panels `p = 0.000500`; e.g., `CD247 -1.45`, `PRF1 -1.42`, `GATA3 -1.08`, `GZMB -1.08`, `FASLG -0.67`).
- **Baseline global upregulation asymmetry (R2)**: confirmed (`19,867 / 26,451` complete probes at BH `FDR < 0.10`, `62.44%` upregulated, perm `p = 0.0099`).
- **1LIO monotherapy 4C-vs-BL surge (R3a)**: confirmed (`10/10` genes increased, composite `+0.2498`, paired sign-flip `p = 0.000500`, matched panels `p = 0.003998`; `PRF1 +0.606`, `CD247 +0.537`, `FASLG +0.419`).

Two points where our replay differed (plus one file-format note):
- Under **CHTIO** (R3b), `7/10` mapped genes *increased* at 4C vs BL in the microarray matrix (`BL - 4C = -0.0862`, paired `p = 0.960`), opposite to the qPCR/text summary.
- For **Table 3 longitudinal quiescence** (R5: reported `0/1/1` probes at `FDR < 0.10`), a paired Wilcoxon signed-rank test with BH `FDR < 0.10` across the `26,451` deposited probes yielded `11,136` (`1LIO`), `13,667` (`CHTIO`), and `14,287` (`2LIO`) probes — suggesting either a different longitudinal test (e.g. unpaired Mann-Whitney or fold-change filter) or an additional normalization step was applied for Table 3.
- Minor data-hygiene note: the final row (`217164_at`) of `GSE305086_Expression_matrix_final.csv.gz` is truncated (77 blank trailing cells), and `FOXP3` / `TBX21` are absent from the deposited 26,452-probe subset.

Three questions:
1. Was Table 3's `0/1/1` longitudinal `FDR < 0.10` count computed with an unpaired test or an additional fold-change cutoff on the full 54,675-probe array?
2. Does the CHTIO downregulation reflect lymphocyte-count normalization (`transcripts/lymphocyte`) rather than bulk microarray intensity?
3. Could the de-identified lymphocyte counts or response strata (`LTR`/`STR`) be shared for a pre-registered follow-up?

With thanks for depositing this longitudinal human cohort,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu pré-enregistré de GSE305086 (transcriptomique sanguine CPNPC sous immunothérapie) : baisse basale et hausse 1LIO confirmées ; questions sur CHTIO et la Table 3

Cher Professeur Christopoulos et collègues,

Nous avons lu votre étude dans *Translational Lung Cancer Research* sur l'expression génique sanguine longitudinale sous immunothérapie dans le CPNPC et rejoué la matrice microarray publique (`GSE305086`, 173 échantillons humains : 76 patients appariés `1LIO`, `CHTIO`, `2LIO` + 21 témoins). Nous n'avons pas rejoué la qPCR, les valeurs rapportées au compte lymphocytaire ni la survie (absentes du fichier GEO).

[paragraphe commun]

Ce qui se reproduit fortement dans `GSE305086` :
- **Dépression immunitaire basale (R1)** : nettement confirmée sur les 10 gènes mappés (`composite +0,5996`, `p` perm `0,000500`, `p` panels `0,000500` ; `CD247 -1,45`, `PRF1 -1,42`, `GATA3 -1,08`, `GZMB -1,08`, `FASLG -0,67`).
- **Asymétrie globale basale (R2)** : confirmée (`19 867 / 26 451` sondes à `FDR < 0,10`, `62,44 %` en hausse).
- **Hausse sous monothérapie 1LIO (4C vs BL, R3a)** : confirmée (`10/10` gènes en hausse, `+0,2498`, `p` apparié `0,000500`, `p` panels `0,003998`).

Deux divergences (et une note technique) :
- Sous **CHTIO** (R3b), `7/10` gènes *augmentent* à 4C vs BL dans la matrice microarray (`BL - 4C = -0,0862`, `p = 0,960`), à l'inverse du résumé qPCR.
- Pour la **Table 3** (`0/1/1` sondes longitudinales à `FDR < 0,10`), un test de Wilcoxon apparié + BH donne `11 136` (`1LIO`), `13 667` (`CHTIO`) et `14 287` (`2LIO`) sondes, suggérant un test différent (ex. non apparié ou filtre de fold-change).
- Note de fichier : la dernière ligne (`217164_at`) de `GSE305086_Expression_matrix_final.csv.gz` est tronquée (77 cellules vides), et `FOXP3`/`TBX21` ne figurent pas dans les 26 452 sondes déposées.

Trois questions :
1. Le décompte `0/1/1` de la Table 3 provient-il d'un test non apparié ou d'un seuil de fold-change supplémentaire sur la puce complète à 54 675 sondes ?
2. La baisse sous CHTIO reflète-t-elle surtout la normalisation par le compte lymphocytaire ?
3. Serait-il possible de partager la méthode exacte de la Table 3 ou les comptes lymphocytaires anonymisés pour un rejeu complémentaire ?

Avec nos remerciements pour ce partage public,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## 3. Mahmood, Szyf, Rabbani et al., *Translational Oncology* 2026 (Loop 3: MBD2 inhibitor KCC-07 vs siMbd2 in breast cancer)
- **Article**: Mahmood N, Arakelian A, Szyf M, Rabbani SA et al., *Transl Oncol* (Dec 2, 2026; 103137), "Pharmacological targeting of the epigenetic reader methyl-CpG-binding domain protein 2 with a small-molecule inhibitor, KCC-07, suppresses breast cancer growth in vitro and in vivo." **PMID `43125741`** | **`PMC13852938`** | **DOI `10.1016/j.tranon.2026.103137`**.
- **Corresponding team as printed**: Shafaat A. Rabbani, MD (Research Institute of the McGill University Health Centre, Montréal, QC, Canada; co-senior Moshe Szyf).
- **Our files**: `protocol/MBD2-KCC07-BREAST-REPLAY-PREREG.md`, `sim/mbd2_kcc07_breast_replay.py`, `results/mbd2_kcc07_breast_replay_20261214_facts.md`.

**EN — Subject:** Pre-registered replay of GSE317591 (KCC-07 vs siMbd2 in PyMT-R221A): 4 of 6 claims confirmed; two methodological questions

Dear Prof. Rabbani, Prof. Szyf, Dr. Mahmood, and colleagues,

We read your *Translational Oncology* study on pharmacological MBD2 inhibition with KCC-07 in breast cancer and performed a pre-registered replay of the deposited `PyMT-R221A` bulk RNA-seq matrix (`GSE317591`, 4 arms × 3 replicates: DMSO, KCC-07, Scramble, siMbd2). We did not replay your biochemical binding, in vitro proliferation, or syngeneic in vivo tumor growth experiments.

[common disclosure]

What reproduced strongly in `GSE317591`:
- **siMbd2 knockdown (R0)**: confirmed — *Mbd2* is rank **#1 genome-wide** (`log2FC -1.1446`, moderated `q = 0.00668`), and *Plau* drops (`-0.6489`, moderated `p = 0.00443`).
- **KCC-07 7-gene marker program (R2)**: confirmed (`7/7` direction-matched, composite `+0.9591`, 2,000 expression-matched random panels `p = 0.000500`, exact `C(6,3)` permutation floor `p = 0.0500`), led by *Postn* repression (`-2.759`, `q = 0.040`) and *Plk3* induction (`+1.143`).
- **Genome-wide divergence between KCC-07 and siMbd2 (R4a & R4b)**: both confirmed — continuous genome-wide correlation across `12,710` expressed genes is near zero (`Spearman rho = +0.0459`), and Fig. 5D's `5/5` directional pattern (*Xdh*, *Cnnm2*, *Mx2* concordant up; *Hook1*, *Mest* opposite) reproduces cleanly.

Where our conservative pipeline differed:
- Under `log2(CPM + 1)` moderated-t (`d0 = 4`, `n = 3 vs 3`), KCC-07's upregulation share (`41/57 = 71.93%`, binomial `p = 0.00126`) closely matches your reported `69.8%`, but total DEG count (`57`) fell below our pre-registered `200`-gene threshold (`R1 NOT CONFIRMED`), and siMbd2 showed `20` down vs `18` up (`R3 NOT CONFIRMED`) — very likely reflecting DESeq2/edgeR negative-binomial dispersion shrinkage vs our more conservative CPM moderated-t test.

Two questions:
1. Could you confirm the exact DEG package, dispersion settings, and FDR/log2FC cutoffs used for the `768/333` (KCC-07) and siMbd2 counts?
2. Given the very low continuous genome-wide correlation (`rho = +0.046`) between KCC-07 and siMbd2, do you have follow-up RNA-seq in an *Mbd2*-knockout background to separate on-target MBD2-dependent vs off-target KCC-07 transcriptional effects?

With thanks for making `GSE317591` clean and public,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu pré-enregistré de GSE317591 (KCC-07 vs siMbd2 dans PyMT-R221A) : 4 énoncés sur 6 confirmés ; deux questions méthodologiques

Chers Professeurs Rabbani, Szyf, Dr Mahmood et collègues,

Nous avons lu avec grand intérêt votre étude dans *Translational Oncology* sur l'inhibiteur de MBD2 KCC-07 dans le cancer du sein, et effectué un rejeu pré-enregistré de la matrice RNA-seq publique `PyMT-R221A` (`GSE317591`, 4 bras × 3 réplicats). Nous n'avons pas rejoué vos expériences biochimiques ni in vivo.

[paragraphe commun]

Ce qui se reproduit fortement dans `GSE317591` :
- **Knockdown siMbd2 (R0)** : confirmé — *Mbd2* est **rang #1 à l'échelle du génome** (`log2FC -1,1446`, `q = 0,00668`), et *Plau* baisse (`-0,6489`, `p = 0,00443`).
- **Programme marqueur KCC-07 à 7 gènes (R2)** : confirmé (`7/7` dans la bonne direction, composite `+0,9591`, panels aléatoires appariés `p = 0,000500`, `Postn -2,759` `q = 0,040`, `Plk3 +1,143`).
- **Divergence globale KCC-07 vs siMbd2 (R4a & R4b)** : confirmées — la corrélation continue sur `12 710` gènes est quasi nulle (`Spearman rho = +0,0459`), et le motif `5/5` de la Fig. 5D se reproduit exactement.

Où notre pipeline conservateur diffère :
- En `log2(CPM+1)` test-t modéré (`n = 3 vs 3`), la proportion de gènes induits par KCC-07 (`41/57 = 71,93 %`, `p = 0,00126`) rejoint vos `69,8 %`, mais le nombre total de DEG (`57`) reste sous notre seuil de `200` (`R1`), et siMbd2 donne `20` baisses vs `18` hausses (`R3`), probablement par différence de puissance entre DESeq2/edgeR et notre test CPM conservateur.

Deux questions :
1. Pourriez-vous confirmer le logiciel DEG exact et les seuils utilisés pour les décomptes KCC-07 (`768/333`) et siMbd2 ?
2. Compte tenu de la corrélation continue très faible (`rho = +0,046`) entre KCC-07 et siMbd2, prévoyez-vous un contrôle RNA-seq sur fond génétique *Mbd2*-KO pour distinguer effets on-target et off-target ?

Avec nos remerciements pour la qualité du dépôt `GSE317591`,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## 4. Requesens et al., *EMBO Molecular Medicine* 2026 (Loop 4: MHC-I loss, Wnt divergence, and cICB CD8+ surge in MMRd CRC)
- **Article**: Requesens M, Gneo L, Tomasevic T, Church DN, de Bruyn M et al., *EMBO Mol Med* (Dec 2026), "CD4+ T cell-licensed CD8+ T cells are required for immunotherapy response in MHC-I negative MMRd cancer." **PMID `42934339`** | **`PMC13845092`** | **DOI `10.1038/s44321-026-00538-x`**.
- **Corresponding team as printed**: David N. Church (Centre for Human Genetics, University of Oxford, UK) and Marco de Bruyn / Hans W. Nijman (University Medical Center Groningen, Netherlands).
- **Our files**: `protocol/MMRD-MHCI-CICB-CRC-REPLAY-PREREG.md`, `sim/mmrd_mhci_cicb_crc_replay.py`, `results/mmrd_mhci_cicb_crc_replay_20261214_facts.md`.

**EN — Subject:** Pre-registered replay of GSE330748 (MMRd Wnt divergence & cICB CD8+ surge in B2m-KO CT26) — plus independent 3-cohort human CRC transfer

Dear Prof. Church, Dr. de Bruyn, Dr. Requesens, and colleagues,

We read your *EMBO Molecular Medicine* study with great interest and performed a pre-registered replay of the bulk RNA-seq matrix (`GSE330748`: 20 GEMM normal/polyp samples + 8 CT26 *Mlh1*-KO *B2m*-KO cICB vs Isotype tumors). We did not replay IHC, spectral cytometry, in vivo depletion, or the SMARTseq2 dataset (`GSE333300`).

[common disclosure]

What reproduced strongly in `GSE330748`:
- ***Mlh1* deletion (R0)**: confirmed in normal intestine (`log2FC -0.7374`, exact `p = 0.0238`).
- **Selective MMRp canonical Wnt activation (R2a)**: strongly confirmed (`9/9` Wnt genes upregulated, composite `+2.3797`, exact `C(8,4)` `p = 0.0143`, 2,000 matched random panels `p = 0.000500`).
- **cICB cytotoxic CD8+ surge inside *B2m*-KO MHC-I-deficient CT26 tumors (R3a)**: strongly confirmed (`6/6` upregulated, composite `+2.3890`, exact `p = 0.0143`, matched panels `p = 0.000500`), preserving your exact hierarchy (`Cd8a +3.827`, `Cd8b1 +3.196` > `Cd4 +1.774`).

Where our replay was more conservative:
- Bulk MHC-I downregulation in GEMM MMRd polyps (`R1a`, `+0.283`, `p = 0.237`) did not clear bulk thresholds (likely stromal/immune dilution vs epithelial IHC), while MMRp MHC-I drop (`R1b`, `8/8` down, panel `p = 0.0040`, exact `p = 0.0571`) and mouse-paired MMRp-vs-MMRd Wnt (`R2b`, `+1.888`, panel `p = 0.000500`, exact `p = 0.0556` at `n = 4 vs 5` mice) sat just above exact `0.05` when collapsing two lesions per mouse into one mouse-level exchangeability unit.
- γδ-TCR genes (`R3b`) showed a modest `+0.372` shift (two-sided exact `p = 0.0286`), much smaller than `Cd4`/`Cd8` yet technically above strict zero equivalence.

As a direct follow-up (Loop 5), we carried your surviving 9-gene Wnt program and cytotoxic CD8+ effector program (combined with Loop 2's human ICB blood effectors) into **three independent European human CRC cohorts** (`GSE39582`, `GSE13294`, `GSE18088`; `n = 727` clean labeled primary tumors after excluding 19 normal mucosae). Both `WNT_9` (`H1`, 3/3) and `CYT_8` (`H2`, 3/3) transferred strongly across species, yielding zero-refit out-of-cohort AUROC `0.861–0.916` (`H4`, negative matched-random-panel null share; surviving proximal `0.848` and distal `0.807` colon stratification). Notably, in *untreated* human primary dMMR CRC (`H6`), bottom-quartile `B2M`-low tumors dropped near pMMR baseline in France `GSE39582` (`+0.077`, `p = 0.202`, vs `+0.450` overall dMMR) while staying elevated in `GSE13294` (`+0.310`), which fits your finding that `B2m`-deficient MMRd tumors need cICB + CD4+ licensing to ignite a consistent CD8+ surge.

Two questions:
1. In your GEMM polyp analysis, were multiple lesions from the same mouse (`MGWX171d`, `MGWX113a`) treated as independent samples or modeled with a mouse random effect?
2. Would you have any comments on our cross-species test of your Wnt/CD8/`B2M`-low findings in untreated human CRC (`results/cross_cohort_crc_wnt_cyt_transfer_20261215_facts.md`)?

With thanks for your clean public dataset,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu pré-enregistré de GSE330748 (divergence Wnt MMRd et poussée CD8+ sous cICB dans CT26 B2m-KO) — et transfert sur 3 cohortes humaines CCR

Chers Professeur Church, Dr de Bruyn, Dr Requesens et collègues,

Nous avons lu avec grand intérêt votre étude dans *EMBO Molecular Medicine* et effectué un rejeu pré-enregistré de la matrice RNA-seq publique (`GSE330748` : 20 échantillons GEMM + 8 tumeurs CT26 *Mlh1*-KO *B2m*-KO cICB vs Isotype). Nous n'avons pas rejoué l'IHC, la cytométrie, les déplétions in vivo ni le jeu SMARTseq2 (`GSE333300`).

[paragraphe commun]

Ce qui se reproduit fortement dans `GSE330748` :
- **Délétion *Mlh1* (R0)** : confirmée (`log2FC -0,7374`, `p` exact `0,0238`).
- **Activation Wnt canonique sélective dans les polypes MMRp (R2a)** : fortement confirmée (`9/9` gènes induits, composite `+2,3797`, `p` exact `0,0143`, panels appariés `p = 0,000500`).
- **Poussée cytotoxique CD8+ sous cICB dans les tumeurs CT26 *B2m*-KO (R3a)** : fortement confirmée (`6/6` gènes induits, `+2,3890`, `p` exact `0,0143`, panels `p = 0,000500`), avec votre hiérarchie exacte (`Cd8a +3,827`, `Cd8b1 +3,196` > `Cd4 +1,774`).

Nuances méthodologiques :
- La baisse MHC-I en bulk dans les polypes MMRd (`R1a`, `+0,283`, `p = 0,237`) ne ressort pas en bulk (dilution stromale probable), tandis que la baisse MHC-I MMRp (`R1b`, `8/8`, `p` exact `0,0571`) et le différentiel Wnt apparié par souris (`R2b`, `+1,888`, `p` exact `0,0556` sur `4 vs 5` souris) frôlent `0,05` en regroupant les deux lésions d'une même souris.
- En prolongement direct (Loop 5), nous avons transféré vos programmes Wnt (9 gènes) et cytotoxique CD8+ sur **trois cohortes humaines indépendantes de cancer colorectal** (`GSE39582`, `GSE13294`, `GSE18088`, `n = 727` tumeurs primaires) : `WNT_9`, `CYT_8` et le score sans réajustement (`AUROC 0,861–0,916`, part nulle négative) se confirment 3/3 (y compris en côlon proximal `0,848` et distal `0,807`). Fait marquant : dans les CCR dMMR humains *non traités*, les tumeurs du quartile bas de `B2M` retombent près du niveau pMMR dans la cohorte française `GSE39582` (`+0,077`, `p = 0,202`), ce qui s'accorde avec votre modèle où les tumeurs `B2m`-déficientes nécessitent la licence CD4+ sous cICB pour déclencher la poussée CD8+.

Deux questions :
1. Les lésions multiples issues d'une même souris (`MGWX171d`, `MGWX113a`) ont-elles été traitées comme indépendantes ou avec un effet aléatoire souris ?
2. Auriez-vous des remarques sur notre test inter-espèces de vos axes Wnt/CD8/`B2M`-bas dans le CCR humain (`results/cross_cohort_crc_wnt_cyt_transfer_20261215_facts.md`) ?

Avec nos remerciements pour la qualité de `GSE330748`,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

# Part II — External peer-review invitations (independent oncologists, immuno-oncologists & computational biologists)

*Target reviewer profiles identified from landmark open-science CRC, tumor-immunology, and AI-reproducibility publications (corresponding contact channels listed on the journal pages and in the owner's local contact sheet; nothing sent):*
1. **French translational CRC & CIT cohort leadership** — Pierre Laurent-Puig / Marisa et al., *PLoS Medicine* 2013 (`PMID:23700391`, `PMC3660251`, `GSE39582`, Ligue Nationale Contre le Cancer / Université Paris Cité).
2. **Tumor immunology & Immunoscore leadership (France)** — Franck Pagès & Jérôme Galon, *The Lancet* 2018 (`PMID:29754777`, INSERM Laboratory of Integrative Cancer Immunology, Paris).
3. **European Consensus Molecular Subtypes (CMS) CRC consortium** — Justin Guinney, Louis Vermeulen, Sabine Tejpar, *Nature Medicine* 2015 (`PMID:26457759`, `PMC4636487`, Sage Bionetworks / Amsterdam UMC / KU Leuven).
4. **Stage II colon cancer molecular profiling** — Jörn Gröne, *Int J Colorectal Dis* 2011 (`PMID:21465190`, `GSE18088`, Charité-Universitätsmedizin Berlin).
5. **AI transparency & computational oncology reproducibility** — Benjamin Haibe-Kains, *Nature* 2020 (`PMID:33057217`, `doi:10.1038/s41586-020-2766-y`, Princess Margaret Cancer Centre / UHN Toronto).

## Template A — Invitation to translational oncologists / immuno-oncologists (EN & FR)

**EN — Subject:** Request for critical methodological review: pre-registered public-data replays and cross-cohort CRC Wnt/CD8 transfer (open-science audit)

Dear Prof. [Last Name],

We are a small independent research group in France building an open, pre-registered audit pipeline for computational oncology and epigenetics. Over the past weeks, we have replayed nine recent oncology papers on their public datasets (`GEO`, `DepMap`, `cBioPortal`) using strict pre-registered decision rules, control-only null calibration, sample/patient permutations, and 2,000 expression-matched random gene panels — recording null and refuted outcomes alongside confirmed ones in a public experiment database (`AureliaDB`, 343 experiments) and an anti-leakage knowledge graph (`OncoGraph`).

Across our replays, one empirical finding keeps recurring: naive gene-panel tests show 12–38% false-positive rates on control-only splits due to co-expression, and several published signatures lose transfer out-of-cohort (e.g. a 9-miRNA lung plasma signature falling from AUC 0.78/0.75 within-cohort to 0.54 across centres). Conversely, taking only the signals that *survived* dual-null filtering across our 2026 replays — canonical Wnt activation (`WNT_9`, Requesens et al. *EMBO Mol Med* 2026) and cytotoxic T-cell effectors (`CYT_8`, Requesens 2026 + Lusky *TLCR* 2026) — we ran a pre-registered zero-refit cross-cohort transfer test across three independent European human CRC cohorts (`GSE39582`, `GSE13294`, `GSE18088`, `n = 727` primary tumors):
- **Confirmed (3/3)**: `WNT_9` (`+0.57`, `+0.96`, `+0.49`), `CYT_8` (`+0.45`, `+0.87`, `+0.41`), and zero-refit `S_cross` / frozen L2 logistic transfer achieved **AUROC `0.861–0.916`** (negative matched-random-panel null share; persists in both proximal `0.848` and distal `0.807` colon).
- **Not confirmed (boundaries)**: continuous Wnt–CD8 antagonism was non-negative inside pMMR/MSS (`+0.052`/`+0.301`), Loop 1's `BRD9 → CDK4/CDKN1B` knockout axis did not transfer to bulk human co-expression (`0/3`), and untreated `B2M`-low dMMR tumors lost their cytotoxic elevation in `GSE39582` (`+0.077`, `p = 0.202`).

Because much of our code and drafting is assisted by language models and still has very little human oncology review, we would be grateful for **15–20 minutes of critical feedback** (or a pointer to a senior postdoc/biostatistician in your group) on three points:
1. Are our pre-registered biological contrasts and negative controls clinically/biologically sensible, or are we missing key confounders (e.g., tumor purity, stage, stromal fraction, or CMS subtype)?
2. Does an auditable register of negative and mixed oncology replays (`AureliaDB` + `OncoGraph`) address a real bottleneck for translational teams?
3. Which open oncology dataset or controversial biomarker claim would be most valuable to subject to this pre-registered replay discipline next?

Everything is public (rules, SHA-256-pinned data manifests, scripts, and honest failure logs), and no co-authorship or clinical claim is implied.

With sincere respect for your work,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Demande de regard critique méthodologique : rejeux pré-enregistrés en oncologie et transfert inter-cohortes Wnt/CD8 dans le cancer colorectal

Cher Professeur [Nom],

Nous sommes un petit groupe indépendant en France qui développe une chaîne ouverte d'audit pré-enregistré en oncologie computationnelle et épigénétique. Nous avons récemment rejoué neuf articles d'oncologie sur leurs données publiques (`GEO`, `DepMap`, `cBioPortal`) avec règles de décision figées avant lecture des contrastes, calibration du nul sur témoins seuls, permutations et 2 000 panels aléatoires appariés — en publiant les résultats négatifs et réfutés au même titre que les positifs dans une base publique (`AureliaDB`, 343 expériences) et un graphe ontologique anti-fuite (`OncoGraph`).

Un constat revient systématiquement : les tests naïfs sur panels de gènes co-exprimés présentent 12 à 38 % de faux positifs sur témoins seuls, et certaines signatures publiées chutent hors cohorte (ex. une signature plasmatique de 9 microARN passant de 0,78/0,75 intra-cohorte à AUC 0,54 inter-centres). À l'inverse, en ne retenant que les signaux ayant *survécu* au double contrôle nul dans nos rejeux 2026 (programme Wnt canonique de Requesens *EMBO Mol Med* 2026 et effecteurs cytotoxiques CD8+ convergents de Requesens 2026 + Lusky *TLCR* 2026), nous avons lancé un test pré-enregistré de transfert sans réajustement sur trois cohortes européennes indépendantes de cancer colorectal (`GSE39582`, `GSE13294`, `GSE18088`, `n = 727` tumeurs primaires) :
- **Confirmés (3/3)** : `WNT_9`, `CYT_8` et le transfert sans réajustement atteignent une **AUROC de `0,861 à 0,916`** (part nulle aléatoire négative ; persistant séparément en côlon proximal `0,848` et distal `0,807`).
- **Non confirmés (limites)** : l'antagonisme continu Wnt–CD8 disparaît au sein des pMMR/MSS (`+0,052`/`+0,301`), l'axe `BRD9 → CDK4/CDKN1B` (Loop 1) ne se transfère pas en co-expression humaine bulk (`0/3`), et les dMMR humains non traités du quartile bas de `B2M` perdent l'élévation cytotoxique dans `GSE39582` (`+0,077`).

Une grande partie de l'implémentation étant assistée par des modèles de langage et encore peu relue par des oncologues humains, nous serions très reconnaissants de **15 à 20 minutes de regard critique** (ou d'une mise en relation avec un chercheur/biostatisticien de votre équipe) sur trois points :
1. Nos contrastes biologiques et contrôles négatifs sont-ils pertinents en oncologie translationnelle, ou manquons-nous des facteurs de confusion majeurs (pureté tumorale, stade, fraction stromale, sous-types CMS) ?
2. Un registre auditable des échecs et résultats mitigés (`AureliaDB` + `OncoGraph`) répond-il à un vrai besoin pour les équipes translationnelles ?
3. Quelle cohorte publique ou signature controversée mériterait en priorité un tel rejeu pré-enregistré ?

Tout est public (règles, scripts, empreintes SHA-256 et journaux d'échecs), sans aucune prétention clinique ni attente de co-signature.

Avec toute notre considération pour vos travaux,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

## Template B — Invitation to computational oncology / AI-reproducibility specialists (EN)

**EN — Subject:** Critique requested: pre-registered LLM-assisted oncology replays, matched-random-panel null shares, and an anti-leakage ontology (`OncoGraph` / `AureliaDB`)

Dear Prof. [Last Name],

Following your work on transparency and reproducibility in computational oncology and AI, we are reaching out to ask for blunt methodological critique of an open-science benchmark and audit workflow we have been building in France.

Our core experiment is simple: can a small team using LLM-assisted analysis enforce *stricter* statistical hygiene than standard exploratory pipelines by making every step mechanically auditable?
- **Pre-registration before contrast inspection**: decision rule, SHA-256 data pins, and self-tested script are committed before running on real labels.
- **Control-only calibration (`IM-01`/`IM-02`)**: before fixing thresholds, we run planted-signal power and null-ceiling checks on normal/control samples only — which repeatedly caught `12–38%` false-positive inflation in matched-random-panel-only tests and forced dual-null conjunction (sample permutation AND 2,000 expression-matched panels).
- **Anti-leakage graph (`OncoGraph`) + negative-result memory (`AureliaDB`)**: 343 experiments (`200 NULL`, `30 FALSIFIED`, `31 MIXED`, `13 POSITIVE`) with automated checks flagging shared populations, internal hold-outs masquerading as external validation, and duplicate evaluation samples.
- **Cross-cohort synthesis (`Loop 5`)**: rather than auditing papers in isolation, we tested whether signals surviving dual-null replay across 2026 papers generalize *with zero refitting* across three independent human CRC cohorts (`GSE39582`, `GSE13294`, `GSE18088`, `n = 727`) against 2,000 matched random gene panels — achieving zero-refit AUROC `0.861–0.916` with negative matched-null share (`-16.6%` to `-3.5%`) on the cross-species Wnt/CD8 axis while cleanly refuting/bounding three secondary hypotheses (`H3`, `H5`, `H6`).

We would deeply value your candid critique on where our statistical controls, benchmark design, or ontology leakage checks still have blind spots — and whether any part of this framework could be useful to the broader reproducibility community.

With thanks for your leadership in reproducible cancer research,
[name, affiliation, reply address — to be set by the owner]
