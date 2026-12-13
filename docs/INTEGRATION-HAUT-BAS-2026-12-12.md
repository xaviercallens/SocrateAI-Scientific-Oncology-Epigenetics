# Intégration : le volet statistique « par le haut », le volet GPU « par le bas », le graphe, et le stockage (2026-12-12)

*Rédigé le 2026-12-12 par un modèle de langage (Claude), à la demande du propriétaire. Non relu par un humain. Recherche uniquement : aucune recommandation diagnostique ou thérapeutique. Chaque chiffre renvoie à un fichier du dépôt; rien n'est ajouté ici qui n'ait été mesuré. Ce document relie des travaux existants; il ne crée aucun résultat.*

## 1. Les personnes et leur rôle, tel que le dépôt le déclare
- **Dr Henry Maurin**, médecin, co-auteur : relecture médicale. Les mémos lui sont adressés (`docs/MEMO-Dr-Maurin.md`, 49 envois jusqu'au 23 novembre 2026; le 50e est ajouté aujourd'hui).
- **Aurélia Callens**, étudiante en biologie : elle apprend avec le projet (`docs/INITIATION-Aurelia.md`, parcours `cours/`, deux travaux pratiques : `cours/TP-donnees-reelles.md`, `cours/TP-verification.md`).
- **Limite, reprise de `docs/CONTRIBUTION-HUMAINE.md` :** le premier auteur déclare qu'ils ont lu et participé; ce n'est pas une relecture indépendante, et aucun texte n'est présenté comme relu par eux tant qu'ils ne l'ont pas confirmé de leur main. Ce document ne change rien à cela.

## 2. Par le haut : le modèle statistique et le modèle dual
Source : `docs/MODELE-DUAL.md`, `protocol/PREREG-E26-dual-model.md`, `program/VERDICTS.psv`.
- **M**, modèle cellulaire (initiation r, croissance clonale g, conversion rho, délai de cinq ans) : explique, mais ne sait que ce qu'on lui a écrit.
- **S**, modèle statistique (régression de Poisson par intervalles de suivi) : n'explique rien, apprend la forme du risque, se recale facilement.
- **D**, modèle dual : S ajusté avec l'attendu de M comme point de départ; il n'apprend que l'écart.
- **Test E26** (exécution unique, 22 novembre 2026; 31 275 adultes NHANES, ajustement 1999-2004, lecture 2005-2014) :

| Modèle | Observé / attendu | Concordance |
|---|---|---|
| M, cellulaire figé | 0,937 [0,852 ; 1,022] | 0,7935 |
| S, statistique | 0,929 [0,845 ; 1,013] | 0,7956 |
| D, dual | 0,940 [0,854 ; 1,025] | 0,7900 |

  M et S s'accordent (écart de concordance 0,0021 : confirmé); D ne bat ni l'un ni l'autre (réfuté, comme prédit); l'auto-ajustement n'avait pas de dérive à corriger (réfuté, contre la prédiction).
- **Lecture écrite à l'époque, toujours valable :** « le modèle statistique confirme le modèle biologique plutôt qu'il ne l'améliore. Le dual sert de contrôle : le jour où un couplage par le bas laissera un écart, c'est lui qui le montrera. »

