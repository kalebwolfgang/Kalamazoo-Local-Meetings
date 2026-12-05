"""pdfbudget_cip.py TXT_DIR 'FUNDS_JSON' [OUT.json]: check the capital project pages of a PDF budget (2020 layout: Department, Project #, five years, Total; funding lines indented under each project; "X Total" department lines; a GRAND TOTAL; a Funding Source Summary page per fund).
FUNDS_JSON maps a fund to [project pages, summary page or null], for 2020: '{"GEN": [[101,102],103], "MST": [[104,105],106], "LST": [[107,108],109], "WWR": [[110,111],112], "WAT": [[113,114,115],116]}'
Prints project rows whose years do not add to the total, funding lines that do not add to the project, department and grand totals, and the summary page against the funding lines. "far"/"clash" lines on stderr are numbers it could not place (check them; a "(3)" in a name is one)."""
import re, sys, json, os
sys.path.insert(0, os.path.dirname(__file__))
from pdfbudget_rows import val
TXT = sys.argv[1]
FUNDS = {k: tuple(v) for k, v in json.loads(sys.argv[2]).items()}
NUM = re.compile(r'(?<!\S)\(?[\d,]+\)?(?!\S)')
CODE = re.compile(r'\b(cip|mst|lst|wwr|wat)\d{7}\b|\bmst\d+-\d+|\b[a-z]{3}0\d+-\d+')
def header_cols(lines):
    for l in lines:
        ys = list(re.finditer(r'\b20\d\d\b', l))
        if len(ys) == 5 and 'Total' in l[ys[-1].end():]:
            return [m.end() for m in ys] + [l.index('Total', ys[-1].end()) + 5]
def parse(pno):
    lines = open(f'{TXT}/{pno:03d}.txt', encoding='utf-8').read().split('\n')
    cols = header_cols(lines)
    out = []
    for i, l in enumerate(lines):
        nums = [m for m in NUM.finditer(l) if not re.fullmatch(r'20\d\d|\d{1,3}', m.group())]
        if not nums or l.strip().startswith('Department') or l.strip().startswith('Source') or cols is None: continue
        if re.search(r'Budget\s+Page\s+\d', l): continue  # page footer
        lab = l[:nums[0].start()].rstrip()
        near = [m for m in nums if abs(cols[min(range(6), key=lambda k: abs(cols[k] - m.end()))] - m.end()) <= 6]
        if not near: continue  # a heading such as "Public Svcs:Water (591)"
        lab = l[:near[0].start()].rstrip()
        v = [None] * 6
        for m in nums:
            k = min(range(6), key=lambda k: abs(cols[k] - m.end()))
            if abs(cols[k] - m.end()) > 6:
                print('far (ignored)', pno, i + 1, m.group(), file=sys.stderr); continue
            if v[k] is not None: print('clash', pno, i + 1, l.strip()[:80], file=sys.stderr)
            v[k] = val(m.group())
        out.append({'page': pno, 'line': i + 1, 'label': lab, 'indent': len(lab) - len(lab.lstrip()), 'v': [x or 0 for x in v], 'raw': l})
    return out
def run():
    res = {}
    for f, (pages, summ) in FUNDS.items():
        rows = [r for p in pages for r in parse(p)]
        projects, depts, cur, fund_src = [], [], [], {}
        grand = None
        for r in rows:
            lab = r['label'].strip()
            if 'GRAND TOTAL' in lab: grand = r['v']; continue
            if lab.endswith('Total'):
                s = [sum(p['v'][k] for p in cur) for k in range(6)]
                d = [a - b for a, b in zip(r['v'], s)]
                depts.append((lab, r['v'], d)); cur = []; continue
            if CODE.search(lab) or r['indent'] < 3:
                p = {'label': lab, 'v': r['v'], 'page': r['page'], 'src': []}
                cur.append(p); projects.append(p)
            else:
                name = lab
                projects[-1]['src'].append((name, r['v']))
                fund_src[name] = [a + b for a, b in zip(fund_src.get(name, [0] * 6), r['v'])]
        print(f'== {f}: {len(projects)} projects')
        for p in projects:
            if abs(sum(p['v'][:5]) - p['v'][5]) > 2: print('  row total', p['page'], p['label'][:60], p['v'])
            ss = [sum(s[1][k] for s in p['src']) for k in range(6)]
            if any(abs(a - b) > 2 for a, b in zip(ss, p['v'])): print('  sources', p['page'], p['label'][:60], p['v'], ss)
            for n, sv in p['src']:
                if abs(sum(sv[:5]) - sv[5]) > 2: print('  source row total', p['page'], p['label'][:40], n, sv)
        for lab, v, d in depts:
            if any(abs(x) > 2 for x in d): print('  dept total', lab, v, 'diff', d)
        dsum = [sum(v[k] for _, v, _ in depts) for k in range(6)]
        print('  grand', grand, 'diff from depts', [a - b for a, b in zip(grand, dsum)])
        if summ is None:
            print('   (no funding source summary page)'); fs_tot = {}
            for k2, v2 in fund_src.items(): print('   source from projects', k2, v2)
            res[f] = projects; continue
        srows = parse(summ)
        sg = None; ssum = [0] * 6; src = {}
        for r in srows:
            if 'GRAND TOTAL' in r['label']: sg = r['v']; continue
            src[r['label'].strip()] = r['v']; ssum = [a + b for a, b in zip(ssum, r['v'])]
            if abs(sum(r['v'][:5]) - r['v'][5]) > 2: print('  summary row total', r['label'].strip(), r['v'])
        print('  summary grand', sg, 'diff from rows', [a - b for a, b in zip(sg, ssum)], 'vs dept grand', [a - b for a, b in zip(sg, grand)])
        for k, v in src.items():
            fs = fund_src.get(k)
            if fs is None:
                m = [n for n in fund_src if n.lower().startswith(k.lower()[:5])]
                fs = fund_src.get(m[0]) if m else None
            print('   source', k, v, 'from projects', 'missing' if fs is None else [a - b for a, b in zip(v, fs)])
        extra = [n for n in fund_src if n not in src]
        if extra: print('   project funding names not in summary', extra, [fund_src[n] for n in extra])
        res[f] = projects
    if len(sys.argv) > 3: json.dump(res, open(sys.argv[3], 'w'))
run()
