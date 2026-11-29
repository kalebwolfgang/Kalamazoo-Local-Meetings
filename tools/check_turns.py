"""check_turns.py MEETING_DIR [MEETING_DIR ...]

Run after finish_tables.py. finish_tables.py puts each topic quote at its first match in the
transcript, so a short quote can land in another speaker's turn. This lists every topic row
whose time is outside its speaker's turn: from 10 seconds before the speaker's video_time to
the next speaker's video_time (or 12 minutes, whichever comes first). Lengthen any quote it
lists so it only matches inside the speaker's turn, then rerun finish_tables.py.

Rows with no video_time or no mentioned_at (no video, or an item on a second video) are skipped.
Prints "ok" for a meeting with no problems. Added Nov 29, 2026 (Kaleb's OK).
"""
import csv
import os
import sys


def sec(t):
    parts = [int(v) for v in t.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    return parts[0] * 3600 + parts[1] * 60 + parts[2]


def check(d):
    pc = os.path.join(d, "public-comment.csv")
    tp = os.path.join(d, "public-comment-topics.csv")
    if not (os.path.exists(pc) and os.path.exists(tp)):
        return 0
    speakers = list(csv.DictReader(open(pc, encoding="utf-8")))
    starts = sorted(sec(p["video_time"]) for p in speakers if p["video_time"])
    bad = 0
    for r in csv.DictReader(open(tp, encoding="utf-8")):
        match = [p for p in speakers
                 if p["comment_period"] == r["comment_period"] and p["order"] == r["speaker_order"]]
        if not match:
            print(f"{d}: NO SPEAKER for topic row {r['comment_period']} #{r['speaker_order']}")
            bad += 1
            continue
        p = match[0]
        if not p["video_time"] or not r["mentioned_at"]:
            continue
        s = sec(p["video_time"])
        end = min([x for x in starts if x > s] + [s + 720])
        t = sec(r["mentioned_at"])
        if not (s - 10 <= t <= end):
            bad += 1
            q = r["quote (exact words from transcript)"]
            print(f"{d}: OUTSIDE TURN {r['comment_period']} #{r['speaker_order']} {r['speaker']} "
                  f"({r['topic']}): quote at {r['mentioned_at']}, speaker starts {p['video_time']}: {q[:60]!r}")
    return bad


total = 0
for d in sys.argv[1:]:
    n = check(d)
    total += n
    if n == 0 and len(sys.argv) == 2:
        print("ok")
if len(sys.argv) > 2:
    print("ok" if total == 0 else f"{total} problems")
sys.exit(1 if total else 0)
