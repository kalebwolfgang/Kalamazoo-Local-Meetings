"""Save a City of Kalamazoo CIP list PDF (text layer) as text, and compare its project lines with a budget book.

Usage: python3 tools/cip_parse.py CIP.pdf OUT_DIR "Title" [BOOK_PAGES_DIR]
Writes OUT_DIR/cip.txt (every page, layout kept, '--- page N ---' markers) and, when a built budget
book's pages folder is given, OUT_DIR/checks.txt: for every project line (a line starting with a
project code such as lst0100385), are the same code, name and amounts in the book's tables.
"""
import re, subprocess, sys, pathlib, glob

pdf, out, title = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
book = sys.argv[4] if len(sys.argv) > 4 else None
out.mkdir(parents=True, exist_ok=True)
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
pages = [subprocess.run(['pdftotext', '-layout', '-f', str(i), '-l', str(i), pdf, '-'], capture_output=True, text=True).stdout for i in range(1, n + 1)]
with open(out / 'cip.txt', 'w', encoding='utf-8') as f:
    f.write(f'# {title}\n# Source: PDF with a text layer, read with pdftotext (layout kept). Page numbers are the PDF page order.\n\n')
    for i, t in enumerate(pages, 1):
        t = t.replace('\u2014', ' - ').replace('\u2013', '-').replace('\f', '')
        f.write(f'--- page {i} ---\n{t.rstrip()}\n\n')

CODE = re.compile(r'\b([a-z]{2,4}\d{2}(?:x{5}|\d{5}|\d{2}x{3}|[x\d]{5}))\b')
def tokens(s):
    # amounts only: a lone dash, or a number written with commas (numbers inside names such as "STA 39" are skipped)
    return re.findall(r'(?<![\w.#(-])(-|\(?\d{1,3}(?:,\d{3})+\)?)(?![\w.)-])', s)

if book:
    brows = []
    for p in sorted(glob.glob(book + '/*.md')):
        for ln in open(p, encoding='utf-8'):
            if ln.startswith('|') and CODE.search(ln):
                cells = [c.strip() for c in ln.strip().strip('|').split('|')]
                brows.append((pathlib.Path(p).name, cells))
    pdf_lines = [(i, l) for i, t in enumerate(pages, 1) for l in t.split('\n') if CODE.match(l.strip())]
    res, unmatched_book = [], list(range(len(brows)))
    for pg, l in pdf_lines:
        code = CODE.match(l.strip()).group(1)
        name = re.split(r'\s{2,}', l.strip()[len(code):].strip())[0]
        nums = tokens(l.strip()[len(code):])
        cands = [j for j in unmatched_book if brows[j][1][0] == code and re.sub(r'\W', '', brows[j][1][1]).upper() == re.sub(r'\W', '', name).upper()]
        if not cands:
            res.append(f'page {pg} {code} {name}: NOT FOUND in the book tables'); continue
        hit = None
        for j in cands:
            bnums = [t for c in brows[j][1][2:] for t in tokens(c)]
            if [x.replace(',', '') for x in bnums if x != '-'] == [x.replace(',', '') for x in nums if x != '-']:
                hit = j; break
        if hit is None:
            j = cands[0]
            bnums = [t for c in brows[j][1][2:] for t in tokens(c)]
            res.append(f'page {pg} {code} {name}: amounts differ. PDF: {" ".join(nums)} | book ({brows[j][0]}): {" ".join(bnums)}')
            unmatched_book.remove(j)
        else:
            unmatched_book.remove(hit)
    ok = len(pdf_lines) - len(res)
    lines = [f'{len(pdf_lines)} project lines in the PDF; {ok} match a book line exactly (code, name, amounts).'] + res
    (out / 'checks.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(lines[0], len(res), 'differ or missing')
