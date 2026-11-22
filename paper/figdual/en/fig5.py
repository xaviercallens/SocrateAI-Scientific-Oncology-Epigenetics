import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(3)
expected, observed = 497, 466
worlds = rng.poisson(expected, 20000)  # 20,000 worlds in which the model is right
print("usual deviation:", round(worlds.std(), 1), " sqrt:", round(expected ** 0.5, 1))
print("worlds with 466 deaths or fewer:", round(100 * (worlds <= observed).mean(), 1), "%")

plt.figure(figsize=(8, 3))
plt.hist(worlds, bins=range(420, 580, 4), color="lightgray", edgecolor="gray")
plt.axvline(expected, color="k", ls="--", label="expected: 497")
plt.axvline(observed, color="k", label="observed: 466")
plt.xlabel("number of deaths"); plt.ylabel("number of worlds"); plt.legend()
plt.tight_layout(); plt.savefig("fig5.pdf")
