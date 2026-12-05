"""cmp_packet_pages.py NEW.pdf OLD.pdf FIRST LAST OFFSET : compare the text of pages FIRST..LAST of NEW.pdf with OLD.pdf pages (page - OFFSET), with "Page N of M" footers removed, and list the pages that differ. Use before tools/copy_typed_pages.py; compare scanned pages as images too."""
import sys,subprocess,re
a,b,lo,hi,off=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
def txt(pdf,p):
    t=subprocess.run(['pdftotext','-layout','-f',str(p),'-l',str(p),pdf,'-'],capture_output=True,text=True).stdout
    t=re.sub(r'Page \d+ of \d+','',t); return ' '.join(t.split())
bad=[]
for p in range(lo,hi+1):
    if txt(a,p)!=txt(b,p-off): bad.append(p)
print('differ:',bad)
