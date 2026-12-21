"""cmp2.py PAGE [PAGE...]: word diff between the page's current text and a second text reading (ocr2/PAGE.txt, 300 dpi, psm 4)."""
import re,sys,glob,difflib
S={}
for f in glob.glob('out/packet/*.txt'):
    s=open(f).read()
    for m in re.finditer(r'--- packet page (\d+) ---\n(.*?)(?=\n--- packet page |\Z)',s,re.S): S[int(m.group(1))]=m.group(2)
T=lambda t:re.findall(r"[A-Za-z0-9$%&'’.,:;()/#\-]+",t)
for a in sys.argv[1:]:
    p=int(a); cur=re.sub(r'^\s*\[[^\]]*\]\n','',S[p]); o=open(f'ocr2/{p}.txt').read()
    x=T(cur); y=T(o); sm=difflib.SequenceMatcher(None,x,y,autojunk=False)
    d=[(' '.join(x[i1:i2]),' '.join(y[j1:j2])) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
    print(f'=== {p}: {len(x)} words, ratio {sm.ratio():.2f}, {len(d)} diffs')
    for u,v in d[:60]: print(f'   [{u}] || [{v}]')
