"""chk.py PAGE 'extra note or -' [edits...]
Marks a scanned page as checked against its image (2026-12-20) and applies edits:
  'old=>new'  whitespace-tolerant exact replacement, must match once; start old with ^ to anchor at a line start
  NUM=N       put the bare page number N back above the 'Page X of 718' footer (and say so in the note)
  MK=text|mark  prepend mark to the one line starting with text"""
import re,sys,glob
p=int(sys.argv[1]); extra=sys.argv[2]
for f in glob.glob('out/packet/*.txt'):
    s=open(f).read(); m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
    if m: break
else: raise SystemExit('no page')
b=m.group(2); notes=[]
for e in sys.argv[3:]:
    if e.startswith('NUM='):
        n=e[4:]; b2=re.sub(r'\n(Page \d+ of \d+\s*)$',lambda mm:f'\n{n}\n\n'+mm.group(1),b,count=1); assert b2!=b,e; b=b2
        notes.append(f'the bare page number "{n}" at the foot of the page was put back'); continue
    if e.startswith('MK='):
        t,mk=e[3:].split('|',1); L=b.split('\n'); h=[i for i,l in enumerate(L) if l.startswith(t)]; assert len(h)==1,(e,h)
        L[h[0]]=mk+' '+L[h[0]]; b='\n'.join(L); continue
    o,n=e.split('=>',1); o=o.replace('\\n','\n'); n=n.replace('\\n','\n')
    anc=o.startswith('^'); o=o[1:] if anc else o
    rx=(r'(?m)^' if anc else '')+r'\s+'.join(re.escape(x) for x in o.split())
    k=len(re.findall(rx,b)); assert k==1,(p,o,k); b=re.sub(rx,lambda _:n,b)
note='scanned page, text read by software, then checked against the page image on 2026-12-20'
for x in notes+([extra] if extra!='-' else []): note+='; '+x
b2=re.sub(r'^(\n?)\[scanned page, text read by software: may contain small errors\]',lambda mm:mm.group(1)+'['+note+']',b,count=1)
if b2==b:
    i=b.index(']\n'); b2=b[:i]+'; '+'; '.join(notes+([extra] if extra!='-' else []))+b[i:] if (notes or extra!='-') else b
s=s[:m.start(2)]+b2+s[m.end(2):]; open(f,'w').write(s); print('checked',p)
