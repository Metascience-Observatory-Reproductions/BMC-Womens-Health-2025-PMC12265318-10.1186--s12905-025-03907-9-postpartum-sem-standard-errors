"""Consistency checks on Table 6 of Huang et al. 2025 that need no random-number generator.

Inputs (committed):
  table6.csv                     Table 6 as printed in the article XML (Europe PMC, PMC12265318)
  figure_path_coefficients.csv   path coefficients and arrow styles read from Figs. 3-6
Optional (sources/, not committed): the Research Square preprint PDF, for check 6.
"""

import csv
import re
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent

t6 = list(csv.DictReader(open(HERE / "table6.csv", encoding="utf-8")))
figs = list(csv.DictReader(open(HERE / "figure_path_coefficients.csv", encoding="utf-8")))
coef = {(f["Model"], f["Relationship"]): f for f in figs}

se = [float(r["SE"]) for r in t6]
lo = [float(r["Lower bound"]) for r in t6]
hi = [float(r["Upper bound"]) for r in t6]

print("1. The SE column")
print(f"   41 SEs, range {min(se):.3f} to {max(se):.3f}; {len(set(se))} distinct values")
n_group = {"Daily": 100, "Weekly": 113, "Rarely": 151, "Never Use": 104}   # Table 1, "Fitness app frequency of use"
for m, n in n_group.items():
    v = [s for s, r in zip(se, t6) if r["Model"] == m]
    print(f"   {m:10s} n = {n:3d} respondents, {len(v):2d} paths, mean SE {sum(v) / len(v):.4f}, range {min(v):.3f}-{max(v):.3f}")

print("\n2. How the SE cells are printed")
short = [r for r in t6 if len(r["SE"].split(".")[1]) < 3]
print(f"   {41 - len(short)} SE cells print 3 decimals; {len(short)} print fewer: "
      + ", ".join(f"row {r['Row']} '{r['SE']}'" for r in short))
ci_cells = [r[c] for r in t6 for c in ("Lower bound", "Upper bound")]
two_dp_zero = [c for c in ci_cells if len(c.split(".")[1]) == 2 and c.endswith("0")]
print(f"   the 82 CI bound cells all print 2 decimals: {all(len(c.split('.')[1]) == 2 for c in ci_cells)};"
      f" {len(two_dp_zero)} of them keep a trailing zero ({', '.join(two_dp_zero)})")

print("\n3. The CI bounds equal the figure coefficient -/+ round(1.96 x SE, 2)")
both = lower_only = upper_only = 0
bad = []
for r, s, L, U in zip(t6, se, lo, hi):
    c = float(coef[(r["Model"], r["Relationship"])]["Coefficient"])
    h = round(1.96 * s, 2)
    okL, okU = abs(round(c - h, 2) - L) < 1e-9, abs(round(c + h, 2) - U) < 1e-9
    both += okL and okU
    if not (okL and okU):
        bad.append(f"   row {r['Row']} ({r['Model']}, {r['Relationship']}): figure coefficient {c:.2f}, SE {r['SE']},"
                   f" expected [{c - h:.2f}, {c + h:.2f}], printed [{r['Lower bound']}, {r['Upper bound']}]"
                   f" (midpoint {(L + U) / 2:.3f})")
print(f"   both bounds match for {both} of 41 rows; the others:")
print("\n".join(bad))
mid_match = sum(abs((L + U) / 2 - float(coef[(r["Model"], r["Relationship"])]["Coefficient"])) < 0.0051
                for r, L, U in zip(t6, lo, hi))
print(f"   CI midpoint within 0.005 of the figure coefficient: {mid_match} of 41 rows")

print("\n4. Row 20 (Weekly, Lifestyle -> Mental health) repeats row 8 (Daily, Lifestyle -> Mental health)")
r8, r20 = t6[7], t6[19]
same = all(r8[k] == r20[k] for k in ("Relationship", "SE", "Lower bound", "Upper bound"))
print(f"   row 8:  SE {r8['SE']}, CI [{r8['Lower bound']}, {r8['Upper bound']}]; Fig. 3 coefficient "
      f"{coef[('Daily', 'Lifestyle → Mental health')]['Coefficient']}")
print(f"   row 20: SE {r20['SE']}, CI [{r20['Lower bound']}, {r20['Upper bound']}]; Fig. 4 coefficient "
      f"{coef[('Weekly', 'Lifestyle → Mental health')]['Coefficient']}")
print(f"   identical SE and CI: {same}")

print("\n5. Table 6 lists exactly the paths drawn as significant (solid) in Figs. 3-6")
solid = {k for k, f in coef.items() if f["Arrow"] == "solid"}
rows = {(r["Model"], r["Relationship"]) for r in t6}
print(f"   solid arrows {len(solid)}, Table 6 rows {len(rows)}, same set: {solid == rows}")
spans0 = [r for r, L, U in zip(t6, lo, hi) if L < 0 < U]
print(f"   {len(spans0)} of 41 of these 95% CIs include 0: "
      + "; ".join(f"row {r['Row']} {r['Model']} {r['Relationship']} [{r['Lower bound']}, {r['Upper bound']}]" for r in spans0))
z_under = [r for r, s in zip(t6, se) if abs(float(coef[(r["Model"], r["Relationship"])]["Coefficient"])) / s < 1.96]
print(f"   |coefficient| / SE < 1.96 for {len(z_under)} of 41 rows")

print("\n6. The preprint (Research Square, doi:10.21203/rs.3.rs-6554586/v1)")
pdf = HERE / "sources" / "preprint_researchsquare_rs-6554586_v1.pdf"
if pdf.is_file() and shutil.which("pdftotext"):
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True).stdout
    flat = " ".join(txt.split())
    print(f"   'Posted Date: May 26th, 2025' present: {'Posted Date: May 26th, 2025' in flat}")
    for s in ("Table 1", "Table 5", "Table 6", "tandard error", "onfidence interval"):
        print(f"   occurrences of '{s}': {flat.count(s)}")
    n_se = len(re.findall(r"\bSE\b", flat))
    print(f"   occurrences of 'SE' as a word (not SEM): {n_se}")
    for s in ("lifestyle (0.41), healthy food intake (0.29), and unhealthy food intake (0.19)",
              "coefficients of 0.63 and 0.67, respectively",
              "coefficients of -0.66 and − 0.68, respectively"):
        print(f"   quoted coefficients '{s}' present: {s in flat}")
else:
    print("   skipped: put the preprint PDF at sources/preprint_researchsquare_rs-6554586_v1.pdf (needs pdftotext)")

print("\n7. Table 1, BMI block (other table, for completeness)")
bmi = {"Underweight": (40, 10.3), "Normal": (115, 29.7), "Overweight": (134, 34.6), "Obese": (179, 46.3)}
n = sum(c for c, _ in bmi.values())
print(f"   counts sum to {n}; printed percentages sum to {sum(p for _, p in bmi.values()):.1f}%")
for k, (c, p) in bmi.items():
    print(f"   {k:12s} {c:3d}  printed {p:4.1f}%  {c}/{n} = {100 * c / n:4.1f}%")
