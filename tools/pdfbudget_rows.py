"""pdfbudget_rows.py: read a pdftotext -layout page into rows (label + numbers with their end column), and small helpers for checking budget tables.
Used for the PDF budgets (2020 and earlier). Import it: sys.path.insert(0, "tools"); from pdfbudget_rows import *
  rows(path) -> [{"n", "label", "nums": [(end_col, text)], "line"}]
  val("(1,234)") -> -1234.0;  T(page, n) / TP(page, n) (pages read from TXT) -> {label: values} (TP places blank cells by column)
  g(table, label_prefix), S(*vectors), D(a, b), chk(name, a, b): print ok or the differences by column."""
TXT = 'txt'  # set pdfbudget_rows.TXT to the folder with one layout text file per page (001.txt, 002.txt, ...)
import re
TOK = re.compile(r'(?<!\S)(\(?-?\$?\d[\d,]*(?:\.\d+)?\)?%?|-)(?!\S)')
def val(t):
    t = t.replace('$', '').replace(',', '')
    if t == '-': return 0.0
    neg = t.startswith('(') or t.startswith('-')
    t = t.strip('()%-')
    try: v = float(t)
    except ValueError: return None
    return -v if neg else v
def rows(path):
    out = []
    for i, line in enumerate(open(path, encoding='utf-8').read().split('\n')):
        ms = list(TOK.finditer(line))
        # label = text before the first number token that is followed only by numbers
        first = None
        for k, m in enumerate(ms):
            rest = line[m.start():]
            if all(TOK.fullmatch(x) for x in rest.split()):
                first = k; break
        nums = [(m.end(), m.group(1)) for m in ms[first:]] if first is not None else []
        lab = line[:ms[first].start()].strip() if first is not None else line.strip()
        out.append({'n': i + 1, 'label': lab, 'nums': nums, 'line': line})
    return out
def T(p, n=None, skip_pct=True):
    out = {}
    files = p if isinstance(p, list) else [p]
    for f in files:
        for r in rows(f'{TXT}/{f:03d}.txt'):
            v = [val(t) for e, t in r['nums'] if not (skip_pct and '%' in t)]
            if r['label'] and v and (n is None or len(v) == n): out.setdefault(r['label'].strip(), v)
    return out
def g(t, k):
    ks = [x for x in t if x == k] or [x for x in t if x.startswith(k)]
    if not ks: raise KeyError(k)
    return t[ks[0]]
def S(*vs): return [sum(x) for x in zip(*vs)]
def D(a, b): return [x - y for x, y in zip(a, b)]
def chk(name, a, b, tol=2):
    d = D(a, b); bad = [i for i, x in enumerate(d) if abs(x) > tol]
    print(('ok   ' if not bad else 'DIFF ') + name + ('' if not bad else f'  diff by column: {d}'))
def TP(p, n):
    """positional table: columns from rows that have all n values; other rows placed by nearest column (blank = 0)."""
    rs = [r for f in (p if isinstance(p, list) else [p]) for r in rows(f'{TXT}/{f:03d}.txt')]
    full = [r for r in rs if len([1 for e, t in r['nums'] if '%' not in t]) == n]
    cols = [sorted(r['nums'][k][0] for r in full)[len(full) // 2] for k in range(n)]
    out = {}
    for r in rs:
        if not r['label'] or not r['nums']: continue
        v = [0.0] * n
        for e, t in r['nums']:
            if '%' in t: continue
            k = min(range(n), key=lambda k: abs(cols[k] - e)); v[k] = val(t)
        out.setdefault(r['label'].strip(), v)
    return out
