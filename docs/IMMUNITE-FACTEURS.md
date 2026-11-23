# Stress, inflammation, virus et perturbateurs : passent-ils par le système immunitaire pour agir sur le cancer ?

*23 novembre 2026. Synthèse, pas un résultat de test : aucun calcul nouveau sur des données n'est fait
ici. Les nombres viennent de nos journaux (tests déjà faits) ou de la revue de littérature
[LITTERATURE-FACTEURS-IMMUNITE.md](LITTERATURE-FACTEURS-IMMUNITE.md) (DOI vérifiés). Rédigé par un
modèle de langage (Claude) à la demande de Xavier Callens ; non relu par une personne. Aucune
affirmation clinique : rien ici ne concerne une personne.*

## 1. L'idée à évaluer

Le système immunitaire détruit une partie des cellules qui ont mal muté. Si un facteur l'affaiblit,
davantage de clones passent, donc davantage de cancers. Quatre familles de facteurs sont
soupçonnées : le stress, l'inflammation chronique, certains virus, et les perturbateurs
endocriniens ou autres substances toxiques pour l'immunité.

Dans nos modèles, c'est exactement la chaîne du modèle R :

```
facteur  →  baisse du contrôle immunitaire E  →  risque du modèle des cellules M × [1 + Γ (1 − E)]
         (bloc B)                               (bloc A : Γ, mesuré par E38)
```

Pour que l'idée tienne, il faut **quatre maillons** :
- (a) un mécanisme chez l'animal ou en culture ;
- (b) chez l'humain, le facteur abaisse une mesure immunitaire ;
- (c) chez l'humain, le facteur va avec plus de cancers ;
- (d) chez l'humain, c'est bien **par l'immunité** que (c) passe.

## 2. Ce que dit la littérature (résumé de la revue)

