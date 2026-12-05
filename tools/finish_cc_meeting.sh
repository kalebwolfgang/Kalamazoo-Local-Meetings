# finish_cc_meeting.sh DATE TYPE VIDEO EVENT AGENDA PACKET MINUTES START CALLED ADJ MINDOC APPROVED RELATED
# City Commission version of finish_board_meeting.sh. Run from the meeting's scratch folder after the tables script,
# finish_tables.py and check_turns.py have passed (out/ and notes.txt ready; optional post_info.py).
# Installs out/, writes info.txt, works out votes, checks commissioner comments, writes appointments.csv,
# then writes info.txt again so its notes, counts and file list (appointments.csv included) are final.
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
D=$1; T=$2; V=$3; EV=$4; AG=$5; PK=$6; MN=$7; ST=$8; CA=$9; AD=${10}; MD=${11}; AP=${12}; REL=${13}
F=$R/kalamazoo-city/city-commission/${D:0:4}/$D-$T
python3 $R/tools/install_meeting.py out $D $T >/dev/null
info() { python3 $R/tools/write_info.py $F $D $T $EV "$AG" "$PK" "$MN" "$V" "$ST" "$CA" "$AD" "$MD" "$AP" notes.txt "$REL" >/dev/null; }
info
python3 $R/tools/build_votes.py $F
if [ -f $F/commissioner-comments.csv ]; then python3 $R/tools/finish_cc.py $F; fi
python3 $R/tools/appointments.py $F >/dev/null
info
if [ -f post_info.py ]; then python3 post_info.py $F/info.txt; fi
echo "installed $F"
