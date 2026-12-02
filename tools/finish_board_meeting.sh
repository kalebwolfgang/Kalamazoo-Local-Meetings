# finish_board_meeting.sh TABLES.py DATE TYPE VIDEO EVENT AGENDA PACKET MINUTES START CALLED ADJ APPROVED
# Run from the meeting's scratch folder (with out/, notes.txt and an optional post_info.py), with BOARD set
# (for example BOARD=civil-rights-board; SCHED, LOCATION, NOMIN, NOVIDEO, NOAGENDA as in write_info.py).
# Writes the tables (TABLES.py), checks them, installs the folder, then works out votes, checks board member
# comments, writes info.txt (twice: build_votes.py reads its notes) and appointments.csv.
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
: "${BOARD:?set BOARD, for example BOARD=civil-rights-board}"
S=$1; D=$2; T=$3; V=$4; shift 4
P=$(BOARD=$BOARD python3 -c "import sys;sys.path.insert(0,'$R/tools');import boards;print(boards.current()['path'])")
F=$R/$P/${D:0:4}/$D-$T
python3 "$S" > tables.log 2>&1 || { cat tables.log; exit 1; }
if grep -qi "error\|Traceback" tables.log; then cat tables.log; exit 1; fi
if [ -n "$V" ]; then python3 $R/tools/finish_tables.py out $V $R/topics.csv; python3 $R/tools/check_turns.py out
else  # no video: finish_tables.py needs a transcript, so use a one-line placeholder and remove it afterwards
  echo "# placeholder" > out/transcript.txt; python3 $R/tools/finish_tables.py out none $R/topics.csv; rm out/transcript.txt
  python3 - <<'PY'
import csv
for f in ("out/agenda-items.csv", "out/public-comment.csv", "out/public-comment-topics.csv"):
    rows = list(csv.DictReader(open(f, encoding="utf-8"))); cols = list(rows[0].keys()) if rows else None
    if not rows: continue
    for r in rows:
        for c in cols:
            if c.endswith("_link") or c == "video_link": r[c] = ""
    with open(f, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
PY
fi
python3 $R/tools/install_meeting.py out $D $T >/dev/null
info() { python3 $R/tools/write_info.py $F $D $T "$1" "$2" "$3" "$4" "$V" "$5" "$6" "$7" "" "$8" notes.txt "" >/dev/null; }
info "$@"
python3 $R/tools/build_votes.py $F
if [ -f $F/commissioner-comments.csv ] && [ -n "$V" ]; then python3 $R/tools/finish_cc.py $F; fi
info "$@"
if [ -f post_info.py ]; then python3 post_info.py $F/info.txt; fi
python3 $R/tools/appointments.py $F >/dev/null
echo "installed $F"
