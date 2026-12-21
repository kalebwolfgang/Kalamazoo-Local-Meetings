"""addnote.py PACKET_DIR PAGE TEXT ['old=>new'...]: add TEXT at the end of the page's first [bracket] note, and apply exact replacements on that page."""
import re,sys,glob
d,p,txt=sys.argv[1],int(sys.argv[2]),sys.argv[3]
for f in glob.glob(d+'/*.txt'):
    s=open(f).read(); m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
    if not m: continue
    b=m.group(2); i=b.index(']\n')
    if txt: b=b[:i]+'; '+txt+b[i:]
    for rep in sys.argv[4:]:
        o,n=rep.split('=>',1); o=o.replace('\\n','\n'); n=n.replace('\\n','\n'); assert b.count(o)==1,(p,o,b.count(o)); b=b.replace(o,n)
    s=s[:m.start(2)]+b+s[m.end(2):]; open(f,'w').write(s); print('noted',p); break
else: raise SystemExit(f'page {p} not found')
