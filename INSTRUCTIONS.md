# Instructions — oncologie, épigénétique et personnalisation

Mode d'emploi complet du dépôt. Le `README.md` (en anglais) présente les
résultats ; ce fichier dit comment installer, reproduire, prolonger et publier.

> Travail de méthodologie. Aucune recommandation diagnostique ou
> thérapeutique. Lectures, code et calculs réalisés par un modèle de langage
> (Claude, Anthropic) sous la direction de X. Callens ; voir
> `protocol/AI-INVOLVEMENT.md`. Le Dr H. Maurin n'a, à ce jour, ni relu ni
> validé ces textes.

## 1. Ce que contient le dépôt

| Dossier | Contenu |
|---|---|
| `paper/` | Les notes en PDF et LaTeX, en français et en anglais |
| `protocol/` | Pré-enregistrements, amendements, déclaration d'usage de l'IA |
| `data/` | Valeurs extraites des publications, feuille de vérification humaine |
| `sim/` | Tous les scripts, graines fixées |
| `results/` | Journaux produits par ces scripts |
| `lean/` | Preuves Lean 4 : l'original ne compile pas ; `TopoStability_v2.lean` passe le contrôle strict, ainsi que `TopoStability_v3.lean` aux imports restreints (17 nov. 2026) |

Les cinq volets : I. homologie persistante (résultat négatif) ; II.
déterminance des critères de substitution ; III. veille épigénétique ; IV.
médecine personnalisée par apprentissage automatique ; V. petits effectifs et
boucle de type *autoresearch*.

## 2. Installation

Python 3.10 ou plus récent.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Reproduire chaque résultat

Toutes les commandes se lancent depuis la racine du dépôt.

| Volet | Commande | Durée indicative |
|---|---|---|
| II. Déterminance | `python3 sim/determinacy_study.py` | secondes |
| II. Ensemble regroupé | `python3 sim/determinacy_study.py data/determinacy_rows_pooled.psv` | secondes |
| II. Mécanisme | `python3 sim/boundary_proximity.py` puis `sim/ci_width_floor.py`, `sim/required_n.py` | minutes |
| II. Concordance des libellés | `python3 sim/label_concordance.py` | secondes |
| IV. Trois vérifications | `python3 sim/ml_personalisation_checks.py` | 1 à 2 min |
| V. Non-bénéfice | `python3 sim/nonbenefit_study.py` | secondes |
| V. Petits effectifs | `python3 sim/small_n_checks.py` | 10 à 15 min |
| V. Boucle, 13 hypothèses | `python3 sim/autoresearch_loop.py --null 50` | 15 à 20 min |
| V. Vérification exploratoire | `python3 sim/autoresearch_posthoc.py` | 2 min |
| I. Homologie persistante | voir `README.md` | environ 5 h |

Chaque script imprime le verdict fixé d'avance par son protocole. Comparez la
sortie au journal correspondant dans `results/`.

## 4. Vérifier que les protocoles précèdent les résultats

```bash
git log --format='%h %ci %s' -- protocol/ results/
```

Chaque fichier `protocol/PREREG-*.md` doit apparaître dans un commit
**antérieur** à celui du journal de résultats correspondant.

## 5. Cas de vérification positive (essai prostate) — lancé le 16 novembre 2026

> **Mise à jour du 17 novembre 2026.** Le texte ci-dessous date d'avant
> l'exécution. Le contrôle a été lancé une fois ; verdict « non informatif »
> (36 % de détection pour 50 % requis). Voir `README.md` section VI et
> `protocol/AMENDMENTS.md`. Ne pas le relancer.

Protocole : `protocol/PREREG-prostate-positive-control.md`. Le code est gelé
et n'a tourné que sur données synthétiques.

**Avant de lancer**, faire vérifier par un lecteur humain le sens des trois
interactions déclarées de mémoire dans le protocole (métastases osseuses,
phosphatase acide, âge) contre Byar & Green 1980 et Royston & Sauerbrei 2004.
Si un sens est faux, le corriger **dans un amendement daté, avant
l'exécution** — jamais après.

```bash
python3 sim/prostate_positive_control.py --selftest   # données synthétiques
python3 sim/prostate_positive_control.py > results/prostate_positive_control_log.txt
```

Le second appel prend environ 12 minutes et ne se lance qu'une fois.

## 6. Essayer un modèle de fondation tabulaire (TabPFN)

Non fait dans ce dépôt : l'environnement d'origine n'avait accès ni à PyTorch
ni aux poids. Sur une machine qui y a accès :

1. `pip install tabpfn` et accepter la licence des poids (usage non
   commercial pour les versions récentes — la lire).
2. Ajouter un apprenant dans la partie « TRAIN » de
   `sim/autoresearch_loop.py`, sans toucher à la partie « PREPARE ».
3. **Écrire le protocole avant** : quelle hypothèse, quelle métrique, quel
   seuil, combien de boucles nulles.
4. Lancer avec `--null 50` au minimum. Un gain qui ne dépasse pas les boucles
   nulles n'est pas un gain.

## 7. Règles de travail du programme

1. Pré-enregistrer avant de toucher aux données ; le commit fait foi.
2. Fixer un tableau de verdict contenant une ligne qui donne tort à
   l'hypothèse.
3. En cas d'ambiguïté, retenir la lecture défavorable à l'hypothèse.
4. Consigner tout écart dans `protocol/AMENDMENTS.md`, avec son sens.
5. Tout ce qui est écrit après lecture des résultats est étiqueté
   exploratoire.
6. Publier les échecs et les rétractations au même rang que le reste.
7. Recompiler les deux éditions (français, anglais) de chaque note.

## 8. Ce qui reste à faire par des personnes

- Vérifier les 40 valeurs de `data/VERIFICATION-SHEET.md` et les 6 de
  `data/nonbenefit_rows.psv` contre les articles.
- Compiler les preuves Lean.
- Relecture et validation médicales.
- Répliquer l'étude II dans une seconde base bibliographique.
- Recruter des lecteurs externes pour la fiabilité des extractions.

## 9. Publier ce dépôt sur GitHub

Depuis l'archive `socrateai-oncogenomics-surrogacy.bundle` :

```bash
git clone socrateai-oncogenomics-surrogacy.bundle oncologie-epigenetique
cd oncologie-epigenetique
gh repo create SocrateAI-Scientific-Oncology-Epigenetics --private --source=. --remote=origin
git push -u origin main --tags
```

`--private` par prudence : le dépôt nomme des co-auteurs qui n'ont pas encore
validé les textes. Le passer en public est un réglage du dépôt, à faire quand
ils auront donné leur accord.

## 10. Licence et citation

Voir `LICENSE`, `LICENSE-CODE.txt` et `CITATION.cff`.
