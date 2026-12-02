"""Check and fill in a meeting's spreadsheets so every row is consistent and citable.

Run after writing public-comment.csv, public-comment-topics.csv, and agenda-items.csv
for a meeting. It:
- checks every topic is in topics.csv, and that every Other has a note
- checks every quote in public-comment-topics.csv appears word for word in the
  transcript, and sets mentioned_at to the time of the sentence it is in
- fills in categories, video links, topics_mentioned, and other_notes
- adds the absent count to every vote (7 members) and stops if any speaker has no topic row
- fills outcome_type, amounts and other_party in agenda-items.csv (see item_fields.py) when blank
- checks commissioner-comments.csv the same way as the topic file, if the meeting has one
Stops with an error if anything fails, so nothing unverified gets uploaded.

usage: finish_tables.py MEETING_DIR VIDEO_ID TOPICS.csv
"""
import csv
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import item_fields
import boards  # BOARD picks the board (tools/boards.py); the absent count uses its member count

mdir, vid, topics_path = sys.argv[1:4]
CATS = {r["topic"]: r["category"].split("; ") for r in csv.DictReader(open(topics_path, encoding="utf-8"))}


def sec(t):
    h, m, s = map(int, t.split(":"))
    return h * 3600 + m * 60 + s


def ts(n):
    return f"{n // 3600}:{n % 3600 // 60:02d}:{n % 60:02d}"


def link(t):
    return f"https://www.youtube.com/watch?v={vid}&t={sec(t)}s" if t else ""


def cats_for(topics):
    out = []
    for t in topics:
        assert t in CATS, f"topic not in topics.csv: {t}"
        out += [c for c in CATS[t] if c not in out]
    return out


def load_transcript(p):
    plain, times, cur, prev_space = "", [], 0, False
    for line in open(p, encoding="utf-8").read().splitlines():
        if line.startswith(("#", "---")) or not line.strip():
            continue
        for part in re.split(r"(\[\d+:\d{2}:\d{2}\] )", line + " "):
            m = re.match(r"\[(\d+):(\d{2}):(\d{2})\] ", part)
            if m:
                cur = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3])
                continue
            for ch in part:
                if ch.isspace():
                    if prev_space:
                        continue
                    ch, prev_space = " ", True
                else:
                    prev_space = False
                plain += ch
                times.append(cur)
    return plain, times


