"""thumbs.py PDF OUTPREFIX FIRST LAST [per_sheet=20]: tiny labelled thumbnails to spot maps"""
import sys,subprocess,os
from PIL import Image,ImageDraw
pdf,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); n=int(sys.argv[5]) if len(sys.argv)>5 else 20
tmp='/tmp/thumbs'; os.makedirs(tmp,exist_ok=True)
subprocess.run(['pdftoppm','-r','20','-png','-f',str(a),'-l',str(b),pdf,f'{tmp}/t'])
fs=sorted(os.listdir(tmp)); ims=[]
for f in fs:
    p=int(f.split('-')[1].split('.')[0]); im=Image.open(f'{tmp}/{f}').convert('RGB'); im.thumbnail((240,300))
    c=Image.new('RGB',(250,320),'white'); c.paste(im,(5,18)); ImageDraw.Draw(c).text((5,3),f'p{p}',fill='red'); ims.append((p,c))
ims.sort(); cols=5
for i in range(0,len(ims),n):
    grp=ims[i:i+n]; rows=(len(grp)+cols-1)//cols
    s=Image.new('RGB',(250*cols,320*rows),'white')
    for j,(p,im) in enumerate(grp): s.paste(im,((j%cols)*250,(j//cols)*320))
    s.save(f'{out}-{i//n+1}.png'); print(f'{out}-{i//n+1}.png')
for f in fs: os.remove(f'{tmp}/{f}')
