"""build_tables.py [OUT_DIR] : join every meeting's tables into files by year, for searching and counting across
the whole archive (for example: every vote by one Commissioner, every speaker tagged Housing).

Writes OUT_DIR/YEAR/TABLE.csv for each table (agenda-items, public-comment, public-comment-topics, attendance,
votes, appointments, commissioner-comments), each with a `folder` column added first. A year's file is kept under
about 450 KB so GitHub can show it as a table and AI tools can read it whole; a bigger one is split by meeting
date into TABLE-part1.csv, TABLE-part2.csv and so on. OUT_DIR/README.md lists every file with its dates and rows.

OUT_DIR defaults to combined/, which is committed. The meeting folders stay the one source: rebuild combined/
before every commit (check_site.py reports it when it is out of date)."""
import csv, glob, io, os, shutil, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "combined")
LIMIT = 450_000
TABLES = ["agenda-items", "public-comment", "public-comment-topics", "commissioner-comments", "votes", "attendance", "appointments"]
WHAT = {"agenda-items": "every agenda item: outcome, vote, movers, amounts, video times, pages",
        "public-comment": "every public comment speaker",
        "public-comment-topics": "every topic each public comment speaker mentioned, with time and quote",
        "commissioner-comments": "every topic each Commissioner raised in commissioner comments, with time and quote",
        "votes": "every Commissioner's vote on every item",
        "attendance": "every Commissioner at every meeting: present, absent, late or left early",
        "appointments": "every board appointment or reappointment"}
if os.path.isdir(out):
    for x in os.listdir(out):
        p = os.path.join(out, x)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(out, exist_ok=True)


def text(cols, rows):
    s = io.StringIO()
    w = csv.DictWriter(s, fieldnames=cols, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)
    return s.getvalue()


index = []
for t in TABLES:
    by_year, cols = {}, None
    for p in sorted(glob.glob(os.path.join(ROOT, "kalamazoo-city", "*", "*", "*", t + ".csv"))):
        folder = os.path.basename(os.path.dirname(p))
        rows = [{"folder": folder, **r} for r in csv.DictReader(open(p, encoding="utf-8"))]
        with open(p, encoding="utf-8") as fh: cols = cols or ["folder"] + next(csv.reader(fh))
        by_year.setdefault(folder[:4], []).append((folder, rows))
    for year, meetings in sorted(by_year.items()):
        # split into parts of whole meetings, each under LIMIT bytes
        parts, cur = [], []
        for m in meetings:
            if cur and len(text(cols, [r for _, rs in cur + [m] for r in rs]).encode()) > LIMIT:
                parts.append(cur); cur = []
            cur.append(m)
        parts.append(cur)
        os.makedirs(os.path.join(out, year), exist_ok=True)
        for k, part in enumerate(parts, 1):
            name = f"{t}.csv" if len(parts) == 1 else f"{t}-part{k}.csv"
            rows = [r for _, rs in part for r in rs]
            body = text(cols, rows)
            open(os.path.join(out, year, name), "w", newline="", encoding="utf-8").write(body)
            index.append((t, f"{year}/{name}", part[0][0][:10], part[-1][0][:10], len(rows), len(body.encode())))
            print(f"{year}/{name}: {len(rows)} rows")
lines = ["# Combined tables", "",
         "Every meeting's tables joined into one file per table per year, so the archive can be searched or counted",
         "without opening each meeting folder. Each row starts with `folder`, the meeting folder it came from; the other",
         "columns are the same as in that meeting's own table (see `columns.csv` at the top of the repo).",
         "A year is split into parts by meeting date when one file would be too big for GitHub to show as a table.",
         "These files are rebuilt from the meeting folders with `tools/build_tables.py`; the meeting folders are the source.", ""]
for t in TABLES:
    lines += [f"## {t}", "", WHAT[t][0].upper() + WHAT[t][1:] + ".", "", "| File | Meetings from | to | Rows |", "|---|---|---|---|"]
    lines += [f"| [{f}]({f}) | {a} | {b} | {n} |" for tt, f, a, b, n, _ in index if tt == t]
    lines.append("")
open(os.path.join(out, "README.md"), "w", encoding="utf-8").write("\n".join(lines))
