# Traitements conventionnels par cancer : revue par stade, essais et cible biologique

*Revue rédigée le 27 novembre 2026 par un agent (modèle de langage) pour le programme ; non relue par une personne. Chiffres lus dans les résumés PubMed retrouvés pendant la session (PMID donnés) ; aucun texte complet n'a été ouvert. Aucun usage clinique. Style et conventions : voir [plantes.md](../litterature-alternatifs/plantes.md).*

Date : 2026-11-27. Usage : programme de recherche méthodologique. Ce document ne contient aucune recommandation clinique : « standard » désigne ici les situations testées dans les essais cités, pas un conseil de prise en charge.

## 0. Méthode et limites

- Sources réellement utilisées : PubMed (API E-utilities interrogée par script, et l'outil MCP PubMed pour deux recherches d'essai). Je n'ai **pas** utilisé Consensus, ClinicalTrials.gov ni la recherche web : aucune affirmation ci-dessous ne vient de ces sources.
- **Tous les chiffres viennent des résumés PubMed, jamais des textes complets** (« résumé seul »). Quand un résumé était absent ou tronqué dans mon extraction, je le note (« résumé sans chiffres » ou « critère non relu »). Les effectifs non vus sont omis.
- Chaque référence a été retrouvée pendant la session, avec son PMID. Je n'ai pas donné de DOI (non extraits).
- Niveaux de preuve : **[RCT3]** essai randomisé de phase 3 ; **[RCT2]** essai randomisé de phase 2 ; **[MA]** méta-analyse (données individuelles si précisé) ; **[S2]** essai de phase 2 à un seul bras ; **[cohorte]** suivi d'une cohorte issue d'essai, sans bras comparateur propre.
- **Partie « cible biologique »** : elle décrit la classe pharmacologique du traitement (prolifération, pilotage hormonal, point de contrôle immunitaire, réparation de l'ADN, angiogenèse, métabolisme). Ce sont des connaissances générales de pharmacologie, **non sourcées par un PMID dans cette session** ; niveau « préclinique / connaissance de classe, non vérifié ici ». Elles ne démontrent pas que l'effet clinique passe par ce mécanisme.
- Mises en garde de lecture : une survie sans progression ou sans maladie n'est pas une survie globale ; un HR de phase 3 vaut pour la population de l'essai ; les comparateurs changent d'un essai à l'autre ; les croisements de bras (crossover) peuvent diluer un HR de survie globale ; certains essais sont financés par l'industrie (mentionné dans les résumés).
- Références incomplètes (je n'ai pas retrouvé de résumé exploitable) : MPACT (PMID 24476438, nab-paclitaxel + gemcitabine, pancréas), Milan (PMID 8594428, transplantation hépatique), EORTC 55971 (PMID 21142547), OVHIPEC (PMID 29617590), GOG-111 (PMID 7494563), Grossman 2003 (PMID 12944571). Elles sont citées par titre, sans chiffre.
- Essais classiques que je n'ai pas retrouvés dans PubMed pendant la session, donc non cités : KEYNOTE-006, CheckMate 238 original, RELATIVITY-047, ECHELON-1 en chiffres, GALLIUM en chiffres, RATIFY en chiffres, ATRA + arsenic en chiffres, R-CHOP du GELA en chiffres (résumés sans chiffres).

---

## 1. Sein

**Situations testées par les essais.**
- Maladie localisée : chirurgie conservatrice ou mastectomie, radiothérapie, traitement systémique adjuvant ou néoadjuvant selon le sous-type (récepteurs hormonaux, HER2, triple négatif).
- Maladie avancée ou métastatique : traitement systémique selon le sous-type.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Après chirurgie conservatrice | La radiothérapie du sein conservé réduit les récidives et la mort par cancer du sein. | [MA] données individuelles, 17 essais, 10 801 femmes | La radiothérapie divise environ par deux le taux de récidive et réduit la mortalité par cancer du sein d'environ un sixième (le résumé donne aussi un bénéfice absolu qui varie selon le profil de risque). | EBCTCG 2011, PMID 22019144 |
| Adjuvant, RH+ | Tamoxifène 5 ans : baisse des récidives et de la mortalité par cancer du sein à 15 ans, seulement dans la maladie RE-positive. | [MA] données individuelles | RR de mortalité par cancer du sein 0,71 (années 0-4), 0,66 (5-9), 0,68 (10-14) ; effet faible ou nul si RE-négatif. | EBCTCG 2011, PMID 21802721 |
| Adjuvant, RH+, avant ménopause sous suppression ovarienne | Inhibiteur de l'aromatase contre tamoxifène : moins de récidives, pas de différence de mortalité à ce stade. | [MA] 4 essais, 7 030 femmes | Mortalité par cancer du sein RR 1,01 (0,82-1,24) ; fractures 6,4 % contre 5,1 %. | EBCTCG 2022, PMID 35123662 |
| Adjuvant, chimiothérapie | Les schémas avec anthracyclines et taxanes réduisent la mortalité par cancer du sein d'environ un tiers en moyenne. | [MA] 123 essais, ~100 000 femmes | Quatre cycles de taxane ajoutés à un schéma anthracycline : RR de mortalité 0,86 (2p = 0,0005). | EBCTCG 2012, PMID 22152853 |
| Adjuvant, HER2+ | Trastuzumab 1 an contre observation : meilleure survie sans maladie à long terme ; 2 ans n'apportent rien de plus. | [RCT3], suivi 11 ans | Survie sans maladie à 10 ans : 63 % (observation), 69 % (1 an), 69 % (2 ans) ; 2 ans contre 1 an HR 1,02 (0,89-1,17) ; 52 % du bras observation ont reçu le trastuzumab (crossover). Événements cardiaques secondaires : 7,3 % (2 ans), 4,4 % (1 an), 0,9 % (observation). | HERA, PMID 28215665 |
| HER2+, maladie résiduelle après néoadjuvant | T-DM1 contre trastuzumab : moins de récidive invasive. | [RCT3] | Maladie invasive absente à 3 ans : 88,3 % contre 77,0 % ; HR 0,50 (0,39-0,64). | KATHERINE, PMID 30516102 |
| Adjuvant, RH+/HER2−, risque élevé | Abémaciclib + hormonothérapie : bénéfice persistant sans différence de survie globale significative. | [RCT3] | HR de survie sans maladie invasive 0,680 (0,599-0,772) ; HR sans récidive à distance 0,675 ; gain absolu à 5 ans 7,6 % ; décès 208 contre 234, non significatif. | monarchE, PMID 38194616 |
| Adjuvant, RH+/HER2−, stades II-III | Ribociclib + inhibiteur de l'aromatase non stéroïdien. | [RCT3] | Survie sans maladie invasive à 3 ans 90,4 % contre 87,1 % ; HR 0,75 (0,62-0,91). | NATALEE, PMID 38507751 |
| Triple négatif précoce | Pembrolizumab + chimiothérapie néoadjuvante puis pembrolizumab seul : survie globale améliorée. | [RCT3], 1 174 patientes | Survie globale à 60 mois 86,6 % contre 81,7 % (P = 0,002). | KEYNOTE-522, PMID 39282906 |
| Mutation germinale BRCA1/2, HER2−, risque élevé | Olaparib adjuvant : meilleure survie sans maladie invasive ou à distance. | [RCT3] | Survie sans maladie invasive à 3 ans 85,9 % contre 77,1 % ; HR 0,58 ; survie globale HR 0,68 (99 % IC 0,44-1,05), non significative à la limite de l'analyse intermédiaire. | OlympiA, PMID 34081848 |
| Avancé RH+/HER2− | Palbociclib + fulvestrant : survie globale plus longue dans les patientes sensibles à l'hormonothérapie antérieure, non significative dans l'ensemble. | [RCT3] | Médiane 39,7 contre 29,7 mois ; HR 0,72 (0,55-0,94) (sous-groupe sensible). | PALOMA-3, PMID 30345905 |
| Avancé RH+/HER2− | Ribociclib + fulvestrant. | [RCT3] | Survie globale à 42 mois 57,8 % contre 45,9 % ; HR 0,72 (0,57-0,92). | MONALEESA-3, PMID 31826360 |
| Avancé HER2+ | Pertuzumab + trastuzumab + docétaxel. | [RCT3] | Médiane de survie globale 56,5 mois, gain de 15,7 mois ; HR de survie sans progression 0,68 (0,58-0,80). | CLEOPATRA, PMID 25693012 |
| Avancé HER2+, 2e ligne | Trastuzumab déruxtécan contre T-DM1. | [RCT3] | Survie globale HR 0,64 (0,47-0,87) ; pneumopathie interstitielle 15 % contre 3 %. | DESTINY-Breast03, PMID 36495879 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Hormonal (tamoxifène, inhibiteurs de l'aromatase, fulvestrant, suppression ovarienne) : coupure du signal œstrogénique du récepteur RE ; c'est le « pilotage hormonal ».
- Inhibiteurs de CDK4/6 (palbociclib, ribociclib, abémaciclib) : blocage du cycle cellulaire en G1 ; prolifération.
- Trastuzumab, pertuzumab, T-DM1, trastuzumab déruxtécan : récepteur HER2 ; les deux derniers sont des conjugués anticorps-médicament qui livrent une charge cytotoxique.
- Anthracyclines, taxanes : cytotoxiques, lésions de l'ADN ou fuseau mitotique ; prolifération.
- Olaparib : inhibiteur de PARP ; réparation de l'ADN par létalité synthétique avec la perte de BRCA.
- Pembrolizumab : anti-PD-1 ; point de contrôle immunitaire.
- Radiothérapie : lésions de l'ADN dans le champ irradié.

**Limites.** Les essais adjuvants montrent des gains absolus modestes (quelques points de pourcentage) et des critères de substitution (survie sans maladie) ; la survie globale n'est significative que pour certains (KEYNOTE-522 ; CLEOPATRA). Résumés seuls.

---

## 2. Prostate

**Situations testées.** Localisé : surveillance active, prostatectomie, radiothérapie ; localement avancé : radiothérapie + privation androgénique ; métastatique hormonosensible : privation androgénique (ADT) + docétaxel ou inhibiteur de la voie du récepteur aux androgènes ; résistant à la castration : taxanes, radioligand, inhibiteur de PARP.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Localisé, détecté par le PSA | Surveillance, prostatectomie, radiothérapie : mortalité spécifique faible quel que soit le bras à 15 ans. | [RCT3], suivi médian 15 ans | Décès par cancer de la prostate 2,7 % (3,1 % surveillance, 2,2 % chirurgie, 2,9 % radiothérapie ; P = 0,53) ; métastases 9,4 % (surveillance), 4,7 % (chirurgie), 5,0 % (radiothérapie). | ProtecT, PMID 36912538 |
| Localisé, détecté cliniquement | Prostatectomie contre attente : moins de décès par cancer de la prostate à 29 ans. | [RCT3] | RR de décès par cancer de la prostate 0,55 (0,41-0,74) ; 71 contre 110 décès ; 2,9 ans de vie gagnés en moyenne. | SPCG-4, PMID 30575473 |
| Localisé | Prostatectomie contre observation : pas de réduction significative de la mortalité toutes causes. | [RCT3], ~19,5 ans | HR de mortalité toutes causes 0,84 (0,70-1,01). | PIVOT, PMID 28700844 |
| Localement avancé | Radiothérapie + ADT immédiate (agoniste de la LHRH) contre radiothérapie seule. | [RCT3] | Survie sans maladie clinique à 5 ans 74 % contre 40 % ; survie globale à 5 ans 78 % contre 62 %. | EORTC, PMID 12126818 |
| ADT, hormonosensible | Abiraterone + prednisolone ajoutés à l'ADT. | [RCT3] STAMPEDE | 184 décès contre 262 ; HR de survie globale 0,63 (0,52-0,76) ; HR 0,75 si non métastatique, 0,61 si métastatique. | PMID 28578639 |
| Métastatique hormonosensible, haut risque | Abiraterone + prednisone. | [RCT3] LATITUDE | HR de décès 0,62 ; arrêt en aveugle recommandé par le comité. | PMID 28578607 |
| Métastatique hormonosensible | Docétaxel d'emblée avec l'ADT. | [RCT3] CHAARTED | Survie globale plus longue ; un HR de 0,61 est donné pour un critère dont la médiane est de 11,7 mois sous ADT seule (libellé exact non relu). | PMID 26244877 |
| Métastatique hormonosensible | Apalutamide ajouté à l'ADT. | [RCT3] TITAN | Survie à 24 mois 82,4 % contre 73,5 % ; HR de décès 0,67 (0,51-0,89). | PMID 31150574 |
| Métastatique hormonosensible | Darolutamide + ADT + docétaxel. | [RCT3] ARASENS | HR de décès 0,68 (0,57-0,80). | PMID 35179323 |
| Non métastatique résistant à la castration | Enzalutamide + ADT. | [RCT3] PROSPER | Médiane de survie globale 67,0 contre 56,3 mois ; HR 0,73 (0,61-0,89). | PMID 32469184 |
| Résistant à la castration | Docétaxel toutes les 3 semaines contre mitoxantrone. | [RCT3] TAX327 | HR de décès 0,76 (0,62-0,94) ; médiane 18,9 contre 16,5 mois. | PMID 15470213 |
| Résistant, PSMA+ | Lutétium-177-PSMA-617 ajouté au traitement standard. | [RCT3] VISION | Survie globale médiane 15,3 contre 11,3 mois ; HR 0,62 (0,52-0,74). | PMID 34161051 |
| Résistant, altérations de réparation par recombinaison homologue | Olaparib contre enzalutamide ou abiraterone. | [RCT3] PROfound | Survie sans progression radiologique (cohorte A) 7,4 contre 3,6 mois ; HR 0,34 (0,25-0,47). | PMID 32343890 |
| Haut risque non métastatique | Abiraterone (± enzalutamide) + ADT : meilleure survie sans métastase ; le résumé ne cite pas le HR dans mon extrait. | [MA] 2 essais de phase 3 | Résumé : « significativement plus élevé » ; HR non relu. | PMID 34953525 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- ADT, abiraterone, enzalutamide, apalutamide, darolutamide : voie des androgènes (synthèse de l'androgène ou blocage du récepteur) ; pilotage hormonal.
- Docétaxel, mitoxantrone : cytotoxiques, fuseau mitotique ou ADN ; prolifération.
- Olaparib : PARP ; réparation de l'ADN.
- Lutétium-PSMA : radioligand dirigé vers l'antigène PSMA ; irradiation locale des cellules qui l'expriment.
- Chirurgie et radiothérapie : traitement local, lésions de l'ADN pour la radiothérapie.

**Limites.** La différence entre localisé et métastatique domine. Les essais de localisé (ProtecT, PIVOT) concernent des populations dépistées ; SPCG-4 et PIVOT diffèrent par l'ère de détection. Résumés seuls.

---

## 3. Colorectal

**Situations testées.** Colon : chirurgie, chimiothérapie adjuvante au stade III (stade II selon risque), traitement néoadjuvant pour colon localement avancé ; rectum : radio-chimiothérapie ou chimiothérapie néoadjuvante, chirurgie (TME) ; métastatique : chimiothérapie ± anticorps (anti-EGFR, anti-VEGF), immunothérapie si instabilité des microsatellites (MSI-H/dMMR), thérapies dirigées sur BRAF V600E.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Colon stades II-III, adjuvant | FOLFOX4 (avec oxaliplatine) contre LV5FU2 : meilleure survie à 10 ans. | [RCT3], suivi médian 9,5 ans | Survie globale à 10 ans 71,7 % contre 67,1 % ; HR 0,85 (P = 0,043). | MOSAIC, PMID 26527776 |
| Colon stade III | 3 mois contre 6 mois d'adjuvant. | [MA] prospective de 6 essais, 12 834 patients | Non-infériorité non confirmée globalement ; HR 1,07 (1,00-1,15) ; non-infériorité vue pour CAPOX (HR 0,95). | IDEA, PMID 29590544 |
| Colon localement avancé | Chimiothérapie néoadjuvante contre chirurgie d'emblée. | [RCT3] | Maladie résiduelle ou récidive à 2 ans : 16,9 % contre 21,5 % ; rapport de taux 0,72 (0,54-0,98) ; peu de bénéfice si déficit de réparation des mésappariements ; panitumumab sans bénéfice ajouté. | FOxTROT, PMID 36657089 |
| Rectum localement avancé | Radiothérapie courte puis chimiothérapie préopératoire contre radio-chimiothérapie standard. | [RCT3] | Échec lié à la maladie à 3 ans 23,7 % contre 30,4 % ; HR 0,75 (0,60-0,95) ; diarrhée de grade ≥ 3 18 % contre 9 %. | RAPIDO, PMID 33301740 |
| Rectum localement avancé | FOLFIRINOX néoadjuvant avant radio-chimiothérapie. | [RCT3] | Survie sans maladie à 3 ans 76 % contre 69 % ; HR 0,69 (0,49-0,97). | PRODIGE 23, PMID 33862000 |
| Métastatique MSI-H | Pembrolizumab contre chimiothérapie en 1re ligne. | [RCT3] | Survie sans progression médiane 16,5 contre 8,2 mois ; HR 0,60 (0,45-0,80) ; survie globale non mature à cette analyse. | KEYNOTE-177, PMID 33264544 |
| Métastatique MSI-H | Nivolumab + ipilimumab contre chimiothérapie. | [RCT3] | Survie sans progression à 24 mois 72 % contre 14 %. | CheckMate 8HW, PMID 39602630 |
| Colon précoce, néoadjuvant | Immunothérapie avant chirurgie : réponses pathologiques. | [S2], 35 patients | Réponse pathologique 20/20 en dMMR (12 complètes) ; 4/15 en pMMR. | NICHE, PMID 32251400 |
| Métastatique RAS non muté | Cétuximab + FOLFIRI : gain de survie sans progression, pas de gain de survie globale significatif. | [RCT3] | Survie sans progression HR 0,85 (0,72-0,99) ; survie globale HR 0,93 (0,81-1,07). | CRYSTAL, PMID 19339720 |
| Métastatique BRAF V600E, déjà traité | Encorafenib + cétuximab ± binimétinib contre chimiothérapie au choix. | [RCT3] | Survie globale médiane 9,3 mois (triplet) contre 5,9 ; HR 0,60 (0,47-0,75) ; doublet 9,3 mois, HR 0,61. | BEACON, PMID 33503393 |
| Métastatique, réfractaire | Régorafénib contre placebo. | [RCT3] | Survie globale médiane 6,4 contre 5,0 mois ; HR 0,77 (0,64-0,94). | CORRECT, PMID 23177514 |
| Métastatique, réfractaire | Trifluridine-tipiracil + bévacizumab contre trifluridine-tipiracil. | [RCT3] | Survie globale 10,8 contre 7,5 mois ; HR 0,61 ; survie sans progression 5,6 contre 2,4 mois, HR 0,44. | SUNLIGHT, PMID 37133585 |
| Métastatique, intensification | FOLFOXIRI + bévacizumab avec réintroduction contre mFOLFOX6 + bévacizumab : publication retrouvée (TRIBE2), chiffres non relus. | [RCT3] | non relu | PMID 32164906 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- 5-FU, capécitabine, trifluridine-tipiracil : antimétabolites de la synthèse de l'ADN (thymidylate) ; prolifération et métabolisme des nucléotides.
- Oxaliplatine, irinotécan : lésions de l'ADN, inhibition de la topoisomérase I.
- Cétuximab, panitumumab : anti-EGFR ; voie de croissance.
- Bévacizumab : anti-VEGF ; angiogenèse.
- Régorafénib : inhibiteur multikinase (dont angiogenèse).
- Encorafenib + cétuximab : BRAF V600E et EGFR.
- Pembrolizumab, nivolumab + ipilimumab : points de contrôle PD-1 et CTLA-4 ; efficace dans les tumeurs MSI-H, associées à une forte charge mutationnelle (dMMR).

**Limites.** La différence MSI-H/MSS est cruciale pour l'immunothérapie ; NICHE est un petit essai non comparatif. Résumés seuls.

---

## 4. Poumon

**Situations testées.** Non à petites cellules (NSCLC) : chirurgie, chimiothérapie adjuvante, thérapie dirigée adjuvante (EGFR), immunothérapie adjuvante ou néoadjuvante, radio-chimiothérapie puis immunothérapie au stade III, chimio-immunothérapie ou thérapie dirigée au stade IV ; à petites cellules : chimiothérapie ± immunothérapie.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| NSCLC résécable, adjuvant | La chimiothérapie à base de cisplatine : bénéfice variable selon le stade. | [MA] groupe LACE | HR de décès global 0,89 ; stade IA HR 1,40 (0,95-2,06) ; stade IB 0,93. | LACE, PMID 18506026 |
| NSCLC résécable, adjuvant | Atezolizumab après chimiothérapie : survie sans maladie. | [RCT3] | HR 0,66 (0,50-0,88) (PD-L1 ≥ 1 %, stades II-IIIA) ; 0,79 (0,64-0,96) (tous stades II-IIIA) ; 0,81 (0,67-0,99) (ITT). | IMpower010, PMID 34555333 |
| NSCLC EGFR muté, adjuvant | Osimertinib. | [RCT3] | Survie globale à 5 ans 85 % contre 73 % (stades II-IIIA) ; HR de décès 0,49. | ADAURA, PMID 37272535 |
| NSCLC résécable, néoadjuvant | Nivolumab + chimiothérapie contre chimiothérapie. | [RCT3] | Survie globale à 5 ans 65,4 % contre 55,0 % ; HR de décès 0,72. | CheckMate 816, PMID 40454642 |
| Stade III non résécable | Durvalumab après radio-chimiothérapie. | [RCT3], suivi 5 ans | Survie globale à 5 ans 42,9 % contre 33,4 % ; HR mis à jour 0,72 (0,59-0,89) ; survie sans progression à 5 ans 33,1 % contre 19,0 %. | PACIFIC, PMID 35108059 |
| Stade IV, non squameux | Pembrolizumab + pemetrexed + platine. | [RCT3] | Survie globale à 12 mois 69,2 % contre 49,4 % ; HR 0,49. | KEYNOTE-189, PMID 29658856 |
| Stade IV, PD-L1 ≥ 50 % | Pembrolizumab seul contre chimiothérapie. | [RCT3], 5 ans | Survie globale à 5 ans 31,9 % contre 16,3 % ; HR 0,62 (0,48-0,81) ; 66 % de crossover effectif. | KEYNOTE-024, PMID 33872070 |
| Stade IV EGFR muté | Osimertinib contre autres ITK de l'EGFR. | [RCT3] | HR de décès 0,80 ; HR de progression 0,46. | FLAURA, PMID 31751012 |
| Stade IV ALK+ | Alectinib contre crizotinib. | [RCT3] | Survie sans événement à 12 mois 68,4 % contre 48,7 % ; HR 0,47 (0,34-0,65). | ALEX, PMID 28586279 |
| Petites cellules étendu | Durvalumab + platine-étoposide. | [RCT3] | Survie globale médiane 13,0 contre 10,3 mois ; HR 0,73 (0,59-0,91). | CASPIAN, PMID 31590988 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Platine, pemetrexed, étoposide : lésions de l'ADN, antimétabolite (folates), topoisomérase II ; prolifération.
- Osimertinib, alectinib : inhibiteurs de kinase de pilotage oncogénique (EGFR, ALK) ; voie de croissance dépendante de la mutation.
- Pembrolizumab, nivolumab, atezolizumab, durvalumab : points de contrôle PD-1/PD-L1.
- Radiothérapie : ADN.

**Limites.** L'effet de l'immunothérapie dépend du biomarqueur (PD-L1) et le crossover est massif dans KEYNOTE-024. La survie à 5 ans d'une cohorte d'essai n'est pas la survie en population. Résumés seuls.

---

## 5. Pancréas

**Situations testées.** Résécable : chirurgie + chimiothérapie adjuvante ; limite résécable : traitement néoadjuvant ; métastatique : FOLFIRINOX, gemcitabine + nab-paclitaxel ; entretien ciblé selon BRCA.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Résécable, adjuvant | Gemcitabine contre observation. | [RCT3] | Survie sans maladie HR 0,55 (0,44-0,69) ; survie globale HR 0,76 (0,61-0,95) (suivi long). | CONKO-001, PMID 24104372 |
| Résécable, adjuvant | Gemcitabine + capécitabine contre gemcitabine. | [RCT3] | Survie médiane 28,0 contre 25,5 mois ; HR 0,82 (0,68-0,98). | ESPAC-4, PMID 28129987 |
| Résécable, adjuvant | mFOLFIRINOX contre gemcitabine. | [RCT3] | HR de décès 0,64 ; médiane gemcitabine 35,0 mois ; survie sans maladie à 3 ans 39,7 % contre 21,x % (valeur du bras gemcitabine tronquée dans mon extrait). | PRODIGE 24, PMID 30575490 |
| Idem, suivi 5 ans | Persistance du bénéfice. | [RCT3] | Survie globale 53,5 contre 35,5 mois ; HR 0,68. Survie sans maladie 21,4 contre 12,8 mois ; HR 0,66. | PRODIGE 24, PMID 36048453 |
| Résécable ou limite résécable | Radio-chimiothérapie préopératoire contre chirurgie d'emblée. | [RCT3] | Survie globale 16,0 contre 14,3 mois ; HR 0,78 ; taux de résection 61 % contre 72 %. | PREOPANC, PMID 32105518 |
| Limite résécable | mFOLFIRINOX néoadjuvant ± radiothérapie : comparaison de phase 2 sans bras chirurgie d'emblée. | [RCT2] | non relu | Alliance A021501, PMID 35834226 |
| Métastatique | FOLFIRINOX contre gemcitabine. | [RCT3] | Survie globale médiane 11,1 contre 6,8 mois ; HR de décès 0,57 ; survie sans progression 6,4 contre 3,3 mois. | ACCORD 11, PMID 21561347 |
| Métastatique | Gemcitabine + nab-paclitaxel contre gemcitabine : résumé sans chiffres dans mon extraction. | [RCT3] | non relu | MPACT, PMID 24476438 |
| Métastatique, après gemcitabine | Irinotécan liposomal + 5-FU/folinate contre 5-FU/folinate. | [RCT3] | Médiane 6,1 contre 4,2 mois ; HR 0,67 (0,49-0,92) (critère non précisé dans mon extrait). | NAPOLI-1, PMID 26615328 |
| Métastatique, BRCA germinal | Olaparib d'entretien. | [RCT3] | Survie sans progression 7,4 contre 3,8 mois ; HR 0,53 ; survie globale intermédiaire HR 0,91 (médiane 18,9 contre 18,1 mois), sans différence. | POLO, PMID 31157963 |
| Référence historique | Gemcitabine contre 5-FU en 1re ligne. | [RCT3] | Survie à 12 mois 18 % contre 2 %. | Burris 1997, PMID 9196156 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Gemcitabine, 5-FU, capécitabine : antimétabolites ; prolifération et synthèse de l'ADN.
- Irinotécan, oxaliplatine, nab-paclitaxel : topoisomérase I, ADN, microtubules.
- Olaparib : PARP et réparation de l'ADN.
- Radiothérapie : ADN.

**Limites.** Les gains en médiane se comptent en mois, et la survie à 5 ans reste faible dans tous les bras ; la sélection des patients (état général, fonction hépatique) conditionne l'applicabilité de FOLFIRINOX. Résumés seuls.

---

## 6. Foie (carcinome hépatocellulaire)

**Situations testées.** Précoce : transplantation, résection, ablation ; intermédiaire : chimio-embolisation ; avancé : thérapies systémiques (inhibiteurs de tyrosine kinase, associations d'immunothérapie). Le cancer survient souvent sur cirrhose, qui limite les options.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Petits CHC sur cirrhose | Transplantation : référence historique pour des tumeurs limitées ; résumé sans chiffres. | cohorte | non relu | Mazzaferro 1996, PMID 8594428 |
| Non résécable | Chimio-embolisation contre traitement symptomatique. | [RCT3], 112 patients | HR de décès 0,47 (0,25-0,91). | Llovet 2002, PMID 12049862 |
| Adjuvant après résection ou ablation | Sorafénib contre placebo : pas de bénéfice. | [RCT3] | Survie sans récidive 33,3 contre 33,7 mois ; HR 0,940. | STORM, PMID 26361969 |
| Adjuvant, haut risque | Atézolizumab + bévacizumab contre surveillance active. | [RCT3] | Survie sans récidive HR 0,72 (0,53-0,98). | IMbrave050, PMID 37871608 |
| Avancé | Sorafénib contre placebo. | [RCT3] | Survie globale 10,7 contre 7,9 mois ; HR 0,69. | SHARP, PMID 18650514 |
| Avancé | Lenvatinib non inférieur au sorafénib. | [RCT3] | 13,6 contre 12,3 mois ; HR 0,92 (0,79-1,06). | REFLECT, PMID 29433850 |
| Avancé | Atézolizumab + bévacizumab contre sorafénib. | [RCT3] | HR de décès 0,58 (analyse primaire) ; mis à jour HR 0,66 (médiane du comparateur 13,4 mois). | IMbrave150, PMID 32402160 ; mise à jour PMID 34902530 |
| Avancé | Trémélimumab + durvalumab (STRIDE) contre sorafénib. | [RCT3] | HR de décès 0,78 (0,65-0,93) ; survie à 36 mois 30,7 %, 24,7 % et 20,2 % (ordre du résumé : STRIDE, durvalumab seul, sorafénib). | HIMALAYA, PMID 38319892 |
| Avancé | Nivolumab + ipilimumab contre lenvatinib ou sorafénib. | [RCT3] | Médiane 23,7 contre 20,6 mois ; HR 0,79 (0,65-0,96) ; excès précoce de décès (HR 1,65 sur 6 mois). | CheckMate 9DW, PMID 40349714 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Sorafénib, lenvatinib : inhibiteurs multikinases (dont voie du VEGF) ; angiogenèse et signalisation de croissance.
- Bévacizumab : anti-VEGF ; angiogenèse.
- Atézolizumab, durvalumab, nivolumab, trémélimumab, ipilimumab : points de contrôle PD-1/PD-L1 et CTLA-4.
- Chimio-embolisation : agent cytotoxique avec occlusion artérielle (ischémie).

**Limites.** Le pronostic dépend aussi de la fonction hépatique, qui n'est pas un effet du traitement anticancéreux. Les essais comparent à des comparateurs différents. Résumés seuls.

---

## 7. Estomac

**Situations testées.** Localisé : chirurgie (dissection ganglionnaire D2), chimiothérapie périopératoire ou adjuvante, radio-chimiothérapie adjuvante ; avancé : chimiothérapie + anticorps selon HER2, PD-L1 et claudine 18.2.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Résécable, périopératoire | Chimiothérapie périopératoire contre chirurgie seule. | [RCT3] | HR de décès 0,75 ; survie à 5 ans 36 % contre 23 %. | MAGIC, PMID 16822992 |
| Résécable, périopératoire | FLOT contre ECF/ECX. | [RCT3] | HR de survie globale 0,77. | FLOT4, PMID 30982686 |
| Adjuvant après D2 | Capécitabine + oxaliplatine contre chirurgie seule. | [RCT3] | Survie sans maladie à 3 ans 74 % contre 59 % ; HR 0,56 (0,44-0,72). | CLASSIC, PMID 22226517 |
| Adjuvant | S-1 contre chirurgie seule. | [RCT3] | Survie globale à 3 ans 80,1 % contre 70,1 % ; HR 0,68. | ACTS-GC, PMID 17978289 |
| Adjuvant | Radio-chimiothérapie contre chirurgie seule. | [RCT3] | Médiane 36 contre 27 mois ; HR de décès (chirurgie seule vs combinaison) 1,35 (1,09-1,66). | INT-0116, PMID 11547741 |
| Adjuvant | Chimiothérapie adjuvante en général. | [MA] 17 essais, 3 838 patients | Survie globale HR 0,82 (0,76-0,90). | GASTRIC, PMID 20442389 |
| Avancé HER2+ | Trastuzumab + chimiothérapie. | [RCT3] | Comparateur 11,1 mois ; HR 0,74. | ToGA, PMID 20728210 |
| Avancé | Nivolumab + chimiothérapie contre chimiothérapie. | [RCT3] | HR de survie globale 0,71 (IC 98,4 % 0,59-0,86) ; survie sans progression HR 0,68. | CheckMate 649, PMID 34102137 |
| Avancé HER2− | Pembrolizumab + chimiothérapie contre placebo + chimiothérapie. | [RCT3] | 12,9 contre 11,5 mois ; HR 0,78 (0,70-0,87). | KEYNOTE-859, PMID 37875143 |
| Avancé, CLDN18.2+ | Zolbétuximab + mFOLFOX6. | [RCT3] | HR de progression ou décès 0,75 (0,60-0,94) ; HR de décès 0,75 (0,60-0,94). | SPOTLIGHT, PMID 37068504 |
| Avancé, 2e ligne | Ramucirumab + paclitaxel contre paclitaxel. | [RCT3] | 9,6 contre 7,4 mois ; HR 0,807 (0,678-0,962). | RAINBOW, PMID 25240821 |
| Avancé HER2+, 2e ligne | Trastuzumab déruxtécan contre ramucirumab + paclitaxel. | [RCT3] | 14,7 contre 11,4 mois ; HR 0,70. | DESTINY-Gastric04, PMID 40454632 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Fluoropyrimidines, platine, taxanes, anthracyclines : ADN et prolifération.
- Trastuzumab, trastuzumab déruxtécan : HER2.
- Zolbétuximab : anticorps contre la claudine 18.2, protéine de jonction exprimée à la surface de certaines cellules gastriques tumorales.
- Ramucirumab : anti-VEGFR2 ; angiogenèse.
- Nivolumab, pembrolizumab : PD-1.

**Limites.** Les essais asiatiques (ACTS-GC, CLASSIC) et occidentaux (MAGIC, INT-0116) diffèrent en chirurgie, histologie et incidence ; leurs HR ne sont pas additionnables. Résumés seuls.

---

## 8. Ovaire

**Situations testées.** Chirurgie de cytoréduction (d'emblée ou après chimiothérapie néoadjuvante), chimiothérapie à base de platine et taxane, anti-angiogéniques et inhibiteurs de PARP d'entretien ; récidive : chirurgie secondaire sélectionnée, chimiothérapie, conjugué anticorps-médicament.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Avancé, chimiothérapie | Paclitaxel + cisplatine contre cyclophosphamide + cisplatine : publication retrouvée, résumé sans chiffres dans mon extraction. | [RCT3] | non relu | GOG-111, PMID 7494563 |
| Avancé, stratégie chirurgicale | Chimiothérapie néoadjuvante contre chirurgie primaire : non-infériorité. | [RCT3] CHORUS | HR de décès 0,87 (borne supérieure unilatérale 0,98) ; médiane 22,6 (chirurgie primaire) contre 24,1 mois. | PMID 26002111 |
| Avancé, stratégie chirurgicale | EORTC 55971 : résumé sans chiffres. | [RCT3] | non relu | PMID 21142547 |
| Avancé, anti-angiogénique | Bévacizumab ajouté (ICON7). | [RCT3] | HR de progression ou décès 0,81 ; médiane 21,8 mois avec bévacizumab (comparateur non relu). | PMID 22204725 |
| Avancé, anti-angiogénique | Bévacizumab pendant l'induction seule ou tout au long (GOG-218). | [RCT3] | HR de progression 0,908 (0,795-1,040) (induction seule) ; un HR de 0,717 est affiché dans l'extrait pour le bras « tout au long » (médiane 14,1 mois). | PMID 22204724 |
| BRCA muté, entretien | Olaparib après chimiothérapie. | [RCT3] suivi 7 ans | HR de survie globale 0,55 (0,40-0,76) ; survie à 7 ans 67,0 % contre 46,x % (bras placebo tronqué). | SOLO1, PMID 36082969 |
| Entretien, tous profils | Niraparib. | [RCT3] | Population HRD : survie sans progression 21,9 contre 10,4 mois, HR 0,43 ; population globale 13,8 contre 8,2 mois, HR 0,62 ; survie globale à ~2 ans 84 % contre 77 % (HR 0,70). | PRIMA, PMID 31562799 |
| Entretien | Olaparib + bévacizumab. | [RCT3] | Survie sans progression 22,1 contre 16,6 mois ; HR 0,59 (0,49-0,72) ; HRD+ HR 0,33 (0,25-0,45). | PAOLA-1, PMID 31851799 |
| Récidive sensible au platine | Chirurgie de cytoréduction secondaire sélectionnée. | [RCT3] | Survie globale 53,7 contre 46,0 mois ; HR 0,75. | DESKTOP III, PMID 34874631 |
| Première ligne, perfusion intrapéritonéale chaude | Chimiothérapie hyperthermique après chirurgie d'intervalle (OVHIPEC) : résumé sans chiffres. | [RCT3] | non relu | PMID 29617590 |
| Résistant au platine | Bévacizumab + chimiothérapie. | [RCT3] | Résumé : essai ouvert de phase 3 ; chiffres non relus. | AURELIA, PMID 24637997 |
| Résistant au platine, FRα+ | Mirvétuximab soravtansine contre chimiothérapie. | [RCT3] | Survie globale 16,46 contre 12,75 mois ; HR 0,67. | PMID 38055253 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Platine, taxanes : ADN et microtubules.
- Bévacizumab : angiogenèse (VEGF).
- Olaparib, niraparib : PARP ; réparation de l'ADN, létalité synthétique en déficit de recombinaison homologue.
- Mirvétuximab : conjugué anticorps-médicament dirigé vers le récepteur du folate alpha.

**Limites.** Le bénéfice des inhibiteurs de PARP est plus grand en cas de BRCA muté ou de déficit de recombinaison homologue (HRD), selon les HR cités. Plusieurs critères sont des survies sans progression. Résumés seuls.

---

## 9. Vessie (carcinome urothélial)

**Situations testées.** Non invasif sur la muqueuse : résection endoscopique + instillations de BCG ; infiltrant le muscle : chimiothérapie néoadjuvante à base de cisplatine puis cystectomie, ou radio-chimiothérapie de préservation ; adjuvant après cystectomie : immunothérapie ; avancé : platine, immunothérapie, conjugué anticorps-médicament, inhibiteur de FGFR.

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Non invasif, BCG | BCG réduit le risque de progression. | [MA] d'essais randomisés | Progression 304/2 205 (13,8 %) dans les bras témoins ; baisse de 27 % des chances de progression sous BCG. | Sylvester 2002, PMID 12394686 |
| Invasif, néoadjuvant | Chimiothérapie combinée à base de platine + traitement local. | [MA] données individuelles, 11 essais, 3 005 patients | Survie globale HR 0,86 (0,77-0,95) (5 % de gain absolu à 5 ans) ; survie sans maladie HR 0,78 (0,71-0,86). | ABC, PMID 15939524 |
| Invasif, néoadjuvant | Chimiothérapie + cystectomie contre cystectomie seule : résumé sans chiffres. | [RCT3] | non relu | Grossman 2003, PMID 12944571 |
| Invasif, préservation | Radiothérapie ± chimiothérapie. | [RCT3] | Survie sans récidive locorégionale à 2 ans 67 % contre 54 % ; HR 0,68 (0,48-0,96). | BC2001, PMID 22512481 |
| Invasif, périopératoire | Durvalumab + chimiothérapie néoadjuvante puis durvalumab. | [RCT3] | Survie sans événement à 24 mois 67,8 % contre 59,8 % ; HR 0,68 ; survie globale HR 0,75. | NIAGARA, PMID 39282910 |
| Après cystectomie | Nivolumab adjuvant contre placebo. | [RCT3] | Survie sans maladie à 6 mois 74,9 % contre 60,3 % ; HR 0,70. | CheckMate 274, PMID 34077643 |
| Avancé, 1re ligne | Enfortumab védotine + pembrolizumab contre chimiothérapie. | [RCT3] | Survie sans progression 12,5 contre 6,3 mois (HR 0,45) ; survie globale 31,5 contre 16,1 mois (HR 0,47). | EV-302, PMID 38446675 |
| Avancé, 1re ligne | Nivolumab + gemcitabine-cisplatine. | [RCT3] | Survie globale HR 0,78 ; survie sans progression HR 0,72. | CheckMate 901, PMID 37870949 |
| Avancé, entretien | Avélumab + meilleurs soins de support. | [RCT3] | Survie globale 21,4 contre 14,3 mois ; HR 0,69. | JAVELIN Bladder 100, PMID 32945632 |
| Avancé, déjà traité | Enfortumab védotine contre chimiothérapie. | [RCT3] | Survie globale 12,88 contre 8,97 mois ; HR 0,70. | EV-301, PMID 33577729 |
| Avancé, FGFR altéré | Erdafitinib contre chimiothérapie. | [RCT3] | Survie globale 12,1 contre 7,8 mois ; HR 0,64. | THOR, PMID 37870920 |
| BCG-résistant, in situ | Pembrolizumab. | [S2] | Réponse complète 41 % (39/96) dans le carcinome in situ. | KEYNOTE-057, PMID 34051177 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- BCG : stimulation locale de l'immunité (instillation).
- Platine, gemcitabine : ADN, antimétabolite.
- Nivolumab, pembrolizumab, durvalumab, avélumab : PD-1/PD-L1.
- Enfortumab védotine : conjugué anticorps-médicament dirigé contre la nectine-4.
- Erdafitinib : inhibiteur de FGFR ; voie de croissance dépendant de l'altération.
- Radiothérapie : ADN.

**Limites.** Les comparateurs de la 1re ligne avancée ont changé en dix ans (platine, puis avélumab d'entretien, puis EV + pembrolizumab) ; le BCG est surtout évalué dans la littérature ancienne. Résumés seuls.

---

## 10. Mélanome

**Situations testées.** Localisé : exérèse large avec marges, biopsie du ganglion sentinelle ; stades II-III résécables : traitement adjuvant ou néoadjuvant (immunothérapie, ou inhibiteurs de BRAF/MEK si mutation BRAF V600) ; avancé : immunothérapie par points de contrôle, thérapie dirigée BRAF/MEK, thérapie cellulaire (lymphocytes infiltrant la tumeur).

| Situation | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| Primitif, marges | Marges larges contre étroites dans les mélanomes à haut risque : suivi long retrouvé ; chiffres non relus. | [RCT3] | non relu | PMID 26790922 |
| Ganglion sentinelle | Biopsie contre observation (MSLT-I). | [RCT3] | Survie sans récidive à 10 ans : mélanomes d'épaisseur intermédiaire 71,3 % contre 64,7 % (HR 0,76) ; épais 50,7 % contre 40,5 % (HR 0,70). | PMID 24521106 |
| Ganglion sentinelle positif | Curage complémentaire contre observation (MSLT-II). | [RCT3] | Atteinte ganglionnaire non sentinelle chez 11,5 % ; lymphœdème 24,1 % dans le bras curage ; critère de survie non relu dans l'extrait. | PMID 28591523 |
| Adjuvant stade III | Pembrolizumab. | [RCT3] | Résumé sans chiffres dans mon extraction (publication retrouvée). | KEYNOTE-054, PMID 30089063 |
| Adjuvant stade III BRAF V600 | Dabrafenib + tramétinib contre placebo. | [RCT3] | HR de survie sans rechute 0,47 ; taux sans rechute à 3 et 4 ans 59 % et 54 % contre 40 % et 38 % ; HR à 4 ans 0,49. | COMBI-AD, PMID 30343620 |
| Adjuvant stades IIB-IIC | Pembrolizumab contre placebo. | [RCT3] | HR de rechute ou décès 0,65 (0,46-0,92) puis 0,61 (0,45-0,82). | KEYNOTE-716, PMID 35367007 |
| Néoadjuvant stade III | Nivolumab + ipilimumab néoadjuvants contre adjuvants. | [RCT3] | Survie sans événement à 12 mois 83,7 % contre 57,2 % ; HR 0,32. | NADINA, PMID 38828984 |
| Avancé | Ipilimumab contre gp100. | [RCT3] | HR de décès 0,66 (ipilimumab seul) et 0,68 (association). | Hodi 2010, PMID 20525992 |
| Avancé BRAF V600E | Vémurafénib contre dacarbazine. | [RCT3] | Survie globale à 6 mois 84 % (bras vémurafénib). | PMID 21639808 |
| Avancé BRAF V600 | Dabrafenib + tramétinib, 5 ans. | [RCT3] (cohorte poolée de 2 essais, résumé) | Survie globale à 5 ans 34 % ; survie sans progression à 5 ans 19 %. | PMID 31166680 |
| Avancé | Nivolumab + ipilimumab, 5 ans. | [RCT3] | Survie globale à 5 ans 52 % (association), 44 % (nivolumab), 26 % (ipilimumab) ; HR de décès 0,52 et 0,63 contre ipilimumab. | CheckMate 067, PMID 31562797 |
| Avancé, 10 ans | Nivolumab + ipilimumab. | [RCT3] | HR de décès 0,53 (0,44-0,65) contre ipilimumab. | PMID 39282897 |
| Avancé, après anti-PD-1 | Lymphocytes infiltrant la tumeur contre ipilimumab. | [RCT3] | Survie sans progression : HR 0,50 ; médiane ipilimumab 3,1 mois. | PMID 36477031 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Ipilimumab (CTLA-4), nivolumab, pembrolizumab (PD-1) : points de contrôle immunitaire.
- Vémurafénib, dabrafenib, tramétinib : voie MAPK (BRAF V600 muté, MEK) ; signalisation de croissance.
- Lymphocytes infiltrant la tumeur : thérapie cellulaire qui amplifie la réponse immunitaire.
- Chirurgie : marges et ganglion sentinelle (stadification et contrôle local).

**Limites.** Le mélanome est le cancer où l'immunothérapie a le plus de données à long terme (5 et 10 ans) ; les comparateurs (ipilimumab) ne sont plus la pratique actuelle. Pour COMBI-AD, un HR de 0,47-0,49 porte sur la survie sans rechute, pas sur la survie globale. Résumés seuls.

---

## 11. Leucémies et lymphomes

**Situations testées** (hétérogènes, regroupées par maladie) : leucémie myéloïde chronique (inhibiteurs de BCR-ABL) ; leucémie lymphoïde chronique (anticorps anti-CD20, inhibiteurs de BTK et de BCL-2) ; lymphome diffus à grandes cellules B (R-CHOP, immuno-conjugué, CAR-T) ; lymphome de Hodgkin ; leucémie myéloïde aiguë ; leucémie lymphoblastique aiguë.

| Maladie | Affirmation | Niveau | Chiffres | Source |
|---|---|---|---|---|
| LMC phase chronique | Imatinib : survie globale à 5 ans. | [RCT3] IRIS, suivi 5 ans | Réponse cytogénétique complète 87 % à 60 mois ; survie globale 89 % à 60 mois. | Druker 2006, PMID 17151364 |
| LLC | Rituximab ajouté à fludarabine + cyclophosphamide. | [RCT3] | Survie sans progression à 3 ans 65 % contre 45 % ; HR 0,56 (0,46-0,69) ; vivants 87 % contre 83 %. | Hallek 2010, PMID 20888994 |
| LLC | Vénétoclax + obinutuzumab contre chlorambucil + obinutuzumab. | [RCT3] | HR de progression ou décès 0,31 (0,22-0,44). | CLL14, PMID 32888452 |
| LLC | Acalabrutinib ± obinutuzumab contre chlorambucil + obinutuzumab. | [RCT3] | HR de survie sans progression 0,1 (0,06-0,17) ; survie sans progression à 24 mois 93 % (association). | ELEVATE-TN, PMID 32305093 |
| LDGCB | Polatuzumab védotine + R-CHP contre R-CHOP. | [RCT3] | Survie sans progression à 2 ans 76,7 % contre 70,2 % ; HR 0,73 ; survie globale HR 0,94. | POLARIX, PMID 34904799 |
| LDGCB en rechute précoce | Axicabtagene ciloleucel (CAR-T anti-CD19) contre traitement standard. | [RCT3] | Survie globale à 4 ans 54,6 % contre 46,0 % ; HR de décès 0,73 ; survie sans événement à 4 ans 41,8 % contre 24,4 % ; HR 0,51. | ZUMA-7, PMID 37272527 |
| Hodgkin avancé | Brentuximab védotine + AVD : publication retrouvée, résumé sans chiffres dans mon extraction. | [RCT3] | non relu | ECHELON-1, PMID 29669231 |
| LMA non éligible à la chimiothérapie intensive | Vénétoclax + azacitidine contre azacitidine. | [RCT3] | Survie globale 14,7 contre 9,6 mois ; HR 0,66 ; rémission complète 36,7 % contre 17,9 %. | VIALE-A, PMID 32786187 |
| LAL B de l'adulte, MRD négative | Blinatumomab + chimiothérapie. | [RCT3] | Survie globale à 3 ans 85 % contre 68 % ; HR de décès 0,41 ; survie sans rechute 80 % contre 64 %. | PMID 39047240 |
| LAL B enfant/jeune adulte | Tisagenlecleucel (CAR-T). | [S2] | Rémission 81 % en 3 mois ; survie sans événement 73 % et survie globale 90 % (point temporel non relu dans l'extrait). | PMID 29385370 |

**Cible biologique** (pharmacologie de classe, non sourcée ici).
- Imatinib : tyrosine kinase BCR-ABL, issue de la translocation de Philadelphie ; signalisation de croissance.
- Rituximab, obinutuzumab : anti-CD20 (cellule B) ; cytotoxicité par le système immunitaire.
- Acalabrutinib : inhibiteur de la kinase de Bruton (BTK) ; signalisation du récepteur B.
- Vénétoclax : inhibiteur de BCL-2 ; blocage de la résistance à l'apoptose.
- Fludarabine, cyclophosphamide, CHOP, azacitidine : ADN, prolifération, méthylation de l'ADN (azacitidine, agent hypométhylant, relié à l'épigénétique).
- Polatuzumab, brentuximab : conjugués anticorps-médicament (CD79b, CD30).
- Blinatumomab : engageur de cellules T CD19 ; CAR-T : cellules T modifiées contre CD19 ; immunité cellulaire.

**Limites.** Cette section regroupe des maladies très différentes ; les chiffres ne se comparent pas entre lignes. Plusieurs résumés sans chiffres ; essais de phase 3 mais comparateurs hétérogènes. Résumés seuls.

---

## 12. Lecture transversale (pour le programme)

- Les mécanismes cibles dominants par classe : cytotoxiques (ADN, prolifération) dans tous les cancers ; hormonal dans sein et prostate ; points de contrôle immunitaire dans poumon, mélanome, vessie, foie, estomac, colorectal MSI-H, sein triple négatif ; réparation de l'ADN (PARP) dans sein, prostate, pancréas, ovaire ; angiogenèse dans colorectal, foie, ovaire, estomac ; métabolisme des nucléotides (antimétabolites) dans colorectal, pancréas, estomac, leucémies.
- Les essais cités mesurent des critères différents (survie globale, survie sans progression/maladie, réponse). Ce document ne les convertit pas en un effet commun et ne conclut sur aucun lien causal avec nos mécanismes M1 à M6.
- Ce que je n'ai pas fait : lecture de textes complets, recherche systématique (je n'ai retenu qu'un essai de référence par question), vérification indépendante des PMIDs hors PubMed, sources Consensus, ClinicalTrials.gov et web.
