"""Build data/us-bachelors-degrees-by-field.csv from NCES Digest of Education Statistics table 322.10 (archive/).
    pip install openpyxl && python3 scripts/build.py

One row per field of study and academic year: bachelor's degrees conferred by postsecondary institutions in the 50
states and DC, and the field's share of all bachelor's degrees that year. Footnote marks (\\2\\) and line breaks inside names are removed. Stops if
the header changes or the fields do not add up to the Total row.
"""
import csv, pathlib, re
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent


def fail(msg):
    raise SystemExit(f"build: {msg}")


rows = list(openpyxl.load_workbook(ROOT / "archive" / "tabn322.10.xlsx", read_only=True, data_only=True).worksheets[0].iter_rows(values_only=True))
hdr = rows[1]
if hdr[0] != "Field of study":
    fail(f"header changed: {hdr[:3]}")
years = [str(y) for y in hdr[1:] if y]
total, fields = None, []
for r in rows[3:]:
    name = str(r[0] or "").replace("\xa0", " ").strip()
    if not name or name.startswith(("\\", "NOTE", "SOURCE")):
        continue
    name = re.sub(r"\\\d+\\", "", name).strip()
    name = " ".join(name.split())  # some source names contain line breaks
    vals = [int(v) for v in r[1:len(years) + 1]]
    if name == "Total":
        total = vals
    else:
        fields.append((name, vals))
for i, y in enumerate(years):
    if sum(v[i] for _, v in fields) != total[i]:
        fail(f"{y}: fields sum to {sum(v[i] for _, v in fields)}, Total {total[i]}")
out = [{"academic_year": y, "year": int(y[:4]) + 1, "field": name, "degrees": v[i], "share_pct": f"{100 * v[i] / total[i]:.2f}"}
       for name, v in fields for i, y in enumerate(years)]
out += [{"academic_year": y, "year": int(y[:4]) + 1, "field": "Total", "degrees": total[i], "share_pct": "100.00"} for i, y in enumerate(years)]
out.sort(key=lambda r: (r["field"] == "Total", r["field"], r["year"]))
with open(ROOT / "data" / "us-bachelors-degrees-by-field.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/us-bachelors-degrees-by-field.csv: {len(out)} rows, {len(fields)} fields, {years[0]} to {years[-1]}")
