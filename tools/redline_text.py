"""redline_text.py PDF PAGE : print a redline page (red = new wording, struck through = removed) with [added: ...] and [removed: ...] marks, worked out from text colors and strike-through lines (pdfplumber). Check the result against the page image. Written Dec 5, 2026 (Jul 20, 2026 CoW D1)."""
import pdfplumber,sys
pdf=pdfplumber.open(sys.argv[1]) if __name__=='__main__' else None
def status(w,strikes):
    for (x0,x1,y) in strikes:
        if w['x0']>=x0-1 and w['x1']<=x1+1 and w['top']<y<w['bottom']: return 'removed'
    c=w['non_stroking_color']
    if c and len(c)==3 and c[0]>0.5 and c[1]<0.2 and c[2]<0.2: return 'added'
    return 'plain'
def page_text(i):
    pg=pdf.pages[i]
    strikes=[(l['x0'],l['x1'],l['top']) for l in pg.lines+pg.rects if abs(l['top']-l['bottom'])<1.5 and l['x1']-l['x0']>5]
    ws=pg.extract_words(extra_attrs=['non_stroking_color'])
    # merge mid-word attribute splits: words touching (gap<0.5) on same line
    lines=[]
    for w in sorted(ws,key=lambda w:(round(w['top']),w['x0'])):
        if lines and abs(lines[-1][0]-w['top'])<3: lines[-1][1].append(w)
        else: lines.append([w['top'],[w]])
    out=[]; cur='plain'; ptop=None
    for top,lw in lines:
        if ptop is not None and top-ptop>20: out.append('')
        ptop=top
        lw.sort(key=lambda w:w['x0'])
        s=' '*max(0,int((lw[0]['x0']-72)/5.5)); prev=None
        for w in lw:
            st=status(w,strikes)
            gap = '' if prev is None else (' ' if w['x0']-prev['x1']>0.8 else '')
            if prev is not None and w['x0']-prev['x1']>40: gap=' '*int((w['x0']-prev['x1'])/5.5)
            if st!=cur:
                if cur!='plain':
                    if s.strip()=='':
                        k=max(j for j,l in enumerate(out) if l.strip()); out[k]=out[k].rstrip()+']'
                    else: s=s.rstrip()+']'
                s+=gap+('['+st+': ' if st!='plain' else '')
                gap=''; cur=st
            s+=gap+w['text']; prev=w
        out.append(s)
    if cur!='plain': out[-1]+=']'; cur='plain'
    return '\n'.join(out)
if __name__=='__main__':
    print(page_text(int(sys.argv[2])-1))
