import glob, csv, json, sys
import os
RAW = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'raw')   # scripts/fetch.py fills it
ST = ['NSW', 'VIC', 'QLD', 'SA', 'WA', 'TAS', 'NT', 'ACT']
def g(row, *ks): return sum(int(row.get(k) or 0) for k in ks)
def tram(y): return 'M1_Tram_Inc_LR_Tot' if y == '2016' else 'M1_Tram_or_LR_Tot'
def taxi(y): return 'M1_Taxi_Tot' if y == '2016' else 'M1_Taxi_or_RSS_Tot'
def groups(y, r):
    pt = g(r, 'M1_Train_Tot', 'M1_Bus_Tot', 'M1_Ferry_Tot', tram(y), 'M2_Trn_and_Tot_Tot', 'M2_Bus_and_Tot_Tot', 'M3_Trn_2_OthM_Tot', 'M3_Bus_2_OthM_ex_trn_Tot')
    train = g(r, 'M1_Train_Tot', 'M2_Trn_and_Tot_Tot', 'M3_Trn_2_OthM_Tot')
    car = g(r, 'M1_CarAsDriv_Tot', 'M1_CarAsPas_Tot', 'M1_Truck_Tot', 'M1_MBikeScoot_Tot', taxi(y))
    active = g(r, 'M1_Bicycle_Tot', 'M1_WlkOnly_Tot')
    other = g(r, 'M1_Oth_Tot', 'M2_Oth_M2_Tot', 'M3_Oth_M3_Tot')
    home, nogo, ns, tot = g(r, 'Wkd_at_home_Tot'), g(r, 'Did_not_go_to_work_Tot'), g(r, 'Meth_of_trav_NS_Tot'), g(r, 'Tot_Tot')
    return dict(pt=pt, train=train, car=car, active=active, other=other, home=home, nogo=nogo, ns=ns, tot=tot, check=pt + car + active + other + home + nogo + ns - tot)
def table(y, geo):
    out = {}
    for s in ST:
        rows = {}
        for part in 'AB':
            fs = glob.glob(f'{RAW}/wpp{y}_{s}/**/{y}Census_W21{part}_{s}*_{geo}.csv', recursive=True)
            for f in fs:
                for r in csv.DictReader(open(f)):
                    k = r[next(iter(r))]
                    rows.setdefault(k, {}).update(r)
        for k, r in rows.items(): out[k] = groups(y, r)
    return out
if __name__ == '__main__':
    for y in ('2016', '2021'):
        for geo in ('GCCSA',):
            t = table(y, geo)
            for k, v in sorted(t.items()): print(y, geo, k, v)
