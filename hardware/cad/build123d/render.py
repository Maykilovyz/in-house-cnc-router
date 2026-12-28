import sys, struct, numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); import cnc
from build123d import Compound
maq,_ = cnc.montar()
fig = plt.figure(figsize=(16,9)); ax = fig.add_subplot(projection="3d", computed_zorder=False)
for g in [g for g in maq.children if g.label!="mesa"]:
    v,f = Compound(children=list(g.children)).tessellate(2, 0.5)
    v = np.array([[p.X,p.Y,p.Z] for p in v]); tri = v[np.array(f)]
    c = tuple(g.color)[:3]
    ax.add_collection3d(Poly3DCollection(tri, facecolor=c, edgecolor=(0,0,0,0.15), linewidth=0.1))
ax.set_xlim(0,2300); ax.set_ylim(0,6100); ax.set_zlim(0,1300)
ax.set_box_aspect((2300,6100,1300)); ax.view_init(28,-50); ax.set_axis_off()
plt.savefig(str(Path(__file__).parent / "vista-3d.png"), dpi=110, bbox_inches="tight")
