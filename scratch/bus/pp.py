import re,sys,glob
for a in sys.argv[1:]:
    p=int(a)
    for f in glob.glob('out/packet/*.txt'):
        s=open(f).read(); m=re.search(rf'--- packet page {p} ---\n(.*?)(?=\n--- packet page |\Z)',s,re.S)
        if m: print('=====',p); print(m.group(1)); break
