"""Check the whole archive for problems before a commit. Run from the repo root:  python3 tools/check_site.py

Prints PROBLEM lines (fix before committing), NOTE lines (worth a look), and
NAME lines: speaker names that look like a spelling of another name but are not
yet in rosters/name-variants.csv (add them to a group there) or in
rosters/name-pairs-checked.csv (add them there if they are different people).
Exits with status 1 if there are any PROBLEM lines.
"""
import csv, glob, os, re, collections, difflib, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vocab, boards
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EM = chr(0x2014)  # the em dash character
problems, notes = [], []
def bad(m): problems.append(m)
def note(m): notes.append(m)
rd = lambda p: list(csv.DictReader(open(p, encoding="utf-8")))
ml = rd("meeting-list.csv"); mlf = {r["folder"]: r for r in ml}
audit = rd("audit.csv")
topics = {r["topic"] for r in rd("topics.csv")}
folders = sorted(f for f in glob.glob("kalamazoo-city/*/*/*/") if not f.startswith("kalamazoo-city/budgets/"))  # budgets are not meetings
names = {os.path.basename(f.rstrip("/")) for f in folders}
for r in ml:
    if r["folder"] not in names and "Cancelled" not in r["notes"] and not r["notes"].startswith("Rescheduled"):
        note(f"meeting-list.csv: {r['folder']} has no folder yet (not started)")
for x in audit:
    if x["folder"].startswith("budgets/"):
        if not os.path.isfile(f"kalamazoo-city/{x['folder']}/info.txt"): bad(f"audit.csv: budget folder {x['folder']} does not exist")
        elif "audit.csv" not in open(f"kalamazoo-city/{x['folder']}/info.txt", encoding="utf-8").read(): bad(f"audit.csv: kalamazoo-city/{x['folder']}/info.txt should say its record issues are in audit.csv")
    elif x["folder"] not in names: bad(f"audit.csv: folder {x['folder']} does not exist")
    if x["status"] not in vocab.AUDIT_STATUS: bad(f"audit.csv: status {x['status']!r} for {x['folder']}")
    if x["category"] not in vocab.AUDIT_CATEGORIES: bad(f"audit.csv: category {x['category']!r} for {x['folder']} is not in tools/vocab.py")
for r in ml:
    if r["folder"] not in names: continue
    for c, allowed in (("minutes_status", vocab.MINUTES_STATUS), ("captions", vocab.CAPTIONS)):
        if r.get(c) not in allowed: bad(f"meeting-list.csv {r['folder']}: {c} {r.get(c)!r} (run tools/meeting_fields.py)")
    if not re.fullmatch(r"\d{4}-\d\d-\d\d|not approved|not yet|not recorded", r.get("minutes_approved_on", "")): bad(f"meeting-list.csv {r['folder']}: minutes_approved_on {r.get('minutes_approved_on')!r}")
HESHE = re.compile(r"\b(he|she|him|her|his|hers|himself|herself)\b", re.I)
unq = lambda t: re.sub(r'"[^"]*"|\u201c[^\u201d]*\u201d', "", t)
def pronouns(where, text):
    if HESHE.search(unq(text)): bad(f"{where}: uses he or she in a note (use the name or role again): {text[:80]!r}")
VOTE = re.compile(r"(\d+)-(\d+)(?:, (\d+) abstaining)?(?:, (\d+) absent)?")
def sec(t):
    h, m, s = map(int, t.split(":")); return h * 3600 + m * 60 + s
