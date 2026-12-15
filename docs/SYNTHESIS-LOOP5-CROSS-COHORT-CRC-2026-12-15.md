# Note de synthèse (Loop 5) : Premiers résultats de transfert inter-cohortes issus d'AureliaDB & OncoGraph, et feuille de route pour aller plus loin (FR / EN)

*Rédigé le 2026-12-15 par un modèle de langage (Antigravity / Gemini). Non relu par un humain (`Not human-checked`). Recherche uniquement : aucun résultat ci-dessous ne constitue un avis médical, un test diagnostique, un pronostic ni une recommandation thérapeutique.*

*Written 2026-12-15 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim.*

**Traçabilité & sources exactes (vérifiées sur la branche `improve/replay-loop-2026-12-14`, PR `#485`) :**
- Protocole pré-enregistré avant exécution : `protocol/CROSS-COHORT-CRC-WNT-CYT-TRANSFER-PREREG.md` (commit `1f23ba2`)
- Script figé (`--selftest` `28/28`, modes isolé `-I -B` et normal) : `sim/cross_cohort_crc_wnt_cyt_transfer.py` (SHA-256 `498dafc040f0c7f619a1f3e2f4c3b417073622eb80575a767569292086614822`)
- Résultats bruts & faits : `results/cross_cohort_crc_wnt_cyt_transfer_20261215_result.json`, `results/cross_cohort_crc_wnt_cyt_transfer_20261215_facts.md` (commit `f2d0a31`, ouvert par `Feedback read: REV-2026-12-14-07`)
- Intégration base & graphe (commit `7552f69`) : **AureliaDB** `R_CROSS_COHORT_CRC_WNT_CYT_TRANSFER_20261215` (`343` expériences, `2 523` arêtes) et **OncoGraph** `own:cross_cohort_crc_wnt_cyt_pos` / `own:cross_cohort_crc_wnt_cyt_nc` (`480` concepts, `66` populations avec non-chevauchements `none_known` explicites, `929` arêtes, `VALIDATE: PASS`, `0` erreur/avertissement au `leak-check`).

---

## 1. Résumé en termes simples : ce que nous avons testé

Au lieu d'auditer un cinquième article isolément, la **Loop 5** exploite transversalement **AureliaDB** et **OncoGraph**. Nous avons extrait **verbatim** les seuls signaux ayant survécu à nos tests pré-enregistrés à double contrôle nul (permutations d'échantillons **et** 2 000 panels de gènes aléatoires appariés sur l'expression) dans nos rejeux 2026 (Loops 1, 2 et 4) :
- **`WNT_9`** (`AXIN2, LGR5, MYC, CCND1, LEF1, TCF7, ASCL2, NKD1, SP5`) — issu du modèle murin de cancer colorectal de Requesens *et al.* (*EMBO Mol Med* 2026, Loop 4 `R2a` confirmé).
- **`CYT_8`** (`CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG`) — union des effecteurs cytotoxiques CD8+ ayant survécu à la fois dans le sang de patients poumon sous immunothérapie (Lusky *et al.* *TLCR* 2026, Loop 2 `R1/R3a` confirmé) et dans les tumeurs CCR murines `B2m`-KO sous immunothérapie (Requesens 2026, Loop 4 `R3a` confirmé).
- **Contrôles de frontière** : `BRD9_3` (`BRD9, CDK4, CDKN1B`, Loop 1 `R0/R5` confirmé, Qian *et al.* *Clin Transl Med* 2026) et `B2M` (frontière MHC-I de la Loop 4).

Nous avons ensuite testé — **sans aucun ajustement sur les données cibles** — si ces signaux se retrouvaient chez **727 vrais patients atteints de cancer colorectal primaire** répartis dans **trois cohortes européennes indépendantes** (`GPL570`, `IM-07` : `0` ligne défectueuse et `0` valeur non finie sur `54 675` sondes) :
1. **France (`GSE39582`, CIT, Marisa *et al.* 2013, `PMID:23700391`)** : `519` tumeurs primaires étiquetées (`444` pMMR, `75` dMMR), après exclusion stricte des `19` muqueuses normales (utilisées uniquement avant exécution pour la calibration témoins seuls `IM-01`/`IM-02`).
2. **Danemark / Australie (`GSE13294`, Aarhus, Jorissen *et al.* 2008, `PMID:19088021`)** : `155` tumeurs primaires (`77` MSS, `78` MSI).
3. **Allemagne (`GSE18088`, Charité Berlin, Gröne *et al.* 2011, `PMID:21465190`)** : `53` cancers du côlon stade II (`34` MSS, `19` MSI-high).

