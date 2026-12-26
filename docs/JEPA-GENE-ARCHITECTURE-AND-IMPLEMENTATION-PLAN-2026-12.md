# `JEPA-Gene` — Architecture, séparation épistémique et plan d'implémentation phasé (décembre 2026)

*Rédigé le 2026-12-26 par un modèle de langage (Antigravity / Gemini), à la demande du responsable du laboratoire (Socrate AI Lab, association loi 1901 indépendante). **Non relu par un humain.** **Recherche uniquement : aucune recommandation diagnostique, pronostique ou thérapeutique, aucun conseil de santé.** Ce document décrit une architecture cible, un pré-enregistrement (`NBI-DNA-1`), un socle CPU déterministe et une feuille de route multi-dépôts : **il ne rapporte aucun nouveau résultat biologique sur patients et n'a exécuté aucun entraînement GPU sur `JEPA-DNA`.***

---

## 1. Pourquoi `JEPA-Gene` en plus de `JEPA-BioLM` ?

L'architecture **Neuro-Bio-Informatique (NBI)** de Socrate AI repose sur une règle cardinale : ne jamais confondre un modèle d'ingénierie qui écrit du code avec un modèle qui lit la biologie.

| Modèle | Plan NBI & Couche | Ce qu'il lit | Ce qu'il produit | Ce qu'il n'est **jamais** | Pare-feu |
|---|---|---|---|---|---|
| **`JEPA-BioLM`** | **Plan C** · `agent_tool` (`HiveMind`) | Spécifications et code Python bio-informatique (`Qwen2.5-Coder-7B` LoRA) | Fonctions d'analyse Python testées par `pytest` / oracles déterministes | Un prédicteur biologique ; ne peut pas améliorer `CellGemma` ni émettre un verdict clinique | **`F1`**, `F6`, `F7` |
| **`JEPA-LeanLM`** | **Plan C** · `agent_tool` (`HiveMind`) | Énoncés Lean 4 (preuves masquées) | Tactiques Lean 4 candidates et classement de pièges formels (CPU `0 MiB` VRAM) | Un vérificateur Tier A seul (`lake env lean` obligatoire) ni un modèle biologique | **`F2`**, `F6`, `F7` |
| **`JEPA-Gene`** *(nouveau)* | **Plan A** · **`C2-DNA`** (`Oncology` + `HiveMind` + `AgoraSwarmHermes`) | **Séquences génomiques ADN (bp), îlots CpG, promoteurs/enhancers, contextes chromatiniens** | Représentations latentes ADN / scores régulateurs & épigénétiques évalués contre **3 rivaux** (base GC/CpG/k-mer, backbone brut non-JEPA, séquences mélangées) | Un outil de diagnostic génétique, un classifieur clinique de variants (`ClinVar`/`BRCA1`), ni un modèle de code | **`F3b`**, `F1`, `F4`, `F5`, `F6`, `F7` |

**Le chaînon manquant dans le Plan A.** Jusqu'au 25 décembre 2026, le Plan A couvrait :
- la **perturbation cellulaire / ARN** (`CellGemma`, `C2`),
- le **tissu spatial et la topologie** (`OrgaCell`, `C3`–`C4`),
- l'**organe / métastase** (`OrgaGemma`, `C2`–`C3`),
- la **dynamique d'interrupteur épigénétique ODE** (`cellmodel/` + `CVODE` + `lean/Methylation*.lean`, `C4`–`C5`).

Il manquait la **couche séquence ADN & régulation épigénétique de base (`C2-DNA`)**, reliant directement la séquence locale (îlots CpG, promoteurs, enhancers, sites de facteurs de transcription `ASCL1`/`NEUROD1`/`EZH2`) aux signaux de méthylation et d'expression audités dans nos boucles empiriques (Boucles 11, 15, 19, 20, 21).

---

## 2. Socle scientifique : `JEPA-DNA` (`arXiv:2602.17162v4`) et convergence avec `HiveMind` / `JEPA-X²`

L'article **Larey et al.** (*« JEPA-DNA: Grounding Genomic Foundation Models through Joint-Embedding Predictive Architectures »*, NVIDIA / Sheba Medical Center / Icahn School of Medicine at Mount Sinai, `arXiv:2602.17162v4`, 15 octobre 2026 ; code Apache-2.0 `NVIDIA-BioNeMo/JEPA-DNA`) fournit quatre leçons empiriques directement exploitables pour `JEPA-Gene` **et** pour le déblocage de `JEPA-X²` dans `HiveMind` :

