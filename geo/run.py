import requests, json, os, csv, time, gzip
os.makedirs('geo/out', exist_ok=True)
log=open('geo/out/log2.txt','w')
def L(*a): print(*a); print(*a, file=log); log.flush()
S=requests.Session(); S.headers['User-Agent']='Kalamazoo-Local-Meetings archive map (github.com/kalebwolfgang; contact via GitHub)'
VB='-85.85,42.45,-85.30,42.10'  # county-ish viewbox lon1,lat1,lon2,lat2
res={}
for row in csv.DictReader(open('geo/queries.csv')):
    k,q=row['kind'],row['q']; out=None
    try:
        if k=='A':
            addr=q if ',' in q else q+', Kalamazoo, MI'
            r=S.get('https://geocoding.geo.census.gov/geocoder/locations/onelineaddress',params={'address':addr,'benchmark':'Public_AR_Current','format':'json'},timeout=60).json()
            m=r.get('result',{}).get('addressMatches',[])
            if m: out={'lat':m[0]['coordinates']['y'],'lon':m[0]['coordinates']['x'],'src':'census','match':m[0]['matchedAddress']}
        if out is None:
            qq=q if k=='T' else (q+', Kalamazoo County, Michigan' if ',' not in q else q+', Michigan')
            time.sleep(1.1)
            r=S.get('https://nominatim.openstreetmap.org/search',params={'q':qq,'format':'jsonv2','limit':3,'countrycodes':'us','viewbox':VB,'bounded':1},timeout=60).json()
            if r: out={'lat':float(r[0]['lat']),'lon':float(r[0]['lon']),'src':'nominatim','match':r[0].get('display_name','')[:150],'type':r[0].get('type')}
    except Exception as e: L('err',k,q,e)
    res[k+':'+q]=out; L(k,q,'->',out and (round(out['lat'],5),round(out['lon'],5),out['src'],out['match'][:80]))
json.dump(res,open('geo/out/geocode2.json' if os.path.exists('geo/skip_osm.txt') else 'geo/out/geocode.json','w'),indent=0)
# OSM roads and water
Q='[out:json][timeout:600];(way["highway"]["name"](42.10,-85.85,42.45,-85.30);way["waterway"]["name"~"Portage Creek|Kalamazoo River|Arcadia Creek"](42.10,-85.85,42.45,-85.30););out tags geom;'
for url in ([] if os.path.exists('geo/skip_osm.txt') else ['https://overpass-api.de/api/interpreter','https://overpass.kumi.systems/api/interpreter']):
    try:
        r=S.post(url,data={'data':Q},timeout=900)
        d=r.json(); ways=[]
        for e in d.get('elements',[]):
            t=e.get('tags',{}); g=e.get('geometry') or []
            ways.append([t.get('name'),t.get('highway') or 'water:'+t.get('waterway',''),[[round(p['lat'],6),round(p['lon'],6)] for p in g]])
        with gzip.open('geo/out/osm_ways.json.gz','wt') as f: json.dump(ways,f)
        L('OSM ways',len(ways),os.path.getsize('geo/out/osm_ways.json.gz')); break
    except Exception as e: L('overpass err',url,e)
