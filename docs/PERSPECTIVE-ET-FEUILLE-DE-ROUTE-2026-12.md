# Recul après trois semaines, et feuille de route pour l'ère des modèles plus capables (décembre 2026)

*Rédigé le 2026-12-12 et révisé le 2026-12-13 par un modèle de langage (Claude), à la demande du responsable du laboratoire (Socrate AI Lab, que son responsable décrit comme une association indépendante). Non relu par un humain. Recherche uniquement : aucune recommandation diagnostique ou thérapeutique, aucun conseil de santé. Chaque chiffre renvoie à un fichier du dépôt. **Les sections 3 à 6 sont des propositions et des paris : rien n'y est mesuré, et rien n'y est promis.** Ce document s'accorde avec `docs/JOURNAL-SOCRATE-2026-12.md`. Version anglaise : `docs/PERSPECTIVE-ET-FEUILLE-DE-ROUTE-2026-12-EN.md`.*

## 1. Ce que trois semaines ont réellement produit

**Une boucle qui tourne de bout en bout**, plus que des résultats. Écrire la règle. Figer le code par son empreinte (sha256). Lancer une fois. Analyser une fois. Comparer au hasard. Publier l'échec comme la réussite. Écrire la suite. Cette boucle a survécu à des redémarrages de machine, à un calcul bloqué (diagnostiqué, corrigé par amendement, relancé), et aux erreurs du modèle qui écrit (corrigées par écrit dans `protocol/AMENDMENTS.md`).

**Des résultats petits, datés, comparables entre eux.** Les mots : le **mélange** est la moyenne observée corrigée d'une petite part de la prédiction du modèle ; le **hasard apparié** est la même mesure avec un objet tiré au sort qui ressemble au vrai.

