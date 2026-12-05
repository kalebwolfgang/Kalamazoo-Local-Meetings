# cc_wrap.sh FOLDER "meeting-list notes" [AUDIT.py]
# City Commission version of board_wrap.sh, run after finish_cc_meeting.sh: adds the audit rows (checked today),
# sets the meeting-list.csv notes (an empty NOTES keeps them), then runs link_items, meeting_fields, build_checklist
# and add_chapters. Run build_tables.py and check_site.py after it, before committing.
set -e
R=$(cd "$(dirname "$0")/.." && pwd); cd $R
F=$1; NOTES=$2; AUD=$3; Y=${F:0:4}
[ -n "$AUD" ] && python3 tools/add_audit.py "$AUD"
python3 - "$F" "$NOTES" <<'PY'
import csv, sys
p='meeting-list.csv'; rows=list(csv.DictReader(open(p,encoding='utf-8'))); cols=list(rows[0].keys())
for r in rows:
    if r['folder']==sys.argv[1] and sys.argv[2]: r['notes']=sys.argv[2]
with open(p,'w',encoding='utf-8',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=cols,lineterminator='\n'); w.writeheader(); w.writerows(rows)
PY
python3 tools/link_items.py >/dev/null; python3 tools/meeting_fields.py >/dev/null; python3 tools/build_checklist.py >/dev/null
[ -f kalamazoo-city/city-commission/$Y/$F/transcript.txt ] && python3 tools/add_chapters.py kalamazoo-city/city-commission/$Y/$F >/dev/null
echo wrapped $F
