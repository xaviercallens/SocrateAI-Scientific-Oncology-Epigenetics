"""Writes the seven small teaching programs of the chapter "The dual model, step by step" in French and
in English (fr/, en/), runs them, and writes the LaTeX listings (listings_fr.tex, listings_en.tex).

Each program is self-contained (numpy and matplotlib only) and draws one figure. They are toys for
understanding: simplified formulas and simulated people, not the programme's analyses.

    python3 paper/figdual/make.py
"""
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent

P = {}

P["fig1"] = '''import numpy as np, matplotlib.pyplot as plt

g = 0.088                              # @c_g@
t = np.linspace(0, 70, 200)            # @c_years@
N = np.exp(g * t)                      # @c_size@
print("@doubling@:", round(np.log(2) / g, 1), "@years@")

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3))
a.plot(t, N, "k");     a.set_title("@ordinary@")
b.semilogy(t, N, "k"); b.set_title("@logscale@")
for ax in (a, b):
    ax.set_xlabel("@years@"); ax.set_ylabel("@size@")
plt.tight_layout(); plt.savefig("fig1.pdf")
'''

P["fig2"] = '''import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(1)
b, d = 0.288, 0.200                    # @c_bd@
years, clones = 60, 300
N = np.ones(clones, dtype=int)         # @c_one@
H = [N.copy()]
for _ in range(years):
    N = N + rng.binomial(N, b) - rng.binomial(N, d)   # @c_step@
    H.append(N.copy())
H = np.array(H).astype(float)
dead = (H[-1] == 0).mean()
print("@extinct@:", round(100 * dead), "%")

H[H == 0] = np.nan                     # @c_nan@
plt.figure(figsize=(8, 3.2))
plt.semilogy(H[:, :60], color="gray", lw=0.7)
plt.semilogy(np.exp((b - d) * np.arange(years + 1)), "k--", label="@nochance@")
plt.xlabel("@years@"); plt.ylabel("@cells@"); plt.legend()
plt.title("@t2@ (%d %% @t2b@)" % round(100 * dead))
plt.tight_layout(); plt.savefig("fig2.pdf")
'''

P["fig3"] = '''import numpy as np, matplotlib.pyplot as plt

def rate(age, r=1.0, g=0.088, rho=1.0, lag=5):
    t = np.maximum(age - lag, 0)       # @c_lag@
    return r * rho * (np.exp(g * t) - 1) / g

age = np.linspace(0, 80, 200)
base = rate(age)
plt.figure(figsize=(8, 3.2))
plt.plot(age, base, "k", label="@base@")
plt.plot(age, rate(age, r=2.0), "k--", label="@r2@")
plt.plot(age, rate(age, g=0.110), "k:", label="@g125@")
plt.xlabel("@age@"); plt.ylabel("@rate@"); plt.legend()
plt.tight_layout(); plt.savefig("fig3.pdf")
print("@at70@:", round(float(rate(70, g=0.110) / rate(70)), 1))
'''

P["fig4"] = '''import numpy as np, matplotlib.pyplot as plt

g, ages = 0.088, np.arange(0, 81)

def rate(start, stop, more=0.25):
    """@doc4@"""
    gt = np.where((ages >= start) & (ages < stop), g * (1 + more), g)
    G = np.concatenate([[0.0], np.cumsum(gt)])[:-1]       # @c_cum@
    return np.array([np.exp(G[a] - G[:a + 1]).sum() for a in ages])

never, former, current = rate(0, 0), rate(18, 40), rate(18, 81)
plt.figure(figsize=(8, 3.2))
plt.plot(ages, never, "k", label="@never@")
plt.plot(ages, former, "k--", label="@former@")
plt.plot(ages, current, "k:", label="@current@")
plt.axvspan(18, 40, color="gray", alpha=0.15)
plt.xlim(30, 80); plt.xlabel("@age@"); plt.ylabel("@rate@"); plt.legend()
plt.tight_layout(); plt.savefig("fig4.pdf")
f, c = former[65] / never[65], current[65] / never[65]
print("@at65@:", round(f, 2), round(c, 2))
'''

