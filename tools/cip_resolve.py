"""cip_resolve.py: build the rows of a capital program picture from the CIP list (saved Dec 4, 2026, from the 2022 budget work).

Set three environment variables, then import it in a scratch script:
  CIP_CELLS  the cells file from tools/cip_cells.py
  CIP_MATCH  the match file from tools/cip_match.py
  CIP_OCR    the folder of text-recognition files, named PAGE-img-NN.txt (one per picture)
Number of cells per row (8, or 9 with an ADOPTED column) is read from the cells file.

  from cip_resolve import auto3, show, fund, across, sections
  rows, need = auto3('39-img-02')   # rows: [code, name, start year, funding source, cells...]
  show('39-img-02')                 # prints rows, lines to check by eye, blank cells, row and section checks
  fund([...pictures of one fund...], ['TOTAL CAPITAL IMPROVEMENT PROJECTS', 'TOTAL BY FUNDING SOURCE'])

How rows are built: lines cip_match.py matched are the list rows. Lines it could not match are matched to the list by
name and amounts (the same name can sit in several funds, so check those by eye). Codes: the list code is kept, except
where the list has a placeholder (cip05xxxxx) and the picture has a full project number, which is then used.
Total and funding source lines take the picture's own numbers when all cells were read, since the two documents can
print different totals. Every line in `need` and every blank cell must be checked against the picture
(tools/crop_rows.py shows single rows close up). Nothing here replaces looking at each picture.
"""
import json, re, difflib, sys, os
M = json.load(open(os.environ['CIP_MATCH']))
ALL = [l for l in open(os.environ['CIP_CELLS']).read().splitlines() if ' | ' in l]
OCRDIR = os.environ['CIP_OCR']
NC = max(len(re.findall(r'(?:^| \| )(?:\(?[\d,]+\)?|-|)(?= \| |$)', l)) for l in ALL[:1]) if False else None
def _nc(l):
    p = l.split(' | ')
    k = 0
    for x in reversed(p):
        if re.fullmatch(r'\(?[\d,]+\)?|-|', x.strip()): k += 1
        else: break
    return k
NC = 9 if sum(_nc(l) >= 9 for l in ALL) > len(ALL) // 2 else 8
def name(s): return re.sub(r'[^A-Z]', '', re.sub(r'\b\d[\d,]*\b|\s-\s', ' ', s.upper().replace('0', 'O')))
AM = re.compile(r'(?<![\w.#(/-])(\(?\d{1,3}(?:,\d{3})+\)?)(?![\w.)/-])')
REF = []
for l in ALL:
    p = l.split(' | '); REF.append((l, p[:-NC], p[-NC:]))
def resolve(x):
    t = x[7:]
    code = t.split()[0] if re.match(r'^(cip|ffe|mjr|lcl|wat|ww|sew|wtr|[a-z]{3})', t.split()[0], re.I) and re.search(r'\d|x{3}', t.split()[0]) else ''
    rest = t[len(code):].strip()
    am = AM.findall(rest)
    lab = AM.sub(' ', rest)
    best = []
    for l, lb, c in REF:
        m0 = re.match(r'^(watxxxxxxx) (.+)$', lb[0])
        if m0: lb = [m0.group(1), m0.group(2)] + lb[1:]
        nm_l = name(' '.join(lb[1:] if lb[0][:3].lower() in ('cip','ffe') or re.search(r'\d{5}|x{5}', lb[0]) else lb))
        r = difflib.SequenceMatcher(None, name(lab), nm_l).ratio()
        vals = [v for v in c if v not in ('-', '')]
        sub = all(a in vals for a in am)
        best.append((r + (0.5 if sub and am else 0) - (0.3 if not sub else 0), l, lb, c))
    best.sort(key=lambda z: -z[0])
    return code, am, best[0]
CODE = re.compile(r'^(cip|ffe|mjr|lcl|wat|ww|sew|wtr|[a-z]{2,4})[0-9OoSx]{4,}', re.I)
def cells_of(l): p = l.split(' | '); return p[:-NC], p[-NC:]
def split_ref(l):
    lb, c = cells_of(l)
    m0 = re.match(r'^(watxxxxxxx) (.+)$', lb[0])
    if m0: lb = [m0.group(1), m0.group(2)] + lb[1:]
    if CODE.match(lb[0]) or re.search(r'\d{5}|x{5}', lb[0]) or re.fullmatch(r'\d{3}-\d{3}', lb[0]):
        code, nm, sf = lb[0], lb[1], (lb[2] if len(lb) > 2 else '')
        if len(lb) >= 4 and re.fullmatch(r'\d{3,4}|ANNUAL|Annual', lb[2]): return [code, nm, lb[2], ' '.join(lb[3:])] + c
        m1 = re.match(r'^(.*\S)\s+(\d{3,4}|ANNUAL|Annual)$', nm)
        if m1 and not re.match(r'^(\d{3,4}|ANNUAL|Annual)\b', sf):  # 2021 list: name and start year share a cell
            return [code, m1.group(1), m1.group(2), sf] + c
        b = sf.split(' ', 1)
        st, fu = (b if len(b) == 2 and re.match(r'^(\d{3,4}|ANNUAL|Annual)$', b[0]) else ('', sf))
        return [code, nm, st, fu] + c
    if len(lb) == 2: return ['', lb[0], '', lb[1]] + c
    return ['', lb[0], '', ''] + c
