# Le programme expliqué depuis zéro — pour Aurélia

**Rédigé le 17 novembre 2026** par un modèle de langage (Claude, Anthropic)
sous la direction de Xavier. Non relu par une personne. Aucune connaissance
préalable n'est supposée, ni en mathématiques, ni en informatique. Lecture :
quinze minutes. C'est la porte d'entrée du parcours `cours/README.md`, fait
pour que tu apprennes la biologie et la génétique en participant au projet.

## 1. En trois phrases

Nous cherchons à écrire **quelques énoncés mathématiques exacts sur la
mémoire épigénétique des cellules**, en lien avec le cancer, et à les faire
vérifier par un ordinateur plutôt que de demander qu'on nous croie.
Chaque énoncé est classé selon la solidité de sa preuve, et les échecs sont
publiés comme les succès.
Le programme ne soigne personne et ne recommande aucun traitement.

## 2. La question biologique

Toutes les cellules d'une personne portent le même ADN. Une cellule du foie
et un neurone diffèrent pourtant, et chacune transmet son identité à ses
cellules filles. Cette identité ne tient pas à la séquence d'ADN, mais à des
**marques chimiques** posées sur l'ADN ou sur les protéines autour desquelles
il s'enroule. C'est l'épigénétique.

Trois notions suffisent pour la suite :

- **Nucléosome.** L'ADN est enroulé autour de petites bobines de protéines,
  les histones. Une bobine avec son ADN est un nucléosome.
- **Marque.** Une enzyme peut accrocher un petit groupe chimique sur une
  histone ou directement sur l'ADN. Selon la marque, le gène voisin est
  plutôt lu ou plutôt éteint. Exemples : la méthylation de l'ADN, ou la
  marque notée H3K27me3 posée par un complexe d'enzymes appelé PRC2.
- **Écrire, lire, effacer.** Des enzymes posent les marques, d'autres les
  reconnaissent, d'autres les retirent.

Le lien avec le cancer : dans beaucoup de tumeurs, ces enzymes sont mutées ou
déréglées, et des gènes qui devraient rester éteints s'allument, ou
l'inverse. Des médicaments visent ces enzymes. Le détail est dans
`docs/ETUDE-BIOLOGIQUE-G1.md`.

## 3. L'idée mathématique : un interrupteur

Une marque épigénétique se comporte comme un **interrupteur** : allumé ou
éteint, et il reste dans sa position sans qu'on le tienne. La raison proposée
dans la littérature est une boucle de renforcement : un nucléosome marqué
attire l'enzyme qui marque ses voisins.

Un exemple jouet, inventé pour cette page (ce n'est pas un modèle publié ni
un résultat) : soit *m* la proportion de nucléosomes marqués, entre 0 et 1.
Supposons que

    vitesse de variation de m  =  16·m²·(1 − m)  −  3·m

Le premier terme dit : il faut deux nucléosomes marqués pour en marquer un
troisième, non marqué. Le second : les marques se perdent. La proportion ne
bouge plus quand cette vitesse vaut zéro, ce qui arrive pour exactement trois
valeurs : *m* = 0, *m* = 1/4 et *m* = 3/4.

- À 0 et à 3/4, une petite perturbation se corrige d'elle-même : ce sont les
  deux positions de l'interrupteur, « éteint » et « allumé ».
- À 1/4, la moindre perturbation fait basculer d'un côté ou de l'autre :
  c'est le seuil.

Un système qui a ainsi deux états stables est dit **bistable**. La mémoire de
la cellule, dans cette image, est le fait de rester du même côté du seuil
après une division. Si un médicament affaiblit l'enzyme qui écrit (le 16
diminue), il existe une valeur précise en dessous de laquelle l'état
« allumé » disparaît : dans le jouet, c'est 12. Trouver et prouver de tels
seuils pour des modèles réalistes est le genre d'énoncé que nous visons.

## 4. Pourquoi ne pas se contenter d'un calcul ?

Deux raisons.

