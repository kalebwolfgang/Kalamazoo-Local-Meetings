"""add_chapters.py MEETING_DIR [MEETING_DIR ...] : write a chapter list (like YouTube chapters) at the top of each
transcript in the meeting folder, so a reader or an AI can jump straight to a part of the meeting.

The chapters come from the tables already in the folder: each agenda item's `introduced_at` (agenda-items.csv),
the first speaker of each public comment period (public-comment.csv), and the first commissioner comment
(commissioner-comments.csv). Only times that link to the same video as the transcript are used, so a meeting
streamed as two videos gets the right chapters in each transcript.

The block sits inside the header (every line starts with "#", so the other tools skip it) and is replaced on
each run, so run it again after any table changes. Transcripts with no captions are left alone."""
import csv, os, re, sys

START, END = "# Chapters (where each part starts in this video", "# End of chapters"


def sec(t):
    h, m, s = map(int, t.split(":"))
    return h * 3600 + m * 60 + s


def rd(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []


def short(t, n=110):
    t = " ".join(t.split())
    return t if len(t) <= n else t[: n - 3].rstrip(" ,;:") + "..."


def chapters(d, vid):
    ch = []
    for r in rd(os.path.join(d, "agenda-items.csv")):
        if r["introduced_at"] and f"v={vid}&" in r["introduced_link"]:
            ch.append((sec(r["introduced_at"]), f"{r['item']}  {short(r['title'])}"))
    pc = [r for r in rd(os.path.join(d, "public-comment.csv")) if r["video_time"] and f"v={vid}&" in r["video_link"]]
    i = 0
    while i < len(pc):
        j = i
        while j + 1 < len(pc) and pc[j + 1]["comment_period"] == pc[i]["comment_period"]: j += 1
        n = j - i + 1
        ch.append((sec(pc[i]["video_time"]), f"Public comment: {pc[i]['comment_period']} ({n} speaker{'s' * (n != 1)}, first speaker)"))
        i = j + 1
    cc = [r for r in rd(os.path.join(d, "commissioner-comments.csv")) if r["mentioned_at"] and f"v={vid}&" in r["video_link"]]
    if cc:
        first = min(cc, key=lambda r: sec(r["mentioned_at"]))
        members = len({r["member"] for r in cc})
        ch.append((sec(first["mentioned_at"]), f"Commissioner comments ({members} member{'s' * (members != 1)}, first topic)"))
    return sorted(ch, key=lambda x: x[0])


def ts(n):
    return f"{n // 3600}:{n % 3600 // 60:02d}:{n % 60:02d}"


for d in sys.argv[1:]:
    d = d.rstrip("/")
    for tp in sorted(f for f in os.listdir(d) if re.fullmatch(r"transcript(-.+)?\.txt", f)):
        p = os.path.join(d, tp)
        lines = open(p, encoding="utf-8").read().split("\n")
        if START in "\n".join(lines):  # drop the old block
            a = next(k for k, l in enumerate(lines) if l.startswith(START))
            b = next(k for k, l in enumerate(lines) if l.startswith(END))
            lines = lines[: a - 1 if a and lines[a - 1] == "#" else a] + lines[b + 1:]
        head = next((k for k, l in enumerate(lines) if not l.startswith("#")), len(lines))
        m = next((re.search(r"watch\?v=([\w-]+)", l) for l in lines[:head] if "watch?v=" in l), None)
        body = "\n".join(lines[head:])
        if not m or "[0:" not in body and not re.search(r"\[\d+:\d\d:\d\d\]", body):
            print(f"{p}: no captions or no video, skipped"); continue
        vid = m.group(1)
        ch = chapters(d, vid)
        if not ch:
            print(f"{p}: no chapter times found, skipped"); continue
        block = ["#", START + "; times come from agenda-items.csv, public-comment.csv and commissioner-comments.csv,",
                 "# so check the video for the exact moment. Each line: time, item or part, link to that moment.)"]
        block += [f"#   {ts(s)}  {t}  https://www.youtube.com/watch?v={vid}&t={s}s" for s, t in ch]
        block.append(END)
        lines = lines[:head] + block + lines[head:]
        open(p, "w", encoding="utf-8", newline="").write("\n".join(lines))
        print(f"{p}: {len(ch)} chapters")
