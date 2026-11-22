import numpy as np, matplotlib.pyplot as plt

def rate(age, r=1.0, g=0.088, rho=1.0, lag=5):
    t = np.maximum(age - lag, 0)       # 5 ans entre cellule maligne et décès
    return r * rho * (np.exp(g * t) - 1) / g

age = np.linspace(0, 80, 200)
base = rate(age)
plt.figure(figsize=(8, 3.2))
plt.plot(age, base, "k", label="réglage de base")
plt.plot(age, rate(age, r=2.0), "k--", label="initiation doublée")
plt.plot(age, rate(age, g=0.110), "k:", label="croissance un quart plus rapide")
plt.xlabel("âge (ans)"); plt.ylabel("taux (unité arbitraire)"); plt.legend()
plt.tight_layout(); plt.savefig("fig3.pdf")
print("taux à 70 ans multiplié par:", round(float(rate(70, g=0.110) / rate(70)), 1))