P["fig5"] = '''import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(3)
expected, observed = 497, 466
worlds = rng.poisson(expected, 20000)  # @c_worlds@
print("@usual@:", round(worlds.std(), 1), " sqrt:", round(expected ** 0.5, 1))
print("@share@:", round(100 * (worlds <= observed).mean(), 1), "%")

plt.figure(figsize=(8, 3))
plt.hist(worlds, bins=range(420, 580, 4), color="lightgray", edgecolor="gray")
plt.axvline(expected, color="k", ls="--", label="@lexp@")
plt.axvline(observed, color="k", label="@lobs@")
plt.xlabel("@deaths@"); plt.ylabel("@nworlds@"); plt.legend()
plt.tight_layout(); plt.savefig("fig5.pdf")
'''

P["fig6"] = '''import numpy as np, matplotlib.pyplot as plt

rng = np.random.default_rng(2)
n = 400000
age = rng.uniform(40, 80, n)
exposed = rng.random(n) < 0.3
M = 0.002 * np.exp(0.088 * (age - 40))             # @c_M@
truth = M * np.where(exposed, 1.5, 1.0)            # @c_truth@
deaths = rng.poisson(truth)
learn = np.arange(n) < n // 2                      # @c_learn@
read = ~learn

groups = {"@unexp@": ~exposed, "@exp@": exposed}
alter = {k: deaths[m & learn].sum() / M[m & learn].sum() for k, m in groups.items()}
oeM = [deaths[m & read].sum() / M[m & read].sum() for m in groups.values()]
oeD = [deaths[m & read].sum() / (M[m & read].sum() * alter[k]) for k, m in groups.items()]
print("@alts@:", {k: round(v, 2) for k, v in alter.items()})

x = np.arange(2)
plt.figure(figsize=(8, 3))
plt.bar(x - 0.2, oeM, 0.4, color="lightgray", edgecolor="k", label="@lM@")
plt.bar(x + 0.2, oeD, 0.4, color="gray", edgecolor="k", label="@lD@")
plt.axhline(1, color="k", ls="--"); plt.xticks(x, list(groups))
plt.ylabel("@oe@"); plt.legend(); plt.tight_layout(); plt.savefig("fig6.pdf")
'''

P["fig7"] = '''import numpy as np, matplotlib.pyplot as plt

def factor(O, E, strength=50):
    """@doc7@"""
    return (O / E) ** (O / (O + strength)) if O > 0 and E > 0 else 1.0

rng = np.random.default_rng(4)
level, without, with_ = 1.0, [], []
for wave in range(10):
    world = 1.04 ** wave               # @c_drift@
    E = 400 * level                    # @c_E@
    O = rng.poisson(400 * world)       # @c_O@
    without.append(O / 400); with_.append(O / E)
    level *= factor(O, E)              # @c_adj@

fig, (a, b) = plt.subplots(1, 2, figsize=(8, 3))
O = np.arange(1, 400)
a.plot(O, [factor(o, o / 2) for o in O], "k")
a.set_xlabel("@xO@")
a.set_ylabel("@yF@"); a.set_ylim(1, 2.05)
b.plot(without, "k--o", label="@lwo@")
b.plot(with_, "k-o", label="@lw@")
b.axhline(1, color="gray"); b.legend()
b.set_xlabel("@wave@"); b.set_ylabel("@oe@")
plt.tight_layout(); plt.savefig("fig7.pdf")
'''

