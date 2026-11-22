import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(1)
b, d = 0.288, 0.200                    # per cell and per year: divisions, deaths
years, clones = 60, 300
N = np.ones(clones, dtype=int)         # each clone starts from one cell
H = [N.copy()]
for _ in range(years):
    N = N + rng.binomial(N, b) - rng.binomial(N, d)   # one year of chance
    H.append(N.copy())
H = np.array(H).astype(float)
dead = (H[-1] == 0).mean()
print("clones died out:", round(100 * dead), "%")

H[H == 0] = np.nan                     # a clone that died out is no longer drawn
plt.figure(figsize=(8, 3.2))
plt.semilogy(H[:, :60], color="gray", lw=0.7)
plt.semilogy(np.exp((b - d) * np.arange(years + 1)), "k--", label="without chance: exp(g t)")
plt.xlabel("years"); plt.ylabel("cells in the clone"); plt.legend()
plt.title("300 clones born from one cell (%d %% died out)" % round(100 * dead))
plt.tight_layout(); plt.savefig("fig2.pdf")
