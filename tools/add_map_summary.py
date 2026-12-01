"""add_map_summary.py PACKET_TXT summaries.json : add a "Summary:" line (and a [map page: ...] note when the page has no bracket note) after each page listed in the JSON ({"page": "summary text"}). Run it once per file: it does not check for an existing summary."""
import sys,json,re
f=sys.argv[1]; S={int(k):v for k,v in json.load(open(sys.argv[2])).items()}
L=open(f,encoding='utf-8').read().split('\n'); out=[]; i=0; done=[]
while i<len(L):
    out.append(L[i]); m=re.match(r'--- packet page (\d+) ---$',L[i])
    if m and int(m.group(1)) in S:
        p=int(m.group(1)); j=i+1
        while j<len(L) and L[j].strip()=='' : j+=1
        if j<len(L) and L[j].startswith('['):
            # existing bracket note: keep it, add summary after it
            out+=L[i+1:j+1]; out+=['',f'Summary: {S[p]}']; i=j
        else:
            out+=['','[map page: the summary below was written by hand from the page image; the text after it is from the PDF.]','',f'Summary: {S[p]}']
        done.append(p)
    i+=1
open(f,'w',encoding='utf-8').write('\n'.join(out))
print('added',len(done),'missing',sorted(set(S)-set(done)))