T = {
 "fr": dict(
  c_g="croissance du clone, par an", c_years="années", c_size="taille du clone (1 cellule au départ)",
  doubling="doublement", years="années", ordinary="échelle ordinaire", logscale="échelle des doublements",
  size="taille du clone",
  c_bd="par cellule et par an : divisions, morts", c_one="chaque clone part d'une cellule",
  c_step="une année de hasard", extinct="clones éteints", c_nan="un clone éteint n'est plus tracé",
  nochance="sans hasard : exp(g t)", cells="cellules du clone", t2="300 clones nés d'une cellule",
  t2b="éteints",
  c_lag="5 ans entre cellule maligne et décès", base="réglage de base", r2="initiation doublée",
  g125="croissance un quart plus rapide", age="âge (ans)", rate="taux (unité arbitraire)",
  at70="taux à 70 ans multiplié par",
  doc4="Taux à chaque âge si les clones grandissent plus vite entre deux âges.",
  c_cum="croissance cumulée", never="n'a jamais fumé", former="a fumé de 18 à 40 ans",
  current="fume depuis ses 18 ans", at65="à 65 ans, fois jamais fumé",
  c_worlds="20 000 mondes où le modèle a raison", usual="écart habituel",
  share="mondes avec 466 décès ou moins", lexp="attendu : 497", lobs="observé : 466",
  deaths="nombre de décès", nworlds="nombre de mondes",
  c_M="M ne connaît que l'âge", c_truth="le monde : un facteur que M ignore",
  c_learn="une moitié pour apprendre, l'autre pour lire", unexp="non exposés", exp="exposés",
  alts="retouches apprises", lM="M seul", lD="D = M x retouche", oe="observé / attendu",
  doc7="Recalage rétréci : peu de décès, peu de correction.",
  c_drift="le monde dérive de 4 % par vague", c_E="ce que le modèle attend",
  c_O="ce que l'on observe", c_adj="le niveau est recalé pour la suite",
  xO="décès observés (attendu : la moitié)", yF="facteur appliqué", lwo="sans auto-ajustement",
  lw="avec auto-ajustement", wave="vague de données"),
 "en": dict(
  c_g="growth of the clone, per year", c_years="years", c_size="size of the clone (1 cell at the start)",
  doubling="doubling", years="years", ordinary="ordinary scale", logscale="scale of doublings",
  size="size of the clone",
  c_bd="per cell and per year: divisions, deaths", c_one="each clone starts from one cell",
  c_step="one year of chance", extinct="clones died out", c_nan="a clone that died out is no longer drawn",
  nochance="without chance: exp(g t)", cells="cells in the clone", t2="300 clones born from one cell",
  t2b="died out",
  c_lag="5 years between malignant cell and death", base="base setting", r2="initiation doubled",
  g125="growth a quarter faster", age="age (years)", rate="rate (arbitrary unit)",
  at70="rate at 70 multiplied by",
  doc4="Rate at each age if clones grow faster between two ages.",
  c_cum="cumulative growth", never="never smoked", former="smoked from 18 to 40",
  current="smoking since 18", at65="at 65, times never smoked",
  c_worlds="20,000 worlds in which the model is right", usual="usual deviation",
  share="worlds with 466 deaths or fewer", lexp="expected: 497", lobs="observed: 466",
  deaths="number of deaths", nworlds="number of worlds",
  c_M="M knows age only", c_truth="the world: a factor that M ignores",
  c_learn="one half to learn, the other to read", unexp="unexposed", exp="exposed",
  alts="alterations learnt", lM="M alone", lD="D = M x alteration", oe="observed / expected",
  doc7="Shrunk recalibration: few deaths, little correction.",
  c_drift="the world drifts by 4% per wave", c_E="what the model expects",
  c_O="what is observed", c_adj="the level is reset for what follows",
  xO="deaths observed (expected: half as many)", yF="factor applied", lwo="without self-adjustment",
  lw="with self-adjustment", wave="wave of data"),
}


def main() -> int:
    for lang, words in T.items():
        d = HERE / lang
        d.mkdir(exist_ok=True)
        tex = []
        for name, src in P.items():
            for k, v in words.items():
                src = src.replace("@" + k + "@", v)
            assert "@" not in src, (name, src[src.index("@"):][:30])
            assert max(len(line) for line in src.split("\n")) <= 98, (name, max(src.split("\n"), key=len))
            (d / (name + ".py")).write_text(src)
            r = subprocess.run([sys.executable, "-P", name + ".py"], cwd=d, capture_output=True, text=True,
                               env={"MPLBACKEND": "Agg", "PATH": "/usr/bin:/bin", "HOME": str(pathlib.Path.home())})
            if r.returncode:
                print(r.stderr)
                return 1
            (d / (name + ".out")).write_text(r.stdout)
            print(lang, name, "|", r.stdout.strip().replace("\n", " | "))
            tex.append("\\newcommand{\\code%s}{%%\n{\\footnotesize\n\\begin{verbatim}\n%s\\end{verbatim}}}\n" % (name[-1], src))
        (HERE / ("listings_" + lang + ".txt")).write_text("\n".join(tex))
    return 0


if __name__ == "__main__":
    sys.exit(main())
