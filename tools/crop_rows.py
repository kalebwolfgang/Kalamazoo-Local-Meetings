"""crop_rows.py PICTURE OUT.png "label 1" "label 2" ... (saved Dec 4, 2026)

Finds the picture rows whose recognized text contains each label (first match, case ignored) and stacks those rows,
three times enlarged, into one image, so single table rows can be checked by eye (blank cells, dashes, digits).
Prints "not found LABEL" for a label it cannot find; try a shorter or different word from the same row."""
import sys, subprocess, csv, io, tempfile, os
from PIL import Image
src, out, labels = sys.argv[1], sys.argv[2], sys.argv[3:]
im = Image.open(src).convert('L'); W, H = im.size; big = im.resize((W * 3, H * 3), Image.LANCZOS)
tmp = os.path.join(tempfile.mkdtemp(), 'big.png'); big.save(tmp)
tsv = subprocess.run(['tesseract', tmp, '-', '--psm', '6', 'tsv'], capture_output=True, text=True).stdout
lines = {}
for r in csv.DictReader(io.StringIO(tsv), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['text'] and r['text'].strip():
        key = (r['block_num'], r['par_num'], r['line_num'])
        t, tp, bt = lines.get(key, ('', 10 ** 9, 0))
        lines[key] = (t + ' ' + r['text'], min(tp, int(r['top'])), max(bt, int(r['top']) + int(r['height'])))
pieces = []
for lab in labels:
    for t, tp, bt in lines.values():
        if lab.upper() in t.upper():
            pieces.append(big.crop((0, max(0, tp - 12), W * 3, bt + 12))); break
    else: print('not found', lab)
if not pieces: sys.exit('nothing found')
hh = sum(p.size[1] for p in pieces); img = Image.new('L', (W * 3, hh + 6 * len(pieces)), 255); y = 0
for p in pieces: img.paste(p, (0, y)); y += p.size[1] + 6
img = img.resize((img.size[0] * 2 // 3, img.size[1] * 2 // 3)); img.save(out); print(img.size)