| Famille | (a) mécanisme | (b) facteur → immunité (humain) | (c) facteur → cancer (humain) | (d) voie immunitaire montrée |
|---|---|---|---|---|
| Stress, dépression | fort (glucocorticoïdes et adrénaline épuisent les T CD8 dans les tumeurs, souris) | faible (petites études, activité NK) | **nul** dans la méta-analyse sur données individuelles (18 cohortes), sauf poumon, qui s'efface avec le tabac | **absente** |
| Inflammation (CRP, IL-6) | oui, mais aussi pro-tumorale directe | indirecte | associations, mais **pas de dose-réponse** pour le côlon (1,002 par unité de ln CRP), limitée aux 10 premières années : signe d'une tumeur cachée qui élève la CRP | **absente** |
| Virus oncogènes (HPV, hépatites, EBV, HHV-8) et VIH | fort | fort (VIH : CD4) | fort, pour les cancers **causés par ces virus** | **oui, mais étroite** : gradient de CD4 (ATHENA) ; même profil chez les greffés et avec le VIH |
| CMV | — | **fort** (perte des T CD8 naïfs, comme 40 ans de vieillissement) | ne survit pas à l'ajustement (mortalité par cancer 1,21, intervalle 0,91–1,81) | jamais testée |
| PFAS | oui | **le mieux mesuré** : −49 % d'anticorps vaccinaux par doublement chez l'enfant ; effet critique retenu par l'EFSA | mince (thyroïde nul) ; PFOA classé Groupe 1 par le CIRC, mais sur un mécanisme **non immunitaire**, pour testicule et rein | **absente** |
| Organochlorés, dioxine | oui | partielle | lymphome non hodgkinien OR 1,40 ; dioxine (Seveso) tous cancers 1,80 par ×10 | indice seulement (le lymphome est un cancer sensible à l'immunité) |
| Cadmium, plomb, bisphénol A, phtalates | partiel | fragmentaire | cadmium–sein 1,13, très hétérogène et confondu par le tabac ; BPA et phtalates : rien d'utilisable | **absente** |

**La leçon principale.** L'immunité protège surtout contre les cancers **causés par des virus**. Chez
les greffés et chez les personnes vivant avec le VIH, les cancers fréquents du sein, de la prostate
et du côlon ne sont pas augmentés. Notre propre transcription d'E38 le montre aussi : SIR greffés /
VIH sein 0,85 / 0,63, prostate 0,92 / 0,48, côlon-rectum 1,24 / 0,64. Le poumon est en revanche
augmenté dans les deux groupes (1,83 / 1,97), sans doute en partie par le tabac. La revue propose
d'imposer Γ ≈ 0 pour le poumon : nos données ne le permettent pas, la question reste ouverte.

## 3. Ce que nos propres tests en disent déjà (réutilisation)

Tous ces nombres sont **déjà imprimés** dans nos journaux, sur la mort par cancer dans NHANES.

| Facteur | Test | Résultat sur la mort par cancer | Ce que le test a ajouté |
|---|---|---|---|
| Inflammation (CRP, log) | E9 (`pooled_risk_factors_b_log.txt`) | ×1,167 par écart-type [1,059 ; 1,287] | — |
| Composite d'inflammation | E27 (`specificity_log.txt`) | +0,188 (cancer) contre +0,345 (autres décès) | **partagé** : va plus encore avec les autres décès, donc marque l'état général |
| Obésité → CRP | E10 (`mediators_and_ml_b_log.txt`) | la CRP porte 43 % de l'effet de l'obésité | intervalles larges |
| Hépatite C | E20 (`cell_leads_model_log.txt`) | ×1,48, rapport de vraisemblance 4,81 sous le seuil 7,24 | non gardée (36 décès seulement) |
| Hépatite B, HPV 16/18 | E20 | ×0,94 ; ×0,73 | rien |
| Perturbateurs (10 substances) | E11, E12, E34 | aucune ne passe ; phtalate 1,21 non répliqué (1,04) | puissance insuffisante pour 5 sur 9 (E34) |
| Cadmium | E10 | porte 42 % de l'effet du tabac | marqueur de la quantité fumée autant que cancérogène |
| Lymphocytes, rapport neutrophiles/lymphocytes, thymus | E25, E37 | nuls (−0,018 par écart-type) | R explique pourquoi : effet attendu trop petit |
| Lymphopénie (queue basse) | **E42**, en cours | — | test direct du seul lien de R qui survit |
| Stress, dépression | — | **jamais testé** | les données (PHQ-9, 2005–2014) ne sont pas encore téléchargées |

## 4. Le modèle R comme filtre : quel affaiblissement immunitaire faudrait-il ?

R permet une vérification simple, sans nouvelle donnée. Si un facteur agissait **seulement par
l'immunité**, son rapport de risque HR exigerait une perte de contrôle immunitaire

```
ΔE = (HR − 1) / Γ
```

On prend Γ = 0,802, la marge spécifique mesurée dans E38 (greffés, pondérée par les décès). Avec
cette convention, ΔE = 1 correspond à l'immunosuppression d'un greffé. Ce sont des lectures
dérivées de nombres déjà imprimés, pas des tests.

| Facteur (nos journaux) | HR | ΔE nécessaire | Lecture |
|---|---|---|---|
| CRP, par écart-type | 1,167 | 0,21 | un écart-type de CRP vaudrait le cinquième de l'immunosuppression d'un greffé : invraisemblable pour une prise de sang ordinaire |
| Composite d'inflammation, par écart-type | 1,21 | 0,26 | idem ; de plus E27 le dit partagé avec les autres décès |
| Phtalate (E11, non répliqué) | 1,21 | 0,26 | idem ; et la réplication donne 1,04, soit 0,05 |
| Hépatite C | 1,48 | 0,60 | impossible par l'immunité seule : le virus cause directement le cancer du foie |
| Lymphopénie, Warny (non hématologique, Γ = 0,536) | 1,67 | 1,25 | plus qu'un greffé : c'est le verdict W d'E38 (non informatif). La lymphopénie marque aussi l'état général (mortalité toutes causes 1,63 chez Warny). |

**Conclusion de cette lecture.** Si les associations vues pour l'inflammation et les perturbateurs
passaient par l'immunité, il faudrait des affaiblissements immunitaires d'une taille qu'on ne
voit que chez les greffés. Or même les greffés n'ont pas plus de cancers du sein, de la prostate
ou du côlon. Ces associations passent donc **surtout par d'autres voies** : effet direct, causalité
inverse (une tumeur cachée qui élève la CRP), état général, ou confusion par le tabac. La voie
immunitaire peut exister, mais elle serait petite pour l'ensemble des cancers, ce qui rejoint E25,
E37 et E38.

**Ce que cela n'exclut pas.** Un effet immunitaire réel sur les cancers **sensibles à l'immunité**
(liés aux virus, lymphomes), qui sont une minorité des décès. Le fichier public de mortalité de
NHANES ne donne pas l'organe du cancer, donc nos données ne peuvent pas isoler ces cancers.

## 5. Ce qu'on peut encore tester avec nos données : proposition E43

Le maillon (b), « le facteur abaisse-t-il une mesure immunitaire ? », **n'a jamais été mesuré**
dans nos données. Il ne demande pas de lire les décès.

**E43 (proposé, non enregistré).** Dans NHANES, les facteurs suivants abaissent-ils les mesures
immunitaires disponibles ?
- **Facteurs :** PFOS et PFOA (déjà sur le disque) ; cadmium et plomb (sur le disque) ; CRP (sur le
  disque) ; hépatite C (sur le disque) ; CMV (sérologie 1999–2004, à télécharger) ; dépression,
  PHQ-9 2005–2014 (à télécharger, données publiques des CDC).
- **Mesures immunitaires :** numération des lymphocytes et lymphopénie (CBC) ; parts de lymphocytes
  T CD8 et CD4, de cellules NK et de lymphocytes B estimées par la méthylation (1999–2002,
  sous-échantillon).
- **Réponses connues à retrouver d'abord :** le CMV abaisse les T CD8 naïfs (revue, DOI vérifié) ; le tabac
  élève les globules blancs (connu, source à vérifier avant l'enregistrement).
- **Puis la chaîne R :** pour chaque facteur qui abaisse une mesure immunitaire, R prédit un effet
  sur la mort par cancer égal à Γ·ΔE. On le compare à l'effet déjà imprimé dans nos journaux
  (section 3). R est **réfuté pour ce facteur** si l'effet prédit dépasse la borne haute observée.
  Un effet prédit petit et compatible ne prouve rien de plus.
- **Avant tout :** l'étude de puissance P0 sur les effectifs réels, sans lire les mesures
  immunitaires contre les facteurs. Les fenêtres où PFAS et méthylation sont mesurés ensemble sont
  petites : P0 dira si c'est faisable.

## 5 bis. Résultats d'E42 et d'E43 (23 novembre 2026)

Chaque test a suivi la règle P0, a été audité, pré-enregistré seul et lancé une fois.

**E42, la lymphopénie (C-062).**
- **Réponse connue retrouvée :** dans NHANES, les personnes sous 1,1 × 10⁹ lymphocytes/L meurent
  plus d'un cancer : rapport 1,59 [1,21 ; 2,10], contre 1,67 chez Warny.
- **L'excès est dans la queue basse (confirmé).** La droite sur la numération est plate (−0,026 par
  écart-type), dans l'intervalle que le lien « en queue » de R avait prédit ([−0,040 ; −0,020]).
  C'est la première donnée qui appuie ce lien autrement que par l'algèbre.
- **Mais c'est partagé :** la lymphopénie va autant, et même un peu plus, avec les autres décès
  (1,78). Elle marque l'état général autant que le contrôle immunitaire des tumeurs (lecture : la
  porte de puissance de cette ligne n'était pas franchie). Une tumeur cachée ne l'explique pas : sans
  les cinq premières années, 1,78.

**E43, les facteurs contre les cellules immunitaires (C-063).**
- **Aucun facteur n'abaisse les lymphocytes.** PFOS, PFOA, cadmium, plomb, CRP et hépatite C vont
  tous avec un peu plus de lymphocytes (six lignes réfutées).
- La CRP va avec un peu plus de lymphopénie (confirmé).
- Les baisses de parts estimées par la méthylation (CRP, cadmium) disparaissent une fois converties
  en nombres de cellules : elles viennent de la hausse des neutrophiles.
- Le maillon (b) n'est donc pas vu pour les nombres de cellules. La fonction (réponse vaccinale sous
  PFAS, par exemple) n'est pas testée.

