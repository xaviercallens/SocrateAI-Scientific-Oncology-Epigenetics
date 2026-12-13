# Draft messages to the research teams of five replayed articles (EN and FR)

*Written 2026-12-13 by a language model (Claude). Not human-checked. **Drafts: nothing has been sent.** The owner reads, edits and signs each message; the owner also chooses the sender name, affiliation and reply address (none is written here). Research only: nothing in these messages is medical advice or a claim about patients.*

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. **Brouillons : rien n'a été envoyé.** Le responsable relit, modifie et signe chaque message ; il choisit aussi le nom, l'affiliation et l'adresse de réponse (aucune n'est écrite ici). Recherche uniquement : aucun de ces messages n'est un conseil médical ni une affirmation sur des patients.*

Sources of every number below: the facts files on `main` listed at the end. Pull requests `#467` to `#471` hold the rules, scripts and results.

## Rules for sending (for the owner)
1. Send only after reading the facts file of that article. Numbers below come from them but were not recomputed by a second reader.
2. Say plainly: a result "not confirmed" in our replay is **not** a refutation of the authors' work; our replay used their public data and a rule we wrote before the run, and it differs from theirs in the ways listed in each message.
3. Contact the corresponding team through the channel printed in the article (journal page). No address is stored in this repository.
4. Offer the data, scripts and rule files; ask for corrections first. Do not attach anything that is not public.

## The common paragraph (same in every message)

**EN.** We are a small independent laboratory in France. We work with a simple discipline: the decision rule is written and time-stamped before the result is read; the analysis script is fixed by its hash; it is run once; the result is compared with chance (matched random panels), with a wrong object and with a model-free baseline; and failures are published like successes. Everything is public: the rules, scripts and results, a frozen benchmark, formally checked (Lean 4) modules for an epigenetic-switch model, and a database of all our experiments, including the failed ones. Much of the writing and analysis is done by language models under our direction and has had little human review, so we want your corrections more than your approval.

**FR.** Nous sommes un petit laboratoire indépendant en France. Notre discipline est simple : la règle de décision est écrite et horodatée avant de lire le résultat ; le script d'analyse est figé par son empreinte ; il est lancé une fois ; le résultat est comparé au hasard (panels aléatoires appariés), à un mauvais objet et à une base sans modèle ; les échecs sont publiés comme les réussites. Tout est public : règles, scripts et résultats, un banc de test figé, des modules vérifiés formellement (Lean 4) sur un modèle d'interrupteur épigénétique, et une base de toutes nos expériences, échecs compris. Une grande partie de l'écriture et de l'analyse est faite par des modèles de langage sous notre direction et peu relue par des humains : nous attendons vos corrections plus que votre approbation.

## The common offer (same in every message)

**EN.**
- *Method:* our pre-registered replay protocol and its scripts, reusable on your own data (including data that cannot leave your institution: we send the script, you run it).
- *Tooling:* matched-random-panel and permutation controls, power checks with a planted signal, an experiment database that records failures, and machine-checked statements in Lean 4.
- *Expertise:* topology and geometry of mutation graphs, small-effect statistics, and checking claims made by neural models against simple baselines.
- *Ask:* corrections to what we did; the missing detail you hold (listed per message); and, if you are interested, an independent replication of our own results. No co-authorship or exclusivity is assumed.

**FR.**
- *Méthode :* notre protocole de rejeu pré-enregistré et ses scripts, réutilisables sur vos propres données (y compris celles qui ne peuvent pas quitter votre institution : nous envoyons le script, vous le lancez).
- *Outils :* contrôles par panels aléatoires appariés et par permutation, contrôles de puissance avec un signal planté, une base d'expériences qui consigne les échecs, et des énoncés vérifiés par machine en Lean 4.
- *Expertise :* topologie et géométrie des graphes de mutations, statistiques d'effets faibles, comparaison des affirmations de modèles neuronaux à des bases simples.
- *Demande :* des corrections à ce que nous avons fait ; le détail manquant que vous détenez (listé dans chaque message) ; et, si cela vous intéresse, une réplication indépendante de nos propres résultats. Aucune co-signature ni exclusivité n'est supposée.

---

## 1. Saito et al., npj Precision Oncology 2025;9:69 (USP8 and ARID1A-deficient ovarian clear cell carcinoma)
*Team as printed: Division of Cancer Therapeutics, National Cancer Center Research Institute, Tokyo; Department of Obstetrics and Gynecology, Jikei University School of Medicine.* PMID 40074856. Our files: `results/usp8_arid1a_drug_dependency_replay_20261213_facts.md` (PR `#467`).

