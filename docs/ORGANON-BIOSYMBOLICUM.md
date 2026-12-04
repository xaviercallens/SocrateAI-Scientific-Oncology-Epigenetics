# Organon Biosymbolicum, version 2 : une méthode neuro-symbolique pour explorer sans se tromper soi-même

*Rédigé le 3 décembre 2026 par un modèle de langage (Claude) à la demande du porteur, à partir d'un texte de méthode
de la session parallèle et des relectures des paquets D1 à D65. Non relu par un humain. Proposition : son adoption,
comme toute modification de `program/` ou `protocol/`, relève du porteur.*

> **Position.** Organon Biosymbolicum est la méthode de la piste exploratoire du laboratoire Socrate AI. Elle relie
> trois sources d'idées et de contrôle : un moteur génératif qui propose, des données publiques réelles qui
> contredisent, et un noyau formel qui vérifie ce qui peut l'être. Elle sert à **trouver des questions qui méritent
> un test enregistré**. Elle ne produit ni diagnostic, ni pronostic individuel, ni recommandation de traitement, et
> aucune de ses sorties ne devient un énoncé du registre sans passer par la procédure de test enregistré
> (`program/LOOP.md`, règle P0).

---

## 1. Pourquoi cette méthode

Deux dérives freinent l'oncologie computationnelle :

1. **Le tout-statistique** : un modèle ajusté sur une seule cohorte, qui capture des artefacts de sonde, la pureté
   tumorale ou un mélange de sous-types, et ne tient plus hors de cette cohorte.
2. **Le tout-formel** : des modèles et des preuves élégants qui n'ont jamais rencontré de données.

Notre propre historique en montre une troisième :

3. **L'auto-confirmation.** Une boucle autonome qui produit vite finit par se noter elle-même. Sur 65 paquets
   exploratoires, les nombres récupérés étaient presque toujours justes, et chaque paquet a pourtant eu besoin d'une
   section de corrections : criblages simulés présentés comme des preuves, fautes « détectées » codées en dur,
   contrôles qui n'étaient pas des nuls, cohortes comptées deux fois, tests multiples non comptés, théorèmes qui
   recopiaient des nombres saisis. Aucun de ces défauts n'a été vu par le contrôle de forme ; tous ont été trouvés en
   recalculant à la source.

L'esprit de la méthode reste celui d'une boucle **neuro → bio-empirique → symbolique** où chaque partie contraint les
autres. La version 2 ajoute ce qui manquait : **la boucle ne se juge jamais elle-même**.

## 2. Architecture

```mermaid
flowchart TD
    C1["1. PROPOSER : hypothèses, littérature, triage (simulé = étiqueté)"]
    C2["2. OBSERVER : lectures descriptives sur cohortes réelles"]
    C3["3. ÉPROUVER (AGIR) : cohortes traitées, perturbations fonctionnelles, attribution cellulaire"]
    C4["4. FORMALISER : propriétés de modèles en Lean 4"]
    C5["5. RELIRE ET GOUVERNER : recalcul à la source par une autre session, grades E0 à E4"]
    T["Test enregistré (P0, pré-enregistrement, une exécution)"]
    C1 -->|"questions, jamais des classements"| C2
    C2 -->|"observations + constats opposés"| C3
    C2 --> C4
    C3 --> C4
    C2 --> C5
    C3 --> C5
    C4 --> C5
    C5 -->|"grade E3 : demande de données"| T
    C5 -->|"corrections, impasses, nouvelles questions"| C1
```

Chaque flèche vers la couche 5 est obligatoire : rien ne sort de la piste sans relecture.

## 3. Les cinq couches

Pour chaque couche : ce qu'elle fait, ce qu'elle ne peut pas montrer, les règles qui s'appliquent (M1 à M12 de
la méthode v2, section 6 de l'article de fondation).

### Couche 1 — Proposer

- **Fait :** produire un portefeuille large d'hypothèses mécanistiques, dont des hypothèses pièges et des
  hypothèses que l'on s'attend à voir échouer ; résumer la littérature avec identifiants vérifiés.
- **Triage simulé (facultatif).** Un entonnoir sur données synthétiques peut ordonner le travail. Il doit
  annoncer en première ligne `SIMULÉ` et qui a choisi les paramètres (M1). Son classement est une **étiquette de
  priorité**, jamais une preuve : quand l'effet simulé dépend des a priori de l'auteur, le classement reproduit ces
  a priori (D62 : Spearman 0,97).
- **Nul et fautes implantées.** Un nul doit pouvoir échouer : on donne la position de la statistique dans la
  distribution nulle, pas une valeur p au plancher 1/(B+1) (M2). Les fautes implantées sont écrites et notées par une
  autre session, et chaque faute passe par le code contrôlé (M3).
