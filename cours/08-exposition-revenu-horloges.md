# Module 8 — Exposition, revenu et horloges épigénétiques

**Rédigé le 21 novembre 2026** par un modèle de langage (Claude, Anthropic),
à la demande de Xavier. **Non relu par une personne.** Rien ici n'est un avis
médical. Durée : 2 heures.

## La question de départ

Elle vient d'une discussion à trois, avec ton père et ton grand-père : les
cancers augmentent, chez l'enfant aussi ; est-ce dû aux perturbateurs
endocriniens, par l'épigénétique ? Et cela dépend-il du métier ou du revenu ?

## 1. Découper une affirmation en maillons

« Les perturbateurs endocriniens causent des cancers par l'épigénétique »
contient quatre affirmations :

1. les cancers deviennent plus fréquents ;
2. un produit modifie les marques épigénétiques de cellules humaines ;
3. la modification dure après l'exposition ;
4. la modification durable cause un cancer.

Une chaîne ne vaut que son maillon le plus faible. Le projet a cherché, pour
chacun, ce que des données publiques permettent de dire.

## 2. Ce qui a été trouvé

Six tests, tous écrits avant de regarder les données (dossier `protocol/`,
fichiers `PREREG-E1` à `PREREG-E6`). Les journaux sont dans `results/`.

| Test | Question | Réponse |
|---|---|---|
| E1 | Trois produits changent-ils la méthylation de cellules en culture ? | Pas de façon distinguable du bruit (test peu puissant) |
| E2 | Les ouvriers sont-ils plus exposés ? | Au plomb, oui. Aux cinq perturbateurs dosés, non |
| E2 | Et selon le revenu ? | Oui, mais dans les deux sens selon le produit |
| E3 | Acheter bio va-t-il avec moins de pesticides ? | Non (plutôt un peu plus) |
| E4 | Bas revenu, plus de décès par cancer ? | Oui. Le tabac en explique une partie, pas tout |
| E5 | Une horloge épigénétique relie-t-elle revenu et cancer ? | Oui en apparence |
| E6 | Quelle partie de l'horloge ? | Celle qui enregistre le tabac. E5 est corrigé |

## 3. Ce qu'est une horloge épigénétique

Avec l'âge, la méthylation de certains sites de l'ADN change de façon
régulière. En combinant quelques centaines de sites, on calcule un « âge
épigénétique ». S'il dépasse l'âge réel, on parle d'**accélération**.

Certaines horloges ont été réglées pour prédire l'âge (Horvath), d'autres
pour prédire le décès (GrimAge). GrimAge est construite à partir de dix
estimations lues dans la méthylation, dont une du **tabac fumé pendant la
vie**. C'est ce détail qui compte ici.

## 4. La leçon : « à tabac égal » ne veut rien dire sans mesure

E5 trouvait que l'horloge annonçait le décès par cancer « même à tabac
égal ». Mais le tabac était mesuré par ce que les personnes déclaraient.
E6 a ajouté l'estimation du tabac lue dans la méthylation : le lien a
disparu.

Deux choses à retenir :

- **Un marqueur n'est pas une cause.** L'horloge enregistre le tabac ; elle
  ne cause pas le cancer.
- **Ajuster sur une variable mal mesurée n'ajuste qu'à moitié.** C'est ce
  qu'on appelle la confusion résiduelle (voir le module 6).

## 5. Ce qui n'est pas établi

- Aucun lien entre perturbateurs endocriniens et cancer.
- Rien sur l'enfant : aucune donnée publique trouvée ne suit, chez les mêmes
  enfants, l'exposition avant la naissance, la méthylation et le cancer.
- Aucune cause. Ce sont des associations, chez des adultes américains, avec
  un seul prélèvement d'urine et une seule journée d'alimentation.

## Exercices pour le carnet

1. Pour chacun des quatre maillons, écris quelle expérience ou quelle étude
   le prouverait. Laquelle est faisable chez l'humain ?
2. Dans E3, les acheteurs de bio ont un peu *plus* de pesticides
   organophosphorés dans l'urine. Propose deux explications qui ne
   contredisent pas l'idée que le bio contient moins de pesticides.
3. Dans E4, les hauts revenus déclarent plus souvent avoir eu un cancer,
   mais en meurent moins. Comment les deux peuvent-ils être vrais ?
4. Pourquoi E6 a-t-il été écrit *avant* d'ouvrir les neuf autres
   composantes de l'horloge ? Qu'aurait-on risqué en regardant d'abord ?
5. Trouve dans `protocol/AMENDMENTS.md` la vérification faite « après coup »
   sur E4. Va-t-elle dans le sens de la conclusion enregistrée, ou contre ?
