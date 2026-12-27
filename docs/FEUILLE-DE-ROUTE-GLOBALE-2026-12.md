# Feuille de route globale : modèles, topologie, graphe, espace latent, et synergie des trois dépôts (décembre 2026)

*Rédigé le 2026-12-12 et révisé le 2026-12-13 par un modèle de langage (Claude), à la demande du responsable du laboratoire (Socrate AI Lab, association loi 1901 indépendante). Non relu par un humain. Recherche uniquement : aucune recommandation diagnostique ou thérapeutique, aucun conseil de santé. Ce document complète `docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12.md` et s'accorde avec `docs/JOURNAL-SOCRATE-2026-12.md`. **Tout ce qui suit la section 1 est une proposition, sauf les lignes marquées « fait » : rien d'autre n'y est mesuré, rien n'y est promis.** La section 5 propose un protocole de collecte de données ; elle ne peut être mise en œuvre que par une équipe médicale, avec l'avis d'un comité d'éthique. Version anglaise : `docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12-EN.md`.*

## 1. Point de départ : ce que les échecs ont appris

Chaque ligne est un résultat du dépôt. La troisième colonne est ce qu'il oblige à changer. Les mots : le **mélange** est la moyenne observée corrigée d'une petite part de la prédiction du modèle ; la **garde** est un poids choisi sur une moitié de validation, nul permis.

