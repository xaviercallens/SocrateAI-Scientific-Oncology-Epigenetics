# Protocole & Contrat d'Ingestion — Banque Étendue JEPA-BioLM B3 (36 nouveaux algorithmes + 72 clusters combinés B2+B3)

*Rédigé le 2026-12-20 par un modèle de langage (Antigravity / Gemini). **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Recherche uniquement ; aucune revendication clinique, diagnostique, pronostique ou thérapeutique. Règle pare-feu NBI `F1` : `JEPA-BioLM` est un modèle de code bio-informatique Python (`Plane C`), jamais un prédicteur biologique ni un outil clinique.*

## 1. Objet et lien avec la campagne BioLM Phase 0 / PR #498

Ce protocole accompagne :
- La revue de littérature vérifiée en direct : [`docs/BIOLM-B3-ALGORITHMS-LITREVIEW-2026-12.md`](../docs/BIOLM-B3-ALGORITHMS-LITREVIEW-2026-12.md).
- La pré-enregistrement réaliste B3 : `protocol/JEPA-BIOLM-B3-REALISTIC-PREREG.md` (PR #498).
- L'implémentation exécutable et générateur de candidats : [`sim/biolm_b3_bio_algorithms_bank.py`](../sim/biolm_b3_bio_algorithms_bank.py) et [`sim/biolm_b3_tasks_data.py`](../sim/biolm_b3_tasks_data.py).
- La formalisation Lean 4 associée : [`lean/BioAlgorithms.lean`](../lean/BioAlgorithms.lean).

Il corrige directement deux défauts diagnostiqués sur les candidats Bio historiques :
1. **Faiblesse statistique en validation** (`3` groupes historiques) -> portée à **`12` nouveaux groupes `validation` dans B3**, et **`24` groupes `validation` (`72` clusters au total : `24 train` / `24 validation` / `24 test_ext`)** lorsque B3 est combinée avec la banque B2 verrouillée de HiveMind (`E_JEPAX_BQ_B2_TASKS_2026-12-17.json`).
2. **Biais de longueur** (`75 %` de paires avec `chosen` plus long que `rejected`) -> remplacé par des contre-exemples sémantiques *full-length* et un appariement équilibré intra-cluster contraint à **`chosen_longer_pct` dans `[40 %, 60 %]`** et **`|AUROC_len - 0,50| <= 0,05`** (caractères, lignes et jetons).

---

## 2. Règles strictes d'isolation et pare-feu NBI (`F1`, `F6`)

- **Zéro prompt vide** : chaque tâche impose `len(prompt.strip()) >= 150` caractères (signature complète, formule mathématique, cas limites et contrainte stdlib pure).
- **Décontamination stricte (`F6`)** :
  - Recouvrement nul avec les 10 fonctions uniques vues à `d3e0aeb` (`frailty_log`, `weight`, `gamma`, `sensitivity`, `cells_for_fraction`, `shrunk_factor`, `from_biology`, `bh_fdr`, `initiation_from_tissue`, `observed_expected`).
  - Recouvrement nul avec les 36 tâches B2 existantes et les 18 tâches historiques de `biolm_oracle_verifier.py` (`difflib < 0,85`).
  - Similarité inter-splits par 5-grammes de caractères (`Jaccard < 0,85`).
- **Isolation des partitions (`F6`)** :
  - Seuls `train_sft.jsonl` et `train_dpo.jsonl` (split `train`) sont autorisés en entrée d'entraînement SFT/DPO ou de récolte Dream (`AgoraSwarmHermes`).
  - `val_candidates.jsonl` et `val_dpo.jsonl` (split `validation`) servent exclusivement à la sélection de checkpoint / d'hyperparamètres et au diagnostic Honest-AUROC de validation.
  - `test_ext_candidates.jsonl` (split `test_ext`) est strictement réservé à l'évaluation finale hors échantillon ; aucun de ses candidats ne peut être injecté en entraînement.

---

## 3. Commandes reproductibles pour HiveMind et AgoraSwarmHermes

Toutes les commandes s'exécutent en Python 3.12 bibliothèque standard pure sous `python3 -I -B` :

```bash
# 1. Auto-test rapide isolé
python3 -I -B sim/biolm_b3_bio_algorithms_bank.py --selftest

# 2. Audit complet B3 (36) + combiné B2+B3 (72) et vérification des faits
python3 -I -B sim/biolm_b3_bio_algorithms_bank.py --audit \
  --b2-json <PATH_TO_HIVEMIND>/artifacts/experiments/E_JEPAX_BQ_B2_TASKS_2026-12-17.json \
  --write-receipt results/biolm_b3_bank_verification_20261220_result.json \
                  results/biolm_b3_bank_verification_20261220_facts.md

python3 -I -B sim/biolm_b3_bio_algorithms_bank.py --verify-facts \
  results/biolm_b3_bank_verification_20261220_result.json \
  results/biolm_b3_bank_verification_20261220_facts.md

# 3. Export JSON B3 (36 tâches) ou combiné B2+B3 (72 tâches) compatible sim/jepa_biolm_loop_bridge.py
python3 -I -B sim/biolm_b3_bio_algorithms_bank.py --export-b3-json /tmp/biolm_b3_tasks.json
python3 -I -B sim/jepa_biolm_loop_bridge.py --check-contamination --b2-json /tmp/biolm_b3_tasks.json

# 4. Export multi-candidats vérifiés par oracle et équilibrés en longueur (JSONL isolés par split)
python3 -I -B sim/biolm_b3_bio_algorithms_bank.py \
  --b2-json <PATH_TO_HIVEMIND>/artifacts/experiments/E_JEPAX_BQ_B2_TASKS_2026-12-17.json \
  --export-candidates-jsonl /tmp/biolm_b2_b3_candidates
```

Les métriques exactes générées mécaniquement par le script sont consignées dans [`results/biolm_b3_bank_verification_20261220_result.json`](../results/biolm_b3_bank_verification_20261220_result.json) et [`results/biolm_b3_bank_verification_20261220_facts.md`](../results/biolm_b3_bank_verification_20261220_facts.md).

---

## 4. Extension Lean 4 (`lean/BioAlgorithms.lean`)

- Les invariants algébriques des 4 piliers sont formalisés dans [`lean/BioAlgorithms.lean`](../lean/BioAlgorithms.lean) et référencés par `sim/jepa_leanlm_bridge.py` sous la famille `bio_algorithms`.
- Afin de préserver l'immutabilité absolue du registre pré-enregistré du 2026-12-17 (`protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`, 168 tâches, SHA-256 `a6331eff9e1cf535cda9cb5cb60fc908346b6128dee71a6653d880614de6c0c2`), `sim/jepa_leanlm_bridge.py --export-tasks` exclut par défaut `bio_algorithms` et l'inclut sur demande explicite via `--include-bio-algorithms`.
- **Statut de compilation** : `lean` / `lake` / `elan` étant absent sur cette VM CPU, `lean/BioAlgorithms.lean` reste explicitement recensé dans `uncovered_files` par `sim/nbi_architecture.py` jusqu'à son passage effectif sous `lake env lean` + `sim/lean_gate_file.py` sur l'hôte Lean 4.
