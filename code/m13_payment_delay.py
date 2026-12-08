"""Illustrate the supplier's liquidity exposure to payment delays.

Run from the deliverable folder:
    uv run --no-project --with matplotlib python code/m13_payment_delay.py
Writes figures/m13-payment-delay.png. The figures are hypothetical, not observed data.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from legible import assert_fits, assert_legible

OUT = Path(__file__).resolve().parent.parent / "figures"
FIG_W, PAD, DPI = 6.5, 0.04, 200
BLUE, VERM, GREY = "#0072B2", "#D55E00", "#555555"
INITIAL, EXPENSE, INVOICE, DUE, LATE = 2000, 50, 1500, 30, 60


def prepayment_balance(day):
    """Projected net cash with no other inflows or financing."""
    return INITIAL - EXPENSE * day


def financing_gap(day):
    return max(0, -prepayment_balance(day))


def make_figure():
    fig, ax = plt.subplots(figsize=(FIG_W, 3.25))
    fig.subplots_adjust(left=0.15, right=0.96, bottom=0.19, top=0.80)
    ax.set(
        xlim=(0, 62),
        ylim=(-1200, 2400),
        xlabel="Days after delivery",
        ylabel="Projected net cash ($)",
    )
    ax.set_xticks([0, 10, 20, 30, 40, 50, 60])
    ax.set_yticks([-1000, 0, 1000, 2000])
    ax.tick_params(labelsize=8)
    ax.xaxis.label.set_size(8)
    ax.yaxis.label.set_size(8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    ax.axhline(0, color=GREY, linewidth=0.8)
    ax.axvline(DUE, color=GREY, linewidth=0.8, linestyle=":")
    ax.fill_between(
        [40, LATE], [0, 0], [0, prepayment_balance(LATE)], color=VERM, alpha=0.14
    )
    ax.plot(
        [0, DUE, DUE, LATE],
        [
            INITIAL,
            prepayment_balance(DUE),
            prepayment_balance(DUE) + INVOICE,
            prepayment_balance(LATE) + INVOICE,
        ],
        color=BLUE,
        linewidth=1.8,
        label="Paid on day 30 (due date)",
    )
    ax.plot(
        [DUE, LATE, LATE],
        [
            prepayment_balance(DUE),
            prepayment_balance(LATE),
            prepayment_balance(LATE) + INVOICE,
        ],
        color=VERM,
        linewidth=1.8,
        linestyle="--",
        label="Paid on day 60 (30 days late)",
    )
    ax.plot([LATE], [prepayment_balance(LATE)], "o", color=VERM, markersize=4)
    ax.annotate(
        "$1,000 financing gap",
        xy=(LATE, prepayment_balance(LATE)),
        xytext=(28, -650),
        color=VERM,
        fontsize=8,
        arrowprops={"arrowstyle": "->", "color": VERM, "lw": 0.8},
    )
    ax.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        frameon=False,
        fontsize=8,
        handlelength=2.5,
    )
    fig.text(
        0.5,
        0.045,
        "Initial cash $2,000; daily expenses $50; invoice $1,500. No other inflows.",
        ha="center",
        fontsize=7.5,
        color=GREY,
    )
    return fig


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    name = "m13-payment-delay.png"
    fig = make_figure()
    assert_legible(fig, name)
    assert_fits(fig, name, FIG_W, PAD)
    fig.savefig(OUT / name, dpi=DPI, bbox_inches="tight", pad_inches=PAD)
    plt.close(fig)
    print("wrote", OUT / name)


if __name__ == "__main__":
    main()
