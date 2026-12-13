# Résumé Audio — Organon Biosymbolicum (Vagues 1 à 35 · D01–D129)

*Texte intégral de l'audio de vulgarisation scientifique (cadre strictement recherche et génération d'hypothèses : aucune recommandation médicale, clinique ou posologique).*

---

Bonjour, et bienvenue dans ce résumé audio consacré au projet **Organon Biosymbolicum**.

Avant toute chose, une règle simple et essentielle : tout ce que nous allons explorer ici relève **strictement de la recherche scientifique fondamentale et de la génération d'hypothèses**. Il ne s'agit ni d'un diagnostic médical, ni d'un protocole de soin, ni d'un médicament prêt pour la clinique, mais d'une démarche rigoureuse pour mieux comprendre la biologie du cancer et préparer les pistes de laboratoire de demain.

---

### 1. Pourquoi repenser la façon dont l'intelligence artificielle étudie le cancer ?

Pendant longtemps, l'analyse des données biologiques a traité les tumeurs comme des tableurs plats : d'un côté une liste de gènes, de l'autre une réponse à un médicament. Mais un tissu vivant n'est pas un tableur. Une tumeur est un véritable écosystème en trois dimensions, composé de cellules cancéreuses, de cellules immunitaires, de vaisseaux et de tissus de soutien qui communiquent et s'organisent dans l'espace d'un organe précis.

L'idée centrale d'Organon Biosymbolicum est d'unir trois mondes qui travaillent encore trop rarement ensemble : la **biologie multi-omique réelle**, la **géométrie et la topologie du vivant**, et la **rigueur mathématique vérifiée par ordinateur**.

---

### 2. Lire la géométrie réelle des tissus : de la cellule à l'organe

Imaginez une carte géographique d'une tumeur. Au lieu de seulement compter quels gènes sont allumés, nous construisons des graphes de voisinage entre les cellules réelles d'un tissu. Grâce à des outils mathématiques issus notamment de la recherche française à l'Inria — comme la bibliothèque **GUDHI** pour l'homologie persistante, qui détecte les boucles, les frontières et l'architecture cachée d'un réseau cellulaire, et la bibliothèque **POT** pour le transport optimal — nous mesurons comment la forme biologique d'une tumeur change d'un patient à l'autre et d'un organe à l'autre.

Pour passer de la théorie au réel, nous avons appliqué ce pipeline directement sur des données publiques humaines de **transcriptomique spatiale** : huit patientes atteintes d'un cancer du sein HER2 positif, soit plus de trois mille cent points tissulaires annotés par des anatomopathologistes, puis deux sections humaines de métastases hépatiques issues de la technologie Visium, réunissant près de douze mille gènes communs.

Qu'avons-nous observé ? En testant strictement sur des donneurs jamais vus pendant l'entraînement, l'ajout de la géométrie spatiale — en particulier le lissage par Laplacien de graphe et l'architecture multi-échelle — améliore nettement la reconnaissance des compartiments tumoraux, immunitaires et stromaux par rapport à l'expression isolée des cellules. Et grâce au transport optimal dit de Gromov–Wasserstein fusionné, nous voyons apparaître une séparation statistiquement mesurable entre l'architecture d'une tumeur primaire du sein et celle d'une métastase installée dans le foie — tout en signalant honnêtement les limites liées aux différences de résolution entre technologies.

---

### 3. Les grandes pistes biologiques et les découvertes concrètes

Au fil de cent vingt-neuf boucles d'analyse sur des cohortes publiques réelles — comme les mille cent cinquante-six lignées cellulaires et deux cent soixante-six molécules de CCLE, les tumeurs mammaires de METABRIC, les cohortes protéomiques CPTAC du poumon et du pancréas, et les cinquante-deux organes humains sains natifs de l'atlas GTEx — plusieurs enseignements majeurs ont émergé.

