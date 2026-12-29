"""Writes data.js for the dashboard: results/summary.json plus plain differences in visit rate by customer group."""
import json
import numpy as np
from uplift import DATA, load

ROOT = DATA.parents[1]
X, w, y, d = load()
R = json.loads((ROOT / "results/summary.json").read_text())
groups = {
    "Past purchases": [("Men's only", (d.mens == 1) & (d.womens == 0)), ("Women's only", (d.mens == 0) & (d.womens == 1)), ("Both", (d.mens == 1) & (d.womens == 1))],
    "Last order": [("1–3 months ago", d.recency <= 3), ("4–7 months ago", d.recency.between(4, 7)), ("8–12 months ago", d.recency >= 8)],
    "Spent last year": [("Under $100", d.history < 100), ("$100–$350", d.history.between(100, 350, inclusive="left")), ("$350 or more", d.history >= 350)],
    "Channel": [("Web", d.channel == "Web"), ("Phone", d.channel == "Phone"), ("Both", d.channel == "Multichannel")],
    "Area": [("City", d.zip_code == "Urban"), ("Suburb", d.zip_code == "Surburban"), ("Rural", d.zip_code == "Rural")],
}
cells = []
for g, rows in groups.items():
    for name, m in rows:
        m = m.to_numpy(); r = dict(group=g, name=name, n=int(m.sum()), base=float(y[m & (w == 0)].mean() * 100))
        for a, k in ((1, "mens"), (2, "womens")):
            p, q = y[m & (w == a)], y[m & (w == 0)]
            r[k] = float((p.mean() - q.mean()) * 100); r[k + "_se"] = float(np.sqrt(p.var() / len(p) + q.var() / len(q)) * 100)
        cells.append(r)
out = {k: R[k] for k in ("rows", "arm_visit", "arm_spend", "policies", "personal_vs_mens", "segments", "curve", "calibration", "top30")} | {"cells": cells, "arm_n": np.bincount(w).tolist()}
(ROOT / "data.js").write_text("window.D=" + json.dumps(out, separators=(",", ":")) + ";\n")
for c in cells: print(c["group"], c["name"], c["n"], *(round(c[k], 1) for k in ("base", "mens", "womens", "mens_se")))
