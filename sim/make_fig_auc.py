import json, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"serif","font.size":9,"axes.linewidth":0.6,
                     "axes.spines.top":False,"axes.spines.right":False})
INK,ACC,BLU,GRY = "#1a1a1a","#8c2d19","#2a4d69","#9a9a9a"
d6 = json.load(open("d6_auc.json"))
d5 = json.load(open("d5_spectral_template.json"))
KEYS=[r["stat"] for r in d6]
LAB={"fr":{"H1_gap":"H1 (ATD)","H1_total":"H1 total (ATD)","PC2_var":"var CP1-2",
           "spectral_degeneracy":"degenerescence spectrale","angular_entropy":"entropie ang.",
           "hollowness":"creux central"},
     "en":{"H1_gap":"H1 (TDA)","H1_total":"H1 total (TDA)","PC2_var":"PC1-2 var",
           "spectral_degeneracy":"spectral degeneracy","angular_entropy":"ang. entropy",
           "hollowness":"hollowness"}}
T={"fr":{"a":"(a) plan initial : test contre un nul de bruit","b":"(b) plan corrige : separation cycle / gradient",
         "xa":"indice de specificite (artefact)","xb":"pouvoir discriminant  |AUC - 0,5|"},
   "en":{"a":"(a) original design: test against a noise null","b":"(b) corrected design: cycle vs gradient separation",
         "xa":"specificity index (artefact)","xb":"discriminating power  |AUC - 0.5|"}}
for lang in ("fr","en"):
    fig,axes=plt.subplots(1,2,figsize=(7.4,2.7),sharey=True)
    spec=[d5[3]["power"][k]-d5[1]["power"][k] for k in KEYS]
    disc=[r["discrimination"] for r in d6]
    topo=[r["topo"] for r in d6]
    for ax,vals,title,xlab,xmax in [(axes[0],spec,T[lang]["a"],T[lang]["xa"],1.15),
                                    (axes[1],disc,T[lang]["b"],T[lang]["xb"],0.63)]:
        cols=[ACC if t else BLU for t in topo]
        bars=ax.barh(np.arange(len(KEYS)),vals,color=cols,edgecolor="white",linewidth=0.5)
        for b,t in zip(bars,topo): b.set_alpha(1.0 if t else 0.45)
        for i,v in enumerate(vals):
            ax.text(v+0.015,i,(f"{v:.2f}".replace(".",",") if lang=="fr" else f"{v:.2f}"),
                    va="center",fontsize=6.4)
        ax.axvline(0,color=INK,lw=0.7); ax.set_xlim(-0.04,xmax)
        ax.set_xlabel(xlab,fontsize=7.5); ax.set_title(title,fontsize=8.5,loc="left")
    axes[0].set_yticks(np.arange(len(KEYS)))
    axes[0].set_yticklabels([LAB[lang][k] for k in KEYS],fontsize=7)
    axes[0].invert_yaxis()
    fig.tight_layout(); fig.savefig(f"fig_auc_{lang}.pdf",bbox_inches="tight"); plt.close(fig)
    print(f"fig_auc_{lang}.pdf")
