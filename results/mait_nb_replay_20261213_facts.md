# RP1 : la figure 4A de Birla et al. se reproduit avec un test binomial négatif ; l'ARNm de MR1 baisse nettement (2026-12-13)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu par un humain. Règles `protocol/MAIT-NB-REPLAY-PREREG.md` et entrée AMENDMENTS du 2026-12-13, commitées avant le run (`84e2d32`) ; script `sim/mait_nb_replay.py` (auto-test 4/4) ; pydeseq2 0.7.0 ; comptages GEO GSE320009 sha256 `c71c5c6b…`. Un run, une analyse. Données in vitro (lignée U266) ; aucune affirmation clinique. Article : Birla et al., PNAS 2026, [doi 10.1073/pnas.2617943123](https://doi.org/10.1073/pnas.2617943123) (texte intégral lu via PubMed Central, PMC13506043).*

## Verdicts (règles écrites avant)
| Règle | Résultat | Verdict |
|---|---|---|
| **R1** : gènes à padj < 0,01 et \|log2 FC\| > 1,5, E. faecalis + 5-A-RU contre 5-A-RU (seuils de la légende de la figure 4A) | **98** (53 en hausse, 45 en baisse) ; seuil fixé : ≥ 10 | **REPRODUIT** |
| **R2** : « l'ARNm de MR1 n'est pas affecté » (\|log2 FC\| < 0,585 et padj > 0,05) | log2 FC **−0,454** (erreur type 0,092), padj **1,0 × 10⁻⁵** | **NON CONFIRMÉ** |

## Lecture
- **L'écart avec le premier rejeu venait de la puissance du test.** Le test de Welch sur log2 (premier rejeu) trouvait 0 gène ; le binomial négatif en trouve 98 sur les mêmes comptages. Le premier rejeu avait écrit « nous ne pouvons pas conclure que leur figure est fausse » : c'était juste. Leçon de méthode : un rejeu doit utiliser un test au moins aussi puissant que celui du papier (instruction 12-10).
- **MR1 : la conclusion se renforce dans le même sens que le premier rejeu.** L'ARNm de MR1 baisse d'environ 27 %, et le test plus puissant rend cette baisse très nette (padj 1 × 10⁻⁵ au lieu d'un p de Welch de 0,024). L'énoncé « MR1 mRNA expression was not affected » ne tient pas à la lettre. L'inférence de l'article (montée de MR1 à la surface sans montée de l'ARNm, donc mécanisme post-transcriptionnel) n'est pas contredite : une baisse de l'ARNm la rend même plus frappante. Cette lecture vient après coup et n'a pas valeur de règle.
- **Ce que la liste ne montre pas facilement.** Beaucoup des 98 gènes sont des ARN non codants ou des pseudogènes peu exprimés (noms AC…, AL…). Sans filtre et sans réduction des effets, de grands log2 FC à faibles comptes passent les seuils. Quelques gènes liés aux voies citées par l'article apparaissent (RAB7B, endocytose ; HSPA6, protéines dans le RE ; DDIT4) ; l'enrichissement de voies n'est pas rejoué (pas de base hors ligne).
- Les cinq gènes de l'énoncé P2 (comparés à E. coli dans le premier rejeu) ont ici, contre 5-A-RU seul : HILPDA +1,49, DEPP1 +1,00, BBS12 +0,67, MT1G +0,64, FICD −0,53 (descriptif, autre contraste).

## Limites
Un contraste ; outil (pydeseq2) proche mais pas identique à celui des auteurs, qui n'est pas nommé ; seuil « ≥ 10 gènes » fixé par nous ; lignée cellulaire, trois réplicats ; rien ici ne teste la reconnaissance par le TCR ni les patients.
