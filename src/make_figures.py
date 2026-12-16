"""
Regenerate the project's figures from the saved tables.

Plain matplotlib, no project-specific plotting helpers, so this runs anywhere
the requirements are installed. Sizes are set for a 7.2 in page width with no
text below 7 pt.
"""
from __future__ import annotations
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle

FOCAL, OTHER, GREY, HOT = "#1f5fa8", "#9a9a9a", "#6B6B6B", "#c2318f"
MOTIFS = [(40, 48, "P-loop"), (201, 219, "Switch II"), (270, 273, "NKxD"), (324, 327, "TCAT")]


def house_style():
    plt.rcParams.update({
        "figure.dpi": 110, "savefig.dpi": 400, "savefig.bbox": "tight",
        "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9,
        "legend.fontsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titlelocation": "left", "axes.titleweight": "normal",
        "xtick.direction": "out", "ytick.direction": "out",
        "legend.frameon": False, "pdf.fonttype": 42, "ps.fonttype": 42,
    })


def panel_letter(ax, letter, dx=-0.085, dy=1.03):
    ax.text(dx, dy, letter, transform=ax.transAxes, fontweight="bold",
            fontsize=plt.rcParams["font.size"] + 1, va="bottom", ha="right")


def offtarget_figure(hits_csv: str, out: str, guide_len: int = 20):
    """Where the off-target mismatches fall, and the nearest sites one by one."""
    h = pd.read_csv(hits_csv)
    off = h[h.mismatches >= 3]
    g3, g4 = off[off.mismatches == 3], off[off.mismatches == 4]

    def profile(df):
        c = np.zeros(guide_len)
        for p in df.mm_positions.astype(str):
            for x in p.split(","):
                if x:
                    c[int(x) - 1] += 1
        return c / len(df)

    f3, f4, x = profile(g3), profile(g4), np.arange(1, guide_len + 1)
    house_style()
    fig, (axa, axb) = plt.subplots(2, 1, figsize=(7.2, 6.4), height_ratios=[1, 1.45],
                                   gridspec_kw=dict(hspace=0.42))
    axa.axvspan(3.5, 8.5, color="#e8e8e8", zorder=0, lw=0)
    axa.text(6, 0.88, "editing window", ha="center", va="center", fontsize=7, color=GREY)
    axa.plot(x, f4, "-s", color=OTHER, ms=3.2, lw=1.1, dashes=(4, 2), label=f"4 mismatches (n = {len(g4)})")
    axa.plot(x, f3, "-o", color=FOCAL, ms=4.2, lw=1.7, label=f"3 mismatches (n = {len(g3)})")
    axa.legend(loc="upper right", handlelength=2.4, borderaxespad=0.2)
    axa.set_xlim(0.3, guide_len + 0.7); axa.set_ylim(0, 1.0); axa.set_xticks([1, 5, 10, 15, 20])
    axa.set_ylabel("sites with a mismatch here")
    axa.set_xlabel(f"protospacer position  (1 = PAM-distal end, {guide_len} = next to the PAM)")
    axa.set_title("As many mismatches sit in the PAM-proximal half as in the PAM-distal half")
    panel_letter(axa, "a")

    lab, rows = [], []
    for r in g3.sort_values(["coding", "exonic", "chrom"], ascending=[False, False, True]).itertuples():
        rows.append(sorted(int(v) for v in str(r.mm_positions).split(",") if v))
        nm = r.genes if isinstance(r.genes, str) and r.genes else f"{r.chrom}:{r.start_1based // 10**6}Mb"
        tag = "  (coding)" if r.coding else "  (UTR)" if r.exonic else (
            "  (intron)" if isinstance(r.genes, str) and r.genes else "")
        lab.append(nm + tag)
    axb.axvspan(3.5, 8.5, color="#e8e8e8", zorder=0, lw=0)
    for yi, mm in enumerate(rows):
        axb.plot(x, [yi] * guide_len, "-", color="#dcdcdc", lw=0.6)
        axb.plot(mm, [yi] * len(mm), "o", color=FOCAL, ms=4.6)
    axb.set_yticks(range(len(rows))); axb.set_yticklabels(lab)
    axb.set_ylim(-0.7, len(rows) - 0.3); axb.set_xlim(0.3, guide_len + 0.7)
    axb.set_xticks([1, 5, 10, 15, 20]); axb.invert_yaxis()
    axb.set_xlabel(f"protospacer position  (1 = PAM-distal end, {guide_len} = next to the PAM)")
    axb.set_title(f"Only {int(g3.coding.sum())} of the {len(g3)} nearest sites lies in coding sequence")
    panel_letter(axb, "b")
    fig.savefig(out); plt.close(fig)
    print("wrote", out)


