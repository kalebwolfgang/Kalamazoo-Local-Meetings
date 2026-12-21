import sys,subprocess
from PIL import Image
p=int(sys.argv[1]); r=int(sys.argv[2]) if len(sys.argv)>2 else 250
subprocess.run(f'pdftoppm -r {r} -gray -png -singlefile -f {p} -l {p} raw/packet.pdf /tmp/x{p}',shell=True,stderr=subprocess.DEVNULL)
im=Image.open(f'/tmp/x{p}.png'); w,h=im.size
im.crop((int(w*0.05),int(h*0.06),int(w*0.97),int(h*0.92))).save(f'pg/exb{p}.png')
