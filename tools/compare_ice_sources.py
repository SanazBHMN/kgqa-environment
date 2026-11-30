import csv
import json
import sys
import unicodedata
from collections import Counter
from pathlib import Path


def norm(text):
    return unicodedata.normalize("NFC", text).strip().casefold()


evidence = Path("notes/evidence")
api_path = evidence / "jarviwiki_ice_history_2026-11-27.json"
csv_path = evidence / "Jääpeitekauden_kesto_SiteID-169565_Downloaded-2026-11-23.csv"

csv_labels = {
    norm("Pysyvä jääpeite alkoi"): "Beginning of ice cover period",
    norm("Jäätön kausi alkoi"): "Beginning of iceless period",
}
csv_ignored = {norm("Jääpeitekauden kesto")}  # derived duration, not an event
event_labels = set(csv_labels.values())

api = json.loads(api_path.read_text(encoding="utf-8"))

api_events = set()
api_other = []
for record in api["query"]["results"].values():
    p = record["printouts"]
    label = (p["Display en"] or ["(none)"])[0]
    year, month, day = p["Päivämäärä"][0]["raw"].split("/")[1:4]
    if label in event_labels:
        api_events.add((label, int(year), int(month), int(day)))
    else:
        api_other.append(
            (label, (int(year), int(month), int(day)), p["DataJSON"]))

csv_events = set()
rows_seen = Counter()
rows_ignored = Counter()
rows_unknown = Counter()
with open(csv_path, encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f, delimiter=";"):
        raw_label = row["Havainto"]
        key = norm(raw_label)
        rows_seen[raw_label] += 1
        if key in csv_labels:
            d, m, y = row["Arvo"].strip().split(".")
            csv_events.add((csv_labels[key], int(y), int(m), int(d)))
        elif key in csv_ignored:
            rows_ignored[raw_label] += 1
        else:
            rows_unknown[raw_label] += 1

print("CSV rows by label:", dict(rows_seen))
print("CSV rows ignored (derived):", dict(rows_ignored))
print("API events:", len(api_events), "| CSV events:", len(csv_events))

if rows_unknown:
    print("ERROR: CSV labels not handled:", dict(rows_unknown))
    sys.exit(1)

only_csv = sorted(csv_events - api_events)
only_api = sorted(api_events - csv_events)
print("In CSV but not API:", only_csv)
print("In API but not CSV:", only_api)

print("\nOther API record types (not compared):")
for item in api_other:
    print(" ", item)

if only_csv or only_api:
    print("\nRESULT: differences found")
else:
    print("\nRESULT: all event dates match")
