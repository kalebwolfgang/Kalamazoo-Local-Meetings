"""write_commissioner_comments.py OUTDIR DATE MEETING < rows
Each stdin line: member|topic|approximate time h:mm:ss|exact short quote from the transcript|note
One row per topic each Commissioner (or the Mayor) raises in the "Commissioner comments" part of the meeting,
the same way public comment topics are tagged: every topic counts, Other needs a note, tags are AI-assigned.
finish_tables.py then checks every quote against the transcript and fills times, links and categories."""
import csv, sys
import os as _os, sys as _sys
_sys.path.insert(0,_os.path.dirname(_os.path.abspath(__file__))); import boards
H = ["meeting_date", "government", "board", "meeting", "member", "topic", "categories", "mentioned_at", "video_link",
     "quote (exact words from transcript)", "note"]
d, date, meeting = sys.argv[1:4]
rows = []
for line in sys.stdin:
    if not line.strip(): continue
    p = line.rstrip("\n").split("|"); assert len(p) == 5, f"need 5 fields: {line[:60]}"
    mem, top, t, q, note = p
    rows.append(dict(zip(H, [date, boards.current()["government"],boards.current()["board"], meeting, mem, top, "", t, "", q, note])))
with open(f"{d}/commissioner-comments.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=H); w.writeheader(); w.writerows(rows)
print(len(rows))
