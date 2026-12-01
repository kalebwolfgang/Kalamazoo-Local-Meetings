"""add_audit.py ROWS.py [CHECKED_ON] : append rows to audit.csv (CRLF).
ROWS.py defines AUD = [(meeting_date, meeting, folder, item, status, category, issue, evidence), ...].
status is "confirmed" or "possible"; category must be one of vocab.AUDIT_CATEGORIES (tools/vocab.py; also listed in readme.md).
CHECKED_ON defaults to today."""
import csv, sys, io, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import vocab
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'audit.csv')
ns = {}; exec(open(sys.argv[1]).read(), ns)
day = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
old = open(A, encoding='utf-8', newline='').read()
if not old.endswith('\r\n'): old += '\r\n'
buf = io.StringIO(); w = csv.writer(buf, lineterminator='\r\n')
for r in ns['AUD']:
    r = list(r) + [day]; assert len(r) == 9, r; assert r[4] in vocab.AUDIT_STATUS, r; assert r[5] in vocab.AUDIT_CATEGORIES, r; w.writerow(r)
open(A, 'w', encoding='utf-8', newline='').write(old + buf.getvalue()); print('added', len(ns['AUD']))
