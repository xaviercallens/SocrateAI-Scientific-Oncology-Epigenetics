import numpy as np, matplotlib.pyplot as plt

g, ages = 0.088, np.arange(0, 81)

def rate(start, stop, more=0.25):
    """Rate at each age if clones grow faster between two ages."""
    gt = np.where((ages >= start) & (ages < stop), g * (1 + more), g)
    G = np.concatenate([[0.0], np.cumsum(gt)])[:-1]       # cumulative growth
    return np.array([np.exp(G[a] - G[:a + 1]).sum() for a in ages])

never, former, current = rate(0, 0), rate(18, 40), rate(18, 81)
plt.figure(figsize=(8, 3.2))
plt.plot(ages, never, "k", label="never smoked")
plt.plot(ages, former, "k--", label="smoked from 18 to 40")
plt.plot(ages, current, "k:", label="smoking since 18")
plt.axvspan(18, 40, color="gray", alpha=0.15)
plt.xlim(30, 80); plt.xlabel("age (years)"); plt.ylabel("rate (arbitrary unit)"); plt.legend()
plt.tight_layout(); plt.savefig("fig4.pdf")
f, c = former[65] / never[65], current[65] / never[65]
print("at 65, times never smoked:", round(f, 2), round(c, 2))
