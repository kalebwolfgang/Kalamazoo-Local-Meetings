"""resummarize.py PACKET_DIR SUMMARIES.json : replace the existing "Summary:" line of each page listed in the JSON ({"page": "new summary"}); stops if a page has no Summary line (use add_map_summary.py for a first summary)."""
import sys,re,glob,json
d=sys.argv[1]; S={int(k):v for k,v in json.load(open(sys.argv[2])).items()}
for f in glob.glob(d+'/*.txt'):
    s=open(f,encoding='utf-8').read(); ch=False
    for p,new in S.items():
        m=re.search(rf'(--- packet page {p} ---\n)(.*?)(?=\n--- packet page \d+ ---|\Z)',s,re.S)
        if not m: continue
        b=m.group(2); b2,n=re.subn(r'^Summary: .*$',lambda _:'Summary: '+new,b,count=1,flags=re.M)
        assert n==1,(p,f); s=s[:m.start(2)]+b2+s[m.end(2):]; ch=True; print('resummarized',p)
    if ch: open(f,'w',encoding='utf-8').write(s)
