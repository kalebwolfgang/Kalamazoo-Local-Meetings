"""strips.py OUT.png FRAC PAGE...: left FRAC of each page at 110 dpi, side by side."""
import sys,subprocess
from PIL import Image
out,frac=sys.argv[1],float(sys.argv[2]); ims=[]
for p in sys.argv[3:]:
    subprocess.run(f'pdftoppm -r 110 -gray -png -singlefile -f {p} -l {p} raw/packet.pdf /tmp/s{p}',shell=True,stderr=subprocess.DEVNULL)
    im=Image.open(f'/tmp/s{p}.png'); ims.append(im.crop((0,0,int(im.width*frac),im.height)))
W=sum(i.width for i in ims)+10*len(ims); H=max(i.height for i in ims)
c=Image.new('L',(W,H),255); x=0
for i in ims: c.paste(i,(x,0)); x+=i.width+10
c.save(out)