- **Ne peut pas montrer :** qu'une hypothèse est vraie, ni même plausible dans des données réelles.
- **Sortie :** une liste de questions, transmise sans score à la couche 2.

### Couche 2 — Observer

- **Fait :** lectures descriptives sur cohortes publiques réelles (TCGA, METABRIC, CPTAC, MSK, CCLE…), sans
  ajustement de modèle sur les valeurs extraites. Statistiques de rang (AUROC de Mann-Whitney, ρ de Spearman, OR
  exact) pour pouvoir comparer RNA-seq, puces et panels ciblés.
- **Règles :**
  - **Une unité d'analyse** : effectifs en patients ; un échantillon par patient, avant traitement, sauf mention ;
    recouvrement des identifiants vérifié avant de compter deux cohortes comme indépendantes (M8).
  - **Ajuster ou écrire « non ajusté »** : pureté ou composition pour les tumeurs en masse, lignée pour les lignées
    (M6). Les statistiques de rang ne corrigent pas les facteurs de confusion.
  - **Contrôle négatif calibré** : un gène de ménage n'est un nul que si ses associations avec les deux côtés sont
    données et faibles ; TBP ne l'a souvent pas été (−0,34 dans PAAD) (M5).
  - **Scores composites** : construction déclarée, circularité testée, meilleure composante seule à côté (M4).
  - **Hétérogénéité** : lecture brute et stratifiée par sous-type. Si les strates vont en sens opposé, c'est une
    modification d'effet : on rapporte les strates, on ne les regroupe pas. On ne parle de paradoxe de Simpson que
    s'il y a inversion de signe sous un découpage fixé avant la lecture.
  - **Compter les tests**, y compris ceux non rapportés (M7) ; **seuils datés** avant la valeur (M9).
  - **Plateformes** : plage de variation de chaque sonde sur puces ; couverture du panel avant toute prévalence de
    nombre de copies.
- **Ne peut pas montrer :** une causalité, ni qu'une association existe hors de la cohorte lue.

### Couche 3 — Éprouver (AGIR)

Le passage de l'observation à l'épreuve, en quatre jalons. Chacun dit honnêtement ce qu'il peut établir.

| Jalon | Question | Sources | Ce que cela peut établir | Ce que cela ne peut pas établir |
|---|---|---|---|---|
| AGIR-1 Perturbation fonctionnelle | Retirer la cible affecte-t-il surtout les cellules porteuses du marqueur ? | DepMap CRISPR, PRISM, GDSC/CCLE, organoïdes HCMI | avec CRISPR : une dépendance *in vitro* ; avec les médicaments : une association entre lignées, **ajustée sur la lignée** | un effet chez le patient ; une causalité à partir d'une corrélation de sensibilité |
| AGIR-2 Cohortes traitées | Le marqueur sépare-t-il répondeurs et non-répondeurs ? | iAtlas, cohortes MSK d'immunothérapie | une association rétrospective dans des cohortes traitées | sans bras témoin : distinguer un marqueur prédictif d'un marqueur pronostique |
| AGIR-3 Attribution cellulaire | Quel type cellulaire exprime la cible ? | lignées et organoïdes purs contre tumeurs en masse, atlas unicellulaires et spatiaux | une attribution plausible | une fonction dans la tumeur |
| AGIR-4 Préclinique et essais | Sécurité, efficacité *in vivo*, essais randomisés | laboratoire, modèles animaux, essais réglementés | — | **hors du champ d'un agent d'IA** |

Règles propres : vérifier le bras de traitement de chaque échantillon (IMmotion150 contient un bras sunitinib) ;
donner le nombre d'événements et de mutants par test ; préciser le type d'appel des mutations (non silencieuse,
faux-sens, perte de fonction connue).

### Couche 4 — Formaliser

- **Fait :** prouver en Lean 4 des **propriétés de modèles** : existence et nombre d'états stationnaires, monotonie,
  identifiabilité, critères structurels (par exemple la condition d'une inversion de Simpson, ou qu'une union de
  cohortes ne dépasse pas la somme). Bibliothèque composable : un nouveau module ne modifie jamais un module
  existant (empreintes SHA-256).
- **Classement de chaque théorème (M10)** : *propriété de modèle*, *lemme générique*, ou *recopie arithmétique*
  (`..._numeric_summary`). Seules les propriétés de modèle comptent pour le palier A. Une recopie arithmétique dont
  le seuil est posé juste sous la valeur observée n'apporte rien et n'est pas écrite.
