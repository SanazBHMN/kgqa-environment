import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

query = (
    "[[Havainto::+]]"
    "[[Seuranta::!Testiseuranta]]"
    "[[Koordinaatit::+]]"
    "[[SiteID::169565]]"
    "[[obsCode::ice]]"
    "|?ObsCode|?Päivämäärä|?SiteID|?DataJSON|?Display_en"
    "|sort=Päivämäärä|order=desc|limit=2000"
)

body = urlencode({"action": "ask", "query": query,
                 "format": "json"}).encode("utf-8")
request = Request(
    "https://www.jarviwiki.fi/w/api.php",
    data=body,
    headers={
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "User-Agent": "LakeObservationResearchPrototype/0.1",
    },
    method="POST",
)

with urlopen(request, timeout=60) as response:
    result = json.load(response)

out = Path("notes/evidence")
out.mkdir(parents=True, exist_ok=True)
(out / "jarviwiki_ice_history_2026-11-27.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
)

results = result["query"]["results"]
print("records returned:", len(results))
print("meta count:", result["query"]["meta"]["count"])
print("more results available?:", result.get("query-continue-offset"))

labels = Counter()
dates = []
for record in results.values():
    p = record["printouts"]
    labels[(p["Display en"] or ["(none)"])[0]] += 1
    if p["Päivämäärä"]:
        dates.append(p["Päivämäärä"][0]["raw"])

print("\nrecords per event label:")
for label, n in labels.most_common():
    print(f"  {n:4d}  {label}")
print("\nnewest raw date:", dates[0] if dates else None)
print("oldest raw date:", dates[-1] if dates else None)
