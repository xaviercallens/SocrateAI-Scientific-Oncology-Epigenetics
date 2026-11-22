import numpy as np, matplotlib.pyplot as plt

g = 0.088                              # croissance du clone, par an
t = np.linspace(0, 70, 200)            # années
N = np.exp(g * t)                      # taille du clone (1 cellule au départ)
print("doublement:", round(np.log(2) / g, 1), "années")

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3))
a.plot(t, N, "k");     a.set_title("échelle ordinaire")
b.semilogy(t, N, "k"); b.set_title("échelle des doublements")
for ax in (a, b):
    ax.set_xlabel("années"); ax.set_ylabel("taille du clone")
plt.tight_layout(); plt.savefig("fig1.pdf")
