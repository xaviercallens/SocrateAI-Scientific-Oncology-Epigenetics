import numpy as np, matplotlib.pyplot as plt

g, ages = 0.088, np.arange(0, 81)

def rate(start, stop, more=0.25):
    """Taux à chaque âge si les clones grandissent plus vite entre deux âges."""
    gt = np.where((ages >= start) & (ages < stop), g * (1 + more), g)
    G = np.concatenate([[0.0], np.cumsum(gt)])[:-1]       # croissance cumulée
    return np.array([np.exp(G[a] - G[:a + 1]).sum() for a in ages])

never, former, current = rate(0, 0), rate(18, 40), rate(18, 81)
plt.figure(figsize=(8, 3.2))
plt.plot(ages, never, "k", label="n'a jamais fumé")
plt.plot(ages, former, "k--", label="a fumé de 18 à 40 ans")
plt.plot(ages, current, "k:", label="fume depuis ses 18 ans")
plt.axvspan(18, 40, color="gray", alpha=0.15)
plt.xlim(30, 80); plt.xlabel("âge (ans)"); plt.ylabel("taux (unité arbitraire)"); plt.legend()
plt.tight_layout(); plt.savefig("fig4.pdf")
f, c = former[65] / never[65], current[65] / never[65]
print("à 65 ans, fois jamais fumé:", round(f, 2), round(c, 2))