1. **Objectif hybride anti-effondrement (Tableau 3 de l'article) :**
   $$\mathcal{L}_{\text{total}} = \lambda_1 \mathcal{L}_{\text{LLM (MLM/NTP)}} + \lambda_2 \mathcal{L}_{\text{JEPA (cosinus)}} + \lambda_3 \mathcal{L}_{\text{var}} + \lambda_4 \mathcal{L}_{\text{cov}}$$
   - Sans régularisation anti-effondrement (`MLM + JEPA` seul), le gain (`+1,58 %`) est **inférieur** au pré-entraînement `MLM` simple (`+1,71 %`).
   - L'ajout de **`VICReg` déterministe** (variance charnière $\max(0, \gamma - \sigma_d)$ + covariance hors-diagonale) fait bondir le gain à **`+4,85 %`**, et l'ajout du **masquage d'intervalles programmé** (*scheduled span masking*, $2 \to 4$ régions, $0{,}1\text{–}0{,}3 \to 0{,}3\text{–}0{,}5$) atteint **`+6,22 %`**.
   - Le dépôt officiel `jepa_dna/train/pretrain/jepa_losses.py` fournit en outre une perte de **diversité cosinus par paires** ($\mathcal{L}_{\text{div}} = \frac{1}{B(B-1)}\sum_{i \neq j} \cos(z_i, z_j)$, minorée par $-\frac{1}{B-1}$) à gradient **non nul** en cas d'effondrement géométrique.
2. **Forces réelles et limites honnêtes (Tableau 1 de l'article) :**
   - **Gains nets sur la régulation et l'épigénétique :** `meQTL` (**`+6,77 %`** sur NTv3, `0,645` SOTA sur DNABERT-2), promoteurs (`0,937`), liaison de facteurs de transcription (`0,849`), épissage (`0,733`), eQTL causaux (`0,711`).
   - **Limite honnête :** sur les variants pathogènes en *zero-shot* (`ClinVar 0,527`, `BRCA1 0,527`), les modèles restent proches du hasard (`0,50`). **`JEPA-Gene` exclut donc explicitement toute prétention de scoring clinique de variants.**
3. **Réalité matérielle (Tableau 4 de l'article) vs contraintes T4 `16 Go` / `HiveMind` `8 Go` :**
   - Le pré-entraînement continu complet d'un modèle `100M–117M` à `8 192 pb` exige **`49,4 Gio` (`DNABERT-2`) à `71,8 Gio` (`NTv3-100M`)** → **strictement infaisable sur notre GPU Tesla T4 `16 Go` ou sur le parc grand public `8 Go` (`<= 6 656 MiB` WDDM)**.
   - En revanche, le coût d'**inférence** des poids publiés Apache-2.0 (`nvidia/NV-JEPA-DNA-NTv3` `100M`, `nvidia/NV-JEPA-DNA-DNABERT2` `117M`, `nvidia/NV-JEPA-DNA-HyenaDNA`) est **`1,00×`** (**`< 500 MiB` VRAM en FP16**, voire **CPU pur**), et un **fine-tuning LoRA JEPA** sur une dorsale compacte (`NTv3_8M` `8M` paramètres ou `HyenaDNA-tiny`) tient dans **`<= 4–6 Gio` VRAM** sur T4.
4. **Convergence explicite avec `LeJEPA` (Balestriero 2025) :** la section 5 de `arXiv:2602.17162v4` cite explicitement `LeJEPA` comme évolution théorique naturelle de `VICReg`, rejoignant directement `HiveMind/JEPAXatacaleplan.md` (convergence `VICReg` + `LeJEPA` + `T23` `ker(V_0)`).

---

## 3. Règle de pare-feu dédiée : Garde **`F3b`** (et maintien strict de `F1`)

`JEPA-Gene` appartient au **Plan A (`C2-DNA`)**, avec les mêmes garde-fous empiriques que `CellGemma` (`F3`) :

1. **Séparation `F1` préservée :** `JEPA-BioLM` (Plan C) ne peut ni entraîner ni remplacer les prédictions biologiques de `JEPA-Gene` ; il peut uniquement proposer des fonctions Python pures de pré-traitement / audit (validées par `pytest` et `python3 -I -B`).
2. **Nouvelle garde **`F3b`** (`sim/nbi_architecture.py`) :**
   - Aucune sortie brute de `JEPA-Gene` ne peut alimenter `CellGemma`, `OrgaCell`, `OrgaGemma` ou `mechanistic_core` sans `--guard-verified` (`guard_verified=True`).
   - La garde **`F3b`** est apprise uniquement sur des **chromosomes de validation** (jamais sur les chromosomes de test `chr20–22`) contre les **trois rivaux obligatoires** :
     - **Rival 1 (base sans modèle)** : modèle linéaire L2 sur teneur `GC` + ratio `CpG O/E` + fréquences canoniques de `k`-mers (`k = 1..4`) — analogue exact du rival texte 3-gram (`0,094`) qui a battu l'espace latent de `CellGemma`.
     - **Rival 2 (ablation causale JEPA)** : le même backbone de départ **sans** ancrage JEPA (`NTv3-100M-pre` / `DNABERT-2-117M` brut).
     - **Rival 3 (hasard apparié)** : mélange de séquences **préservant les dinucléotides** (chaîne eulérienne exacte) + `2 000` permutations d'étiquettes par locus.
   - **Poids `0` autorisé et obligatoire en cas d'échec :** si `JEPA-Gene` ne bat pas la base simple `GC + CpG + k-mer` sur la validation (ou si l'IC 95 % bootstrap couvre `0`), `F3b` fixe son poids aval à **`0,0`** et consigne un échec honnête dans `AureliaDB`.

---

## 4. Plan d'implémentation phasé (`G0` → `G3`)

| Phase | Horizon & matériel | Livrables concrets | Critère de succès (réfutable) | Critère d'arrêt / repli | État (2026-12-26) |
|---|---|---|---|---|---|
| **`G0` Socle CPU, contrat & pré-enregistrement** | Immédiat · **CPU pur (`0 MiB` VRAM)** | `docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md`, `protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md`, `sim/jepa_gene_scaffold.py` (`--selftest` `12/12`), `lean/JepaGeneInvariants.lean` (`0 sorry`, brouillon non compilé sur VM CPU), intégration `F3b` dans `sim/nbi_architecture.py` et `OncoGraph` (`onco:Model_JEPA_Gene`), PR d'évolution `AgoraSwarmHermes` | `sim/jepa_gene_scaffold.py --selftest` `PASS` sous `-I -B`, `sim/nbi_architecture.py --audit --with-all` `PASS`, `OncoGraph` `0` erreur, `ruff` + `pytest` verts | Toute violation de `F1`/`F3b` ou fuite chromosomique bloque la fusion | **Fait** (cette PR + PR `AgoraSwarmHermes`) |
| **`G1` Banc figé à embeddings gelés (`NBI-DNA-1`)** | 0–3 semaines · **T4 partagée (`< 500 MiB` FP16) ou CPU** | Exécution unique du pré-enregistrement `NBI-DNA-1` : extraction figée des embeddings de `nvidia/NV-JEPA-DNA-NTv3` (`100M`) & `nvidia/NV-JEPA-DNA-DNABERT2` (`117M`) vs leurs backbones bruts vs `GC + CpG + k-mer` (`k=1..4`) vs mélange dinucléotidique sur `chr20–22` (fenêtres promotrices/enhancers des loci de méthylation/chromatine des Boucles 11, 15, 20, 21 + `G4e/E29`) | Sur `chr20–22` tenus à l'écart : `delta_AUROC(JEPA-Gene − GC/CpG/k-mer) >= +0,03` avec IC 95 % bootstrap `> 0`, `p_perm < 0,01`, **ET** gain strict sur le backbone brut (`delta_AUROC(JEPA − orig) > 0`) | Si `JEPA-Gene <= GC/CpG/k-mer` : garde `F3b` fixe poids `0`, publier `FAIL`/`NOT_MET` dans `AureliaDB`, ne pas lancer `G2` tant que la cause n'est pas diagnostiquée | **Prêt pour exécution T4/CPU** (après fusion `PR` `AgoraSwarmHermes`) |
| **`G2` LoRA JEPA épigénétique compact (`NTv3_8M`)** | 1–3 mois · **T4 `16 Go` ou HiveMind `8 Go` (`<= 4–6 Gio` VRAM)** | Pré-enregistrement `NBI-DNA-2` ; entraînement **LoRA JEPA** sur `NTv3_8M` (`8M`) ou `HyenaDNA-tiny` avec `MLM + Cosine-JEPA + VICReg/diversity_loss` (et ablation `LeJEPA` + `SGDM` vs `AdamW` importée de l'Axe 1 `HiveMind`) sur fenêtres épigénétiques GRCh38 (`chr1–17` train, `chr18–19` val, `chr20–22` test) ; vérifications `RankMe > 20` | Bat `G1` gelé et la base `GC/CpG/k-mer` sur `chr20–22` (`p_boot < 0,025`) ; aucun effondrement (`RankMe > 20`, `diversity_loss < 0,15`) ; pic VRAM `<= 6 144 MiB` | Si sur-apprentissage ou pas de gain sur `G1` : abandonner le LoRA, conserver `G1` gelé | **Conditionnel au succès `G1` et à l'Axe 1 `HiveMind`** |
| **`G3` Couplage multi-échelle & pré-entraînement complet** | 3–12 mois · **GPU `>= 40–80 Go`** | Rejeu de `NBI-DNA-1/2` en pleine précision ; pont `JEPA-Gene (C2-DNA) → CellGemma (C2) → OrgaCell (C3) → CVODE/Lean 4 (C4/C5)` testant si le contexte séquence ADN réduit l'écart hors lignées (`CD4+`, `iPSC`) ou explique les bascules `ASCL1`/`NEUROD1`/`EZH2` (Boucle 20) et `DNMT1i+STING` (Boucle 11) | Gain incrémental mesuré sur cohorte/chromosomes tenus à l'écart sous double garde `F3 + F3b` ; compilation `lake env lean` de `lean/JepaGeneInvariants.lean` (Tier A) | Garder les poids à `0` partout où la garde échoue | **Futur** (dépend d'un GPU `>= 40 Go` et de `G1`/`G2`) |

---

## 5. Articulation avec l'Axe 1 (`HiveMind` / `JEPA-X²`) et `AgoraSwarmHermes`

Le travail est scindé en **trois livrables coordonnés sans mélange de plans** :

1. **Dépôt `SocrateAI-Scientific-Oncology-Epigenetics` (ce dépôt, Plans A + B) :**
   - Porte `JEPA-Gene` (`C2-DNA`), le pré-enregistrement `NBI-DNA-1`, le socle CPU `sim/jepa_gene_scaffold.py`, les invariants formels `lean/JepaGeneInvariants.lean`, la garde `F3b` dans `sim/nbi_architecture.py`, le nœud `onco:Model_JEPA_Gene` dans `OncoGraph`, et les mises à jour de vision / papier fondateur (Zenodo v7).
2. **Session `HiveMind` (Plan C — Axe 1 `JEPA-X²` / `Gwaya2`) :**
   - Transfère les mécanismes prouvés dans `JEPA-DNA` (`arXiv:2602.17162v4`) vers la famille **`JEPA-X²` / `JEPA-X⁴`** pour débloquer les deux verrous actuellement `NOT_MET` (`E17_good_views` dans `E_GWAYA2_JEPAX2_FIRST_LOOP_INTEGRATION_2026-12-24.json` et `M4.2 RankMe > 20`) :
     - branche **`VICReg` déterministe** + perte **`diversity_loss` cosinus par paires** (gradient non nul à l'effondrement),
     - démarrage 2 phases (`freeze_encoder_steps` + prédicteur Transformer 4 couches + re-masquage latent),
     - ablation **`SGDM (momentum=0,9)` vs `AdamW`** pour réduire la variance `Rust B` (`±3,23`),
     - factorielle **`VICReg` vs `LeJEPA` (Balestriero 2025)** en restant sous `<= 6 656 MiB` WDDM.
3. **Dépôt `AgoraSwarmHermes` (Plan C — Orchestration T4 & contrats) :**
   - Reçoit une **PR d'évolution dédiée** qui enregistre :
     - le contrat NBI mis à jour (`jepa_gene` Plan A `C2-DNA` + garde `F3b`, strictement séparé de `jepa_biolm` Plan C),
     - la demande de ressources T4 légère pour `JEPA-Gene` (`G1` `< 500 MiB` FP16 / `G2` `NTv3_8M` LoRA `<= 4–6 Gio`, plancher libre `>= 4 300 MiB`),
     - la spécification d'évolution `E17_good_views` (`VICReg` + `diversity_loss` + `SGDM` + `LeJEPA`) dans le registre de tâches.

---

## 6. Limites explicites

- **Aucune relecture humaine** à ce stade.
- **`lean/JepaGeneInvariants.lean`** est un brouillon d'invariants algébriques écrit sans compilation `lake env lean` sur cette VM CPU (palier **`X`** tant qu'un journal de porte externe `results/lean_gate_jepa_gene_log.txt` n'est pas archivé).
- Les poids `nvidia/NV-JEPA-DNA-*` (Apache-2.0) ne sont pas stockés dans git ; ils doivent être épinglés par SHA-256 / révision Hugging Face dans le journal d'exécution `G1` au moment du run T4/CPU.
- Aucune application clinique, diagnostique ou thérapeutique n'est revendiquée ni autorisée (règle **`F5`**).
