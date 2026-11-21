# Le modèle biologique : fiche vivante

Écrit par un modèle de langage ; non relu par un humain. Ce n'est pas un
outil pour une personne, et rien ici n'est un conseil médical.

Cette fiche décrit le modèle biologique du programme, terme par terme :
l'idée biologique, la mesure qui la porte, ce que les données en disent,
et ce qu'il faudrait pour le faire évoluer. Elle est mise à jour à
chaque test.

## Pourquoi un modèle biologique

- **Chaque terme a un sens.** On peut le discuter avec un médecin ou un
  biologiste, et le corriger par le bon sens du métier.
- **Il peut évoluer.** Une nouvelle mesure ou une expérience remplace un
  terme sans tout refaire.
- **Il dit quelque chose hors des données.** Il prévoit ce qui se passe
  quand on change une exposition ; une formule statistique ne le fait
  que dans le domaine où elle a été réglée.

Une limite à garder en tête : pour **classer** les personnes, une
formule sans biologie a fait aussi bien que le modèle à chaque test,
avec les mêmes mesures. L'avantage du modèle biologique est d'être
lisible et extensible, pas d'être plus précis.

## La règle d'évolution

1. Une idée vient de la biologie ou de la médecine, avec le sens attendu
   de son effet.
2. Elle est écrite et enregistrée avant tout calcul.
3. Elle est réglée sur les vagues 1999–2004 seulement.
4. Elle est gardée si les données la soutiennent, avec le sens attendu.
5. Le modèle obtenu est lu sur les vagues 2005–2014, sans retouche.

## Le modèle de référence

Âge a ; D années fumées ; Cd cadmium du sang ; I indice d'inflammation
(globules blancs, indice de distribution des globules rouges, albumine) ;
τ années écoulées depuis l'examen.

    rythme = c_sexe × (a + θ·D)^(k−1) × (1 + Cd/Cd0)^m × exp(p·I) × g(τ)
    g(τ) = 1 − b × exp(−τ/s)

| Terme | Idée biologique | Valeur (réglée sur 1999–2004) | Statut |
|---|---|---|---|
| a^(k−1) | Un cancer demande k événements rares successifs dans une lignée de cellules (Armitage et Doll) | k = 5,7 | Tenu (E13 à E15) : fourchette classique 4 à 8 |
| θ·D | Chaque année fumée fait avancer le compte comme un peu d'âge en plus | θ = 0,25 (0,15–0,35) | Tenu (E14, E15) |
| (1 + Cd/Cd0)^m | Dommages accumulés : le cadmium reste des dizaines d'années dans le corps. Il mesure aussi la quantité fumée | m = 0,47 | Tenu, mais partage son signal avec les années fumées |
| exp(p·I) | L'inflammation fait se multiplier les cellules déjà touchées | p = 0,29 | Tenu (E13 à E15) |
| g(τ) | Les personnes examinées n'ont pas de cancer connu : les décès par cancer manquent au début du suivi | b = 0,76 ; s = 2,7 ans | Tenu (E15) ; forme choisie après avoir vu E14 |
| c_sexe | Rythme de base, par sexe | hommes/femmes 1,7 | — |

Lu sur 2005–2014 : décès observés / attendus 0,95 (0,86–1,03) ; capacité
à classer 0,856.

## Les idées essayées et non retenues

| Idée | Test | Résultat |
|---|---|---|
| Base héréditaire mesurée (cancer de la prostate chez les hommes de la famille, seule donnée de l'enquête) | E13 | Va avec son propre cancer de la prostate (rapport de cotes 1,96 ; 1,36–2,72) ; non montré pour le décès par cancer en général |
| Baisse de la mortalité au fil du calendrier | E14 | Non vue à âge et expositions égaux |
| Promotion métabolique (tour de taille, gamma-GT, hémoglobine glyquée) | E14 | Non montrée (0,08 ; −0,05 à 0,22) |
| Un perturbateur endocrinien ajouté au score | E11 à E13 | Aucun des neuf n'a un intervalle qui exclut 1 |
| Horloges épigénétiques ajoutées au tabac | E6, E7, E11 | N'ajoutent rien pour le décès par cancer |

## Les quatre idées du test E16

Chaque idée a été ajoutée seule au modèle de référence, sur 1999–2004.

| Idée | Sens médical | Résultat | Décision |
|---|---|---|---|
| La quantité fumée | Vingt cigarettes par jour font avancer le compte plus vite que cinq | Soutenue (rapport de vraisemblance 5,4 pour un seuil de 3,84) | **Gardée** |
| Le tabac agit aussi tard | Une part du risque disparaît vite après l'arrêt | Non montrée (1,1) | Écartée pour l'instant |
| Courbe selon l'âge différente par sexe | Cancers hormonaux plus précoces chez la femme | Non montrée (0,0) | Écartée pour l'instant |
| Fragilité héritée non observée | Les plus fragiles meurent d'abord ; le risque monte moins vite aux grands âges | Non montrée (1,2 pour un seuil de 2,71) | Écartée pour l'instant |

Le modèle devient, avec c le nombre de cigarettes par jour :

    rythme = c_sexe × (a + θ·D·(c/20)^γ)^(k−1) × (1 + Cd/Cd0)^m × exp(p·I) × g(τ)

avec γ = 0,30 et θ = 0,27. À durée égale, 40 cigarettes par jour
ajoutent une fois et demie plus de temps que 10 (sortie du modèle).

Lu sur 2005–2014 : décès observés / attendus 0,96 (0,87–1,05) ; capacité
à classer 0,856, inchangée. Le terme gardé ne fait pas mieux prévoir.
Son soutien est faible : sur quatre idées, une passerait par hasard une
fois sur cinq.

« Écartée pour l'instant » veut dire : non visible avec 551 décès, tous
cancers mêlés. Ces idées se retestent dès qu'on a le type de cancer.

## Ce qui ferait évoluer le modèle

| Ce qui manque | Ce que cela permettrait | Où le trouver |
|---|---|---|
| Les cancers des parents, grands-parents, oncles et tantes | Mettre une vraie base héréditaire à la place d'un terme non observé | Une cohorte avec antécédents familiaux et données individuelles ; aucune trouvée en accès public |
| Le type de cancer | Un k et des expositions par organe (poumon, côlon, sein, prostate) ; aujourd'hui tous les cancers sont mêlés | Les fichiers publics ne donnent que « décès par cancer » |
| Le diagnostic, et non le décès | Séparer l'apparition du cancer de sa survie | Registres reliés à l'enquête (accès restreint) |
| Des mesures répétées | Suivre l'exposition au cours de la vie au lieu d'une seule prise de sang | Cohortes avec plusieurs visites |
| La méthylation chez plus de personnes | Tester si l'horloge porte de l'information au-delà du tabac | 2 532 personnes seulement aujourd'hui |
| Des expériences sur cellules | Vérifier un mécanisme (dommage, multiplication) plutôt qu'une association | Jeux de données d'exposition contrôlée, avec témoins |

## Ce que le modèle ne dit pas

- Il n'est pas démontré : beaucoup de mécanismes donnent la même courbe.
- Aucun de ses termes n'est une cause établie ; chaque mesure est prise
  une seule fois.
- Il porte sur le décès par cancer, tous types confondus, chez des
  adultes américains, sans pondération.
- Les vagues de test ont été lues plusieurs fois (E13 à E16).
- Il ne dit rien des cancers de l'enfant.