**EN — Subject:** A public-data replay of the USP8 dependency in ARID1A-deficient lines: results and three questions

Dear colleagues,

We read your article on USP8 and ARID1A-deficient ovarian clear cell carcinoma with great interest. We replayed only the public-data part (the DepMap dependency analysis), with a rule written before we read any value. We did not test your laboratory experiments (DUB-IN-2, FGFR2 degradation, xenografts).

[common paragraph]

What we found, on DepMap 24Q4 (CRISPRGeneEffect, 15 ARID1A-damaged and 44 other ovarian lines):
- The USP8 dependency difference (deficient minus proficient) is +0.021 (permutation p 0.58), where your analysis reports a more negative value; USP8 ranks 11,511 of 17,205 genes.
- Of the four genes you name, ARID1B (-0.314) and EGLN1 (-0.313) reach -0.30 in our run; EEF1A1 could not be evaluated.
- Post hoc, not registered: in clear cell ovarian lines only (5 deficient vs 3 proficient) the USP8 index is -0.26, so our line selection may differ from yours.

This is not a refutation: your DepMap release, your definition of "ARID1A-deficient" and your line selection are not stated in the article, and with 15 deficient lines our power for a -0.3 effect is limited (about 83% for -0.4).

Three questions: (1) which DepMap release and which line list did you use? (2) how did you define ARID1A deficiency (any damaging mutation, loss of expression, other)? (3) would you share the line identifiers so we can rerun with your exact set?

[common offer]

With thanks for your work,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu sur données publiques de la dépendance à USP8 dans les lignées déficientes en ARID1A : résultats et trois questions

Chères et chers collègues,

