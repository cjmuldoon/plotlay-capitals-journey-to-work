# Workers in each capital's city centre by how they got to work on Census day, 2016 and 2021, from the ABS Working
# Population Profile DataPacks (place of work; W21, method of travel to work, its Total columns; the same counts as
# W22's persons totals; CC BY 4.0). Compared at SA3 level: each city centre SA3 kept its code and boundary from ASGS 2016 to
# ASGS 2021 (areas within 0.2%). Writes into data/:
#   centres.csv     one row a city centre and year: workers, each way of travel, worked at home, did not go, shares
#   arrivals.csv    one row a city-centre SA2 (that year's edition) and year: workers by way of travel
#   flows.csv       the particle flows: from the ring points round each centre (rings.json) to each SA2, by way of
#                   travel and year, each SA2's count split evenly over the ring
#   summary.json    the numbers the page, the video and the board quote
import csv, json, os, sys
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from modes import table
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B = os.path.join(ROOT, 'work'); T = os.path.join(ROOT, 'data'); os.makedirs(T, exist_ok=True)
CITIES = [('sydney', 'Sydney', '11703', 'Sydney Inner City'), ('melbourne', 'Melbourne', '20604', 'Melbourne City'), ('brisbane', 'Brisbane', '30501', 'Brisbane Inner'),
          ('perth', 'Perth', '50302', 'Perth City'), ('adelaide', 'Adelaide', '40101', 'Adelaide City'), ('canberra', 'Canberra', '80105', 'North Canberra'),
          ('hobart', 'Hobart', '60105', 'Hobart Inner'), ('darwin', 'Darwin', '70101', 'Darwin City')]
YEARS = ('2016', '2021')
pts = json.load(open(os.path.join(B, 'sa2_points.json'))); rings = json.load(open(os.path.join(B, 'rings.json')))
T3 = {y: table(y, 'SA3') for y in YEARS}; T2 = {y: table(y, 'SA2') for y in YEARS}
pc = lambda a, b: round(a / b * 100, 1)
MODES = [('Public transport', 'pt'), ('Car', 'car'), ('Walk or cycle', 'active'), ('Other', 'other')]
rows, summ = [], {}
for key, name, code, sa3 in CITIES:
    for y in YEARS:
        d = T3[y][code]; went = d['tot'] - d['home'] - d['nogo'] - d['ns']
        r = {'city': name, 'sa3_code': code, 'sa3_name': sa3, 'year': y, 'workers': d['tot'], 'public_transport': d['pt'], 'train': d['train'], 'car': d['car'], 'walk_or_cycle': d['active'], 'other': d['other'],
             'worked_at_home': d['home'], 'did_not_go_to_work': d['nogo'], 'not_stated': d['ns'], 'travelled': went,
             'public_transport_pct': pc(d['pt'], d['tot']), 'car_pct': pc(d['car'], d['tot']), 'worked_at_home_pct': pc(d['home'], d['tot']), 'travelled_pct': pc(went, d['tot']),
             'public_transport_pct_of_travelled': pc(d['pt'], went)}
        rows.append(r); summ.setdefault(key, {'name': name, 'sa3': sa3})[y] = r
with open(os.path.join(T, 'centres.csv'), 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
arr, flows = [], []
for y in YEARS:
    for sa2, p in sorted(pts[y].items()):
        d = T2[y].get(sa2)
        if not d: print('no row', y, sa2); continue
        nm = dict((k, n) for k, n, *_ in CITIES)[p['city']]
        arr.append({'city': nm, 'year': y, 'sa2_code': sa2, 'sa2_name': p['name'], 'lat': p['lat'], 'lng': p['lng'], 'workers': d['tot'], **{m: d[k] for m, k in MODES}, 'worked_at_home': d['home'], 'did_not_go_to_work': d['nogo']})
        ring = rings[p['city']]['points']
        for m, k in MODES:
            if d[k] <= 0: continue
            for i, (la, ln) in enumerate(ring):
                flows.append({'from': f'{nm} ring {i + 1}', 'from_lat': la, 'from_lng': ln, 'to': sa2, 'to_lat': p['lat'], 'to_lng': p['lng'], 'city': nm, 'way': m, 'year': y, 'workers': round(d[k] / len(ring), 3)})
for fn, L in (('arrivals.csv', arr), ('flows.csv', flows)):
    with open(os.path.join(T, fn), 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(L[0])); w.writeheader(); w.writerows(L)
json.dump(summ, open(os.path.join(T, 'summary.json'), 'w'), indent=1)
# checks: SA2s add up to their SA3 (within rounding of the ABS's perturbation), every count is accounted for
for key, name, code, _ in CITIES:
    for y in YEARS:
        s2 = sum(a['workers'] for a in arr if a['city'] == name and a['year'] == y); s3 = summ[key][y]['workers']
        fl = sum(f['workers'] for f in flows if f['city'] == name and f['year'] == y)
        a2 = sum(a[m] for a in arr if a['city'] == name and a['year'] == y for m, _ in MODES)
        assert abs(s2 - s3) <= 25, (name, y, s2, s3); assert abs(fl - a2) < 1, (name, y, fl, a2)
print(len(rows), 'centre rows', len(arr), 'SA2 rows', len(flows), 'flow rows')
for r in rows: print(f"{r['city']:10s} {r['year']} workers {r['workers']:>7,} PT {r['public_transport_pct']:5.1f}% home {r['worked_at_home_pct']:5.1f}% car {r['car_pct']:5.1f}% travelled {r['travelled']:>7,}")