def conservation_figure(cons_csv: str, alignment_json: str, out: str, lo: int = 197, hi: int = 211):
    """Conservation along the protein, and the alignment around the DxxG motif."""
    cons = pd.read_csv(cons_csv)
    aln = json.load(open(alignment_json))
    human = "".join(cons.human_aa)
    block = {"Human Gao": human}
    block.update({k: v for k, v in aln.items() if v[lo - 1:hi].count("-") < (hi - lo + 1)})

    house_style()
    fig = plt.figure(figsize=(7.2, 7.9))
    gs = fig.add_gridspec(3, 1, height_ratios=[1.15, 0.72, 3.3], hspace=0.42)
    ax1, ax2, axb = (fig.add_subplot(gs[i]) for i in range(3))
    for ax in (ax1, ax2):
        for s, e, _ in MOTIFS:
            ax.axvspan(s - .5, e + .5, color="#e8e8e8", lw=0, zorder=0)
        ax.set_xlim(-4, len(human) + 4); ax.set_yticks([0, 1]); ax.set_yticklabels(["0", "1"])

    ax1.plot(cons.residue, cons.ortho_frac, "-", color=FOCAL, lw=0.9)
    hs = cons[cons.hotspot]
    ax1.plot(hs.residue, [1.26] * len(hs), "|", color=HOT, ms=5, mew=1.1)
    ax1.text(0, 1.40, "residues carrying a pathogenic variant", fontsize=7, color=HOT, va="bottom")
    for s, e, nm in MOTIFS:
        ax1.text((s + e) / 2, 1.70, nm, ha="center", va="bottom", fontsize=7, color=GREY)
    ax1.set_ylim(0, 1.70); ax1.set_ylabel("orthologues\nidentical"); ax1.set_xticklabels([])
    ax1.set_title("Disease variants land where the protein has not been allowed to change", pad=26)
    panel_letter(ax1, "a", dy=1.34)

    ax2.plot(cons.residue, cons.para_frac, "-", color=OTHER, lw=0.9)
    ax2.set_ylim(0, 1.08); ax2.set_ylabel("paralogues\nidentical"); ax2.set_xlabel("residue")

    n, w = len(block), hi - lo + 1
    axb.set_xlim(-0.5, w - 0.5); axb.set_ylim(n - 0.5, -0.9); axb.axis("off")
    for xi, r in enumerate(range(lo, hi + 1)):
        if r % 2:
            axb.text(xi, -1.0, str(r), ha="center", va="bottom", fontsize=7, color=GREY)
    axb.add_patch(Rectangle((203 - lo - 0.5, -0.5), 1, n, fill=False, ec=HOT, lw=1.3, zorder=5))
    for yi, (name, seq) in enumerate(block.items()):
        axb.text(-0.9, yi, name, ha="right", va="center", fontsize=7.5,
                 color="#191919" if "Gao" in name else GREY)
        for xi, r in enumerate(range(lo, hi + 1)):
            same = seq[r - 1] == human[r - 1]
            axb.text(xi, yi, seq[r - 1], ha="center", va="center", fontsize=7.5, family="monospace",
                     color="#191919" if same else "#b3452a", fontweight="normal" if same else "bold")
    axb.set_title("Gly203 is invariant in every sequence, orthologue and paralogue alike", y=1.030)
    panel_letter(axb, "b", dy=1.030)
    fig.savefig(out); plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    Path("figures").mkdir(exist_ok=True)
    offtarget_figure("data/tables/gnao1_g203r_offtargets.csv",
                     "figures/gnao1_g203r_offtarget_profile.png")
    conservation_figure("data/tables/gnao1_conservation.csv",
                        "data/tables/gnao1_anchored_alignment.json",
                        "figures/gnao1_conservation.png")