def auto(img):
    """rows for one picture; flags = rows whose OCR amounts are not all in the chosen cells"""
    k = [k for k in M if img in k][0]; rows = []; flags = []
    for i, x in enumerate(M[k]):
        if x.startswith('TEXT: '):
            t = x[6:]
            if CODE.match(t.split()[0]) and re.search(r'\d', t.split()[0]): x = 'CHECK: ' + t
            else: rows.append((i, ['', t, '', ''] + [''] * NC, 'text')); continue
        if x.startswith('CHECK'):
            code, am, (sc, l, lb, c) = resolve(x)
            r = split_ref(l)
            vals = [v for v in r[4:] if v not in ('-', '')]
            miss = [a for a in am if a not in vals]
            if miss or sc < 0.9 or r[1].startswith('TOTAL') or not r[0]: flags.append((i, x[7:], r, miss, round(sc, 2)))
            rows.append((i, r, 'chk'))
        else:
            rows.append((i, split_ref(x), 'ok'))
    return rows, flags

def ocr_lines(img):
    pg, n = img.split('-img-')
    return [l for l in open(os.path.join(OCRDIR, f'{img}.txt')) if l.strip()]
def norm_code(t):
    if not re.match(r'^[a-zA-Z]{3}[0-9OoSsIlixX]{5,}$', t): return ''
    p, rest = t[:3].lower(), t[3:]
    if p in ('ist', '1st'): p = 'lst'
    rest = rest.translate(str.maketrans('OoSsIli', '0055111'))
    return p + rest
def ocr_cells(line):
    toks = line.split(); out = []
    for t in reversed(toks):
        if AM.fullmatch(t) or re.fullmatch(r'\(?\d{1,3}(,\d{3})+\)?', t): out.append(t)
        elif sum(ch.isalpha() for ch in t) >= 3 and t.upper() not in ('ES',): break
        elif len(t) <= 3 and ',' not in t: out.append('-')
        else: break
    return list(reversed(out))
def nums(c): return [x for x in c if x not in ('-', '')]
CODEDIFF = []
def auto3(img):
    """code rows: list cells; harmless when numbers agree ignoring dashes. Non-code rows: picture cells when 9 read, else flagged."""
    rows, _ = auto(img); OL = ocr_lines(img); res = []; need = []
    for i, r, how in rows:
        raw = OL[i]; r = list(r)
        c = norm_code(raw.split()[0]) if raw.split() else ''
        if how != 'text' and c and r[0] != c:
            if ('xxxxx' in r[0].lower() or not r[0]) and re.fullmatch(r'[a-z]{3}\d{7}', c): r[0] = c
            elif 'xxxxx' not in r[0].lower(): r[0] = re.sub(r'(?<=^[a-z]{3}\d)i', '1', r[0])
        if r[0]:
            m = re.match(r'^([a-zA-Z]{3})([^xX]*)([xX]+)$', r[0])
            if m: r[0] = m.group(1).lower() + m.group(2).translate(str.maketrans('OoSsIli', '0055111')) + 'x' * len(m.group(3))
        oc = ocr_cells(raw)
        if how == 'text': res.append(r); continue
        if r[0]:
            if nums(oc) != nums(r[4:]): need.append((len(res), 'code row', r[4:], oc))
        else:
            if len(oc) == NC: r = r[:4] + oc
            else: need.append((len(res), 'non-code row, picture not read', r[4:], oc))
        res.append(r)
    return res, need

def nm(s):
    s = str(s).strip()
    if not re.search(r'\d', s): return 0  # '', '-', '--'
    v = int(re.sub(r'[^\d]', '', s)); return -v if s.startswith('(') else v
def across(rows):
    p = []
    for r in rows:
        if not r[0] and not r[1].startswith('TOTAL') and not r[3]: continue
        v = [nm(x) for x in r[4:]]
        if not any(v): continue
        t = v[0] + sum(v[NC - 7:NC - 1])  # prior + amended + 5 years (the ADOPTED column is not in the total)
        if t != v[8]: p.append((r[1], t, v[8], t - v[8]))
    return p
def sections(rows):
    out = []; acc = []
    for r in rows:
        if r[0]: acc.append(r)
        elif r[1].startswith('TOTAL') and acc:
            s = [sum(nm(x[4+i]) for x in acc) for i in range(NC)]; v = [nm(x) for x in r[4:]]
            if s != v: out.append((r[1], [(i, s[i], v[i], v[i]-s[i]) for i in range(NC) if s[i] != v[i]]))
            acc = []
    return out
def show(img):
    r, n = auto3(img)
    for i, x in enumerate(r): print(i, ' | '.join(x))
    print('NEED', [(a, r[a][1][:30], ' '.join(b[3])) for a in [q[0] for q in n] for b in [q for q in n if q[0] == a]])
    print('BLANK', [(i, x[1][:30], [j for j in range(NC) if x[4+j] == '']) for i, x in enumerate(r) if (x[0] or x[3]) and '' in x[4:]])
    print('ACROSS', across(r)); print('SECTIONS', sections(r))
    return r

def fund(imgs, total_labels):
    rows = []
    for img in imgs: rows += auto3(img)[0]
    proj = [r for r in rows if r[0]]
    s = [sum(nm(r[4+i]) for r in proj) for i in range(NC)]
    print('projects sum', s)
    for t in total_labels:
        for r in rows:
            if r[1] == t: v = [nm(x) for x in r[4:]]; print(t, v, 'diff', [a - b for a, b in zip(v, s)])
    by = {}
    for r in proj: by[r[3].upper()] = [a + nm(b) for a, b in zip(by.get(r[3].upper(), [0]*NC), r[4:])]
    for r in rows:
        if not r[0] and r[3] and r[3].upper() in by:
            v = [nm(x) for x in r[4:]]; d = [a - b for a, b in zip(v, by[r[3].upper()])]
            print('source', r[3], 'ok' if not any(d) else ('diff', d))
    print('sources in projects', sorted(by))
    return rows