---

## 2. Les trois résultats confirmés (`H1`, `H2`, `H4`)

### H1 (`WNT_9`) — Le moteur de croissance Wnt se retrouve chez l'humain (3 pays sur 3)
- **Observation :** dans l'étude souris (Loop 4), les tumeurs pMMR/MSS activaient fortement les 9 gènes de la voie Wnt. Chez les `727` patients humains, le même écart (`pMMR/MSS − dMMR/MSI`) se confirme dans les trois pays : **`+0,570`** (France, `8/9` gènes positifs), **`+0,957`** (Danemark/Australie, `8/9`), **`+0,491`** (Allemagne, `9/9`).
- **Spécificité statistique :** dans les 3 cohortes, **`p_perm = 0,0005`** (plancher exact à `B = 2 000` permutations) et **`p_panel = 0,0005`** (aucun des `2 000` panels aléatoires de 9 gènes appariés sur le niveau d'expression n'atteint cet écart). Les moteurs principaux sont `AXIN2`, `ASCL2`, `NKD1`, `LGR5` et `TCF7` (tandis que `CCND1` ne suit pas dans `GSE39582`/`GSE13294`).

### H2 (`CYT_8`) — Le signal d'attaque immunitaire cytotoxique se retrouve aussi (3 pays sur 3)
- **Observation :** en miroir de `H1`, les 8 gènes d'effecteurs T cytotoxiques issus de la convergence sang-poumon (Loop 2) + tumeur-souris (Loop 4) sont nettement sur-exprimés dans les tumeurs **dMMR/MSI** dans les trois pays : **`+0,450`** (France, `7/8`), **`+0,870`** (Danemark/Australie, `8/8`), **`+0,410`** (Allemagne, `8/8`).
- **Spécificité statistique :** `p_perm = 0,0005` partout et `p_panel ≤ 0,0010` partout (porté par `CD8A`, `PRF1`, `GZMB`, `IFNG`, `CD3E`, `CD247`, `FASLG`).

### H4 — Transfert sans réajustement d'un pays à l'autre (le vrai test de robustesse)
- **Score sans apprentissage (`S_cross = z(CYT_8) − z(WNT_9)`) :** calculé sans jamais lire les étiquettes humaines, ce simple contraste sépare les tumeurs dMMR/MSI des pMMR/MSS avec une **AUROC de `0,861`** (France, IC95 % `0,811–0,906`), **`0,905`** (Danemark/Australie, `0,855–0,948`) et **`0,895`** (Allemagne, `0,784–0,980`), avec `p_perm = 0,0005` et `p_panel = 0,0005` dans les 3 cohortes.
- **Transferts figés inter-pays (régression logistique L2 entraînée dans un seul pays puis gelée sur un autre) :**
  - France (`GSE39582`) → Danemark/Australie (`GSE13294`) : **AUROC `0,9054`** (`0,851–0,951`)
  - France (`GSE39582`) → Allemagne (`GSE18088`) : **AUROC `0,9164`** (`0,815–0,987`)
  - Danemark/Australie (`GSE13294`) → France (`GSE39582`) : **AUROC `0,8905`** (`0,847–0,931`)
  - Danemark/Australie (`GSE13294`) → Allemagne (`GSE18088`) : **AUROC `0,9133`** (`0,796–1,000`)
