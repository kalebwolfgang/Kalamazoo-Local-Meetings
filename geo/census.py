"""Fetch 2020 Census block populations for Kalamazoo County (state 26, county 077) from TIGERweb.
Writes geo/out/blocks.json: [[geoid, lat, lon, pop, housing_units], ...] and a cross-check of the
City of Kalamazoo total from the Census API."""
import requests, json, os, time
os.makedirs('geo/out', exist_ok=True)
log = open('geo/out/census-log.txt', 'w')
def L(*a): print(*a); print(*a, file=log); log.flush()
S = requests.Session(); S.headers['User-Agent'] = 'Kalamazoo-Local-Meetings archive map (github.com/kalebwolfgang)'
BASE = 'https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/tigerWMS_Census2020/MapServer'
info = S.get(BASE, params={'f': 'json'}, timeout=120).json()
lays = [(l['id'], l['name']) for l in info.get('layers', [])]
L('layers', lays)
lid = [i for i, n in lays if n.strip().lower() == 'census blocks'] or [i for i, n in lays if 'block' in n.lower() and 'group' not in n.lower()]
lid = lid[0]; L('using layer', lid)
meta = S.get(f'{BASE}/{lid}', params={'f': 'json'}, timeout=120).json()
L('fields', [f['name'] for f in meta.get('fields', [])], 'max', meta.get('maxRecordCount'))
rows, off = [], 0
while True:
    r = S.get(f'{BASE}/{lid}/query', params={'where': "STATE='26' AND COUNTY='077'", 'outFields': 'GEOID,INTPTLAT,INTPTLON,POP100,HU100',
              'returnGeometry': 'false', 'f': 'json', 'resultOffset': off, 'resultRecordCount': 1000, 'orderByFields': 'GEOID'}, timeout=180).json()
    if 'error' in r: L('error', r); break
    fs = r.get('features', [])
    for f in fs:
        a = f['attributes']
        rows.append([a['GEOID'], float(a['INTPTLAT']), float(a['INTPTLON']), a.get('POP100'), a.get('HU100')])
    L('offset', off, len(fs))
    if len(fs) < 1000 and not r.get('exceededTransferLimit'): break
    off += len(fs); time.sleep(0.5)
json.dump(rows, open('geo/out/blocks.json', 'w'))
L('blocks', len(rows), 'pop', sum(r[3] or 0 for r in rows))
try:
    c = S.get('https://api.census.gov/data/2020/dec/pl', params={'get': 'NAME,P1_001N,H1_001N', 'for': 'place:42160', 'in': 'state:26'}, timeout=120).json()
    L('city check', c)
    c2 = S.get('https://api.census.gov/data/2020/dec/pl', params={'get': 'NAME,P1_001N', 'for': 'county:077', 'in': 'state:26'}, timeout=120).json()
    L('county check', c2)
except Exception as e:
    L('census api error', e)
