import numpy as np, matplotlib.pyplot as plt

def factor(O, E, strength=50):
    """Shrunk recalibration: few deaths, little correction."""
    return (O / E) ** (O / (O + strength)) if O > 0 and E > 0 else 1.0

rng = np.random.default_rng(4)
level, without, with_ = 1.0, [], []
for wave in range(10):
    world = 1.04 ** wave               # the world drifts by 4% per wave
    E = 400 * level                    # what the model expects
    O = rng.poisson(400 * world)       # what is observed
    without.append(O / 400); with_.append(O / E)
    level *= factor(O, E)              # the level is reset for what follows

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3))
O = np.arange(1, 400)
a.plot(O, [factor(o, o / 2) for o in O], "k")
a.set_xlabel("deaths observed (expected: half as many)")
a.set_ylabel("factor applied"); a.set_ylim(1, 2.05)
b.plot(without, "k--o", label="without self-adjustment")
b.plot(with_, "k-o", label="with self-adjustment")
b.axhline(1, color="gray"); b.legend()
b.set_xlabel("wave of data"); b.set_ylabel("observed / expected")
plt.tight_layout(); plt.savefig("fig7.pdf")
