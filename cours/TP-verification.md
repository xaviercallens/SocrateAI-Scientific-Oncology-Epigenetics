# Travail pratique — vérifier dix valeurs dans les articles

Rédigé par une IA, non relu. À faire après le module 6. Protocole complet :
`protocol/PREREG-G0.1-human-verification.md`.

## Pourquoi c'est toi

L'étude II du projet repose sur 40 valeurs qu'une IA a relevées dans des
articles. Personne ne les a vérifiées. Une IA ne peut pas se contrôler
elle-même : il faut une personne. Xavier a décidé le 17 novembre 2026 que ta
vérification de dix valeurs, recoupée par Henry sur quatre d'entre elles,
compte comme la première vérification humaine du projet.

Tu ne cherches pas à confirmer. Tu cherches ce qui est écrit dans l'article.
Si l'IA s'est trompée, c'est un résultat, et il sera publié.

## Ce qu'il te faut savoir

- **r** est un coefficient de corrélation, entre −1 et 1. **R²** est son
  carré (pour une relation simple), entre 0 et 1. Un r de 0,80 correspond à
  un R² de 0,64 : confondre les deux change la catégorie.
- Sur PubMed, les exposants disparaissent : un « R2 » peut s'afficher « R ».
  Fie-toi aux mots du texte (« coefficient of determination » pour R²,
  « correlation coefficient » pour r), pas au symbole.
- **Niveau essai.** La valeur doit mesurer le lien entre l'**effet du
  traitement** sur le critère de substitution et l'effet du traitement sur
  la survie, d'un essai à l'autre (en anglais : *trial-level*, corrélation
  entre *treatment effects*, entre *hazard ratios*). Si elle relie les
  résultats bruts de patients ou de groupes (*patient-level*,
  *individual-level*, *arm-level*), la ligne ne devrait pas figurer dans
  l'étude : c'est le drapeau `LEVEL`.

## Marche à suivre, ligne par ligne

Lignes 1 à 10 de `data/VERIFICATION-SHEET.md`. Compte dix à quinze minutes
par ligne au début.

1. Ouvre l'article par son lien PubMed. Lis le résumé en entier. Si le texte
   complet est accessible librement, ouvre aussi la section des résultats.
2. Trouve la phrase qui donne le lien au niveau essai. Recopie-la dans la
   colonne `comment` (quelques mots suffisent pour la retrouver).
3. Note ce que **tu** lis : type (r ou R2), valeur, intervalle à 95 %.
4. Note le niveau : `trial`, `other` ou `unsure`.
5. Seulement ensuite, compare avec les colonnes « claimed » de la feuille et
   choisis le drapeau :
   - `OK` : tout concorde ;
   - `DIFF` : une valeur, un intervalle ou le type diffère ;
   - `LEVEL` : ce n'est pas un lien au niveau essai ;
   - `NOTFOUND` : tu ne trouves pas la valeur dans ce que tu peux lire ;
   - `UNSURE` : tu ne peux pas trancher. C'est une réponse valable.
6. Écris la ligne dans `data/verification/aurelia.psv`, avec la date.

## Règles

- Travaille seule sur ces lignes. Ne montre pas ton fichier à Henry avant
  qu'il ait rempli le sien (lignes 1 à 4), et ne regarde pas le sien.
- Ne demande à aucune IA de lire l'article ou de remplir le fichier à ta
  place. Tu peux lui demander le sens d'un mot d'anglais ou de statistique.
- Ne corrige pas une ligne après avoir vu celle d'Henry. Si tu changes
  d'avis, ajoute une ligne de commentaire datée.
- Les lignes 1 à 4 portent des intervalles étonnamment étroits. Regarde-les
  de près, sans idée préconçue.

## Ensuite

Quand les deux fichiers sont enregistrés, le projet calcule : la part de
valeurs fausses relevées par l'IA, ton accord avec Henry sur les quatre
lignes communes, et le nombre de lignes vérifiées sur 40. Ces chiffres sont
publiés tels quels. Note dans ton carnet ce que l'exercice t'a appris sur la
lecture d'un résumé.
