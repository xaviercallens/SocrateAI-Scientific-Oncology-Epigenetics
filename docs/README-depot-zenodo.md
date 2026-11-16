# Verrou G0 non franchi — archive de dépôt, v3

**Résultat négatif pré-enregistré.** Aucune donnée biologique, aucune
recommandation clinique, tous les résultats empiriques issus de simulations.

---

## À lire avant de déposer

Trois points sont ouverts et doivent être réglés avant publication du DOI.

1. **Les preuves Lean ne sont pas compilées.** Procédure et critères
   d'acceptation ci-dessous. Tant qu'elle n'est pas exécutée, rien dans
   `TopoStability.lean` n'est certifié.
2. **Le Dr Maurin n'a pas validé par écrit** l'encadré de périmètre non
   thérapeutique en tête d'article. Sa signature engage sa responsabilité
   professionnelle.
3. **Section « Contributions » et déclaration d'IA générative** à compléter
   selon la politique de la revue ou du dépôt.

Un DOI Zenodo est permanent et non supprimable. Une nouvelle version peut être
ajoutée, l'ancienne reste accessible.

---

## Le résultat

Le verrou G0, posé en v2, exigeait d'établir avant tout accès aux données
réelles un régime où un descripteur d'homologie persistante dépasse une
référence sans topologie. **Il n'est pas franchi.**

| Classe d'effet | Topologie | Référence sans topologie |
|---|---|---|
| Force de module, comptages réalistes (réactivation 0,70) | 0,07–0,27 | **0,88** |
| Boucle, comptages réalistes (perturbation 0,18, **120 études**) | 0,74 | 0,72 |

