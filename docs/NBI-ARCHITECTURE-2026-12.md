# Architecture globale Neuro-Bio-Informatique (NBI) : vision, contrats, pare-feu épistémique et feuille de route (décembre 2026)

*Rédigé le 2026-12-17 par un modèle de langage (Antigravity / Gemini), à la demande du responsable du laboratoire (Socrate AI Lab, association loi 1901 indépendante). **Non relu par un humain.** `Feedback read: REV-2026-12-14-07`. **Recherche uniquement : aucune recommandation diagnostique, pronostique ou thérapeutique, aucun conseil de santé.** Ce document est une spécification d'architecture, de vision et de feuille de route : **il ne rapporte aucun nouveau résultat biologique et n'a exécuté aucun nouvel entraînement GPU.** Chaque chiffre historique renvoie à un fichier vérifié du dépôt (ou d'un dépôt compagnon épinglé par commit). Les jalons futurs (section 8) sont des propositions réfutables, pas des promesses. Version anglaise : [`docs/NBI-ARCHITECTURE-2026-12-EN.md`](NBI-ARCHITECTURE-2026-12-EN.md) (en cas d'écart, la version française fait référence).*

---

## 1. En bref : pourquoi une architecture NBI ?

Le programme Socrate AI rassemble désormais six briques majeures — **`CellGemma`**, **`OrgaCell`**, **`OrgaGemma`**, **`OncoGraph`** (couplé à **`AureliaDB`**), **`JEPA-BioLM`** et **`JEPA-LeanLM`** — au-dessus de son socle mécaniste, statistique et formel (`cellmodel/`, `callens_maurin/`, `numerics/`, `lean/`).

Sans architecture commune, deux risques apparaissent :
1. **La fragmentation** : chaque modèle est évalué dans son coin, avec des conventions différentes, sans registre unifié des cases de test figées ni boucle de retour vérifiée.
2. **La confusion des plans** : mélanger des modèles qui lisent des données biologiques (`CellGemma`, `OrgaGemma`), des opérateurs spatiaux/topologiques (`OrgaCell`), un graphe de preuves (`OncoGraph`), un modèle qui écrit du **code** (`JEPA-BioLM`) et un modèle qui propose des **tactiques Lean 4** (`JEPA-LeanLM`), au risque de faire passer une amélioration d'outil d'ingénierie pour une découverte biologique.

L'architecture **Neuro-Bio-Informatique (NBI)** résout les deux problèmes en organisant les six composants en **trois plans strictement séparés**, inscrits dans les **sept couches `C0`–`C6`** de [`docs/FRAMEWORK-SOCRATE-2026-12.md`](FRAMEWORK-SOCRATE-2026-12.md) et protégés par **sept règles de pare-feu épistémique (`F1`–`F7`)** vérifiées mécaniquement par [`sim/nbi_architecture.py`](../sim/nbi_architecture.py) :

- **Plan A — Modèles biologiques et empiriques (`C2`–`C4`)** : `CellGemma` (cellule / perturbation), `OrgaCell` (tissu / spatial / topologie), `OrgaGemma` (organe / métastase), adossés au socle mécaniste-statistique (`cellmodel/`, `callens_maurin/`, `numerics/`). Toujours jugés contre les **trois rivaux** : hasard apparié, mauvais objet, base sans modèle.
- **Plan B — Mémoire symbolique, preuve formelle et verdict (`C3`, `C5`, `C6`)** : `OncoGraph` (`ontology/` + `lean/OncoDSL/`), noyau formel `lean/` (`289` déclarations `theorem` dans `19` fichiers, `0 sorry` hors commentaires), et mémoire de verdicts `AureliaDB` (`aureliadb/`, `345` expériences sur `main` `fddc8f5`).
- **Plan C — Outils neuronaux des agents (transversaux, hors `C7`/`C8`)** : `JEPA-BioLM` (code bio-informatique Python, jugé par `pytest` / oracles déterministes) et `JEPA-LeanLM` (tactiques de preuve Lean 4, jugées par `lake env lean` + `#print axioms`). **Aucun des deux n'est un prédicteur biologique.**

---

## 2. Vision du programme

> **Énoncé de vision (NBI).** Construire une chaîne de recherche ouverte, vérifiable et falsifiable allant de la **perturbation cellulaire** au **tissu spatial**, à l'**organe**, à la **cohorte clinique publique** et à la **preuve formelle**, où chaque composant neuronal (biologique ou d'ingénierie) est subordonné à un oracle indépendant, à une base sans modèle et à une mémoire cumulative conservant au même rang les réussites, les nuls et les réfutations.

