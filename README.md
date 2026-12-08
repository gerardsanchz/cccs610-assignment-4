# CCCS 610, Assignment 4: code, results and figures

Supporting material for Sebastián Vielmas's report "Assignment 4: Network Flows, Inventory and Final Report" (McGill University, School of Continuing Studies, CCCS 610 Digital Thinking for Data Analysis, sessions 12 and 13 and the final report). Both sessions are conceptual stages, so the code is small: five scripts draw the six figures, one computes the safety stock numbers, one tests reorder points in the class simulation, and a helper checks the size of figure text.

| Folder | Holds |
|---|---|
| `code/` | `m12_figures.py` (Fig. 1, flow against propagation, and Fig. 3, a time-expanded network), `m12_vaccination_trust.py` (Fig. 2, a possible feedback between logistics and trust), `m13_diagram.py` (Fig. 4, the supply network of the café), `m13_payment_delay.py` (Fig. 5, a supplier's cash under a late payment), `m13_service_criticality.py` (Fig. 6, reorder points at two service targets and two delivery reliabilities), `safety_stock.py` (the safety stock numbers of session 13), `class_rule.py` (the reorder points tested in the class simulation) and `legible.py`, a helper the figure scripts use to check figure text size. Each script states how to run it in its docstring. |
| `results/` | `safety-stock.json`, the numbers behind the safety stock paragraph of the report, and `class-rule.json`, the share of days the freezer cannot fill the oven and the share of demand met for each reorder point tested. Each script writes its file again, byte for byte. |
| `figures/` | The six figures of the report. Each figure script writes its files again, byte for byte, with matplotlib 3.11.2, the version that drew them. |

There is no `data/` folder: the inputs are the parameters of the class café (demand N(100, 20), lead time between 3 and 7 days, a freezer of 1000, an oven of 100 a day), which the scripts state, and the hypothetical quantities of Fig. 5; no external data set is used.

The figure scripts need matplotlib; Figs. 1, 3 and 4 were drawn with Python 3.12 and Figs. 2, 5 and 6 with Python 3.15, all with matplotlib 3.11.2, and matplotlib 3.9.4, 3.10.0 and 3.10.9 do not reproduce the first three byte for byte (two of them also change size). `class_rule.py` needs NumPy (run with 2.5.5) and uses a fixed seed. `safety_stock.py` needs only the standard library. Each runs in seconds.

The code of Figs. 2, 5 and 6 was first written by ChatGPT in tutorials with Sebastián Vielmas, and the rest with Claude; the report's Acknowledgment says who did what. No licence is granted beyond what a reader needs to check the work.
