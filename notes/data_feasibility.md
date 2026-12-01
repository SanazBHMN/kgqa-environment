# Data feasibility: Järvi-meriwiki ice records, site 169565

Date: 2026-11-30

## What was checked

- action=ask query for site 169565, ObsCode ice, no date filter
- 76 records returned (no truncation): 68 ice-free-season starts, 6 ice-cover starts, 1 freezing, 1 solid ice cover
- Date range: 3 June 1958 to 13 November 2026. Winter 2008-09 has no ice-free record

## Consistency with CSV

- All 74 event dates (68 + 6) match the downloaded CSV exactly, checked with tools/compare_ice_sources.py (reports skipped rows)
- The 5 CSV duration rows have no API counterpart. They appear to be derived values and were ignored deliberately
- Matching shows consistency between two outputs of the same service, not independent validation of the observation

## Pilot question support

1. Historical ice event: supported for this site
2. Latest thickness: NOT supported. No record is labelled as a thickness measurement. DataJSON fields are unexplained (cat 1/2/3; val 0, 1, -999)
3. Insufficient evidence: supported (freeze-up record has no confirmed thickness)

## Open issues

- Meaning of DataJSON fields (cat, val, unit)
- Observations are user-maintained ("Tavallisen käyttäjän ylläpitämä)
- Freezing and Solid ice cover records exist only for 2024 and 2011
- Reuse terms and access guidance not yet checked
- Only one site examined