- **Part nulle aléatoire négative (`-16,6 %` à `-3,5 %`) :** les `2 000` panels aléatoires de 17 gènes obtiennent en moyenne une AUROC de `0,440–0,486` (sous le hasard `0,50`). Le contraste est saisissant face à nos audits précédents : **Dama 2025** s'effondrait à **`0,539`** hors centre, et **D226 AML** voyait des sondes aléatoires capturer **`96,7 %`** du gain.
- **Contrôle de confusion anatomique (`GSE39582`) :** comme les tumeurs dMMR prédominent dans le côlon droit (proximal), nous avons stratifié par localisation. `S_cross` conserve une séparation élevée des deux côtés : **côlon proximal `AUROC = 0,848`** (`57` dMMR / `154` pMMR) et **côlon distal `AUROC = 0,807`** (`18` dMMR / `290` pMMR).

---

## 3. Les trois limites honnêtement identifiées (`H3`, `H5`, `H6` — `NOT CONFIRMED`)

Documenter ce qui échoue est aussi précieux que documenter ce qui réussit :
- **`H3` (Couplage continu Wnt–Cytotoxique) :** passe dans 2 cohortes équilibrées (`GSE13294` `rho = -0,263`, `GSE18088` `-0,480`), mais échoue dans la grande cohorte française (`GSE39582` `rho = -0,098`, `p_panel = 0,236`). **Au sein des seuls pMMR/MSS, la corrélation n'est pas négative (`+0,052` en France, `+0,301` au Danemark/Australie)** : l'antagonisme observé en bulk est donc principalement porté par la frontière discrète dMMR/pMMR plutôt que par une répression linéaire universelle intra-pMMR.
- **`H5` (`BRD9 → CDK4 / CDKN1B`, Loop 1) :** `0/3` cohortes passent (`GSE39582` `D = +0,279` échoue au panel aléatoire `p_panel = 0,073` ; nul dans `GSE13294` et `GSE18088`). Un effet aigu de knockout CRISPR dans une lignée murine ne se transpose pas automatiquement en co-expression stationnaire dans des tumeurs humaines bulk.
- **`H6` (Persistance cytotoxique des dMMR à `B2M` bas avant traitement) :** passe dans `GSE13294` (`+0,310`, `p_panel = 0,013`) mais s'effondre près du niveau pMMR dans `GSE39582` (`+0,077`, `p_perm = 0,202`, `p_panel = 0,310`, `n = 18` quartile bas). **Piste biologique majeure :** avant immunothérapie, les tumeurs humaines dMMR à faible expression de `B2M` perdent souvent leur infiltration CD8+ spontanée — ce qui s'accorde avec le modèle mécaniste de Requesens 2026 où les tumeurs `B2m`-déficientes nécessitent la licence `CD4+`/`CD40` déclenchée par la bi-immunothérapie (cICB) pour recruter massivement les CD8+.

---

## 4. Ce qu'il faut en retenir (sans sur-interprétation)

- **Sur la biologie :** savoir que les CCR dMMR/MSI sont plus riches en lymphocytes T cytotoxiques et moins activés sur la voie Wnt que les pMMR/MSS est cohérent avec la littérature établie (taxonomie CMS1 vs CMS2), et ce score n'est **pas** un test diagnostique (le statut MMR se mesure directement en routine par IHC/PCR).
- **Sur la méthode :** la Loop 5 constitue une **preuve de concept propre** de la chaîne complète *Rejeux pré-enregistrés → Filtrage double nul → Mémoire AureliaDB & graphe anti-fuite OncoGraph → Transfert inter-espèces et inter-pays sans effondrement*, tout en bornant honnêtement trois hypothèses secondaires qui ne tiennent pas.

---

## 5. Feuille de route pour aller plus loin (Prochaines boucles à forte valeur translationnelle)

Pour dépasser la validation sur un contraste biologique déjà bien connu (dMMR vs pMMR) et s'attaquer à des **questions ouvertes réellement utiles en oncologie**, quatre pistes concrètes et pré-enregistrables se dégagent directement de la Loop 5 :

