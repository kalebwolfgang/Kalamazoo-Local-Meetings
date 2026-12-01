"""appointments.py MEETING_DIR : write appointments.csv (one row per person appointed, reappointed, nominated or
given a term extension) from the agenda item titles in agenda-items.csv. Titles that name no one (for example the
yearly "appointment and assignment of City Commissioners") are skipped. Prints each row so it can be checked;
fix odd titles by hand in the CSV afterwards. Rows copy the title's wording; status comes from the item's outcome."""
import csv, re, sys
d = sys.argv[1].rstrip("/")
H = ["meeting_date", "government", "board", "meeting", "item", "person", "action", "body", "role", "term", "status", "note"]
ACT = r"(?:re-?appointment|appointment|nomination|extension)"
def status(outcome, person):
    o = outcome.lower()
    if o.startswith("removed"): return "removed from the agenda"
    if o.startswith("postponed"): return "postponed"
    if person and person.split()[-1].lower() in o and "withdrawn" in o: return "withdrawn"
    if o.startswith(("approved", "adopted")): return "approved"
    return o
ABBR = r"(?<!\bDr)(?<!\bRev)(?<!\bMr)(?<!\bMs)(?<!\bMrs)(?<!\b[A-Z])"
TERMSTOP = r" for (?:an? |the )?(?:full |partial |three-year |six-month )?(?:term|terms|six months)"
def parse(title):
    t = " ".join(title.split())
    out = []
    # "recommendation ... that NAME be reappointed as ROLE on the BODY"
    for m in re.finditer(r"that (.+?) be (re)?appointed as (.+?) on the (.+?)(?:\.$|$)", t):
        out.append(dict(person=m.group(1), action="recommendation for " + ("reappointment" if m.group(2) else "appointment"),
                        body=m.group(4).rstrip("."), role=m.group(3), term=""))
    # "appointments of A and B to the BODY"
    m = re.search(r"approving the appointments of (.+?) and (.+?) to the (.+?)(?:\.$|$)", t)
    if m:
        for p in (m.group(1), m.group(2)):
            out.append(dict(person=p, action="appointment", body=m.group(3).rstrip("."), role="", term=""))
    head = re.search(r"(?:appointments?|reappointments?|re-appointments?|nominations?|term extensions)(?: and (?:re-?appointments?|term extensions))? (?:to|for) the ([A-Z][^:;]+?):", t)
    hb = head.group(1).strip() if head and not re.search(r"following|boards, commissions", head.group(1)) else ""
    hb = re.sub(r"^following ", "", hb)
    for p in re.split(r"(?=\bthe (?:Mayor's )?(?:re-?appointment|appointment|nomination|extension) of )", t)[1:]:
        m = re.match(r"the (?:Mayor's )?(re-?appointment|appointment|nomination|extension) of (.+?)(?:'s term| to the | as | for |" + TERMSTOP[1:] + r"| effective| under |" + ABBR + r"\.|,|;|$)", p)
        if not m: continue
        act, person = m.group(1), m.group(2).strip()
        if re.match(r"(?i)(city commissioners|the following|additional)", person): continue
        if act == "nomination": person = re.sub(r" for (?:re)?appointment$", "", person)
        body = re.search(r" (?:to|on) the (.+?)(?: as (?!one of)|" + TERMSTOP + r"| effective| under |,|;|" + ABBR + r"\.(?:\s|$)|$)", p)
        role = re.search(r" as (?:an? |the )?(.+?)(?:" + TERMSTOP + r"| to the | effective| under |,|;|" + ABBR + r"\.(?:\s|$)|$)", p)
        term = re.search(r"((?:full |partial |three-year )?term (?:expiring|ending|beginning)[^.;]*?\d{4}|terms expiring[^.;]*?\d{4}|for six months, to expire on [^,]+, \d{4}|effective [A-Z][a-z]+ \d+, \d{4})", p)
        b = body.group(1).strip() if body else hb
        out.append(dict(person=person, action={"re-appointment": "reappointment", "extension": "term extension"}.get(act, act),
                        body=b, role=role.group(1).strip() if role else "", term=term.group(1).strip() if term else ""))
    return out
rows = []
for r in csv.DictReader(open(f"{d}/agenda-items.csv", encoding="utf-8")):
    if not re.search(r"appoint|nominat|term extension|extension of .+ term", r["title"], re.I) or re.search(r"salar", r["title"], re.I): continue
    for a in parse(r["title"]):
        rows.append({"meeting_date": r["meeting_date"], "government": r["government"], "board": r["board"], "meeting": r["meeting"],
                     "item": r["item"], **a, "status": status(r["outcome"], a["person"]), "note": ""})
with open(f"{d}/appointments.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=H); w.writeheader(); w.writerows(rows)
for x in rows: print(f'{x["item"]} | {x["person"]} | {x["action"]} | {x["body"]} | {x["role"]} | {x["term"]} | {x["status"]}')
