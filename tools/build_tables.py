"""build_tables.py [OUT_DIR] : join every meeting's tables into one file per table, for searching and counting
across the whole archive (for example: every vote by one Commissioner, every speaker tagged Housing).
Writes OUT_DIR/all-agenda-items.csv, all-public-comment.csv, all-public-comment-topics.csv, all-attendance.csv,
all-votes.csv, all-appointments.csv and all-commissioner-comments.csv, each with a `folder` column added first.
OUT_DIR defaults to combined/, which is committed so a reader can search the whole archive in one file. The meeting
folders stay the one source: rebuild combined/ before every commit (check_site.py reports it when it is out of date)."""
import csv, glob, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "combined")
os.makedirs(out, exist_ok=True)
for t in ["agenda-items", "public-comment", "public-comment-topics", "attendance", "votes", "appointments", "commissioner-comments"]:
    rows, cols = [], None
    for p in sorted(glob.glob(os.path.join(ROOT, "kalamazoo-city", "*", "*", "*", t + ".csv"))):
        folder = os.path.basename(os.path.dirname(p))
        for r in csv.DictReader(open(p, encoding="utf-8")):
            cols = cols or ["folder"] + list(r.keys())
            rows.append({"folder": folder, **r})
    if not cols: continue
    with open(os.path.join(out, f"all-{t}.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)
    print(f"all-{t}.csv: {len(rows)} rows")
