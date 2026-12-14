# The city centres in Power BI

One table and one map file:

- `data/centres.csv`: one row per city centre and census year: `city`, `sa3_code`, `sa3_name`, `year`, the workers counted there (`workers`) and how they travelled (`public_transport`, `train`, `car`, `walk_or_cycle`, `other`, `worked_at_home`, `did_not_go_to_work`, `not_stated`), `travelled`, and the shares already worked out.
- `data/geometry/city_centres.topojson`: the eight city-centre SA3s for the Shape Map, keyed by `key` (the SA3 code), exported from the Plotlay example's data layer.

## Load it

1. **Get data, Text/CSV**, pick `data/centres.csv` (or **Get data, Web** with `https://raw.githubusercontent.com/cjmuldoon/plotlay-capitals-journey-to-work/main/data/centres.csv`). In Power Query set `sa3_code` and `year` to Text and the counts to Whole number.
2. Add a **Shape Map** visual. In **Format visual, Visual, Map settings**, set **Map type** to **Custom map** and add `data/geometry/city_centres.topojson`. Put `sa3_code` in Location and one of the measures below in Color saturation, with a slicer on `year`. The SA3s are small on a map of Australia: zoom to one city, or use a clustered bar chart by `city` with `year` in the legend, as the page does.

## Measures

```
Workers = SUM ( centres[workers] )
By public transport = SUM ( centres[public_transport] )
Travelled = SUM ( centres[travelled] )
Share of workers by public transport = DIVIDE ( [By public transport], [Workers] )
Share of those who travelled = DIVIDE ( [By public transport], [Travelled] )
Worked at home = DIVIDE ( SUM ( centres[worked_at_home] ), [Workers] )
```

Filter `city` to Sydney: in 2016 `Share of workers by public transport` reads 59.3% and `Share of those who travelled` 65.4%; in 2021 they read 9.2% and 38.6%, and `Worked at home` 66.0%. Census day 2021 (10 August) fell in lockdown in Greater Sydney and Greater Melbourne.
