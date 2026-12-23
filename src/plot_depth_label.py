#!/usr/bin/env python3
"""plot_depth_label.py - Figure 1 of the paper: one tomogram (Butte, Umbra 2024-03-07; centre crop of 512 pixels, 24 patches, 256 looks), three assumed frequencies. Same numbers, same colours; only the depth label changes. Usage: plot_depth_label.py <centre crop .npy> out.png [name_of_sicd is not needed]"""
import os, sys, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tomogram as t
z = np.load(sys.argv[1]); n = len(z); c = z[n//2-256:n//2+256, n//2-256:n//2+256]; N = 256
obs, q = t._patch_observations(c, np.linspace(0, 448, 24).astype(int), 224, 64, N, .8, 1)
cells = np.linspace(0, 12, 481); T = t.tomogram_from_observations(obs, cells * t.DZ_TARGET); T = T / T.max(1, keepdims=True); p = T.mean(0); k = int(np.argmax(p)); pk = cells[k]
print("strongest depth of the mean profile, cells:", round(pk, 2))
plt.rcParams.update({"font.size": 8, "font.family": "DejaVu Sans"})
fig, ax = plt.subplots(1, 3, figsize=(7.2, 3.1), sharey=False)
for a, f in zip(ax, (22000., 1000., 50.)):
    dz = 6000. / f * 650e3 / (2 * 42e3); im = a.imshow(T.T, aspect="auto", extent=[0, 24, 12 * dz, 0], cmap="viridis", vmin=0, vmax=1, interpolation="nearest")
    d = pk * dz; a.axhline(d, color="white", lw=1, ls="--"); lab = f"{d:.0f} m" if d < 10 else f"{round(d, -1 if d < 1000 else -2):,.0f} m"
    a.annotate(lab, (12, d), xytext=(12, d + 3.2 * dz), ha="center", color="white", fontsize=17, fontweight="bold", arrowprops=dict(arrowstyle="->", color="white", lw=1.4)); a.set_title(f"assumed frequency {f:,.0f} Hz", fontsize=8); a.set_xlabel("patch along the line"); print(f, "Hz: cell", round(dz, 2), "m; feature", round(d, 1), "m")
ax[0].set_ylabel("labelled depth (m)"); fig.tight_layout(rect=(0, 0, .90, 1)); cb = fig.colorbar(im, cax=fig.add_axes([.915, .2, .012, .62])); cb.set_label("power / maximum of the patch", fontsize=7); cb.ax.tick_params(labelsize=7)
fig.savefig(sys.argv[2], dpi=300)
