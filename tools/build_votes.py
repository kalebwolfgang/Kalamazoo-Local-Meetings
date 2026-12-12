"""build_votes.py MEETING_DIR [OVERRIDES.json]

Writes attendance.csv (one row per Commissioner) and votes.csv (one row per Commissioner per voted
agenda item) for one meeting, from what is already in the meeting folder:
- who sat on the Commission at that meeting: rosters/commission-seats.csv
- who was absent at the roll call: the "COMMISSIONERS ABSENT:" line in minutes.txt (a * after a name
  means the minutes footnote says that person arrived later), or, with no such line, the absences named
  in the info.txt notes ("Commissioner X was absent", "excused Commissioner X", ...)
- each vote: the count in agenda-items.csv, the names in no_votes, and names next to "abstain" in the notes

It stops and lists any vote it cannot settle (the count does not match the names it found). Settle those
with OVERRIDES.json (default: rosters/vote-overrides/FOLDER.json, kept in the repo so reruns give the same result), for example:
  {"arrived_late": ["Hoffman"], "left_early": ["Cooney"], "status": {"Anderson": "left and returned"}, "member_notes": {"Cooney": "Left at 8:20 p.m. (per minutes)."},
   "items": {"H1": {"absent": ["Cooney"], "abstain": [], "notes": {"Praedel": "On video ... (the table follows the minutes)."}}}}
Names are last names. An item override replaces what was worked out for that item.
"""
import csv, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import boards
B = boards.current()  # BOARD picks the board (tools/boards.py)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
d = sys.argv[1].rstrip("/")
folder = os.path.basename(d)
_ovp = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, "rosters", "vote-overrides", folder + ".json")
ov = json.load(open(_ovp)) if os.path.exists(_ovp) else {}
ORDER = {"committee-of-the-whole": 0, "special-committee-of-the-whole": 1, "retreat": 2, "budget-work-session": 3, "special-work-session": 3, "neighborhood-meeting": 3,
         "oath-of-office": 4, "special-business": 5, "business": 6}
def key(f):
    t = f[11:]
    return (f[:10], ORDER.get(re.sub(r"-\d+$", "", t), 9), f)
seats = boards.seats(folder)
if B["board"] == "City Commission": assert len(seats) == 7, f"{folder}: commission-seats.csv gives {len(seats)} members, not 7"
assert seats, f"{folder}: {B['seats']} has nobody seated at this meeting"
LAST = lambda n: [w for w in n.split() if w not in ("II", "III", "Jr.", "Sr.")][-1]  # "Lyonel LaGrone II" -> LaGrone
mem = [s["member"] for s in seats]; title = {s["member"]: s["title"] for s in seats}
def names_in(s): return [LAST(x) for x in mem if re.search(r"\b" + LAST(x) + r"\b", s)]

info = open(f"{d}/info.txt", encoding="utf-8").read(); notes = info[info.find("Notes:"):]
has_min = os.path.exists(f"{d}/minutes.txt")
source = "minutes" if has_min else "video"
absent, late, src_line = set(), set(), None
if has_min:
    m = re.search(r"^(?:COMMISSIONERS |MEMBERS )?ABSENT:\s*(.*)$", open(f"{d}/minutes.txt", encoding="utf-8").read(), re.M)
    if m:
        src_line = m.group(1)
        for x in mem:
            if re.search(r"\b" + LAST(x) + r"\b", src_line):
                absent.add(LAST(x))
                if re.search(r"\b" + LAST(x) + r"\*", src_line): late.add(LAST(x))
if src_line is None:
    pats = [r"((?:Mayor|Vice Mayor|Commissioners?) [A-Z][a-z]+(?:(?:,| and|, and) (?:Mayor |Vice Mayor |Commissioner )?[A-Z][a-z]+)*) (?:was|were) (?:absent|excused)",
            r"excused (?:(?:Mayor|Vice Mayor|Commissioners?) )?([A-Z][a-z]+(?:(?:,| and) (?:Commissioner )?[A-Z][a-z]+)*)",
            r"([A-Z][a-z]+)'s absence", r"no answer from (Commissioners? [A-Z][a-z]+(?: and [A-Z][a-z]+)?)",
            r"(Commissioners? [A-Z][a-z]+(?:,? and [A-Z][a-z]+)*) did not answer"]
    for p in pats:
        for m in re.finditer(p, notes): absent |= set(names_in(m.group(1)))
