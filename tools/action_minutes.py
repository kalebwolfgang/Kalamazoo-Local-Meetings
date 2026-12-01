"""action_minutes.py minutes.pdf : print the body of minutes.txt for text-layer action minutes (page markers from "Page N of M"; page 1 is unnumbered). Check the result against the page images."""
import sys,subprocess,re
pdf=sys.argv[1]
n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',pdf],capture_output=True,text=True).stdout).group(1))
out=[]
for p in range(1,n+1):
    t=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout
    m=re.search(r'Page (\d+) of \d+',t); num=m.group(1) if m else str(p)
    t=re.sub(r'\n\s*Page \d+ of \d+\s*\n?','\n',t)
    out.append(f'--- page {num} ---\n')
    paras=[];cur=[]
    for line in t.split('\n'):
        s=line.strip()
        if not s:
            if cur: paras.append(cur); cur=[]
            continue
        bullet=re.match(r'^(-|•)\s+',s)
        if bullet and cur: paras.append(cur); cur=[]
        if re.match(r'^(AYES|NAYS):',s) and cur: paras.append(cur); cur=[]
        cur.append(s)
    if cur: paras.append(cur)
    for pa in paras:
        txt=' '.join(pa); txt=re.sub(r'\s{2,}',' ',txt); txt=re.sub(r'^•\s*','- ',txt)
        out.append(txt+'\n')
print('\n'.join(out))
