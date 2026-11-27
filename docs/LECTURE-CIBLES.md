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
