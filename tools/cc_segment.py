"""cc_segment.py MEETING_DIR [TRANSCRIPT] : print what is needed to tag commissioner comments for one meeting:
the minutes' Commissioner Comments section (who spoke, in order) and the transcript from where commissioner
comments start to the adjournment or closed session, one line per sentence with its time. Read it, then write
the rows with write_commissioner_comments.py (or cc() in rowhelpers.py) and check them with finish_cc.py."""
import os, re, sys
d = sys.argv[1].rstrip("/")
tp = sys.argv[2] if len(sys.argv) > 2 else os.path.join(d, "transcript.txt")
mt = os.path.join(d, "minutes.txt")
if os.path.exists(mt):
    m = open(mt, encoding="utf-8").read()
    i = m.find("[Commissioner Comment")
    if i < 0: i = m.upper().find("COMMISSIONER COMMENT")
    print("=== MINUTES" + ("" if i >= 0 else ": no commissioner comments section"))
    if i >= 0:
        j = re.search(r"\n\[(?!Commissioner Comment)[^\]]+\]", m[i + 5:])
        print(re.sub(r"\n\s*\n", "\n", m[i:i + 5 + (j.start() if j else 3000)]).strip()[:4000])
if not os.path.exists(tp): sys.exit("=== no transcript")
lines = [l for l in open(tp, encoding="utf-8").read().splitlines() if l.startswith("[")]
text = "\n".join(lines)
starts = [mm.start() for mm in re.finditer(r"(?i)commission(er)?s?'?(\s*\n\[[\d:]+\])? comments?|comments from (the )?commission|commissioner reports|commissioners? (that|who) would like to (make|share)", text)]
starts = [s for s in starts if s > len(text) * 0.35]
strict = [mm.start() for mm in re.finditer(r"(?i)commissioners?'?(\s*\n\[[\d:]+\])? comments", text) if mm.start() > len(text) * 0.35]
if strict: starts = strict
if not starts:
    tail = "\n".join(lines[-int(sys.argv[3]) if len(sys.argv) > 3 else -60:])
    sys.exit("=== transcript: no 'commissioner comments' found; the last lines are:\n" + tail)
s = text.rfind("\n", 0, starts[0]) + 1
e = re.search(r"(?i)\b(we are|we're|meeting is|stand) adjourned|adjourned at|(motion|move)\w* (that )?(to |we )?go into closed? session", text[s + 800:])
seg = text[s: s + 800 + e.end() + 300 if e else len(text)]
print(f"=== TRANSCRIPT ({len(seg.split())} words)")
print(re.sub(r"(\[[\d:]+\] (e|for|e e|oh|you|that|and|p for)\s*)+(?=\[|$)", " ", re.sub(r"\n", " ", seg)))
