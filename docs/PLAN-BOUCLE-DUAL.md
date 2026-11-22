# Plan — une boucle de type « autoresearch » sur le modèle dual

**Brouillon du 22 novembre 2026. Rien n'est enregistré. Rien n'a été exécuté sur un résultat.**
Écrit par un modèle de langage, à partir de quatre propositions et de quatre relectures sceptiques.
Non relu par un humain. Aucun fichier du dépôt n'a été modifié.

Vocabulaire : S = modèle statistique de Poisson ; M = modèle cellulaire (initiation r, croissance clonale g, conversion rho) ; D = modèle dual (S ajusté avec M en décalage).

---

## 0. En une page

- Douze propositions ont été faites sur quatre axes. Aucune ne survit telle qu'écrite. Cinq sont abandonnées. Six sont gardées après révision (deux ont été fusionnées).
- Une seule des six travaille sur les données du modèle dual lui-même (NHANES). Les autres vérifient un ingrédient de M ailleurs : clones sanguins, lignées en culture, table des tissus, table des tumeurs.
- Prédiction honnête pour l'ensemble : **aucun terme nouveau ne sera gardé dans M**. La valeur attendue est ailleurs : fermer des portes proprement, mesurer ce que la boucle fabrique à partir de rien, et dire quelles données manquent.
- Aucun dépôt Zenodo sur le « rééquilibrage du réseau des cellules cancéreuses » n'a été trouvé (quatre recherches indépendantes, toutes peu profondes ; absence non établie). On travaille à partir des éléments les plus proches : le recensement de bistabilité, le commutateur de méthylation du dépôt, la fixation de Moran, le complexe de co-mutation de E23.
- Les artefacts Claude du propriétaire ont été listés (23 titres) mais pas ouverts. Aucun titre ne parle de rééquilibrage. Rien n'en est repris ici.

---

## 1. Le but, dit honnêtement

### « Identifier les causes »

Ce que cela peut vouloir dire avec des données publiques :
- Dire qu'un facteur **va avec** la mort par cancer, à âge, sexe et tabac égaux (c'est ce que font S et M).
- Dire si ce facteur va **aussi** avec les autres morts. Si oui, il n'est pas propre au cancer.
- Dire si un ingrédient de M (croissance d'un clone, compétition, retour d'un état) se voit dans des données où on le mesure directement.

Ce que cela ne peut pas vouloir dire :
- Montrer qu'un facteur **cause** un cancer. Il faudrait un essai, un instrument génétique valide, ou une expérience. Nous n'en tenons aucun.
- Séparer r et rho. Les âges ne fixent que g et le produit r × rho (Heidenreich 1997 ; Brouwer 2017, doi 10.1371/journal.pcbi.1005431, cités dans `docs/COUPLAGES-MODELES-ASCENDANTS.md`).
- Parler d'un organe : le fichier public de mortalité ne donne que neuf groupes de causes.

### « Diagnostic préventif »

Ce que cela peut vouloir dire : décrire le risque **d'un groupe** de personnes, et dire quelle part d'une hausse d'incidence vient du dépistage.
Ce que cela ne peut pas vouloir dire : un test pour une personne, un âge de dépistage, un bénéfice. Il manque l'incidence par organe et par âge (non détenue), des mesures répétées, et des essais de dépistage.

### « Personnalisation du traitement »

Ce que cela peut vouloir dire : mesurer, sur un essai randomisé public, si la boucle retrouve une hétérogénéité **déjà publiée**, et combien elle en invente quand il n'y en a pas.
Ce que cela ne peut pas vouloir dire : un choix de traitement. Les essais publics tenus ou accessibles sont petits, anciens, ou déjà exploités par leurs auteurs. La boucle E4 n'a rien trouvé de fiable.

### « Rééquilibrage »

Dans M, un retour « cellule initiée → cellule normale » au taux q est le même terme qu'une mort ou une différenciation : beta devient beta + q. Il abaisse g et augmente la probabilité d'extinction du clone. Il ne touche ni r ni rho. (Dérivation faite par un modèle de langage, non vérifiée dans le code ni en Lean.)
Conséquence : NHANES ne pourra jamais distinguer « retour » et « mort cellulaire ». Aucun couplage de cet axe dans S ou D n'est proposé. Le dire est un résultat du plan.

**Règle de langage pour tous les tests :** pas de « cause », pas de « réversion », pas de « stratification pour le soin », pas de « rééquilibrable » dans un verdict.

---

## 2. Les six tests, dans l'ordre où les essayer

Critères de rang : (a) les données sont-elles déjà là ; (b) le test a-t-il une branche qui apprend quelque chose ; (c) touche-t-il le modèle dual ou un ingrédient de M ; (d) coût.

