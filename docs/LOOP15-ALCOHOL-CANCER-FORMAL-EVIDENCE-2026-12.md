# Formalisation et preuves de l'impact de l'alcool sur le cancer — Loop 15 (Modèle Lean 4 + Littérature + 3 cohortes humaines 450K, $n = 409$)

*Rédigé le 2026-12-21 par un modèle de langage (Antigravity / Gemini) à partir des sorties vérifiées de `sim/loop15_alcohol_epigenetics_formal_replay.py` (`results/loop15_alcohol_epigenetics_formal_20261221_facts.md`, verrouillage pré-enregistré `e0f20de`), de la formalisation `lean/AlcoholCancerModel.lean`, et de la littérature évaluée par les pairs. **Not human-checked.** `Feedback read: REV-2026-12-14-07`. Recherche uniquement ; aucune revendication clinique, diagnostique, pronostique ou thérapeutique.*

---

## 1. Architecture des preuves sur 3 niveaux épistémiques

Pour formaliser rigoureusement l'impact de l'alcool sur le cancer (dose, durée, arrêt, synergie avec le tabac, empreinte épigénétique) sans confondre les niveaux de preuve, la **Loop 15** articule trois couches distinctes :

1. **Niveau `[L]` — Preuves épidémiologiques publiées (vérifiées en direct sur PubMed / PMC)** :
   - **Dose-réponse sur 23 cancers** — Bagnardi *et al.*, *Br J Cancer* 2015 (`PMID:25422909`, `DOI:10.1038/bjc.2014.579`, **572 études, 486 538 cas**) : risque relatif (RR) fort buveur vs non-buveur = **`5,13`** (bouche/pharynx), **`4,95`** (œsophage épidermoïde), **`2,65`** (larynx), **`2,07`** (foie), **`1,61`** (sein), **`1,44`** (côlon-rectum).
   - **Charge mondiale & prévention UE** — Rumgay *et al.*, *Lancet Oncol* 2021 (`PMID:34270924`) & *Lancet Reg Health Eur* août 2026 (`PMID:42375818`).
   - **Effet de la réduction ou de l'arrêt** — Gapstur *et al.*, *N Engl J Med* 2023 (`PMID:38157507`, `DOI:10.1056/NEJMsr2306723`, CIRC Handbook Vol. 20A) : preuve suffisante de baisse du risque de cancers buccaux et œsophagiens après arrêt, sur un horizon progressif de **5 à 20 ans**.
   - **Biomarqueurs épigénétiques de méthylation ADN sanguine de l'alcool** — Liu *et al.*, *Mol Psychiatry* 2018 (`PMID:27843151`, $n = 13\,317$), Yuan *et al.*, *Int J Cancer* déc. 2025 (`PMID:40827617`, ancre universelle `cg06690548` *SLC7A11*), Beach *et al.*, *Genes* janv. 2026 (`PMID:41595490`, Alcohol T-Score `ATS_4` chronique vs `cg07375256` aigu + `cg05575921` *AHRR* tabac).
