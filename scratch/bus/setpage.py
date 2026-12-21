"""setpage.py PACKET_DIR PAGE TEXTFILE : replace a page's whole text (note line included) with TEXTFILE, then add the page's own footer 'Page N of 718'."""
import re,sys,glob
d,p,tf=sys.argv[1],int(sys.argv[2]),sys.argv[3]
body=open(tf).read().strip('\n')
for f in glob.glob(d+'/*.txt'):
    s=open(f).read(); m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
    if not m: continue
    old=m.group(2); foot=f'Page {p} of 718'
    import os
    assert os.environ.get('FORCE') or foot in old or f'Page{p}' in old,(p,'footer')
    new='\n'+body+'\n\n'+foot+'\n'
    s=s[:m.start(2)]+new+s[m.end(2):]; open(f,'w').write(s); print('set',p); break
else: raise SystemExit('no page')
