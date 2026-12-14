"""copychecked.py PACKET_DIR TOTAL DATE 'p:src_file:src_page' ... : put a checked page's text on a page of this packet (footer 'Page N of M' fixed, note replaced)"""
import re,sys,glob
d,TOT,DATE=sys.argv[1],sys.argv[2],sys.argv[3]
for spec in sys.argv[4:]:
    p,sf,sp=spec.split(':'); p=int(p); sp=int(sp)
    src=open(sf).read(); m=re.search(rf'--- packet page {sp} ---\n(.*?)(?=\n--- packet page |\Z)',src,re.S); body=m.group(1)
    body=re.sub(r'^\s*\[[^\]]*\]\n','\n',body,count=1)
    n=len(re.findall(rf'Page {sp} of \d+',body)); assert n==1,(p,n)
    body=re.sub(rf'Page {sp} of \d+',f'Page {p} of {TOT}',body)
    folder=sf.split('/')[-3]; dt=folder[:10]
    note=(f'[scanned page, text read by software, then checked against the page image on {DATE}: the wording matches, word for word, the checked copy of the same MDOT standard page '
          f'in the {dt} packet (page {sp}), apart from reading slips in this page\'s software text, so the checked text is used here with this page\'s own footer]')
    done=False
    for f in glob.glob(d+'/*.txt'):
        s=open(f).read(); mm=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
        if not mm: continue
        s=s[:mm.start(2)]+'\n'+note+'\n'+body.lstrip('\n')+s[mm.end(2):]
        open(f,'w').write(s); done=True; print('copied',p,'from',folder,sp)
    assert done,p
