"""pdfbudget_blocks.py FILE...: for layout text pages, check that each total line (TOTAL, Total, Net, Grand) equals the sum of some run of lines above it, column by column ($3 allowed). Join pages with cat for totals that run across pages. Lines it cannot match are printed for checking by hand (some are not totals, for example "Total Grants" budget lines)."""
import sys, re, glob
sys.path.insert(0, __import__('os').path.dirname(__file__))
from pdfbudget_rows import rows, val
TOT = re.compile(r'total|^net |grand', re.I)
def colmap(rs):
    ends = sorted({e for r in rs for e, t in r['nums']})
    cols = []
    for e in ends:
        if cols and e - cols[-1][-1] <= 2: cols[-1].append(e)
        else: cols.append([e])
    return [max(c) for c in cols]
NCOL = {}
def vec(r, cols):
    v = {}
    full = [x for x in r['nums']]
    if len(full) == len(cols):
        for c, (e, t) in zip(cols, full):
            if '%' not in t: v[c] = val(t)
        return v
    for e, t in r['nums']:
        if '%' in t: continue
        c = min(cols, key=lambda c: abs(c - e))
        if abs(c - e) <= 3: v[c] = val(t)
    return v
def check(path, tol=3, show=True):
    rs = [r for r in rows(path)]
    cols = colmap(rs)
    # keep columns that the widest rows use
    from collections import Counter
    wide = Counter(len(r['nums']) for r in rs if r['nums'])
    w = max((k for k, c in wide.items() if c >= 2), default=0)
    ref = [r for r in rs if len(r['nums']) == w]
    if ref and w:
        import statistics
        cols = [max(r['nums'][k][0] for r in ref) for k in range(w)]
    num = [(i, r, vec(r, cols)) for i, r in enumerate(rs) if r['nums']]
    bad = []
    for j, (i, r, v) in enumerate(num):
        lab = r['label']
        if not (TOT.search(lab) or (lab == '' and j > 0)): continue
        if lab == '' and len(r['nums']) <= 3 and all(re.fullmatch(r'\d{1,4}', t) for e, t in r['nums']): continue
        if not v: continue
        ok = False
        # windows of preceding rows: (a) all rows, (b) only total-like rows
        for mode in ('all', 'tot', 'nontot', 'flush'):
            acc = {}
            for k in range(j - 1, -1, -1):
                _, rk, vk = num[k]
                if mode == 'tot' and not TOT.search(rk['label']): continue
                if mode == 'nontot' and TOT.search(rk['label']): continue
                if mode == 'flush' and (TOT.search(rk['label']) or len(rk['line']) - len(rk['line'].lstrip()) >= 3): continue
                for c, x in vk.items(): acc[c] = acc.get(c, 0) + x
                if all(abs(acc.get(c, 0) - x) <= tol for c, x in v.items()) and len(v) > 0:
                    ok = True; break
            if ok: break
        if not ok: bad.append((r['n'], lab, r['line'].strip()[:160]))
    return bad
if __name__ == '__main__':
    for p in sys.argv[1:]:
        b = check(p)
        print(p, 'ok' if not b else f'{len(b)} unmatched')
        for x in b: print('   ', x[0], '|', x[1][:50], '|', x[2][-110:])