## 3. Par le bas : les modèles sur GPU T4
Détail et tableau complet : `docs/MODELES-T4-ETAT-2026-12-12.md` (fusionné aujourd'hui).
- **CellGemma** (prédiction de l'effet d'un gène éteint) : information spécifique au gène dans K562, HepG2, Jurkat (contraste bon gène contre autre gène jusqu'à +0,047); mélange avec la moyenne observée : +0,007 à +0,009 quand il passe; échec enregistré sur CD4+ (pas mieux que le hasard) et iPSC (mieux que le hasard, sous la moyenne observée).
- **OrgaCell** (coupes spatiales) : signatures mesurées utiles (foie : passe); signatures prédites par CellGemma : aucun signal encore.
- **OrgaGemma** (métastases, 4 675 patients tenus à l'écart) : v4 +0,042 et v5 +0,029 d'AUROC intra-primaire (passent); v3 échoue.
- **Topologie (D234)** : l'indice colorectal P1 se réplique dans deux cohortes (`results/d234_colorectal_replication_20261212_facts.md`), avec une réserve : dans TCGA le panel choisi ne se distingue pas de panels aléatoires (p 0,18).

## 4. Le graphe : la couche qui relie les deux (fusionné aujourd'hui, `ontology/`)
`ontology/README.md`. OncoGraph relie les concepts d'ontologie (146 identifiants vérifiés à OLS4 / NCBI Gene), les cohortes et populations, 17 affirmations du programme et 19 résultats de la littérature.
- **Trois règles contre les fuites :** R1 une réplication exige une population sans recouvrement connu; R2 un test sur la même population est une validation interne, pas externe; R3 plusieurs résultats sur un même échantillon comptent pour un.
- **Généraliser sans tricher :** un résultat sur un sous-type n'est jamais promu en silence à « cancer » (`oncograph.py rollup`).
- **Ce qu'il manque pour l'intégration :** les résultats d'aujourd'hui (réplication D234 sur SYSUCC et TCGA, tests CD4+ et iPSC, modèle dual E26 sur NHANES) ne sont **pas encore** entrés dans le graphe. C'est la première tâche concrète (section 6, étape 1).

## 5. Stockage : AureliaDB et le serveur MCP « lia »
- **État réel : non branchés.** Aucune adresse, aucun fichier de configuration ni aucune mention d'AureliaDB ou de « lia » n'a été trouvé dans ce dépôt, dans les PR, dans le projet GCP ni sur le disque (recherches du 2026-12-11 et du 2026-12-12). Le propriétaire a dit qu'il donnerait la base plus tard. Rien n'est inventé ici sur leur interface.
- **En attendant** (consigne du propriétaire) : le data lake public, préfixe `oncology_epigenetics_cellgemma_blend/` (fichiers dérivés, scripts, protocoles, résultats; aucune matrice brute de tiers).
- **Ce qui est prêt à être versé dès que l'adresse est connue :** (a) les fichiers `results/*_result.json` et `*_facts.md`; (b) les signatures prédites et mesurées (`*_signatures.npz`); (c) les représentations internes de la sonde latente, quand elle aura tourné; (d) l'export du graphe (`oncograph.py export-neo4j`, CSV et Cypher). Il faut du propriétaire : l'adresse, le mode d'authentification, et la liste de ce qui peut y être écrit.

## 6. Où les deux approches se rejoignent : proposé, rien n'est mesuré
**Aucun couplage entre le volet statistique (M, S, D) et les modèles GPU n'a été testé à ce jour.** Les deux volets partagent les règles (enregistrer avant, une analyse, contrôle de hasard) mais pas encore de données ni de paramètre. Trois étapes, de la moins chère à la plus ambitieuse, chacune à enregistrer avant son exécution :
1. **Entrer les résultats des deux volets dans le graphe** et faire tourner `leak-check` : sans GPU, une journée. Sortie attendue : la liste des affirmations qui comptent comme réplication indépendante et de celles qui partagent une population.
2. **Un paramètre de M fixé de l'extérieur.** `docs/COUPLAGES-MODELES-ASCENDANTS.md` rappelle que les âges ne fixent que g et le produit r·rho. Question testable : une mesure par le bas (clones sanguins, lignées) fixe-t-elle l'un des trois nombres, et le modèle dual D voit-il alors un écart qu'il ne voyait pas dans E26 ? C'est le rôle que E26 a laissé à D.
3. **Les modèles GPU comme source de variables pour S.** Par exemple un score d'OrgaGemma v5 ajouté à un modèle statistique sur une cohorte avec suivi, jugé sur des patients tenus à l'écart, contre le même modèle sans ce score. Demande des données de suivi que nous n'avons pas encore reliées.

**Rôles proposés pour les personnes** (à confirmer par elles) : au Dr Maurin, une seule question médicale par étape (par exemple : la réserve « grands gènes » de la réplication D234 est-elle la bonne lecture clinique ?); à Aurélia, le travail pratique sur données réelles appliqué à l'étape 1 (entrer une cohorte dans le graphe et lire la sortie de `leak-check`).

## 7. Ce qui a été intégré dans `main` le 2026-12-12
PR fusionnées sur ordre du propriétaire : #411, #412, #416, #417 (protocoles et scripts); #388, #398, #407, #409, #414 (résultats); #413 (état des modèles T4); #324 (graphe); #415 (retours de relecture, cumulatif); #293, #294 (deux vérificateurs des rédacteurs, auto-tests relancés sur `main` : réussis). `sim/check_ledger.py` et `layers/core/validate.py` : ACCEPTED après les fusions.
**Non intégré :** #254 (97 fichiers, 102 remarques de la porte, base ancienne; une partie de son contenu est déjà entrée par d'autres PR) : à trier par le propriétaire. Trente-deux PR de retours plus anciennes restent ouvertes; leur contenu est dans #415.

## 8. En cours au moment de l'écriture
- CPU : hasard par panels aléatoires de la différence P1 (#416), lancé à 16:36 UTC.
- GPU : iPSC à 3 contextes (#411), fin attendue vers 22:45 UTC; puis la sonde de l'espace latent (#417), armée sur la VM.
