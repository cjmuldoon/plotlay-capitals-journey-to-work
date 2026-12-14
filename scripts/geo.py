# Boundaries from the ABS ASGS map services (geo.abs.gov.au), all CC BY 4.0:
#   sa2_points.json         the city-centre SA3s' SA2s, 2016 and 2021 editions: code, name, label point (area centroid)
#   sa3_centres_2021.geojson the eight city-centre SA3 outlines (2021; the same areas as 2016 to within 0.2%)
#   sa3_origins.json        every other SA3 of each Greater Capital City (2021): code, name, centroid
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = os.path.join(ROOT, 'work'); os.makedirs(W, exist_ok=True); os.chdir(W)
import json, urllib.request, urllib.parse
SA3 = {'sydney': '11703', 'melbourne': '20604', 'brisbane': '30501', 'adelaide': '40101', 'perth': '50302', 'hobart': '60105', 'darwin': '70101', 'canberra': '80105'}
GCC = {'sydney': '1GSYD', 'melbourne': '2GMEL', 'brisbane': '3GBRI', 'adelaide': '4GADE', 'perth': '5GPER', 'hobart': '6GHOB', 'darwin': '7GDAR', 'canberra': '8ACTE'}
def q(url, params):
    u = url + '?' + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'plotlay-build'}), timeout=120) as r: return json.load(r)
def centroid(g):
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    best = None
    for P in polys:
        ring = P[0]; a = cx = cy = 0
        for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
            c = x1 * y2 - x2 * y1; a += c; cx += (x1 + x2) * c; cy += (y1 + y2) * c
        if a == 0: continue
        if best is None or abs(a) > abs(best[0]): best = (a, cx / (3 * a), cy / (3 * a))
    return round(best[2], 5), round(best[1], 5)
out = {}
for y in ('2016', '2021'):
    base = f'https://geo.abs.gov.au/arcgis/rest/services/ASGS{y}/SA2/MapServer/0/query'
    code = 'sa2_maincode_2016' if y == '2016' else 'sa2_code_2021'
    for city, s3 in SA3.items():
        r = q(base, {'where': f"sa3_code_{y}='{s3}'", 'outFields': f'{code},sa2_name_{y}', 'returnGeometry': 'true', 'outSR': '4326', 'geometryPrecision': 6, 'f': 'geojson'})
        for f in r['features']:
            p = f['properties']; lat, lng = centroid(f['geometry'])
            out.setdefault(y, {})[p[code]] = {'name': p[f'sa2_name_{y}'], 'city': city, 'lat': lat, 'lng': lng}
    print(y, len(out[y]), 'SA2s')
json.dump(out, open('sa2_points.json', 'w'), indent=0)
r = q('https://geo.abs.gov.au/arcgis/rest/services/ASGS2021/SA3/MapServer/0/query', {'where': "sa3_code_2021 IN ('" + "','".join(SA3.values()) + "')", 'outFields': 'sa3_code_2021,sa3_name_2021', 'returnGeometry': 'true', 'outSR': '4326', 'geometryPrecision': 5, 'maxAllowableOffset': 0.0002, 'f': 'geojson'})
json.dump(r, open('sa3_centres_2021.geojson', 'w')); print(len(r['features']), 'centre outlines')
org = {}
for city, g in GCC.items():
    r = q('https://geo.abs.gov.au/arcgis/rest/services/ASGS2021/SA3/MapServer/0/query', {'where': f"gccsa_code_2021='{g}'", 'outFields': 'sa3_code_2021,sa3_name_2021', 'returnGeometry': 'true', 'outSR': '4326', 'geometryPrecision': 4, 'maxAllowableOffset': 0.002, 'f': 'geojson'})
    org[city] = [{'code': f['properties']['sa3_code_2021'], 'name': f['properties']['sa3_name_2021'], 'at': centroid(f['geometry'])} for f in r['features'] if f['geometry'] and f['properties']['sa3_code_2021'] != SA3[city]]
    print(city, len(org[city]), 'origin SA3s')
json.dump(org, open('sa3_origins.json', 'w'), indent=0)
