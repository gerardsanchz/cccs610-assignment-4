"""Diagram of the vaccination case of session 12: a possible feedback between logistics and trust.

A conceptual diagram of the mechanism the report describes, not an estimated causal model.
Run from the deliverable folder:
    uv run --no-project --with matplotlib python code/m12_vaccination_trust.py
Writes figures/m12-vaccination-trust.png.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from legible import assert_fits, assert_legible
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "figures"
FIG_W, PAD, DPI = 6.5, 0.04, 200
BLUE, VERM, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#555555"


def box(ax, x, y, w, h, label, colour):
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.008",
            facecolor="white",
            edgecolor=colour,
            linewidth=1.1,
        )
    )
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=8)


def arrow(ax, start, end):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=9,
            linewidth=1,
            color=GREY,
            shrinkA=0,
            shrinkB=0,
        )
    )


def make_figure():
    fig, ax = plt.subplots(figsize=(FIG_W, 2.2))
    fig.subplots_adjust(left=0.025, right=0.975, bottom=0.02, top=0.98)
    ax.set(xlim=(0, 1), ylim=(0.15, 0.89))
    ax.axis("off")
    box(ax, 0.025, 0.64, 0.28, 0.23, "Delivery failure\nMissed appointment", BLUE)
    box(ax, 0.36, 0.64, 0.28, 0.23, "Individual cost\nLost time or wages", GREY)
    box(ax, 0.695, 0.64, 0.28, 0.23, "Shared experience\nTrust may decline", VERM)
    arrow(ax, (0.313, 0.755), (0.35, 0.755))
    arrow(ax, (0.648, 0.755), (0.685, 0.755))
    box(ax, 0.695, 0.17, 0.28, 0.23, "Fewer appointments\nLower uptake", VERM)
    box(ax, 0.36, 0.17, 0.28, 0.23, "Unused inventory\nRisk of wastage", BLUE)
    box(ax, 0.025, 0.17, 0.28, 0.23, "Planning response\nSupply and engagement", GREEN)
    arrow(ax, (0.835, 0.63), (0.835, 0.41))
    arrow(ax, (0.685, 0.285), (0.65, 0.285))
    arrow(ax, (0.35, 0.285), (0.315, 0.285))
    arrow(ax, (0.165, 0.41), (0.165, 0.63))
    ax.text(0.18, 0.52, "may change\nreliability", fontsize=7.5, ha="left", va="center")
    return fig


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    name = "m12-vaccination-trust.png"
    fig = make_figure()
    assert_legible(fig, name)
    assert_fits(fig, name, FIG_W, PAD)
    fig.savefig(OUT / name, dpi=DPI, bbox_inches="tight", pad_inches=PAD)
    plt.close(fig)
    print("wrote", OUT / name)


if __name__ == "__main__":
    main()