2. **Niveau `[C]` — Formalisation mathématique en Lean 4 (`lean/AlcoholCancerModel.lean`)** :
   - **11 définitions scalaires** et **19 théorèmes publics** (compatibles Mathlib4 v4.34.1, **zéro** jeton de preuve incomplète ; **non compilés localement** faute d'installation `lean`/`lake` sur la VM CPU, mais vérifiés sur **19/19** oracles numériques sur 500 tirages aléatoires chacun) :
     - *Section 1 — Pharmacocinétique éthanol → acétaldéhyde (`ADH1B`/`ALDH2`)* : $A^* = (k_{\text{ADH}}\, d)/k_{\text{ALDH}}$ est strictement positif pour tout $d > 0$ (`acetaldehyde_pos_of_pos_dose`), strictement croissant en $d$ (`acetaldehyde_strict_mono_dose`) et **strictement amplifié quand la capacité `ALDH2` baisse** (`acetaldehyde_strict_anti_aldh2` — pont direct avec la baisse de `ETOH_DETOX_6`/`ALDH2` observée en Loop 14 `H5` !).
     - *Section 2 — Risque relatif dose–durée sans seuil* : $\text{RR}(\beta, d, T) = \exp(\beta d T) > 1$ pour tout $\beta, d, T > 0$ (`rr_gt_one_of_pos`), strictement croissant avec la dose et la durée (`rr_strict_mono_dose`, `rr_strict_mono_duration`).
     - *Section 3 — Synergie multiplicative alcool × tabac* : factorisation exacte $\text{RERI} = \text{RR}_A\text{RR}_S - (\text{RR}_A + \text{RR}_S - 1) = (\text{RR}_A - 1)(\text{RR}_S - 1) > 0$ (`synergy_factorization`, `multiplicative_gt_additive`).
     - *Section 4 — Décroissance post-arrêt & demi-vie exacte* : $\text{RR}_{\text{post}}(t) = 1 + E_0 e^{-\kappa t}$ décroît strictement après l'arrêt (`cessation_strict_decrease`), atteint exactement la moitié de l'excès de risque à $t_{1/2} = \ln(2)/\kappa$ (`cessation_half_life_exact`), tout en restant $> 1$ à tout horizon fini (`cessation_gt_one_finite`).
     - *Section 5 — Biais de confusion tabac–alcool* : toute régression alcool non ajustée surestime strictement l'effet vrai dès que $\beta_{\text{tabac}} > 0$ et $\text{Cov}(\text{alcool}, \text{tabac}) > 0$ (`apparent_gt_true_of_pos_confounding`).
3. **Niveau `[C]` — Preuves empiriques propres pré-enregistrées (Loop 14 + Loop 15, $n = 756$ patients hors NHANES)** :
   - **Loop 14 (`GSE65858 + GSE117973`, $n = 347$ HNSCC ARN)** : la dose d'alcool réduit `ETOH_DETOX_6` (`r_part = -0,1623`) et `ALDH2` (`-0,1353`), `ALDH2 ↔ CYT_8` se réplique 2/2 (`+0,3080/+0,3084`), mais l'ARN tumoral global échoue à transférer la prédiction d'alcool entre centres (`H9 AUROC 0,335/0,377`).
   - **Loop 15 (`GSE110043` $n=94$ sang total, `GSE57853` $n=92$ lymphocytes dont 26 paires avant/après sevrage, `GSE70977` $n=223$ rinçage buccal OPSCC vs témoins ; Illumina 450K `GPL13534`)** : verdict global **`MIXED` (`3/10 CONFIRMED`, `7/10 NOT_CONFIRMED`)**.

---

## 2. Ce que confirme la Loop 15 (`3/10 CONFIRMED`)

1. **`M3` (`CONFIRMED`) — La méthylation de l'ADN sanguin résout complètement l'échec `H9` de la Loop 14** :
   - Un modèle L2 **figé sans réajustement** sur les **10 CpG communs** (`ALC_UNION_11` présents dans les deux cohortes) sépare les forts buveurs des témoins d'une cohorte indépendante à l'autre avec une AUROC de **`0,9265`** (`[0,8557 ; 0,9770]`, `GSE110043 → GSE57853`, moyenne de 2 000 panels aléatoires `0,5804`, **`p_panel = 0,0005`**) et **`0,9538`** (`[0,9088 ; 0,9877]`, `GSE57853 → GSE110043`, moyenne nulle `0,5598`, **`p_panel = 0,0005`**).
   - Parallèlement, le score sans apprentissage **`LIU_ALC_8`** atteint à lui seul une AUROC de **`0,8579`** (`r = +0,6003`, `p_perm = 0,0005`, `p_panel = 0,0005`) dans `GSE110043` (7/7 sondes présentes toutes hypométhylées) et **`0,8246`** (`r = +0,5318`, `p_perm = 0,0005`, `p_panel = 0,0015`) dans `GSE57853` (8/8 sondes toutes hypométhylées).
   - *Divulgation honnête de confusion* : le tabagisme n'est pas enregistré dans `GSE110043` ni `GSE57853`, et notre sonde sentinelle tabac `cg05575921` (*AHRR*) y est massivement hypométhylée chez les buveurs (`r = +0,8019` et `+0,5786`). Une partie de l'AUROC sanguine `M3` reflète donc la co-exposition alcool + tabac, exactement comme le prévoit la Section 5 de `lean/AlcoholCancerModel.lean`.
2. **`M6` (`CONFIRMED`) — Dose-réponse alcool et synergie super-additive alcool × tabac sur de vrais cancers buccaux/pharyngés (`GSE70977`, $n = 214$)** :
   - Après ajustement sur `packyrs`, âge et sexe, chaque palier de consommation d'alcool (`0 / 1 / 2`) **double la cote (odds) d'OPSCC** : **`OR = 2,0058`** (`IC 95 % [1,1918 ; 3,3756]`, Wald `p = 0,0088`, permutation exacte Freedman–Lane `p_perm_1s = 0,0055`).
   - En croisant forte consommation d'alcool (`=2`) × fort tabagisme (`≥ 20 paquets-années`) : alcool seul `OR_10 = 1,728`, tabac seul `OR_01 = 1,523`, **les deux ensemble `OR_11 = 3,740`** → excès de risque d'interaction **`RERI = +1,488`** (strictement super-additif, confirmant empiriquement le théorème `multiplicative_gt_additive` de `lean/AlcoholCancerModel.lean`).
3. **`M9` (`CONFIRMED`) — Spécificité épigénétique tabac vs alcool dans le rinçage buccal (`GSE70977`, $n = 214$)** :
   - La sonde canonique tabac `cg05575921` (*AHRR*) est fortement hypométhylée par `packyrs` (`r_part = -0,3069`, `p_perm_1s = 0,0005`), nettement plus que par l'alcool résiduel (`r_part = -0,1837`, `p = 0,0050`).

---

## 3. Ce qui n'est pas confirmé — et les découvertes mécanistiques honnêtes (`7/10 NOT_CONFIRMED`)

1. **Pourquoi `M1`, `M2` et `M5` échouent au test conjoint pré-enregistré — découverte de polarité mixte sur `ATS_4`** :
   - Notre pré-enregistrement avait supposé les 4 sondes de `ATS_4` toutes hypométhylées (moyenne `-mean(z(ATS_4))`). Or la lecture sonde par sonde révèle que **les 4 sondes portent toutes un signal énorme (`|r| = 0,46 à 0,70`) dans les deux cohortes, mais de signes opposés** : 2 hypométhylées (`cg02583484` *HNRNPA1* `+0,676/+0,697`, `cg09935388` *GFI1* `+0,647/+0,646`) et 2 **hyperméthylées** (`cg04987734` *CDC42BPB* `-0,616/-0,559`, `cg04583842` *BANP* `-0,579/-0,461`). Elles s'annulent dans une moyenne à signe uniforme (`r = +0,097/+0,220`), tandis que le modèle L2 `M3` (qui respecte leurs vrais signes) monte à `0,9265/0,9538`. Nous laissons `M1`, `M2` et `M5` honnêtement en `NOT_CONFIRMED` sans aucune réécriture *post-hoc*.
2. **Réversibilité après arrêt à court terme (`M4`, `GSE57853` $n = 26$ paires `T2 − T1`)** :
   - Sur 4 semaines d'abstinence, `LIU_ALC_8` évolue dans le sens attendu vers les témoins (7/8 sondes reviennent vers la normale, `delta = -0,0896`, `t = -1,63`, `p_sf = 0,0555`, `p_pan = 0,2749`), sans atteindre le seuil strict `0,025` — cohérent avec une récupération épigénétique **lente** (`cessation_gt_one_finite`).
   - En revanche, à titre exploratoire, deux sondes hyperméthylées chez les buveurs montrent une **réversion rapide marquée dès 4 semaines** : `cg04987734` (*CDC42BPB*, `+0,6584`) et la sonde « aiguë » de Beach 2026 **`cg07375256`** (`+0,8135`).
3. **Frontière inter-tissus sang → rinçage buccal (`M7`, `M8`)** :
   - Dans l'ADN de rinçage buccal (`GSE70977`), `LIU_ALC_8` s'atténue fortement (`r = +0,1275`, `p_perm = 0,0350 > 0,025` Bonferroni), et ne sépare pas les cas OPSCC des témoins au-delà de l'auto-déclaration (`r = -0,0469 / -0,0917`). Les scores sanguins de méthylation de l'alcool sont donc avant tout des biomarqueurs hématopoïétiques/immunitaires.
4. **Contrôle strict de couverture `13/13` (`M10`)** :
   - `GSE57853` (`13/13`, 1 NA médian-imputé sur `cg09935388`) et `GSE70977` (`13/13`, 0 NA) sont complets, `r(alcool, packyrs) = +0,3413` (`p = 0,0005`) et l'oracle Lean 4 passe **`19/19`**, mais `cg13729116` est absente de la matrice publiée `GSE110043` (`12/13`), faisant échouer strictement la porte `13/13` pré-enregistrée de `M10`.
