# Rejeu d'un second article récent : signature neurale (NRTS) et réponse pathologique dans le cancer du poumon (2026-12-13)

*Rédigé par un modèle de langage (Claude), à la demande du propriétaire (« chercher un second article récent à rejouer »). Non relu par un humain. Recherche uniquement ; aucune affirmation clinique. Commité avec le script avant le run.*

## Objet
Wang et al., *Cancer Communications* 2026 (PMID 43054435, doi 10.34133/cancomm.0073) : une signature fixe de 30 gènes « neurale » (NRTS) est associée à moins de réponse pathologique majeure (MPR) après chimio-immunothérapie néoadjuvante (cohorte d'entraînement 11/34 contre 4/34 ; validation 5/31 contre 0/30 ; « odds ratios below 1 for MPR in both cohorts »). Données publiques GEO **GSE343205** : TPM des deux cohortes (68 et 61 patients), métadonnées (MPR, survie, groupe TNI), liste des 30 gènes. Fichiers épinglés par leur sha256 dans le script.

**Écart déjà relevé, avant tout calcul** : l'article parle de prélèvements chirurgicaux *après* traitement ; GEO décrit des biopsies *avant* traitement. Nom « NRTS » dans l'article, « TNI » dans GEO.

## Question posée
Une signature publiée peut être associée à l'issue simplement parce que beaucoup de signatures le sont (Venet et al. 2011). La question : **la NRTS fait-elle mieux que des panels de 30 gènes pris au hasard avec le même profil d'expression ?**

## Méthode (fixée)
- Score : moyenne, sur les gènes du panel, des z-scores de log2(TPM + 1) calculés dans chaque cohorte. (La méthode exacte des auteurs est dans leurs annexes, non lue : écart possible, dit.)
- Statistique : AUC « basse » dans chaque cohorte = probabilité qu'un patient MPR ait un score plus bas qu'un non-MPR (sens de l'article) ; moyenne pondérée par la taille des deux cohortes.
- **E1 (principal)** : 10 000 panels aléatoires appariés gène à gène sur le décile d'expression moyenne et le tertile de détection (gènes communs aux deux cohortes, hors des 30), graine 20261213. **SPÉCIFIQUE** si la part de panels avec une AUC ≥ celle de la NRTS est ≤ 0,05 ; sinon NON SPÉCIFIQUE.
- E2 (secondaire) : permutation des étiquettes MPR dans chaque cohorte (2 000 tirages), p unilatéral.
- E0 (descriptif) : comptes MPR par groupe GEO (vérifie les nombres de l'article) ; accord entre notre découpage à la médiane et le groupe GEO.
- Survie (DFS, Cox stratifié) : **non rejouée** (pas de bibliothèque de survie installée), dit.

## Lecture écrite avant
SPÉCIFIQUE : la signature porte une information propre sur la réponse dans ces données, au-delà de l'expression générale. NON SPÉCIFIQUE : l'association publiée ne se distingue pas de ce que donne un panel quelconque de même profil ; cela ne dit pas que la signature est fausse, seulement qu'elle n'est pas démontrée spécifique. Un run, une analyse.
