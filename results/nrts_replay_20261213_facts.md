# Rejeu d'un second article récent : la signature neurale NRTS est plus liée à la réponse que des panels au hasard (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Règles `protocol/NRTS-REPLAY-PREREG.md` et entrée AMENDMENTS du 2026-12-13, commitées avant le run (`c1b13cf`) ; script `sim/nrts_replay.py` (auto-test 4/4, fichiers d'entrée épinglés) ; données GEO GSE343205. Un run, une analyse (49 s). Recherche uniquement ; aucune affirmation clinique. Article : Wang et al., Cancer Communications 2026, PMID 43054435, [doi 10.34133/cancomm.0073](https://doi.org/10.34133/cancomm.0073).*

## Verdict (règle écrite avant)
| Mesure | Résultat |
|---|---|
| **E1** : AUC « basse » groupée (un patient MPR a un score plus bas qu'un non-MPR) | **0,741** (entraînement 0,634 ; validation 0,861) |
| 10 000 panels de 30 gènes au hasard, appariés sur expression et détection | moyenne 0,530 (écart-type 0,072 ; 95ᵉ centile 0,646) ; part ≥ NRTS **0,0004** |
| **Verdict E1** | **SPÉCIFIQUE** |
| E2 : permutation des étiquettes MPR | p unilatéral 0,001 |

## Vérifications
- **E0 : les comptes de l'article se retrouvent exactement** dans les métadonnées GEO : entraînement 11/34 MPR (groupe bas) contre 4/34 (haut) ; validation 5/31 contre 0/30. Les 30 gènes sont tous présents.
- **Notre score diffère de celui des auteurs** : notre découpage à la médiane ne coïncide avec le groupe GEO que pour 71 % (entraînement) et 67 % (validation) des patients. Leur méthode exacte est dans les annexes, non lues. Le résultat E1 tient donc avec un score simple et indépendant du leur, ce qui le rend plus robuste, pas moins.

## Lecture
- **L'association publiée n'est pas un artefact du type « toute signature marche »** : la NRTS fait nettement mieux que des panels de même profil d'expression, dans ces données. Premier rejeu de ce type où l'énoncé principal d'un article tient contre le hasard apparié.
- **Ce qui reste fragile** : petites cohortes (15 et 5 MPR) ; une cohorte de validation à 0 MPR dans le groupe haut ; une seule institution ; régimes mélangés ; survie non rejouée.
- **Écart de description à signaler** : l'article parle de prélèvements chirurgicaux après traitement, GEO de biopsies avant traitement. Si GEO a raison, la signature serait prédictive (mesurée avant) ; si l'article a raison, elle décrit la tumeur résiduelle. Cela change le sens de l'énoncé ; à poser aux auteurs.

## Limites
Score différent de celui des auteurs ; survie (DFS, Cox) non rejouée ; AUC groupée choisie par nous ; un seul jeu ; données en TPM, pas en comptages.
