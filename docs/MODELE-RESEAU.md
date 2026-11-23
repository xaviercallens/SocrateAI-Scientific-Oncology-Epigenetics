# Un troisième modèle : l'organe comme réseau de cellules, avec le système immunitaire

*22 novembre 2026. Proposition écrite avant tout calcul ; les trois tests E38, E39 et E40 ont été lancés depuis (résultats en section 7 bis, 23 novembre 2026).
Rédigé par un modèle de langage (Claude) à la demande de Xavier Callens, à partir de trois
revues de littérature et d'une recherche de données faites le même jour par des agents ; non
relu par une personne. Aucune affirmation clinique ou thérapeutique.*

## 1. La question

Le programme a deux modèles :

- **M**, le modèle des cellules (initiation r, croissance du clone g, conversion ρ) ;
- **S**, le modèle statistique (Poisson, courbe d'âge), et leur couche duale **D**.

La demande est un troisième modèle **R**, entre les deux. Il considère un organe comme un réseau
de types de cellules : cellules souches, clone initié, cellules immunitaires, stroma. Le cancer
y serait une perte d'équilibre de ce réseau. Le système immunitaire y détruit des cellules
tumorales, et l'immunothérapie y renforce cette destruction. La topologie (nombres de Betti)
pourrait décrire la forme du réseau dans le tissu.

## 2. Ce que nos propres travaux imposent déjà

Avant toute idée nouvelle, six résultats du programme fixent les contraintes.

| Travail | Ce qu'il dit | Contrainte pour R |
|---|---|---|
| E25 (C-046) | Le déclin du thymus sous la forme de Palmer et coll. (α = 0,044 par an) est **rejeté** dans M (rapport de vraisemblance 45,0 contre un rythme libre). Lymphocytes et rapport neutrophiles/lymphocytes n'ajoutent rien (0,31 et 0,03). | Refaire la même chose sur les mêmes données serait un test déjà perdu. R doit prédire quelque chose de **différent**. |
| E37 (C-058) | Sur 32 marqueurs sanguins, les lymphocytes seuls donnent a = −0,018, rapport 0,18. | Une numération ne mesure pas, ou mal, la surveillance immunitaire des tumeurs. |
| Volet I, E23 | Les nombres de Betti des données génomiques ne font pas mieux qu'un comptage simple (β₂ : z = +3,8 ; quatuors : z = −5,0). | Toute mesure topologique doit battre une référence sans topologie, fixée d'avance. |
| Étude TDA v3 (conversation du 9 août au 7 novembre) | Un réseau permuté, sans biologie, a un β₁ d'environ 70, contre 5,5 pour un réseau structuré : β₁ mesure d'abord la décorrélation. Sous des comptages réalistes, l'avantage topologique disparaît (0,74 contre 0,72). | β₁ doit être corrigé par un nul de même densité ; le nul doit être échangeable (règle H-C). |
| Étude de suivi D2 | L'homologie persistante n'est pas plus **puissante**, elle est plus **spécifique** : sur un gradient sans boucle, la référence spectrale signale une structure dans 100 % des cas et H₁ dans 3 % ; sur une vraie boucle, H₁ atteint 97 %. | La topologie doit servir à poser une question de **forme** (« y a-t-il un anneau ? »), pas à prédire mieux. |
| Revue du 9 août | Les boucles d'un réseau de régulation (p53–MDM2, horloge, NF-κB) sont la vie, pas la maladie : faire tendre β₁ vers 0 n'est pas un but thérapeutique. | Aucune « cible » topologique. Un nombre de Betti décrit un tissu ; il ne se soigne pas. |

## 3. Ce que dit la littérature (lue ce jour, résumés au moins)

**Modèles immunité–tumeur.**

- **Proie–prédateur, immuno-édition.** Le modèle proie–prédateur (Kuznetsov 1994,
  [doi](https://doi.org/10.1007/BF02460644)) et les trois phases de l'immuno-édition, élimination,
  équilibre et échappement (Dunn 2004, [doi](https://doi.org/10.1146/annurev.immunol.22.012703.104803)),
  décrivent un équilibre stable à faible charge tumorale, qui peut basculer.
- **Recrutement immunitaire.** Wilkie et Hahnfeldt 2013 ([doi](https://doi.org/10.1098/rsfs.2013.0010)) :
  l'échappement viendrait plus d'un recrutement immunitaire qui baisse que d'une résistance qui
  monte.
- **Trop de paramètres pour nos données.** Ces modèles ont 6 à 20 vitesses, impossibles à
  identifier avec des décès par âge.

**Circuits de tissu.**

- **Stabilité d'un tissu.** Zhou et coll. 2018 ([doi](https://doi.org/10.1016/j.cell.2018.01.015))
  et Adler et coll. 2018 ([doi](https://doi.org/10.1073/pnas.1714377115)) : un tissu fait de deux
  types de cellules n'est stable que s'il a une capacité d'accueil limitée et un rétrocontrôle
  négatif.
- **Bistabilité.** Adler et coll. 2020 ([doi](https://doi.org/10.1016/j.isci.2020.100841)) : le
  circuit est bistable et bascule sous un stress prolongé. C'est l'intuition « le cancer
  déstabilise le réseau », sous une forme mathématique précise.
- **Signaux d'alerte avant la bascule.** Chen et coll. 2012 ([doi](https://doi.org/10.1038/srep00342)) :
  la variance et la corrélation montent avant un basculement. Il faut des mesures répétées sur
  les mêmes personnes.

**Immunité et courbe d'âge.**

- **Seuil immunitaire.** Palmer et coll. 2018 ([doi](https://doi.org/10.1073/pnas.1714478115))
  proposent un seuil d'échappement immunitaire qui baisse avec le thymus. Les auteurs disent
  eux-mêmes que les courbes d'incidence ne le séparent pas du modèle à étapes. Le modèle a été
  contesté (lettre de Mortazavi, [doi](https://doi.org/10.1073/pnas.1802507115)).
- **Diversité des lymphocytes T.** Zahid et coll. (préprint, non relu par des pairs ;
  [doi](https://doi.org/10.1101/2024.10.21.619470)) : la diversité baisse avec l'âge, environ
  11 ans plus tard chez les femmes, ce qui aide à séparer mutations et immunité.

**Immunodépression : les réponses connues.**

- **Greffés.** Chez 175 732 greffés (Engels 2011, [doi](https://doi.org/10.1001/jama.2011.1592)),
  le risque de cancer est multiplié par 2,10, mais par 7,5 pour les lymphomes et 4,7 pour le
  rein.
- **Personnes vivant avec le VIH.** Chez 448 258 personnes (Hernández-Ramírez 2017,
  [doi](https://doi.org/10.1016/S2352-3018(17)30125-X)), il est multiplié par 1,69, et par 498
  pour le sarcome de Kaposi.
- **Ce qui ne change pas.** La méta-analyse de Grulich 2007 ([doi](https://doi.org/10.1016/S0140-6736(07)61050-2))
  conclut, selon le résumé : les cancers épithéliaux les plus fréquents n'augmentent pas.

**Immunothérapie.** Butner et coll. 2021 ([doi](https://doi.org/10.7554/eLife.70130)) :
- un modèle à trois paramètres (croissance, infiltration immunitaire, amplification par le
  médicament), calé sur 189 patients sous anti-PD-1 ou anti-PD-L1 ;
- l'immunothérapie y agit comme un multiplicateur de l'efficacité immunitaire.

**Topologie des tissus.**

- **Une vingtaine d'articles retrouvés.**
  - Le signal le plus net (Samorodnitsky 2026, [doi](https://doi.org/10.1016/j.patter.2025.101456))
    vient de 38 patientes, avec une échelle choisie sur la plus petite p-valeur.
  - **Aucune étude** ne montre, sur une cohorte indépendante, qu'un nombre de Betti prédit la
    survie mieux que la densité de cellules immunitaires.
- **Le modèle de méthode à suivre** vient du rein (Li 2026, [doi](https://doi.org/10.1681/ASN.0000000889)) :
  - une mesure de graphe des lymphocytes, ajustée sur leur densité ;
  - une validation externe (indice C 0,78).

## 4. Le lien qui rend le modèle utile

Les réponses connues de l'immunodépression disent une chose précise : quand l'immunité tombe,
le risque monte surtout pour des cancers dus à des virus. Les cancers épithéliaux fréquents,
qui font l'essentiel des décès par cancer, montent peu ou pas.

Un modèle R correct doit donc **prédire** que, pour les décès par cancer tous organes confondus,
une variation ordinaire de l'immunité dans la population change peu le risque. C'est ce que
nous avons observé dans E25 et E37. Ces résultats nuls ne seraient alors plus un échec à
expliquer, mais une prédiction du modèle à vérifier. Elle reste fausse si le modèle, calé sur
les greffés et le VIH, prédit un effet que nos tests auraient dû voir.

## 5. Le modèle proposé : R, en trois étages

### Étage 1 — R-pop : le réseau réduit à une marge de stabilité (ajustable sur la population)

Pour l'organe *k*, le réseau (souches, clone, immunité, stroma) est résumé par un seul nombre :
sa **marge de stabilité** m_k. C'est la part des clones initiés que le réseau éteint avant qu'ils
ne deviennent visibles.

```
h_k(a) = h_k^M(a) × [1 − s_k · E(a)]
```

- **h_k^M(a)** est le risque du modèle des cellules M pour l'organe *k*, inchangé.
- **E(a)** ∈ [0, 1] est la force du contrôle immunitaire à l'âge *a*. Elle vaut 1 chez une
  personne immunocompétente de référence et 0 sans contrôle.
- **s_k** ∈ [0, 1] est la **sensibilité immunitaire** de l'organe : la part du risque que
  l'immunité retire.

**Ce qui fixe s_k, avant toute donnée de mortalité.** Une immunodépression E → E_d multiplie le
risque par

```
SIR_k = (1 − s_k E_d) / (1 − s_k).
```

Avec E_d proche de 0, on obtient s_k = 1 − 1/SIR_k. Exemples :
- greffés, tous cancers : SIR 2,10, donc s ≈ 0,52 ;
- lymphome non hodgkinien : SIR 7,54, donc s ≈ 0,87 ;
- poumon : SIR 1,97, donc s ≈ 0,49.

Le VIH (SIR 1,69 tous cancers) donne une seconde estimation indépendante. Le tabac et les
virus confondent ces SIR ; l'écart entre les deux sources mesure ce biais.

Ce sont des valeurs **publiées et extérieures** : R-pop n'ajoute aucun paramètre libre au
modèle dual. Tout est fixé avant de regarder nos décès.

**Ce que R-pop prédit sur nos données.**
- Une variation de E d'un écart-type dans la population générale fait varier le risque de
  s · ΔE / (1 − s E).
- Avec ΔE inconnu, R-pop prédit une borne : si la variation de la numération reflétait toute la
  variation de E, l'effet attendu serait d'au plus tant. E25 et E37 fixent une borne supérieure
  observée.
- Le test confronte les deux.

**Identifiabilité.**
- s_k est fixé de l'extérieur.
- E(a) n'est pas identifiable à partir des seuls décès. Il ne peut être que mesuré : idéalement
  par la diversité des lymphocytes T ou les cellules estimées par méthylation, à défaut par la
  numération.
- C'est la contrainte principale, et elle est écrite ici avant tout calcul.

### Étage 2 — R-tissu : la forme du réseau dans la tumeur (là où vivent les nombres de Betti)

Les nombres de Betti ne se calculent pas sur une prise de sang. Il faut des positions de
cellules dans un tissu.

**Les nombres de Betti, en cinq phrases.**
1. Chaque cellule est un point. On fait grossir un disque autour de chaque point.
2. **β₀** compte les îlots séparés, par exemple des amas de lymphocytes.
3. **β₁** compte les anneaux au centre vide, par exemple des lymphocytes qui encerclent un nid
   tumoral sans y entrer.
4. **β₂** compte les cavités fermées, qui n'existent qu'en 3D.
5. L'homologie « persistante » note sur quelle gamme de tailles de disques chaque îlot ou anneau
   existe : ce qui dure est une vraie structure, ce qui disparaît vite est du bruit.

**Pourquoi c'est le bon usage, d'après nos propres résultats.** L'étude de suivi D2 a montré
que H₁ est spécifique des boucles. « Lymphocytes en anneau autour d'un nid tumoral, sans y
entrer » est précisément une question de boucle. C'est l'image de l'immunité *exclue*, distincte
de l'immunité *infiltrante* et du « désert » immunitaire. C'est le seul endroit où la topologie
a une chance de dire quelque chose que la densité ne dit pas.

**Hypothèse proposée, réfutable** (à pré-enregistrer, non lancée) :

> Dans METABRIC en cytométrie de masse (693 tumeurs du sein, licence CC BY 4.0), la persistance
> totale de H₁ des lymphocytes T CD8⁺ prédit la survie spécifique au-delà de :
> - la densité de CD8⁺ et de toutes les cellules immunitaires ;
> - un score de mélange tumeur–immunité ;
> - la fonction K de Ripley aux mêmes échelles ;
> - l'âge, le stade, le grade, les récepteurs aux œstrogènes et HER2.
>
> Conditions fixées d'avance :
> - échelles de 10 à 60 µm ;
> - persistance corrigée par un nul de placement au hasard de même densité, échangeable au sens
>   de la règle H-C ;
> - coefficient figé, puis un seul test de réplication sur la cohorte de Bâle/Zurich
>   (281 patientes avec survie, licence CC BY).
>
> L'hypothèse est réfutée si, sur Bâle/Zurich, l'intervalle à 95 % du rapport de risque contient 1
> ou si l'indice C gagne moins de 0,01.

**Contrôles imposés par nos erreurs passées.**
- **Contrôle positif.** Un anneau planté dans des tissus simulés doit être retrouvé, et un
  gradient sans anneau ne doit pas être signalé (spécificité, D2).
- **Contrôle négatif.** Les étiquettes de cellules sont permutées dans chaque image (nul
  échangeable).
- **Calibration.** Le test est déclaré invalide si la calibration sous H₀ dépasse 0,08.

### Étage 3 — R-thérapie : l'immunothérapie comme multiplicateur

Dans R, un inhibiteur de point de contrôle fait passer E à E·(1 + μ) dans la tumeur (forme de
Butner). Le modèle prédit que la réponse dépend de la présence de cellules immunitaires à
amplifier :
- tumeur infiltrée > tumeur où l'immunité est exclue > désert immunitaire ;
- une tumeur où l'immunité est exclue en anneau devrait répondre moins qu'une tumeur infiltrée,
  à densité égale.

**Données.**
- **IMvigor210** (atézolizumab, cancer urothélial, 347 patients dans cBioPortal) : licence
  CC BY 3.0, redistribution permise avec attribution. Réponse, survie et charge mutationnelle.
  Réserve : la présence du phénotype immunitaire (infiltré, exclu, désert) dans les annotations
  n'a pas encore été vérifiée.
- **Réplication** sur les cohortes harmonisées d'iAtlas (mélanome : Riaz, Liu, Gide ; rein :
  IMmotion150). Leurs termes de réutilisation ne sont pas établis.

Aucune image de tissu n'existe dans IMvigor210 au niveau de la cellule : l'étage 3 teste la
logique « multiplicateur », pas la topologie. Le seul jeu de données qui réunisse la topologie
et l'immunothérapie (NeoTRIP) exige une demande d'accès et interdit la redistribution.

## 6. Comment R se place entre M et S

```
          S (statistique)                 R (réseau)                    M (cellules)
  courbe d'âge, facteurs     marge de stabilité de l'organe,       initiation, croissance,
  mesurés, pas de mécanisme  contrôle immunitaire E(a),            conversion d'un clone
                             forme du tissu (Betti)
```

- **R ne remplace pas M.** Il multiplie le risque de M par la part de clones que le réseau
  laisse passer.
- **R ne remplace pas S.** Il donne à S un terme immunitaire dont la taille est fixée de
  l'extérieur (SIR), au lieu d'être ajustée.
- **La couche duale D accueille R sans paramètre libre** à l'étage 1.

## 6 bis. Intégration dans le paquet (23 novembre 2026)

R est maintenant un module du paquet `callens_maurin`, à côté de M, S, D et de l'ajustement de
niveau : `callens_maurin/res.py`, avec ses composants dans `callens_maurin/immunity.json`.

```
M (kal) → R (res) → D (xav, décalage M × R) → ajustement de niveau (lia)      S (xav) à côté, en témoin
```

- **À E = 1, R ne change rien** : M, ajusté sur la population générale, est déjà la référence
  immunocompétente. Tous les résultats antérieurs de M et de D restent valables.
- **Aucun nombre dans le code.** Chaque composant du registre porte sa source (un journal), son
  test, son identifiant au registre des affirmations et son statut : gardé, survit, réfuté, non
  gardé, non testé. `res.use()` refuse un composant réfuté, non gardé ou non testé, sauf demande
  explicite pour explorer.
- **Vérifié.** 10 tests Python (dont la chaîne M → R → D sur un monde simulé : D sur M seul
  réclame le déficit planté, D sur M × R ne réclame rien) ; 8 théorèmes Lean sur les formules
  (`lean/NetworkModel.lean`, porte stricte passée dans deux environnements, affirmation A-010).

**Comment R peut évoluer.** Une nouvelle donnée ou une meilleure compréhension d'un mécanisme
entre par un test pré-enregistré, lancé une fois ; son verdict devient une entrée du registre. Une
fonction n'est ajoutée au code que pour un étage qui a un composant gardé. Pistes, aucune
commencée :
1. mesurer E lui-même (diversité des récepteurs des lymphocytes T, cellules immunitaires estimées
   par la méthylation) plutôt que par la numération ;
2. un E par organe, pour les sept organes d'E24-b ;
3. un score de tissu assez puissant pour être testé sur la survie (nouveau plan, pas une retouche
   d'E39) ;
4. une réplication de l'ordre de réponse à l'immunothérapie dans une autre cohorte.

## 7. Trois tests possibles, dans l'ordre (proposés le 22 novembre ; enregistrés et lancés depuis, voir 7 bis)

| Test | Données | Question | Pourquoi d'abord |
|---|---|---|---|
| E38 | Tableaux publiés (greffés, VIH) + nos journaux E25 et E37 | Les SIR publiées, traduites en s_k, prédisent-elles un effet immunitaire assez petit pour être compatible avec nos tests nuls ? | Aucune donnée nouvelle ; une « réponse connue » à reproduire ; peut réfuter R-pop dès le départ. |
| E39 | METABRIC IMC → Bâle/Zurich IMC (CC BY, anonymes, environ 1 Go utile) | β₁ des lymphocytes CD8⁺ prédit-il la survie au-delà de la densité ? | Premier test du programme où la topologie a la bonne question (forme) et la bonne donnée (tissu). |
| E40 | IMvigor210 (CC BY 3.0) → iAtlas | Le phénotype immunitaire prédit-il la réponse à l'atézolizumab dans le sens de R ? | Teste l'étage « immunothérapie » ; dépend d'une vérification des annotations. |

Règles inchangées :
1. Pré-enregistrement poussé seul.
2. Script avec `--selftest`, contrôles positif et négatif.
3. Amendement avant le lancement.
4. Une seule exécution.
5. Un garde-fou en échec rend le test non informatif.

## 7 bis. Ce que les trois tests ont donné (23 novembre 2026)

Chaque test a été pré-enregistré seul, audité par un agent indépendant, puis lancé une seule fois.
Niveau C (calculé), relu par des agents, pas par une personne.

| Test | Étage | Verdicts | En une phrase |
|---|---|---|---|
| E38 (C-060) | R-pop | A1 réfuté ; A2 confirmé ; V réfuté ; W non informatif ; lien linéaire réfuté ; lien « en queue » survit | Le tableau des greffés prédit l'ordre du tableau VIH à un facteur commun près, mais pas sous la forme stricte à un seul facteur ; si R-pop est juste, l'effet des lymphocytes sur la mort par cancer est d'environ 0,03 par écart-type, trop petit pour E37. Cette dernière partie était fixée d'avance par l'algèbre (l'audit l'a montré avant le lancement) : elle teste les liens, pas les données. |
| E39 (C-061) | R-tissu | topologie (P1, P1-CD8) non informative ; marqueurs spécifiques confirmés ; marqueurs génériques réfutés | Le contrôle positif de la topologie a échoué (anneau planté retrouvé dans 67 % des images, 80 % exigés), comme annoncé avant le lancement : la survie n'a jamais été lue contre le score d'anneau. La question des nombres de Betti reste ouverte. Pour le sein, ER, HER2, PAM50 et IntClust apportent de l'information ; fraction immunitaire, densité CD8 et Ki-67 n'ajoutent rien au-delà. |
| E40 (C-059) | R-thérapie | réponses connues retrouvées ; P1 réfuté ; P2 non informatif | L'ordre prédit par R est vu (désert 20 %, exclu 25 %, inflammé 31 % de répondeurs) mais la pente est loin de la taille enregistrée (rapport de cotes 1,32 par étape, p = 0,17). Les marqueurs génériques (charge mutationnelle, néoantigènes) tiennent. |

Tests suivants :

| Test | Étage | Verdicts | En une phrase |
|---|---|---|---|
| E41 | thérapie (essai randomisé) | non enregistré | puissance 0,495 selon P0 ; données gardées vierges |
| E42 (C-062) | population | réponse de Warny retrouvée ; queue basse confirmée ; spécificité non informative (lecture : partagée) | le lien « en queue » de R est appuyé par des données, mais la lymphopénie marque aussi l'état général |
| E43 (C-063) | population (maillon b) | aucun facteur n'abaisse les lymphocytes | PFAS, cadmium, plomb, CRP et hépatite C ne passent pas par une baisse des cellules immunitaires |

Ce qu'il en reste pour R :
- **Le sens tient, les tailles non.** E38 (A2) et E40 vont dans le sens du modèle ; les formes
  strictes (un seul facteur, une pente de 2 par étape) sont réfutées.
- **Il prédit des effets petits** sur la mortalité par cancer toutes causes, ce qui rend compatibles
  les résultats nuls d'E25 et d'E37. C'est une cohérence, pas une preuve : elle venait en partie de
  l'algèbre.
- **La topologie n'a pas encore été testée sur la survie.** Notre contrôle n'avait pas la puissance
  voulue ; un nouveau test demanderait un nouveau plan, enregistré avant d'être lancé, et non une
  retouche de celui-ci.
- **Générique ou spécifique dépend de la question.** Les marqueurs spécifiques l'emportent pour la
  survie du cancer du sein (E39), les marqueurs génériques pour la réponse à l'immunothérapie (E40).

## 8. Ce que Lean 4 peut vérifier ici (sans rien dire des données)

**Pour R-pop.** Propriétés de la formule h = h^M · (1 − sE) :
- positivité ;
- décroissance en E ;
- l'identité s = 1 − 1/SIR quand E_d = 0 ;
- la borne de l'effet par écart-type.

Même style que `lean/DualModel.lean`.

**Pour R-tissu.** Énoncés combinatoires sur de petits complexes :
- β₀ d'un graphe fini égale son nombre de composantes connexes ;
- pour un graphe, β₁ = |E| − |V| + β₀ (formule d'Euler) ;
- ajouter une arête qui ferme un cycle augmente β₁ de 1.

L'étude d'août a déjà établi que la filtration de Vietoris–Rips est 1-lipschitzienne : dans ce
dépôt, `lean/TopoStability_v2.lean` et `TopoStability_v3.lean` passent la porte stricte
(l'original ne compilait pas). Les nouveaux énoncés s'y ajouteraient.

**Ce que Lean ne fera pas** : dire qu'un nombre de Betti a un sens biologique.

## 9. Limites, dites d'avance

- **L'étage 1 dépend de E(a), que nous ne mesurons pas bien.** Les SIR des greffés mélangent
  immunité, virus et tabac.
- **L'étage 2 porte sur un seul cancer** (le sein), sur la survie après diagnostic, et non sur le
  risque d'en avoir un. Il ne relie pas directement le tissu à nos décès de population.
- **Les cohortes d'images sont petites** pour une question d'interaction (environ quatre fois
  plus d'événements nécessaires, volet VI).
- **La segmentation des cellules change la topologie.** Nous utiliserons les masques publiés,
  tels quels.
- **Ce n'est pas un modèle pour soigner.** Un nombre de Betti n'est pas une cible.

## 10. Sources

Toutes retrouvées ce jour par PubMed ou arXiv, avec leur lien ci-dessus. Les autres sources
consultées sont :
- de Pillis 2005 ([doi](https://doi.org/10.1158/0008-5472.CAN-05-0564)) ;
- Kirschner et Panetta 1998 ([doi](https://doi.org/10.1007/s002850050127)) ;
- Warny 2020, lymphopénie et mortalité par cancer ([doi](https://doi.org/10.1503/cmaj.191024)) ;
- Danenberg 2022, METABRIC IMC ([doi](https://doi.org/10.1038/s41588-022-01041-y)) ;
- Jackson 2020, Bâle/Zurich ([doi](https://doi.org/10.1038/s41586-019-1876-x)) ;
- Bhaskar 2021, β₁ robuste au nombre de cellules ([doi](https://doi.org/10.1039/d1sm00072a)) ;
- Stolz 2022, topologie des vaisseaux ([doi](https://doi.org/10.1126/sciadv.abm2456)) ;
- Brown 2022, sensibilité à la segmentation ([doi](https://doi.org/10.1016/j.pacs.2022.100357)) ;
- Rozhok et DeGregori 2014, explication non immunitaire de la courbe d'âge
  ([doi](https://doi.org/10.18632/aging.100707)).

Données :
- METABRIC IMC : zenodo.org/records/6036188 et 7324285 ;
- Bâle/Zurich : zenodo.org/records/4607374 ;
- IMvigor210 : research-pub.gene.com/IMvigor210CoreBiologies ;
- NHANES : les fichiers déjà utilisés.
