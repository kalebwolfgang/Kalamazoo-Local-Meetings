"""mk.py PAGE...: suggest list markers and bare page numbers that the second reading (ocr2) has and the page text lacks.
mk.py --apply PAGE 'line start=>MARKER' ... : prepend MARKER to the line starting with that text; 'NUM=N' adds a bare page number above the footer."""
import re,sys,glob
FILES={}
def load():
    for f in glob.glob('out/packet/*.txt'):
        s=open(f).read()
        for m in re.finditer(r'--- packet page (\d+) ---\n',s): FILES[int(m.group(1))]=f
load()
def body(p):
    s=open(FILES[p]).read(); m=re.search(rf'--- packet page {p} ---\n(.*?)(?=\n--- packet page |\Z)',s,re.S); return s,m
MK=re.compile(r'^\s*((?:[IVXLivxl1|]{1,5}[.,]|[A-Za-z][.,]|\d{1,2}[.,]|\(\w{1,3}\)|[ivx]+\))\s+)(.*)$')
norm=lambda t:re.sub(r'[^a-z0-9]','',t.lower())[:30]
if sys.argv[1]!='--apply':
    for a in sys.argv[1:]:
        p=int(a); s,m=body(p); cur=m.group(1).split('\n'); o=open(f'ocr2/{p}.txt').read().split('\n')
        out=[]
        cn={norm(l):l for l in cur if norm(l)}
        for l in o:
            mm=MK.match(l)
            if mm and norm(mm.group(2)) in cn and len(norm(mm.group(2)))>=8:
                c=cn[norm(mm.group(2))]
                if not MK.match(c) : out.append(f'   "{c[:40]}" <= {mm.group(1).strip()}')
        nums=[l.strip() for l in o[-4:] if re.fullmatch(r'\d{1,3}',l.strip())]
        tail='\n'.join(cur[-4:])
        if nums and not re.search(rf'(^|\n){nums[-1]}\n',tail): out.append(f'   bare page number {nums[-1]}')
        print(f'== {p}'); print('\n'.join(out))
else:
    p=int(sys.argv[2]); s,m=body(p); b=m.group(1)
    for spec in sys.argv[3:]:
        if spec.startswith('NUM='):
            n=spec[4:]; b2=re.sub(r'\n(Page \d+ of \d+\s*)$',rf'\n{n}\n\n\1',b.rstrip('\n'))+'\n'*(len(b)-len(b.rstrip('\n')))
            assert b2!=b,spec; b=b2; continue
        start,mk=spec.split('=>'); 
        lines=b.split('\n'); hits=[i for i,l in enumerate(lines) if l.startswith(start)]
        assert len(hits)==1,(spec,hits); lines[hits[0]]=mk+' '+lines[hits[0]]; b='\n'.join(lines)
    s=s[:m.start(1)]+b+s[m.end(1):]; open(FILES[p],'w').write(s); print('applied',p)
