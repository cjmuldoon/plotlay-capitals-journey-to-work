# The points the dots leave from: two rings round each city centre (R and 1.7 R from the workers' middle of its SA2s,
# 20 bearings each), kept only where they fall on land inside the Greater Capital City and outside the centre SA3.
# Not anyone's home: the census table says how people arrived, not where from (the page says so).
#   writes rings.json { city: { middle: [lat, lng], points: [[lat, lng], ...] } }
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W = os.path.join(ROOT, 'work'); os.makedirs(W, exist_ok=True); os.chdir(W)
import json, math, urllib.request, urllib.parse
from shapely.geometry import shape, Point
GCC = {'sydney': '1GSYD', 'melbourne': '2GMEL', 'brisbane': '3GBRI', 'adelaide': '4GADE', 'perth': '5GPER', 'hobart': '6GHOB', 'darwin': '7GDAR', 'canberra': '8ACTE'}
R = {'sydney': 7, 'melbourne': 7, 'brisbane': 6, 'perth': 6, 'adelaide': 5, 'canberra': 5, 'hobart': 4, 'darwin': 4}
SA3 = {'sydney': '11703', 'melbourne': '20604', 'brisbane': '30501', 'adelaide': '40101', 'perth': '50302', 'hobart': '60105', 'darwin': '70101', 'canberra': '80105'}
def q(url, params):
    with urllib.request.urlopen(urllib.request.Request(url + '?' + urllib.parse.urlencode(params), headers={'User-Agent': 'plotlay-build'}), timeout=120) as r: return json.load(r)
pts = json.load(open('sa2_points.json'))['2021']
cen = {f['properties']['sa3_code_2021']: shape(f['geometry']) for f in json.load(open('sa3_centres_2021.geojson'))['features']}
out = {}
for city, g in GCC.items():
    gj = q('https://geo.abs.gov.au/arcgis/rest/services/ASGS2021/GCCSA/MapServer/0/query', {'where': f"gccsa_code_2021='{g}'", 'returnGeometry': 'true', 'outSR': '4326', 'geometryPrecision': 4, 'maxAllowableOffset': 0.001, 'f': 'geojson'})
    land = shape(gj["features"][0]["geometry"]).buffer(0)
    L = [v for v in pts.values() if v['city'] == city]
    la = sum(v['lat'] for v in L) / len(L); ln = sum(v['lng'] for v in L) / len(L)
    keep = []
    for k, rr in ((0, R[city]), (1, R[city] * 1.7)):
        for i in range(20):
            a = 2 * math.pi * (i + 0.5 * k) / 20
            y = la + rr / 111.0 * math.cos(a); x = ln + rr / (111.0 * math.cos(math.radians(la))) * math.sin(a)
            P = Point(x, y)
            if land.contains(P) and not cen[SA3[city]].contains(P): keep.append([round(y, 5), round(x, 5)])
    out[city] = {'middle': [round(la, 5), round(ln, 5)], 'points': keep}
    print(city, len(keep), 'ring points')
json.dump(out, open('rings.json', 'w'), indent=0)
