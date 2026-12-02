"""meeting_fields.py : fill the meeting-level columns of meeting-list.csv from what is already in the repo.
Run after a meeting is installed (before build_checklist.py). For each row it fills:
  civicclerk_event   from civicclerk-files.csv (or the Agenda link in info.txt)
  agenda_published, packet_published, minutes_published   from civicclerk-files.csv (CivicClerk "publishOn";
                     a later replacement can move this date, so it is the date CivicClerk shows now)
  minutes_status     official / DRAFT / unsigned / action minutes / packet copy only / not posted, from the
                     header of minutes.txt
  minutes_approved_on   the date in the info.txt "Minutes approved:" line, or "not approved" / "not yet"
  captions           yes / no (video has no captions) / no video, from transcript.txt and info.txt
  called_to_order, adjourned   from info.txt
Columns for meetings with no folder yet are left as they are. Add new CivicClerk files to civicclerk-files.csv
(file_id, civicclerk_event, folder, file, published_on, checked_on) from the Events API before running."""
import csv, glob, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NEW = ["civicclerk_event", "agenda_published", "packet_published", "minutes_published", "minutes_status",
       "minutes_approved_on", "captions", "called_to_order", "adjourned"]
p = os.path.join(ROOT, "meeting-list.csv")
rows = list(csv.DictReader(open(p, encoding="utf-8")))
base = [c for c in rows[0].keys() if c not in NEW and c != "notes"]
cols = base + NEW + ["notes"]
files = {r["file_id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "civicclerk-files.csv"), encoding="utf-8"))}
def status(mt):
    if not os.path.exists(mt): return "not posted"
    h = " ".join(l for l in open(mt, encoding="utf-8").read().split("\n")[:6] if l.startswith("#"))
    for pat, s in (("Action minutes", "action minutes"), ("NOT posted on CivicClerk", "packet copy only"),
                   ("DRAFT minutes", "DRAFT"), ("Unsigned minutes", "unsigned"), ("Official minutes", "official"),
                   ("Final minutes", "official"), ("# Minutes, document", "unsigned")):
        if pat in h: return s
    raise SystemExit(f"{mt}: cannot tell the minutes status from the header; add a pattern")
for r in rows:
    for c in NEW: r.setdefault(c, "")
    fs = glob.glob(os.path.join(ROOT, "kalamazoo-city", "*", "*", r["folder"], "info.txt"))
    for k, c in (("agenda_file_id", "agenda_published"), ("packet_file_id", "packet_published"), ("minutes_file_id", "minutes_published")):
        f = files.get(r[k].strip())
        if f: r[c] = f["published_on"]; r["civicclerk_event"] = f["civicclerk_event"]
    if not fs: continue
    d = os.path.dirname(fs[0]); info = open(fs[0], encoding="utf-8").read()
    m = re.search(r"portal\.civicclerk\.com/event/(\d+)/", info)
    if m and not r["civicclerk_event"]: r["civicclerk_event"] = m.group(1)
    r["minutes_status"] = status(os.path.join(d, "minutes.txt"))
    m = re.search(r"^Minutes approved: (.*)$", info, re.M)
    a = m.group(1) if m else ""
    r["minutes_approved_on"] = (re.match(r"\d{4}-\d\d-\d\d", a).group(0) if re.match(r"\d{4}-\d\d-\d\d", a)
                                else "not yet" if a.startswith("not yet") else "not recorded" if a.startswith("not recorded") else "not approved" if a.startswith("not approved")
                                else "not approved" if r["minutes_status"] == "not posted" else "")
    tp = os.path.join(d, "transcript.txt")
    if re.search(r"^Videos?: none found", info, re.M) or not os.path.exists(tp): r["captions"] = "no video"
    else:
        t = open(tp, encoding="utf-8").read()
        r["captions"] = "yes" if len(re.findall(r"^\[\d", t, re.M)) > 5 else "no"
    for key, c in (("Called to order", "called_to_order"), ("Adjourned", "adjourned")):
        m = re.search(rf"^{key}: (.*)$", info, re.M)
        v = m.group(1) if m else ""
        r[c] = "not recorded" if (not v or v.startswith("not recorded")) else re.sub(r" \(per minutes.*\)$", "", v)
with open(p, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
print("ok")
