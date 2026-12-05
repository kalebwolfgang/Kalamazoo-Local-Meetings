"""pdfbudget_fbtotals.py TXT_DIR PAGE...: on Projected Fund Balance pages of a PDF budget, compare each fund type TOTAL row (TOTAL SPECIAL REVENUE, TOTAL ENTERPRISE) with the sum of the indented fund lines above it, column by column (prints total minus lines). Saved Dec 4, 2026; it found the 2017 and 2018 special revenue gaps."""
import sys; sys.path.insert(0, '/home/claude/kalamazoo-local-meetings/tools')
from pdfbudget_rows import rows, val
# fund balance page totals: sums lines between a group heading and its TOTAL line
TXT=sys.argv[1]
for p in sys.argv[2:]:
    R=[r for r in rows(f'{TXT}/{int(p):03d}.txt') if len(r['nums'])>=5]
    cols=sorted({e for r in R if len(r['nums'])==6 for e,_ in r['nums']})
    # cluster end columns
    cl=[]
    for c in cols:
        if cl and c-cl[-1][-1]<=4: cl[-1].append(c)
        else: cl.append([c])
    def vec(r):
        v=[0]*len(cl)
        for e,t in r['nums']:
            k=min(range(len(cl)),key=lambda k:min(abs(e-c) for c in cl[k])); v[k]=val(t) or 0
        return v
    acc=None; allf=[0]*len(cl); grp=[]
    for r in R:
        lab=r['label'].strip()
        if lab.startswith('TOTAL'):
            if acc is not None and 'GOVERNMENTAL' not in lab and 'ALL FUNDS' not in lab:
                d=[round(a-b) for a,b in zip(vec(r),acc)]
                print(p,lab,'diff (total - lines)',d)
            acc=None; continue
        if r['line'].startswith('  ') or r['line'].startswith(' '):
            acc=[a+b for a,b in zip(acc or [0]*len(cl),vec(r))]
    print(p,'cols',len(cl))