### Piste A — Loop 6 : Les tumeurs **pMMR/MSS « chaudes »** (immunogénicité cachée et pronostic `RFS`)
- **Question ouverte en oncologie :** ~85 % des CCR sont pMMR/MSS et répondent mal à l'immunothérapie, mais une minorité de patients pMMR présente un microenvironnement immunitaire actif (et un pronostic différent).
- **Expérience pré-enregistrable :** au sein des **seuls patients pMMR/MSS** de `GSE39582` (`n = 444`, qui contient la **survie sans rechute `RFS`**, le stade TNM, l'âge, la localisation et les statuts `KRAS`/`BRAF`/`TP53`) + une seconde cohorte indépendante avec survie (ex. `GSE14333` / `GSE33113` / `GSE17536` / `TCGA-COAD`, vérifiée sans chevauchement dans OncoGraph), tester si `S_cross = z(CYT_8) − z(WNT_9)` (ou `CYT_8` seul vs `WNT_9` seul) ajoute une information pronostique (`C-index` / Cox ajusté sur le stade TNM et la localisation) **battant 2 000 panels aléatoires appariés et le modèle clinique seul**.

### Piste B — Loop 7 : Transfert inter-plateformes (`Microarray GPL570 → RNA-seq & Protéomique`) et contrôle de pureté tumorale / stroma
- **Limitation actuelle de la Loop 5 :** les trois cohortes utilisaient la même puce `GPL570`, et l'expression bulk mélange cellules tumorales, stroma (fibroblastes/CMS4) et immunité.
- **Expérience pré-enregistrable :**
  1. Appliquer le score figé `S_cross` (et le modèle L2 gelé de `GSE39582`) sur des **cohortes RNA-seq indépendantes** (et/ou protéomique **CPTAC-COAD**) sans aucun réentraînement.
  2. Contrôler explicitement la **pureté tumorale et la fraction stromale** (signature stromale / fibroblastique type `FAP`, `POSTN`, `COL1A1` — reliant aussi le signal `Postn` confirmé en Loop 3 !) pour distinguer les tumeurs véritablement immunogéniques (CMS1) des tumeurs stromales/mésenchymateuses (CMS4).
  3. Vérifier en **single-cell RNA-seq CCR** (ex. cohortes publiques GEO/Pelka *et al.*) que `WNT_9` provient bien du compartiment épithélial malin et `CYT_8` du compartiment T CD8+.

### Piste C — Loop 8 : Tester l'hypothèse `H6` (`B2M`-bas + licence `CD4`/`CD40`) chez des patients humains *traités* par immunothérapie
- **Point de départ issu de la Loop 5 :** `H6` a montré que dans les tumeurs humaines dMMR *non traitées* (`GSE39582`), un `B2M` bas s'accompagne d'une chute de `CYT_8` (`+0,077`), alors que chez la souris de Requesens 2026 la bi-immunothérapie (anti-PD1 + anti-CTLA4) inverse totalement cet état.
- **Expérience pré-enregistrable :** recenser les jeux publics de biopsies humaines pré- et/ou sous-immunothérapie (CCR néoadjuvant type NICHE / dMMR, mélanome ou pan-cancer ICB sur GEO/Zenodo) pour tester si les tumeurs `B2M`-basses/altérées basculent vers `CYT_8`-haut sous ICB et si l'axe `CD4`/`CD40`/`CD40LG` y est co-activé.

### Piste D — Boucle de dialogue externe & relecture humaine (sortir du vase clos)
- Après relecture humaine de la PR `#485` et fusion sur `main`, envoyer de manière ciblée les messages préparés dans `docs/OUTREACH-REPLAY-MESSAGES-2026-12-LOOPS1-4.md` (via les contacts vérifiés de la fiche locale du responsable) à trois interlocuteurs prioritaires :
  1. **David N. Church (Oxford)** sur la Loop 4 + l'observation `H6` (`B2M`-bas non traité vs cICB).
  2. **Pierre Laurent-Puig (Paris, cohorte CIT `GSE39582`)** et **Franck Pagès / Jérôme Galon (INSERM Paris, Immunoscore)** sur la Loop 5 et la conception de la Loop 6 (pMMR « chauds » et survie `RFS`).
  3. **Benjamin Haibe-Kains (UHN Toronto)** sur la méthodologie d'audit pré-enregistré, les parts nulles aléatoires et le contrôle anti-fuite d'`OncoGraph`.
- Intégrer leurs retours critiques (facteurs de confusion manquants, cohortes prioritaires, seuils cliniquement pertinents) directement dans le protocole pré-enregistré de la Loop 6.

---

## 6. Mise à jour empirique (2026-12-15) : Résultats des Loops 6 et 7 (Pistes A et B exécutées)

Les deux pistes prioritaires ci-dessus ont été pré-enregistrées et exécutées immédiatement après la Loop 5 :

- **Loop 6 — Piste A (`pMMR/MSS` & survie `RFS`/`PFS`, `n = 1 135` patients stades I–IV, `365` événements sur `GSE39582`, `TCGA-COADREAD`, `Sidra-LUMC AC-ICAM`) :**
  - **Verdict honnête : `0/5` hypothèses confirmées (`P1`, `P2`, `P3`, `P4a`, `P4b` toutes `NOT CONFIRMED`, enregistré `NULL` dans AureliaDB `R_PMMR_CRC_RFS_PROGNOSTIC_20261215`).**
  - `CYT_8` conserve une tendance protectrice cohérente dans les 3 pays (`HR 0,881 / 0,875 / 0,806`, renforcée partout après ajustement `STROMA_6` : `HR 0,877 / 0,847 / 0,800`), mais trop modeste (`ΔC ≈ +0,009 à +0,014` au-dessus du stade) pour passer simultanément `p_perm < 0,05` et `p_panel < 0,05` au sein de cohortes individuelles. Surtout, `S_cross` s'annule en France (`HR = 0,978`) car `WNT_9` tend à être protecteur (`HR = 0,891`) dans les pMMR français.
- **Loop 7 — Piste B (Transfert inter-plateformes `Microarray GPL570 → Bulk RNA-seq & Protéomique MS` + contrôle `STROMA_6`/`CMS4`, `n = 1 010` RNA-seq + `95` protéomique MS) :**
  - **Verdict : `4/5` hypothèses `CONFIRMED` (`X1`, `X2`, `X3`, `X5`) et `1/5` `NOT CONFIRMED` (`X4`), intégré dans AureliaDB `R_CRC_RNASEQ_CROSSPLATFORM_STROMA_20261215` et OncoGraph.**
  - **`X1` CONFIRMED (2/2) :** le modèle figé de la puce française `GSE39582` transfère tel quel en RNA-seq sur **TCGA-COADREAD (`n = 557`, `S_cross 0,848`, L2 figé `0,879`, part nulle `2,8 %`)** et **CPTAC-COAD (`n = 105`, `S_cross 0,868`, L2 figé `0,996`, part nulle `-7,3 %`)**.
  - **`X2` CONFIRMED (2/2) :** après résidualisation non supervisée sur `STROMA_6`, `S_cross` reste à **`0,847` (TCGA)** et **`0,854` (CPTAC)** (`+0,23 à +0,24` au-dessus de `STROMA_6` seul) et fonctionne séparément dans les strates stroma-hautes (`0,896 / 0,876`) et stroma-basses (`0,773 / 0,838`).
  - **`X3` CONFIRMED (Sidra-LUMC `n = 348`) :** sépare nettement la vraie immunité **`CMS1` de `CMS2` (`0,889` / L2 figé `0,986`) et du stroma mésenchymateux `CMS4` (`0,827` / L2 figé `0,888`)**, alors que `STROMA_6` est fortement plus haut en `CMS4` (`+0,59 z`).
  - **`X4` NOT CONFIRMED (CPTAC Protéomique MS `n = 95`) :** la concordance ARN–Protéine pour `STROMA_6` passe (`X4a` : Spearman `+0,550`, `FAP +0,756`, `POSTN +0,648`, `p_panel = 0,011`), mais la protéomique DDA non ciblée échoue sur les récepteurs T rares (`CD8A`/`CD3E` `AUROC 0,474`, `X4b` FAIL) à cause des valeurs manquantes techniques par lot TMT.
  - **`X5` CONFIRMED (TCGA `B2M`-bas) :** les MSI-H du quartile bas de `B2M` (`n = 22`) gardent un `CYT_8` nettement positif (`+0,633`, `8/8` gènes, `p_panel = 0,0005`), à la moitié de l'amplitude des `B2M`-hauts (`+1,267`), unifiant l'atténuation partielle vue en Loop 5.
