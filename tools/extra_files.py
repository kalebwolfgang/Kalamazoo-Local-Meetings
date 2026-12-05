"""extra_files.py : the info.txt "Files in this folder" lines for the tables added on 2026-11-30.
Used by write_info.py; `python3 tools/extra_files.py MEETING_DIR...` adds the lines to existing info.txt files
(right after the agenda-items.csv line) or updates their row counts."""
import os, re, sys, csv
DESC = [("attendance.csv", "one row per Commissioner ({n} rows): present, absent, arrived late or left early"),
        ("votes.csv", "one row per Commissioner per vote ({n} rows), worked out from the counts and names in agenda-items.csv"),
        ("appointments.csv", "one row per board appointment or reappointment ({n} rows), from the agenda item titles"),
        ("commissioner-comments.csv", "one row per topic in commissioner comments ({n} rows), with time and exact quote")]
def lines(d, cnt=None):
    c = cnt or (lambda f: sum(1 for _ in csv.DictReader(open(os.path.join(d, f), encoding="utf-8"))))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import boards
    if boards.by_folder(d)[1]["board"] == "City Commission":
        return [f"  {f:<19} {t.format(n=c(f))}" for f, t in DESC if os.path.exists(os.path.join(d, f))]  # always a space after the name (Dec 5, 2026 fix: commissioner-comments.csv is longer than the column)
    # other boards: say "board member", and keep a space after long file names
    return [f"  {f:<19} " + t.format(n=c(f)).replace("per Commissioner", "per board member").replace("commissioner comments", "board member comments")
            for f, t in DESC if os.path.exists(os.path.join(d, f))]
if __name__ == "__main__":
    for d in sys.argv[1:]:
        p = os.path.join(d, "info.txt"); t = open(p, encoding="utf-8").read()
        t = re.sub(r"^  (?:attendance|votes|appointments|commissioner-comments)\.csv ?.*\n", "", t, flags=re.M)
        m = re.search(r"^  agenda-items\.csv .*\n", t, re.M)
        if not m: sys.exit(f"{p}: no agenda-items.csv line")
        t = t[:m.end()] + "".join(l + "\n" for l in lines(d)) + t[m.end():]
        open(p, "w", encoding="utf-8").write(t)
    print("ok")
