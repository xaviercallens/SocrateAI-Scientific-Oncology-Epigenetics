"""
determinacy_study.py — analyse du protocole protocol/PREREG-determinacy.md.

Ecrit AVANT que les donnees n'existent, et commite separement, de sorte que
l'ordre protocole -> script -> donnees -> resultat soit verifiable dans
l'historique git plutot qu'affirme dans le texte.

Entree : data/determinacy_rows.psv, pipe-delimited, en-tete obligatoire,
colonnes exactement :

  pmid|doi|label|scope|surrogate|true_endpoint|n_units|statistic_type|
  estimate|ci_low|ci_high|verbal_label|author_threshold|is_headline|derived

  statistic_type : "R2" ou "r"
  derived        : "yes" si l'IC sur R2 est obtenu par nous (elevation au
                   carre d'un IC sur r), "no" si l'IC est publie sur R2

Usage : python3 -I determinacy_study.py [chemin]
"""
import sys
import os

DEFAULT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "data", "determinacy_rows.psv")

# bandes de categorie -- convention modale et variantes rencontrees
THRESHOLDS = [
    ("modale        (0,50 / 0,70)", 0.50, 0.70),
    ("Wainberg 2023 (0,50 / 0,65)", 0.50, 0.65),
    ("Chia 2026     (0,50 / 0,80)", 0.50, 0.80),
]
PRIMARY = THRESHOLDS[0]

# regle de decision PRE-ENREGISTREE (protocol/PREREG-determinacy.md, sec. 7)
PILOT_D = 0.20
DEC_LOW, DEC_HIGH = 0.05, 0.35


def band(x, lo, hi):
    return "faible" if x < lo else ("moderee" if x < hi else "forte")


def to_r2_ci(stat_type, est, lo, hi):
    """ramene estimation et IC sur l'echelle R2 ; signale la derivation"""
    if stat_type == "R2":
        return est, lo, hi, False
    # statistique de correlation : R2 = r^2
    if lo <= 0.0 <= hi:
        return est ** 2, 0.0, max(abs(lo), abs(hi)) ** 2, True
    a, b = sorted((lo ** 2, hi ** 2))
    return est ** 2, a, b, True


def determinate(lo, hi, t_lo, t_hi):
    return band(lo, t_lo, t_hi) == band(hi, t_lo, t_hi)


def spans_both(lo, hi, t_lo, t_hi):
    return band(lo, t_lo, t_hi) == "faible" and band(hi, t_lo, t_hi) == "forte"


def load(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        header = f.readline().rstrip("\n").split("|")
        for ln in f:
            ln = ln.rstrip("\n")
            if not ln.strip() or ln.lstrip().startswith("#"):
                continue
            parts = ln.split("|")
            if len(parts) != len(header):
                raise SystemExit(f"ligne malformee ({len(parts)} champs) : {ln[:90]}")
            rows.append(dict(zip(header, parts)))
    return rows


def analyse(rows, label, t):
    name, t_lo, t_hi = t
    n = len(rows)
    if n == 0:
        print(f"  {label:34s} : aucun enregistrement")
        return None
    det = both = 0
    for r in rows:
        det += determinate(r["_lo"], r["_hi"], t_lo, t_hi)
        both += spans_both(r["_lo"], r["_hi"], t_lo, t_hi)
    d = det / n
    print(f"  {label:34s} : n={n:3d}  determinees {det:3d} ({100*d:4.0f} %)"
          f"   faible ET forte {both:3d} ({100*both/n:4.0f} %)")
    return d


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
    if not os.path.exists(path):
        raise SystemExit(f"donnees absentes : {path}\n"
                         "Ce script est commite avant les donnees, par construction.")
    rows = load(path)

    for r in rows:
        est, lo, hi, derived = to_r2_ci(
            r["statistic_type"].strip(),
            float(r["estimate"]), float(r["ci_low"]), float(r["ci_high"]))
        r["_est"], r["_lo"], r["_hi"] = est, lo, hi
        r["_derived"] = derived or r.get("derived", "no").strip().lower() == "yes"

    head = [r for r in rows if r["is_headline"].strip().upper() == "YES"]
    papers = sorted({r["pmid"] for r in rows})

    print("=" * 84)
    print("ETUDE DE DETERMINANCE — analyse pre-enregistree")
    print("=" * 84)
    print(f"  evaluations extraites : {len(rows)}")
    print(f"  articles distincts    : {len(papers)}")
    print(f"  lignes d'en-tete (une par article, analyse PRIMAIRE) : {len(head)}")
    print(f"  IC derives par nous (r -> R2) : {sum(1 for r in rows if r['_derived'])}")

    print()
    print("ANALYSE PRIMAIRE — une evaluation par article (seuils modaux)")
    print("-" * 84)
    d_primary = analyse(head, "primaire, toutes lignes d'en-tete", PRIMARY)

    nd = [r for r in head if not r["_derived"]]
    print()
    print("  sensibilite : IC derives retires")
    print("-" * 84)
    analyse(nd, "primaire, IC publies seulement", PRIMARY)

    print()
    print("ANALYSE SECONDAIRE — toutes les evaluations")
    print("-" * 84)
    analyse(rows, "secondaire, toutes lignes", PRIMARY)

    print()
    print("SENSIBILITE AUX SEUILS (analyse primaire)")
    print("-" * 84)
    for t in THRESHOLDS:
        analyse(head, t[0], t)

    # regroupement par article sur l'analyse secondaire
    print()
    print("REGROUPEMENT PAR ARTICLE (analyse secondaire)")
    print("-" * 84)
    by = {}
    for r in rows:
        by.setdefault(r["pmid"], []).append(
            determinate(r["_lo"], r["_hi"], PRIMARY[1], PRIMARY[2]))
    any_ind = sum(1 for v in by.values() if not all(v))
    all_ind = sum(1 for v in by.values() if not any(v))
    print(f"  articles avec >= 1 conclusion indeterminee : {any_ind}/{len(by)}"
          f"  ({100*any_ind/len(by):.0f} %)")
    print(f"  articles sans aucune determinee            : {all_ind}/{len(by)}"
          f"  ({100*all_ind/len(by):.0f} %)")

    # verdict pre-enregistre
    print()
    print("=" * 84)
    print("REGLE DE DECISION PRE-ENREGISTREE (protocole, sec. 7)")
    print("=" * 84)
    print(f"  pilote      d = {100*PILOT_D:.0f} %")
    print(f"  cette etude d = {100*d_primary:.0f} %  (analyse primaire)")
    print()
    if d_primary > DEC_HIGH:
        print("  VERDICT : d > 35 %  ->  LE PILOTE SURESTIMAIT LE PROBLEME.")
        print("  A publier : que l'echantillon de commodite etait biaise, et de combien.")
    elif d_primary < DEC_LOW:
        print("  VERDICT : d < 5 %  ->  le pilote SOUS-estimait le probleme.")
        print("  A publier : le resultat, et que notre recrutement etait conservateur.")
    else:
        print("  VERDICT : 5 % <= d <= 35 %  ->  PILOTE CORROBORE.")
        print("  A publier : le resultat, avec la limite mono-base explicitee.")
    print()
    print("  Rappel : une seule base interrogee. Ce n'est pas une revue systematique.")


if __name__ == "__main__":
    main()