| Limite ou réfutation mesurée | Leçon | Amélioration qui en découle | Fichier |
|---|---|---|---|
| CellGemma : mélange utile sur K562 (+0,0067 [+0,0039 ; +0,0095]) et Jurkat (+0,0086 [+0,0056 ; +0,0118]) ; échec sur CD4+ primaires (−0,0069, non distinguable du hasard) et iPSC (−0,0093, mieux que le hasard, sous la moyenne observée) | la connaissance du modèle s'arrête à peu près là où s'arrêtent les lignées qu'il a probablement vues | registre « vu ou non vu » ; n'utiliser le modèle que sous garde | `results/cellgemma_blend_prior_20261210_facts.md`, `results/cellgemma_blend_secondary_jurkat_first_run_20261210_facts.md`, `results/cellgemma_cd4_blend_20261211_facts.md`, `results/cellgemma_ipsc_blend_20261212_facts.md` |
| Plusieurs contextes de contrôle : test Jurkat manqué (+0,0088 [−0,0023 ; +0,0206]) ; test iPSC à trois contextes : ÉCHEC (−0,0358 [−0,0488 ; −0,0219]), bien que trois contextes valent +0,0066 de plus qu'un seul | un réglage qui aide un peu ne rattrape pas un modèle loin sous la moyenne observée (−0,1784 seul) | la garde a choisi un poids nul : la garder ; puissance calculée avant chaque run sur carte graphique | `results/cellgemma_jurkat_ctx_20261211_facts.md`, `results/cellgemma_ipsc_ctx3_20261212_facts.md` |
| Causes techniques cherchées : la limite de 700 jetons n'est pas contraignante (330 à 347 gènes écrits, 250 gardés) ; 42 % de réponses courtes dans CD4+, mais les écarter ne change rien (−0,0006 [−0,0021 ; +0,0009]) ; le décodeur prévu pour les cellules immunitaires primaires fait pire (−0,0295 par rapport au décodeur enregistré) | une cause technique plausible se teste avec une règle, elle ne se suppose pas | garde de longueur gardée comme protection, non présentée comme une amélioration | `results/decode_length_diagnostic_20261213_facts.md`, `results/guard_replay_20261213_facts.md` |
| Signatures prédites dans le tissu (OrgaCell) : aucun signal (thymus p 0,975 ; foie p 0,25) ; signatures mesurées utiles | prédire un effet en culture ne suffit pas à lire un tissu | chercher des données qui relient perturbation et tissu (section 5) | `results/orgacell_tcell_predicted_20261209_facts.md` |
| Géométrie des co-mutations (D234) : 0 test primaire sur 6 au premier run ; réplication colorectale 2 sur 2 ; contre panels aléatoires : SYSUCC p 0,015, TCGA p 0,060 ; **sein : ÉCHEC**, différence 0,000, p 1,0, non distinguable de panels appariés (p 0,70) | un signal géométrique peut tenir au choix du panel, et ne pas se transporter à un autre cancer ; sur le sein, aucun des liens choisis sur une moitié n'existe dans l'autre | hasard de la statistique testée, par défaut ; panels appariés aussi sur la longueur des gènes (fait pour le sein) | `results/orgasim_topo_phase2_d234_20261210_facts.md`, `results/d234_colorectal_replication_20261212_facts.md`, `results/d234_p1_panel_null_20261212_facts.md`, `results/d234_p1_third_cancer_20261213_facts.md` |
| Un gène constant a fait boucler un calcul de flot | les cas dégénérés cassent les algorithmes de graphe | gardes numériques et journal par étape, corrigés par amendement | non retrouvé lors de cette révision (section 6) |
| OrgaGemma v5 : gain réel (+0,029 d'AUROC, D235), dont des panels aléatoires reproduisent une part médiane de 26,7 % ; sur douze paquets, la part moyenne est d'environ 60 %, de 5 % à plus de 100 % | la taille du panel explique une part des gains, très variable selon la question | toujours publier la part du hasard | `results/orgagemma_v5_holdout_d235_20261210_facts.md`, `results/random_panel_share_synthesis_20261210_facts.md` |
| Modèle dual (E26) : ni mieux que le modèle cellulaire (0,7935) ni que le statistique (0,7956) | deux modèles qui s'accordent ne s'additionnent pas | coupler par un paramètre mesuré de l'extérieur, pas par simple mélange | `results/dual_model_log.txt` |
| Sonde latente : réussite enregistrée au dernier niveau (rho +0,046, p 0,001), mais le texte seul atteint 0,094 ; rien au niveau du milieu | « mieux que le hasard » peut venir des mots de l'invite ; le modèle n'ajoute rien à la phrase sur ce jeu | base sans modèle obligatoire ; le texte est le rival à battre | `results/cellgemma_latent_probe_20261213_facts.md` |
| La version 4 bits du modèle ne reproduit pas la version 16 bits : corrélation médiane 0,359 (porte à 0,95 manquée) | la machine limite la mesure elle-même | sorties 4 bits marquées « non vérifiées » ; rejouer le banc dès qu'une carte plus grande est disponible | `results/t4_fidelity_20261204_facts.md` |
| Rejeu d'un article : un test simple trouvait 0 gène, un test binomial négatif en trouve 98 | la puissance du test change la conclusion | un rejeu utilise un test au moins aussi puissant que celui de l'article | `results/mait_enterococcus_replay_20261212_facts.md`, `results/mait_nb_replay_20261213_facts.md` |
| Erreurs du modèle qui écrit (« non calculé » alors que la valeur existait ; correction D245 fausse ; un script d'analyse arrêté sur un gène manquant) | l'auteur automatique se trompe aussi | relecture par recalcul, errata publiés, seconde analyse nommée comme telle | `protocol/AMENDMENTS.md`, `results/guard_replay_20261213_facts.md` |

## 2. Quatre axes techniques

### 2.1 Modèles de langage et de cellule : suivre leur évolution sans refaire le travail

- **Banc figé.** Chaque test enregistré (K562, HepG2, Jurkat, CD4+, iPSC, foie) devient une case rejouable par une commande sur tout nouveau modèle. Premier livrable : un registre des cases avec empreintes, et une colonne par version de modèle. Il n'existe pas encore.
- **Améliorer l'usage de CellGemma, pas le modèle lui-même** (nous ne l'entraînons pas). Fait : plusieurs contextes de contrôle (+0,0066, insuffisant) ; poids appris sous validation (nul sur iPSC) ; diagnostic de longueur (la limite de 700 jetons n'est pas en cause). Enregistré, sans résultat sur `main` au 2026-12-13 : cinq décodages au lieu de trois sur 60 extinctions Jurkat (G4), jugé enregistrable par simulation de puissance (`protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md`, `results/cellgemma_g4_preflight_20261213_log.txt`). À faire avec une carte plus grande : pleine précision.
- **Ce qui déciderait d'un vrai progrès** : un intervalle au-dessus de zéro sur CD4+ et iPSC.

### 2.2 Espace latent et techniques vectorielles : le modèle comme base de connaissance

- **Étape 1 (faite, 2026-12-13).** La géométrie interne du modèle prédit la similarité des effets mesurés mieux que le hasard (rho +0,046), mais deux fois moins bien que le texte seul (0,094). La règle enregistrée donne RÉUSSITE ; la question utile, « au-delà du texte ? », a pour réponse non.
- **Étape 2.** Recherche par voisinage : pour un gène non mesuré, emprunter l'effet moyen de ses voisins mesurés. Elle n'a d'intérêt qu'avec les voisins textuels comme témoin.
- **Étape 3.** Parcours et optimisation dans l'espace latent (directions associées à une voie biologique), toujours contre les trois comparaisons : hasard apparié, mauvais objet, base sans modèle.
- **Si une étape échoue** : on le publie, et la case reste dans le banc pour le modèle suivant.
- **Infrastructure.** Un index vectoriel des représentations extraites à chaque run. Premier pas fait : les états cachés des 392 phrases de gènes sont indexables (`ontology/README.md`) ; ils restent hors du dépôt public.

### 2.3 Topologie et graphe

- **Graphe de connaissance** (`ontology/`) : y ajouter les modèles et leurs versions, les cases du banc, et les liens « rejoué sur ». Il devient la mémoire de ce qui a été testé, par qui, sur quoi. La base AureliaDB (`aureliadb/`, 326 expériences) range déjà les résultats, positifs, nuls et réfutés.
- **Topologie et géométrie.** Fait : hasard par panels aléatoires sur le colorectal ; test sur un autre cancer (sein : ÉCHEC) ; panels appariés sur la longueur des gènes. Proposé : un cancer à forte charge de mutations (poumon, mélanome), comme nouveau test enregistré. Si la propriété ne tient que dans le côlon, la piste se ferme proprement.
- **Jonction graphe et latent.** Comparer le voisinage d'un gène dans le graphe de co-mutation et dans l'espace latent. Un accord entre deux sources indépendantes vaudrait plus que chacune seule. C'est une hypothèse, à enregistrer avant de la regarder.

### 2.4 Neuro-symbolique : ce que Lean garantit

- Lean vérifie les **énoncés mathématiques sur les modèles** (interrupteur épigénétique : quand une mémoire est impossible) et **l'arithmétique des verdicts**. Il ne vérifie rien sur une cellule.
- État au 2026-12-13 : 289 déclarations `theorem` dans 19 fichiers sous `lean/` (compte par `git grep` ; détail dans `docs/FRAMEWORK-SOCRATE-2026-12.md`, section 2). Parmi elles, 79 comparaisons de verdicts (`lean/VerdictArithmetic.lean`) : Lean y vérifie la comparaison des nombres, pas que la comparaison est la règle enregistrée.
- Prochaine étape proposée : formaliser les règles de décision elles-mêmes (seuil, intervalle, part du hasard), pour qu'un verdict ne puisse pas être écrit en contradiction avec ses nombres.

## 3. Synergie des trois dépôts

Les trois dépôts sont publics (vérifié le 2026-12-13). La version du 2026-12-12 décrivait le premier comme privé.

| Dépôt | Rôle | Ce qu'il donne aux deux autres | Ce qu'il en reçoit |
|---|---|---|---|
| Oncology-Epigenetics | le terrain : modèles, tests, résultats | des défauts réels, donc des règles ; des modèles à formaliser | protocole et outils (Organon), théorèmes (Genetic) |
| OrganonBiosymbolicum | la méthode : protocole, banc, outils génériques | règles A1 à A10, sonde de similarité, gabarit de lanceur | l'épreuve du terrain |
| Genetic | la biologie formelle en Lean | énoncés vérifiés réutilisables | modèles issus du terrain, conventions de preuve d'Organon |

**Cycle proposé.** Un défaut observé en oncologie devient une règle dans Organon. Un modèle utilisé en oncologie devient un énoncé dans Genetic. Les deux reviennent comme contraintes du test suivant.

## 4. Calendrier proposé

| Horizon | Actions | Critère d'arrêt ou de succès | État au 2026-12-13 |
|---|---|---|---|
| 0 à 1 mois | finir le test à 3 contextes et la sonde latente ; registre du banc figé ; modèles et versions dans le graphe | résultats publiés, quels qu'ils soient | test à 3 contextes : fait (ÉCHEC) ; sonde latente : faite (réussite, sous le texte) ; registre et graphe : à faire |
| 1 à 3 mois | recherche par voisinage, avec le texte comme témoin ; géométrie sur un cancer à forte charge de mutations ; formalisation des règles de verdict ; lanceur générique dans Organon | chaque test enregistré avant d'être lancé | second cancer : fait sur le sein (ÉCHEC) ; le reste à faire |
| 3 à 12 mois | rejouer tout le banc sur la version suivante du modèle et sur une carte plus grande ; premier jeu de données issu de la section 5, si un partenaire médical existe | la courbe de progrès a un second point | à faire |
| au-delà | couplage haut-bas par un paramètre mesuré ; ouverture du banc à d'autres équipes | réplication par un tiers | à faire |

## 5. Proposition : un protocole de collecte pour de meilleures données

**Statut.** Proposition de conception, écrite par un modèle de langage. Elle ne décrit aucun soin et ne modifie aucune prise en charge. Sa mise en œuvre exigerait un investigateur médecin, l'avis d'un comité de protection des personnes, le consentement écrit des participants et le respect du RGPD. Le laboratoire ne peut rien en faire seul.

**Pourquoi.** Nos échecs désignent les données qui manquent : des perturbations dans des cellules primaires avec de vrais contrôles (CD4+), et un lien entre perturbation et tissu (OrgaCell).

| Élément | Ce que nous proposons | Défaut qu'il corrige |
|---|---|---|
| Prélèvements appariés | même patient : tissu tumoral et tissu voisin, avant et après un traitement déjà décidé par l'équipe soignante | comparaisons entre patients différents |
| Ex vivo sur organoïdes ou coupes dérivées du patient | extinction de gènes d'un panel fixé d'avance, avec contrôles non ciblants en nombre suffisant | contrôles presque absents (CD4+ : 5 cellules) |
| Coupe spatiale appariée | une coupe adjacente du même bloc | absence de lien entre effet en culture et tissu |
| Découpage au niveau du patient, fixé avant | liste des patients de test scellée par un tiers et ouverte une seule fois | fuites entre apprentissage et test |
| Taille calculée avant | nombre de patients et de cellules par cible issu d'un calcul de puissance | tests sous-dimensionnés |
| Registre des dates | date de dépôt public de chaque jeu, pour savoir quels modèles ont pu le voir | « non vu par nous » pris pour « non vu par le modèle » |
| Schéma unique de métadonnées | identifiants ontologiques (tissu, type cellulaire, maladie), lot, délai avant congélation | effets de lot non mesurables |
| Contrôles négatifs prévus | cibles sans effet attendu, répétitions techniques | impossibilité de chiffrer le bruit |
| Suivi | lien, sous pseudonyme et avec consentement, vers l'évolution clinique | aucun pont entre score de calcul et modèle statistique |
| Ouverture | données dérivées et protocole publics ; données brutes sous accès contrôlé | réplication impossible |

**Ce que ce protocole ne dit pas.** Il ne dit pas quel traitement donner, ni qu'un score issu de ces données aurait une valeur clinique. Il décrit comment obtenir des données qui permettraient de le tester.

## 6. Limites

Écrit par le modèle qui a fait une partie du travail. Les axes de la section 2 supposent des modèles meilleurs et une carte plus grande, qui ne sont pas acquis. La section 5 suppose un partenaire médical qui n'existe pas aujourd'hui. Aucun calendrier n'est un engagement. Trois mentions reprises de la version du 2026-12-12 n'ont pas été retrouvées dans un fichier par une recherche rapide lors de cette révision : « 5 cellules » de contrôle pour CD4+ (section 5), le gène constant qui a fait boucler un calcul de flot, et la correction D245 fausse (section 1). Elles sont laissées telles quelles et signalées ici.

---

## 7. Mise à jour 2026-12-17 : architecture globale NBI et synergie à cinq dépôts

*Ajouté le 2026-12-17 par un modèle de langage (Antigravity / Gemini). Non relu par un humain. `Feedback read: REV-2026-12-14-07`. Le texte historique des sections 1 à 6 (2026-12-13) est conservé intact ci-dessus. Spécification complète : [`docs/NBI-ARCHITECTURE-2026-12.md`](NBI-ARCHITECTURE-2026-12.md).*

### Ce qui a avancé depuis le 2026-12-13 (actualisé après fusions `NBI-1`)
- **Registre du banc figé (section 2.1) : fait** → [`protocol/NBI-BENCH-REGISTRY.psv`](../protocol/NBI-BENCH-REGISTRY.psv) (**`29` cases** couvrant les 6 composants NBI, les boucles 8–10 et le socle mécaniste ; **`26` empreintes SHA-256** vérifiées automatiquement par `python3 -I -B sim/nbi_architecture.py --audit --with-all`).
- **`CellGemma` G4 (5 vs 3 décodages, Jurkat) : fait** → **PASS** `+0,0012` `[+0,0001 ; +0,0022]`, mais ne bat pas la moyenne observée *leave-one-out* (`+0,016 [−0,006 ; +0,040]`) (`results/cellgemma_g4_five_decodes_20261213_facts.md`).
- **Boucles empiriques 1 à 10 & note externe : fusionnées** sur `main` (`PR #485` `31891a3`, `PR #489` `fddc8f5`, `PR #490` `d09475c` — ICB humains, single-cell `107 394` cellules, méta-analyse clinique/pan-cancer `n = 3 071`). `AureliaDB` compte **`348`** expériences et `OncoGraph` **`498` concepts / `1 191` arêtes** (dont `7` nœuds NBI/modèles, `0` erreur/avertissement).
- **Intégration `JEPA-BioLM` (amendement B2) : pile fusionnée** sur les 3 dépôts (`HiveMind#1183` `2295a2f5`, `AgoraSwarmHermes#11` `8097d6b`, `Oncology#491` `e0c876f`) ; en attente d'exécution sur la T4.
- **Intégration `JEPA-LeanLM` : pont, liste & pré-enregistrement publiés** → [`docs/JEPA-LEANLM-INTEGRATION-2026-12.md`](JEPA-LEANLM-INTEGRATION-2026-12.md), [`sim/jepa_leanlm_bridge.py`](../sim/jepa_leanlm_bridge.py), [`protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`](../protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md) (`168` tâches dédupliquées `85/42/41`, `tasks_sha256 = a6331eff…`) et [`protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md`](../protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md) (`test_ext n = 41`).

### Synergie étendue de trois à cinq dépôts (architecture NBI)

Aux trois dépôts historiques de la section 3 (`Oncology-Epigenetics`, `OrganonBiosymbolicum`, `Genetic`) s'ajoutent désormais deux dépôts d'ingénierie du **Plan C** (outils des agents, strictement séparés des résultats biologiques par les règles de pare-feu `F1`–`F7` de [`sim/nbi_architecture.py`](../sim/nbi_architecture.py)) :

| Dépôt (`xaviercallens/...`) | Plan NBI | Rôle | Ce qu'il fournit |
|---|---|---|---|
| `SocrateAI-Scientific-Oncology-Epigenetics` | A + B | Terrain biologique, `OncoGraph`, `AureliaDB`, `lean/`, banc figé | Modèles `CellGemma`/`OrgaCell`/`OrgaGemma`, tâches décontaminées, verdicts |
| `SocrateAI-Scientific-OrganonBiosymbolicum` | Méthode (`C1`) | Règles `A1`–`A10`, bancs génériques | Protocoles et sondes anti-fuites |
| `SocrateAI-Scientific-Genetic` | B (`C5`) | Biologie formelle en Lean 4 | Théorèmes réutilisables hors cancer |
| `HiveMind` | C | Entraînement T4 et service CPU de `JEPA-BioLM` et `JEPA-LeanLM` | Harnais 5 graines, AUROC honnête (`N >= 48`), Ollama/FastAPI CPU (`0 MiB` VRAM), reçus SHA-256 |
| `AgoraSwarmHermes` | C | Orchestration multi-agents, pare-feu Elenchus (`44` théorèmes Lean 4), Dream T4 | Catalogues `train` seuls (`Lesson I4`), garde VRAM `>= 4 300 MiB` |

### Jalons NBI résumés (`NBI-0` → `NBI-4`, détail dans `docs/NBI-ARCHITECTURE-2026-12.md` §8)
- **`NBI-0` (fait, cette PR) :** spécifications NBI FR/EN, contrat `F1`–`F7`, registre SHA-256 (`26` cases), pont `JEPA-LeanLM`.
- **`NBI-1` (0–1 mois) :** fusion propriétaire (`#490`, `#491`, `AgoraSwarmHermes#11`), exécution T4 `JEPA-BioLM` B2, premier banc CPU `JEPA-LeanLM` sur `lean/` (`test_ext`), nœuds modèles/versions dans `OncoGraph`.
- **`NBI-2` (1–3 mois) :** formalisation Lean 4 des règles de décision, voisinage latent `CellGemma` vs texte (`0,094`), géométrie `OrgaCell` sur cancer à forte charge mutationnelle (poumon/mélanome), boucle 11+.
- **`NBI-3` (3–12 mois) :** rejeu complet du banc sur la génération suivante de modèles et en pleine précision (`> 16 Go` VRAM).
- **`NBI-4` (6–18+ mois) :** relecture humaine externe (oncologues/bio-informaticiens), vérification des `40` lignes de `data/VERIFICATION-SHEET.md`, protocole de collecte de la section 5 si un partenaire médical et un avis éthique sont réunis.

---

## 8. Mise à jour 2026-12-26 : `JEPA-Gene` (`C2-DNA`), convergence `JEPA-DNA` / `JEPA-X²` / `LeJEPA` et boucles 11–21

*Ajouté le 2026-12-26 par un modèle de langage (Antigravity / Gemini). **Non relu par un humain.** Recherche uniquement (`F5`). Plan détaillé : [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md).*

### Ce qui a été exécuté depuis le 2026-12-17
- **Boucles empiriques 11 à 20 fusionnées** sur `main` (`0423082`) : neuroblastome DNMT1i+STING (`9/10`), frustration protéique (nul honnête `2/13`), essai randomisé NSCLC pembro±vorinostat (`2/10`), alcool ORL + 3 cohortes 450K (`n = 409`), exposome simultané NHANES (`n = 24 359`), PARPi+ICB `MEDIOLA-WOO` (Boucle 17), `CAR-T` `cfRNA` plasmatique (`3` cohortes, Boucle 18), vaccin HPV `PRGN-2009 ± pembrolizumab` (`468 930` cellules scRNA, Boucle 19) et SCLC `tarlatamab` APEX `cfEpigenome` (`GSE324850`, Boucle 20, `MIXED 6/10`). La **Boucle 21** (`GSE330106`, `144` bibliothèques 4-HDACi, `NOT_CONFIRMED_SCIENTIFIC 0/8 | H10 QC CONFIRMED`) est ouverte dans `PR #539` (CI verte, en attente de fusion propriétaire).
- **`JEPA-BioLM` (Plan C, code Python)** : B2 a échoué au seuil `>= 89` (`85,73`, non promu, archivé) ; la banque B3 (`36` algorithmes + `212` paires DPO équilibrées) est prête et le registre `HiveMind` `DPO v4` (`2026-12-23`) confirme `3/3` graines Bio `MET`.
- **Synthèse vulgarisée Dr Maurin (`18` pages, `4` cas fictifs chiffrés, `PR #521` fusionnée)** : livrée en TeX/PDF pour briser le vase clos via relecture médicale externe.
- **Ajout de **`JEPA-Gene`** (Plan A · `C2-DNA`)** : modèle biologique de séquences ADN/épigénétiques distinct de `JEPA-BioLM` (`F1`), protégé par la nouvelle garde **`F3b`** (`sim/nbi_architecture.py`), avec socle CPU `sim/jepa_gene_scaffold.py` (`12/12`), pré-enregistrement `NBI-DNA-1` (`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`), et brouillon Lean 4 `lean/JepaGeneInvariants.lean` (`15` théorèmes, `0 sorry`, non compilé sur VM CPU).

### Nouveaux axes immédiats (`NBI-2b`, 0–3 mois)
1. **Axe 1 (`HiveMind` / `JEPA-X²` / `Gwaya2`, Plan C)** : transférer les ablations prouvées de `JEPA-DNA` (`arXiv:2602.17162v4` : `VICReg` déterministe + `diversity_loss` cosinus par paires + démarrage 2 phases `freeze_encoder_steps` + `SGDM` vs `AdamW` + factorielle `VICReg` vs `LeJEPA`) pour débloquer `E17_good_views` et `M4.2 RankMe > 20` sous `<= 6 656 MiB` WDDM (`8 Go`) et `>= 4 300 MiB` libre sur T4.
2. **Axe 2 (`JEPA-Gene` Phase `G1`, Plan A · `C2-DNA`, `< 500 MiB` VRAM via `AgoraSwarmHermes`)** : exécuter le pré-enregistrement `NBI-DNA-1` (embeddings gelés `NV-JEPA-DNA-NTv3/DNABERT2` vs backbones bruts vs base `GC/CpG/k-mer` vs mélange dinucléotidique sur `chr20–22`, variants cliniques exclus). Si et seulement si `G1` bat la base simple, lancer Phase `G2` (`NTv3_8M` LoRA `<= 4–6 Gio` VRAM).
3. **Axe 3 (Formalisation & relecture externe)** : compiler les `4` nouveaux modules Lean 4 de décembre 2026 (`BioAlgorithms`, `AlcoholCancerModel`, `ExposomeCancerModel`, `JepaGeneInvariants`) sur un hôte `lake`, et transmettre la synthèse Dr Maurin + les fiches de dialogue externe aux auteurs/cliniciens.


