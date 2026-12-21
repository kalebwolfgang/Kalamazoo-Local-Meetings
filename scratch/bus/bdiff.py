import re,sys,glob,difflib
S={}
for f in glob.glob('out/packet/*.txt'):
    s=open(f).read()
    for m in re.finditer(r'--- packet page (\d+) ---\n(.*?)(?=\n--- packet page |\Z)',s,re.S): S[int(m.group(1))]=m.group(2)
T=lambda t:re.findall(r"\S+",re.sub(r'^\s*\[[^\]]*\]\n','',t))
ref,pages=int(sys.argv[1]),sys.argv[2:]
for a in pages:
    p=int(a); x=T(S[ref]); y=T(S[p]); sm=difflib.SequenceMatcher(None,x,y,autojunk=False)
    d=[(' '.join(x[i1:i2]),' '.join(y[j1:j2])) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
    print(f'=== {ref} vs {p}: ratio {sm.ratio():.3f}, {len(d)} diffs')
    for u,v in d: print(f'   [{u}] || [{v}]')
