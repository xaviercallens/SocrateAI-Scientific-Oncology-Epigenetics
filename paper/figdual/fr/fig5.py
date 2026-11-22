import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(3)
expected, observed = 497, 466
worlds = rng.poisson(expected, 20000)  # 20 000 mondes où le modèle a raison
print("écart habituel:", round(worlds.std(), 1), " sqrt:", round(expected ** 0.5, 1))
print("mondes avec 466 décès ou moins:", round(100 * (worlds <= observed).mean(), 1), "%")

plt.figure(figsize=(8, 3))
plt.hist(worlds, bins=range(420, 580, 4), color="lightgray", edgecolor="gray")
plt.axvline(expected, color="k", ls="--", label="attendu : 497")
plt.axvline(observed, color="k", label="observé : 466")
plt.xlabel("nombre de décès"); plt.ylabel("nombre de mondes"); plt.legend()
plt.tight_layout(); plt.savefig("fig5.pdf")
