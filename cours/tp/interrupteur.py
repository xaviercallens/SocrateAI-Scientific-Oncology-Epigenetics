#!/usr/bin/env python3
"""TP du module 4 : un interrupteur epigenetique jouet.

Modele invente pour le cours (ce n'est ni un modele publie ni un resultat) :
    dm/dt = a * m^2 * (1 - m) - b * m
m = proportion de nucleosomes marques ; a = force de l'enzyme qui ecrit ;
b = vitesse de perte des marques. Bibliotheque standard seulement.

    python3 interrupteur.py
"""
import random
from fractions import Fraction

A, B = 16.0, 3.0


def vitesse(m, a=A, b=B):
    return a * m * m * (1 - m) - b * m


def trajectoire(m0, a=A, b=B, t_fin=10.0, dt=0.001):
    """Methode d'Euler : on avance par petits pas de temps."""
    m = m0
    for _ in range(int(t_fin / dt)):
        m += dt * vitesse(m, a, b)
    return m


def partie_1():
    print("1. Etats stationnaires, en fractions exactes (a = 16, b = 3)")
    for m in (Fraction(0), Fraction(1, 4), Fraction(3, 4)):
        v = 16 * m * m * (1 - m) - 3 * m
        print(f"   m = {str(m):>3}   vitesse = {v}")


def partie_2():
    print("\n2. Ou va le systeme selon son point de depart ?")
    print("   depart   arrivee")
    for m0 in (0.05, 0.20, 0.24, 0.26, 0.30, 0.60, 0.95):
        print(f"   {m0:5.2f}    {trajectoire(m0):6.3f}")
    print("   Le seuil est a 0.25 : en dessous on s'eteint, au-dessus on s'allume.")


def partie_3():
    print("\n3. On affaiblit l'enzyme qui ecrit (a diminue), depart a 0.75")
    print("      a    arrivee")
    for a in (16, 14, 13, 12.5, 12.1, 11.9, 11, 8):
        print(f"   {a:5.1f}   {trajectoire(0.75, a=a, t_fin=400.0, dt=0.01):6.3f}")
    print("   En dessous de a = 12, l'etat allume n'existe plus.")


def gillespie(n, t_fin, rng, a=A, b=B):
    """Version aleatoire : n nucleosomes, chacun marque ou non."""
    k, t = round(0.75 * n), 0.0
    while t < t_fin and k > 0:
        gain = (n - k) * a * (k / n) ** 2
        perte = k * b
        total = gain + perte
        t += rng.expovariate(total)
        if rng.random() * total < gain:
            k += 1
        else:
            k -= 1
    return k / n


def partie_4():
    print("\n4. Avec du hasard : 200 cellules par taille, depart allume, duree 50")
    print("   nucleosomes   encore allumees")
    rng = random.Random(2026)
    for n in (10, 20, 40, 80):
        restees = sum(gillespie(n, 50.0, rng) > 0.25 for _ in range(200))
        print(f"   {n:11d}   {restees:3d} / 200")
    print("   Plus le domaine est petit, plus le hasard fait perdre la memoire.")


if __name__ == "__main__":
    partie_1()
    partie_2()
    partie_3()
    partie_4()
