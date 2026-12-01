"""build_minutes.py DRAFT HEADER OUT DOCNUM ["old=>new" ...] : make minutes.txt from a min2txt.py draft plus a header file, applying exact one-time replacements, and end with the document number."""
import sys,re
d=open(sys.argv[1],encoding='utf-8').read(); h=open(sys.argv[2],encoding='utf-8').read().rstrip('\n')
for rep in sys.argv[5:]:
    o,n=rep.split('=>',1); o=o.replace('\\n','\n'); n=n.replace('\\n','\n')
    assert d.count(o)==1, ('not unique/found',o,d.count(o)); d=d.replace(o,n)
d=d.replace('Scott A. Borling City Clerk','Scott A. Borling\nCity Clerk')
d=d.rstrip('\n')+('\n\n'+sys.argv[4] if sys.argv[4] else '')
open(sys.argv[3],'w',encoding='utf-8').write(h+'\n\n'+d.lstrip('\n')+'\n')
