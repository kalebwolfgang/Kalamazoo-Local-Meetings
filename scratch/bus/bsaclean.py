"""bsaclean.py PACKET_DIR PAGE 'ADDRESS' [NOTE] : clean the software text of a BS&A online property record page (photo noise, stray marks, pop-up lines) and mark it checked."""
import re,sys,glob
d,p,addr=sys.argv[1],int(sys.argv[2]),sys.argv[3]; extra=sys.argv[4] if len(sys.argv)>4 else ''
old='[scanned page, text read by software: may contain small errors]'
note='[scanned page, text read by software, then checked against the page image on 2026-12-20; a printout of the BS&A online property record; the house photo is noted in brackets and lines the software garbled around it were cleaned up'+(('; '+extra) if extra else '')+']'
for f in glob.glob(d+'/*.txt'):
    s=open(f).read(); m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
    if not m: continue
    L=m.group(2).split('\n'); out=[]
    for l in L:
        if l==old: out.append(note); continue
        if '(Property Address)' in l: l=(addr if 'MI 4' in addr else addr+' KALAMAZOO, MI 49001')+' (Property Address)' if addr else l
        elif 'Property Owner:' in l: l='[photo] Property Owner:'+l.split('Property Owner:',1)[1]
        elif 'Summary Information' in l: l='Summary Information'
        elif '> Residential Building Summary' in l: l='> '+l.split('> ',1)[1]
        elif re.search(r'- (Year Built|Full Baths|Sq\. Feet)',l): l=l[re.search(r'- (Year Built|Full Baths|Sq\. Feet)',l).start():]
        elif '> Utility Billing' in l: l=l[l.index('> Utility'):]
        elif re.search(r'age: [\d.,]+ ft Average Depth',l): l='[partly hidden by the pop-up: Total Front]age:'+l.split('age:',1)[1]
        l=re.sub(r'(Name Change|of Parent|Instrument) *[=|] *',r'\1 ',l)
        l=l.replace('—_No Data','No Data').replace('Vo Data','No Data').replace('EASO','EAS0')
        l=re.sub(r'RESIDENTIAL-(IMPROVED|VACANT) — ',r'RESIDENTIAL-\1 ',l)
        l=re.sub(r'Terms of Use\. *[x×*] *[\]|]?\s*$','Terms of Use. ×',l)
        out.append(l)
    b='\n'.join(out); assert note in b,(p,'no note')
    s=s[:m.start(2)]+b+s[m.end(2):]; open(f,'w').write(s); print('cleaned',p); break
