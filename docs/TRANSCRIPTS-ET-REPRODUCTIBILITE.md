# Transcripts de travail et clauses de reproductibilité à vérifier

*23 novembre 2026. Note rédigée par un modèle de langage (Claude) à la demande de Xavier Callens ; non
relue par une personne. Aucune affirmation clinique.*

## Ce qui est archivé

Les transcripts complets de la session où les tests E37 à E46 ont été préparés, audités, enregistrés et
lancés (22–23 novembre 2026) ont été copiés tels quels, **hors du dépôt**, sur le disque de données du
propriétaire : transcript principal, transcripts des agents préparateurs et auditeurs, sorties des
commandes en arrière-plan, avec un manifeste des empreintes (sha256, 527 fichiers, dont deux de description). L'archive est
**privée** : elle contient des adresses, des noms de famille, des chemins locaux et des chaînes qui
ressemblent à des jetons d'accès (à révoquer avant tout partage). Elle n'est **pas** publiée ici.

Ces transcripts documentent *comment* chaque test a été fait (étude de puissance P0, brouillons, audits,
erreurs plantées, lancement unique, décisions). Ils ne sont pas les résultats : ceux-ci sont les journaux
`results/*_log.txt` et le registre `program/CLAIMS.psv`. En cas de désaccord, les journaux versionnés
l'emportent. La session a été résumée au moins une fois : le début n'existe que dans le transcript brut.

## Clauses de reproductibilité à vérifier

Rien de ce qui suit n'a été vérifié indépendamment par une personne.

1. **Aucune reproduction externe.** Chaque test a été lancé une seule fois, sur une machine, par des agents
   de langage ; personne n'a relancé un script ni lu le code ou les preuves.
2. **Garde « un seul lancement ».** Les scripts refusent un second lancement (sortie 3) ; les journaux ne
   sont jamais modifiés à la main. Pour reproduire, travailler sur une *copie* du dépôt, journal retiré.
3. **Données hors dépôt** (NHANES, mortalité, méthylation, I-SPY2, METABRIC, Bâle, fichiers du catalogue
   GWAS, PHQ-9, anticorps) : adresses, tailles et empreintes sont dans les README des dossiers de données
   et dans les pré-enregistrements ; il faut les retélécharger et comparer les empreintes. Le tableau des
   SIR de greffés d'E38 a été recopié à la main et n'est pas publié (droits non établis).
4. **Environnement logiciel** : versions de numpy, scipy et pandas non toutes figées ; deux environnements
   Lean 4 de versions différentes sont nécessaires à la vérification stricte.
5. **Ordre des pré-enregistrements** : établi par l'historique git, pas par un service d'horodatage
   externe. L'enregistrement Zenodo 24307467 (version 1) est antérieur à E37–E46 ; ils figurent dans la version 2 (DOI 10.5281/zenodo.24478271, 23 novembre 2026, commit 08708fc) et dans la version 3 (DOI 10.5281/zenodo.24491213, commit b55ae01), qui corrige le statut de relecture.
6. **Audits** : faits par des agents de langage indépendants, sous le même compte, non par des relecteurs
   externes. Le nombre d'erreurs plantées mesure le test automatique, pas la science.
7. **Citations** : vérifiées dans PubMed par des agents ; un DOI qui mène au bon article ne prouve pas que
   le chiffre cité est juste.
8. **Choix après simulation** (déclarés dans chaque pré-enregistrement) : E42 (vagues regroupées),
   E44 (strates regroupées), E46 (niveau de pléiotropie fixé après avoir vu le tableau de puissance).
9. **Fichiers de travail** : aucun fichier n'a été supprimé par `rm` ; des brouillons contenant des
   chemins locaux et un nom de famille restent hors dépôt et ne doivent pas y être copiés.
10. **Contenu tiers** : les pages web et textes PubMed présents dans les transcripts ont leurs propres
    licences et ne doivent pas être redistribués.