**Les logiciels de calcul se trompent sans le dire.** Les équations de ces
systèmes mélangent des réactions très rapides et très lentes ; on les dit
« raides ». Un logiciel classique annonce une précision, mais l'erreur réelle
peut être bien plus grande : sur un problème de référence, nous avons mesuré
jusqu'à 169 fois la tolérance demandée. Nous utilisons donc deux outils côte
à côte : un solveur rapide (rusty-SUNDIALS) et une méthode qui fournit un
**encadrement garanti** de la solution. L'ensemble de ces outils s'appelle
Numerica ; il est encore en grande partie à l'état de plan.

**Les démonstrations écrites se trompent aussi.** Nous utilisons **Lean**, un
logiciel qui vérifie une démonstration ligne à ligne, sans rien admettre.
Exemple vécu ce mois-ci : le dépôt contenait une preuve annoncée comme
complète. Soumise à Lean, elle ne passait pas ; il a fallu réécrire quatre
démonstrations pour que les 21 théorèmes soient acceptés.

## 5. Les quatre niveaux de preuve

Chaque affirmation du projet est inscrite dans un registre
(`program/CLAIMS.psv`) avec une lettre :

| Lettre | Sens | Aujourd'hui |
|---|---|---|
| A | Vérifié par Lean, sans rien admettre | 5 |
| C | Calculé, et le calcul a été refait à l'identique | 10 |
| L | Repris de la littérature, cité | 5 |
| X | Non vérifié | 4 |

Une phrase comme « formellement vérifié » n'est permise que pour le niveau A.

## 6. La méthode : l'elenchus

Le mot vient de Socrate : mettre une affirmation à l'épreuve en cherchant à
la réfuter. En pratique, chaque étape suit le même ordre :

1. **Chercher si le résultat existe déjà.** Si oui, on le cite et on
   abandonne la piste.
2. **Écrire à l'avance** ce qu'on va tester et quel résultat nous donnerait
   tort. Ce texte est enregistré avec sa date avant tout calcul.
3. **Produire** le calcul ou la preuve.
4. **Contrôler l'outil** : il doit réussir sur un cas dont on connaît la
   réponse, et refuser un cas volontairement faux.
5. **Faire examiner** par quelqu'un d'autre que celui qui a produit.
6. **Inscrire** au registre, **publier**, y compris quand c'est négatif.

Presque tout est produit par une IA. C'est écrit partout, et rien n'est dit
« relu » tant qu'une personne nommée ne l'a pas relu. C'est là que tu
interviens.

## 7. Où nous en sommes

- Travaux antérieurs du dépôt : un audit de critères de jugement utilisés en
  cancérologie. Les calculs sont reproduits, mais les 40 valeurs tirées des
  articles n'ont été vérifiées par personne.
- Preuve Lean : réparée, 21 théorèmes vérifiés. Ils portent sur de la
  géométrie, pas encore sur la biologie.
- **Choix du modèle (étape en cours).** Trois familles d'interrupteurs
  épigénétiques ont été confrontées à la littérature :

| Famille | Verdict provisoire |
|---|---|
| Rétroaction sur les marques des nucléosomes | Retirée : la condition de bistabilité est déjà publiée sous forme exacte |
| Propagation de H3K27me3 par PRC2 | Retirée pour sa forme générale, couverte par les mêmes travaux |
| Maintien de la méthylation de l'ADN | Retirée, sous réserve : un article de 2006 semble déjà contenir l'analyse |

Les trois pistes sont donc retirées, provisoirement : ce que le projet
voulait démontrer sur ces modèles l'a déjà été. C'est un résultat négatif,
et il est publié comme tel. Ces verdicts viennent de lectures faites par
l'IA, pas encore par une personne. Le détail est dans
`results/g1c_semantic_screen.md`.

- **Un modèle plus particulier a ensuite été retenu, provisoirement** : un
  modèle de 2026 où chaque site CpG est non méthylé, à moitié méthylé ou
  méthylé, et où les sites voisins s'entraident, avec les enzymes DNMT
  (qui écrivent) et TET (qui effacent). Aucune analyse exacte de ce modèle
  n'a été trouvée. Sa version simplifiée est écrite dans `program/MODEL.md`.
