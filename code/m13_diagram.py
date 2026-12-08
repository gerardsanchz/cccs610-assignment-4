"""Diagram of the session 13 in-depth stage: the supply network of the class café.
Usage: uv run --no-project --with matplotlib python code/m13_diagram.py (writes to figures/). Same print-width settings as the earlier assignments."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from legible import assert_fits, assert_legible
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIG_W, DPI = 6.5, 200
BLUE, VERM, GREEN, GREY, BLACK = "#0072B2", "#D55E00", "#009E73", "#8A929C", "#000000"
plt.rcParams.update({"font.size": 7, "axes.linewidth": 0.6})

W, H = 1.4, 0.7
Y = 3.0
NODES = {  # name: (x, y, label)
    "raw": (0.8, Y, "Raw\nmaterials"),
    "bakery": (2.9, Y, "Industrial\nbakery"),
    "carrier": (5.0, Y, "Carrier\n3 to 7 days"),
    "freezer": (7.3, Y, "Freezer\n1000"),
    "oven": (9.4, Y, "Oven\n100/day"),
    "customers": (11.8, Y, "Customers"),
    "foodbank": (11.8, 5.0, "Food bank"),
}

fig, ax = plt.subplots(figsize=(FIG_W, 3.9))
ax.set_xlim(0, 12.6)
ax.set_ylim(0.1, 5.6)
ax.set_aspect("equal")
ax.axis("off")
ax.set_xticks([])
ax.set_yticks([])

ax.add_patch(
    FancyBboxPatch(
        (6.5, 2.4),
        3.8,
        1.2,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        facecolor="none",
        edgecolor=GREY,
        linestyle=(0, (4, 3)),
        linewidth=0.8,
        zorder=1,
    )
)
ax.text(8.4, 3.75, "Café", ha="center", va="bottom", fontsize=7.5, fontweight="bold")

for x, y, label in NODES.values():
    ax.add_patch(
        FancyBboxPatch(
            (x - W / 2, y - H / 2),
            W,
            H,
            boxstyle="round,pad=0.0,rounding_size=0.1",
            facecolor="white",
            edgecolor=BLACK,
            linewidth=0.8,
            zorder=3,
        )
    )
    ax.text(x, y, label, ha="center", va="center", fontsize=7, zorder=4)


def link(p, q, color, ls, rad=0.0, both=False, lw=1.1):
    ax.add_patch(
        FancyArrowPatch(
            p,
            q,
            arrowstyle="<|-|>" if both else "-|>",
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


def right(k):
    return NODES[k][0] + W / 2, NODES[k][1]


def left(k):
    return NODES[k][0] - W / 2, NODES[k][1]


def bottom(k, dx=0.0):
    return NODES[k][0] + dx, NODES[k][1] - H / 2


def top(k, dx=0.0):
    return NODES[k][0] + dx, NODES[k][1] + H / 2


# material: left to right
for a, b in [
    ("raw", "bakery"),
    ("bakery", "carrier"),
    ("carrier", "freezer"),
    ("freezer", "oven"),
    ("oven", "customers"),
]:
    link(right(a), left(b), BLUE, "-")
link(
    top("oven", 0.45),
    (NODES["foodbank"][0] - W / 2, NODES["foodbank"][1]),
    BLUE,
    "-",
    rad=-0.25,
)
ax.text(11.0, 4.1, "unsold,\ndonated", fontsize=7, color=BLUE, ha="center", va="center")

# money: right to left, under the row
link(bottom("customers", -0.3), (9.7, 2.4), VERM, (0, (4, 2)), rad=-0.8)
link((7.2, 2.4), bottom("bakery", 0.3), VERM, (0, (4, 2)), rad=-0.4)
link(bottom("bakery", -0.3), bottom("raw", 0.3), VERM, (0, (4, 2)), rad=-0.8)
ax.text(10.6, 1.5, "price \\$3.50", fontsize=7, color=VERM, ha="center", va="center")
ax.text(
    5.0,
    1.5,
    "\\$0.90 per croissant + \\$50 per delivery",
    fontsize=7,
    color=VERM,
    ha="center",
    va="center",
)
ax.text(1.9, 1.5, "payment", fontsize=7, color=VERM, ha="center", va="center")

# information: both ways, over the row
link(
    top("freezer", -0.3),
    top("bakery", 0.3),
    GREEN,
    (0, (1, 1.5)),
    rad=0.3,
    both=True,
    lw=1.3,
)
ax.text(
    5.15,
    4.35,
    "orders, delivery dates",
    fontsize=7,
    color=GREEN,
    ha="center",
    va="center",
)


# where a disruption can occur
def mark(x, y, letter):
    ax.add_patch(
        Circle(
            (x, y), 0.17, facecolor=BLACK, edgecolor="white", linewidth=0.6, zorder=6
        )
    )
    ax.text(
        x,
        y,
        letter,
        ha="center",
        va="center",
        fontsize=7,
        color="white",
        fontweight="bold",
        zorder=7,
    )


mark(NODES["bakery"][0] - W / 2, Y + H / 2 + 0.1, "S")
mark(6.15, Y + 0.3, "L")
mark(5.15, 3.92, "C")
mark(NODES["customers"][0] + W / 2, Y + H / 2 + 0.1, "D")

# key
ky = 0.45
for x0, color, ls, txt in [
    (0.4, BLUE, "-", "material"),
    (2.6, VERM, (0, (4, 2)), "money"),
    (4.5, GREEN, (0, (1, 1.5)), "information"),
]:
    ax.add_patch(
        FancyArrowPatch(
            (x0, ky),
            (x0 + 0.8, ky),
            arrowstyle="-|>",
            mutation_scale=7,
            color=color,
            linestyle=ls,
            linewidth=1.2,
            shrinkA=0,
            shrinkB=0,
        )
    )
    ax.text(x0 + 0.95, ky, txt, fontsize=7, va="center")
ax.text(
    7.0,
    ky,
    "Disruption:  S supply   L logistics   C coordination   D demand",
    fontsize=7,
    va="center",
)

assert_legible(fig, "m13-supply-network.png")
assert_fits(fig, "m13-supply-network.png", FIG_W, 0.04)
fig.savefig(
    OUT / "m13-supply-network.png",
    dpi=DPI,
    bbox_inches="tight",
    pad_inches=0.04,
    facecolor="white",
)
print(OUT / "m13-supply-network.png")
