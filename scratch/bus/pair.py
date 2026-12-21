import sys,subprocess
from PIL import Image
out=sys.argv[1]; r=int(sys.argv[2]); ps=sys.argv[3:]; ims=[]
for p in ps:
    subprocess.run(f'pdftoppm -r {r} -png -singlefile -f {p} -l {p} raw/packet.pdf /tmp/q{p}',shell=True,stderr=subprocess.DEVNULL)
    ims.append(Image.open(f'/tmp/q{p}.png'))
W=sum(i.width for i in ims)+10*len(ims); c=Image.new('RGB',(W,max(i.height for i in ims)),'white'); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+10
c.save(out)