**Premier enseignement : nettoyer les illusions statistiques.**
En oncologie computationnelle, un biais classique consiste à confondre un vrai mécanisme biologique avec la simple vitesse de multiplication des cellules. En calibrant systématiquement nos analyses sur trois grands axes — prolifération, transition épithélio-mésenchymateuse et machinerie ribosomique — nous avons montré que près de quatre-vingt-dix pour cent des fausses corrélations naïves s'évaporent, permettant de ne garder que des signaux mécanistiques beaucoup plus propres.

**Deuxième piste : les prodrogues bioactivées par l'enzyme NQO1.**
De nombreuses tumeurs résistantes activent massivement une voie de défense antioxydante appelée NRF2, ce qui fait grimper en flèche une enzyme précise : NQO1. En recherche de laboratoire, cette enzyme ouvre une piste séduisante : concevoir des « prodrogues », c'est-à-dire des molécules initialement inactives qui ne s'activeraient idéalement que dans les cellules tumorales très riches en NQO1. Mais notre audit sur les cinquante-deux organes sains de GTEx apporte un garde-fou indispensable : NQO1 est aussi fortement présente dans l'estomac, la muqueuse de l'œsophage et la thyroïde. Toute future molécule devra donc surveiller de très près cette fenêtre de tolérance digestive et endocrinienne.

**Troisième avancée : le pont avec la découverte publiée dans *Cell* en décembre 2026 sur l'enzyme PSTK et la double mort cellulaire.**
Une équipe internationale menée par Eikan Mishima et Marcus Conrad vient de montrer dans la revue *Cell* une stratégie remarquable. Jusqu'ici, bloquer une seule protéine protectrice appelée GPX4 pour déclencher la ferroptose — une mort cellulaire par oxydation des lipides — échouait souvent à faire régresser des tumeurs solides. En coupant plutôt l'enzyme **PSTK**, véritable disjoncteur central de la synthèse des vingt-cinq sélénoprotéines humaines, on supprime à la fois GPX4 et une seconde enzyme clé, **TXNRD1**. En y associant le BSO, un bloqueur du glutathion ciblant GCLC, les cellules tumorales perdent simultanément leurs deux systèmes de protection du soufre et s'effondrent par une double mort : ferroptose et effondrement de type disulfidptose.

Or les auteurs soulignent eux-mêmes le défi central : les sélénoprotéines protègent aussi les organes sains, **en particulier le rein**. Nos vérifications en direct sur GTEx apportent une explication quantitative frappante : le rein humain sain affiche l'un des niveaux les plus élevés de l'organisme pour la voie du sélénophosphate SEPHS2 — troisième et quatrième rang sur cinquante-deux organes — et un fort taux de GPX4, tout en possédant très peu de réserve en glutathion GCLC ou d'import de cystine SLC7A11, classés quarante-sixième à quarante-huitième sur cinquante-deux ! Bloquer ces deux voies de façon globale expose donc directement le rein.

En revanche, nos calculs sur plus de mille cent lignées tumorales montrent que TXNRD1 et GCLC sont très fortement co-exprimés avec NQO1 dans les tumeurs hyper-résistantes. Cela ouvre une hypothèse de recherche passionnante pour les laboratoires : combiner l'idée d'une prodrogue activée sélectivement dans la tumeur avec l'axe PSTK et glutathion pourrait-il, à terme, déclencher cette double autodestruction tumorale tout en épargnant le rein sain ?

---

### 4. Vers un diagnostic plus fiable : apprendre à l'IA à mesurer son incertitude

Pour améliorer le diagnostic futur du cancer, une prédiction sans marge d'erreur fiable ne suffit pas — surtout lorsqu'un modèle entraîné sur une cohorte de cancer du sein est transféré vers un autre hôpital ou un autre organe comme le poumon ou le pancréas.

