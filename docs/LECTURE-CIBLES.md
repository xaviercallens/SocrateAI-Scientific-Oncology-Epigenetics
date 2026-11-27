# Lecture des articles-cibles de la piste traitements (amélioration S1)

Rédigé le 2026-11-27 par un modèle de langage, non relu par un humain. Aucune affirmation clinique.
Source : PubMed (notices et résumés relus ce jour). Les textes complets n'ont **pas** pu être lus (voir section 1).

## 1. Accès

| Article | DOI | Texte complet |
|---|---|---|
| Reitsma et al. 2020, Ann Am Thorac Soc 17:1126 (PMID 32603182) | [10.1513/AnnalsATS.201909-659OC](https://doi.org/10.1513/AnnalsATS.201909-659OC) | réservé aux abonnés ; résumé seulement. Un supplément de données existe, non lu |
| Fry, Lee, Forey, Coombs 2013, Regul Toxicol Pharmacol 67:13 (PMID 23764305) | [10.1016/j.yrtph.2013.06.001](https://doi.org/10.1016/j.yrtph.2013.06.001) | bloqué (erreur 403) ; résumé seulement |
| Rothwell et al. 2012, Lancet 379:1602 (PMID 22440946) | [10.1016/S0140-6736(11)61720-0](https://doi.org/10.1016/S0140-6736(11)61720-0) | bloqué (erreur 403) ; résumé seulement |

Aucun des trois n'est dans PubMed Central. Il faut un accès institutionnel ou une copie fournie par le propriétaire.

## 2. Ce que la relecture attentive des résumés change déjà

1. **Demi-vie « par âge » (Fry 2013) : l'âge n'est pas défini dans le résumé.** Le résumé dit seulement « age (<50 years 6.98, 70+ years 12.99) ».
   La piste G-T7 l'a lu comme « âge à l'arrêt » (`program/TREATMENT-GOAL.md` section 9) et a utilisé les âges d'arrêt 40 et 70.
   Ce peut être l'âge atteint ou l'âge de la population étudiée. **C'est une hypothèse non vérifiée**, et elle porte la
   « signature » de logage (demi-vie proportionnelle à l'âge d'arrêt). Tant que le texte n'est pas lu, les deux cibles de demi-vie sont à tenir pour incertaines.
2. **Une demi-vie avec intervalle publié existe** : 9,93 ans (IC 95 % 9,31–10,60), analyse S1 (arrêts récents ignorés) ; femmes 7,92, hommes 10,71.
   Elle peut remplacer la tolérance de ± 30 % que nous avions choisie. Elle vient d'un modèle exponentiel négatif ajusté à 106 blocs de 85 études.
3. **Une cible publiée non utilisée (Reitsma 2020)** : part restante à 20 ans, 19,7 % (13,3–26,4). Contrôle fait après coup, donc exploratoire :
   logage (β 5,3334, arrêt à 50 ans) donne environ 16,6 %, la relaxation à taux constant (d 0,0959) environ 14,7 %. Les deux sont dans l'intervalle : ce point ne les départage pas.
4. **Aspirine (Rothwell 2012) : la calibration et la cible ne viennent pas des mêmes essais.** La mortalité par cancer (OR 0,85 ; 562 contre 664 décès ; à partir de 5 ans 0,63, 92 contre 145)
   vient de 34 essais d'aspirine quotidienne, toutes doses, 69 224 participants. L'incidence (OR 0,76 à partir de 3 ans ; 324 contre 421 cas) vient de six essais de prévention primaire à faible dose, 35 535 participants.
   Nos scripts appliquent les deux à un même essai type (50–70 ans, fenêtre de 8 ans). La dépendance à la fenêtre vue au tour 3 en découle en partie.
5. **Les deux courbes « tabac » portent sur le cancer du poumon** (incidence ou risque relatif), alors que C2 est ajusté sur la mort par cancer tous sites. Déjà déclaré ; confirmé.
6. Reitsma : « les RR des fumeurs actuels représentent les anciens fumeurs à 0 an » ; la formule exacte de la « part du RR réductible » n'est pas dans le résumé.

## 3. Questions à trancher avec les textes complets

- Fry 2013 : définition de l'âge ; intervalles de H par classe d'âge ; nombre de blocs par classe ; classes intermédiaires.
- Reitsma 2020 : formule ; ventilation par âge à l'arrêt, sexe, durée ; âges des cohortes.
- Rothwell 2012 : OR de mortalité et d'incidence par période (0–2,9 ; 3–4,9 ; 5 ans et plus) ; durée de traitement ; âge à la randomisation.

## 4. Conséquences proposées (à décider par le propriétaire)

1. Ne plus compter les deux demi-vies par âge comme cibles tant que la définition de l'âge n'est pas lue ; garder H = 9,93 (9,31–10,60) comme cible à intervalle publié.
2. Ajouter la part à 20 ans comme cible, en déclarant qu'elle a déjà été vue.
3. Pour l'aspirine, modéliser deux populations d'essais distinctes ou n'utiliser que des nombres venant des mêmes essais.
4. Ces changements définiraient une **nouvelle règle** (piste suivante), sans modifier la section 9 de `program/TREATMENT-GOAL.md`, qui reste figée.

## 5. Recherche des textes (suite, 2026-11-27) et cible ouverte de remplacement

Le propriétaire n'a pas de copies. Recherche faite : Europe PMC, OpenAlex, PubMed Central, pages des éditeurs, site du premier auteur, chapitre de livre ouvert du même groupe.
**Résultat : aucun des trois textes complets n'est lisible.** Le chapitre ouvert répète le résumé de Fry 2013 sans définir l'« âge ». L'hypothèse de la section 2, point 1, reste non vérifiée.
Un article de 2015 du même groupe (DOI [10.1155/2015/487876](https://doi.org/10.1155/2015/487876), annoncé en accès libre) contient un tableau avec ces demi-vies ; l'accès automatique y est refusé. Un téléchargement à la main suffirait.

**Cible ouverte, avec un âge à l'arrêt défini** (texte complet lu dans PubMed Central) : Pirie et al. 2013, Lancet 381:133, PMID 23107252, [DOI](https://doi.org/10.1016/S0140-6736(12)61720-6).
Mortalité par cancer du poumon chez 1,2 million de femmes britanniques, risque relatif contre les jamais-fumeuses :

| Âge moyen à l'arrêt | RR (IC 95 %) | Part de l'excès restant | C2 | logage | taux constant |
|---|---|---|---|---|---|
| 22 | 1,56 (1,03–2,37) | 2,4 % | 7,8 % | 0,4 % | 2,0 % |
| 29 | 1,84 (1,45–2,34) | 3,7 % | 19,2 % | 1,6 % | 3,8 % |
| 39 | 3,34 (2,76–4,03) | 10,2 % | 39,9 % | 7,8 % | 10,0 % |
| 49 | 5,91 (5,01–6,97) | 21,4 % | 67,8 % | 26,2 % | 26,1 % |
| fumeuses continues | 24,0 (21,3–27,1) | 100 % | | | |

Colonnes modèles : âge atteint 63 ans, rien n'est ajusté (`sim/pirie_agestop_check.py`, `results/pirie_agestop_log.txt`, revendication C-074).
- C2 donne des parts 3 à 5 fois trop fortes : même défaut que C-069, vu sur une source indépendante.
- Les deux formes de relaxation sont proches des valeurs publiées et **ne se départagent pas** ; le taux constant fait au moins aussi bien que logage. La « signature » de logage (décroissance plus lente pour un arrêt tardif) n'est pas soutenue ici.
- Les comptes changent si l'âge atteint passe de 58 à 68 ans : résultat fragile. Contrôle exploratoire (valeurs connues à la main quand la règle a été écrite), pas un test tenu à l'écart.
- Limites : cancer du poumon chez des femmes, contre un modèle ajusté sur la mort par cancer tous sites ; pas de dose ; anciennes fumeuses en bonne santé à l'entrée.

## 6. Lecture à l'aveugle de deux sources neuves (2026-11-27, revendication C-075)

Règle et script déposés avant que les chiffres soient lus (`program/TARGETS-V2.md`, commits e6cf2be et cdaf573).
- **Park 2024** (Corée, hommes, incidence ; [DOI](https://doi.org/10.1001/jamanetworkopen.2023.54958)) : part de l'excès restant 97,6 % avant 10 ans, 44,1 % entre 10 et 15 ans, 8,3 % après 15 ans.
  Aucune des trois formes figées ne passe : C2 garde le plateau mais ne baisse pas assez ; logage et le taux constant baissent trop vite au début et trop lentement ensuite.
- **Wakai 2001** (Japon, hommes, mortalité ; [DOI](https://doi.org/10.1111/j.1349-7006.2001.tb01167.x)) : ne correspond pas à la définition figée (tranches d'âge différentes entre deux tableaux) ; écartée. Une relecture exploratoire ne départage rien (trop peu de décès).
- Piste, vue après coup donc non testée : un plateau suivi d'une chute rapide (délai puis décroissance).

## 7. Forme « délai puis chute », testée à l'aveugle sur CHANCES (revendication C-076)

Plan des formes, règle et ajustement déposés avant de lire la source ([DOI](https://doi.org/10.1186/s12916-016-0607-5), 19 cohortes européennes et américaines).
- Part de l'excès restant : 56,7 %, 27,5 %, 8,0 % (incidence) et 67,1 %, 34,3 %, 10,2 % (mortalité) à moins de 10 ans, 10 à 19 ans, 20 ans et plus.
- « Délai puis chute » et le taux constant passent (5 lignes sur 6) ; la forme Weibull échoue (3 sur 6). Le taux constant, plus simple, n'est pas battu.
- La forme de Park (plateau puis chute) ne se retrouve pas ici : elle vient peut-être de son plan d'étude.
