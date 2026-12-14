"""bestchecked.py PACKET_DIR PAGES : best checked page (scanned+checked, or text layer) in committed packets, with word diff"""
import re,glob,sys,difflib
d=sys.argv[1]; pages=set()
for part in sys.argv[2].split(','):
    a,_,b=part.partition('-'); pages.update(range(int(a),int(b or a)+1))
def pages_of(f): return {int(m.group(1)):m.group(2) for m in re.finditer(r'--- packet page (\d+) ---\n(.*?)(?=\n--- packet page |\Z)',open(f).read(),re.S)}
W=lambda t:set(re.findall(r'[a-z0-9$,.]{3,}',t.lower()))
T=lambda t:re.findall(r"[A-Za-z0-9$%&'’.,:;()/#\-]+",re.sub(r'^\[.*?\]\n','',t))
mine={}
for f in glob.glob(d+'/*.txt'):
    for p,t in pages_of(f).items():
        if p in pages: mine[p]=t
idx={}
for f in glob.glob('/home/claude/kalamazoo-local-meetings/kalamazoo-city/city-commission/20*/*/packet/*.txt'):
    for p,t in pages_of(f).items():
        if 'may contain small errors' in t[:200]: continue
        w=W(t)
        if len(w)>=15: idx[(f,p)]=(w,t)
for p in sorted(mine):
    w=W(mine[p]); best=max(idx,key=lambda k:len(w&idx[k][0])/len(w|idx[k][0])); s=len(w&idx[best][0])/len(w|idx[best][0])
    a=T(mine[p]); b=T(idx[best][1]); sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    diffs=[f"{' '.join(a[i1:i2])} || {' '.join(b[j1:j2])}" for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
    print(f'=== {p} best {best[0].split("/")[-3]} p{best[1]} {s:.2f} diffs {len(diffs)}')
    for x in diffs[:40]: print('    '+x)
