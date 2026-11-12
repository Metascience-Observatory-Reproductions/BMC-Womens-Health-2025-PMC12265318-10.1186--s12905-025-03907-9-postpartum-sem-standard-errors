"""Regenerate the 'SE' column of Table 6 of Huang et al. 2025 (BMC Women's Health 25:351)
with NumPy's legacy generator, and compare every cell with the published value.

    np.random.seed(0)
    se = np.random.uniform(0.092, 0.108, 41)     # printed to 3 decimals

Writes compare.csv (published, generated = exact generator output, diff = published - generated)
and exits non-zero unless all 41 published SEs equal the generated values rounded to 3 decimals.
NumPy only; no detection tool needed.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

rows = list(csv.DictReader(open(HERE / "table6.csv", encoding="utf-8")))
assert len(rows) == 41

np.random.seed(0)                                # the legacy global RandomState, seed 0
se = np.random.uniform(0.092, 0.108, len(rows))  # stream positions 0-40, in table order

out, ok = [], 0
for r, g in zip(rows, se):
    pub_text = r["SE"]
    pub = float(pub_text)
    g = float(g)
    printed = round(g, 3)
    match = abs(printed - pub) < 1e-12
    ok += match
    d = pub - g
    out.append({
        "Row": r["Row"], "Model": r["Model"], "Relationship": r["Relationship"],
        "SE_published": pub_text, "SE_generated": repr(g),
        "SE_diff": "0" if d == 0 else f"{d:.2e}",
    })
    if not match:
        print(f"MISMATCH row {r['Row']}: published {pub_text}, generated {g!r} -> {printed}")

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

by_model = {}
for r, o in zip(rows, out):
    by_model.setdefault(r["Model"], []).append(float(o["SE_generated"]))
for m, v in by_model.items():
    print(f"{m:10s} {len(v):2d} rows  generated SE {min(v):.6f} to {max(v):.6f}")
# Which round ranges work? Try every (low, high) on a grid with the same 41 draws.
u = np.random.RandomState(0).random_sample(len(rows))
pub = np.array([float(r["SE"]) for r in rows])
for step in (0.0005, 0.00005):
    k = round(1 / step)
    fits = [(lo / k, hi / k) for lo in range(round(0.080 * k), round(0.0965 * k) + 1)
            for hi in range(round(0.1035 * k), round(0.120 * k) + 1)
            if np.all(np.abs(np.round(lo / k + (hi / k - lo / k) * u, 3) - pub) < 1e-12)]
    print(f"(low, high) on a {step:g} grid (low 0.080-0.0965, high 0.1035-0.120) reproducing all 41: "
          + (str(fits) if len(fits) < 4 else f"{len(fits)} pairs, low {min(f[0] for f in fits):g}-{max(f[0] for f in fits):g},"
             f" high {min(f[1] for f in fits):g}-{max(f[1] for f in fits):g}"))
same_hw = sum(round(1.96 * p, 2) == round(1.96 * float(g), 2) for p, g in zip(pub, se))
print(f"rows where round(1.96 x SE, 2) is the same from the printed SE and from the unrounded draw: {same_hw} of {len(rows)}")
print(f"\n{ok} of {len(rows)} published SE values reproduced (np.random.seed(0); np.random.uniform(0.092, 0.108, 41), rounded to 3 decimals).")
sys.exit(0 if ok == len(rows) else 1)
