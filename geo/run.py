import requests, json, os
os.makedirs('geo/out', exist_ok=True)
log=open('geo/out/log.txt','w')
def L(*a): print(*a); print(*a, file=log); log.flush()
S=requests.Session(); S.headers['User-Agent']='Kalamazoo-Local-Meetings archive map (github.com/kalebwolfgang)'
try:
    r=S.get('https://gis.kalamazoocity.org/portal/sharing/rest/content/items/ea78f25c473548779cd26b837e7fd16f/data?f=json',timeout=60)
    d=r.json(); json.dump(d,open('geo/out/webmap.json','w'),indent=1)
    def walk(ls,p=''):
        for l in ls:
            L('LAYER',p+str(l.get('title')),'|',l.get('url')); walk(l.get('layers',[]) or [],p+'  ')
    walk(d.get('operationalLayers',[]))
except Exception as e: L('webmap error',e)
for u in ['https://gis.kalamazoocity.org/server/rest/services?f=json','https://gis.kalamazoocity.org/arcgis/rest/services?f=json']:
    try:
        r=S.get(u,timeout=60); L('SERVICES',u,r.status_code,r.text[:3000])
    except Exception as e: L('err',u,e)