Nous avons lu avec grand intérêt votre article sur USP8 et le carcinome ovarien à cellules claires déficient en ARID1A. Nous avons rejoué seulement la partie sur données publiques (l'analyse de dépendance DepMap), avec une règle écrite avant de lire la moindre valeur. Nous n'avons pas testé vos expériences de laboratoire (DUB-IN-2, dégradation de FGFR2, xénogreffes).

[paragraphe commun]

Ce que nous trouvons, sur DepMap 24Q4 (CRISPRGeneEffect, 15 lignées ovariennes avec ARID1A endommagé et 44 autres) :
- La différence de dépendance à USP8 (déficientes moins compétentes) vaut +0,021 (p de permutation 0,58), alors que votre analyse rapporte une valeur plus négative ; USP8 se classe 11 511e sur 17 205 gènes.
- Parmi les quatre gènes que vous citez, ARID1B (−0,314) et EGLN1 (−0,313) atteignent −0,30 dans notre run ; EEF1A1 n'a pas pu être évalué.
- A posteriori, non enregistré : dans les seules lignées ovariennes à cellules claires (5 déficientes contre 3 compétentes), l'indice USP8 vaut −0,26 ; notre sélection de lignées diffère donc peut-être de la vôtre.

Ce n'est pas une réfutation : votre version de DepMap, votre définition de « déficient en ARID1A » et votre sélection de lignées ne sont pas précisées dans l'article, et avec 15 lignées déficientes notre puissance pour un effet de −0,3 est limitée (environ 83 % pour −0,4).

Trois questions : (1) quelle version de DepMap et quelle liste de lignées avez-vous utilisées ? (2) comment avez-vous défini la déficience en ARID1A (toute mutation endommageante, perte d'expression, autre) ? (3) pouvez-vous partager les identifiants de lignées pour que nous relancions avec votre ensemble exact ?

[offre commune]

Avec nos remerciements,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## 2. Ye et al., Discover Oncology 2026;17:7 (DNA-repair gene and TP53 co-mutation, NSCLC immunotherapy)
*Team as printed: Department of Medical Oncology, The Sixth People's Hospital of Chengdu.* PMID 41489765. Our files: `results/cbioportal_outcome_ddr_tp53_replay_20261213_facts.md` (PR `#468`).

**EN — Subject:** Replay of your DDR/TP53 co-mutation analysis on the public MSK cohort: cohort reproduced, survival comparison different; one request

Dear colleagues,

We replayed your analysis of DNA-repair gene (DDR) and TP53 co-mutation in NSCLC patients treated with immunotherapy, on the public cBioPortal study `tmb_mskcc_2018` (350 NSCLC patients), with a rule written before the run.

[common paragraph]

What we found:
- The cohort description is reproduced (13 of 13 items): 350 patients, TP53 62.0%, KRAS 35.4%, EGFR 12.3% (yours 12.4%), median TMB 6.92. The effects of TMB (HR 0.971) and of PD-1/PD-L1 vs combination therapy (HR 2.44 vs your 2.47) are reproduced too.
- The DDR+/TP53+ vs DDR+/TP53- survival comparison goes the other way in our run: HR 0.88 (95% CI 0.58 to 1.33), log-rank p 0.54, against your p 0.034. A permutation control stratified by TMB gives p 0.185. Power at these sizes is about 0.65.
- Post hoc: the multivariable HR for the co-mutation (1.96) is similar for every genotype class with any mutation, which may reflect that the reference group (neither gene mutated) has the lowest TMB.

Our limits matter: we could not obtain your 276-gene repair list and used a 39-gene stand-in fixed beforehand, so our group sizes differ (106 vs 54 against your 119 vs 58). We also noticed that the TMB hazard ratio is given as 1.820 in one place and 0.956 in another of the article; we may have misread this and would be glad to be corrected.

One request: could you share the exact gene list and the sample or patient identifiers behind your four groups, so that we rerun with your definition?

[common offer]

With thanks for your work,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu de votre analyse de co-mutation DDR/TP53 sur la cohorte publique MSK : cohorte reproduite, comparaison de survie différente ; une demande

Chères et chers collègues,

Nous avons rejoué votre analyse de la co-mutation d'un gène de réparation de l'ADN (DDR) et de TP53 chez des patients atteints de CPNPC traités par immunothérapie, sur l'étude publique cBioPortal `tmb_mskcc_2018` (350 patients), avec une règle écrite avant le run.

[paragraphe commun]

Ce que nous trouvons :
- La description de la cohorte est reproduite (13 éléments sur 13) : 350 patients, TP53 62,0 %, KRAS 35,4 %, EGFR 12,3 % (vous : 12,4 %), TMB médian 6,92. Les effets du TMB (HR 0,971) et de PD-1/PD-L1 contre le traitement combiné (HR 2,44 contre 2,47 chez vous) sont aussi reproduits.
- La comparaison de survie DDR+/TP53+ contre DDR+/TP53− va dans l'autre sens dans notre run : HR 0,88 (IC 95 % 0,58 à 1,33), log-rank p 0,54, contre p 0,034 chez vous. Un contrôle par permutation stratifié sur le TMB donne p 0,185. La puissance à ces tailles est d'environ 0,65.
- A posteriori : le HR multivarié de la co-mutation (1,96) est similaire pour toute classe de génotype avec au moins une mutation, ce qui peut tenir à ce que le groupe de référence (aucun des deux gènes muté) a le TMB le plus bas.

Nos limites comptent : nous n'avons pas pu obtenir votre liste de 276 gènes de réparation et avons utilisé une liste de 39 gènes fixée à l'avance ; nos effectifs diffèrent donc (106 contre 54, face à vos 119 contre 58). Nous avons aussi remarqué que le rapport de risque du TMB est donné comme 1,820 à un endroit et 0,956 à un autre de l'article ; nous avons peut-être mal lu, et serions heureux d'être corrigés.

Une demande : pouvez-vous partager la liste exacte de gènes et les identifiants d'échantillons ou de patients derrière vos quatre groupes, afin que nous relancions avec votre définition ?

[offre commune]

Avec nos remerciements,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## 3. Zhao et al., Nature Communications 2026 (CX3CR1+ CD8+ T cells in oesophageal squamous cell carcinoma under neoadjuvant therapy)
*Team as printed: Zhihua Liu (corresponding), State Key Laboratory of Molecular Oncology, National Cancer Center / Cancer Hospital, Chinese Academy of Medical Sciences and Peking Union Medical College, Beijing; co-corresponding Yin Li, Department of Thoracic Surgery, same institution.* PMID 42768014. Our files: `results/tumour_microenvironment_escc_cx3cr1_replay_20261213_facts.md` (PR `#469`).

**EN — Subject:** Replay of the cell-abundance claims of your ESCC single-cell study from the public metadata: five of six hold, one question about TCR data

Dear colleagues,

We replayed six statements about how cell-type abundance changes after neoadjuvant chemotherapy plus an immune-checkpoint antibody in your oesophageal cancer study, using only the public per-cell metadata (GSE314906, 750,132 cells) and your own test (two-sided unpaired rank-sum, post vs pre, per response group, Benjamini-Hochberg over clusters), with a rule written before the run.

[common paragraph]

What we found: sample and patient counts match the article exactly. Five of six statements hold: the decrease of CD8_CXCL13 and CD8_TYMS in responders (adjusted p 0.0039 and 8e-6; not in non-responders), the stromal and immune shifts of Fig. 1d, the decrease of regulatory T cells and the increase of T_Mito (all more pronounced in responders), and the stability of the CD8_CX3CR1 cluster abundance. One near miss: of the three cytotoxic CD8 clusters reported up in responders, ANXA1 (adjusted p 0.0003) and CCL5 (0.030) pass and GZMK is at 0.076, just above our threshold. A label permutation within response group gives p between 0.0005 and 0.002 for the other claims.

What we could not test: the headline claim about CX3CR1+ cells rests on T-cell receptor clonotype data, which are not in the public metadata table; we also did not test mutations, viral RNA, immunofluorescence or the mouse and blood validations. Post hoc, a paired signed-rank test shows CCL5, regulatory T cells and T_Mito also change in non-responders, so "not in non-responders" is sensitive to the test chosen.

Two questions: (1) is the TCR clonotype table available, and could we replay the clonality statements on it? (2) was the GZMK comparison made on the same cell set as the public table?

[common offer]

With thanks for your work,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu des affirmations d'abondance cellulaire de votre étude monocellulaire du CESO à partir des métadonnées publiques : cinq sur six tiennent, une question sur les données TCR

Chères et chers collègues,

Nous avons rejoué six énoncés sur l'évolution de l'abondance des types cellulaires après chimiothérapie néoadjuvante et anticorps anti-point de contrôle dans votre étude du cancer de l'œsophage, en n'utilisant que les métadonnées publiques par cellule (GSE314906, 750 132 cellules) et votre propre test (somme des rangs bilatérale non appariée, après contre avant, par groupe de réponse, Benjamini-Hochberg sur les clusters), avec une règle écrite avant le run.

[paragraphe commun]

Ce que nous trouvons : les effectifs d'échantillons et de patients correspondent exactement à l'article. Cinq énoncés sur six tiennent : la baisse de CD8_CXCL13 et CD8_TYMS chez les répondeurs (p ajusté 0,0039 et 8e-6 ; pas chez les non-répondeurs), les changements stromaux et immunitaires de la fig. 1d, la baisse des lymphocytes T régulateurs et la hausse de T_Mito (tous plus marqués chez les répondeurs), et la stabilité de l'abondance du cluster CD8_CX3CR1. Un échec de peu : parmi les trois clusters CD8 cytotoxiques rapportés en hausse chez les répondeurs, ANXA1 (p ajusté 0,0003) et CCL5 (0,030) passent, et GZMK est à 0,076, juste au-dessus de notre seuil. Une permutation des étiquettes dans le groupe de réponse donne p entre 0,0005 et 0,002 pour les autres énoncés.

Ce que nous n'avons pas pu tester : l'affirmation phare sur les cellules CX3CR1+ repose sur des données de clonotypes du récepteur T, absentes de la table publique de métadonnées ; nous n'avons pas non plus testé les mutations, l'ARN viral, l'immunofluorescence ni les validations chez la souris et dans le sang. A posteriori, un test de rangs signés apparié montre que CCL5, les T régulateurs et T_Mito changent aussi chez les non-répondeurs : « pas chez les non-répondeurs » dépend donc du test choisi.

Deux questions : (1) la table des clonotypes TCR est-elle disponible, et pourrions-nous y rejouer les énoncés de clonalité ? (2) la comparaison de GZMK a-t-elle été faite sur le même ensemble de cellules que la table publique ?

[offre commune]

Avec nos remerciements,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## 4. Dama et al., Biomarker Research 2025;13:74 (plasma 9-microRNA signature for lung cancer early detection)
*Team as printed: Unit of Cancer Biomarkers, Fondazione IRCCS Casa Sollievo della Sofferenza, San Giovanni Rotondo, Italy; co-authors in Gdańsk, Würzburg and IRCCS San Raffaele.* PMID 40380218. Our files: `results/liquid_biopsy_mirna_lung_replay_20261213_facts.md` (PR `#470`).

**EN — Subject:** Replay of the 9-microRNA plasma signature on GEO GSE279209: your numbers reproduce; the cross-cohort reading raises one question

Dear colleagues,

We replayed your 9-microRNA plasma signature for lung cancer early detection on the public data GSE279209 (333 plasmas, the MUG and HUM screening cohorts), with a rule written before the run.

[common paragraph]

What we found: your numbers reproduce. The 9 coefficients match Table S12 to within 1e-4; the AUC is 0.778 in MUG (yours 0.78), 0.754 in HUM when the model is refit in HUM (yours 0.75), 0.761 and 0.692 at stage I, 0.710 against benign nodules, and optimism-adjusted values of 0.725 and 0.641. Re-selecting 9 of 49 microRNAs on the real labels returns exactly your 9.

One reading differs. If the signature is "stable in the two cohorts" in the sense of a model built in MUG and tested in HUM, we get an AUC of 0.539 (95% CI 0.39 to 0.67; permutation p 0.28), with the published coefficients as well. The 0.75 in Table S6 is, as we understand it, computed with the model refit in HUM, which is a different question. Post hoc: the 9 microRNAs separate MUG controls from HUM controls with an AUC of 0.84, so the signature carries centre information, and the direction of the case-minus-control difference agrees across centres for only 5 of 9. With 22 cancers in HUM the intervals are wide, and a modest transfer up to 0.67 is not excluded. We do not claim anything about clinical usefulness.

Two questions: (1) did you evaluate the MUG model in HUM, and if so, where is it reported? (2) GEO holds 333 of your 727 subjects: could the remaining data, or the centre-adjusted analysis, be shared?

[common offer]

With thanks for your work,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu de la signature plasmatique de 9 microARN sur GEO GSE279209 : vos chiffres se reproduisent ; la lecture inter-cohortes soulève une question

Chères et chers collègues,

Nous avons rejoué votre signature plasmatique de 9 microARN pour le dépistage précoce du cancer du poumon sur les données publiques GSE279209 (333 plasmas, cohortes de dépistage MUG et HUM), avec une règle écrite avant le run.

[paragraphe commun]

Ce que nous trouvons : vos chiffres se reproduisent. Les 9 coefficients correspondent à la table S12 à 1e-4 près ; l'AUC vaut 0,778 dans MUG (vous : 0,78), 0,754 dans HUM quand le modèle est réajusté dans HUM (vous : 0,75), 0,761 et 0,692 au stade I, 0,710 contre les nodules bénins, et 0,725 et 0,641 une fois corrigées de l'optimisme. Resélectionner 9 microARN sur 49 avec les vraies étiquettes redonne exactement vos 9.

Une lecture diffère. Si la signature est « stable dans les deux cohortes » au sens d'un modèle construit dans MUG et testé dans HUM, nous obtenons une AUC de 0,539 (IC 95 % 0,39 à 0,67 ; p de permutation 0,28), y compris avec les coefficients publiés. Les 0,75 de la table S6 sont, d'après notre compréhension, calculés avec le modèle réajusté dans HUM, ce qui est une autre question. A posteriori : les 9 microARN séparent les témoins de MUG de ceux de HUM avec une AUC de 0,84 ; la signature porte donc une information de centre, et le sens de la différence cas moins témoins ne concorde entre centres que pour 5 microARN sur 9. Avec 22 cancers dans HUM, les intervalles sont larges et un transfert modeste jusqu'à 0,67 n'est pas exclu. Nous n'affirmons rien sur l'utilité clinique.

Deux questions : (1) avez-vous évalué le modèle MUG dans HUM, et si oui, où est-ce rapporté ? (2) GEO contient 333 de vos 727 sujets : les autres données, ou l'analyse ajustée sur le centre, pourraient-elles être partagées ?

[offre commune]

Avec nos remerciements,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## 5. Bedoya-Lopez et al., Scientific Reports 2026;16 (epigenetic alterations and accelerated mitotic ageing in second primary breast cancers)
*Teams as printed in PubMed: Cancer Epigenetics Laboratory, Health Research Institute of the Balearic Islands (IdISBa), Palma, and Duke University Department of Surgery (D. M. Marzese); Providence Saint John's Health Center, Saint John's Cancer Institute, Santa Monica (M. Goldfarb).* PMID 42204273. Our files: `results/chromatin-methylation-spbc_replay_20261213_facts.md` (PR `#471`).

**EN — Subject:** Replay of the second primary breast cancer methylation analysis (GSE302010): close reproduction, and two questions on batch and CpG context

Dear colleagues,

We replayed the methylation analysis of your study of second primary breast cancers (SPBC) on the public matrix GSE302010 (13 SPBC, 29 first primary), with a rule written before the run.

[common paragraph]

What we found: the counts are close to yours. 11,188 differentially methylated sites (yours 11,321), of which 6,911 lose and 4,277 gain methylation (yours 6,990 and 4,331), and 1,678 after FDR (yours 1,743). The epiTOC mitotic-clock score is higher in SPBC, exact Wilcoxon p 0.0282 (yours 0.028), AUC 0.714, and this is specific: 2,000 random CpG sets matched on mean methylation and CpG density reach that AUC in 0.05% of draws.

Two cautions. All 13 SPBC samples are on one array, so tumour type and batch cannot be fully separated; within that array alone the epiTOC difference holds (AUC 0.82, p 0.029), but a Welch t-test gives p 0.128, so the result depends on the rank test. And the pattern of hypermethylation at CpG-dense and hypomethylation at CpG-sparse sites reproduces with our density proxy, but random relabelings of the samples reproduce it as well (in 53% and 33% of draws), so it does not by itself distinguish the two tumour types. We did not test DMR, enrichment, TFBS, the TCGA validation, expression or survival.

Two questions: (1) could you share the array and batch layout of the 42 samples, and the sample labels used (GEO and the annotation file disagree for one sample, JW-SBC-13)? (2) could you share the CpG-island labels used for the density analysis, since we only had a proxy?

[common offer]

With thanks for your work,
[name, affiliation, reply address — to be set by the owner]

**FR — Objet :** Rejeu de l'analyse de méthylation des seconds cancers du sein primitifs (GSE302010) : reproduction proche, et deux questions sur le lot et le contexte CpG

Chères et chers collègues,

Nous avons rejoué l'analyse de méthylation de votre étude des seconds cancers du sein primitifs (SPBC) sur la matrice publique GSE302010 (13 SPBC, 29 premiers primitifs), avec une règle écrite avant le run.

[paragraphe commun]

Ce que nous trouvons : les décomptes sont proches des vôtres. 11 188 sites différentiellement méthylés (vous : 11 321), dont 6 911 perdent et 4 277 gagnent de la méthylation (vous : 6 990 et 4 331), et 1 678 après FDR (vous : 1 743). Le score d'horloge mitotique epiTOC est plus élevé dans les SPBC, Wilcoxon exact p 0,0282 (vous : 0,028), AUC 0,714, et c'est spécifique : 2 000 ensembles de CpG aléatoires appariés sur la méthylation moyenne et la densité en CpG atteignent cette AUC dans 0,05 % des tirages.

Deux précautions. Les 13 échantillons SPBC sont tous sur une seule puce : type de tumeur et lot ne peuvent donc pas être totalement séparés ; sur cette seule puce, la différence epiTOC tient (AUC 0,82, p 0,029), mais un test t de Welch donne p 0,128 : le résultat dépend du test de rangs. Et le schéma d'hyperméthylation aux sites denses en CpG et d'hypométhylation aux sites pauvres se reproduit avec notre approximation de densité, mais des permutations aléatoires des étiquettes le reproduisent aussi (dans 53 % et 33 % des tirages) : il ne distingue donc pas à lui seul les deux types de tumeur. Nous n'avons pas testé les DMR, l'enrichissement, les sites de fixation de facteurs de transcription, la validation TCGA, l'expression ni la survie.

Deux questions : (1) pouvez-vous partager la disposition des puces et des lots des 42 échantillons, et les étiquettes utilisées (GEO et le fichier d'annotation divergent pour un échantillon, JW-SBC-13) ? (2) pouvez-vous partager les étiquettes d'îlots CpG utilisées pour l'analyse de densité, car nous n'avions qu'une approximation ?

[offre commune]

Avec nos remerciements,
[nom, affiliation, adresse de réponse — à fixer par le responsable]

---

## Where the numbers come from
`results/usp8_arid1a_drug_dependency_replay_20261213_facts.md`, `results/cbioportal_outcome_ddr_tp53_replay_20261213_facts.md`, `results/tumour_microenvironment_escc_cx3cr1_replay_20261213_facts.md`, `results/liquid_biopsy_mirna_lung_replay_20261213_facts.md`, `results/chromatin-methylation-spbc_replay_20261213_facts.md` (on `main` once `#467` to `#471` are merged). The earlier replays (MDS azacitidine, nerve injury and anti-PD-1, intratumoral bacteria, TERT/TP53 in bladder, CellFM, MAIT, NRTS) can get the same kind of message on request.