**Ce que cela change.** La chaîne « facteur → moins de lymphocytes → plus de cancers » n'est pas
vue dans nos données : le premier maillon manque pour tous les facteurs testés, sauf la CRP vers
la lymphopénie, et le dernier maillon (lymphopénie → cancer) est réel mais partagé avec les autres
décès. Les associations des facteurs avec la mort par cancer passent donc surtout par d'autres
voies, ce que la lecture de la section 4 annonçait.

**E45, la dépression (C-064).** Sur 19 466 adultes (2005–2014), les symptômes dépressifs (questionnaire
PHQ-9) vont avec un peu moins de lymphocytes et un rapport neutrophiles/lymphocytes un peu plus haut
(par écart-type du score : −0,015 et +0,031 écart-type ; score de 10 ou plus : −0,086 et +0,107). C'est
le premier maillon (b) vu dans nos données, mais petit : un affaiblissement de 0,05 écart-type par
écart-type du score est exclu. Aucun décès n'a été lu ; rien ne dit que la dépression cause ce
changement, ni qu'il passe par le contrôle immunitaire des tumeurs. La lymphopénie, en lecture seule :
OR 1,20 par écart-type.

**E44, les PFAS et la réponse aux vaccins (C-065).** Premier test sur la *fonction* immunitaire. Sur les
12–49 ans de NHANES (1999–2012), la somme des quatre PFAS va avec un titre d'anticorps de la rubéole
plus bas de 8,8 % à chaque doublement [−12,3 ; −5,1] (confirmé) ; chez les 12–19 ans, −13,1 %, ce qui
retrouve le chiffre publié (Stein 2016, −13 % pour le PFOS). Mais l'anticorps de l'hépatite B ne baisse
pas (rapport de cotes 1,05 ; réfuté). Un anticorps baisse, l'autre non : le signal est réel mais
partiel. Transversal ; un titre mêle réponse au vaccin, déclin dans le temps, infection et cohorte
d'âge. Rien sur le cancer : aucun lien entre ce titre et un cancer n'est inscrit, donc R ne l'utilise pas.

