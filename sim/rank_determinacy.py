"""
rank_determinacy.py — pilote du volet B.

Question (fixee comme etape suivante dans la note de direction D1) :
quelle proportion des conclusions de substitution publiees repose sur une
estimation dont l'effectif ne permet pas de distinguer la categorie annoncee
(forte / moderee / faible) de la categorie voisine ?

Methode. On ne recalcule rien. On prend, pour chaque evaluation, l'intervalle
de confiance a 95 % QUE LES AUTEURS EUX-MEMES PUBLIENT, et on regarde s'il
tient entierement dans une seule bande de categorie.

Seuils. Ils ne sont pas harmonises dans la litterature -- c'est deja un
resultat. Convention modale retenue, explicitee par plusieurs des articles du
corpus (Salomone 2025, Li 2023) :
    faible  : R2 < 0,50
    moderee : 0,50 <= R2 < 0,70
    forte   : R2 >= 0,70
Variantes rencontrees : Wainberg 2023 utilise 0,65 comme seuil de "bonne"
substitution ; Chia 2026 exige R2 >= 0,80 AVEC borne inferieure > 0,60 pour sa
bande haute. Une analyse de sensibilite sur ces seuils est faite plus bas.

Corpus. Echantillon de commodite constitue a partir des recherches PubMed de
cette session, NON systematique. C'est un pilote destine a decider si le volet
B merite un protocole complet, pas une revue.
"""

# (etiquette, pathologie/classe, critere, n unites, R2, IC bas, IC haut,
#  categorie annoncee par les auteurs, doi)
ROWS = [
 ("Pala 2025",     "CAM, tous",        "RRO", 26, 0.47, 0.11, 0.83, "moderee",
  "10.1093/jnci/djaf049"),
 ("Pala 2025",     "CAM, tous",        "SSP", 26, 0.79, 0.66, 0.92, "forte",
  "10.1093/jnci/djaf049"),
 ("Pala 2025",     "CAM, sein",        "RRO", 16, 0.77, 0.51, 0.90, "forte",
  "10.1093/jnci/djaf049"),
 ("Li 2023",       "Immuno adjuvante", "SSR 2a/SG 3a", 15, 0.58, 0.25, 0.92,
  "moderee", "10.1093/jnci/djad125"),
 ("Li 2023",       "Immuno adjuvante", "SSR 3a/SG 5a", 15, 0.72, 0.38, 1.00,
  "forte", "10.1093/jnci/djad125"),
 ("Li 2023",       "Immuno adjuvante", "essai SSR/SG", 15, 0.63, 0.33, 0.94,
  "moderee", "10.1093/jnci/djad125"),
 ("Wainberg 2023", "Gastrique/JGO",    "SSE", 16, 0.75, 0.49, 0.95, "forte",
  "10.1158/1078-0432.CCR-22-2920"),
 ("Ren 2026",      "Myelome",          "MRD", 20, 0.71, 0.52, 0.89, "moderee",
  "10.1158/2767-9764.CRC-25-0393"),
 ("Zhu 2026",      "Gastro-oeso.",     "SSP", 87, 0.45, 0.30, 0.61, "moderee",
  "10.1186/s12874-026-02846-9"),
 ("Zhu 2026",      "Gastro-oeso.",     "RRO", 87, 0.21, 0.10, 0.36, "faible",
  "10.1186/s12874-026-02846-9"),
 ("Chia 2026",     "CCR immuno",       "SSP", 0, 0.38, 0.18, 0.59, "faible",
  "10.1093/jnci/djag088"),
 ("Chia 2026",     "CCR immuno",       "RRO", 0, 0.35, 0.12, 0.59, "faible",
  "10.1093/jnci/djag088"),
 ("Conforti 2021", "Sein neoadj.",     "pCR/SSM", 54, 0.14, 0.00, 0.29, "faible",
  "10.1136/bmj-2021-066381"),
 ("Conforti 2021", "Sein neoadj.",     "pCR/SG", 54, 0.08, 0.00, 0.22, "faible",
  "10.1136/bmj-2021-066381"),
 # Martinez : Pearson pondere 0,75 (IC 0,55-0,91) -> R2 par elevation au carre
 ("Martinez 2026", "Rein localise",    "SSM", 15, 0.57, 0.55**2, 0.91**2,
  "forte", "10.1002/cncr.70567"),
]

W_MOD, W_FORT = 0.50, 0.70          # convention modale
BANDS = [("faible", 0.0, W_MOD), ("moderee", W_MOD, W_FORT), ("forte", W_FORT, 1.0)]


def band_of(x, lo=W_MOD, hi=W_FORT):
    return "faible" if x < lo else ("moderee" if x < hi else "forte")


def determined(ci_lo, ci_hi, lo=W_MOD, hi=W_FORT):
    """l'IC tient-il entierement dans une seule bande ?"""
    return band_of(ci_lo, lo, hi) == band_of(ci_hi, lo, hi)


def n_boundaries(ci_lo, ci_hi, lo=W_MOD, hi=W_FORT):
    return sum(1 for b in (lo, hi) if ci_lo < b < ci_hi)


print("=" * 98)
print("PILOTE — DETERMINANCE DE LA CATEGORIE ANNONCEE, SUR IC PUBLIES PAR LES AUTEURS")
print("seuils : faible < 0,50 <= moderee < 0,70 <= forte")
print("=" * 98)
hdr = f"{'etude':15s} {'perimetre':18s} {'critere':14s} {'n':>4s} {'R2':>5s} " \
      f"{'IC 95 %':>14s} {'annonce':>9s} {'verdict':>14s}"
