import numpy as np, matplotlib.pyplot as plt

g = 0.088                              # growth of the clone, per year
t = np.linspace(0, 70, 200)            # years
N = np.exp(g * t)                      # size of the clone (1 cell at the start)
print("doubling:", round(np.log(2) / g, 1), "years")

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3))
a.plot(t, N, "k");     a.set_title("ordinary scale")
b.semilogy(t, N, "k"); b.set_title("scale of doublings")
for ax in (a, b):
    ax.set_xlabel("years"); ax.set_ylabel("size of the clone")
plt.tight_layout(); plt.savefig("fig1.pdf")
