"""link_items.py : fill related_items in every agenda-items.csv, linking an item to the same matter at another meeting.
Run from anywhere after a meeting is added. It looks at items that were postponed, offered for first reading,
had a hearing set or held with no action, or were removed from the agenda, and finds the same matter at a later
meeting (within 150 days): first at the date the outcome names ("Postponed to March 18, 2024"), with a title at
least 50% alike, otherwise the next meeting whose title is at least 85% alike. Both items get a link:
"later: FOLDER ITEM" on the first and "earlier: FOLDER ITEM" on the second. Links are worked out by title,
so check new ones. An item offered for first reading is never linked to another first reading, and a "Public hearing" item on the named hearing date needs only 35% alike (Dec 12, 2026, Kaleb's OK). Links stay within one board (fixed Dec 6, 2026: a Civil Rights Board item was linked to a Planning Commission item). Rewrites the column for the whole archive each time."""
import csv, glob, os, re, sys, difflib, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import item_fields as I
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
paths = sorted(glob.glob(os.path.join(ROOT, "kalamazoo-city", "*", "*", "*", "agenda-items.csv")))
items = []
for p in paths:
    f = os.path.basename(os.path.dirname(p))
    for r in csv.DictReader(open(p, encoding="utf-8")): items.append((f, r))
norm = lambda t: re.sub(r"\s+", " ", re.sub(r"\((?:postpone|postponed)[^)]*\)", "", t, flags=re.I)).strip().lower()
D = lambda f: datetime.date.fromisoformat(f[:10])
ratio = lambda a, b: difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()
links = {}
def add(a, b):
    links.setdefault(a, []).append(f"later: {b[0]} {b[1]}"); links.setdefault(b, []).append(f"earlier: {a[0]} {a[1]}")
for f, r in items:
    o = r["outcome"].lower(); ot = I.outcome_type(r["outcome"])
    if not (ot in ("postponed", "first reading") or "hearing set" in o or o.startswith("hearing held, no action") or o.startswith("removed")): continue
    best = None
    md = re.search(r"(?:hearing set for|postponed to|moved to the) ([A-Z][a-z]+ \d+, \d{4})", r["outcome"], re.I)
    if md:
        tgt = datetime.datetime.strptime(md.group(1), "%B %d, %Y").date()
        hearing = "hearing set for" in o
        for g, s in items:
            if D(g) != tgt or s["item"] in ("A", "C") or s.get("board") != r.get("board"): continue
            # an item offered for first reading or set for a hearing comes back as the hearing or second reading,
            # never as another first reading (May 4, 2020: April 20 G10 had been linked to the H3b first reading)
            if ot == "first reading" and I.outcome_type(s["outcome"]) == "first reading": continue
            rt = ratio(r["title"], s["title"])
            # a public hearing item on the named date is the same matter even when its title is worded as a hearing
            ok = rt >= 0.5 or (hearing and s["section"].startswith("Public hearing") and rt >= 0.35)
            if ok and (best is None or rt > best[2]): best = (g, s, rt)
    if not best:
        for g, s in items:
            if g == f or not (0 < (D(g) - D(f)).days <= 150) or s["item"] in ("A", "C", "B1", "B2", "B3", "B4") or s.get("board") != r.get("board"): continue
            rt = ratio(r["title"], s["title"])
            if rt >= 0.85 and (best is None or (D(g), -rt) < (D(best[0]), -best[2])): best = (g, s, rt)
    if best: add((f, r["item"]), (best[0], best[1]["item"]))
n = 0
for p in paths:
    f = os.path.basename(os.path.dirname(p))
    rows = list(csv.DictReader(open(p, encoding="utf-8"))); cols = list(rows[0].keys()) if rows else None
    if not rows: continue
    for r in rows: r["related_items"] = "; ".join(links.get((f, r["item"]), []))
    with open(p, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(rows)
    n += sum(1 for r in rows if r["related_items"])
print(f"ok: {n} items have links")
