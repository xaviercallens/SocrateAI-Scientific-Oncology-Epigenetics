# Proposition : un carnet de vie daté, et de meilleurs modèles en laboratoire

Écrit par un modèle de langage ; non relu par un humain. C'est une
proposition de recherche. Rien ici n'est un outil médical ni un conseil.

## Pourquoi

Vingt tests ont donné une leçon simple : le modèle cellulaire ne peut
dire **où** un facteur agit que s'il sait **quand** ce facteur a été
présent. Nous l'avions pour le tabac (âge de début, âge d'arrêt), pas
pour le reste. Et aucun de ses trois nombres (première altération,
croissance du clone, passage à la cellule maligne) n'a été mesuré dans
des cellules. Deux manques, deux propositions.

## 1. Un carnet de vie daté, rempli par la personne

Une maquette, sans envoi ni enregistrement, montre l'idée :
https://claude.ai/artifact/C6rXKavyNym3LgLbxgmhTg (privée tant que le
propriétaire ne l'a pas partagée).

**Ce qu'il recueille, et ce que l'enquête américaine ne donnait pas**

| Rubrique | Ce que le carnet demande | Ce que nous avions |
|---|---|---|
| Tabac | âges de début et d'arrêt, quantité, par période | la même chose : c'est le seul facteur placé |
| Poids | un poids tous les dix ans, le maximum et son âge | trois points, de mémoire |
| Alcool | périodes de forte consommation, datées | une question sur l'année écoulée |
| Famille | chaque parent atteint, le cancer, l'âge au diagnostic | un seul cancer (prostate), sans âge |
| Dépistage | âge du premier PSA, de la première mammographie, coloscopie | rien |
| Vie hormonale (femmes) | règles, grossesses, pilule, traitement de la ménopause, datés | non utilisé |
| Travail et lieux de vie | métiers et communes, par période | non public |
| Infections et vaccins | hépatites, papillomavirus, Helicobacter : diagnostic, traitement, vaccin | un anticorps, sans date |
| Diagnostics | type de cancer, âge, stade si connu | « décès par cancer », tous types mêlés |

**Principes proposés**

- La personne garde son fichier ; elle choisit de le transmettre, à
  qui, et peut le retirer.
- Pas de calcul de risque affiché : le modèle ne vaut rien pour une
  personne, et un chiffre inquiéterait sans raison.
- Questions courtes, en langage courant, avec « je ne sais pas ».
- Une frise de vie comme retour immédiat : on voit ce qu'on a répondu.
- Relance tous les deux ou trois ans : c'est le suivi qui manque le
  plus.

**Ce qu'il faut avant toute collecte réelle** (aucune de ces étapes
n'est faite, et aucune ne peut l'être par un programme)

1. Un médecin responsable de l'étude et un protocole écrit.
2. L'avis d'un comité de protection des personnes ; en France, les
   règles de la CNIL pour la recherche en santé et un hébergement
   agréé pour les données de santé.
3. Un consentement clair, et un droit de retrait effectif.
4. Un plan d'analyse enregistré avant de regarder les réponses.
5. Un test sur vingt à trente volontaires pour vérifier que les
   questions sont comprises.

**Limites connues d'avance.** Les souvenirs sont imprécis (le poids
d'il y a quarante ans) ; ceux qui répondent ne ressemblent pas à tout
le monde ; une personne malade se souvient autrement. Les réponses
auto-déclarées ne remplacent ni un registre des cancers ni un dossier
médical : l'idéal est de les relier, avec accord.

## 2. De meilleurs modèles en laboratoire

Chaque expérience ci-dessous fixerait un des trois nombres du modèle au
lieu de le régler sur des âges au décès. Nous ne pouvons faire aucune
de ces expériences ; nous pouvons écrire le plan d'analyse, simuler ce
qu'elles devraient montrer avec le module `cellmodel/`, et réanalyser
les jeux de données publics quand ils existent.

| Expérience | Ce qu'elle mesure | Nombre du modèle |
|---|---|---|
| Organoïdes d'un tissu sain (côlon, bronche, prostate) où une part des cellules porte une altération connue, suivis plusieurs semaines | l'avantage de croissance des cellules altérées sur leurs voisines | croissance du clone (g) |
| Les mêmes, avec une exposition **mise puis retirée** (fumée condensée, alcool, hormone, perturbateur, signal d'inflammation) | si l'exposition accélère la croissance, crée des altérations, ou les deux ; et ce qui reste après l'arrêt | le site, et la « période » |
| Codes-barres génétiques sur les cellules de départ | la taille de chaque clone au cours du temps, pas seulement la moyenne | g, et sa dispersion |
| Séquençage très profond de tissus normaux ou de sang, à plusieurs âges ou chez les mêmes personnes à quelques années d'écart | la vitesse réelle de croissance des clones chez l'humain | g, mesuré chez des personnes |
| Comptage des mutations par division, avec et sans exposition | le rythme de création des altérations | première altération (r) |
| Passage d'un clone bénin à un clone envahissant en culture en trois dimensions | la fréquence de ce passage | conversion (ρ) |
| Puces microfluidiques avec cellules immunitaires | l'effet d'une inflammation durable sur les clones | une période sur g |

**Deux règles pour ces expériences**, tirées de nos erreurs :
dates d'exposition contrôlées (début, fin, dose), et témoins traités de
la même façon le même jour.

**Le lien avec les « cellules virtuelles ».** Ces grands modèles
prédisent comment les gènes d'une cellule réagissent à une
perturbation. Ils pourraient désigner, avant l'expérience, les
expositions qui devraient faire se diviser les cellules ; l'organoïde
vérifie ; le modèle cellulaire traduit en risque selon l'âge ; le
carnet de vie vérifie chez des personnes. Aucun maillon de cette chaîne
n'existe encore chez nous.

## 3. Ordre proposé

1. Relecture d'Henry et d'Aurélia sur ce qui existe.
2. Chercher des jeux de données publics d'organoïdes ou de clones
   suivis dans le temps, et y mesurer g (faisable par nous).
3. Faire relire les questions du carnet par un médecin et dix
   personnes, sans rien collecter.
4. Seulement ensuite, décider d'une étude avec un médecin responsable.
