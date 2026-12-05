"""pdfbudget_hidden_lines.py TXT_DIR OCR_DIR [FIRST LAST]: text layer lines with 2 or more amounts (4+ digits) that no line of the page image's text recognition matches (at least half of the amounts in the same order).
Catches a whole line of hidden text that repeats amounts found elsewhere on the page (2019 PDF page 129, line 2), which pdfbudget_hidden.py cannot. Crop each hit and look; most are recognition misses."""
import re, sys, os
NUM = re.compile(r'\d[\d,]{3,}')
def seq(l): return [x.replace(',', '') for x in NUM.findall(l) if len(x.replace(',', '')) >= 4]
def match(a, b):
    i = 0; n = 0
    for x in b:
        if i < len(a) and x == a[i]: i += 1; n += 1
        elif x in a[i:]: i = a.index(x, i) + 1; n += 1
    return n
t, o = sys.argv[1], sys.argv[2]
a0, b0 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 9999)
for p in range(a0, b0 + 1):
    tf, of = f'{t}/{p:03d}.txt', f'{o}/{p:03d}.txt'
    if not (os.path.exists(tf) and os.path.exists(of)): continue
    ol = [seq(l) for l in open(of, encoding='utf-8').read().split('\n')]
    for n, l in enumerate(open(tf, encoding='utf-8').read().split('\n'), 1):
        s = seq(l)
        if len(s) < 2: continue
        best = max((match(s, x) for x in ol), default=0)
        if best * 2 < len(s): print(p, n, f'{best}/{len(s)}', l.strip()[:150])
