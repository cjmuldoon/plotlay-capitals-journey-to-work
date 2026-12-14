# Checks every number the README quotes against data/centres.csv, and that the flows add up to the arrivals.
#   python scripts/check.py
import csv, os
from collections import defaultdict
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data')
C = {(r['city'], r['year']): r for r in csv.DictReader(open(os.path.join(D, 'centres.csv')))}
want = {('Sydney', '2016'): (59.3, 2.2, 65.4), ('Sydney', '2021'): (9.2, 66.0, 38.6), ('Melbourne', '2016'): (51.1, 2.0, None), ('Melbourne', '2021'): (12.3, 57.4, None),
        ('Brisbane', '2016'): (42.5, 2.1, None), ('Brisbane', '2021'): (20.7, 35.7, None), ('Perth', '2016'): (32.2, 1.9, 36.6), ('Perth', '2021'): (26.5, 10.8, 33.9),
        ('Adelaide', '2016'): (31.5, 1.1, None), ('Adelaide', '2021'): (20.9, 15.9, None), ('Canberra', '2016'): (11.9, 1.9, None), ('Canberra', '2021'): (9.4, 14.1, None),
        ('Hobart', '2016'): (8.1, 2.9, None), ('Hobart', '2021'): (8.7, 8.2, None), ('Darwin', '2016'): (5.3, 1.6, None), ('Darwin', '2021'): (3.4, 4.2, None)}
for k, (pt, home, ptt) in want.items():
    r = C[k]
    assert float(r['public_transport_pct']) == pt, (k, 'public transport', r['public_transport_pct'])
    assert float(r['worked_at_home_pct']) == home, (k, 'worked at home', r['worked_at_home_pct'])
    if ptt is not None: assert float(r['public_transport_pct_of_travelled']) == ptt, (k, 'of those who travelled', r['public_transport_pct_of_travelled'])
fell = [c for c in {k[0] for k in C} if float(C[(c, '2021')]['public_transport_pct']) >= float(C[(c, '2016')]['public_transport_pct'])]
assert fell == ['Hobart'], fell
arr = defaultdict(int)
for r in csv.DictReader(open(os.path.join(D, 'arrivals.csv'))):
    for w in ('Public transport', 'Car', 'Walk or cycle', 'Other'): arr[(r['city'], r['year'], r['sa2_code'], w)] += int(r[w])
fl = defaultdict(float)
for r in csv.DictReader(open(os.path.join(D, 'flows.csv'))): fl[(r['city'], r['year'], r['to'], r['way'])] += float(r['workers'])
bad = [k for k in arr if abs(arr[k] - fl.get(k, 0)) > 0.5]
assert not bad, bad[:5]
print('All numbers check out:', len(want), 'city-years,', len(arr), 'SA2 arrivals by way of travel.')