**Ce que la vision vise (horizon 2027+) :**
1. **Un banc figé multi-échelle indépendant des versions de modèles** ([`protocol/NBI-BENCH-REGISTRY.psv`](../protocol/NBI-BENCH-REGISTRY.psv)) : quand un meilleur modèle cellulaire, spatial, organique, de code ou de preuve sort, une commande le mesure sur les mêmes cases scellées par empreinte SHA-256.
2. **Une continuité traçable `cellule → tissu → organe → cohorte → théorème`** : chaque hypothèse qui survit aux filtres sur plusieurs études publiques (comme l'axe `CYT_8` / `WNT_9` des boucles 5 et 7, ou les signaux en cours de relecture des boucles 8–10) est reliée dans `OncoGraph` avec ses populations, ses recouvrements (`R1`–`R3`) et ses limites explicites.
3. **Une ingénierie scientifique auto-durcie sans auto-confirmation** : `JEPA-BioLM` accélère l'écriture/audit de fonctions Python pures et `JEPA-LeanLM` accélère la rédaction de preuves Lean 4, **mais** le producteur n'est jamais le vérificateur (`pytest`, `lake env lean`, audit Tri-Axial, relecture humaine). Les tâches extraites des boucles d'oncologie alimentent en retour leur entraînement uniquement sur le split `train` strictement isolé (`HiveMind` / `AgoraSwarmHermes`).
4. **Une ouverture progressive à la critique humaine externe** : aucune validation clinique ni aucune collecte de données ne peut se faire sans médecins investigateurs, bio-informaticiens externes, comités d'éthique et consentement des patients ([`docs/FEUILLE-DE-ROUTE-GLOBALE-2026-12.md`](FEUILLE-DE-ROUTE-GLOBALE-2026-12.md) §5).

**Ce que la vision refuse explicitement :**
- Promettre de « guérir » ou « résoudre » le cancer.
- Produire un diagnostic, un pronostic individuel ou une recommandation thérapeutique.
- Présenter un score `JEPA-BioLM` / `JEPA-LeanLM` comme un gain biologique ou comme une amélioration de `CellGemma`.
- Présenter une preuve générée par LLM comme « formellement vérifiée » (Tier A) sans compilation `lake env lean`, audit `#print axioms` (`propext`, `Classical.choice`, `Quot.sound`) et vérification humaine de l'adéquation de l'énoncé.
- Présenter un repli CPU synthétique (ex. métriques jouets `cpu_fallback`) comme un résultat 7B réel.

---

## 3. Schéma global de l'architecture NBI

```mermaid
flowchart TD
    subgraph Gov["Souveraineté humaine & protocole (C0–C1)"]
        H["Humains : responsable, médecins, relecteurs externes"]
        PREREG["Pré-enregistrements + P0 puissance + NBI-BENCH-REGISTRY.psv"]
        DATA["C0 Données publiques (Perturb-seq, Visium, GEO, cBioPortal, TCGA) — empreintes SHA-256"]
        H --> PREREG
        DATA --> PREREG
    end

    subgraph PlaneA["PLAN A — Modèles biologiques & empiriques (C2–C4)"]
        CG["1. CellGemma (C2/C3)<br/>Perturbations & espace latent<br/>(sous garde de validation, poids 0 permis)"]
        OC["2. OrgaCell (C3/C4)<br/>Pont spatial & OrgaSim-Topo<br/>(A2, Ricci, faisceau O(d), Hodge)"]
        OG["3. OrgaGemma (C2/C3)<br/>Tropisme organe / métastase<br/>(MSK-MET holdout, part du hasard)"]
        CORE["Socle mécaniste & statistique (C4)<br/>cellmodel (MSCE, entropie CpG) · callens_maurin (M/R/D/S) · CVODE"]
        CG -->|"signatures & latents (garde F3)"| OC
        OC -->|"structure tissulaire & topologie"| OG
        CORE -.->|"référence sans modèle & invariants"| OG
    end

    subgraph OraclesBio["Portes indépendantes (3 rivaux)"]
        RIV["Hasard apparié · Mauvais objet · Base sans modèle<br/>Un run, une analyse, script figé par SHA-256"]
    end

    subgraph PlaneB["PLAN B — Mémoire symbolique, preuve & verdict (C3, C5, C6)"]
        ONG["4. OncoGraph (C3)<br/>Graphe ontologique OLS4/NCBI<br/>R1/R2/R3 anti-fuite + rollup strict"]
        LEAN["Noyau Lean 4 (C5)<br/>19 fichiers · 289 théorèmes · 0 sorry<br/>OncoDSL · Switch · VerdictArithmetic · Ricci"]
        ADB["AureliaDB / LiaDB (C6)<br/>345 expériences (main) · positifs, nuls, réfutés<br/>+ program/CLAIMS.psv"]
        ONG <-->|"règles R1–R3 (OncoDSL)"| LEAN
        ONG --> ADB
        LEAN -->|"verdicts & invariants (Tier A)"| ADB
    end

    subgraph PlaneC["PLAN C — Outils neuronaux des agents (hors C7/C8, non biologiques)"]
        BIO["5. JEPA-BioLM (HiveMind)<br/>Qwen2.5-Coder-7B LoRA<br/>Code Python bio-informatique"]
        LLM["6. JEPA-LeanLM (HiveMind)<br/>1.54B Q8_0 / 7.6B Q4_K_M CPU<br/>Tactiques Lean 4 & tri de pièges"]
        AGORA["HiveMind + AgoraSwarmHermes<br/>File PR Tesla T4 (>= 4 300 MiB libre)<br/>Dream split train uniquement (Lesson I4)"]
        AGORA --> BIO
        AGORA --> LLM
    end

    subgraph OraclesEng["Oracles déterministes d'ingénierie"]
        PYTEST["python3 -I + pytest + audit contamination d3e0aeb"]
        KERNEL["lake env lean + #print axioms + Tri-Axial + statement-lock"]
    end

    PREREG --> PlaneA
    PlaneA --> RIV --> ONG
    RIV --> ADB
    ADB -->|"mémoire des impasses & signaux survivants"| PREREG

    BIO --> PYTEST -->|"fonctions d'analyse vérifiées (jamais un résultat bio, F1)"| PREREG
    LLM --> KERNEL -->|"preuves candidates certifiées par le noyau (F2)"| LEAN
    LEAN -->|"énoncés seuls, sans preuve holdout (F6)"| AGORA
    PREREG -->|"fonctions pures post-d3e0aeb, train seul (F6)"| AGORA
    AGORA -->|"reçus T4/CPU scellés SHA-256 (jamais cpu_fallback, F7)"| ADB
```

> **Note de lecture.** `JEPA-BioLM` et `JEPA-LeanLM` n'ont **aucune flèche directe** vers `CellGemma`, `OrgaCell`, `OrgaGemma` ou `AureliaDB` (en tant que résultat biologique). Toute flèche sortant du Plan C traverse obligatoirement un oracle déterministe (`pytest` ou `lake env lean`) et une règle de pare-feu (`F1`, `F2`, `F6`, `F7`).

---

## 4. Contrat des six composants et état audité (2026-12-17)

Sauf mention explicite d'une PR ouverte (`en attente`), les effectifs ci-dessous correspondent à `main` (`fddc8f5`) de ce dépôt et à `main` (`bdcf84ec`) de `xaviercallens/HiveMind`.

| # | Composant | Plan & Couche | Dépôt / Chemin clé | Exécution & matériel | Rôle exact | Oracle / rival obligatoire | État audité honnête (2026-12-17, avec source) |
|---|---|---|---|---|---|---|---|
| 1 | **`CellGemma`** | Plan A · `C2` (`C3` latent) | Modèle externe `google/cellgemma-e4b` (`6212145e`) ; scripts `sim/t4_cellgemma_*.py`, `sim/cellgemma_latent_probe.py` | Inférence 16 bits sur GPU T4 (non entraîné ici) ; analyse CPU | Prior de perturbation génique (extinction) et représentations latentes de phrases de gènes | Moyenne observée *leave-one-out*, mauvais gène, hasard apparié, texte seul (latent) ; garde de validation (poids `0` permis) | **PASS** mélange `K562` `+0,0067` (`[+0,0039; +0,0095]`, part hasard 25 %) et `Jurkat` `+0,0086` ; `Jurkat G4` 5 vs 3 décodages **PASS** `+0,0012` (`[+0,0001; +0,0022]`, ne bat pas la moyenne observée `+0,016 [-0,006; +0,040]`). **FAIL** hors lignées probables : `CD4+` primaires `−0,0069` (101 % hasard), `iPSC` 1-ctx `−0,0093`, `iPSC` 3-ctx `−0,0358` (garde `= 0`). Sonde latente : `rho +0,046` (PASS enregistré, **sous** le texte seul `0,094`). Fidélité 4 bits vs 16 bits : `r = 0,359` (porte `0,95` manquée). |
| 2 | **`OrgaCell`** | Plan A · `C3`–`C4` | `orgacell/topological_organ_simulator.py`, `orgacell/ricci_and_complex_primitives.py`, `sim/orgacell_*.py`, `sim/run_d234_*.py` | CPU déterministe (stdlib pour `OrgaSim-Topo`, `--selftest` `10/10`) ; ponts GPU futurs | Projection des signatures cellulaires sur coupes spatiales ; géométrie/topologie discrète (`A2`, Balanced Forman Ricci, faisceau `O(d)`, Hodge `B1·B2 = 0`) | Permutation **globale** des noms de gènes (`199` copies, `LL`), lignée non assortie, panels appariés en taille/longueur | Signatures **mesurées** : `HepG2` métastase hépatique **PASS** (`p = 0,015`), ponts donneurs frais **PASS** (`p = 0,005`), `K562` moelle **FAIL**. Signatures **prédites** par `CellGemma` : **aucun signal** (thymus `p = 0,975`, foie `p = 0,25`, `4,4 %` de l'avance mesurée). Auto-recherche : `0/5` retenue. Géométrie co-mutations `D234` : colorectal 2/2 (`SYSUCC p = 0,015`, `TCGA p = 0,060`), **sein FAIL** (écart `0,000`, `p = 1,0`). |
| 3 | **`OrgaGemma`** | Plan A · `C2`–`C3` | `orgagemma/v4_confidence_gated_pipeline.py`, `sim/orgagemma_v*.py`, `sim/run_d235_holdout.py` | CPU (`numpy`/`scipy`/`sklearn`) ; holdout `MSK-MET` (`n = 4 675` patients) | Modélisation du tropisme métastatique / organe au niveau patient avec résidu épistatique sous garde | Registre sans modèle, base linéaire simple, panels aléatoires appariés (`D235`) | `v3` sites vs autopsies : **FAIL** (`+0,003 [-0,034; +0,040]`). `v4` sous-type : **PASS** (`+0,042 [+0,035; +0,049]` AUROC intra-primaire ; part d'étiquette générique non mesurée). `v5` instabilité : **PASS** (`+0,029 [+0,020; +0,039]`, `D235` : part médiane reproduite par panels aléatoires `26,7 %`). |
| 4 | **`OncoGraph`** *(+ `AureliaDB`)* | Plan B · `C3` *(+ `C6`)* | `ontology/oncograph.py`, `ontology/data/*.psv`, `ontology/stores.py`, `lean/OncoDSL/`, `aureliadb/` | CPU pur (Python stdlib pour `oncograph.py`, DuckDB/Parquet pour `AureliaDB`) | Graphe de preuves ontologique (OLS4 / NCBI Gene), détection de fuites et recouvrements de cohortes, suivi des réplications ; couplé à l'index vectoriel Chroma local (hors dépôt public) et à `AureliaDB` | `oncograph.py validate`, `leak-check` (`R1`/`R2`/`R3`), `rollup` strict, formalisation `lean/OncoDSL/Core.lean` (`17` théorèmes) | Sur `main` (`fddc8f5`) : **`486`** concepts, **`39`** cases programme, **`68`** populations, **`73`** cohortes, **`50`** affirmations, **`29`** résultats externes, **`994`** arêtes (`VALIDATE: PASS`). `AureliaDB` : **`345`** expériences (`201` NULL, `57` FORMAL_PROOF, `32` MIXED, `30` FALSIFIED, `13` POSITIVE, `9` PROPOSAL_UNRUN, `3` RECOVERY). *(En attente dans `PR #490` : `491` concepts, `1 164` arêtes, `348` expériences.)* |
| 5 | **`JEPA-BioLM`** | Plan C · transversal | `HiveMind` (`callensxavier/jepa-biolm-v1`) ; `docs/JEPA-BIOLM-INTEGRATION-2026-12.md` ; `sim/jepa_biolm_loop_bridge.py` *(PR `#491`)* | Entraînement T4 4 bits NF4 LoRA (`HiveMind`) ; oracles & scoring CPU (`0 MiB` VRAM) | **Modèle de code** (`Qwen2.5-Coder-7B`) : rédige/vérifie des fonctions d'analyse Python bio-informatiques. **Ne prédit aucune biologie.** | `python3 -I`, `pytest`, exclusion permanente des `11` fonctions `d3e0aeb`, dé-confusion longueur (`\|AUROC_len − 0,5\|`), scoring apparié 5 graines | Départ `85,48` (5 graines, 8 tâches historiques) ; amendement **B1** `78,30` (**FAIL / `NOT_MET`**, non promu, sur-apprentissage sur 3 tâches de validation). **B2** (`36` tâches stdlib post-`d3e0aeb`, `12/12/12`, `tasks_sha256 = c3d6ea49…`) **fusionné** dans `HiveMind#1183` (`2295a2f5`) ; `AgoraSwarmHermes#11` et `Oncology#491` ouverts (CI verte). En attente d'exécution T4. |
| 6 | **`JEPA-LeanLM`** | Plan C · transversal | `HiveMind` (`jepa-leanlm:v3` `1.54B Q8_0`, `jepa-leanlm-7b:v3` `7.6B Q4_K_M`) ; `docs/JEPA-LEANLM-INTEGRATION-2026-12.md` ; `sim/jepa_leanlm_bridge.py` | Inférence **CPU pure** Ollama `:11434` / FastAPI `:8094` / Cloud Run (`min-instances=0`, `0 MiB` VRAM) ; entraînement T4 (`HiveMind`) | **Modèle de tactiques Lean 4** : propose des corps de preuve et classe des pièges formels. **Ne certifie rien seul et ne prouve aucune biologie.** | `lake env lean`, `#print axioms` (`propext`, `Classical.choice`, `Quot.sound`), audit Tri-Axial (`0 sorry`/`admit`/`axiom`/`native_decide`), *statement-lock* SHA-256 | Reçus `HiveMind` (`bdcf84ec`) : Trap v3 AUROC global **`0,638`** `[0,582; 0,693]` sur `192` pièges non vus (`tactic_reverse` `0,493` [hasard], `lemma_subst` `0,613` — correctif Run 4 `mean_last_hybrid` en cours) ; MiniF2F-Test `pass@1` glouton/2-tours **`12,5 %`** (`6/48`, `0 sorry`) ; validation CPU `5/5` non vides (`8,14 tok/s` 1.54B, `3,28 tok/s` 7.6B), `5/5` contrôles adverses rejetés (avec 1 placeholder 7.6B et 1 lemme halluciné 1.54B). **Aucun banc exécuté encore sur les `19` fichiers `lean/` de ce dépôt.** |

**Socle complémentaire (inchangé, `C4`–`C5`) :**
- `cellmodel/` (moteur MSCE + entropie de Shannon de méthylation CpG ajoutée par `PR #489`) et `callens_maurin/` (`M → R → D → lia` + `S` ; `E26` concordance `0,7935`–`0,7956`, `O/E` `0,929`–`0,940`).
- `numerics/cvode_switch_dynamics` (CVODE Rust avec 4 invariants Lean vérifiés à l'exécution ; erreur réelle observée jusqu'à `7,8×` la tolérance).
- `lean/` : `289` déclarations `theorem` dans `19` fichiers (`247` après déduplication des `21` énoncés répétés dans `TopoStability`, `_v2`, `_v3`), `0` `lemma`, `0` `axiom`, `0` `sorry` hors commentaires. Aucune preuve n'a encore été relue par un humain.
- Synthèses transversales empiriques fusionnées sur `main` (`PR #485`, `31891a3`) : boucle 5 (`n = 727` CRC européens, `S_cross` AUROC `0,861`–`0,905`, part nulle négative `−16,6 %` à `−3,5 %`, `4/4` transferts L2 figés `0,891`–`0,916`) et boucle 7 (transfert microarray → RNA-seq/protéomique MS + contrôle `STROMA_6`/CMS4). *(En attente dans `PR #490` : boucles 8–10 — ICB humains, single-cell `107 394` cellules, méta-analyse clinique/pan-cancer `n = 3 071` — ainsi que la note de relecture externe.)*

---

## 5. Les sept règles du pare-feu épistémique (`F1`–`F7`)

Ces règles sont implémentées en mode **fail-closed** dans [`sim/nbi_architecture.py`](../sim/nbi_architecture.py) (`--check-edge`).

| ID | Flux interdit | Condition d'autorisation (si applicable) | Ce que cela protège |
|---|---|---|---|
| **`F1`** | `JEPA-BioLM` → modèle biologique (`C2`) ou verdict biologique (`C6`) | Jamais comme résultat biologique ; autorisé vers le banc (`C1`) uniquement avec `--oracle-verified` (`pytest` + contamination nulle) | Empêcher qu'un gain sur du code passe pour un gain biologique ou améliore fictivement `CellGemma` |
| **`F2`** | `JEPA-LeanLM` → `lean/` (`C5`) Tier A ou modèle biologique | Vers `C5` uniquement avec `--oracle-verified` (`lake env lean` + `#print axioms` + *statement-lock*) ; jamais vers la biologie | Empêcher qu'une tactique LLM non compilée (ou avec `sorry`/substitution) soit appelée « prouvée » |
| **`F3`** | `CellGemma` brut → `OrgaCell` / `OrgaGemma` / décision aval | Uniquement avec `--guard-verified` (poids appris sur validation, `0` permis) et trace des trois rivaux | Empêcher la dégradation observée hors lignées connues (`CD4+`, `iPSC`) |
| **`F4`** | Score `C2`/`C3`/`C4` → `OncoGraph` comme réplication non vérifiée | Uniquement après contrôle `R1`/`R2`/`R3` (`--oracle-verified` = `leak-check` `0` erreur) et sans *rollup* silencieux | Empêcher le double comptage de cohortes et la généralisation abusive |
| **`F5`** | Tout composant NBI → sortie clinique (`diagnosis`, `prognosis`, `treatment`, `clinical_advice`) | **Strictement interdit** (aucun contournement en code) | Périmètre recherche uniquement ; aucune validation médicale |
| **`F6`** | Split `validation` / `test_ext` / `heldout` (ou fonction `d3e0aeb`) → entraînement ou Dream `JEPA-BioLM` / `JEPA-LeanLM` | Uniquement `split = train` strictement décontaminé | Étanchéité des évaluations tenues à l'écart (Lesson I4) |
| **`F7`** | Métrique `cpu_fallback` / jouet synthétique → `AureliaDB` comme score 7B | **Strictement interdit** (étiquetage explicite `toy_smoke` hors bilan 7B) | Empêcher la confusion entre tests d'intégration `AgoraSwarmHermes` (64 dim) et runs T4 réels |

---

## 6. Boucle NBI de bout en bout (à partir de la boucle 11)

Chaque nouvelle itération (article récent, cohorte publique, nouvelle version de modèle ou nouveau théorème) suit sept étapes :

1. **Interroger la mémoire (`OncoGraph` + `AureliaDB`)** : vérifier ce qui a déjà été testé ou réfuté et les recouvrements de populations (`R1`–`R3`).
2. **Pré-enregistrer et vérifier la faisabilité (`C0`–`C1`)** : publier le protocole, les seuils, les lignes de réfutation et le contrôle de puissance `P0` avant d'ouvrir les cibles.
3. **Écrire et geler le code (optionnel : `JEPA-BioLM` sous `F1`)** : `JEPA-BioLM` peut rédiger des fonctions pures, validées par `python3 -I -B <script> --selftest` et épinglées par SHA-256.
4. **Exécuter une fois contre les trois rivaux (Plan A)** : `CellGemma` (sous garde `F3`), `OrgaCell`, `OrgaGemma` ou script empirique ; enregistrer aussi sorties brutes, graines et états cachés.
5. **Formaliser les invariants et l'arithmétique des verdicts (`C5`, optionnel : `JEPA-LeanLM` sous `F2`)** : `sim/verdict_lean.py` + `sim/jepa_leanlm_bridge.py` (tactiques proposées sur CPU, validées uniquement par `lake env lean` + `#print axioms` + *statement-lock*).
6. **Enregistrer positifs, nuls et réfutations (Plan B)** : mettre à jour `protocol/NBI-BENCH-REGISTRY.psv`, `OncoGraph` (`validate` + `leak-check`), `AureliaDB` (`ingest-results` + `export-parquet`), et le registre `program/CLAIMS.psv`.
7. **Boucle de retour vers les modèles d'ingénierie (Plan C, `train` seul sous `F6`)** : extraire de nouvelles fonctions pures post-`d3e0aeb` (`sim/jepa_biolm_loop_bridge.py --extract-candidate`, PR `#491`) et de nouveaux énoncés Lean 4 (`sim/jepa_leanlm_bridge.py --export-tasks`), ouvrir des PR disjointes dans `HiveMind` / `AgoraSwarmHermes`, puis ré-ingérer les reçus T4/CPU scellés dans `AureliaDB`.

---

## 7. Écosystème élargi à cinq dépôts et contrat matériel

| Dépôt (`xaviercallens/...`) | Plan NBI | Rôle | Ce qu'il fournit à NBI | Ce qu'il reçoit de NBI |
|---|---|---|---|---|
| `SocrateAI-Scientific-Oncology-Epigenetics` *(ce dépôt)* | A + B (terrain) | Modèles biologiques, `OncoGraph`, `AureliaDB`, `lean/`, `NBI-BENCH-REGISTRY.psv`, protocoles et résultats | Cas réels, défauts, tâches post-`d3e0aeb` (code) et énoncés Lean 4 (énoncés seuls), verdicts publiés | Règles (`Organon`), théorèmes (`Genetic`), reçus scellés (`HiveMind`), orchestration (`AgoraSwarmHermes`) |
| `SocrateAI-Scientific-OrganonBiosymbolicum` | Méthode (`C1`) | Règles génériques `A1`–`A10`, sondes anti-fuites, primitives géométriques amont | Gabarits de protocole, bancs réutilisables hors cancer | Épreuve du terrain et nouveaux modes d'échec |
| `SocrateAI-Scientific-Genetic` | B (`C5`) | Biologie formelle générique en Lean 4 | Modules formels réutilisables (ex. interrupteur épigénétique) | Énoncés à formaliser issus de l'oncologie |
| `HiveMind` | C (modèles) | Entraînement T4 et distribution `JEPA-BioLM` (PR `#1183` fusionnée) et `JEPA-LeanLM` (`bdcf84ec`) | Poids, harnais 5 graines, AUROC honnête (`N >= 48`), endpoint CPU `:11434` / `:8094`, reçus SHA-256 | Bancs décontaminés (`train`/`validation`/`test_ext`) et audits externes |
| `AgoraSwarmHermes` | C (contrôle) | Orchestration multi-agents, pare-feu Elenchus (`44` théorèmes Lean 4), file Dream/T4 (`PR #11` ouverte) | Catalogues Dream `Lesson I4`, garde VRAM T4 `>= 4 300 MiB`, routage ouvert `10→40 %` | Contrats NBI (`sim/nbi_architecture.py --manifest`) et fragments `train` scellés |

**Contrat matériel et FinOps partagé :**
- **Ce dépôt** reste exécutable sur **CPU** pour tous ses audits et ponts (aucun poids de modèle et aucune matrice brute de tiers dans git).
- **GPU T4 partagé** (`socreateai-agora-hermes-node1`) : entraînement uniquement, bail exclusif, plancher mémoire libre `>= 4 300 MiB`, zéro écriture directe dans les répertoires système du nœud. Les runs `CellGemma` de ce dépôt restent en pause sauf accord explicite du propriétaire.
- **Inférence `JEPA-LeanLM` & oracles** : **CPU uniquement (`0 MiB` VRAM)** ; si déployé sur GCP Cloud Run, `min-instances = 0` (coût nul au repos).

---

## 8. Feuille de route NBI phasée (critères chiffrés et d'arrêt)

| Jalon | Horizon indicatif | Livrables concrets | Critère de succès (réfutable) | Critère d'arrêt / repli | État (2026-12-17) |
|---|---|---|---|---|---|
| **`NBI-0` Socle & contrats** | Fait / immédiat | `docs/NBI-ARCHITECTURE-2026-12*.md`, `docs/JEPA-LEANLM-INTEGRATION-2026-12.md`, `protocol/NBI-BENCH-REGISTRY.psv`, `sim/nbi_architecture.py`, `sim/jepa_leanlm_bridge.py`, `sim/test_nbi_architecture.py`, liens `README` / feuilles de route | `--audit` `PASS`, `100 %` des empreintes SHA-256 vérifiées, `F1`–`F7` bloqués par construction, `0` conflit avec PR `#490`/`#491` | Toute empreinte cassée ou fuite détectée bloque la fusion | **Fait** (cette PR) |
| **`NBI-1` Boucle ingénierie T4/CPU** | 0–1 mois | Fusion propriétaire de `PR #490`, `PR #491`, `AgoraSwarmHermes#11` ; exécution T4 `T4_biolm_b2_oncology_queue.json` ; premier banc CPU `JEPA-LeanLM` sur le split `test_ext` des `19` fichiers `lean/` ; ajout des modèles/versions comme nœuds `OncoGraph` | Reçus scellés ingérés dans `AureliaDB` ; `JEPA-BioLM` B2 bat `85,48` et `AUROC >= 0,78` (`N >= 48`) ; `JEPA-LeanLM` `pass@1` mesuré avec `0 sorry` | Si `B2 < 85,48` : publier `FAIL`/`NOT_MET`, ne pas promouvoir ; si `JEPA-LeanLM` `<` base ou hallucine : conserver uniquement en brouillon Tour 1 | `HiveMind#1183` **fusionné** ; `#490`, `#491`, `#11` **ouverts (CI verte)** ; exécutions **à faire** |
| **`NBI-2` Couplages biologiques & formels** | 1–3 mois | Formaliser les règles de décision elles-mêmes en Lean 4 (au-delà des inégalités `VerdictArithmetic`) ; tester le voisinage latent `CellGemma` contre le texte (`0,094`) ; `OrgaCell` sur un cancer à forte charge mutationnelle (poumon/mélanome) ; boucle 11+ (rejeu + `B2M`-bas/`LICENSE_4` sous ICB + correction normalisation Smart-seq2) | Chaque test pré-enregistré avec `P0 >= 0,80` et 3 rivaux ; `JEPA-LeanLM` Run 4 `tactic_reverse >= 0,62` ; règles de verdict compilées `0 sorry` | Si la géométrie `D234` échoue aussi sur poumon/mélanome : fermer proprement la piste ; si le latent reste `<= 0,094` : conserver le texte comme base | **À faire** (après `NBI-1`) |
| **`NBI-3` Nouvelle génération de modèles & GPU** | 3–12 mois | Rejouer **toutes** les cases de `NBI-BENCH-REGISTRY.psv` sur la génération suivante de modèles cellulaires/spatiaux et en pleine précision (sur carte `> 16 Go` VRAM) ; pont `CellGemma → OrgaCell` ; intégration `OrgaGemma` + `OncoGraph` multi-cohortes | Second point sur la courbe de progrès : `CellGemma` `IC 95 % > 0` sur `iPSC` ou `CD4+` ; signatures prédites `OrgaCell` `p < 0,025` ; fidélité numérique vérifiée | Garder les poids `CellGemma` à `0` partout où la garde échoue | **À faire** (dépend d'un GPU plus grand) |
| **`NBI-4` Regard humain externe & données** | 6–18+ mois | Envoi vérifié par humain des notes de relecture externes (oncologues/bio-informaticiens) ; vérification humaine des `40` lignes de `data/VERIFICATION-SHEET.md` ; premier partenariat médical potentiel pour le protocole de collecte apparié (perturbation + coupe spatiale + suivi) | Rapport d'erreur humain vs IA publié ; au moins une réplication indépendante tierce ; avis CPP/RGPD avant toute collecte | Sans partenaire médical : rester strictement sur données publiques | **À faire** (dépend de partenaires externes) |

---

## 9. Limites et points ouverts

1. **Aucune relecture humaine** de ce document, des scripts `sim/nbi_architecture.py` et `sim/jepa_leanlm_bridge.py`, ni des preuves `lean/`.
2. **Mise à jour `NBI-1` (2026-12-17, après fusions) :** `Oncology#490` (`d09475c`), `Oncology#491` (`e0c876f`), `Oncology#492` (`f75836d`), `AgoraSwarmHermes#11` (`8097d6b`) et `HiveMind#1183` (`2295a2f5`) sont toutes **fusionnées**. `AureliaDB` compte **`348`** expériences (`201` NULL, `57` FORMAL_PROOF, `35` MIXED, `30` FALSIFIED, `13` POSITIVE, `9` PROPOSAL_UNRUN, `3` RECOVERY). `NBI-BENCH-REGISTRY.psv` passe à **`29` cases** (`26` SHA-256 vérifiés, boucles 8–10 intégrées). La liste des `168` tâches Lean 4 ([`JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md`](../protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md)) et le pré-enregistrement ([`JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md`](../protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md), `test_ext n = 41`) sont publiés. Restent à exécuter sur matériel cible : la file T4 `JEPA-BioLM` B2 et le premier banc CPU `JEPA-LeanLM`.
3. **Nœuds modèles/versions dans `OncoGraph` : fait** → `7` nœuds `onco:NBI_Architecture` / `onco:Model_*` + `27` arêtes ajoutés (`498` concepts, `1 191` arêtes, `0` erreur/avertissement).
4. **Exécution `lake env lean` locale** : la chaîne Lean 4 (`elan`/`lake`) n'est pas installée sur cette VM CPU ; `sim/jepa_leanlm_bridge.py` réalise l'audit statique Tri-Axial, le *statement-lock* SHA-256 et le contrôle de sortie `#print axioms`, mais ne se substitue jamais à une compilation réelle du noyau Lean 4.

---

## 10. Intégration du socle Lean 4, du solveur CVODE et des couches métier `layers/` (2026-12-17)

*Addendum ajouté le 2026-12-17 (PR empilée sur `PR #493`). **Non relu par un humain.** Recherche uniquement.*

### 10.1 Distinction explicite des trois axes de couches

Pour éviter toute confusion de vocabulaire, NBI sépare explicitement trois axes orthogonaux :

| Axe | Valeurs | Rôle | Exemples |
|---|---|---|---|
| **Plans NBI** | `A`, `B`, `C` | Séparation épistémique modèles biologiques vs symbolique/preuve vs outils d'ingénierie | `A`: `CellGemma`/`CVODE` ; `B`: `OncoGraph`/`Lean`/`layers/` ; `C`: `JEPA-BioLM`/`JEPA-LeanLM` |
| **Couches épistémiques Socrate** | `C0`–`C6` | Chaîne méthodologique de preuve ([`FRAMEWORK-SOCRATE-2026-12.md`](FRAMEWORK-SOCRATE-2026-12.md)) | `C0` données, `C1` protocole, `C2`–`C4` modèles, `C5` preuve formelle, `C6` mémoire/verdict |
| **Couches métier `layers/`** | `L1`–`L6` + `intake` | Taxonomie de **`261` cases** thématiques en oncologie ([`layers/STATUS.md`](../layers/STATUS.md)) | `L1` biologie (`19`), `L2` organes (`41`), `L3` traitements (`46`), `L4` biomarqueurs (`45`), `L5` risque (`44`), `L6` prévention (`52`), `intake` (`14`) |

### 10.2 Couverture réelle des journaux de porte Lean 4 (`results/lean_gate_*.txt`)

L'audit mécanique `audit_lean_gate_logs` dans [`sim/nbi_architecture.py`](../sim/nbi_architecture.py) vérifie les **`21` fichiers** `results/lean_gate_*.txt` contre les **`19` fichiers** `lean/**/*.lean` (**empreinte SHA-256 exacte** sur disque ; aucune compilation `lake` exécutée localement sur cette VM) :

- **`16` journaux `ESTABLISHED`** (producteur `v4.34.1` + examinateur `v4.34.0-rc2`, contrôles `1` positif + `3` négatifs `N1 sorry` / `N2 axiom` / `N3 no axioms line`), mais seulement **`10` fichiers `.lean` distincts** correspondent au **SHA-256 actuel sur disque** : `DualModel`, `MethylationHistone`, `MethylationNecessity`, `MethylationRegion`, `MethylationSwitch`, `MethylationThreshold`, `NetworkModel`, `ToySwitch`, `TopoStability_v2`, `TopoStability_v3`.
- **`1` fichier à journal `ESTABLISHED` périmé (`stale`)** : `lean/VerdictArithmetic.lean` (les `6` journaux `v1`–`v6` portent `ESTABLISHED`, mais `v6` enregistre le SHA-256 `65552577bb…` alors que le fichier sur disque vaut `0bbb53c3f1…` → nécessite une re-porte `v7` sous `lake`). Le générateur Python [`sim/verdict_lean.py`](../sim/verdict_lean.py) passe `--selftest` **`9/9`** en direct.
- **`1` fichier historique `NOT ESTABLISHED`** : `lean/TopoStability.lean` (`lean_gate_log.txt` + `lean_gate_diagnostic.txt`), remplacé par `_v2` et `_v3`.
- **`3` journaux `NOT ESTABLISHED` et `1` `UNINFORMATIVE` conservés honnêtement** (runs 1 historiques).
- **`7` fichiers `.lean` sans aucun journal `results/lean_gate_*.txt`** : `lean/MethylationInvariance.lean`, `lean/OncoDSL/{Core,Data,Examples}.lean`, `lean/Geometry/DiscreteRicciAndHodgePrimitives.lean`, `lean/compat_v4341/{PersistentHomologyAndPACBayes,RademacherHoeffdingAndStability}.lean` *(les trois derniers disposent de rapports `ext/D*` rédigés par l'auteur, distincts d'une porte producteur+examinateur `lean_gate_*.txt`)*.

### 10.3 Solveur CVODE Rust et vérificateurs rationnels exacts (`cvode_solver`, Plan A · `C4`)

- **Crates Rust** : `numerics/cvode_methylation` et `numerics/cvode_switch_dynamics` dépendent d'un checkout externe `rusty-sundials @ 122b6e8` **absent de cette VM** (`local_build_possible = false`, aucune compilation Rust affirmée ici).
- **Journal enregistré [`results/switch_dynamics_20261212b_log.txt`](../results/switch_dynamics_20261212b_log.txt)** : **`4/4` contrôles d'exécution** adossés à Lean réussis (`C1` simplexe, `C2` bornes de vitesse, `C3` témoin à `theta = 1`, `C4` unicité pour `theta <= 2/3`), `rtol = 1e-10`, `atol = 1e-13`, sortie interpolée `Task::OneStep + get_dky` (contournant `ErrTestFailure` de `Task::Normal` à `rtol <= 1e-8`). Équations de modèle uniquement.
- **Vérificateurs exacts** :
  - [`sim/witness_check.py`](../sim/witness_check.py) (rejoué en direct) : **`1` positif + `4` négatifs `[PASS]`**, `ACCEPTED` (`P_lo = (1/2, 1/20)`, `P_mid = (3/10, 1/5)`, `P_hi = (1/10, 1/2)`).
  - [`sim/solver_error.py`](../sim/solver_error.py) (rejoué en direct) : ratio maximal erreur vraie / tolérance **`7,824`** (`T_lo`, `rtol = 1e-8`, espèce `m` ; `exceeds 1: True`, `exceeds 10: False` ; lemme de norme logarithmique en prose, **Tier C**).
  - [`sim/enclosure.py`](../sim/enclosure.py) (non relancé en entier car `1 822 s` et dépendance `numpy` ; vérifié via [`results/enclosure_log.txt`](../results/enclosure_log.txt)) : **`3` positifs + `3` négatifs `[PASS]`**, demi-largeur max `4,833e-26` (`T_lo`) et `6,320e-23` (`T_hi`) vs cible `1e-10` (**Tier C**, lemme en prose).

### 10.4 État honnête des couches métier `layers/` (`261` cases)

- **Structure (`layers/STATUS.md`)** : `7` couches, `261` cases (`0` `EMPTY`, `126` `DESIGNED`, `132` `PRIOR`, `3` `FITTED` [`l1_clonal_core`, `l2_colorectal`, `l3_repurposed_aspirin_nsaid`, chacune avec réserves explicites], **`0` `VALIDATED_INTERNAL`**, **`0` `VALIDATED_EXTERNAL`**).
- **Porte de validation unitaire L1 ([`layers/unit_validation/GATE.md`](../layers/unit_validation/GATE.md))** : **`0/19` `TESTED-PASS`**, **`6` `TESTED-FAIL`** (`U0/U1/U2/U4/U5/U6/U9`), **`1` `TESTED-INCONCLUSIVE`** (`U3`), **`12` `UNTESTED`**. Aucun mécanisme L1 ne peut donc être revendiqué comme validé hors cancer.
- **Contrôles positifs/négatifs automatisés (`--with-controls`)** : `layers/core/validate.py` (`--selftest` + `ACCEPTED`), `extra_lint.py` (`14/14` + `CLEAN`), `sim/layers_schema_check.py` (`17` fixtures valides + `101` invalides ; `21` tests unitaires ; `664/672` mutants tués, `8` équivalents, `0` survivant), `sim/layers_intake_validate.py` (`--selftest` + `ACCEPTED` : `38` cohortes dont `11` tier `X` uniquement, `17` ressources, `55` champs), `sim/layers_citation_audit.py` (`5/5` + `802/802` PMIDs enregistrés, `1` rétracté `PMID:35912147` **déjà signalé et exclu** dans les deux fiches concernées), `sim/check_ledger.py` (`1` positif + `8` négatifs + `ACCEPTED` `132` lignes), `sim/t4_readiness_check.py` (`--selftest` `8/8`), et `ontology/oncograph.py selftest` (`14/14`).
- **Registre & `OncoGraph` mis à jour** : `OncoGraph` passe à **`508` concepts** (`+3` nœuds substrat + `+7` nœuds `onco:Layer_*`) et **`1 213` arêtes** (`+22` arêtes, `0` erreur/avertissement). `protocol/NBI-BENCH-REGISTRY.psv` passe à **`44` cases** (`41` SHA-256 vérifiés). Les besoins matériels Tesla T4 et CPU/Mathlib sont déclarés à `AgoraSwarmHermes` via PR dédiée (`docs/ONCOLOGY_T4_GPU_REQUIREMENTS_2026_12_17.md` + `workflows/oncology_t4_gpu_demand_manifest.yaml`).

---

## 11. Mise à jour 2026-12-26 : `JEPA-Gene` (Plan A · `C2-DNA`), Garde `F3b` et convergence `JEPA-DNA` / `HiveMind` (`JEPA-X²` & `LeJEPA`)

*Addendum ajouté le 2026-12-26 par un modèle de langage (Antigravity / Gemini). **Non relu par un humain.** Recherche uniquement : aucune recommandation clinique (`F5`). Spécification et plan complet : [`docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`](JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md).*

### 11.1 Septième composant canonique : `JEPA-Gene` (Plan A · `C2-DNA`) vs `JEPA-BioLM` (Plan C)

Pour combler le chaînon manquant entre la **séquence ADN / méthylation CpG** et les couches cellulaires/tissulaires (`CellGemma` → `OrgaCell` → `OrgaGemma`), l'architecture NBI passe de **six** à **sept composants canoniques**, en maintenant intacte la séparation épistémique **`F1`** :

- **`JEPA-Gene` (Plan A · `C2-DNA`)** : modèle biologique de séquences génomiques et épigénétiques adossé à `NVIDIA-BioNeMo/JEPA-DNA` (Larey et coll., `arXiv:2602.17162v4`, licence Apache-2.0 : `nvidia/NV-JEPA-DNA-NTv3` `100M`, `nvidia/NV-JEPA-DNA-DNABERT2` `117M`, `nvidia/NV-JEPA-DNA-HyenaDNA`).
  - **Nouvelle règle de pare-feu `F3b`** (`sim/nbi_architecture.py`) : aucune représentation ou score brut de `JEPA-Gene` ne peut alimenter `CellGemma`, `OrgaCell`, `OrgaGemma` ou `mechanistic_core` sans `--guard-verified` appris sur chromosomes de validation (`chr18–19`) contre **trois rivaux** : base sans modèle **`GC + CpG O/E + k-mers`** (`k = 1..4`), backbone de départ non-JEPA (`NTv3`/`DNABERT-2`), et mélange préservant les dinucléotides (`2 000` permutations). **Poids `0` obligatoire** en cas d'échec.
  - **Exclusion explicite (`F5`)** : le scoring *zero-shot* de variants cliniques (`ClinVar 0,527`, `BRCA1 0,527` dans le Tableau 1 de `arXiv:2602.17162v4`) est exclu du périmètre.
  - **Ancres locales** : [`protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`](../protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md), [`sim/jepa_gene_scaffold.py`](../sim/jepa_gene_scaffold.py) (`--selftest` `12/12`, `0 MiB` VRAM), [`lean/JepaGeneInvariants.lean`](../lean/JepaGeneInvariants.lean) (`15` théorèmes, `0 sorry`, brouillon **non compilé** sur cette VM CPU — palier `X`), nœud `OncoGraph` `onco:Model_JEPA_Gene` et référence `ext:larey2026jepadna`.
- **`JEPA-BioLM` (Plan C · `agent_tool`)** : reste strictement un **modèle de code Python bio-informatique** (`Qwen2.5-Coder-7B` LoRA ; `B2` échoué à `85,73` vs seuil `89` ; `DPO v4` `3/3` graines Bio `MET` dans `HiveMind` au `2026-12-23`, banque `B3` prête). `jepa_biolm → jepa_gene` est **interdit (`F1`)** en tant que prédiction biologique.

### 11.2 Convergence transversale `JEPA-DNA` → `HiveMind` (`JEPA-X²` / `Gwaya2` / `LeJEPA`)

Les ablations du Tableau 3 de `arXiv:2602.17162v4` éclairent directement les deux verrous `NOT_MET` observés sur la branche **`HiveMind` / `Gwaya2`** (`E_GWAYA2_JEPAX2_FIRST_LOOP_INTEGRATION_2026-12-24.json` : `E17_good_views = NOT_MET`, `M4.2 RankMe > 20 = NOT_MET`) :
1. **Branche `VICReg` déterministe + perte `diversity_loss` cosinus par paires** (gradient non nul à l'effondrement, minorée par $-\frac{1}{B-1}$), combinée au test factoriel **`VICReg` vs `LeJEPA` (Balestriero 2025)**.
2. **Démarrage 2 phases (`freeze_encoder_steps`) + prédicteur Transformer 4 couches + re-masquage latent**, transférable aux vues de code/preuves `JEPA-X²` sans dépasser `<= 6 656 MiB` WDDM (`8 Go`) ni `>= 4 300 MiB` libre sur T4.
3. **Ablation `SGDM (momentum = 0,9)` vs `AdamW`** pour réduire la variance inter-graines (`Rust B ±3,23`).

### 11.3 Schéma actualisé (7 composants, Garde `F3b` & flux `JEPA-DNA` / `LeJEPA`)

```mermaid
flowchart LR
    DNA["0. JEPA-Gene (Plan A · C2-DNA)<br/>NV-JEPA-DNA gelé (<500 MiB) / NTv3_8M LoRA<br/>Garde F3b vs GC/CpG/k-mer (poids 0 permis)"]
    CG["1. CellGemma (Plan A · C2/C3)<br/>Garde F3 (poids 0 permis)"]
    OC["2. OrgaCell (Plan A · C3/C4)"]
    OG["3. OrgaGemma (Plan A · C2/C3)"]
    PLANB["Plan B · OncoGraph (569c/1577e)<br/>Lean 4 (23 fichiers · 376 thms) · AureliaDB (360 exp)"]
    PLANC["Plan C · HiveMind / AgoraSwarmHermes<br/>JEPA-BioLM (code) · JEPA-LeanLM (tactiques)<br/>Axe 1: VICReg + diversity_loss + SGDM + LeJEPA"]

    DNA -->|"F3b vérifié"| CG -->|"F3 vérifié"| OC --> OG
    DNA -->|"3 rivaux + chr20-22"| PLANB
    OG -->|"3 rivaux"| PLANB
    PLANC -->|"F1/F2 oracles (jamais bio)"| PLANB
```

### 11.4 État audité live (2026-12-26) et jalon **`NBI-2b`**

- **Boucles empiriques fusionnées (`main @ 0423082`)** : **Boucles 1 à 20** (incluant Boucle 17 PARPi+ICB `MEDIOLA-WOO`, Boucle 18 `CAR-T` `cfRNA` plasmatique `3` cohortes, Boucle 19 vaccin HPV `PRGN-2009 ± pembrolizumab` `468 930` cellules scRNA, Boucle 20 SCLC `tarlatamab` APEX `cfEpigenome` `GSE324850` `MIXED 6/10`). **Boucle 21** (`GSE330106`, `144` bibliothèques 4-HDACi, `NOT_CONFIRMED_SCIENTIFIC 0/8 | H10 QC CONFIRMED`) est ouverte dans `PR #539` (CI verte `2/2`, en attente de fusion propriétaire).
- **Mémoire & audit mécanique (`2026-12-26`)** : `AureliaDB` **`360`** expériences (`2 575` arêtes), `OncoGraph` **`569`** concepts / **`99`** cohortes / **`76`** affirmations / **`65`** résultats externes / **`1 577`** arêtes (`0` erreur/avertissement), `protocol/NBI-BENCH-REGISTRY.psv` **`49`** cases (`46` SHA-256 vérifiés), `lean/` **`23`** fichiers (`376` déclarations `theorem`, `0 sorry`, dont `4` modules de décembre 2026 non compilés sur VM CPU), pare-feu **`26/26`**.
- **Nouveau jalon `NBI-2b` (0–3 mois, parallèle à `NBI-2`)** : exécuter `NBI-DNA-1` (`G1`, `< 500 MiB` VRAM via PR `AgoraSwarmHermes`) et débloquer `E17_good_views` + `M4.2 RankMe > 20` côté `HiveMind` (Axe 1) avant toute décision sur `G2` (`NTv3_8M` LoRA).