print(hdr)
print("-" * 98)

det = 0
two = 0
for lab, scope, ep, n, r2, lo, hi, claimed, doi in ROWS:
    ok = determined(lo, hi)
    nb = n_boundaries(lo, hi)
    det += ok
    two += (nb == 2)
    verdict = "determinee" if ok else ("INDETERMINEE" if nb == 1 else "INDETERMINEE x2")
    ns = "n.r." if n == 0 else str(n)
    star = "*" if lab.startswith("Martinez") else " "
    print(f"{lab:15s} {scope:18s} {ep:14s} {ns:>4s} {r2:5.2f} "
          f"{lo:5.2f}-{hi:<7.2f}{star} {claimed:>9s} {verdict:>14s}")

N = len(ROWS)
print("-" * 98)
print(f"\n  evaluations examinees                         : {N}")
print(f"  categorie DETERMINEE par l'IC publie          : {det}  ({100*det/N:.0f} %)")
print(f"  categorie INDETERMINEE                        : {N-det}  ({100*(N-det)/N:.0f} %)")
print(f"  IC compatible avec FAIBLE *et* FORTE          : {two}  ({100*two/N:.0f} %)")

# ------------------------------------------------------------------ coherence
print()
print("=" * 98)
print("L'ETIQUETTE ANNONCEE EST-ELLE AU MOINS CELLE DU POINT ESTIME ?")
print("=" * 98)
mismatch = [(lab, scope, ep, r2, claimed, band_of(r2))
            for lab, scope, ep, n, r2, lo, hi, claimed, doi in ROWS
            if band_of(r2) != claimed]
if mismatch:
    for lab, scope, ep, r2, claimed, actual in mismatch:
        print(f"  {lab:15s} {scope:18s} {ep:14s} R2={r2:.2f} "
              f"-> annonce '{claimed}', bande modale '{actual}'")
    print(f"\n  {len(mismatch)} desaccord(s) sur {N} : l'etiquette verbale ne suit pas")
    print("  une convention commune. Les seuils eux-memes ne sont pas harmonises.")
else:
    print("  aucun desaccord")

# ------------------------------------------------------- sensibilite au seuil
print()
print("=" * 98)
print("SENSIBILITE AUX SEUILS (les articles n'en utilisent pas les memes)")
print("=" * 98)
for name, lo, hi in (("modale        (0,50 / 0,70)", 0.50, 0.70),
                     ("Wainberg 2023 (0,50 / 0,65)", 0.50, 0.65),
                     ("Chia 2026     (0,50 / 0,80)", 0.50, 0.80)):
    d = sum(determined(a, b, lo, hi) for *_, a, b, _c, _d in
            [(r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8]) for r in ROWS])
    print(f"  {name} -> determinees : {d}/{N}  ({100*d/N:.0f} %)")

print()
print("=" * 98)
print("REGROUPEMENT PAR ARTICLE (les lignes ne sont pas independantes)")
print("=" * 98)
papers = {}
for lab, scope, ep, n, r2, lo, hi, claimed, doi in ROWS:
    papers.setdefault(doi, []).append(determined(lo, hi))
n_pap = len(papers)
pap_any_indet = sum(1 for v in papers.values() if not all(v))
pap_all_indet = sum(1 for v in papers.values() if not any(v))
print(f"  articles distincts                             : {n_pap}")
print(f"  articles avec >= 1 conclusion indeterminee     : {pap_any_indet}"
      f"  ({100*pap_any_indet/n_pap:.0f} %)")
print(f"  articles dont TOUTES les conclusions le sont   : {pap_all_indet}"
      f"  ({100*pap_all_indet/n_pap:.0f} %)")

print()
print("=" * 98)
print("BIAIS DE SELECTION DU CORPUS")
print("=" * 98)
print("""  Le corpus ne retient que les evaluations qui PUBLIENT un intervalle de
  confiance. Celles qui n'en publient pas -- la majorite, d'apres ce que nous
  avons vu, dont les sept strates de Leone 2025 -- ne peuvent pas etre testees
  du tout. Publier un IC est plutot une marque de rigueur : le corpus est donc
  vraisemblablement biaise vers les MEILLEURES pratiques, et la proportion
  d'indetermination ci-dessus est probablement une borne basse.

  * Martinez 2026 ne publie pas d'IC sur R2 mais sur la correlation de Pearson
    ponderee (0,55-0,91) ; l'IC sur R2 est obtenu par elevation au carre des
    bornes. C'est notre transformation, pas la leur.""")

print()
print("=" * 98)
print("LECTURE")
print("=" * 98)
print(f"""
  Sur {N} evaluations publiees disposant d'un intervalle de confiance, {N-det}
  annoncent une categorie que leur propre intervalle ne distingue pas de la
  categorie voisine, et {two} sont compatibles a la fois avec une substitution
  faible et une substitution forte.

  Les deux seules evaluations nettement determinees sont celles de Conforti
  2021, qui repose sur 54 essais et 32 611 patientes, et celle de Zhu 2026 sur
  le taux de reponse (87 essais). Le critere n'est donc pas trivialement
  toujours negatif : il se satisfait quand l'effectif suffit.
""")
