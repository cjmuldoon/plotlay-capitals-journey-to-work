# Downloads the ABS Census Working Population Profile DataPacks (short headers, all geographies) for 2016 and 2021 and
# every state and territory into raw/, unzipped as raw/wpp<year>_<state>/. About 500 MB. CC BY 4.0.
#   python scripts/fetch.py
import os, urllib.request, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); RAW = os.path.join(ROOT, 'raw'); os.makedirs(RAW, exist_ok=True)
URL = 'https://www.abs.gov.au/census/find-census-data/datapacks/download/{y}_WPP_all_for_{s}_short-header.zip'
for y in ('2016', '2021'):
    for s in ('NSW', 'VIC', 'QLD', 'SA', 'WA', 'TAS', 'NT', 'ACT'):
        z, d = os.path.join(RAW, f'{y}_WPP_all_for_{s}_short-header.zip'), os.path.join(RAW, f'wpp{y}_{s}')
        if not os.path.exists(z):
            print('downloading', os.path.basename(z))
            with urllib.request.urlopen(urllib.request.Request(URL.format(y=y, s=s), headers={'User-Agent': 'plotlay-build'}), timeout=600) as r, open(z, 'wb') as f:
                while (b := r.read(1 << 20)): f.write(b)
        if not os.path.isdir(d): zipfile.ZipFile(z).extractall(d)
print('done: now python scripts/build.py')
