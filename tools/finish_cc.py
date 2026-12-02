"""finish_cc.py MEETING_DIR [TRANSCRIPT] : check and fill commissioner-comments.csv for one meeting, like
finish_tables.py does for the public comment topic file: every topic is in topics.csv, Other has a note, every
quote is found word for word in the transcript (the time is set from it), links and categories are filled,
and rows are sorted by time. TRANSCRIPT defaults to transcript.txt; a quote not found there is looked for in the meeting's other
transcripts (transcript-part2.txt and so on), and its link then points to that video. A meeting with no transcript may have rows from the minutes with
a blank quote and time; their note must say they come from the minutes. Prints ok and the row count."""
import csv, os, re, sys
T = os.path.dirname(os.path.abspath(__file__))
d = sys.argv[1].rstrip("/")
tp = sys.argv[2] if len(sys.argv) > 2 else os.path.join(d, "transcript.txt")
CATS = {r["topic"]: r["category"].split("; ") for r in csv.DictReader(open(os.path.join(T, "..", "topics.csv"), encoding="utf-8"))}
p = os.path.join(d, "commissioner-comments.csv")
rows = list(csv.DictReader(open(p, encoding="utf-8"))); cols = list(csv.DictReader(open(p, encoding="utf-8")).fieldnames)
seats = {r["member"] for r in csv.DictReader(open(os.path.join(d, "attendance.csv"), encoding="utf-8"))}
# other boards: ex officio members (for example the City Commission liaison) also speak in board member comments
sys.path.insert(0, T); import boards
if boards.current()["board"] != "City Commission":
    seats |= {r["official_name"] for r in csv.DictReader(open(os.path.join(T, "..", boards.current()["roster"]), encoding="utf-8")) if "ex officio" in r["title"]}
# at an Oath of Office meeting the newly sworn members can speak before the Business Meeting where their seat starts
if d.endswith("-oath-of-office"):
    sys.path.insert(0, T); import boards
    seats |= {r["member"] for r in csv.DictReader(open(os.path.join(T, "..", boards.current()["seats"]), encoding="utf-8"))
              if r.get("from_meeting", "").startswith(os.path.basename(d)[:10] + "-business")}
def load(tp):
    plain, times, vid = "", [], ""
    if not (os.path.exists(tp) and os.path.getsize(tp) > 0): return plain, times, vid
    cur, sp = 0, False
    for line in open(tp, encoding="utf-8").read().splitlines():
        m = re.search(r"watch\?v=([\w-]+)", line) if line.startswith("#") else None
        if m and not vid: vid = m.group(1)
        if line.startswith(("#", "---")) or not line.strip(): continue
        for part in re.split(r"(\[\d+:\d{2}:\d{2}\] )", line + " "):
            mm = re.match(r"\[(\d+):(\d{2}):(\d{2})\] ", part)
            if mm: cur = int(mm[1]) * 3600 + int(mm[2]) * 60 + int(mm[3]); continue
            for ch in part:
                if ch.isspace():
                    if sp: continue
                    ch, sp = " ", True
                else: sp = False
                plain += ch; times.append(cur)
    return plain, times, vid
# the main transcript first, then any other video of the same meeting (transcript-part1.txt, -part2.txt, ...)
sources = [load(tp)] + [load(x) for x in sorted(__import__("glob").glob(os.path.join(d, "transcript-*.txt"))) if os.path.abspath(x) != os.path.abspath(tp)]
sec = lambda t: sum(int(x) * k for x, k in zip(t.split(":"), (3600, 60, 1)))
ts = lambda n: f"{n // 3600}:{n % 3600 // 60:02d}:{n % 60:02d}"
Q = "quote (exact words from transcript)"
for r in rows:
    assert r["member"] in seats, f"{r['member']} did not hold a seat at this meeting (attendance.csv)"
    assert r["topic"] in CATS, f"topic not in topics.csv: {r['topic']}"
    assert r["topic"] != "Other" or r["note"], f"Other needs a note: {r[Q]}"
    r["categories"] = "; ".join(dict.fromkeys(c for c in CATS[r["topic"]]))
    if not r[Q]:
        assert "minutes" in r["note"], f"a row with no quote must say it comes from the minutes: {r}"
        r["mentioned_at"] = r["video_link"] = ""; continue
    for plain, times, vid in sources:
        hits = [m.start() for m in re.finditer(re.escape(r[Q]), plain)]
        if hits: break
    assert hits, f"quote not found in any transcript: {r[Q]}"
    g = sec(r["mentioned_at"]) if r["mentioned_at"] else 0
    r["mentioned_at"] = ts(times[min(hits, key=lambda h: abs(times[h] - g))])
    r["video_link"] = f"https://www.youtube.com/watch?v={vid}&t={sec(r['mentioned_at'])}s"
mainv = sources[0][2]
rows.sort(key=lambda r: (0 if mainv and mainv in r["video_link"] else 1 if r["video_link"] else 0.5, sec(r["mentioned_at"]) if r["mentioned_at"] else 0))
with open(p, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\r\n"); w.writeheader(); w.writerows(rows)
print("ok", len(rows))
