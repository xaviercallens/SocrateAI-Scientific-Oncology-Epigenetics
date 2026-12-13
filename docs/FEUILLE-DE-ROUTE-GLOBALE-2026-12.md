# Feuille de route globale : modèles, topologie, graphe, espace latent, et synergie des trois dépôts (décembre 2026)

*Rédigé le 2026-12-12 par un modèle de langage (Claude), à la demande du propriétaire (Xavier Callens, Socrate AI Lab, association loi 1901 indépendante). Non relu par un humain. Recherche uniquement : aucune recommandation diagnostique ou thérapeutique. Ce document complète `docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12.md`. **Tout ce qui suit la section 1 est une proposition : rien n'y est mesuré, rien n'y est promis.** La section 5 propose un protocole de collecte de données ; elle ne peut être mise en œuvre que par une équipe médicale, avec l'avis d'un comité d'éthique.*

## 1. Point de départ : ce que les échecs ont appris
Chaque ligne est un résultat du dépôt ; la colonne de droite est ce qu'il oblige à changer.

| Limite ou réfutation mesurée | Leçon | Amélioration qui en découle |
|---|---|---|
| CellGemma : mélange utile sur Jurkat (+0,0067 [+0,0039 ; +0,0095]), mais échec sur CD4+ primaires (−0,0069, non distinguable du hasard) et iPSC (−0,0093, mieux que le hasard, sous la moyenne observée) | la connaissance du modèle s'arrête à peu près là où ses données d'entraînement s'arrêtent | registre « vu ou non vu » ; n'utiliser le modèle que sous garde de validation (poids nul permis) |
| Plusieurs contextes de contrôle : test enregistré manqué (+0,0088 [−0,0023 ; +0,0206]) ; piste à 3 contextes seulement exploratoire | un test sous-dimensionné ne conclut pas | puissance calculée avant chaque run GPU |
| Signatures prédites dans le tissu (OrgaCell) : aucun signal (p 0,975) ; signatures mesurées utiles | prédire un effet en culture ne suffit pas à lire un tissu | chercher des données qui relient perturbation et tissu (section 5) |
| Topologie D234 : 0 test primaire sur 6 au premier run ; réplication colorectale 2 sur 2 ; contre panels aléatoires : SYSUCC p 0,015, TCGA p 0,060 | un signal géométrique peut tenir en partie au choix du panel | hasard de la statistique testée, par défaut ; panels appariés aussi sur la longueur des gènes |
| Un gène constant a fait boucler un calcul de flot | les cas dégénérés cassent les algorithmes de graphe | gardes numériques et journal par étape, corrigés par amendement |
| OrgaGemma : gains réels (+0,029 d'AUROC, D235) mais une part médiane de 60 % reproduite par des panels aléatoires | la taille du panel explique une part des gains | toujours publier la part du hasard |
| Modèle dual (E26) : ni mieux que le modèle cellulaire (0,7935) ni que le statistique (0,7956) | deux modèles qui s'accordent ne s'additionnent pas | coupler par un paramètre mesuré de l'extérieur, pas par simple mélange |
| Sonde latente à blanc : le texte seul atteint déjà 0,094 | « mieux que le hasard » peut venir des mots de l'invite | base sans modèle obligatoire |
| Fidélité 16 bits du modèle sur T4 : 0,359 (cible 0,95 jamais atteinte) | la machine limite la mesure elle-même | rejouer le banc dès qu'une carte plus grande est disponible |
| Mes erreurs (« non calculé » alors que la valeur existait ; correction D245 fausse) | l'auteur automatique se trompe aussi | relecture par recalcul, errata publiés |

## 2. Quatre axes techniques
### 2.1 Modèles de langage et de cellule : suivre leur évolution sans refaire le travail
- **Banc figé** : chaque test enregistré (K562, HepG2, Jurkat, CD4+, iPSC, foie) devient une case rejouable par une commande sur tout nouveau modèle. Premier livrable : un registre des cases avec empreintes, et une colonne par version de modèle.
- **Améliorer l'usage de CellGemma, pas le modèle lui-même** (nous ne l'entraînons pas) : plusieurs contextes de contrôle ; poids appris sous validation ; décodage moins tronqué (93 % des décodages touchent la limite de 700 jetons) ; puis, avec une carte plus grande, précision complète.
- **Ce qui déciderait d'un vrai progrès** : un intervalle au-dessus de zéro sur CD4+ et iPSC, cellules que le modèle n'a pas déclarées avoir vues.

