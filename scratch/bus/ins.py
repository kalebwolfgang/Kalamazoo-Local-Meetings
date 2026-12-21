"""ins.py PACKET_DIR PAGE 'after text' BLOCKFILE 'note' : insert BLOCKFILE after the line holding 'after text', and put note at the start of the page (or extend its bracket note)."""
import re,sys,glob
d,p,after,bf,note=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]
blk=open(bf).read().rstrip('\n')
for f in glob.glob(d+'/*.txt'):
    s=open(f).read(); m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
    if not m: continue
    b=m.group(2); lines=b.split('\n'); idx=[i for i,l in enumerate(lines) if after in l]
    assert len(idx)==1,(p,after,len(idx))
    lines.insert(idx[0]+1,blk); b='\n'.join(lines)
    if re.match(r'\s*\[',b):
        i=b.index(']\n'); b=b[:i]+'; '+note+b[i:]
    else: b='['+note+']\n'+b
    s=s[:m.start(2)]+b+s[m.end(2):]; open(f,'w').write(s); print('inserted',p); break
else: raise SystemExit('not found')
