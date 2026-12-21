"""prep.py PACKET_DIR PAGE NOTE : put NOTE (one or more lines) at the start of a page that has no bracket note."""
import re,sys,glob
d,p,note=sys.argv[1],int(sys.argv[2]),sys.argv[3]
for f in glob.glob(d+'/*.txt'):
    s=open(f).read(); m=re.search(rf'--- packet page {p} ---\n',s)
    if not m: continue
    s=s[:m.end()]+note+'\n'+s[m.end():]; open(f,'w').write(s); print('prepended',p); break
else: raise SystemExit('not found')
