"""pdfbudget_build.py CONFIG.py: build pages/, index.csv and pictures.csv for a PDF budget (2020 and earlier).
CONFIG.py defines (see pdfbudget_example_2020.py):
  NAME  e.g. "City of Kalamazoo 2020 Adopted Budget"
  URL   the City's link to the PDF
  TXT   folder with one `pdftotext -layout` file per PDF page (001.txt ...)
  OUT   output folder
  S     sections: (order, slug, title, first_pdf_page, last_pdf_page)
  GROUP {order: table of contents group}
  P     pictures and drawn charts: (pdf_page, name, kind, description); name "1", "2" ... for pictures, "chart N", "cover", "org chart" as they are
  printed(i) -> printed page number of PDF page i, or None
  fix(i, lines) -> lines (optional: drop hidden text and add a [Note: ...] line)
Em dashes in the PDF text are written as " - " (archive rule); say so in checks.txt when there are any.
Then write checks.txt and info.txt by hand."""
import sys, os, csv, importlib.util
spec = importlib.util.spec_from_file_location('cfg', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
os.makedirs(C.OUT + '/pages', exist_ok=True)
fix = getattr(C, 'fix', lambda i, t: t)
def page_text(i):
    t = [l.rstrip() for l in open(f'{C.TXT}/{i:03d}.txt', encoding='utf-8').read().split('\n')]
    t = fix(i, t)
    t = [l.replace('\u2014', ' - ') for l in t]  # archive rule: no em dashes; originals' em dashes are written as ' - '
    while t and not t[0].strip(): t.pop(0)
    while t and not t[-1].strip(): t.pop()
    out, blank = [], 0
    for l in t:
        blank = blank + 1 if not l.strip() else 0
        if blank > 2: continue
        out.append(l)
    return out
pics = {}
for p, n, k, d in C.P: pics.setdefault(p, []).append((n, k, d))
idx = []
for num, slug, title, a, b in C.S:
    fn = f'pages/{num}-{slug}.md'
    pa, pb = C.printed(a), C.printed(b)
    pr = '' if pa is None and pb is None else (f'printed page {pb}' if pa == pb else f'printed pages {pa or "(none)"} to {pb}')
    head = (f'# PDF pages {a} to {b}' if a != b else f'# PDF page {a}') + (f' ({pr})' if pr else '')
    L = [f'# {title}', f'# Budget: {C.NAME}', f'# Section: {C.GROUP[num]}', head,
         f'# Source: {C.URL} (PDF with a text layer; the text below is the PDF\'s own text with its layout kept, so table columns line up; pictures and charts are typed in or described in [brackets] at the end of their page)', '']
    npics = 0
    for i in range(a, b + 1):
        pp = C.printed(i)
        L.append(f'--- PDF page {i}' + (f' (printed page {pp})' if pp else '') + ' ---')
        txt = page_text(i)
        L += txt if txt else ['[no text on this page]']
        for n, k, d in pics.get(i, []):
            lab = n if n.startswith(('chart', 'cover', 'org', 'map', 'diagram')) else 'picture ' + n
            L += ['', f'[{lab}: {k}] {d}']; npics += 1
        L.append('')
    open(f'{C.OUT}/{fn}', 'w', encoding='utf-8').write('\n'.join(L).rstrip() + '\n')
    idx.append([num, C.GROUP[num], title, fn, f'{a}' if a == b else f'{a}-{b}', '' if pa is None and pb is None else (f'{pb}' if pa == pb else f'{pa or ""}-{pb}'), npics])
with open(f'{C.OUT}/index.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['order', 'section_group', 'title', 'file', 'pdf_pages', 'printed_pages', 'pictures_and_charts']); w.writerows(idx)
with open(f'{C.OUT}/pictures.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n'); w.writerow(['pdf_page', 'printed_page', 'picture', 'kind', 'description'])
    for p, n, k, d in sorted(C.P, key=lambda x: (x[0], x[1])): w.writerow([p, C.printed(p) or '', n, k, d])
print('ok', len(idx), 'files')
