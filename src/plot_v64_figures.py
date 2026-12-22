#!/usr/bin/env python3
"""plot_v64_figures.py - Figures 2 and 3 of paper v6.4 from runs/test_T_*, test_S_* and test_U999_*.json (plain matplotlib)."""
import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 8,
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 300, "axes.titlelocation": "left"})
COL = {"phasecorr": "#1b6ca8", "ncc": "#c8551b"}; NM = {"phasecorr": "Phase correlation", "ncc": "Normalised cross-correlation"}; MK = {"phasecorr": "o", "ncc": "s"}
J = lambda f: json.load(open(f"runs/{f}.json"))

def fig2(out):
    SC = ["speckle", "giza_0308", "giza_0207", "points"]; T = {k: J(f"test_T_{k}")["rows"] for k in SC}
    g = lambda k, s, e: np.array([r["gain"] for r in T[k] if r["scheme"] == s and r["est"] == e and r["cycles"] <= 4 and r["amp"] in (1.0, 2.0, 4.0)])
    fig, ax = plt.subplots(1, 3, figsize=(6.7, 2.75), sharey=True)
    for a, s, t, L in zip(ax, ("adj11", "pair32_s05", "pair32_s20"), ("Accumulated, 11 looks", "Fixed pair, separation 0.05", "Fixed pair, separation 0.20"), "abc"):
        for e, dx in (("phasecorr", -.13), ("ncc", .13)):
            G = [g(k, s, e) for k in SC]; m = np.array([np.median(x) for x in G])
            a.errorbar(np.arange(4) + dx, m, yerr=[m - [x.min() for x in G], [x.max() for x in G] - m], fmt=MK[e], color=COL[e], ms=5, lw=1.1, label=NM[e])
        a.axhline(1, color="#6B6B6B", lw=.8, ls="--"); a.axhline(0, color="#6B6B6B", lw=.6); a.set_title(t)
        a.set_xticks(range(4)); a.set_xticklabels(["Speckle", "Giza 03-08", "Giza 02-07", "Bright points"], rotation=35, ha="right"); a.set_xlim(-.5, 3.5); a.set_ylim(-.7, 1.2)
        a.text(-.06, 1.03, L, transform=a.transAxes, fontweight="bold", fontsize=10, ha="right", va="bottom")
    ax[0].set_ylabel("Share of motion returned"); ax[0].text(-.4, 1.04, "ideal tracker", fontsize=7.5, color="#6B6B6B")
    fig.subplots_adjust(left=.09, right=.99, top=.88, bottom=.36, wspace=.1); h, l = ax[0].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=2, frameon=False)
    fig.savefig(out); return fig

def fig3(out):
    K = ["giza_0308", "giza_0207", "giza_0208", "butte", "komati", "bingham", "cairo"]; N = ["Giza 03-08", "Giza 02-07", "Giza 02-08", "Butte", "Komati", "Bingham", "Cairo"]
    fig, ax = plt.subplots(1, 2, figsize=(6.7, 2.9), sharey=True); y = np.arange(len(K))[::-1]
    S = [J(f"test_S_{k}")["geometry"]["occupied"] for k in K]; U = [J(f"test_U999_{k}") for k in K]
    A = [([s["null_q"]["11"]["legacy"][i] for s in S], ) for i in (0, 1, 2)]
    ax[0].hlines(y, 1, A[1][0], color="#b9bec4", lw=7); ax[0].plot(A[0][0], y, "|", color="#4a4f55", ms=8, mew=1.4); ax[0].plot([s["real"]["11"][0] for s in S], y, "D", color="#c8551b", ms=5)
    ax[0].axvline(5, color="#6B6B6B", lw=.8, ls="--"); ax[0].text(4.93, 6.42, "old rule", fontsize=7.5, color="#6B6B6B", ha="right"); ax[0].set_xlim(.8, 5.3)
    ax[0].set_xlabel("Contrast ratio, 11 looks"); ax[0].set_title("Accumulated looks (test S)")
    q = np.array([u["null_q"][3] for u in U]); ax[1].hlines(y, q[:, 0], q[:, 2], color="#b9bec4", lw=7, label="motion-free speckle"); ax[1].plot(q[:, 1], y, "|", color="#4a4f55", ms=8, mew=1.4, label="its median")
    ax[1].plot([u["real"][3] for u in U], y, "D", color="#c8551b", ms=5, label="real scene"); ax[1].set_xlabel("Strongest value at 2 cells or deeper / median"); ax[1].set_title("Fixed master-slave pair (test U)"); ax[1].set_xlim(55, 210)
    ax[0].set_yticks(y); ax[0].set_yticklabels(N, fontsize=8); ax[0].set_ylim(-.6, 6.8)
    for a, L in zip(ax, "ab"): a.text(-.03, 1.03, L, transform=a.transAxes, fontweight="bold", fontsize=10, ha="right", va="bottom")
    fig.subplots_adjust(left=.12, right=.985, top=.9, bottom=.29, wspace=.1); h, l = ax[1].get_legend_handles_labels(); fig.legend(h, l, loc="lower center", ncol=3, frameon=False)
    fig.savefig(out); return fig

if __name__ == "__main__":
    fig2("docs/figures/fig2_transfer.png"); fig3("docs/figures/fig3_real_vs_surrogate.png")
