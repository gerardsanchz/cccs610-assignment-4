"""Figures of the session 12 section of assignment 4: flow against propagation (Fig. 1) and a time-expanded network (Fig. 2).
Usage: uv run --no-project --with matplotlib python code/m12_figures.py (writes to figures/). Same print-width settings as the earlier assignments."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from legible import assert_fits, assert_legible
from matplotlib.patches import Circle, FancyArrowPatch

OUT = Path(__file__).resolve().parent.parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIG_W, PAD, DPI = 6.5, 0.04, 200
BLUE, VERM, GREEN, GREY, BLACK = "#0072B2", "#D55E00", "#009E73", "#AAB2BD", "#000000"

plt.rcParams.update({
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.linewidth": 0.6,
    "lines.linewidth": 1.0,
})


def node(ax, x, y, label="", fill="white", edge=BLACK, r=0.17, fs=7):
    ax.add_patch(
        Circle((x, y), r, facecolor=fill, edgecolor=edge, linewidth=0.8, zorder=3)
    )
    if label:
        ax.text(x, y, label, ha="center", va="center", fontsize=fs, zorder=4)


def arrow(ax, p, q, color=BLACK, ls="-", lw=1.0, r=0.17, rad=0.0):
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    d = (dx * dx + dy * dy) ** 0.5
    s0 = (x0 + dx / d * r, y0 + dy / d * r)
    s1 = (x1 - dx / d * r, y1 - dy / d * r)
    ax.add_patch(
        FancyArrowPatch(
            s0,
            s1,
            arrowstyle="-|>",
            mutation_scale=7,
            color=color,
            linestyle=ls,
            linewidth=lw,
            shrinkA=0,
            shrinkB=0,
            connectionstyle=f"arc3,rad={rad}",
            zorder=2,
        )
    )


def fig1():
    fig, ax = plt.subplots(figsize=(FIG_W, 2.7))
    ax.set_xlim(-0.9, 5.0)
    ax.set_ylim(-1.15, 1.9)
    ax.axis("off")
    ax.set_xticks([])
    ax.set_yticks([])
    xs = range(5)
    ya, ye = 1.0, 0.0
    light = ["green", "red", "red", "green"]  # link copies at steps 0..3
    cap = [2, 0, 0, 2]
    flow = [1, 0, 0, 2]
    hold_a = [0, 1, 2, 0]  # waiting on the approach, step t to t+1
    arrivals = [1, 1, 1, 0, 0]
    for t in xs:
        ax.text(t, 1.7, f"step {t}", ha="center", fontsize=7)
        node(ax, t, ya, "A")
        node(ax, t, ye, "E")
        if arrivals[t]:
            ax.annotate(
                "",
                xy=(t, ya + 0.19),
                xytext=(t, ya + 0.62),
                arrowprops={
                    "arrowstyle": "-|>",
                    "color": "#444444",
                    "lw": 0.8,
                    "mutation_scale": 7,
                },
                zorder=1,
            )
            ax.text(t + 0.06, ya + 0.42, "+1", fontsize=7, color="#444444", va="center")
    ax.text(-0.85, ya, "Approach\nroad", va="center", fontsize=7)
    ax.text(-0.85, ye, "Exit\nroad", va="center", fontsize=7)
    # holdover arcs: waiting
    for t in range(4):
        used = hold_a[t] > 0
        arrow(
            ax,
            (t, ya),
            (t + 1, ya),
            color=BLUE if used else GREY,
            lw=1.6 if used else 0.8,
        )
        ax.text(
            t + 0.5,
            ya + 0.1,
            f"{hold_a[t]}",
            ha="center",
            fontsize=7,
            color=BLUE if used else GREY,
        )
        arrow(ax, (t, ye), (t + 1, ye), color=GREY, lw=0.8)
    # link copies: approach at step t to exit at step t + 1
    for t in range(4):
        red = light[t] == "red"
        col = VERM if red else (BLUE if flow[t] else GREY)
        arrow(
            ax,
            (t, ya),
            (t + 1, ye),
            color=col,
            ls="--" if red else "-",
            lw=1.6 if flow[t] else 0.9,
        )
        ax.text(
            t + 0.62,
            0.55,
            f"{flow[t]}/{cap[t]}",
            ha="center",
            fontsize=7,
            color=col,
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6},
        )
        ax.text(
            t + 0.5,
            -0.55,
            light[t],
            ha="center",
            fontsize=7,
            color=VERM if red else GREEN,
        )
    ax.text(
        2.0,
        -0.95,
        "light of the road at the start of each crossing",
        ha="center",
        fontsize=7,
        color="#444444",
    )
    # arrivals text
    return fig


def fig2():
    fig, (a, b) = plt.subplots(1, 2, figsize=(FIG_W, 2.6))
    for ax in (a, b):
        ax.set_xlim(0, 3.3)
        ax.set_ylim(0, 2.5)
        ax.axis("off")
        ax.set_xticks([])
        ax.set_yticks([])
    a.set_title("Flow: what leaves a node is no longer there", loc="left", fontsize=8)
    pts = {"S": (0.3, 1.2), "A": (1.5, 1.9), "B": (1.5, 0.5), "T": (2.8, 1.2)}
    for k, (x, y) in pts.items():
        node(a, x, y, k, fill=BLUE if k in "ST" else "white", edge=BLACK, r=0.2, fs=8)
    for t in a.texts:
        if t.get_text() in ("S", "T"):
            t.set_color("white")
    for p, q, w in (("S", "A", 3), ("S", "B", 2), ("A", "T", 3), ("B", "T", 2)):
        arrow(a, pts[p], pts[q], color=BLUE, lw=0.8 + 0.6 * w, r=0.2)
        mx, my = (pts[p][0] + pts[q][0]) / 2, (pts[p][1] + pts[q][1]) / 2
        a.text(
            mx + (0.0 if p == "S" else 0.12),
            my + (0.14 if q in "AT" and p != "A" else -0.2)
            if False
            else my + (0.22 if "A" in (p, q) else -0.22),
            str(w),
            ha="center",
            fontsize=7.5,
            color=BLUE,
        )
    a.text(0.3, 0.72, "sent: 5", ha="center", fontsize=7.5)
    a.text(2.8, 0.72, "received: 5", ha="center", fontsize=7.5)
    b.set_title("Propagation: what spreads is copied", loc="left", fontsize=8)
    row0, row1 = 1.95, 0.55
    xs = (1.0, 1.9, 2.8)
    for i, x in enumerate(xs):
        node(b, x, row0, "", fill=VERM if i == 0 else "white", r=0.2)
        node(b, x, row1, "", fill=VERM, r=0.2)
    for x in xs[1:]:
        arrow(
            b, (xs[0], row0), (x, row0), color=VERM, r=0.2, rad=-0.35 if x > 2 else 0.0
        )
    for x in xs:
        arrow(b, (x, row0 - 0.25), (x, row1 + 0.25), color=GREY, lw=0.8, r=0.0)
    b.text(0.0, row0, "step 0", fontsize=7, va="center")
    b.text(0.0, row1, "step 1", fontsize=7, va="center")
    b.text(
        1.9,
        0.0,
        "infected: 1 at step 0, 3 at step 1\nthe first one stays infected",
        ha="center",
        va="center",
        fontsize=7,
    )
    return fig


for name, make in (("m12-time-expanded.png", fig1), ("m12-flow-propagation.png", fig2)):
    f = make()
    assert_legible(f, name)
    assert_fits(f, name, FIG_W, PAD)
    f.savefig(OUT / name, dpi=DPI, bbox_inches="tight", pad_inches=PAD)
    plt.close(f)
    print("wrote", OUT / name)
