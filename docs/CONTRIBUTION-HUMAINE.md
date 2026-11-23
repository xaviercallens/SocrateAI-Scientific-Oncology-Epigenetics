# Contribution humaine : ce qui est déclaré, et ce qui ne l'est pas

*Déclaration du 23 novembre 2026, faite par le premier auteur (Xavier Callens) en conversation avec
l'assistant qui rédige ce dépôt. Notée par un modèle de langage (Claude) ; la déclaration est celle du
premier auteur, pas celle de l'assistant.*

## Ce que le premier auteur déclare

- Il a **lu les documents** du projet et **participé à leur élaboration**.
- Il déclare qu'**Henry Maurin** (médecin, co-auteur) en a fait autant. Cette déclaration au sujet
  d'Henry est **rapportée par le premier auteur** ; Henry ne l'a pas encore confirmée de sa propre main
  dans le dépôt (voir « Comment la rendre vérifiable »).

Ces mots sont écrits tels quels, sans ajout de ma part : je ne sais pas quels documents précis ont été
lus, ni quelles parties ont été discutées, et je ne le déduis pas.

## Ce qui n'est pas affirmé

- **Ce n'est pas une évaluation indépendante par des pairs.** Les trois auteurs sont les mêmes personnes
  que celles qui déclarent avoir lu.
- **La déclaration ne couvre pas, à ma connaissance, une vérification ligne à ligne** des scripts, des
  démonstrations Lean, des journaux ni de la transcription des constantes du modèle publié. Aucune trace
  d'une telle vérification n'existe dans le dépôt. Les niveaux A à X du registre restent donc ceux qu'ils
  étaient : un « vérifié formellement » veut dire que le noyau Lean a accepté l'énoncé, pas qu'une personne
  l'a lu.
- **Rien ici ne concerne Aurélia Callens** : sa contribution n'est pas décrite par cette déclaration.
- Les dépôts de code et de texte ont été rédigés par un grand modèle de langage (Claude, Anthropic) sous la
  direction du premier auteur ; le modèle n'est pas auteur.

## Pourquoi cette contribution n'est pas visible, et ce que cela change

Les commits du dépôt ont tous le même compte comme auteur et la même signature d'assistant ; les
avertissements « rédigé par un modèle de langage ; non relu par une personne » en tête de chaque
pré-enregistrement et de chaque journal sont des **mentions datées**, écrites au moment de la rédaction :
elles sont conservées telles quelles (les pré-enregistrements et les journaux ne sont pas modifiés après
coup). Les mentions **globales** (README, manifeste, livres, fiche Zenodo) sont mises à jour pour renvoyer
à ce document. Le fil des décisions du premier auteur se trouve dans les transcripts de travail, archivés
hors du dépôt (voir `docs/TRANSCRIPTS-ET-REPRODUCTIBILITE.md`).

## Comment la rendre vérifiable

1. **Chaque personne confirme elle-même**, datée, dans son propre fichier de vérification
   (`data/verification/*.psv` : fichiers que l'assistant n'a pas le droit d'écrire).
2. **Une liste de lecture par document** : qui l'a lu, à quelle date, avec quelles remarques, écrite par
   la personne.
3. **Les corrections de lecture** (comme celles d'Henry sur les notes du 21 novembre, déjà consignées dans
   les livres) restent consignées avec leur date.
4. Une version Zenodo ultérieure peut citer cette déclaration ; elle ne devient une relecture indépendante
   que si des personnes extérieures aux trois auteurs lisent le travail.

---

# Human contribution: what is declared, and what is not (summary)

On 23 November 2026 the first author (X. Callens) declared, in conversation with the assistant that drafts
this repository, that he **has read the documents and taken part in their elaboration**, and that Dr H.
Maurin (physician, co-author) did too. The statement about Dr Maurin is **reported by the first author**
and has not yet been confirmed by Dr Maurin in his own verification file. The text is recorded as stated;
the assistant does not know which documents or parts were read.

**Not claimed:** independent peer review (the three authors are the same people); a line-by-line check of
the scripts, Lean proofs, logs or the transcription of the published model (no record of one exists); any
statement about A. Callens. The dated per-document disclaimers in pre-registrations and logs are kept as
written (those files are frozen); the global statements (README, manifesto, books, Zenodo record) point
here. To make the contribution verifiable, each person should confirm it themselves, dated, in their own
verification file, which the assistant must not write.
