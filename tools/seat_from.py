"""seat_from.py FOLDER "Name1,Name2" : for boards other than the City Commission, move each named member's
from_meeting back to FOLDER in the board's seat list (BOARD picks the board), when FOLDER is earlier. Used while
adding older meetings; prints what changed. A member not in the list is reported, not added."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import boards
b = boards.current(); p = os.path.join(boards.ROOT, b["seats"])
folder, names = sys.argv[1], [n.strip() for n in sys.argv[2].split(",") if n.strip()]
rows = list(csv.DictReader(open(p, encoding="utf-8", newline=""))); cols = list(rows[0].keys())
for n in names:
    mine = [r for r in rows if r["member"] == n]
    if not mine: print("not in seat list:", n); continue
    first = min(mine, key=lambda r: boards.sort_key(r["from_meeting"], b))
    if boards.sort_key(folder, b) < boards.sort_key(first["from_meeting"], b):
        print(f"{n}: {first['from_meeting']} -> {folder}"); first["from_meeting"] = folder
with open(p, "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)
