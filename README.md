# CCCS 610, Assignment 4: code, results and figures

Supporting material for Sebastián Vielmas's report "Assignment 4: Network Flows, Inventory and Final Report" (McGill University, School of Continuing Studies, CCCS 610 Digital Thinking for Data Analysis, sessions 12 and 13 and the final report). Both sessions are conceptual stages, so the code is small: two scripts draw the three figures, one computes the safety stock numbers, and a helper checks the size of figure text.

| Folder | Holds |
|---|---|
| `code/` | `m12_figures.py` (Fig. 1, flow against propagation, and Fig. 2, a time-expanded network), `m13_diagram.py` (Fig. 3, the supply network of the café), `safety_stock.py` (the safety stock numbers of session 13) and `legible.py`, a helper the figure scripts use to check figure text size. The three scripts state how to run them in their docstrings. |
| `results/` | `safety-stock.json`, the numbers behind the safety stock paragraph of the report. `safety_stock.py` writes it again, byte for byte. |
| `figures/` | The three figures of the report. Each figure script writes its files again, byte for byte, with matplotlib 3.11.2, the version that drew them. |

There is no `data/` folder: the inputs are the parameters of the class café (demand N(100, 20), lead time between 3 and 7 days, a freezer of 1000), which the script states, and no external data set is used.

`m12_figures.py` and `m13_diagram.py` need matplotlib; they were run with Python 3.12 and matplotlib 3.11.2, and matplotlib 3.9.4, 3.10.0 and 3.10.9 do not reproduce the figures byte for byte (two of the three also change size). `safety_stock.py` needs only the standard library. Each runs in seconds.

The code and the report text are by Sebastián Vielmas; no licence is granted beyond what a reader needs to check the work.
