"""Test reorder points in the class simulation of session 13 (assignment 4, Basic stage).

The loop is the `assess` function of the class notebook (M13_inventory.ipynb): the café orders
`freezerCapacity - inventory` when the stock is strictly below the reorder point and no order is
pending, the delivery takes `randint(3, 7)` days, and the oven takes `min(inventory, 100)` from the
freezer each day whatever the demand. Daily demand is `round(normal(100, 20))`, as in the notebook.

For each reorder point it reports the share of days the freezer cannot fill the oven (fewer than
100 croissants baked) and the share of demand met, over many simulated years with a fixed seed.

Run: uv run --no-project --with numpy python code/class_rule.py   (writes results/class-rule.json)
"""

import json
import random
from pathlib import Path

import numpy as np

FREEZER, OVEN = 1000, 100
DEMAND_MEAN, DEMAND_SD = 100, 20
LEAD_LOW, LEAD_HIGH = 3, 7
DURATION, YEARS, SEED = 365, 1000, 610
POINTS = (
    500,
    690,
    744,
    845,
    900,
)  # 690, 744 and 845: textbook points at 90%, 95% and 99%


def assess(reorder_point, period, rng):
    """The class notebook's loop, also counting the days the freezer cannot fill the oven."""
    inventory, arrival, order = 0, None, None  # start with nothing in the freezer
    short = sold_total = 0
    for day in period:
        if inventory < reorder_point and arrival is None:
            order = FREEZER - inventory
            arrival = rng.randint(LEAD_LOW, LEAD_HIGH)
        baked = min(inventory, OVEN)
        inventory -= baked
        if baked < OVEN:
            short += 1
        sold_total += min(day, baked)
        if arrival is not None:
            arrival -= 1
            if arrival == 0:
                inventory += order
                assert inventory <= FREEZER
                arrival, order = None, None
    return short, sold_total


def main():
    demand_rng = np.random.default_rng(SEED)
    lead_rng = random.Random(SEED)
    years = [
        [round(d) for d in demand_rng.normal(DEMAND_MEAN, DEMAND_SD, DURATION)]
        for _ in range(YEARS)
    ]
    demand = sum(sum(y) for y in years)
    days = DURATION * YEARS
    out = {"years": YEARS, "seed": SEED, "reorder_points": {}}
    for point in POINTS:
        short = sold = 0
        for year in years:
            s, q = assess(point, year, lead_rng)
            short += s
            sold += q
        out["reorder_points"][str(point)] = {
            "share_of_days_freezer_short": round(short / days, 3),
            "share_of_demand_met": round(sold / demand, 3),
        }
    # What the oven alone allows: demand met if the freezer never ran short.
    out["share_of_demand_met_by_a_full_oven"] = round(
        sum(min(d, OVEN) for y in years for d in y) / demand, 3
    )
    print(json.dumps(out, indent=2))
    here = Path(__file__).resolve().parent.parent / "results"
    here.mkdir(exist_ok=True)
    (here / "class-rule.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
