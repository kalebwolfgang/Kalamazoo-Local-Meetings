# Read a CIP list PDF into one line per row with every number in its own column (blank cells kept).
# Usage: python3 tools/cip_cells.py CIP.pdf OUT.txt
# CIP list PDF -> one line per row with every column in place (blank cells kept as empty)
import pdfplumber,re,sys,json
pdf=pdfplumber.open(sys.argv[1]); out=[]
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
    hdr={}
    for w in ws:
        t=w['text']; c=(w['x0']+w['x1'])/2
        if t=='PRIOR': hdr['PRIOR']=c
        elif t=='AMENDED': hdr['AMENDED']=c
        elif t=='TOTAL' and w['top']<140 and 'TOTAL' not in hdr: hdr['TOTAL']=c
        elif re.fullmatch(r'20\d\d',t) and w['top']<140 and w['x0']>440: hdr.setdefault('years',[]).append(c)
    if 'AMENDED' in hdr and 'years' in hdr:
        # "AMENDED 2023" (2024 list) puts a year word right after AMENDED: it is not a year column
        hdr['years']=[y for y in hdr['years'] if y-hdr['AMENDED']>45]
    for w in ws:
        if w['top']<140 and w['text'] in ('START','FUNDING'): hdr[w['text']]=w['x0']
    if 'PRIOR' in hdr and len(hdr.get('years',[]))>=5:
        ys=sorted(hdr['years'])[:5]
        X_START=max(245, hdr.get('START',255)-10); X_FUND=min(292, hdr.get('FUNDING',302)-10); cent=[hdr['PRIOR'],hdr['AMENDED']]+ys+[hdr['TOTAL']]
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
        if hashdr and top<120: continue
        cells=['']*8; left=[]
        for w in r:
            c=(w['x0']+w['x1'])/2
            if w['x0']>cent[0]-30 and NUM.match(w['text']):
                i=min(range(8),key=lambda j:abs(cent[j]-c))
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