### 2.2 Espace latent et techniques vectorielles : le modèle comme base de connaissance
- **Étape 1 (armée, #417)** : la géométrie interne du modèle prédit-elle la similarité des effets mesurés, au-delà du texte seul ?
- **Étape 2, si l'étape 1 passe** : recherche par voisinage (pour un gène non mesuré, emprunter l'effet moyen de ses voisins latents mesurés) ; c'est un test simple, sans génération, donc rapide et peu coûteux.
- **Étape 3** : parcours et optimisation dans l'espace latent (directions associées à une voie biologique), toujours contre les trois comparaisons : hasard, mauvais objet, base sans modèle.
- **Si l'étape 1 échoue** : on le publie, et la case reste dans le banc pour le modèle suivant.
- **Infrastructure** : un index vectoriel des représentations extraites à chaque run (elles ne coûtent presque rien à garder).

### 2.3 Topologie et graphe
- **Graphe de connaissance** (`ontology/`) : y ajouter les modèles et leurs versions, les cases du banc, et les liens « rejoué sur » ; il devient la mémoire de ce qui a été testé, par qui, sur quoi.
- **Topologie** : étendre le hasard par panels aléatoires à tout résultat de courbure ; tester un autre cancer avant d'aller plus loin sur le colorectal ; apparier les panels sur la longueur des gènes.
- **Jonction graphe et latent** : comparer le voisinage d'un gène dans le graphe de co-mutation et dans l'espace latent ; un accord entre deux sources indépendantes vaudrait plus que chacune seule. C'est une hypothèse, à enregistrer avant de la regarder.

### 2.4 Neuro-symbolique : ce que Lean garantit
- Lean vérifie les **énoncés mathématiques sur les modèles** (interrupteur épigénétique : quand une mémoire est impossible) et **l'arithmétique des verdicts** ; il ne vérifie rien sur une cellule.
- Prochaine étape proposée : formaliser les règles de décision des tests (seuil, intervalle, part du hasard) pour qu'un verdict ne puisse pas être écrit en contradiction avec ses nombres.

## 3. Synergie des trois dépôts
| Dépôt | Rôle | Ce qu'il donne aux deux autres | Ce qu'il en reçoit |
|---|---|---|---|
| Oncology-Epigenetics (privé) | le terrain : cohortes, modèles, tests | des défauts réels, donc des règles ; des modèles à formaliser | protocole et outils (Organon), théorèmes (Genetic) |
| OrganonBiosymbolicum (public) | la méthode : protocole, banc, outils génériques | règles A1 à A9, sonde de similarité, gabarit de lanceur | l'épreuve du terrain |
| Genetic (public) | la biologie formelle en Lean | énoncés vérifiés réutilisables | modèles issus du terrain, conventions de preuve d'Organon |

**Cycle proposé** : un défaut observé en oncologie devient une règle dans Organon ; un modèle utilisé en oncologie devient un énoncé dans Genetic ; les deux reviennent comme contraintes du test suivant.

## 4. Calendrier proposé
| Horizon | Actions | Critère d'arrêt ou de succès |
|---|---|---|
| 0 à 1 mois | finir le test à 3 contextes et la sonde latente ; registre du banc figé ; modèles et versions dans le graphe | résultats publiés, quels qu'ils soient |
| 1 à 3 mois | recherche par voisinage latent (si la sonde passe) ; topologie sur un second cancer ; formalisation des règles de verdict ; lanceur générique dans Organon | chaque test enregistré avant d'être lancé |
| 3 à 12 mois | rejouer tout le banc sur la version suivante du modèle et sur une carte plus grande ; premier jeu de données issu de la section 5, si un partenaire médical existe | la courbe de progrès a un second point |
| au-delà | couplage haut-bas par un paramètre mesuré ; ouverture du banc à d'autres équipes | réplication par un tiers |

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

**Ce que ce protocole ne dit pas** : il ne dit pas quel traitement donner, ni qu'un score issu de ces données aurait une valeur clinique. Il décrit comment obtenir des données qui permettraient de le tester.

## 6. Limites
Écrit par le modèle qui a fait le travail. Les axes de la section 2 supposent des modèles meilleurs et une carte plus grande, qui ne sont pas acquis. La section 5 suppose un partenaire médical qui n'existe pas aujourd'hui. Aucun calendrier n'est un engagement.
