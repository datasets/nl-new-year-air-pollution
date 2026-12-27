Every New Year in the Netherlands, PM10 particle pollution jumps in the first hour after midnight to roughly four to 11 times the level of the previous afternoon, as fireworks go off. This dataset has hourly PM10 and PM2.5 readings from about 80 monitoring stations of Luchtmeetnet, the Dutch air quality network, for 31 December and 1 January of every New Year from 2014-15 to 2025-26, with national medians hour by hour and a summary row for each year. A national ban on consumer fireworks took effect on 1 August 2026, so New Year 2026-27 is the first under it.

## What stands out

- **The spike is short and sharp.** In the first hour of 2026 the median station read 120 micrograms of PM10 per cubic metre, against 13 on the afternoon of 31 December and 27 in the last hour of 2025. By 02:00-03:00 it had fallen to 24.
- **It happened in every New Year covered.** The first-hour median ranged from 68 (2024-25) to 252 (2019-20), roughly four to 11 times the afternoon level. Weather explains much of the difference: a still, dry night keeps the smoke near the ground ([CLO](https://www.clo.nl/indicatoren/nl057010-luchtverontreiniging-tijdens-de-jaarwisseling-1994-2026)).
- **Single streets get far worse.** The highest hourly PM10 reading was almost 1,900 in Utrecht (Constant Erzeijstraat) in the first hour of 2017; the first hour of 2026 reached more than 1,800 at the same station. For scale, the EU limit for PM10 averaged over a whole day is 50, which may be exceeded on up to 35 days a year.
- **The COVID bans did not stop it.** The sale and use of consumer fireworks were banned for 2020-21 and 2021-22 (sparklers and other F1 fireworks excepted), but the first-hour median was still 126 and 79, about seven and six times the afternoon.
- **Finer particles jump even more.** PM2.5, which can penetrate deep into the lungs, rose roughly six to 31 times between the afternoon and the first hour by the national medians, more than PM10 in every year. At the stations that measure both, it rose more than PM10 in every New Year except 2014-15, when it rose slightly less, and 2020-21, when the two rose about equally.

## Data

- `data/summary.csv`: one row per New Year, 2014-15 to 2025-26 (12 rows): PM10 and PM2.5 on the afternoon of 31 December and in the first hour of 1 January, their ratio, the number of stations reporting in the first hour, the highest single-station hour, and whether a national fireworks ban was in force.
- `data/national-by-hour.csv`: the median and highest station reading for every hour from 00:00 on 31 December to 00:00 on 2 January (48 hours), by pollutant (1,152 rows).
- `data/hourly.csv`: every station's hourly reading in those 48 hours, as Luchtmeetnet publishes it (73,547 rows). Times are Dutch winter time (UTC+1).
- `data/stations.csv`: the 92 stations, with name, municipality, type (traffic, urban background, rural background, industrial, other), operator and coordinates.

**Method.** Afternoon is the mean of the six hourly medians across reporting stations from 12:00 to 18:00 on 31 December. First hour is the median across reporting stations from 00:00 to 01:00 on 1 January. The ratio divides the two. Station availability differs between hours and years, and the summaries are not weighted by population.

## Caveats

- **The network changes.** Stations measuring PM10 at some point in the 48 hours rose from 68 in 2014-15 to 82 in 2025-26; stations reporting in the first hour rose from 41 to 79. In 2014-15 fewer stations reported in the first hour (41) than in the afternoon (64 to 68), so early years are less comparable.
- **Don't compare the PM10 and PM2.5 medians with each other.** PM2.5 is part of PM10, but fewer stations measure it (60 against 79 in the first hour of 2026), so its median can come out higher: 349 against 252 in the first hour of 2020. At the 40 stations with both readings in that hour, PM10 was higher, 345 against 295.
- **Hourly readings are not comparable with the EU and WHO limits**, which apply to daily or yearly averages; the comparison above is for scale only.
- Negative values (2.4% of readings) are kept as published: measurement uncertainty can produce values below zero, and Luchtmeetnet keeps valid negative values in its statistics. Seven readings of -99, a missing-value code, are left out. Luchtmeetnet validates data after publication and may still revise recent values.

## Source and licence

[Luchtmeetnet](https://www.luchtmeetnet.nl/) open API ([documentation](https://api-docs.luchtmeetnet.nl/)), measurements and station records retrieved on 13 December 2026. Luchtmeetnet combines the national network of RIVM (the Dutch National Institute for Public Health and the Environment) with regional networks run by GGD Amsterdam, DCMR Rijnmond, Provincie Limburg and others. The raw API responses are kept in `archive/raw/`.

Licence: Luchtmeetnet publishes its data under [Creative Commons Attribution-NoDerivatives 4.0](https://creativecommons.org/licenses/by-nd/4.0/) ([statement](https://www.luchtmeetnet.nl/informatie/download-data/open-data), archived in `archive/`). The hourly readings here are reproduced unchanged apart from the file format; the medians, counts and ratios are factual statistics computed from them. Credit: Luchtmeetnet (RIVM and partners).

The national consumer fireworks ban is the [Wet veilige jaarwisseling](https://www.rijksoverheid.nl/actueel/nieuws/2026/07/01/landelijk-vuurwerkverbod-voor-consumenten-dit-jaar-van-kracht), in force from 1 August 2026. The COVID-19 bans were announced in [November 2020](https://www.rijksoverheid.nl/actueel/nieuws/2020/11/13/vuurwerkverbod-tijdens-de-aankomende-jaarwisseling) and [November 2021](https://www.rijksoverheid.nl/actueel/nieuws/2021/11/19/vuurwerkverbod-tijdens-aankomende-jaarwisseling).

## Upkeep

Frozen snapshot, retrieved on 13 December 2026. After New Year 2026-27, `python3 scripts/fetch.py 2026 2026` followed by `python3 scripts/fetch.py --stations-only` and a rebuild with `LAST = 2026` in `scripts/build.py` adds the first New Year under the ban.
