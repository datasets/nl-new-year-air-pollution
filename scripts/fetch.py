#!/usr/bin/env python3
"""Download hourly PM10 and PM2.5 for every Luchtmeetnet station around each New Year into archive/raw/.

Window per New Year: 31 Dec 00:00 to 2 Jan 00:00 Dutch time (CET = UTC+1), i.e. 30 Dec 23:00 to 1 Jan 23:00 UTC.
The API allows 100 requests per 5 minutes; we wait 3.5 s between requests.
Usage: python3 scripts/fetch.py [first_year last_year] [--stations-only]   (years of the 31 December; default 2012 2025)
"""
import json, sys, time, urllib.error, urllib.request
from pathlib import Path

API = "https://api.luchtmeetnet.nl/open_api"
UA = {"User-Agent": "datahub-core-dataset/1.0 (+https://github.com/datasets/nl-new-year-air-pollution)"}
RAW = Path(__file__).resolve().parent.parent / "archive" / "raw"


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                body = json.load(r)
            time.sleep(3.5)
            return body
        except urllib.error.HTTPError as e:
            if e.code == 404:  # retired station with no metadata page
                time.sleep(3.5)
                return None
            print("retry", url, e, file=sys.stderr)
            time.sleep(30)
        except Exception as e:  # retry on rate limit or network error
            print("retry", url, e, file=sys.stderr)
            time.sleep(30)
    raise SystemExit(f"failed: {url}")


def main():
    stations_only = "--stations-only" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    first, last = (int(a) for a in args[:2]) if len(args) > 1 else (2012, 2025)
    RAW.mkdir(parents=True, exist_ok=True)
    stations = set()
    if stations_only:
        for f in RAW.glob("*-PM*.json"):
            stations |= {r["station_number"] for r in json.loads(f.read_text())}
    for y in ([] if stations_only else range(first, last + 1)):
        for formula in ("PM10", "PM25"):
            rows, page = [], 1
            while True:
                url = f"{API}/measurements?formula={formula}&start={y}-12-30T23:00:00Z&end={y+1}-01-01T23:00:00Z&page={page}"
                d = get(url)
                rows += d["data"]
                if page >= d["pagination"]["last_page"]:
                    break
                page += 1
            stations |= {r["station_number"] for r in rows}
            (RAW / f"{y}-{y+1}-{formula}.json").write_text(json.dumps(rows, separators=(",", ":")) + "\n")
            print(y, formula, len(rows), "rows")
    meta = {}
    for s in sorted(stations):
        d = get(f"{API}/stations/{s}")
        meta[s] = d["data"] if d else None
    (RAW / "stations.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
    print(len(meta), "stations")


if __name__ == "__main__":
    main()
