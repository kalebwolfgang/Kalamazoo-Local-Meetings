"""pagefix.py PACKET_DIR PAGE NOTE ['old=>new' ...] : fix software misreadings on one scanned packet page and mark it checked.
Each old=>new is an exact replacement inside that page only (\n for line breaks; blank lines between are allowed) and must match once.
The "[scanned page, text read by software: may contain small errors]" note becomes
"[scanned page, text read by software, then checked against the page image on TODAY; NOTE]" (NOTE may be '').
With no replacements it only marks the page checked. Set CHECKED=YYYY-MM-DD to use another date."""
import sys,glob,re,os,datetime
d,p,note=sys.argv[1],int(sys.argv[2]),sys.argv[3]
old='[scanned page, text read by software: may contain small errors]'
new='[scanned page, text read by software, then checked against the page image on '+os.environ.get('CHECKED',datetime.date.today().isoformat())+(('; '+note) if note else '')+']'
for f in glob.glob(d+'/*.txt'):
    s=open(f,encoding='utf-8').read()
    m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
    if not m: continue
    body=m.group(2)
    for rep in sys.argv[4:]:
        o,n=rep.split('=>',1); o=o.replace('\\n','\n'); n=n.replace('\\n','\n')
        rx=r'\n[ \t]*(?:\n[ \t]*)*'.join(re.escape(x) for x in o.split('\n'))
        k=len(re.findall(rx,body)); assert k==1,(p,o,k); body=re.sub(rx,lambda _:n,body)
    assert old in body,(p,'no bracket'); body=body.replace(old,new)
    s=s[:m.start(2)]+body+s[m.end(2):]; open(f,'w',encoding='utf-8').write(s); print('fixed',p); break
else: print('NOT FOUND',p)
