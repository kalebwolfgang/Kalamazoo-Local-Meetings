"""pdfbudget_crop.py PDF PAGE "search text" OUT.png [points_above points_below]: crop the full page width around the first match, at 200 dpi, to check a line by eye.
Note: on pages whose PDF coordinates do not match the rendering (2020 PDF page 60, landscape), crop the rendered page by hand instead."""
import sys, glob, subprocess, pdfplumber
from PIL import Image
pdf, pno, q, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
up = float(sys.argv[5]) if len(sys.argv) > 5 else 15; dn = float(sys.argv[6]) if len(sys.argv) > 6 else 30
p = pdfplumber.open(pdf).pages[pno - 1]
hits = p.search(q)
if not hits: sys.exit('not found')
t = hits[0]['top']
[__import__('os').remove(x) for x in glob.glob('/tmp/pdfbudget_crop-*.png')]
subprocess.run(['pdftoppm', '-r', '200', '-png', '-f', str(pno), '-l', str(pno), pdf, '/tmp/pdfbudget_crop'])
f = sorted(glob.glob('/tmp/pdfbudget_crop-*.png'))[-1]
im = Image.open(f); s = 200 / 72
im.crop((0, max(0, int((t - up) * s)), im.width, int((t + dn) * s))).save(out)
