"""textfix.py PACKET_DIR PAGE NOTE ['old=>new'...]: for a page with a text layer, add a [bracket] note at the top (or extend the existing one) and apply exact replacements (whitespace-tolerant)."""
import re,sys,glob
d,p,note=sys.argv[1],int(sys.argv[2]),sys.argv[3]
for f in glob.glob(d+'/*.txt'):
    s=open(f).read(); m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
    if not m: continue
    b=m.group(2)
    for rep in sys.argv[4:]:
        o,n=rep.split('=>',1); o=o.replace('\\n','\n'); n=n.replace('\\n','\n')
        rx=r'\s+'.join(re.escape(x) for x in o.split())
        k=len(re.findall(rx,b)); assert k==1,(p,o,k); b=re.sub(rx,lambda _:n,b)
    if note:
        if b.lstrip('\n').startswith('['):
            i=b.index(']\n'); b=b[:i]+'; '+note+b[i:]
        else: b='\n['+note+']\n'+b
    s=s[:m.start(2)]+b+s[m.end(2):]; open(f,'w').write(s); print('fixed',p); break
else: raise SystemExit('no page')
