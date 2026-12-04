# Match text-recognition lines of capital program pictures to CIP list rows made by tools/cip_cells.py.
# Usage: python3 tools/cip_match.py CELLS.txt OUT.json OCR1.txt [OCR2.txt ...]
# Each output line is the matching CIP row ("code | name | start | fund | 8 cells"), "TEXT: ..." for a heading,
# or "CHECK: ..." for a line to check against the picture by eye.
import re,sys,difflib,json
DASH=re.compile(r'(?<=\s)[=:.~\u2014;‘’\'_,|-]{1,3}(?=\s|$)')
def clean_ocr(l):
    l=' '+l.strip()+' '
    for _ in range(3): l=DASH.sub(' - ',l)
    l=re.sub(r'\s+',' ',l).strip()
    l=re.sub(r'_(?=\d)','',l)
    l=re.sub(r'^(\S*\d\S*) - (?=[A-Za-z])',r'\1 ',l)
    return l
def amts(s): return re.findall(r'(?<![\w.#(/-])(-|\(?\d{1,3}(?:,\d{3})+\)?)(?![\w.)/-])', s)
def name(s): return re.sub(r'[^A-Z]','',re.sub(r'\b\d[\d,]*\b|\s-\s',' ',s.upper().replace('0','O')))
ALL=open(sys.argv[1]).read().splitlines()
ref=[l for l in ALL if ' | ' in l]
# 9 cells when cip_cells.py found an ADOPTED column (9 column positions on a page line), else 8
NC=9 if any(l.startswith('--- page') and 'columns at' in l and len(l.split('columns at')[1].split(','))==9 for l in ALL) else 8
def cells(l):
    p=l.split(' | '); return p[-NC:], p[:-NC]
R=[]
for l in ref:
    c,lab=cells(l); R.append((l,[x for x in c if x],name(l.replace(' | ',' '))))
out={}
for f in sys.argv[3:]:
    lines=[];flags=0
    for raw in open(f):
        if not raw.strip(): continue
        l=clean_ocr(raw); nm=name(l)
        a=[]
        for t in reversed(l.split()):
            if re.fullmatch(r'-|\(?\d{1,3}(?:,\d{3})+\)?',t): a.insert(0,t)
            else: break
        best=None;br=0
        for r,ra,rn in R:
            if len(a)!=len(ra) or any(x!=y and not y.startswith('#') for x,y in zip(a,ra)): continue
            oc=bool(re.match(r'^\S*\d{4}|^[a-zA-Z]{3}[0O]\S|^\d{3}-\d{3}\b',l)); rc=bool(re.match(r'^(##)?[a-z]{3}\S*\s\|',r) or re.match(r'^\d{3}-\d{3} \|',r))
            if oc!=rc: continue
            ratio=difflib.SequenceMatcher(None,nm,rn).ratio()
            if ratio>br: br,best=ratio,r
        if best and br>=0.8 and a: lines.append(best)
        elif not a and len(l)<90: lines.append('TEXT: '+l)
        else: lines.append('CHECK: '+l); flags+=1
    out[f]=lines; print(f'== {f}: {len(lines)} lines, {flags} to check')
json.dump(out,open(sys.argv[2],'w'),indent=1)
