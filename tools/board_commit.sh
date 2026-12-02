# board_commit.sh FOLDER YEAR NOTES CC AUD MSG : runs board_wrap.sh, then commits (as Claude) and pushes only if
# check_site.py says 0 problems. MSG is the full commit message, including the session attribution lines.
R=$(cd "$(dirname "$0")/.." && pwd); cd $R
out=$(bash tools/board_wrap.sh "$1" "$2" "$3" "$4" "$5" 2>&1); echo "$out" | tail -4
echo "$out" | grep -q "^0 problems" || { echo "NOT COMMITTED"; exit 1; }
git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "$6" && git -c push.negotiate=true push -q origin main; git log --oneline -1
