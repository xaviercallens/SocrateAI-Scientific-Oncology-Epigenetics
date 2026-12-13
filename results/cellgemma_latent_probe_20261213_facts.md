# Sonde latente CellGemma (iPSC, 392 gènes) : RÉUSSITE enregistrée au dernier niveau, mais moins bonne que le simple texte de la phrase (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Test enregistré : `protocol/CELLGEMMA-LATENT-PROBE-PREREG.md` (#417) et les entrées AMENDMENTS du 2026-12-12 (correctif de lancement, #432). Un embed (GPU, 05:55 à 06:10 UTC), une analyse (CPU, 06:12 UTC), fichier de résultat sha256 `c8e2abb7…` lu une fois. Premier lancement arrêté à l'import le 2026-12-12 (aucune donnée lue), conservé dans le journal.*

## Résultat (règle enregistrée, non assouplie)
| Niveau | rho de Spearman | p (1 000 permutations) | Intervalle 95 % (gènes) | Verdict |
|---|---|---|---|---|
| milieu | −0,0043 | 0,63 | [−0,0159 ; +0,0076] | ÉCHEC |
| **dernier** | **+0,0458** | **0,001** | **[+0,0316 ; +0,0641]** | **RÉUSSITE** |

**Verdict enregistré : RÉUSSITE** (un niveau suffit, p ≤ 0,025 avec intervalle au-dessus de 0). 76 636 paires de gènes.

## Ce que la règle ne dit pas : la ligne de base texte fait mieux
- Représentation par 3-grammes de caractères hachés **de la même phrase, sans modèle** : rho **0,0937** (valeur déjà annoncée avant l'enregistrement : 0,094). Vecteurs aléatoires : 0,0003.
- **Dernier niveau moins texte : −0,048.** La géométrie interne du modèle reflète la similarité des effets observés **mieux que le hasard, mais deux fois moins bien que les mots de la phrase**. Le niveau du milieu n'en porte aucune.
- Donc, sur ce jeu et avec ce regroupement (moyenne sur les jetons), le modèle **n'ajoute rien** à la phrase du graphe de connaissance : il en perd. La réussite est réelle au sens enregistré (« mieux que le hasard ») ; elle ne fait pas de l'espace latent une meilleure base de connaissance que le texte.

## Lecture
- Le dernier niveau est celui qui produit les jetons : il est normal qu'il retienne plus de la phrase que le milieu.
- Pour la navigation latente (L1 à L4 de `docs/EXPERIENCES-PROPOSEES-2026-12.md`), **la ligne de base texte doit être le rival à battre**, pas le hasard. L1 (prédire l'effet d'un gène par ses voisins latents) n'a d'intérêt qu'avec des voisins textuels comme témoin.
- Petite RÉUSSITE à garder comme étape (règle du propriétaire : un gain faible est valide), avec sa limite écrite.

## Limites
Un seul jeu (iPSC, probablement vu par le modèle) ; deux niveaux seulement ; moyenne sur les jetons (le choix le plus simple) ; la phrase peut citer des fonctions partagées par des gènes aux effets proches ; rho petit en valeur absolue.
