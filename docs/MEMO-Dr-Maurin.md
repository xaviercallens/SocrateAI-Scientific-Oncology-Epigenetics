# Mémo à Henry Maurin et Aurélia Callens — modèle et envois

Mémo court, envoyé à chaque étape du programme. Rédigé par un modèle de
langage (Claude, Anthropic) sous la direction de X. Callens. Recopier le
modèle, remplir les cinq rubriques, ne rien ajouter qui ne figure pas dans le
dépôt.

Destinataire : Dr Henry Maurin (relecture médicale).
Copie : Aurélia Callens (étude biologique et références).

---

## Modèle à réutiliser

**Objet :** Programme oncologie et épigénétique — point du [DATE]

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
[Deux ou trois lignes. Un fait par ligne, avec le fichier du dépôt.]

**2. Ce que cela établit, et ce que cela n'établit pas**
[Le verdict tel qu'il a été fixé d'avance, y compris s'il est négatif ou
« insuffisant ». Niveau de preuve : A vérifié par le noyau Lean, C calculé et
audité, L cité, X non vérifié.]

**3. Ce qui t'est demandé**
[Une seule demande, avec le temps estimé. Sinon : « Rien cette fois, pour
information. »]

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les textes, le code et les lectures sont produits par une IA ; aucun n'est
présenté comme relu par toi tant que tu ne l'as pas relu.
[Ajouter les limites propres à l'étape.]

**5. Prochaine étape**
[Une ligne.]

Bien à toi,
Xavier

---

## Premier envoi — 17 novembre 2026

**Objet :** Programme oncologie et épigénétique — point du 17 novembre 2026

Cher Henry,

**1. Ce qui a été fait depuis le dernier mémo**
- Le dépôt a été rechargé et quatre résultats ont été recalculés : les sorties
  sont identiques aux journaux enregistrés (`program/CLAIMS.psv`, lignes C-001
  à C-004).
- Un manifeste, un objectif et une boucle de travail ont été rédigés
  (`MANIFESTO.md`, `program/GOAL.md`, `program/LOOP.md`).
- Un registre des affirmations, avec un contrôle automatique qui rejette les
  registres fautifs, a été ajouté (`sim/check_ledger.py`).

**2. Ce que cela établit, et ce que cela n'établit pas**
Rien de nouveau sur le plan scientifique. L'objectif est élargi : en plus de
l'audit des critères de substitution, étudier un petit modèle mathématique de
mémoire épigénétique (commutateur bistable), avec des calculs numériques
certifiés et, là où une preuve est annoncée, une vérification formelle en
Lean. Trois familles de modèles seront d'abord confrontées à la littérature
existante : rétroaction sur les modifications des nucléosomes, maintien de la
méthylation de l'ADN, propagation de H3K27me3 par PRC2. Si le résultat existe
déjà, la piste est retirée et citée. L'étude biologique et les références
d'Aurélia serviront de base à ce choix ; elles ne figurent pas encore dans le
dépôt.
État du registre : 0 affirmation de niveau A, 4 de niveau C, 1 citée,
4 non vérifiées.

**3. Ce qui t'est demandé**
Rien d'urgent. Ton accord sur l'orientation a été noté dans le dépôt comme un
accord de principe, non comme une relecture. Si tu disposes de trente à
quarante minutes : la feuille `data/VERIFICATION-SHEET.md` (40 valeurs à
comparer aux articles, les quatre plus douteuses en premier) reste le point
qui bloque tout le reste, et elle ne peut pas être confiée à une IA.

**4. Limites à garder en tête**
Aucune recommandation diagnostique ou thérapeutique ne découle de ce travail.
Les textes, le code et les lectures sont produits par une IA ; aucun n'est
présenté comme relu par toi. La preuve Lean du dépôt n'a pas encore été
compilée. Les articles de 2026 cités n'ont été lus qu'au niveau du résumé.
Le programme ne prétend pas « résoudre le cancer » : il vise des énoncés
vérifiables, en petit nombre.

**5. Prochaine étape**
Compiler la preuve Lean existante sous contrôle strict, puis lancer la revue
de l'art antérieur sur la première famille de modèles.

Bien à toi,
Xavier
