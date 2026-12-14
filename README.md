# How workers got to each city centre, 2016 and 2021

How the people who work in each Australian capital's city centre got there on Census day 2016 and Census day 2021, from the ABS Census Working Population Profile. **Live version, with the video:** [getplotlay.com/showcase/capitals-journey-to-work](https://www.getplotlay.com/showcase/capitals-journey-to-work/)

![Sydney's city-centre workers arriving on Census day 2016 as particles in Plotlay's 3D view, coloured by how they travelled](visuals/sydney_2016_16x9.jpg)

[![Open in Plotlay](https://img.shields.io/badge/Open_in-Plotlay-1d4f91)](https://app.plotlay.io/?example=capitals-journey-to-work&as=client)

## Census day 2021 was in lockdown

Census day 2021 was Tuesday 10 August. Greater Sydney and Greater Melbourne were in lockdown, and the ACT went into lockdown two days later. South East Queensland's lockdown had lifted on 8 August and South Australia's had ended in late July. Perth, Hobart and Darwin were not in lockdown. The 2021 figures are that day as it was, not a normal weekday.

## The numbers

Sydney's city centre: 59% of the people who worked there came by public transport on Census day 2016. In 2021, 9% did, and 66% worked at home. In Perth, not in lockdown, 32% of city-centre workers came by public transport in 2016 and 27% in 2021, and those working at home went from 2% to 11%. One census cannot separate lockdown from a lasting change.

| City centre (SA3), share of its workers | By public transport 2016 | 2021 | Worked at home 2016 | 2021 |
|---|---:|---:|---:|---:|
| Sydney (Sydney Inner City) | 59.3% | 9.2% | 2.2% | 66.0% |
| Melbourne (Melbourne City) | 51.1% | 12.3% | 2.0% | 57.4% |
| Brisbane (Brisbane Inner) | 42.5% | 20.7% | 2.1% | 35.7% |
| Perth (Perth City) | 32.2% | 26.5% | 1.9% | 10.8% |
| Adelaide (Adelaide City) | 31.5% | 20.9% | 1.1% | 15.9% |
| Canberra (North Canberra) | 11.9% | 9.4% | 1.9% | 14.1% |
| Hobart (Hobart Inner) | 8.1% | 8.7% | 2.9% | 8.2% |
| Darwin (Darwin City) | 5.3% | 3.4% | 1.6% | 4.2% |

Shares are of everyone who works in the city centre, including those who worked at home or did not go to work that day. Of those who travelled, Sydney's public transport share went from 65.4% to 38.6%, Perth's from 36.6% to 33.9%.

![Public transport's share of each city centre's workers, 2016 and 2021](visuals/pt_share.png)

![Sydney's city centre on Census day 2021](visuals/sydney_2021_16x9.jpg)

## How it was made

1. **The counts.** `scripts/fetch.py` downloads the ABS Working Population Profile DataPacks for 2016 and 2021, every state and territory, into `raw/` (about 500 MB, not in this repo).
2. **The places.** `scripts/geo.py` reads the SA2s of each city-centre SA3 (2016 and 2021 editions) and the SA3 outlines from the ABS ASGS map services; `scripts/ring.py` sets two rings of points round each centre, on land inside its Greater Capital City, for the dots to start from. Both write to `work/` (included).
3. **The tables.** `scripts/build.py` groups the ways of travel (below) for each centre and its SA2s and writes `data/`.
4. **The picture.** In Plotlay, the flows as Analysis > Particle flows (from, to, workers, way of travel as the category, year as the time), drawn in the 3D view one dot for every 10 workers. Through Plotlay's connector an AI agent does the same with `particle_flows`.
5. **The check.** `python scripts/check.py` checks every number above against the data, and that the flows add up to the arrivals.

## What's here

| File | What |
|---|---|
| [`data/centres.csv`](data/centres.csv) | One row a city centre and year: workers, public transport (and train), car, walk or cycle, other, worked at home, did not go to work, not stated, and the shares |
| [`data/arrivals.csv`](data/arrivals.csv) | One row an SA2 in a city centre and year: its location and workers by way of travel |
| [`data/flows.csv`](data/flows.csv) | The particle flows: from a ring point to an SA2, by way of travel and year, each SA2's count split evenly over its ring |
| [`data/summary.json`](data/summary.json) | Every number on the page, per city and year |
| [`data/geometry/sa3_centres_2021.geojson`](data/geometry/sa3_centres_2021.geojson) | The eight city-centre SA3 outlines |
| [`data/geometry/city_centres.topojson`](data/geometry/city_centres.topojson) | The same outlines as TopoJSON for the Power BI Shape Map, keyed by SA3 code |
| [`powerbi/README.md`](powerbi/README.md) | Loading the counts and the outlines into Power BI, with the measures |
| [`visuals/`](visuals/) | The stills, the chart and the report image |

## Read it carefully

- People are counted where they work, by how they got there on Census day. Public transport is train, bus, ferry and tram or light rail, alone or with another way. Car is driver, passenger, truck, motorbike or scooter, and taxi or ride share. Walk or cycle is walking only or bicycle only.
- ABS asked people working at home because of COVID-19 to give their usual workplace, so they are still counted in the city centre in 2021.
- The city centre is one SA3 per capital, the same code and area in 2016 and 2021 (within 0.2%). Its SA2s changed between editions, so the SA2 rows of the two years do not match one for one.
- The ABS randomly adjusts small counts to protect privacy, so small figures are approximate and parts may not add up exactly to totals.
- The dots start on rings round each centre because the place-of-work tables do not say where people live. They show totals arriving at each part of the centre, not anyone's route.

## Sources

- Counts: Australian Bureau of Statistics, Census of Population and Housing 2016 and 2021, Working Population Profile DataPacks, CC BY 4.0.
- Areas: Australian Bureau of Statistics, Australian Statistical Geography Standard 2016 and 2021 (SA2, SA3, GCCSA), CC BY 4.0.
- Base map in the pictures: © OpenStreetMap contributors, ODbL, through Protomaps tiles.

Made with [Plotlay](https://www.getplotlay.com). See NOTICE for licences.