if src_line is None:  # with a minutes ABSENT line, only its * marks count as late arrivals
    for m in re.finditer(r"[^.;]*\b(?:arrived|took part later|arrives)\b[^.;]*", notes):
        late |= set(names_in(m.group(0))) & absent
if "arrived_late" in ov: late = set(ov["arrived_late"])  # an override replaces what was found
left = set(ov.get("left_early", []))
absent |= set(ov.get("absent_at_roll_call", []))

VOTE = re.compile(r"(\d+)-(\d+)(?:, (\d+) abstaining)?(?:, (\d+) absent)?")
H = ["meeting_date", "government", "board", "meeting"]
vrows, problems = [], []
items = list(csv.DictReader(open(f"{d}/agenda-items.csv", encoding="utf-8")))
for r in items:
    v = r["vote"]
    if not v: continue
    base = {k: r[k] for k in H}
    if v == "voice vote":
        vo = ov.get("items", {}).get(r["item"])  # an item override can name members not yet present (or gone)
        vab = set(vo.get("absent", [])) if vo is not None else absent - late
        for x in mem:
            st = "absent" if LAST(x) in vab else "yes"
            note = (vo or {}).get("notes", {}).get(LAST(x)) if st == "absent" else None
            vrows.append({**base, "item": r["item"], "member": x, "title": title[x], "vote": st, "source": source,
                          "note": note or ("Voice vote with no dissent recorded; individual votes were not called." if st == "yes" else "")})
        continue
    y, no, abn, absn = [int(g or 0) for g in VOTE.fullmatch(v).groups()]
    o = ov.get("items", {}).get(r["item"])
    nos = set(names_in(r["no_votes"]))
    if o is not None:
        ab_set, abst = set(o.get("absent", [])), set(o.get("abstain", []))
        if "no" in o: nos = set(o["no"])
    else:
        abst = set()
        for s in re.split(r"(?<=\.)\s", r["notes"]):
            if re.search(r"abstain", s, re.I) and not re.search(r"not abstaining", s, re.I): abst |= set(names_in(s))
        ab_set = None
        if absn == len(absent): ab_set = set(absent)
        elif absn == len(absent - late): ab_set = absent - late
        elif absn == len(absent | left): ab_set = absent | left
        elif absn > len(absent):
            extra = set()
            for s in re.split(r"(?<=\.)\s", r["notes"]):
                if re.search(r"left|absent for|did not vote|out of the room|not present for", s, re.I): extra |= set(names_in(s)) - nos - abst
            if len(absent | extra) == absn: ab_set = absent | extra
    if ab_set is None or len(nos) != no or len(abst) != abn or len(ab_set) != absn or (nos | abst) & ab_set:
        problems.append(f'{r["item"]} {v}: no={sorted(nos)} abstain={sorted(abst)} absent={sorted(ab_set) if ab_set is not None else "?"} (roll call absent {sorted(absent)}, late {sorted(late)})')
        continue
    for x in mem:
        L = LAST(x)
        st = "no" if L in nos else "abstain" if L in abst else "absent" if L in ab_set else "yes"
        vrows.append({**base, "item": r["item"], "member": x, "title": title[x], "vote": st, "source": source,
                      "note": (o or {}).get("notes", {}).get(L, "")})
if problems:
    print(f"{folder}: votes not settled; add them to an overrides file:"); print("\n".join("  " + p for p in problems)); sys.exit(1)

base = {k: items[0][k] for k in H} if items else None
if base is None:
    meeting = re.search(r"^Meeting: (.*)$", info, re.M).group(1)
    base = {"meeting_date": folder[:10], "government": B["government"], "board": B["board"], "meeting": meeting}
arows = []
mn = ov.get("member_notes", {})
for x in mem:
    L = LAST(x)
    if L in absent and L in late: st = "arrived late"
    elif L in absent: st = "absent"
    elif L in left: st = "left early"
    else: st = "present"
    st = ov.get("status", {}).get(L, st)
    arows.append({**base, "member": x, "title": title[x], "status": st, "source": source, "note": mn.get(L, "")})
def write(name, cols, rows):
    with open(f"{d}/{name}", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
write("attendance.csv", H + ["member", "title", "status", "source", "note"], arows)
write("votes.csv", H + ["item", "member", "title", "vote", "source", "note"], vrows)
print(f"ok: {folder}: {sum(1 for a in arows if a['status'] != 'present')} not present for the whole meeting, {len(vrows)} member votes")
