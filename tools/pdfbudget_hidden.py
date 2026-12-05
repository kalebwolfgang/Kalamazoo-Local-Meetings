"""pdfbudget_hidden.py TXT_DIR OCR_DIR [FIRST LAST]: numbers of 4+ digits in the PDF text layer (TXT_DIR/NNN.txt) that text recognition of the page image (OCR_DIR/NNN.txt) does not see.
Most hits are recognition misses (years in white header text, chart labels); crop each one and look. A real hit is text that is in the PDF but hidden on the page (2020 PDF page 65).
Make OCR_DIR with: pdftoppm -r 300 -png -f N -l N budget.pdf hi/p; tesseract hi/p-NNN.png OCR_DIR/NNN --psm 6"""
import re, sys, collections, os
NUM = re.compile(r'\d[\d,]*\d|\d')
def nums(s): return collections.Counter(x.replace(',', '') for x in NUM.findall(s) if len(x.replace(',', '')) >= 4)
t, o = sys.argv[1], sys.argv[2]
a0, b0 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 9999)
for i in range(a0, b0 + 1):
    if not os.path.exists(f'{t}/{i:03d}.txt') or not os.path.exists(f'{o}/{i:03d}.txt'): continue
    a, b = nums(open(f'{t}/{i:03d}.txt', encoding='utf-8').read()), nums(open(f'{o}/{i:03d}.txt', encoding='utf-8').read())
    miss = a - b
    if miss: print(i, sum(a.values()), 'numbers;', sum(miss.values()), 'not seen:', ' '.join(list(miss.elements())[:15]))
