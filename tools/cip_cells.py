# Read a CIP list PDF into one line per row with every number in its own column (blank cells kept).
# Usage: python3 tools/cip_cells.py CIP.pdf OUT.txt
# Lists with an ADOPTED column (the 2023 list has PRIOR, ADOPTED 2022, AMENDED 2022) get 9 cells per row on every page
# (ADOPTED blank on pages without it); lists without one keep 8 cells (Dec 4, 2026).
# Rows are read from just below the header's SOURCE line, so the first row under the header is not lost (Dec 4, 2026).
# CIP list PDF -> one line per row with every column in place (blank cells kept as empty)
import pdfplumber,re,sys,json
pdf=pdfplumber.open(sys.argv[1]); out=[]
def band(ws):
    # the header rows: from just above the first PRIOR word (top of page) to 20 points below it (Dec 4, 2026; the 2022 list's header sits lower)
    pr=[w['top'] for w in ws if w['text']=='PRIOR' and w['top']<260]
    return (min(pr)-10, min(pr)+20) if pr else (0, 140)
HASADOPT=False
for _p in pdf.pages:
    _ws=_p.extract_words(); _b=band(_ws)
    if any(w['text']=='ADOPTED' and _b[0]<=w['top']<=_b[1] for w in _ws): HASADOPT=True
NC=9 if HASADOPT else 8
HEAD=['PRIOR','AMENDED','Y1','Y2','Y3','Y4','Y5','TOTAL']
cent=None; X_START=245; X_FUND=292
NUM=re.compile(r'^(\(?[\d,]+\)?|[-‐]|#+)$')
for pn,p in enumerate(pdf.pages,1):
    ws=p.extract_words(keep_blank_chars=False,use_text_flow=False)
    # merge touching words on the same line
    ws.sort(key=lambda w:(round(w['top']),w['x0'])); m=[]
    for w in ws:
        if m and abs(m[-1]['top']-w['top'])<1.5 and w['x0']-m[-1]['x1']<0.8 and NUM.match(m[-1]['text']+w['text']) :
            m[-1]=dict(m[-1],text=m[-1]['text']+w['text'],x1=w['x1'])
        else: m.append(dict(w))
    ws=m
    hdr={}; B=band(ws); inb=lambda w: B[0]<=w['top']<=B[1]
    for w in ws:
        t=w['text']; c=(w['x0']+w['x1'])/2
        if t=='PRIOR' and inb(w): hdr['PRIOR']=c
        elif t=='AMENDED' and inb(w): hdr['AMENDED']=c
        elif t=='ADOPTED' and inb(w): hdr['ADOPTED']=c
        elif t=='TOTAL' and inb(w) and 'TOTAL' not in hdr: hdr['TOTAL']=c
        elif re.fullmatch(r'20\d\d',t) and inb(w) and w['x0']>440: hdr.setdefault('years',[]).append(c)
    if 'AMENDED' in hdr and 'years' in hdr:
        # "AMENDED 2023" (2024 list) puts a year word right after AMENDED: it is not a year column
        hdr['years']=[y for y in hdr['years'] if y-hdr['AMENDED']>45]
    for w in ws:
        if inb(w) and w['text'] in ('START','FUNDING'): hdr[w['text']]=w['x0']
    if 'PRIOR' in hdr and len(hdr.get('years',[]))>=5:
        ys=sorted(hdr['years'])[:5]
        X_START=max(245, hdr.get('START',255)-10); X_FUND=min(292, hdr.get('FUNDING',302)-10); cent=[hdr['PRIOR']]+([hdr.get('ADOPTED',-999)] if HASADOPT else [])+[hdr['AMENDED']]+ys+[hdr['TOTAL']]
        src=[w['top'] for w in ws if inb(w) and w['text']=='SOURCE']; hb=min(src) if src else 118
        out.append(f'--- page {pn} --- columns at '+','.join(str(round(x)) for x in cent))
    else: out.append(f'--- page {pn} ---')
    hashdr='columns' in out[-1]
    rows=[]
    for w in sorted(ws,key=lambda w:w['top']):
        if rows and abs(w['top']-rows[-1][0])<3.5: rows[-1][1].append(w)
        else: rows.append([w['top'],[w]])
    for top,r in rows:
        r=sorted(r,key=lambda w:w['x0'])
        if cent is None: continue
        if hashdr and top<=hb+2: continue
        cells=['']*NC; left=[]
        for w in r:
            c=(w['x0']+w['x1'])/2
            if w['x0']>cent[0]-30 and NUM.match(w['text']):
                i=min(range(NC),key=lambda j:abs(cent[j]-c))
                cells[i]=(cells[i]+' '+w['text'].replace('\u2010','-')).strip()
            else: left.append(w)
        if not any(cells): out.append(' '.join(w['text'] for w in left)); continue
        code=left[0]['text'] if left and re.match(r'^[a-z]{3}\d|^[a-z]{3}0\d|^\d{3}-\d{3}$|^[a-z]{3}\d',left[0]['text']) else ''
        rest=left[1:] if code else left
        if not code and rest and rest[0]['text'].upper().startswith('TOTAL'):
            name=' '.join(w['text'] for w in rest); start=fund=''
        elif not code:
            name=' '.join(w['text'] for w in rest if w['x0']<X_FUND); start=''; fund=' '.join(w['text'] for w in rest if w['x0']>=X_FUND)
        else:
            name=' '.join(w['text'] for w in rest if w['x0']<X_START)
            start=' '.join(w['text'] for w in rest if X_START<=w['x0']<X_FUND)
            fund=' '.join(w['text'] for w in rest if w['x0']>=X_FUND)
        parts=([code] if code else [])+[name]+([start] if start else [])+([fund] if fund else [])
        out.append(' | '.join(parts+cells))
open(sys.argv[2],'w').write('\n'.join(out)+'\n')
# Self-check (Dec 4, 2026): list project lines that pdftotext sees but this reading lost, and cells that are not plain numbers.
import subprocess
got = open(sys.argv[2]).read(); lost = 0; odd = 0
for pn in range(1, len(pdf.pages) + 1):
    t = subprocess.run(['pdftotext', '-layout', '-f', str(pn), '-l', str(pn), sys.argv[1], '-'], capture_output=True, text=True).stdout
    for l in t.splitlines():
        mm = re.match(r'\s*([a-z]{3}\d{2}[\dx]{5}|\d{3}-\d{3})\s+(.*?)\s{2,}', l)
        if mm and sum(1 for g in got.splitlines() if g.startswith(mm.group(1) + ' | ')) < sum(1 for g in t.splitlines() if re.match(r'\s*' + re.escape(mm.group(1)) + r'\s', g)):
            print(f'CHECK page {pn}: line may be lost: {l.strip()[:110]}'); lost += 1
for l in got.splitlines():
    p_ = l.split(' | ')
    if len(p_) > NC:
        for x in p_[-NC:]:
            x = x.strip()
            if x and not re.fullmatch(r'-|‐|#+|\(?[\d,]+\)?', x): print(f'CHECK odd cell {x!r}: {l[:110]}'); odd += 1
print(f'{NC} cells per row; {lost} lines to check against pdftotext; {odd} odd cells')
