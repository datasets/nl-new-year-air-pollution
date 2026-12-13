# Fact check: nl-new-year-air-pollution

Claims to check: README lede, "What stands out", Data counts, Caveats, the `description`, and the view (title and labels).

Rebuild: `python3 scripts/build.py` (must leave `data/` unchanged). Recompute every number from `data/*.csv` and spot-check a sample of `data/hourly.csv` rows against `archive/raw/*.json` (and, if you like, the live API: `https://api.luchtmeetnet.nl/open_api/measurements?station_number=NL10639&formula=PM10&start=2025-12-31T22:00:00Z&end=2026-01-01T02:00:00Z`; the timestamp is the end of the hour, in UTC).

Claims not in the data: COVID-19 bans on consumer fireworks sales for New Year 2020-21 and 2021-22; the national consumer fireworks ban (Wet veilige jaarwisseling) in force from 1 August 2026; the EU daily PM10 limit of 50 micrograms per cubic metre (Directive 2008/50/EC); licence terms (Luchtmeetnet open-data page: CC BY-ND 4.0; archived JSON in archive/).