| Rang | Nom court | Question | Données | Verdict prédit | Temps (1 cœur) |
|---|---|---|---|---|---|
| 1 | `specificity` | Chaque facteur de S est-il propre à la mort par cancer ? | NHANES, détenu | tabac et revenu « partagés » ; 7 facteurs sur 10 sans réponse | 2 à 3 h |
| 2 | `clone-competition` | Un clone sanguin ralentit-il de la valeur exacte prévue par la compétition ? | Fabre 2022, détenu | SANS RÉPONSE (porte de puissance) | 1,5 à 2 h |
| 3 | `switchable-loci` | Un site vu dans deux états revient-il moins après une impulsion ? | GSE57342, détenu | la porte échoue | 1,5 h |
| 4 | `niche-count` | Une taille de niche publiée change-t-elle l'ordre des tissus ? | table Tomasetti, détenue | « ne peut pas se voir » | 0,5 à 1 h |
| 5 | `avoided-combination` | Porter une combinaison évitée dit-il plus que porter une combinaison rare ? | MSK-IMPACT 2017, détenu | porte SANS RÉPONSE | 1 à 2 h |
| 6 | `known-answer-trial` | Que trouve la boucle sur un essai dont la réponse est publiée ? | I-SPY2 (GEO), **non détenu** | rien de neuf ; mesure du bruit | 1,5 h + lecture préalable |

Des brouillons de pré-enregistrement existent pour les rangs 1, 2 et 3.

### Rang 1 — `specificity` (ancienne proposition « E27 », révisée)

- **Hypothèse.** Les facteurs que S associe à la mort par cancer sont de deux sortes. Certains vont autant avec les autres morts (revenu, largeur des globules rouges, albumine). Ils marquent un état général. Le test ne dit pas plus.
- **Où cela entre dans le modèle dual.** Dans S seulement : la même couche de Poisson (`cellmodel/dual.py` : intervalles, spline, `poisson_fit`) est réajustée cause par cause, les autres causes étant censurées. **M n'est pas touché.** L'étiquette obtenue **ne sert pas de porte** pour faire entrer une variable dans M.
- **Données.** `/mnt/data/xdev-cache/elenchus-geo/nhanes/pool/` : fichiers de mortalité liés 2019 (champ « cause principale », colonnes 17-19) et les fichiers déjà utilisés par E26. Vagues de développement seulement : 1999-2004 (11 490 personnes, 569 morts par cancer dans E26). Les personnes de 2005-2014 ne sont pas lues.
- **Harnais et métrique.** Dix facteurs dans un ordre fixe. Pour chacun : coefficient par écart-type sur la mort par cancer et sur la mort par toute autre cause ; différence Delta avec intervalle par rééchantillonnage des personnes. Une règle de décision ordonnée, « sans réponse » testé en premier. Lecture secondaire : accidents seuls.
- **Concurrent simple.** La lecture actuelle : un facteur compte si son coefficient sur la mort par cancer passe la barre. Le test ne gagne sa place que s'il change au moins une étiquette.
- **Verdict prédit.** Tabac : « partagé » (il cause aussi des morts cardiaques et respiratoires : c'est la preuve que l'étiquette n'est pas causale). Revenu, largeur des globules rouges, albumine : « partagés ». Les autres : sans réponse. Accidents seuls : sans réponse par construction (environ 80 morts en développement).
- **Ce que le test ne peut pas établir.** Aucune cause. Un contrôle négatif détecte un facteur commun, il ne l'enlève pas. La mort par accident n'est pas un contrôle valable pour le revenu, l'albumine ni la largeur des globules rouges (la fragilité cause des chutes ; 45 % des morts par accident avaient 65 ans ou plus à l'examen). Le fichier public remplace certaines causes par des valeurs synthétiques. Morts, pas diagnostics. Pas d'organe.
- **Objections du relecteur et réponses.**
  1. *L'accident n'est pas un contrôle négatif valable.* → Le contrôle principal devient « toute autre mort », lu comme un profil de spécificité. Pour chaque facteur, on écrit d'avance si l'hypothèse « ne peut pas le causer » est crédible. Pour le revenu et l'albumine : aucune cause valable dans ce fichier, résultat descriptif.
  2. *L'étiquette servirait de porte à M après avoir vu le contrôle verrouillé.* → Étiquettes calculées sur 1999-2004 seulement, et interdiction écrite de s'en servir comme porte.
  3. *Puissance surestimée.* → Environ 150 morts par accident au total, environ 80 en développement : déclaré sans réponse d'avance. La puissance est recalculée dans l'auto-test avant toute lecture.
  4. *Règles d'étiquettes qui se recouvrent.* → Une seule règle ordonnée. Le mot « spécifique » disparaît ; on écrit « non montré partagé ».
  5. *Valeurs synthétiques dans le fichier public.* → Phrase citée dans les limites ; liste des codes NCHS à lire et à citer avant enregistrement.
  6. *La table de randomisation mendélienne est décorative.* → Retirée du test. Elle devient une liste de lecture, avec règle de sélection fixée avant la recherche.
  7. *Rien n'utilise M.* → Dit en première ligne.

