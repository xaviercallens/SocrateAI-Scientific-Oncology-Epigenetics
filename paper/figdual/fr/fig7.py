import numpy as np, matplotlib.pyplot as plt

def factor(O, E, strength=50):
    """Recalage rétréci : peu de décès, peu de correction."""
    return (O / E) ** (O / (O + strength)) if O > 0 and E > 0 else 1.0

rng = np.random.default_rng(4)
level, without, with_ = 1.0, [], []
for wave in range(10):
    world = 1.04 ** wave               # le monde dérive de 4 % par vague
    E = 400 * level                    # ce que le modèle attend
    O = rng.poisson(400 * world)       # ce que l'on observe
    without.append(O / 400); with_.append(O / E)
    level *= factor(O, E)              # le niveau est recalé pour la suite

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3))
O = np.arange(1, 400)
a.plot(O, [factor(o, o / 2) for o in O], "k")
a.set_xlabel("décès observés (attendu : la moitié)")
a.set_ylabel("facteur appliqué"); a.set_ylim(1, 2.05)
b.plot(without, "k--o", label="sans auto-ajustement")
b.plot(with_, "k-o", label="avec auto-ajustement")
b.axhline(1, color="gray"); b.legend()
b.set_xlabel("vague de données"); b.set_ylabel("observé / attendu")
plt.tight_layout(); plt.savefig("fig7.pdf")