- **Hygiène :** 0 `sorry`, axiomes limités à `propext`, `Classical.choice`, `Quot.sound`, sources et
  `lakefile`/`lean-toolchain` embarqués avec leurs empreintes. Les contrôles du noyau (cas positif, `sorry`,
  axiome ajouté, `False`) sont fournis comme fichiers, pour qu'un relecteur puisse les rejouer.
- **Palier A** seulement après la barrière à deux environnements (`sim/lean_gate_file.py`) et décision du porteur.
- **Ne peut pas montrer :** une vérité biologique ou clinique. Un théorème vérifie un modèle, pas le monde.

### Couche 5 — Relire et gouverner

- **Isolation :** la session exploratoire n'écrit que des fichiers `results/ext_*` sur sa branche ; jamais de ligne
  de registre, de statut de couche, de pré-enregistrement, ni de lecture d'issues NHANES regroupées
  (`program/PARALLEL-SESSION-PROTOCOL.md`).
- **Contrôle de forme** (`sim/ext_pr_check.py`) : nécessaire, pas suffisant. Il n'a détecté aucun défaut
  scientifique à ce jour.
- **Le verrou réel :** une autre session recalcule à la source, avec son propre code, un échantillon de valeurs ;
  compile les modules Lean ; écrit une section *Corrections after review* qui fait foi sur le corps du texte.
- **Grades exploratoires** (distincts des paliers A, C, L, X du registre, pour éviter toute confusion) :

| Grade | Signification |
|---|---|
| E0 | déclaré par l'auteur |
| E1 | contrôle de forme passé |
| E2 | valeurs reproduites à la source par une autre session |
| E3 | reproduites et éprouvées : M4 à M8 appliquées, constats opposés écrits |
| E4 | confié à la procédure de test enregistré |

Rien sous un test enregistré ne change le statut d'un emplacement des couches, et deux instances d'une même famille
de modèles ne comptent pas comme deux évaluateurs indépendants.

## 4. Pièges rencontrés et ce qu'on en sait vraiment

| Piège | Comment il a été vu | Statut honnête | Garde-fou |
|---|---|---|---|
| Criblage simulé présenté comme preuve | relecture : métriques tirées des a priori saisis | établi (D62 et six autres paquets) | M1, M2 |
| Fautes « 8/8 détectées » codées en dur | lecture du script | établi | M3 |
| Gène de ménage utilisé comme nul | corrélations de TBP avec le score | établi (PAAD −0,34 ; D64 p = 0,001) | M5 |
| « Simpson » sans inversion | recalcul : OR brut 0,865 contre stratifié 0,862 ; strates opposées | établi (D63) | règle d'hétérogénéité, couche 2 |
| Sous-groupe favorable choisi après coup | METABRIC : écart brut −1,1 point, RE négatif +15,6 parmi ~47 tests | observation exploratoire, non corrigée | M7, M9 |
| Échantillons comptés comme patients | recalcul : 1 015 échantillons, 938 patients | établi (D63) | M8 |
| Cohortes chevauchantes | 187 des 227 patients d'une cohorte MSK dans l'autre | établi (D63) | M8 |
| Bras non traité regroupé avec les traités | IMmotion150 (sunitinib, 82 échantillons) | établi (D63) | couche 3 |
| Sonde LOXL2 plate dans METABRIC | faible variance constatée | **constat ; l'explication par une sonde défaillante n'a pas été testée** | contrôle de plage des sondes |
| MTAP absent des nombres de copies MSK-MET | aucune ligne trouvée | **constat ; l'explication par la couverture du panel n'a pas été testée** | contrôle de couverture |
| Seuils posés sous la valeur observée | comparaison avec les valeurs sources | établi (D65 : sept cas) | M9, M10 |
| Corrélation entre lignées confondue par la lignée | ajustement intra-lignée | établi (D60 : 0,413 à 0,078 ; D64) | M6 |

## 5. Cadence

- Le rythme est réglé sur la **capacité de relecture**, pas sur la capacité de production : un nouveau paquet n'est
  fusionné qu'après la relecture du précédent dont il dépend.
- Un module Lean n'est ajouté que s'il énonce une propriété de modèle nouvelle ; pas de module par vague.
- Synthèse en langage clair à chaque fusion : ce qui a été reproduit, ce qui a été corrigé, les impasses.
- Les figures, en français et en anglais, sont produites par un script conservé et vérifiées contre les valeurs
  sources, pas seulement à l'œil.

## 6. Ce que cette méthode ne fait pas

Elle ne valide pas un biomarqueur, ne prouve pas un mécanisme, n'estime pas un effet de traitement et ne remplace pas
une relecture humaine. Sa réussite se mesure au nombre de questions qu'elle transmet au grade E3 et qui survivent
ensuite à un test enregistré, pas au nombre d'hypothèses, de théorèmes ou de vagues.