**E46, la randomisation mendélienne (C-066).** Premier test du lien causal « moins de lymphocytes → plus de
cancers contrôlés par l'immunité », avec des données génétiques libres (catalogue GWAS, licence CC0).
Une variation génétique durable du nombre de lymphocytes ne baisse pas le risque de mélanome et de
lymphome plus que celui de cancers peu contrôlés (contraste +0,056, écart-type 0,055) ; un effet aussi
grand que celui de la littérature (rapport 0,84) est exclu. En lecture seule : le côlon (0,90) et le sein
(0,93) baissent un peu par écart-type, comme dans les publications. Limites : des écarts génétiques à vie
dans la zone normale, pas une lymphopénie acquise : cela ne réfute pas l'excès de la queue basse (E42) ;
la puissance reposait sur un niveau de pléiotropie choisi après avoir vu le tableau ; chevauchement
partiel avec la UK Biobank.

**Bilan de la série (E42 à E46).** L'immunité est un peu touchée par la dépression et par les PFAS, un
lymphocyte bas va avec la mort par cancer mais autant avec les autres causes, et l'effet génétique à vie
sur les cancers contrôlés par l'immunité n'est pas là. Aucun test n'établit que l'affaiblissement
mesuré mène à plus de cancers.

## 6. Ce qu'il faudrait au-delà de nos données

- Une cohorte qui mesure ensemble une exposition, un phénotype immunitaire fin (T naïfs, mémoire,
  épuisés, NK, Treg) et les cancers **par organe**, avec un long suivi. La revue n'en a trouvé
  aucune.
- L'organe du cancer dans le suivi de mortalité (fichiers à accès restreint de NCHS), pour séparer
  les cancers sensibles à l'immunité.

## 7. En une phrase

Le lien « facteur → immunité affaiblie → cancer » est solide pour les virus qui causent eux-mêmes
des cancers. Il n'est pas montré chez l'humain pour le stress, l'inflammation ou les perturbateurs.
Le modèle R, calibré sur les greffés, indique que s'il existe, il est trop petit pour expliquer les
associations observées sur l'ensemble des cancers.