for f in folders:
    n = os.path.basename(f.rstrip("/")); m = mlf.get(n)
    _bk, _b = boards.by_folder(f); SIZE = boards.size(n, _b)
    if not m: bad(f"{n}: folder is not in meeting-list.csv"); continue
    for p in glob.glob(f + "*.csv") + glob.glob(f + "packet/*.csv"):
        raw = open(p, "rb").read()
        if raw.count(b"\n") != raw.count(b"\r\n"): bad(f"{p}: not Windows line endings (CRLF)")
    for p in glob.glob(f + "*.csv") + [f + "info.txt", f + "minutes.txt", f + "packet/corrections.txt"]:
        if os.path.exists(p) and EM in open(p, encoding="utf-8").read(): bad(f"{p}: contains an em dash")
    if os.path.exists(f + "packet/needs-review.txt"): bad(f"{n}: packet/needs-review.txt was not deleted")
    if os.path.exists(f + "packet/index.csv"):
        for r in rd(f + "packet/index.csv"):
            if r["text_file"] and not os.path.exists(os.path.normpath(f + "packet/" + r["text_file"])): bad(f"{n}: index.csv lists missing file {r['text_file']}")
    if os.path.isdir(f + "packet") and not os.path.exists(f + "packet/corrections.txt"): bad(f"{n}: packet/corrections.txt is missing")
    for p in glob.glob(f + "*.csv"):
        for r in rd(p):
            for k, v in r.items():
                if k and v and ("note" in k): pronouns(f"{n} {os.path.basename(p)}", v)
    # a meeting not held yet (meeting-list.csv notes start "Not held yet") needs only info.txt and agenda.txt (Kaleb, Dec 21, 2026)
    notheld = m["notes"].startswith("Not held yet")
    if notheld and "Not held yet" not in (open(f + "info.txt", encoding="utf-8").read() if os.path.exists(f + "info.txt") else ""): bad(f"{n}: meeting-list.csv says not held yet, but info.txt does not")
    for need in ("info.txt", "agenda.txt", "transcript.txt", "public-comment.csv", "public-comment-topics.csv", "agenda-items.csv", "attendance.csv", "votes.csv", "appointments.csv"):
        if notheld and need not in ("info.txt", "agenda.txt"): continue
        if need == "transcript.txt" and not m.get("video_id") and os.path.exists(f + "info.txt") and "Video: none found" in open(f + "info.txt", encoding="utf-8").read(): continue  # no video exists for this meeting
        if not os.path.exists(f + need): bad(f"{n}: missing {need}")
    if not os.path.exists(f + "info.txt"): continue
    info = open(f + "info.txt", encoding="utf-8").read()
    for l in info.split("Notes:", 1)[-1].split("\n") if "Notes:" in info else []:
        if l.strip(): pronouns(f"{n} info.txt", l)
    for k in ("agenda_file_id", "packet_file_id", "minutes_file_id"):
        if m[k] and f"/{m[k]}" not in info and "none posted" not in info: bad(f"{n}: {k} {m[k]} is not linked in info.txt")
    if m["video_id"] and m["video_id"] not in info: bad(f"{n}: video {m['video_id']} is not in info.txt")
    a = [x for x in audit if x["folder"] == n]
    if a and "Staff record issue" not in info and "Possible staff record issue" not in info: bad(f"{n}: audit.csv has rows but info.txt lists no staff record issues")
    if "staff record issue" in info.lower() and not a: bad(f"{n}: info.txt lists staff record issues but audit.csv has no rows")
    if a and "See info.txt and audit.csv" not in m["notes"]: bad(f"{n}: meeting-list.csv notes should say 'See info.txt and audit.csv for staff record issues.'")
    if os.path.exists(f + "public-comment.csv"):
        for r in rd(f + "public-comment.csv"):
            if not r["topics_mentioned (AI-assigned)"].strip(): bad(f"{n}: speaker {r['speaker']} has no topic label")
            sa = r["spoke_about (from minutes)"]
            if sa.startswith("(") and sa.endswith(")") and sa not in vocab.SPOKE_PLACEHOLDERS: bad(f"{n}: spoke_about placeholder {sa!r} is not in tools/vocab.py")
            if r["residency"] not in vocab.RESIDENCY: note(f"{n}: residency {r['residency']!r} for {r['speaker']} (fine if the minutes say it)")
            if r["video_time"] and f"t={sec(r['video_time'])}s" not in r["video_link"]: bad(f"{n}: {r['speaker']} video link does not match the time")
    if os.path.exists(f + "public-comment-topics.csv"):
        for r in rd(f + "public-comment-topics.csv"):
            if r["topic"] not in topics: bad(f"{n}: unknown topic {r['topic']!r}")
            if r["topic"] == "Other" and not r["other_note"].strip(): bad(f"{n}: Other without a note")
    if os.path.exists(f + "commissioner-comments.csv"):
        for r in rd(f + "commissioner-comments.csv"):
            if r["topic"] not in topics: bad(f"{n} commissioner-comments.csv: unknown topic {r['topic']!r}")
            if r["topic"] == "Other" and not r["note"].strip(): bad(f"{n} commissioner-comments.csv: Other without a note")
            if not r["quote (exact words from transcript)"] and "minutes" not in r["note"]: bad(f"{n} commissioner-comments.csv: a row with no quote must say it comes from the minutes")
            if r["mentioned_at"] and f"t={sec(r['mentioned_at'])}s" not in r["video_link"]: bad(f"{n} commissioner-comments.csv: {r['member']} link does not match the time")
    if os.path.exists(f + "agenda-items.csv"):
        for r in rd(f + "agenda-items.csv"):
            if r["section"].split(" (")[0] not in vocab.SECTIONS: bad(f"{n} {r['item']}: section {r['section']!r} is not in tools/vocab.py")
            if r["outcome_type"] not in vocab.OUTCOME_TYPES: bad(f"{n} {r['item']}: outcome_type {r['outcome_type']!r}")
            # amounts: each one a clean dollar figure, no stray comma from the title ("$588,062,"), separated by "; " (rule since Dec 6, 2026)
            for a in filter(None, r.get("amounts (from the title)", "").split("; ")):
                # a misprinted amount copied from the record is fine when the notes say so (2026-03-16 G8 "$171,00.00")
                if not re.fullmatch(r"\$\d+(?:,\d{3})*(?:\.\d+)?(?: (?:million|billion))?", a) and a not in r.get("notes", ""): bad(f"{n} {r['item']}: amount {a!r} is not a clean dollar figure")
            v = r["vote"]
            if v and v != "voice vote":
                mm = VOTE.fullmatch(v)
                if not mm: bad(f"{n} {r['item']}: vote {v!r} is not in the usual form"); continue
                y, no, ab, ad = [int(x or 0) for x in mm.groups()]
                if y + no + ab + ad != SIZE: bad(f"{n} {r['item']}: vote {v!r} does not add up to {SIZE} members")
            for k, l in (("introduced_at", "introduced_link"), ("vote_at", "vote_link")):
                if r[k] and f"t={sec(r[k])}s" not in r[l]: bad(f"{n} {r['item']}: {k} link does not match the time")
    if os.path.exists(f + "attendance.csv"):
        att = rd(f + "attendance.csv")
        # headers only is allowed when the record cannot show who attended (no minutes and no video, as on Dec 4, 2024)
        nothing = os.path.exists(f + "info.txt") and "headers only: the record does not show who attended" in open(f + "info.txt", encoding="utf-8").read()
        if len(att) != SIZE and not (nothing and not att): bad(f"{n}: attendance.csv has {len(att)} rows, not {SIZE}")
        for r in att:
            if r["status"] not in vocab.ATTENDANCE: bad(f"{n}: attendance status {r['status']!r}")
    if os.path.exists(f + "votes.csv"):
        vc = collections.Counter()
        for r in rd(f + "votes.csv"):
            if r["vote"] not in vocab.VOTES: bad(f"{n}: vote {r['vote']!r}")
            vc[r["item"]] += 1
        for it, k in vc.items():
            if k != SIZE: bad(f"{n}: votes.csv has {k} rows for {it}, not {SIZE}")