Nous avons donc testé rigoureusement la **prédiction conforme moderne** : la régression par quantiles conformalisée dite CQR, le Jackknife plus, la mise à l'échelle locale et la prédiction conforme pondérée sous décalage de distribution. Là encore, la science honnête a payé : nous avons mesuré que si CQR et Jackknife plus resserrent significativement les intervalles sur plusieurs médicaments de référence, la pondération brute par rapport de vraisemblance peut s'effondrer en haute dimension et déclencher des intervalles infinis dès que les cohortes diffèrent trop. Un écrêtage contrôlé des poids permet de restaurer une couverture proche de quatre-vingt-dix pour cent avec des intervalles finis — tout en exposant clairement quand un modèle ne fait pas mieux qu'une simple ligne de base de contexte immunitaire ou stromal.

---

### 5. La méthode Organon : IA neuro-symbolique, preuves Lean 4 et boucle Éléphant–Poisson Rouge

Ce qui distingue finalement ce projet, c'est autant sa **méthode** que ses résultats biologiques.

D'un côté, nous doublons l'apprentissage automatique d'une colonne vertébrale mathématique formelle écrite dans le langage de preuve **Lean 4** : quarante-trois modules composables totalisant **six cent soixante-dix théorèmes et lemmes publics** et **cent quatre-vingt-dix définitions**, qui vérifient mécaniquement les propriétés de calibration, de transport optimal, de persistance topologique et même les conditions exactes d'apparition des intervalles infinis en prédiction conforme pondérée. Un premier jalon majeur vient d'être franchi : notre module quarante-deux a été compilé et vérifié indépendamment sur l'environnement de revue, avec vingt théorèmes propres sur vingt.

De l'autre côté, nous avons industrialisé une **boucle de revue scientifique fermée et adversariale**, enrichie du modèle **Éléphant et Poisson Rouge**. Un premier agent, l'Éléphant, construit l'analyse avec tout le contexte du projet. Avant toute publication, un critique indépendant sans aucun contexte préalable — le Poisson Rouge — relit froidement les chiffres bruts, le code et les théorèmes pour débusquer les angles morts : sur notre dernière vague trente-cinq, il a intercepté et fait corriger **six défauts critiques avant même l'envoi sur GitHub**. Ensuite, un relecteur indépendant recalcule tout à la source, vérifie chaque chiffre et publie des retours numérotés auxquels la vague suivante doit répondre par des mesures recalculables.

Résultat : les défauts récurrents sont tombés à zéro, tous nos jeux de données anti-fuites sont rassemblés dans un benchmark reproductible appelé **Organon-Bench**, et la méthode elle-même est désormais codifiée sous forme de compétences réutilisables et de tests automatisés.

---

### 6. Quels axes de recherche cela ouvre-t-il pour demain ?

En résumé, ces travaux ouvrent quatre axes concrets de recherche ouverte :
1. **Des diagnostics spatiaux conscients de leur incertitude**, capables de combiner morphologie cellulaire, topologie des tissus et marges d'erreur garanties lors d'un changement d'hôpital ou d'organe.
2. **L'exploration en laboratoire de fenêtres thérapeutiques sélectives** : coupler des mécanismes de double vulnérabilité redox — comme l'axe PSTK, GPX4, TXNRD1 et glutathion — à des stratégies de bioactivation tumorale ciblée tout en cartographiant dès le départ les risques sur les organes sains comme le rein et le tube digestif.
3. **Des garanties mathématiques vérifiées par ordinateur** accompagnant directement les algorithmes d'IA biomédicale, notamment sur la stabilité des réseaux cellulaires et des faisceaux sur graphes.
4. **Un standard open-source contre les biais et les fuites de données en IA pour la biologie**, où chaque hypothèse est confrontée à des contrôles négatifs réels, des lignes de base simples et une critique indépendante impitoyable.

Merci pour votre écoute — et gardons toujours ce qui fait la beauté de la science : la curiosité, la rigueur, et l'esprit critique.