def read(name):
    with open(f"{mdir}/{name}", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames, list(r)


def write(name, cols, rows):
    with open(f"{mdir}/{name}", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)


plain, times = load_transcript(f"{mdir}/transcript.txt")

# public-comment-topics.csv
tcols, trows = read("public-comment-topics.csv")
QUOTE = "quote (exact words from transcript)"
for r in trows:
    q = r[QUOTE]
    if not q:  # no words in the captions (for example a microphone that was off): the topic comes from the minutes
        assert "minutes" in r["other_note"], f"a topic row with no quote must say it comes from the minutes: {r['speaker']}"
        r["video_link"] = link(r["mentioned_at"]) if r["mentioned_at"] else ""
        r["categories"] = "; ".join(cats_for([r["topic"]])); continue
    hits = [m.start() for m in re.finditer(re.escape(q), plain)]
    assert hits, f"quote not found in transcript: {q}"
    guess = sec(r["mentioned_at"]) if r.get("mentioned_at") else 0
    r["mentioned_at"] = ts(times[min(hits, key=lambda h: abs(times[h] - guess))])
    r["video_link"] = link(r["mentioned_at"])
    r["categories"] = "; ".join(cats_for([r["topic"]]))
    assert r["topic"] != "Other" or r["other_note"], f"Other needs a note: {q}"
trows.sort(key=lambda r: (r["comment_period"] != "General public comment", r["comment_period"], int(r["speaker_order"]), sec(r["mentioned_at"]) if r["mentioned_at"] else 0))
write("public-comment-topics.csv", tcols, trows)

# public-comment.csv
pcols, prows = read("public-comment.csv")
TM = "topics_mentioned (AI-assigned)"
missing_labels = []
for p in prows:
    mine = [r for r in trows if r["comment_period"] == p["comment_period"] and r["speaker_order"] == p["order"]]
    topics = list(dict.fromkeys(r["topic"] for r in mine))
    p[TM] = "; ".join(topics)
    p["categories"] = "; ".join(cats_for(topics))
    if mine:
        p["other_notes"] = "; ".join(dict.fromkeys(r["other_note"] for r in mine if r["other_note"]))
    else:
        missing_labels.append(f'{p["comment_period"]} #{p["order"]} {p["speaker"]}')
    p["video_link"] = link(p["video_time"])
assert not missing_labels, "every speaker needs at least one topic row (use Other with a note for a short comment): " + "; ".join(missing_labels)
write("public-comment.csv", pcols, prows)

# agenda-items.csv
acols, arows = read("agenda-items.csv")
import re as _re
for a in arows:
    v = a["vote"].strip()
    if v and v != "voice vote":
        m = _re.fullmatch(r"(\d+)-(\d+)(?:, (\d+) abstaining)?(?:, (\d+) absent)?", v)
        assert m, f'vote must look like "6-0", "5-0, 1 abstaining" or "6-0, 1 absent": {a["item"]} {v}'
        y, n, ab, _ = [int(x or 0) for x in m.groups()]
        size = 7 if boards.current()["board"] == "City Commission" else boards.size(a["meeting_date"] + "-" + boards.type_for_label(a["meeting"]))
        absent = size - (y + n + ab)   # members seated at this meeting (the City Commission has 7)
        assert absent >= 0, f'vote adds up to more than {size}: {a["item"]} {v}'
        a["vote"] = f"{y}-{n}" + (f", {ab} abstaining" if ab else "") + (f", {absent} absent" if absent else "")
    a["categories"] = "; ".join(cats_for(a["topics (AI-assigned)"].split("; ")))
    a["outcome_type"] = item_fields.outcome_type(a["outcome"])
    if not a["amounts (from the title)"]: a["amounts (from the title)"] = item_fields.amounts(a["title"])
    if not a["other_party (from the title)"]: a["other_party (from the title)"] = item_fields.other_party(a["title"])
    a["introduced_link"] = link(a["introduced_at"])
    a["vote_link"] = link(a["vote_at"])
write("agenda-items.csv", acols, arows)

# commissioner-comments.csv (optional): same checks as the public comment topic file
ccount = 0
if os.path.exists(f"{mdir}/commissioner-comments.csv"):
    ccols, crows = read("commissioner-comments.csv")
    for r in crows:
        q = r[QUOTE]
        if not q:  # no video or no words in the captions: the comment comes from the minutes
            assert "minutes" in r["note"], f"a board comment row with no quote must say it comes from the minutes: {r['member']}"
            r["categories"] = "; ".join(cats_for([r["topic"]])); continue
        hits = [m.start() for m in re.finditer(re.escape(q), plain)]
        if not hits and q and any(q in re.sub(r"\[\d+:\d{2}:\d{2}\] ", "", open(x, encoding="utf-8").read()).replace("\n", " ")
                                  for x in __import__("glob").glob(f"{mdir}/transcript-*.txt")):
            r["categories"] = "; ".join(cats_for([r["topic"]])); continue  # on another video of this meeting; finish_cc.py sets its time and link
        assert hits, f"commissioner comment quote not found in transcript: {q}"
        guess = sec(r["mentioned_at"]) if r.get("mentioned_at") else 0
        r["mentioned_at"] = ts(times[min(hits, key=lambda h: abs(times[h] - guess))])
        r["video_link"] = link(r["mentioned_at"])
        r["categories"] = "; ".join(cats_for([r["topic"]]))
        assert r["topic"] != "Other" or r["note"], f"Other needs a note: {q}"
    crows.sort(key=lambda r: sec(r["mentioned_at"]) if r["mentioned_at"] else 10**9)
    write("commissioner-comments.csv", ccols, crows); ccount = len(crows)

print(f"ok: {len(prows)} speakers, {len(trows)} topic mentions, {len(arows)} agenda items, {ccount} commissioner comment topics")
