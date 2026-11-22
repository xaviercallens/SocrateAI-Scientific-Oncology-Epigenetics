import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(2)
n = 400000
age = rng.uniform(40, 80, n)
exposed = rng.random(n) < 0.3
M = 0.002 * np.exp(0.088 * (age - 40))             # M ne connaît que l'âge
truth = M * np.where(exposed, 1.5, 1.0)            # le monde : un facteur que M ignore
deaths = rng.poisson(truth)
learn = np.arange(n) < n // 2                      # une moitié pour apprendre, l'autre pour lire
read = ~learn

groups = {"non exposés": ~exposed, "exposés": exposed}
alter = {k: deaths[m & learn].sum() / M[m & learn].sum() for k, m in groups.items()}
oeM = [deaths[m & read].sum() / M[m & read].sum() for m in groups.values()]
oeD = [deaths[m & read].sum() / (M[m & read].sum() * alter[k]) for k, m in groups.items()]
print("retouches apprises:", {k: round(v, 2) for k, v in alter.items()})

x = np.arange(2)
plt.figure(figsize=(8, 3))
plt.bar(x - 0.2, oeM, 0.4, color="lightgray", edgecolor="k", label="M seul")
plt.bar(x + 0.2, oeD, 0.4, color="gray", edgecolor="k", label="D = M x retouche")
plt.axhline(1, color="k", ls="--"); plt.xticks(x, list(groups))
plt.ylabel("observé / attendu"); plt.legend(); plt.tight_layout(); plt.savefig("fig6.pdf")