| Volet | Ce qui tient | Ce qui ne tient pas | Fichiers |
|---|---|---|---|
| CellGemma (effet d'un gène éteint) | information propre au gène dans K562, HepG2 et Jurkat (jusqu'à +0,047 contre un autre gène) ; mélange +0,0067 (K562) et +0,0086 (Jurkat) | quatre tests de suite : CD4+ primaires −0,0069 (pas mieux que le hasard) ; iPSC −0,0093 (mieux que le hasard, sous la moyenne observée) ; iPSC à trois contextes −0,0358 ; et le rejeu avec garde de longueur ou autre décodeur, qui ne change rien | `results/jurkat_cellgemma_20261209_facts.md`, `results/cellgemma_blend_prior_20261210_facts.md`, `results/cellgemma_cd4_blend_20261211_facts.md`, `results/cellgemma_ipsc_blend_20261212_facts.md`, `results/cellgemma_ipsc_ctx3_20261212_facts.md`, `results/guard_replay_20261213_facts.md` |
| Espace latent de CellGemma | rho +0,046 au dernier niveau, mieux que le hasard (p 0,001) | moins bien que le texte seul (0,094) ; rien au niveau du milieu | `results/cellgemma_latent_probe_20261213_facts.md` |
| OrgaCell (coupes de tissu) | signatures **mesurées** : information propre au gène dans la rate et le foie | signatures **prédites** : aucun signal dans le tissu (thymus p 0,975 ; foie p 0,25) | `results/orgacell_tissue_match_20261207_facts.md`, `results/orgacell_tcell_predicted_20261209_facts.md` |
| OrgaGemma (métastases) | v4 +0,042 et v5 +0,029 d'AUROC, patients tenus à l'écart | v3 (ÉCHEC contre un registre d'autopsies) ; pour v4, la part qu'apporterait n'importe quelle étiquette ajoutée n'est pas mesurée ; pour v5 (D235), des panels au hasard reproduisent une part médiane de 26,7 % du gain | `results/orgagemma_v4_subtype_20261208_facts.md`, `results/orgagemma_v5_holdout_d235_20261210_facts.md`, `results/orgagemma_v3_sites_20261208_facts.md`, `results/random_panel_share_synthesis_20261210_facts.md` |
| Géométrie des co-mutations (D234, énoncé P1) | réussite dans deux cohortes colorectales (+0,343 et +0,034) ; SYSUCC tient contre des panels au hasard (p 0,015) | TCGA colorectal non distinguable de panels au hasard (p 0,060) ; **sein : ÉCHEC**, différence 0,000 | `results/d234_colorectal_replication_20261212_facts.md`, `results/d234_p1_panel_null_20261212_facts.md`, `results/d234_p1_third_cancer_20261213_facts.md` |
| Statistique et modèle dual (E26) | le modèle statistique s'accorde avec le modèle cellulaire (concordance 0,7956 et 0,7935) | le dual n'améliore ni l'un ni l'autre | `results/dual_model_log.txt` |
| Rejeu d'articles de 2026 | cinq gènes confirmés contre le hasard ; figure reproduite (98 gènes) ; signature neurale 0,741 contre 0,530 pour des panels au hasard | l'énoncé « l'ARN de MR1 n'est pas affecté » : non confirmé (environ 27 % de moins) | `results/mait_enterococcus_replay_20261212_facts.md`, `results/mait_nb_replay_20261213_facts.md`, `results/nrts_replay_20261213_facts.md` |

**La leçon de fond.** La connaissance du modèle est **réelle mais plus faible qu'une moyenne observée** dès qu'on sort des lignées K562 et Jurkat. Ce n'est pas un verdict sur l'approche. C'est une mesure du point de départ, prise proprement.

**Trois causes techniques ont été cherchées, avec une règle écrite avant. Aucune n'explique l'échec.**
- La limite de 700 jetons ne coupe pas la liste : 700 jetons donnent environ 330 à 347 gènes, et l'analyse en garde 250 (`results/decode_length_diagnostic_20261213_facts.md`).
- Dans CD4+, 42 % des réponses s'arrêtent avant 250 gènes. Les écarter laisse le gain à −0,0075 (`results/guard_replay_20261213_facts.md`).
- Le décodeur choisi d'avance pour les cellules immunitaires primaires fait pire : −0,0367 contre −0,0073 (même fichier, seconde analyse nommée comme telle).

## 2. Pourquoi un résultat faible a de la valeur : il fixe un point sur une courbe

Un gain de +0,007 n'a pas d'usage. **Le test qui l'a produit** en a un : données figées par empreinte, découpage figé, règle écrite, contrôle de hasard. Ce test peut être rejoué, inchangé, sur le prochain modèle. Chaque test enregistré devient une **case d'un banc d'essai figé**. Chaque résultat faible est le premier point d'une courbe de progrès.

| Résultat d'aujourd'hui | Ce qu'il deviendrait avec un meilleur modèle ou plus de données | À garder dès maintenant |
|---|---|---|
| CD4+ : pas mieux que le hasard | le test le plus exigeant du banc : le jour où il passe, le modèle sait quelque chose des cellules primaires | données, découpage et règle figés (fait) |
| iPSC : mieux que le hasard, sous l'observé | mesure directe de l'écart restant entre « savoir » et « être utile » | idem, plus les décodages bruts |
| trois contextes valent +0,0066 de plus qu'un seul, dans un test qui échoue (iPSC) | une recette d'usage qui se transpose à tout modèle conditionné | le test est fini : ÉCHEC enregistré, la garde choisit un poids nul |
| signatures prédites sans signal dans le tissu | l'écart que les modèles suivants doivent fermer ; c'est le vrai test d'utilité | les coupes, les règles, les copies de hasard |
| géométrie des co-mutations : colorectal oui, sein non | un test sur un cancer à forte charge de mutations (poumon, mélanome) ; ce serait un nouveau test enregistré, pas un rejeu | le hasard par panels appariés sur la fréquence et la longueur des gènes (fait pour le sein) |
| espace latent sous le texte | le jour où la carte intérieure d'un modèle bat le texte, elle ajoute quelque chose | les représentations extraites et la base texte (0,094) |

## 3. De meilleurs protocoles (version 2 proposée)

Chaque point vient d'un défaut observé, pas d'un principe abstrait.

1. **Banc d'essai figé, indépendant du modèle.** Un registre (`protocol/BENCH-REGISTRY`, à créer : il n'existe pas au 2026-12-13). Une ligne par test : empreintes des données, découpage, règle, commande, et la valeur obtenue par chaque modèle passé. Rejouer le banc sur un nouveau modèle devient une commande, pas un projet.
2. **Trois comparaisons obligatoires, toujours les mêmes** : contre le hasard apparié, contre le mauvais objet (la prédiction d'un autre gène), contre une base sans modèle (par exemple le texte seul, qui atteint 0,094 dans la sonde latente). Un résultat sans les trois ne se lit pas.
3. **Puissance avant le run.** Le test CD4+ a été lancé sans savoir quel gain il pouvait détecter. La règle P0 du dépôt (simulation de la puissance) doit s'appliquer aussi aux tests sur carte graphique. Premier cas appliqué : le test G4 (cinq décodages au lieu de trois, Jurkat) a été jugé enregistrable à 60 extinctions avant d'être enregistré : rejet sous l'hypothèse nulle 0,020, puissance 1,000 à l'effet attendu et 0,887 à la moitié (`results/cellgemma_g4_preflight_20261213_log.txt`, `protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md`). Aucun résultat de G4 n'est sur `main` au 2026-12-13.
4. **Registre du « vu ou non vu ».** Pour chaque jeu : date de dépôt public contre date de sortie du modèle, et jeux d'entraînement déclarés. « Non vu par nous » n'est pas « non vu par le modèle ».
5. **Arrêt séquentiel écrit d'avance.** Regarder à un tiers et aux deux tiers avec un seuil corrigé permettrait d'arrêter tôt un test clairement nul. À enregistrer avant, jamais décidé en cours de route.
6. **Usage sous garde.** N'utiliser le modèle que là où une moitié de validation montre qu'il aide (poids nul sinon). Sur iPSC, la garde a choisi un poids nul : elle n'a fait aucun mal et n'a rien apporté (`results/cellgemma_ipsc_ctx3_20261212_facts.md`).
7. **Le hasard de la statistique testée, par défaut.** Pour tout résultat sur un panel de gènes, tirer des panels aléatoires appariés sur la quantité même que l'on teste.
8. **Chercher avant d'écrire « non calculé »** (erreur faite et corrigée le 2026-12-12).
9. **Un rejeu utilise un test au moins aussi puissant que celui de l'article.** Le premier rejeu de l'article sur MR1 trouvait 0 gène avec un test simple ; un test binomial négatif en trouve 98 (`results/mait_nb_replay_20261213_facts.md`).

## 4. Capturer les données pour l'ère qui vient

Le coût d'un run est payé une fois. Ce qu'on en garde décide de ce qu'on pourra en tirer plus tard.

- **Garder tout ce qu'un run produit**, pas seulement son verdict : textes bruts décodés, invites et graines, gains par gène, cellules de contrôle, et **représentations internes** (états cachés). Le gain par extinction manquait dans le fichier de résultat CD4+ : il a fallu un rejeu pour séparer réponses courtes et longues (`results/decode_length_diagnostic_20261213_facts.md`).
- **Un schéma unique par enregistrement** : identifiant du test, empreinte du code, empreinte des données, modèle et version, précision numérique, date, résultat, contrôles. Le graphe de connaissance (`ontology/`) porte les cohortes, les populations et les liens de réplication. La base AureliaDB (`aureliadb/`) range 326 expériences, dont 78 lues dans `results/*_facts.md` (`aureliadb/README.md`).
- **Des données que nous n'avons pas et qui changeraient l'échelle**, par ordre de faisabilité : (a) perturbations dans des cellules primaires et des organoïdes, avec de vrais contrôles ; (b) coupes de tissu appariées à des perturbations ; (c) cohortes avec suivi, pour relier un score au modèle statistique ; (d) mesures ex vivo d'un laboratoire partenaire (`docs/PROPOSITION-CARNET-ET-EX-VIVO.md`). Aucune n'est acquise.
- **Ouvert par défaut, sans données de tiers** : fichiers dérivés, scripts, protocoles et résultats publics ; jamais de matrice brute d'autrui ni de donnée personnelle.

## 5. Projection : ce qui compterait comme un progrès, dit en nombres

Des attentes réfutables, pour que le futur puisse nous donner tort.

- **Prochaine version du modèle, même banc.** Le mélange passe-t-il au-dessus de zéro sur iPSC et CD4+ (intervalle au-dessus de 0) ? Aujourd'hui : −0,0093 et −0,0069.
- **Utilité dans le tissu.** Les signatures prédites atteignent-elles une part mesurable de l'avance des signatures mesurées ? Aujourd'hui : 4,4 % dans le foie, non distinguable du hasard (`results/orgacell_tcell_predicted_20261209_facts.md`).
- **Espace latent.** La géométrie interne prédit-elle la similarité des effets au-delà du texte seul ? Aujourd'hui : non, +0,046 contre 0,094.
- **Géométrie des co-mutations.** La propriété tient-elle hors du côlon ? Aujourd'hui : non sur le sein, non testée ailleurs.
- **Couplage haut-bas.** Un paramètre du modèle cellulaire fixé de l'extérieur fait-il apparaître, dans le modèle dual, un écart que E26 ne voyait pas ?
- **Machine plus grande.** La version 4 bits du modèle ne reproduit pas la version 16 bits : corrélation médiane 0,359, pour une porte fixée à 0,95 (`results/t4_fidelity_20261204_facts.md`). Les sorties 4 bits restent « non vérifiées ». Les runs cités ici sont en 16 bits ; la répétabilité du 16 bits est supposée, pas mesurée (même fichier). Une carte plus grande permettrait de comparer à la pleine précision.

**Ce qui ne changera pas avec la puissance** : une règle écrite avant, un seul run, un contrôle de hasard, et l'échec publié. Plus les modèles seront capables, plus il sera facile de se tromper de manière convaincante. La rigueur prend de la valeur, elle n'en perd pas.

## 6. Trois dépôts, trois rôles

Les trois dépôts sont publics (vérifié le 2026-12-13). La version du 2026-12-12 décrivait le premier comme privé.

| Dépôt | Ce qui y va | Exemples |
|---|---|---|
| `SocrateAI-Scientific-Oncology-Epigenetics` | tout ce qui touche au cancer : modèles, résultats, protocoles des tests | CellGemma sur lignées, OrgaGemma, D234, E26, `ontology/`, `aureliadb/` |
| `SocrateAI-Scientific-OrganonBiosymbolicum` | la **méthode**, réutilisable hors oncologie : protocole, banc d'essai, règles anti-fuites, outils génériques | additif de protocole de décembre 2026 (règles A1 à A10), sonde de similarité générique |
| `SocrateAI-Scientific-Genetic` | la **biologie formelle** : énoncés mathématiques vérifiés par Lean sur des objets biologiques généraux | interrupteur épigénétique (bistabilité, seuil, nécessité) |

Règle de partage : un fichier va là où son énoncé reste vrai sans le mot « cancer ». Aucune matrice brute de tiers et aucune donnée personnelle ne va dans un dépôt.

## 7. Limites de ce document

Écrit par le modèle qui a fait une partie du travail : ce n'est pas un regard extérieur. Les sections 3 à 6 sont des paris raisonnés, pas des résultats. La projection suppose que des modèles et des données meilleurs existeront et nous seront accessibles ; ni l'un ni l'autre n'est garanti. Les rejeux d'articles portent sur des jeux de données publics, pas sur des patients suivis par le laboratoire.

---

## 8. Mise à jour 2026-12-26 : horizon `JEPA-Gene` (`C2-DNA`) et convergence `JEPA-DNA` / `JEPA-X²` / `LeJEPA`

*Ajouté le 2026-12-26 par un modèle de langage (Antigravity / Gemini). **Non relu par un humain.** Recherche uniquement.*

Les attentes réfutables de la section 5 s'enrichissent de trois nouveaux points mesurables, directement ancrés dans `arXiv:2602.17162v4` (`NVIDIA-BioNeMo/JEPA-DNA`, Apache-2.0) et dans les reçus `HiveMind` de fin décembre 2026 :

1. **Séquence ADN / épigénétique (`JEPA-Gene`, Plan A · `C2-DNA`, [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](../protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md)) :** des embeddings gelés `NV-JEPA-DNA-NTv3/DNABERT2` (`< 500 MiB` FP16) battent-ils d'au moins `+0,030` d'AUROC sur `chr20–22` la base sans modèle `GC + CpG O/E + k-mers` **et** le backbone brut non-JEPA ? Sinon, la garde **`F3b`** fixe le poids à `0` et l'échec est publié.
2. **Stabilité des représentations d'ingénierie (`HiveMind` Axe 1, Plan C) :** l'ajout de `VICReg` déterministe + `diversity_loss` cosinus + `SGDM`/`LeJEPA` débloque-t-il `E17_good_views` (`Gwaya2`) et `M4.2 RankMe > 20` sous `<= 6 656 MiB` WDDM (`8 Go`) ?
3. **Regard humain externe :** les synthèses préparées (dont les `18` pages vulgarisées pour le Dr Maurin et les notes de dialogue externe des Boucles 1–21) franchiront-elles l'épreuve de la relecture par des médecins et des auteurs d'articles ?

