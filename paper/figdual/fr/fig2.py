import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(1)
b, d = 0.288, 0.200                    # par cellule et par an : divisions, morts
years, clones = 60, 300
N = np.ones(clones, dtype=int)         # chaque clone part d'une cellule
H = [N.copy()]
for _ in range(years):
    N = N + rng.binomial(N, b) - rng.binomial(N, d)   # une année de hasard
    H.append(N.copy())
H = np.array(H).astype(float)
dead = (H[-1] == 0).mean()
print("clones éteints:", round(100 * dead), "%")

H[H == 0] = np.nan                     # un clone éteint n'est plus tracé
plt.figure(figsize=(8, 3.2))
plt.semilogy(H[:, :60], color="gray", lw=0.7)
plt.semilogy(np.exp((b - d) * np.arange(years + 1)), "k--", label="sans hasard : exp(g t)")
plt.xlabel("années"); plt.ylabel("cellules du clone"); plt.legend()
plt.title("300 clones nés d'une cellule (%d %% éteints)" % round(100 * dead))
plt.tight_layout(); plt.savefig("fig2.pdf")
