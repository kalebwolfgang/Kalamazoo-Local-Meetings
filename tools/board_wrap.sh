# board_wrap.sh FOLDER YEAR "meeting-list notes" "civicclerk rows (file,event,type,published;...)" [AUDIT.py]
# After tools/finish_board_meeting.sh: adds audit rows, civicclerk-files.csv rows and the meeting-list.csv notes, then runs
# link_items, meeting_fields, build_checklist, add_chapters, build_tables and check_site. BOARD defaults to civil-rights-board.
set -e
R=$(cd "$(dirname "$0")/.." && pwd); cd $R; export BOARD=${BOARD:-civil-rights-board}; TODAY=$(date +%F)
F=$1; Y=$2; NOTES=$3; CC=$4; AUD=$5
[ -n "$AUD" ] && python3 tools/add_audit.py "$AUD"
if [ -n "$CC" ]; then IFS=';' read -ra parts <<< "$CC"; for x in "${parts[@]}"; do IFS=',' read -r fid ev typ pub <<< "$x"; printf '%s,%s,%s,%s,%s,%s\n' "$fid" "$ev" "$F" "$typ" "$pub" "$TODAY" >> civicclerk-files.csv; done; fi
python3 - "$F" "$NOTES" <<'PY'
import csv, sys
p='meeting-list.csv'; rows=list(csv.DictReader(open(p,encoding='utf-8'))); cols=list(rows[0].keys())
for r in rows:
    if r['folder']==sys.argv[1] and sys.argv[2]: r['notes']=sys.argv[2]  # empty NOTES keeps the existing notes
with open(p,'w',encoding='utf-8',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=cols,lineterminator='\n'); w.writeheader(); w.writerows(rows)
PY
python3 tools/link_items.py >/dev/null; python3 tools/meeting_fields.py >/dev/null; python3 tools/build_checklist.py >/dev/null
[ -f $(python3 -c "import sys;sys.path.insert(0,'tools');import boards;print(boards.current()['path'])")/$Y/$F/transcript.txt ] && python3 tools/add_chapters.py $(python3 -c "import sys;sys.path.insert(0,'tools');import boards;print(boards.current()['path'])")/$Y/$F
python3 tools/build_tables.py >/dev/null
python3 tools/check_site.py 2>&1 | grep -v "has no folder yet\|unhoused" | tail -6