- **Premier résultat sur ce modèle** : pour un jeu de valeurs choisies, il
  possède deux états stables, l'un peu méthylé, l'autre très méthylé,
  séparés par un seuil. C'est démontré dans Lean
  (`lean/MethylationSwitch.lean`) et recalculé par un second programme en
  fractions exactes. C'est le même dessin que l'interrupteur du module 4,
  avec deux variables au lieu d'une. Réserves : la simplification est la
  nôtre, pas celle des auteurs ; personne n'a vérifié que les équations
  ont été bien recopiées ; les valeurs ne sont pas réalistes.

- **Une région entière, pour un cas particulier.** Quand on impose au modèle
  d'être symétrique (méthyler et déméthyler vont à la même vitesse), on sait
  maintenant dire exactement pour quelles valeurs il a deux états stables :
  il faut que l'entraide entre sites voisins dépasse un seuil, donné par une
  formule. C'est démontré dans Lean (`lean/MethylationRegion.lean`) pour
  toutes les valeurs à la fois, et retrouvé par un calcul indépendant sur
  2 000 tirages. C'est la version à deux variables du seuil « a supérieur à
  4 fois b » du module 4. Réserve : la symétrie est une commodité de calcul,
  pas une propriété connue des cellules.

- **Une condition nécessaire, pour le modèle complet.** Dans ce modèle, un
  site passe de non méthylé à méthylé en deux étapes, et chaque étape peut
  être aidée par les voisins déjà méthylés ; de même en sens inverse avec
  les voisins non méthylés. Il est maintenant démontré que le modèle ne
  peut avoir deux états que si les **deux** étapes d'un même sens sont
  aidées : aider une seule étape dans chaque sens ne suffit jamais
  (`lean/MethylationNecessity.lean`). C'est la même leçon que la section 4
  du module 4 : sans coopération, pas d'interrupteur. L'idée est venue d'un
  balayage au hasard de 300 000 jeux de valeurs, qui ne prouvait rien ; la
  preuve est venue ensuite.

## 8. Ta place dans le projet

Tu es là pour apprendre, à ton rythme, avec ton père et ton grand-père. Le
parcours `cours/README.md` compte huit modules ; chacun se termine par une
chose à faire qui sert au projet. Rien n'est exigé, et « je ne sais pas »
est une réponse acceptée. Au fil des modules, tu pourras :

1. **Vérifier le dossier biologique** `docs/ETUDE-BIOLOGIQUE-G1.md`. Il a été
   rédigé par l'IA, en grande partie de mémoire. Chaque fait y porte une
   étiquette ; ceux marqués « mémoire » attendent ta confirmation ou ta
   correction, avec une référence (module 3).
2. **Lire un ou deux articles** de la liste de la section 6 du dossier
   et dire, pour chacun, si l'analyse mathématique y est réellement
   démontrée ou seulement simulée. C'est l'examen que la méthode exige et
   que l'IA ne peut pas faire à sa propre place (module 7). Ta lecture est
   inscrite comme celle d'une étudiante ; une personne qualifiée confirme
   avant qu'un verdict ne change.
3. **Tenir ton carnet** `cours/CARNET.md` : ce que tu as fait, compris, pas
   compris, et les erreurs trouvées dans le cours.

## 9. Petit lexique

- **Bistable** : qui possède deux états stables.
- **Dépôt** : le dossier partagé qui contient tous les fichiers du projet et
  leur historique.
- **Encadrement** : deux nombres entre lesquels la vraie valeur se trouve à
  coup sûr.
- **État stationnaire** : situation où plus rien ne varie.
- **Lean** : logiciel qui vérifie les démonstrations mathématiques.
- **Pré-enregistrement** : texte daté, écrit avant un test, qui fixe ce qui
  comptera comme succès ou comme échec.
- **Raide** : se dit d'un système où coexistent des vitesses très
  différentes, difficile à calculer avec précision.
- **Témoin positif, témoin négatif** : cas de contrôle dont la réponse est
  connue, pour vérifier que l'outil fonctionne.
