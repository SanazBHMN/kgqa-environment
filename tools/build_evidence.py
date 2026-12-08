import csv
from datetime import datetime
from pathlib import Path

CSV_PATH = Path(
    r"notes\evidence\Jääpeitekauden_kesto_SiteID-169565_Downloaded-2026-11-23.csv")
OUT_PATH = Path(__file__).parent.parent / "notes" / \
    "evidence" / "evidence_ice_169565.txt"

LABELS = {
    "Pysyvä jääpeite alkoi": "Permenant ice cover began",
    "Jäätön kausi alkoi": "Iceless period began",
}

rows = []
with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
    for r in csv.DictReader(f, delimiter=";"):
        label = LABELS.get(r["Havainto"])
        if label is None or r["Arvon tyyppi"] != "Päivämäärä":
            continue
        date = datetime.strptime(r["Arvo"], "%d.%m.%Y").date()
        rows.append((date, r["Talvi"], label))

rows.sort()
lines = [
    "Source: Järvi-meriwiki, Torankijärvi, Haapanantien ranta (SiteID 169565).",
    "Observations are user-maintained. No ice thickness values are recorded here.",
    f"Records: {len(rows)}, from {rows[0][0]} to {rows[-1][0]}.",
    "",
]

for date, season, label in rows:
    lines.append(f"{date} | {season} | {label}")

OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
OUT_PATH.write_text("\n".join(lines), encoding="utf-8")
print(len(rows), "records written to", OUT_PATH)
