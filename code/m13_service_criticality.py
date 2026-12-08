"""Compare delivery reliability and service targets in the textbook inventory model.

Run from the deliverable folder:
    uv run --no-project --with matplotlib python code/m13_service_criticality.py
Writes figures/m13-service-criticality.png. All scenarios are illustrative.
"""

from math import sqrt
from pathlib import Path
from statistics import NormalDist

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from legible import assert_fits, assert_legible

OUT = Path(__file__).resolve().parent.parent / "figures"
FIG_W, PAD, DPI = 6.5, 0.04, 200
BLUE, GREEN, VERM, GREY = "#0072B2", "#009E73", "#D55E00", "#555555"
MEAN_D, SD_D, MEAN_L = 100, 20, 5


def safety_stock(service, lead_variance):
    """Normal approximation; independent, identically distributed daily demand and lead time."""
    if not 0.5 <= service < 1 or lead_variance < 0:
        raise ValueError("Require 0.5 <= service < 1 and nonnegative lead variance")
    sd_total = sqrt(MEAN_L * SD_D**2 + lead_variance * MEAN_D**2)
    return NormalDist().inv_cdf(service) * sd_total


def make_figure():
    fig, ax = plt.subplots(figsize=(FIG_W, 3.05))
    fig.subplots_adjust(left=0.34, right=0.94, bottom=0.31, top=0.88)
    expected = MEAN_L * MEAN_D
    scenarios = [(0.95, 2), (0.99, 2), (0.95, 0), (0.99, 0)]
    labels = ["Variable, 95%", "Variable, 99%", "Fixed, 95%", "Fixed, 99%"]
    for i, (service, variance) in enumerate(scenarios):
        ss = safety_stock(service, variance)
        ax.barh(i, expected, height=0.64, color=BLUE)
        ax.barh(i, ss, left=expected, height=0.64, color=VERM if variance else GREEN)
        ax.text(
            expected / 2,
            i,
            f"{expected}",
            color="white",
            fontsize=9,
            ha="center",
            va="center",
            fontweight="bold",
        )
        ax.text(
            expected + ss + 12,
            i,
            f"+{ss:.0f}",
            fontsize=9,
            color=GREY,
            ha="left",
            va="center",
        )
    ax.set(
        yticks=range(4),
        yticklabels=labels,
        xlim=(0, 930),
        xlabel="Reorder point (units)",
    )
    ax.invert_yaxis()
    ax.set_xticks([0, 250, 500, 750])
    ax.tick_params(axis="both", labelsize=9, length=0)
    ax.xaxis.label.set_size(9)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#bbbbbb")
    ax.axvline(expected, color="#555555", linestyle=":", linewidth=0.8)
    fig.text(
        0.54,
        0.94,
        "Expected demand + safety stock",
        ha="center",
        fontsize=10,
        fontweight="bold",
    )
    fig.text(
        0.5,
        0.10,
        "Variable lead time: 3-7 days, equally likely; fixed: 5 days.",
        ha="center",
        fontsize=8,
        color=GREY,
    )
    fig.text(
        0.5,
        0.045,
        "Normal approximation; targets are examples, not service standards.",
        ha="center",
        fontsize=8,
        color=GREY,
    )
    return fig


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    name = "m13-service-criticality.png"
    fig = make_figure()
    assert_legible(fig, name)
    assert_fits(fig, name, FIG_W, PAD)
    fig.savefig(OUT / name, dpi=DPI, bbox_inches="tight", pad_inches=PAD)
    plt.close(fig)
    print("wrote", OUT / name)


if __name__ == "__main__":
    main()
