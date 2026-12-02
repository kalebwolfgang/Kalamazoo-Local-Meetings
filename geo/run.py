import requests, json, os, re
os.makedirs('geo/out', exist_ok=True)
log=open('geo/out/log.txt','w')
def L(*a): print(*a); print(*a, file=log); log.flush()
S=requests.Session(); S.headers['User-Agent']='Kalamazoo-Local-Meetings archive map (github.com/kalebwolfgang)'
H='https://gis.kalamazoocity.org/hosting/rest/services'
layers=[]
try:
    d=S.get('https://gis.kalamazoocity.org/portal/sharing/rest/content/items/2d31db86a8a343d58f3f8a68cc5f56b4/data?f=json',timeout=60).json()
    json.dump(d,open('geo/out/webmap2.json','w'),indent=1)
    def walk(ls,p=''):
        for l in ls:
            L('WM',p+str(l.get('title')),'|',l.get('url'))
            if l.get('url'): layers.append((l.get('title'),l['url']))
            walk(l.get('layers',[]) or [],p+'  ')
    walk(d.get('operationalLayers',[]))
except Exception as e: L('webmap error',e)
def svc(url,depth=0):
    try: j=S.get(url+'?f=json',timeout=60).json()
    except Exception as e: L('err',url,e); return
    for f in j.get('folders',[]): 
        if depth<1: svc(H+'/'+f,depth+1)
    for s in j.get('services',[]):
        u=H+'/'+s['name']+'/'+s['type']
        try:
            k=S.get(u+'?f=json',timeout=60).json()
            for l in k.get('layers',[]): 
                L('SVC',s['name'],s['type'],l['id'],l['name']); layers.append((s['name']+'/'+l['name'],u+'/'+str(l['id'])))
        except Exception as e: L('err',u,e)
svc(H)
want=re.compile(r'neighbo|city ?limit|corporate|boundar|downtown|DDA|park|municipal|ward|precinct|historic|zoning|commission',re.I)
seen=set()
for t,u in layers:
    if not want.search(t or '') or u in seen: continue
    seen.add(u)
    if not re.search(r'/\d+$',u): continue
    try:
        r=S.get(u+'/query',params={'where':'1=1','outFields':'*','outSR':4326,'f':'geojson','returnGeometry':'true'},timeout=120)
        g=r.json(); n=len(g.get('features',[]))
        fn='geo/out/layer_'+re.sub(r'\W+','_',t)[:60]+'.geojson'
        json.dump(g,open(fn,'w')); L('SAVED',t,u,n,os.path.getsize(fn))
    except Exception as e: L('qerr',t,u,e)
