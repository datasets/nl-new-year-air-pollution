# Provenance

Retrieved 2026-12-13 by `scripts/fetch.py` from the Luchtmeetnet open API (`https://api.luchtmeetnet.nl/open_api`), no key, fair-use limit of 100 requests per 5 minutes (the script waits 3.5 s between requests). User-Agent `datahub-core-dataset/1.0 (+https://github.com/datasets/nl-new-year-air-pollution)`.

| File here | Request | Notes |
|---|---|---|
| `raw/<y>-<y+1>-PM10.json`, `raw/<y>-<y+1>-PM25.json` | `/measurements?formula=PM10|PM25&start=<y>-12-30T23:00:00Z&end=<y+1>-01-01T23:00:00Z&page=N`, all pages concatenated | One object per station-hour: station_number, value (µg/m³), timestamp_measured (end of the hour, UTC), formula. 2012-13 to 2025-26 downloaded; the build uses 2014-15 onward (2012-13 has 9 PM10 stations and no 31 December hours; 2013-14 has 30 stations with gaps). |
| `raw/stations.json` | `/stations/<code>` for every station seen | Name, type, municipality, operator, coordinates. NL01909 returns 404 (retired) and is recorded as null. |

`sources.json` records each file's size and sha256.

## What the build does

`scripts/build.py` converts timestamps to Dutch winter time (UTC+1), keeps the 48 hours from 00:00 on 31 December to 24:00 on 1 January (the API's start bound is inclusive, so the hour ending 00:00 on 31 December is dropped), keeps values exactly as published (including small negatives) except -99, a missing-value code (7 readings), which is dropped, and computes the median across stations for each hour and a summary per New Year. Checks (the build stops if any fails): formula matches the file; no duplicate station-hour; every hour inside the window; at least 40 PM10 stations in every first hour; 48 national hours per New Year.

## Licence

Luchtmeetnet's open-data page states: "On the data provided through www.luchtmeetnet.nl, the following license is applicable: No-derivative Works 4.0 International (CC BY-ND 4.0)." (Dutch: "Op de data beschikbaar gesteld via www.luchtmeetnet.nl is de licentie Naamsvermelding-GeenAfgeleideWerken 4.0 Internationaal (CC BY-ND 4.0) van toepassing.") The page is rendered by JavaScript; its content was retrieved from `https://api2020.luchtmeetnet.nl/cms/pages/1ffe1cf1-59e9-4f2a-bab6-95ed87a30d13` and saved as `luchtmeetnet-open-data-page.json`. RIVM's separately published StatLine table of validated hourly values (data.overheid.nl dataset 27136) is CC BY 4.0, but that is not the source used here.

The dataset is released under CC BY-ND 4.0. `hourly.csv` reproduces the published values unchanged (JSON to CSV, timestamps converted to Dutch time, -99 missing-value codes left out), which CC BY-ND 4.0 allows (section 2(a)(4), technical modifications for other formats; sharing in part). The national medians, counts and ratios are factual statistics, not adaptations of the data's expression.