### Rang 2 — `clone-competition` (fusion de « P1 » et « R2 », révisée)

- **Hypothèse.** Dans un réservoir bien mélangé, chaque clone croît à son avantage moins la valeur sélective moyenne du réservoir : d ln x_i/dt = s_i − W. W se calcule sans paramètre libre à partir des croissances observées. Prédiction chiffrée : la croissance corrigée d'un clone baisse de **1,0** par unité de charge des clones concurrents.
- **Où cela entre.** Dans M, sur g : g deviendrait g − W(t). Rien n'entre dans S ni D : NHANES n'a aucune mesure de clone. C'est la vérification d'un ingrédient de M, dans le sang seulement.
- **Données.** `/mnt/data/xdev-cache/elenchus-geo/clones/fabre/MOESM5.xlsx` (fractions alléliques par visite) et `MOESM11.xlsx` (621 clones, 287 personnes, dont 176 avec 2 à 8 clones = 510 clones). Fabre et al. 2022, doi 10.1038/s41586-022-04785-z. Licence des fichiers supplémentaires non vérifiée.
- **Harnais et métrique.** Clones définis par les 621 entrées (personne, site) de MOESM11. Pente b de la croissance corrigée sur la charge des autres clones, effet fixe par gène. Rééchantillonnage des personnes. Boucles nulles : clones réattribués au hasard entre personnes, à gène égal. Auto-test d'abord, avec les vrais défauts plantés ; si la puissance est sous 0,8, aucune pente réelle n'est lue.
- **Concurrent simple.** Le nombre des autres clones ; la somme de leurs fractions alléliques ; l'âge à l'entrée.
- **Verdict prédit.** SANS RÉPONSE par la porte de puissance. Si la pente est lue : signe négatif, et la porte contre « somme des fractions » échoue (re-description du compte).
- **Ce que le test ne peut pas établir.** Que la compétition **cause** le ralentissement. Rien sur les tissus solides, rien sur une tumeur, rien sur le risque d'une personne. Un clone qui décline n'est pas un retour à l'état normal : « déclin, cause inconnue ». Ce n'est pas une réplication indépendante : la source parle déjà d'un « paysage oligoclonal de plus en plus compétitif », et Mon Père et al. 2026 (doi 10.1158/2159-8290.CD-25-0990) ajustent un modèle de compétition sur de telles trajectoires.
- **Objections du relecteur et réponses.**
  1. *Les lignes sont des mutations, pas des clones (1 046 mutations pour 621 clones ; somme de 2 × fraction jusqu'à 1,899).* → Unité = clone de MOESM11. Personnes exclues si la somme dépasse 1 ou si deux trajectoires sont indistinguables ; règle écrite avant toute pente.
  2. *L'algèbre de la charge « sans le clone lui-même » est fausse.* → L'expression exacte est dérivée dans le brouillon et doit rendre −1,000 sur un monde sans bruit.
  3. *Biais dans les deux sens (bruit sur les g_j, clones invisibles, sélection des clones détectés).* → Ces défauts sont plantés dans l'auto-test. Le verdict compare b à la valeur b* que rend un monde de compétition **avec** ces défauts, fixée avant l'exécution.
  4. *Trop peu de personnes pour un contrôle verrouillé.* → Pas de partage 60/40 : une exécution sur toutes les personnes éligibles, déclaré comme un écart à la règle de la boucle.
  5. *Zéros : 717 observations sur 4 292, 128 clones finissent sur un zéro.* → Règle de E22 (visites détectées) en principal, compte des clones concernés imprimé, lecture de sensibilité avec un plancher.
  6. *Le verdict « le déclin n'est pas du bruit » est circulaire sans profondeur de lecture.* → Retiré comme verdict. Les autres tables supplémentaires sont à lire pour chercher une profondeur.
  7. *Le lien avec le théorème isotherme est rhétorique.* → Dit tel quel : l'équation du réplicateur n'a pas besoin du théorème. Le mot « rééquilibrage » pour ce terme est une analogie du modèle de langage, pas un travail du propriétaire.
  8. *La cohorte Mack-Pershad n'a pas d'identifiant de personne.* → Abandonnée.

### Rang 3 — `switchable-loci` (ancienne « R1 », révisée)

- **Hypothèse.** Un site CpG vu haut dans certaines lignées et bas dans d'autres, rarement entre les deux, garde plus longtemps un état déplacé après une impulsion d'azacitidine qu'un site haut partout. Et cela dit plus que l'annotation déjà connue.
- **Où cela entre.** Nulle part dans S ou D. Pour M : un a priori sur l'existence d'un stade qui garde la mémoire d'une perturbation, en culture. Si la porte échoue, M reste inchangé.
- **Données.** `/mnt/data/xdev-cache/elenchus-geo/GSE57342_processed_data.txt.gz` (1,36 Go, 678 colonnes) et le manifeste GPL13534. Li et al. 2014, doi 10.18632/oncotarget.1782.
- **Harnais et métrique.** Prédicteur S_i construit sur 39 lignées de sein et d'ovaire, sans aucune lignée colorectale. Résultat : retour à 21 jours, définitions de G4g. **Un seul verdict : la porte.** Gain d'aire sous la courbe du modèle « annotation + S » sur le modèle « annotation », en laissant une lignée de côté à tour de rôle, contre 200 boucles nulles.
- **Concurrent simple.** Classe d'îlot CpG, type de sonde, région du gène, profondeur de déméthylation, bêta moyen entre lignées, appartenance à l'ensemble STAY de G4f.
- **Verdict prédit.** La porte échoue (gain sous 0,02). G4g a déjà montré que le retard est propre à la lignée.
- **Ce que le test ne peut pas établir.** Qu'un site est bistable dans une cellule : une puce moyenne des allèles et des cellules. Rien sur un retour vers un état normal, un tissu, une personne, un traitement. Une porte passée dirait « la classe de site prédit la mémoire d'une perturbation en culture », rien de plus.
- **Objections du relecteur et réponses.**
  1. *Les lignées verrouillées ont été choisies après avoir vu leurs résultats.* → Plus de choix : chaque lignée est laissée de côté à son tour, verdict sur la médiane. Les aires de G4g sont déclarées vues.
  2. *CACO2 échoue au plancher et est au plafond.* → Retirée de tout verdict.
  3. *Le modèle de base est trop faible.* → L'appartenance STAY est ajoutée. Les marques de G4h/G4k n'existent que pour HCT116 : le modèle est nommé « annotation seulement » et la conclusion est limitée d'autant.
  4. *S confond tissu et génotype.* → Sondes avec SNP, chromosome X et sondes à réactivité croisée exclues. Contrôle : S calculé sur l'ovaire seul et sur le sein seul doivent s'accorder, sinon SANS RÉPONSE.
  5. *Colonne « mock » imprécise.* → Colonne exacte nommée par lignée dans l'enregistrement (DLD1 et Lovo n'ont qu'un mock du jour 1).
  6. *H1 biaisé vers la confirmation.* → H1 devient une lecture sans verdict.
  7. *Vocabulaire.* → « rééquilibrable » et le taux de retour q sortent du texte des verdicts.

### Rang 4 — `niche-count` (ancienne « P3 », réduite à une lecture déclarée)

- **Hypothèse.** Le compte « cellules souches × divisions » ignore qu'une mutation doit d'abord prendre sa niche. Avec n cellules souches par niche et un mutant neutre, la valeur de Moran est 1/n. Question : cette correction change-t-elle l'ordre des tissus ?
- **Où cela entre.** Dans M, sur le terme d'initiation (contrainte sur r × rho de E24-b). Rien dans S ni D.
- **Données.** `/mnt/data/xdev-cache/elenchus-geo/tomasetti/tomasetti-vogelstein-table-s1.tsv` (31 lignes, transcription non officielle). Tailles de niche : côlon n = 7, intervalle 5-10 (Nicholson 2018, doi 10.1016/j.stem.2018.04.020) ; 5-6 (Baker 2014, doi 10.1016/j.celrep.2014.07.019). Sang : 50 000 à 200 000 cellules souches actives (Lee-Six 2018, doi 10.1038/s41586-018-0497-0), contre 1,35e8 dans la table.
- **Harnais et métrique.** L'auto-test passe d'abord et il lie : on plante un monde où le risque suit le compte corrigé, avec seulement les lignes corrigées. Si le harnais ne préfère pas le compte corrigé dans 80 % des tables simulées, le point est clos **sans lire la corrélation réelle**. Sinon : corrélation de rang entre risque et compte, familles de tissus comme unité. Deux corrections rapportées à part : (a) facteur 1/7 sur les 3 lignes colorectales ; (b) nombre de cellules souches du sang, comme correction du compte lui-même.
- **Concurrent simple.** Le compte brut de la table.
- **Verdict prédit.** « Ne peut pas se voir avec 3 lignes corrigées ». Vocabulaire limité à « échoue à la porte » / « ne peut pas se voir ».
- **Ce que le test ne peut pas établir.** Rien sur une personne. Rien sur 23 des 31 lignes, gardées au facteur 1 par hypothèse explicite. Un résultat négatif ne dit pas que l'architecture est sans effet.
- **Objections et réponses.** Seules 8 lignes bougent, d'un décalage presque constant → une seule variante (neutre, n = 7 ; sensibilité 5 et 10). Deux corrections mélangées → séparées. Intestin grêle « par analogie » → exclu du principal. Partie 2 non identifiable → supprimée. Recensement des amplificateurs sur-interprété → sa portée est dite : graphes non pondérés, mise à jour mort-Naissance, sélection faible, N ≤ 10 ; il ne permet pas de dire qu'une crypte « ne peut que supprimer ». DOI de Tomasetti 2015 à vérifier avant toute barre chiffrée.
- **Sous-produit utile.** Une table sourcée des tailles de niche, proposée au propriétaire (pas écrite dans `cellmodel/tissues.json` par le flux).

### Rang 5 — `avoided-combination` (ancienne « T-A », révisée)

- **Hypothèse.** Une tumeur qui porte une combinaison de gènes que la cohorte évite, alors que chaque sous-combinaison est tolérée (non-face minimale du complexe de E23), diffère par le **site du prélèvement séquencé** d'une tumeur de même nombre de mutations. Et cette condition topologique dit plus que « porte une combinaison rare ».
- **Où cela entre.** Nulle part dans M : la table des tumeurs n'a ni lien avec NHANES ni âge. C'est une **régression avec décalage au niveau de la tumeur**, pas un modèle dual : il n'y a pas de moitié mécaniste.
- **Données.** `/mnt/data/xdev-cache/elenchus-geo/comut/msk_impact_2017/` (Zehir 2017, doi 10.1038/nm.4333). 9 822 patients sans gliome ; 4 456 premiers prélèvements métastatiques sur 10 336 (un gliome n'a aucun prélèvement métastatique). 463 porteurs de A > 0, 487 de R > 0.
- **Harnais et métrique.** Décalage : type de cancer, panneau, strates exactes du nombre de gènes mutés (0 à 8, 9+), charge mutationnelle, pureté avec indicateur de valeur manquante. Variables en excès par rapport à 200 tables « curveball » stratifiées par type. Porte : A ajoute-t-il à R (rapport de vraisemblance ≥ 3,84 sur le contrôle verrouillé) ? Boucles nulles par permutation dans type × classe de nombre de mutations.
- **Concurrent simple.** R : le nombre de triplets et quadruplets rares portés, sans condition topologique.
- **Verdict prédit.** Porte SANS RÉPONSE : en codage 0/1, seules 24 tumeurs diffèrent entre A et R, contre un plancher de 200. C'est connaissable aujourd'hui. Le test ne vaut qu'une exécution courte, pour l'écrire dans le registre.
- **Ce que le test ne peut pas établir.** Ni cause, ni pronostic, ni cible. Le site du prélèvement n'est pas le stade. Une combinaison absente n'est pas montrée létale (van de Haar 2019, doi 10.1016/j.cell.2019.05.005 ; contenu de mémoire, non vérifié).
- **Objections et réponses.** Porte entre deux variables presque identiques → test sur la partie discordante, avec plancher. Nombre de mutations non contrôlé là où sont les porteurs (380 sur 475 ont 5 gènes ou plus) → strates exactes. Pas de référence pour « évité » → excès par rapport au « curveball » stratifié. « État de progression » → remplacé partout par « site du prélèvement ». « Modèle dual » → retiré du nom. Effet minimal détectable → à calculer dans l'auto-test (plancher grossier : rapport de cotes vers 1,5).

### Rang 6 — `known-answer-trial` (ancienne « E29 », révisée ; demande une décision)

- **Hypothèse.** Sur un essai randomisé public dont les auteurs ont déjà publié les prédicteurs de réponse, la boucle retrouve-t-elle ce qui est publié, et que fabrique-t-elle à partir de rien ?
- **Où cela entre.** Nulle part dans le modèle dual existant : autre maladie, autre critère. S, M et D n'y partagent que leurs noms. C'est un **exercice de harnais**.
- **Données.** **Non détenues.** GEO GSE194040 (I-SPY2 ; 987 patientes, 10 bras, réponse complète à la chirurgie ; Wolf et al. 2022, doi 10.1016/j.ccell.2022.05.005). Aucune mention de licence vue sur la fiche.
- **Harnais et métrique.** Perte logarithmique hors pli. Un changement par étape : H0 logistique (bras + HR + HER2 + MammaPrint) ; H0′ même modèle, autre lien ; H1 ajoute un score de prolifération ; H2 bras × prolifération. Permutation des bras dans la **vraie** strate de randomisation ; type de puce en covariable.
- **Concurrent simple.** HR, HER2 et classe MammaPrint tels que donnés.
- **Verdict prédit.** Rien de gardé. Mesure de ce que quatre essais produisent sans signal.
- **Ce que le test ne peut pas établir.** Aucun choix de traitement. Critère de substitution, pas de survie. Données déjà fouillées par leurs auteurs (plus de 11 schémas). Le lien « réponse = extinction d'un clone » par la formule de Moran est une analogie, non testée ici.
- **Objections et réponses.** Trois changements confondus dans H1 → une étape, un changement. Concurrent manquant → MammaPrint. Null invalide → strates réelles, à lire dans l'article de conception de l'essai. Puissance (69 patientes sous pembrolizumab) → ce bras devient descriptif ; contrastes limités aux trois plus grands bras. Titre → « personnalisation » retiré.
- **Avant tout téléchargement :** lire les conditions de GEO, la déclaration de données de Wolf 2022, l'article de conception de l'essai et la seconde publication attachée (PMID 40905691).

### Propositions abandonnées

| Proposition | Raison |
|---|---|
| **T-B** — Mapper sur les profils de mutation | Aucune branche n'apprend quelque chose. Mauvais type de données (les succès publiés utilisent l'expression). Algorithme sous-spécifié. Répète la direction d1 de la Partie I, déjà perdue par Mapper en simulation. |
| **T-C** — « excès de vides » par tissu | Le nombre topologique est nul dans au moins neuf types sur seize. Quatre tissus utilisables : la plus petite valeur p possible est 0,083. Sans réponse par construction. La partie groupée répète la porte T2 de E23, déjà réfutée. À garder en une ligne d'addendum à E23, sans verdict. |
| **R3** — retour du transcriptome après l'impulsion | Trop peu de points tardifs appariés (environ 3 lignées verrouillées). Estimateur biaisé dans les deux sens, sans réplicat. Pas de référence normale. Données non détenues. |
| **P2** — clone exponentiel contre clone limité par son bord | Revient à comparer une loi de puissance et une exponentielle sur des âges, ce que l'auto-test de E24 a déjà montré impossible. La partie B n'est pas aveugle. À garder comme note d'identifiabilité en simulation seulement, si le propriétaire le veut. |
| **E28** — incidence de registre et facteur de détection de 1990 | Aucune donnée détenue ; chaque voie demande l'accord ou la signature du propriétaire. Refait, avec un modèle plus faible, des travaux publiés (Etzioni 2002, doi 10.1093/jnci/94.13.981 ; Draisma 2009, doi 10.1093/jnci/djp001). Devient une **demande de données** (section 4). |
| **Lecture MTP** (dans P1) et **verdict Q3** (dans R2) | Pas d'identifiant de personne ; pas de profondeur de lecture. |
| **Table de signes de randomisation mendélienne** (dans E27) | Quatre articles choisis à la main ; un seul lu jusqu'à son résultat génétique. Devient une liste de lecture. |

---

## 3. La règle de la boucle

Reprise de `protocol/PREREG-autoresearch.md`, adaptée à des tests de natures différentes.

1. **Harnais fixe.** Chaque test a son harnais, écrit avant l'exécution. La boucle ne le modifie pas. Tout changement est un amendement daté, avant l'exécution.
2. **Une métrique par test.** Un seul nombre décide. Les autres sont des lectures sans verdict.
3. **Ordre fixe.** Rangs 1 à 6. Un test n'attend pas le résultat d'un autre, sauf le rang 6, qui attend une décision.
4. **L'auto-test d'abord, et il lie.** Monde simulé avec effet planté, monde sans effet, puissance. Si la puissance est sous 0,8, le test est déclaré SANS RÉPONSE et **le résultat réel n'est pas lu**.
5. **Barre « garder si mieux ».** Un terme est GARDÉ seulement si : (i) il passe sa barre sur le développement ; (ii) il bat son concurrent simple (la « porte de la Partie I ») ; (iii) il est retrouvé sur le contrôle verrouillé, même signe, rapport de vraisemblance ≥ 3,84 ou équivalent enregistré ; (iv) il dépasse le 95e centile des boucles nulles. Une égalité avec le concurrent simple est un échec.
6. **Contrôle verrouillé, lu une fois.** Rang 1 : personnes de 2005-2014, non lues du tout. Rang 5 : 40 % des tumeurs. Rangs 2, 3, 4 : trop peu d'unités indépendantes pour un verrou ; écart déclaré, remplacé par la validation croisée par personne, par lignée ou par famille de tissus, et par les boucles nulles.
7. **Boucles nulles.** 200 rejouements par test (20 au moins si le coût l'impose, déclaré). On rapporte la part des boucles nulles qui « gardent » quelque chose.
8. **Ce que « gardé » permet.** Une ligne au registre des affirmations, au niveau de preuve du test. **Aucune entrée automatique dans M.** Une entrée dans M demande un test à part sur NHANES, avec les personnes verrouillées encore non lues.
9. **Règle d'arrêt.** La boucle s'arrête : après le rang 6 ; ou dès que deux tests de suite finissent SANS RÉPONSE par leur propre porte de puissance (le manque est alors dans les données, pas dans les idées) ; ou au premier garde-fou K1/K2 en échec (somme de contrôle, reproduction d'un résultat antérieur). Pas de seconde exécution avec d'autres réglages.
10. **Compte des essais.** Six tests, au plus huit verdicts. Le bilan final donne le nombre de verdicts lus et le nombre attendu de faux positifs à 5 %.
11. **Machine.** Un cœur, après la fin des longs calculs en cours (E24-b). Aucun des six ne dépasse trois heures.
12. **Journal non édité. Aucune affirmation clinique.**

---

## 4. Ce qui demande la décision du propriétaire, ou des données non détenues

**Décisions**
1. Enregistrer ou non les trois brouillons ; leur donner un numéro (E27 et suivants semblent libres, à vérifier) ; qui les relit.
2. Accepter ou non l'écart à la règle du contrôle verrouillé pour les rangs 2, 3 et 4.
3. Rang 6 : télécharger ou non GSE194040, après lecture des conditions.
4. Où se trouve le travail sur le « rééquilibrage du réseau des cellules cancéreuses » ? Aucun dépôt trouvé. Un DOI, ou le lien de l'artefact, suffirait. L'artefact « Oncologie, épigénétique et personnalisation : bilan du programme » a été vu dans la liste mais pas ouvert.
5. Proposer ou non la table des tailles de niche et les chiffres de fission des cryptes comme nouveaux champs de `cellmodel/tissues.json`.

**Données non détenues**
| Donnée | Pour quoi | Obstacle |
|---|---|---|
| Incidence par organe, âge et année (CI5plus, SEER) | Le résultat qui manque le plus (`docs/MODELE-DUAL.md`, section 4) | CI5plus : usage de recherche avec citation, extraction systématique interdite sans accord écrit (https://ci5.iarc.who.int/ci5plus/). SEER : accord à signer en personne (https://seer.cancer.gov/data/access.html). |
| Statistiques résumées de randomisation mendélienne (OpenGWAS) | Seule voie publique vers un instrument causal | Compte personnel et jeton de 14 jours (https://api.opengwas.io/api/). Repli : GWAS Catalog (https://www.ebi.ac.uk/gwas/docs/about). |
| Fichier patient de MSK-IMPACT 2017 (survie, sexe, tabac) | Second critère pour le rang 5 | Non détenu ; attributs listés sur https://www.cbioportal.org/api/studies/msk_impact_2017/clinical-attributes |
| Grande table pan-cancer (AACR GENIE) | Un nombre topologique par tissu | Conditions d'accès à vérifier ; même alors, dix tissus ne donnent pas de puissance. |
| Expression de patients avec survie (TCGA) | Seule version informative de Mapper | Nouvelle acquisition, nouveau pré-enregistrement. |
| Arbres de clones (phylogénies) | Résumés topologiques d'arbres | Aucun arbre détenu. |
| Profondeur de lecture des clones de Fabre | Modèle de bruit du rang 2 | À chercher dans les autres tables supplémentaires. |
| Tailles de clones au cours du temps dans un épithélium en feuillet | Vrai test de la croissance par le bord | Non détenu. |
| Essais randomisés récents (Project Data Sphere, Vivli, YODA) | Personnalisation | Demande écrite, examen au cas par cas. |

**À vérifier avant tout enregistrement**
- Liste des codes de cause NCHS (004 = accidents : de mémoire, non vérifié ; 002 = cancer : confirmé dans le dépôt).
- Licence des fichiers supplémentaires de Fabre 2022.
- DOI de Tomasetti et Vogelstein 2015 et la corrélation publiée d'environ 0,8.
- Liste des sondes à réactivité croisée de la puce 450K, avec son DOI.

---

## 5. Sources

« Vérifié » : existence et sujet contrôlés par PubMed ou Crossref pendant ce flux. La plupart n'ont été lues qu'au résumé.

**Travaux du propriétaire (Zenodo ; métadonnées et résumés seulement)**
- Topologie : https://doi.org/10.5281/zenodo.23283365 ; https://doi.org/10.5281/zenodo.23244556
- Bistabilité : https://doi.org/10.5281/zenodo.24131124 ; https://doi.org/10.5281/zenodo.23867827
- Sélection sur graphes, fixation de Moran : https://doi.org/10.5281/zenodo.23722593 ; https://doi.org/10.5281/zenodo.23722607 ; https://doi.org/10.5281/zenodo.23660071 ; https://doi.org/10.5281/zenodo.23653850
- Recherche avec points de contrôle apoptotiques : https://doi.org/10.5281/zenodo.23640856

**Rang 1**
- Lipsitch et al. 2010, contrôles négatifs : https://doi.org/10.1097/EDE.0b013e3181d61eeb (titre vérifié)
- Lawlor et al. 2016, triangulation : https://doi.org/10.1093/ije/dyw314 (non vérifié)
- Schuemie et al. 2018, calibration empirique : https://doi.org/10.1073/pnas.1708282114 (non vérifié)
- Fichiers publics de mortalité liés, valeurs synthétiques : https://www.cdc.gov/nchs/data-linkage/mortality-public.htm
- Liste de lecture : Larsson 2020 https://doi.org/10.1371/journal.pmed.1003178 (vérifié) ; Vithayathil 2021 https://doi.org/10.1371/journal.pmed.1003706 (titre vérifié) ; Haycock 2017 https://doi.org/10.1001/jamaoncol.2016.5945 (non vérifié) ; Ji https://doi.org/10.1002/ijc.33780 (daté 2021 par Crossref)

**Rang 2**
- Fabre et al. 2022 : https://doi.org/10.1038/s41586-022-04785-z (vérifié, PMID 35650444)
- Mon Père et al. 2026 : https://doi.org/10.1158/2159-8290.CD-25-0990 (vérifié)
- Watson et al. 2020 : https://doi.org/10.1126/science.aay9333 (cité dans le dépôt ; non revérifié)
- Lee-Six et al. 2018 : https://doi.org/10.1038/s41586-018-0497-0
- Robertson et al. 2022 : https://doi.org/10.1038/s41591-022-01883-3

**Rang 3**
- Li et al. 2014 (GSE57342) : https://doi.org/10.18632/oncotarget.1782 (vérifié, PMID 24583822)
- Yang et al. 2014 (GSE51810) : https://doi.org/10.1016/j.ccr.2014.07.028 (non vérifié)
- Huang, Ernberg, Kauffman 2009 : https://doi.org/10.1016/j.semcdb.2009.07.003 (non vérifié)
- Huang et Kauffman 2013 : https://doi.org/10.1016/j.semcancer.2013.06.003 (non vérifié)
- Bizzarri et al. 2020 : https://doi.org/10.1016/j.drudis.2020.01.021 (non vérifié)
- Groupe Cho, réversion par réseaux booléens (résumés) : https://doi.org/10.1186/s12918-016-0341-9 ; https://doi.org/10.1002/advs.202207322 ; https://doi.org/10.1002/advs.202402132
- GEO : https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE57342

**Rang 4**
- Nicholson et al. 2018 : https://doi.org/10.1016/j.stem.2018.04.020 (texte intégral local)
- Baker et al. 2014 : https://doi.org/10.1016/j.celrep.2014.07.019 (vérifié ; texte intégral local)
- Nowak, Michor, Iwasa 2003 : https://doi.org/10.1073/pnas.2535419100
- Vermeulen et al. 2013 : https://doi.org/10.1126/science.1243148
- Hindersin et al. 2016 : https://doi.org/10.1186/s13062-016-0140-7
- Tomasetti et Vogelstein 2015 : https://doi.org/10.1126/science.1260825 (**de mémoire, non vérifié**)

**Rang 5**
- Zehir et al. 2017 : https://doi.org/10.1038/nm.4333
- Canisius et al. 2016 : https://doi.org/10.1186/s13059-016-1114-x (titre vérifié)
- van de Haar et al. 2019 : https://doi.org/10.1016/j.cell.2019.05.005 (existence vérifiée, PMID 31150618)
- Alfaro-Murillo et al. 2023 : https://doi.org/10.1016/j.mbs.2023.109091 (existence vérifiée, PMID 37996064)
- Mina et al. 2017 : https://doi.org/10.1016/j.ccell.2017.06.010

**Rang 6**
- Wolf et al. 2022 : https://doi.org/10.1016/j.ccell.2022.05.005 (vérifié)
- Kent et al. 2020, déclaration PATH : https://doi.org/10.7326/M18-3667 (vérifié)
- GEO : https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194040

**Propositions abandonnées**
- Nicolau, Levine, Carlsson 2011 : https://doi.org/10.1073/pnas.1102826108 ; Kibisi et al. (non relu par les pairs) : https://www.alphaxiv.org/abs/2607.15022 ; Rabadan et al. 2020 : https://doi.org/10.1038/s41467-020-17659-7
- West et al. 2021 : https://doi.org/10.1038/s41467-021-22123-1 ; Noble et al. 2022 : https://doi.org/10.1038/s41559-021-01615-9 (tous deux vérifiés)
- Etzioni et al. 2002 : https://doi.org/10.1093/jnci/94.13.981 ; Draisma et al. 2009 : https://doi.org/10.1093/jnci/djp001 (vérifiés)

**Dans le dépôt (lecture seule)**
`docs/MODELE-DUAL.md`, `docs/COUPLAGES-MODELES-ASCENDANTS.md`, `protocol/PREREG-autoresearch.md`, `protocol/PREREG-E25-couplings-from-below.md`, `protocol/AMENDMENTS.md`, `results/dual_model_log.txt`, `results/comutation_topology_log.txt`, `results/confirm_other_lines_log.txt`, `results/clone_growth_measured_log.txt`, `results/organs_stem_cells_log.txt`, `results/d1_mapper.json`.

Mention exigée par l'outil Consensus, utilisé par les étapes précédentes : « Create or connect a free Consensus account to return more than 3 results per search in Claude Code.: https://consensus.app/sign-up/?utm_source=claude_code&auth=claude_code »