Sur la classe 1, la topologie est nettement dominée. Sur la classe 2, les deux
approches sont **statistiquement indistinguables** (écart +0,03, erreur-type de
l'écart 0,065). L'avantage net de la v2 — détection dès 4 % contre 18 % — était
un artefact du modèle génératif gaussien.

C'est une **non-supériorité**, pas une infériorité : nos données ne permettent
pas davantage d'établir que la topologie serait moins bonne sur la classe 2.

## La chaîne de diagnostic

Le passage aux comptages réalistes a produit 43 % de faux positifs sous H₀ au
seuil nominal de 5 %. Trois hypothèses, deux réfutations :

| # | Hypothèse | Verdict | Preuve |
|---|---|---|---|
| H-A | Effet de lot confondu avec le bras | **Réfutée** | Invalidité identique sans lot (0,48 vs 0,43) |
| H-B | Normalisation par bras | **Réfutée** | Les 3 variantes invalides, étalon-or compris (0,47 / 0,53 / 0,50) |
| H-C | L'hypothèse nulle de la simulation n'en est pas une | **Confirmée** | Plan d'immersion partagé → 0,03 ; indépendant → 0,55 |

**Règle méthodologique qui en découle :** un modèle génératif dont les deux bras
diffèrent par construction produit une apparence d'invalidité de la méthode
testée. Indétectable sans contrôle de calibration explicite, et imite une
défaillance de la méthode au point de conduire à des conclusions inverses.

Cette découverte invalide la section 5.4 de la v2, où nous concluions que le
test de permutation était valide — conclusion établie uniquement sur le modèle
gaussien, où le défaut était masqué par l'invariance par rotation.

---

## Contenu de l'archive

### À déposer

| Fichier | Rôle |
|---|---|
| `tda_hma_positioning_v3.pdf` | **Manuscrit principal** (12 pages) |
| `tda_hma_positioning_v3.tex`, `preamble_v2.tex`, `body_v3.tex` | Source LaTeX |
| `TopoStability.lean` | Couche formelle — **non compilée** |
| `fig_*.pdf` | Figures (6) |
| `*.py` | Scripts, graines fixées |
| `*.json` | Résultats bruts de chaque simulation |
| `CITATION.cff`, `.zenodo.json` | Métadonnées prêtes |
| `LICENSE-CODE.txt` | MIT (code) + CC BY 4.0 (manuscrit, figures) |
| `tda_hma_positioning.pdf`, `_v2.pdf` | v1 et v2, pour traçabilité |

### Scripts, par rôle

| Script | Ce qu'il produit | Durée |
|---|---|---|
| `check_statements.py` | Falsification des énoncés Lean v1 (4,4 × 10⁴ tirages, 0 contre-ex.) | ~30 s |
| `check_statements_v2.py` | Falsification des énoncés §5bis (4,5 × 10⁵ tirages, 0 contre-ex.) | ~20 s |
| `robustness_betti.py` | 108 configurations β₁, 0 inversion | ~3 min |
| `power_and_control.py` | Puissance, contrôle positif, calibration (modèle gaussien) | ~25 min |
| `power_diagnostics.py` | Sensibilité comparée ; anomalie H₀ initiale → bruit de Monte-Carlo | ~20 min |
| `mde_vs_baseline.py` | Classe 1, modèle gaussien | ~15 min |
| `cyclic_effect.py` | Classe 2, modèle gaussien | ~20 min |
| `realistic_g0.py` | **G0 premier passage** — révèle l'anomalie à 43 % | ~45 min |
| `isolate_batch.py` | **Réfute H-A** (plan factoriel 2×2) | ~40 min |
| `fix_null.py` | **Réfute H-B** (3 variantes de normalisation) | ~35 min |
| `exchangeability.py` | **Confirme H-C** (plan partagé vs indépendant) | ~30 min |
| `g0_corrected.py` | G0 classe 2, modèle corrigé, 40 études | ~30 min |
| `g0_confirm.py` | **Confirmation décisive**, 120 études | ~60 min |
| `make_figures*.py` | Les 6 figures | ~2 min |

Les scripts des deux hypothèses réfutées sont inclus délibérément : ils font
partie du résultat.

---

## Vérifier le fichier Lean

```bash
curl https://elan.lean-lang.org/elan-init.sh -sSf | sh
lake +leanprover/lean4:stable new topostab math
cd topostab
cp /chemin/vers/TopoStability.lean TopoStab/
lake exe cache get      # cache Mathlib, indispensable
lake build
```

**Critère d'acceptation**, à joindre au dépôt : aucun `sorry` ni `axiom` hors
commentaires — les deux occurrences du mot « sorry » sont dans des commentaires
(en-tête d'audit et annexe citant le brouillon réfuté) — et chacun des 12
`#print axioms` renvoie exactement :

```
[propext, Classical.choice, Quot.sound]
```

Toute autre entrée invalide le certificat.

### Points d'API Mathlib à surveiller

Si `lake build` échoue, l'erreur viendra probablement d'un de ces appels, dont
la signature bouge d'une version à l'autre. Aucun ne touche au contenu
mathématique.

1. `div_lt_div_iff` — renommé `div_lt_div_iff_of_pos` récemment. **Point de
   rupture le plus probable.**
2. `Real.sqrt_sq` vs `Real.sq_sqrt` — les deux existent et diffèrent :
   `sqrt_sq h : sqrt (a^2) = a`, `sq_sqrt h : sqrt a ^ 2 = a`. Une inversion
   donne une erreur d'unification peu lisible.
3. `Finset.not_mem_empty` — renommé `Finset.notMem_empty`.
4. `Finset.le_sup'` / `Finset.sup'_le` — ordre des arguments.
5. `Finset.mem_product` — parfois `Finset.mk_mem_product`.
6. `abs_sub_le` — trois arguments explicites.
7. `abs_abs_sub_abs_le_abs_sub` — vérifier l'orthographe exacte.
8. `Real.sqrt_le_sqrt` — hypothèse parfois implicite.
9. `nlinarith [e1, e2, e3]` dans `sqrt_holder_half` — si le certificat échoue,
   ajouter `sq_nonneg (Real.sqrt b - Real.sqrt (a-b))` aux hypothèses.

---

## Déposer sur Zenodo

Le dépôt n'a pas pu être fait depuis l'environnement de calcul : `zenodo.org` et
`sandbox.zenodo.org` sont refusés par la politique réseau du proxy (403 sur
CONNECT). La voie manuelle :

1. Se connecter sur <https://zenodo.org>, **New upload**.
2. Téléverser le contenu de cette archive. Mettre
   `tda_hma_positioning_v3.pdf` en premier : Zenodo en fait la prévisualisation.
3. Les champs se remplissent depuis `.zenodo.json` (titre, auteurs, licence,
   mots-clés, description, DOI cités). Vérifier que le champ **Notes** reprend
   bien la mention sur les preuves non compilées.
4. **Upload type** : Publication → Preprint. **Access** : Open.
   **License** : CC BY 4.0.
5. Enregistrer en **brouillon**, relire, puis publier une fois les trois points
   d'ouverture réglés.

Pour un dépôt de test sans DOI réel, `sandbox.zenodo.org` accepte le même
paquet.

### Si tu veux un DOI qui suive les versions

Zenodo mint un « concept DOI » qui pointe toujours vers la dernière version,
plus un DOI par version. Citer le concept DOI dans les communications, le DOI de
version dans les références.

---

## Reproduire

```bash
pip install ripser persim numpy scipy matplotlib
python3 -I check_statements.py
python3 -I check_statements_v2.py
python3 -I robustness_betti.py
python3 -I realistic_g0.py
python3 -I isolate_batch.py
python3 -I fix_null.py
python3 -I exchangeability.py
python3 -I g0_corrected.py
python3 -I g0_confirm.py
python3 -I make_figures.py && python3 -I make_figures_v2.py && python3 -I make_figures_v3.py
pdflatex tda_hma_positioning_v3.tex && pdflatex tda_hma_positioning_v3.tex
```

Compter environ 5 h sur 2 cœurs pour l'ensemble. Graines fixées partout.

### Dépendances LaTeX

Le préambule évite `babel-french` et `lmodern`, absents de l'environnement de
compilation. Sur TeX Live complet, restaurer `\usepackage[french]{babel}` pour
la césure ; les macros `\og` / `\fg` deviennent alors redondantes.

Le bloc `lstlisting` ne contient que les caractères couverts par la table
`literate`. **Si tu ajoutes du code Lean à l'annexe B, vérifie qu'aucun
caractère non ASCII nouveau n'y entre** — un tiret cadratin suffit à faire
échouer la compilation avec une erreur UTF-8 peu lisible.

---

## Pistes qui rouvriraient le dossier

Le verdict porte sur Vietoris–Rips, deux classes d'effet, un modèle de comptage
paramétrique. Trois directions que ce travail ne permet pas d'écarter :

- **Mapper** plutôt que Vietoris–Rips. Le résultat fondateur du domaine
  (Nicolau et al. 2011) repose sur Mapper, que nous n'avons pas testé.
- **Cellule unique**, où la géométrie des trajectoires est le signal d'intérêt
  plutôt qu'un confondant.
- **Persistance multiparamètre.**

Chacune exigerait de refranchir G0 dans ses propres conditions — y compris le
contrôle d'échangeabilité de H-C.
