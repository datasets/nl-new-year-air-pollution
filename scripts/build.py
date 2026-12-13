#!/usr/bin/env python3
"""Build data/ from the Luchtmeetnet downloads in archive/raw/ (see scripts/fetch.py)."""
import csv, json, statistics
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, OUT = ROOT / "archive" / "raw", ROOT / "data"
FIRST, LAST = 2014, 2025  # years of the 31 December; 2012-13 and 2013-14 have too few stations and gaps
CET = timezone(timedelta(hours=1))  # Dutch winter time, no daylight saving in December or January
POLLUTANTS = {"PM10": "PM10", "PM25": "PM2.5"}
# National bans on the sale and use of consumer fireworks (F1 such as sparklers excepted) during the COVID-19 pandemic.
COVID_BAN = {2021, 2022}


def write(name, fields, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


stations_meta = json.loads((RAW / "stations.json").read_text())
hourly, seen = [], set()
for y in range(FIRST, LAST + 1):
    new_year = y + 1
    start = datetime(y, 12, 31, 0, tzinfo=CET)
    for code, label in POLLUTANTS.items():
        for r in json.loads((RAW / f"{y}-{y+1}-{code}.json").read_text()):
            assert r["formula"] == code
            if r["value"] is None or r["value"] == -99:  # -99 is a missing-value code, not a reading
                continue
            end = datetime.fromisoformat(r["timestamp_measured"]).astimezone(CET)  # end of the hour measured
            if end <= start:  # the API's start bound is inclusive: drop the hour ending at 00:00 on 31 Dec
                continue
            assert end <= start + timedelta(hours=48), r
            key = (new_year, r["station_number"], label, end)
            assert key not in seen, key
            seen.add(key)
            hourly.append(dict(new_year=new_year, station=r["station_number"], pollutant=label,
                               hour_start=(end - timedelta(hours=1)).isoformat(), hour_end=end.isoformat(),
                               hours_from_midnight=int((end - timedelta(hours=1) - datetime(new_year, 1, 1, 0, tzinfo=CET)).total_seconds() // 3600),
                               value=r["value"]))
hourly.sort(key=lambda r: (r["new_year"], r["pollutant"], r["station"], r["hour_end"]))
write("hourly.csv", list(hourly[0]), hourly)

used = sorted({r["station"] for r in hourly})
stations = []
for s in used:
    m = stations_meta.get(s) or {}
    lon, lat = (m.get("geometry") or {}).get("coordinates", [None, None])
    stations.append(dict(station=s, name=m.get("location", ""), municipality=m.get("municipality") or "",
                         station_type=m.get("type", ""), organisation=m.get("organisation", ""),
                         longitude=lon if lon is not None else "", latitude=lat if lat is not None else ""))
write("stations.csv", list(stations[0]), stations)

# National picture: median across the stations reporting each hour.
groups = {}
for r in hourly:
    groups.setdefault((r["new_year"], r["pollutant"], r["hours_from_midnight"]), []).append(r["value"])
national, med = [], {}  # med keeps full-precision medians for the summary; round only on output
for (ny, pol, h), v in sorted(groups.items()):
    med[(ny, pol, h)] = (statistics.median(v), len(v))
    national.append(dict(new_year=ny, pollutant=pol, hours_from_midnight=h,
                         hour_start=(datetime(ny, 1, 1, tzinfo=CET) + timedelta(hours=h)).isoformat(),
                         stations=len(v), median=round(statistics.median(v), 1), highest=round(max(v), 1)))
write("national-by-hour.csv", list(national[0]), national)

# One row per New Year: afternoon of 31 Dec (12:00-18:00) against the first hour of 1 Jan (00:00-01:00).
summary = []
for y in range(FIRST, LAST + 1):
    ny = y + 1
    row = dict(new_year=ny, label=f"{y}\u2013{str(ny)[2:]}", national_ban="COVID-19 ban" if ny in COVID_BAN else "none")
    for pol, pre in (("PM10", "pm10"), ("PM2.5", "pm25")):
        aft = statistics.mean(med[(ny, pol, h)][0] for h in range(-12, -6))
        first, first_n = med[(ny, pol, 0)]
        top = max((r for r in hourly if r["new_year"] == ny and r["pollutant"] == pol), key=lambda r: r["value"])
        row.update({f"{pre}_afternoon_median": round(aft, 1), f"{pre}_first_hour_median": round(first, 1),
                    f"{pre}_first_hour_ratio": round(first / aft, 1), f"{pre}_first_hour_stations": first_n,
                    f"{pre}_highest_hour": round(top["value"], 1), f"{pre}_highest_station": top["station"], f"{pre}_highest_hour_start": top["hour_start"]})
    summary.append(row)
write("summary.csv", list(summary[0]), summary)

# Checks
assert len(summary) == LAST - FIRST + 1
assert all(r["pm10_first_hour_stations"] >= 40 for r in summary), "too few PM10 stations in a first hour"
assert all(len([1 for k in med if k[0] == ny and k[1] == "PM10"]) == 48 for ny in range(FIRST + 1, LAST + 2))
print(f"ok: {len(hourly)} hourly rows, {len(stations)} stations, {len(national)} national hours, {len(summary)} New Years")
