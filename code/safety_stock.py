"""The safety stock numbers of assignment 4 (session 13, Basic stage and final report).

Standard formula of Gonçalves, Carvalho and Cortez (2020), eq. 2, with demand and lead time independent:
    SS = z(alpha) * sqrt(L * sd_D**2 + sd_L**2 * mean_D**2)
Class parameters: demand per day N(100, 20), lead time an integer between 3 and 7 days, as in the class
notebook (`randint(leadTimeLow, leadTimeHigh)`), and a freezer of 1000.

Run: python3 code/safety_stock.py   (prints the numbers and writes results/safety-stock.json)
"""

import json
from math import sqrt
from pathlib import Path
from statistics import NormalDist, mean, pvariance

MEAN_D, SD_D = 100, 20
LEAD = range(3, 8)
FREEZER = 1000

L = mean(LEAD)
sd_L = sqrt(pvariance(LEAD))
demand_term = sqrt(L * SD_D**2)
lead_term = sd_L * MEAN_D
sigma = sqrt(demand_term**2 + lead_term**2)
out = {
    "mean_lead_time_days": L,
    "sd_lead_time_days": round(sd_L, 3),
    "demand_term": round(demand_term, 1),
    "lead_time_term": round(lead_term, 1),
    "sd_over_lead_time": round(sigma, 1),
    "service_levels": {},
}
for alpha in (0.90, 0.95, 0.99):
    z = NormalDist().inv_cdf(alpha)
    ss = z * sigma
    out["service_levels"][str(alpha)] = {
        "z": round(z, 3),
        "safety_stock": round(ss),
        "reorder_point": round(MEAN_D * L + ss),
        "room_left_in_freezer_at_trigger": round(FREEZER - (MEAN_D * L + ss)),
    }
print(json.dumps(out, indent=2))
here = Path(__file__).resolve().parent.parent / "results"
here.mkdir(exist_ok=True)
(here / "safety-stock.json").write_text(
    json.dumps(out, indent=2) + "\n", encoding="utf-8"
)