for x in audit:
    pronouns("audit.csv", x["issue"]); pronouns("audit.csv", x["evidence"])
# every column of every table is explained in columns.csv
cols_doc = {(r["file"], r["column"]) for r in rd("columns.csv")}
def documented(name, p):
    for c in next(csv.reader(open(p, encoding="utf-8")), []):
        if (name, c) not in cols_doc and ("(every meeting table)", c) not in cols_doc: bad(f"columns.csv: no row for {name} column {c!r}")
for f in folders:
    for p in glob.glob(f + "*.csv"): documented(os.path.basename(p), p)
    if os.path.exists(f + "packet/index.csv"): documented("packet/index.csv", f + "packet/index.csv")
    # transcripts with captions carry a chapter list (tools/add_chapters.py)
    for p in glob.glob(f + "transcript*.txt"):
        t = open(p, encoding="utf-8").read()
        if re.search(r"^\[\d+:\d\d:\d\d\]", t, re.M) and "# Chapters (" not in t and os.path.basename(p) == "transcript.txt":
            bad(f"{os.path.basename(f.rstrip('/'))}: transcript.txt has no chapter list (run tools/add_chapters.py)")
for p in [x for x in glob.glob("*.csv") if x != "columns.csv"] + glob.glob("rosters/*.csv"): documented(p, p)
# combined/ must match the meeting folders (rebuild with tools/build_tables.py)
import tempfile, subprocess, filecmp
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run([sys.executable, "tools/build_tables.py", tmp], check=True, capture_output=True)
    new = {os.path.relpath(p, tmp) for p in glob.glob(os.path.join(tmp, "**", "*.*"), recursive=True)}
    old = {os.path.relpath(p, "combined") for p in glob.glob(os.path.join("combined", "**", "*.*"), recursive=True)}
    for x in sorted(new | old):
        if x not in new or x not in old or not filecmp.cmp(os.path.join(tmp, x), os.path.join("combined", x), shallow=False):
            bad(f"combined/{x} is out of date (run tools/build_tables.py)")
# possible new spelling variants (item 5)
spk = collections.defaultdict(set)
for f in folders:
    if os.path.exists(f + "public-comment.csv"):
        for r in rd(f + "public-comment.csv"):
            s = r["speaker"].strip()
            if s and not re.match(r"(?i)(anonymous|unnamed|an anonymous)", s): spk[s].add(r["meeting_date"])
group = {r["spelling"]: r["name_group"] for r in rd("rosters/name-variants.csv")}
root = lambda s: group.get(s, s)
checked = {frozenset((root(r["name_a"]), root(r["name_b"]))) for r in rd("rosters/name-pairs-checked.csv")}
key = lambda s: re.sub(r"[^a-z ]", "", s.lower()).split()
ns = sorted(spk)
for i, x in enumerate(ns):
    for y in ns[i + 1:]:
        if group.get(x) and group.get(x) == group.get(y): continue
        if frozenset((root(x), root(y))) in checked: continue
        kx, ky = key(x), key(y)
        if not kx or not ky: continue
        whole = difflib.SequenceMatcher(None, " ".join(kx), " ".join(ky)).ratio()
        same_last = len(kx) > 1 and len(ky) > 1 and kx[-1] == ky[-1] and difflib.SequenceMatcher(None, kx[0], ky[0]).ratio() > 0.6
        if whole >= 0.8 or same_last:
            print(f"NAME: {x!r} ({', '.join(sorted(spk[x]))}) looks like {y!r} ({', '.join(sorted(spk[y]))})")
for m in notes: print("NOTE:", m)
for m in problems: print("PROBLEM:", m)
print(f"{len(problems)} problems, {len(notes)} notes")
sys.exit(1 if problems else 0)
