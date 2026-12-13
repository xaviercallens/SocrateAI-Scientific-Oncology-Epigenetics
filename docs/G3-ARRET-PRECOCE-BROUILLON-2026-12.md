# Brouillon G3′ : arrêt précoce du décodage CD4+ (non enregistré, non lancé)

*Rédigé le 2026-12-13 par un modèle de langage (Claude). Non relu. Brouillon : il faut un protocole (`protocol/`, validé par le propriétaire) et un script commités avant toute lecture d'une valeur. Ordre : étape A (CPU) avant étape B (GPU).*

**Question.** Les décodages CD4+ qui s'arrêtent avant 50 gènes expliquent-ils une part de l'échec du mélange ? (voir `results/decode_length_diagnostic_20261213_facts.md`)

## Étape A (CPU, aucun décodage)
- Données : les 450 lignes CD4+ déjà décodées, l'analyse enregistrée inchangée.
- Calculer le gain par knockdown `d_g` (règle enregistrée du test CD4+), puis séparer les 150 knockdowns en « décodages tous longs (≥ 250 gènes, 3 sur 3) » et « au moins un décodage court (< 50 gènes) ».
- **Règle, écrite avant lecture :** résultat principal unique = différence de gain moyen (longs moins courts), intervalle de bootstrap à 95 % par knockdown ; **PASS A** si la différence est ≥ +0,005 avec la borne basse au-dessus de 0 ; sinon l'étape B est abandonnée. Un seul découpage (seuil 50 gènes), pas de balayage.
- Résultat de l'étape A rapporté tel quel, y compris si le gain des « longs » reste négatif (le verdict CD4+ reste ÉCHEC).

## Étape B (GPU, seulement après PASS A)
- Même graine, même invite, même décodeur ; redécoder **seulement** les décodages courts avec la fin de séquence interdite jusqu'à 700 jetons (`min_new_tokens = 700`), et rien d'autre ne change.
- Contraste : gain du mélange sur les mêmes knockdowns, décodages courts remplacés par leurs redécodages. Durée estimée : 190 × environ 145 s ≈ 7,7 h ; 60 knockdowns seulement si la fenêtre GPU est courte.
- Règle : PASS B si le gain moyen sur ces knockdowns passe de négatif à ≥ +0,0035 avec borne basse > 0 ; sinon, la cause « arrêt précoce » est écartée.

## Risque
Interdire la fin de séquence force le modèle à écrire du contenu qu'il n'a pas choisi d'écrire ; un meilleur gain pourrait venir du simple allongement de la liste. Contrôle : le même redécodage sur un échantillon de décodages **longs** (même graine), pour voir si l'allongement seul aide.
