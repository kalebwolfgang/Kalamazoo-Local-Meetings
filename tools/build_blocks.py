#!/usr/bin/env python3
"""Build the building-block tables in blocks/ (see data-plan.md).

Run from the repo root: python3 tools/build_blocks.py

Hand-entered records live in the lists below (one place, so a rerun gives the same files).
The script adds:
  - blocks/appearances.csv: every meeting item where a record came up (from the RECORDS list),
  - blocks/grant-conditions.csv: every numbered condition in the award packages listed in AWARD_PACKAGES,
    read from the packet text files, with the packet page of each condition.
Facts about an item (outcome, vote, packet pages, video times) stay in agenda-items.csv; the
block tables point to it by folder and item, so nothing is copied twice.
First pass (Dec 11, 2026): City of Kalamazoo City Commission 2026, items about grants and similar
money, filled from the agenda titles only. Funder, program, match and conditions are read from
the packets one meeting date at a time; `checked` says how far each row has been read.
"""
import csv, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CC = "kalamazoo-city/city-commission"
GOV = "City of Kalamazoo"
OUT = os.path.join(ROOT, "blocks")

def folder_path(folder):
    return os.path.join(ROOT, CC, folder[:4], folder)

# ---------------------------------------------------------------- organizations
# org_id, name, kind, other spellings
ORGS = [
    ("ORG-0001", "Irving S. Gilmore Foundation", "foundation", ""),
    ("ORG-0002", "Kalamazoo Friends of Recreation", "nonprofit", ""),
    ("ORG-0003", "State of Michigan", "state government", ""),
    ("ORG-0004", "Michigan Municipal Risk Management Association", "insurance pool", "MMRMA"),
    ("ORG-0005", "Michigan Department of Transportation", "state agency", "MDOT"),
    ("ORG-0006", "U.S. Department of Justice", "federal agency", "DOJ"),
    ("ORG-0007", "Michigan Department of Environment, Great Lakes, and Energy", "state agency", "EGLE"),
    ("ORG-0008", "United Way of South Central Michigan", "nonprofit", ""),
    ("ORG-0009", "Kalrecovery I Limited Dividend Housing Association Limited Partnership", "developer", "Kalrecovery"),
    ("ORG-0010", "Community Economic Development Association of Michigan", "nonprofit", "CEDAM"),
    ("ORG-0011", "MDDL", "company", ""),
    ("ORG-0012", "Brownfield Redevelopment Authority", "city authority", ""),
    ("ORG-0013", "National Fish and Wildlife Foundation", "foundation", ""),
    ("ORG-0014", "Local Initiatives Support Corporation", "nonprofit", "LISC"),
    ("ORG-0015", "Downtown Economic Growth Authority", "city authority", "DEGA"),
    ("ORG-0016", "Community Homeworks", "nonprofit", ""),
    ("ORG-0017", "Peregrine Huff Foundation", "foundation", ""),
    ("ORG-0018", "Michigan Economic Development Corporation", "state agency", "MEDC"),
    ("ORG-0019", "Motmot", "company", ""),
    ("ORG-0020", "Continuum of Care", "partnership", ""),
    ("ORG-0021", "Office of Justice Programs, Bureau of Justice Assistance", "federal agency", "OJP; BJA"),
    ("ORG-0022", "Office of Community Oriented Policing Services", "federal agency", "COPS Office"),
]

# ---------------------------------------------------------------- money records
# money_id, kind, direction, title (short, plain), amount (as printed), from_org, to_org,
# program, award_number, matter_id, status, checked, notes
# direction: "to the City" (City receives), "from the City" (City pays or passes money on)
# checked: "title only" = filled from the agenda title; "packet" = read from the packet
M = "KZO-MONEY-2026-"
MONEY = [
    (M+"001", "donation", "to the City", "Verburg Park renovations", "up to $30,000", "ORG-0002", "", "", "", "", "accepted", "title only", ""),
    (M+"002", "grant", "to the City", "Downtown Ambassadors Program", "$50,000", "ORG-0001", "", "", "", "", "accepted", "title only", ""),
    (M+"003", "state funds", "to the City", "Patrol vehicle purchase and upfitting (Public Act 120 of 2024)", "$63,672.19", "ORG-0003", "", "Public Act 120 of 2024", "", "", "accepted", "title only", ""),
    (M+"004", "grant", "to the City", "Risk Avoidance Program grant and Certification and Accreditation grant", "$193,775 (total of two grants)", "ORG-0004", "", "Risk Avoidance Program; Certification and Accreditation", "", "", "accepted", "title only", "Two grants in one item; split into two rows once the packet is read."),
    (M+"005", "grant", "to the City", "Winchell Avenue and Howard Street infrastructure improvements (MDOT Contract No. 25-5691)", "$47,367", "ORG-0005", "", "Safe Routes to School", "MDOT Contract No. 25-5691", "KZO-MATTER-2026-003", "accepted", "title only", "Withdrawn Feb 16, 2026, approved Mar 16, 2026."),
    (M+"006", "grant", "to the City", "2025 COPS Hiring Program award: 10 new officer positions", "$1,250,000 (budget amendment $1,520,000)", "ORG-0022", "", "FY25 COPS Hiring Program", "15JCOPS-25-GG-00933-UHPX", "KZO-MATTER-2026-002", "not accepted", "packet (conditions only)", "Removed from the agenda Mar 2 and Apr 6, 2026 at City Manager Hankins's request; on Apr 6 Hankins said this means not accepting the grant at this time (agenda-items.csv notes). The award package includes Condition 2, Compliance with 8 U.S.C. 1373 (Mar 2, 2026 packet page 62)."),
    (M+"007", "grant application", "to the City", "State High Water Infrastructure Grant application", "", "ORG-0007", "", "State High Water Infrastructure Grant", "", "", "applied", "title only", ""),
    (M+"008", "loan", "from the City", "ARPA grant to Kalrecovery converted to a deferred loan: 48-unit housing project, 46 permanent supportive housing units", "$700,000", "", "ORG-0009", "ARPA", "", "KZO-MATTER-2026-004", "approved", "title only", "Addendum to a subrecipient agreement."),
    (M+"009", "grant", "to the City", "Redevelopment Ready Communities technical assistance grant (housing development analysis by MDDL)", "$25,000", "ORG-0010", "", "Redevelopment Ready Communities", "", "", "accepted", "title only", "Same item approves a $25,000 sole source agreement with MDDL (ORG-0011)."),
    (M+"010", "grant", "to the City", "Brownfield Redevelopment Grant for the Kalrecovery Housing Project", "$1,000,000", "ORG-0007", "ORG-0012", "Brownfield Redevelopment Grant", "", "KZO-MATTER-2026-004", "accepted", "title only", "Accepted by the Brownfield Redevelopment Authority with the Commission's authorization."),
    (M+"011", "grant", "to the City", "Portage Street 4-to-3 lane conversion with bike lanes, Cork Street to Stockbridge Avenue (MDOT Contract No. 26-5078)", "$1,039,402 total: $750,000 federal grant funds, $289,402 City share", "ORG-0005", "", "", "MDOT Contract No. 26-5078", "", "approved", "title only", "Federal grant funds through MDOT; the federal program is not named in the title."),
    (M+"012", "grant", "to the City", "Funding package: Railroad Crossing Elimination Grant and State Incentive Payments", "$3,225,000", "", "", "Railroad Crossing Elimination Grant; State Incentive Payments", "", "", "accepted", "title only", ""),
    (M+"013", "grant amendment", "to the City", "Reed Court floodplain project construction: grant increase and longer period of performance", "$588,062 (increase)", "ORG-0013", "", "", "", "", "approved", "title only", ""),
    (M+"014", "grant", "to the City", "Kalamazoo Avenue two-way conversion (MDOT subrecipient agreement)", "$16,808,308", "ORG-0005", "", "", "", "", "approved", "title only", "Subrecipient agreement; the federal program is not named in the title."),
    (M+"015", "grant amendment", "from the City", "Rental rehabilitation: 3rd amendment to the LISC subrecipient agreement (more time)", "", "", "ORG-0014", "", "", "", "approved", "title only", "Extends the timeframe; no amount in the title."),
    (M+"016", "grant", "to the City", "2026 holiday events and programming", "$80,000", "ORG-0001", "", "", "", "", "accepted", "title only", "Same item accepts KZO-MONEY-2026-017."),
    (M+"017", "donation", "to the City", "2026 holiday events and programming", "$30,000", "ORG-0015", "", "", "", "", "accepted", "title only", "Same item accepts KZO-MONEY-2026-016."),
    (M+"018", "grant", "from the City", "Single-family owner-occupied critical and code enforcement repairs", "$135,000", "", "ORG-0016", "Housing Development Fund", "", "", "approved", "title only", ""),
    (M+"019", "grant", "to the City", "Arcadia Creek corridor stormwater preliminary engineering (MDOT Contract No. 26-5303, amendment to a subrecipient agreement)", "$2,661,433.50 (budget amendment)", "ORG-0005", "", "", "MDOT Contract No. 26-5303", "", "approved", "title only", ""),
    (M+"020", "grant application", "to the City", "Outdoor Recreation Legacy Grant application: Arcadia Creek Festival Place renovations", "", "", "", "Outdoor Recreation Legacy Grant", "", "", "applied", "title only", ""),
    (M+"021", "grant", "to the City", "Water Street Placemaking Design Project (DEGA budget amendment)", "$40,000", "ORG-0017", "ORG-0015", "", "", "", "approved", "title only", "Grant to DEGA; the Commission approved the DEGA budget amendment."),
    (M+"022", "grant", "to the City", "Robotic inspection of water transmission main (grant project agreement with MEDC and Motmot)", "", "ORG-0018", "", "", "", "", "approved", "title only", "Motmot (ORG-0019) is the third party in the agreement; no amount in the title."),
    (M+"023", "grant", "from the City", "Winter shelter services", "$450,000", "", "ORG-0008", "", "", "", "approved", "title only", "Agreement with the United Way of South Central Michigan / Continuum of Care (ORG-0020)."),
    (M+"024", "grant", "to the City", "Public Safety patrol vehicles (FY2026 Byrne Discretionary Community Project Grants)", "$490,000", "ORG-0021", "", "FY2026 Byrne Discretionary Community Project Grants/Byrne Discretionary Grants Program", "15PBJA-26-GG-00895-BRND", "KZO-MATTER-2026-001", "accepted", "packet (conditions only)", "Accepted Nov 16, 2026 (5-2); reconsidered and accepted again Nov 23, 2026 (4-3) with the City Manager's safeguards and a reservation of rights letter. Conditions 51 and 52 are the immigration conditions (Nov 16, 2026 packet pages 63-64)."),
]

# ---------------------------------------------------------------- appearances
# record_id, folder, item, role
APPEAR = [
    (M+"001", "2026-01-05-business", "G5", "acceptance"),
    (M+"002", "2026-01-05-business", "G6", "acceptance"),
    (M+"003", "2026-02-16-business", "G13", "acceptance"),
    (M+"004", "2026-02-16-business", "G14", "acceptance"),
    (M+"005", "2026-02-16-business", "H3", "contract approval (withdrawn)"),
    (M+"005", "2026-03-16-business", "H1", "contract approval"),
    (M+"006", "2026-03-02-business", "H3", "acceptance (removed from the agenda)"),
    (M+"006", "2026-04-06-business", "H3", "acceptance (removed from the agenda)"),
    (M+"007", "2026-03-16-business", "G10", "application"),
    (M+"008", "2026-04-06-business", "G10", "agreement addendum"),
    (M+"009", "2026-04-06-business", "G11", "acceptance"),
    (M+"010", "2026-04-20-business", "H2", "acceptance"),
    (M+"011", "2026-05-11-business", "H2", "contract approval"),
    (M+"012", "2026-05-11-business", "H3", "acceptance"),
    (M+"013", "2026-06-01-business", "G6", "amendment"),
    (M+"014", "2026-06-01-business", "H4", "agreement approval"),
    (M+"015", "2026-06-15-business", "G15", "amendment"),
    (M+"016", "2026-07-06-business", "G16", "acceptance"),
    (M+"017", "2026-07-06-business", "G16", "acceptance"),
    (M+"018", "2026-07-06-business", "G17", "agreement approval"),
    (M+"019", "2026-08-17-business", "H5", "contract approval"),
    (M+"020", "2026-09-21-business", "H2", "application"),
    (M+"021", "2026-10-05-business", "G7", "budget amendment"),
    (M+"022", "2026-10-19-business", "G7", "agreement approval"),
    (M+"023", "2026-10-19-business", "H1", "agreement approval"),
    (M+"024", "2026-11-16-business", "G10", "acceptance"),
    (M+"024", "2026-11-23-special-business", "B", "statements"),
    (M+"024", "2026-11-23-special-business", "D1", "reconsideration"),
    (M+"024", "2026-11-23-special-business", "D2a", "motion to deny (failed)"),
    (M+"024", "2026-11-23-special-business", "D2", "acceptance"),
]

# ---------------------------------------------------------------- matters (trackers)
# matter_id, kind, title, status, notes
MATTERS = [
    ("KZO-MATTER-2026-001", "grant", "U.S. Department of Justice grant for Public Safety patrol vehicles ($490,000)", "accepted Nov 23, 2026, with safeguards: no funds spent until the conditions are clarified", "Money record KZO-MONEY-2026-024."),
    ("KZO-MATTER-2026-002", "grant", "2025 COPS Hiring Program award ($1,250,000)", "not accepted (removed from the agenda twice)", "Money record KZO-MONEY-2026-006."),
    ("KZO-MATTER-2026-003", "grant", "Safe Routes to School: Winchell Avenue and Howard Street (MDOT Contract No. 25-5691)", "approved Mar 16, 2026", "Money record KZO-MONEY-2026-005."),
    ("KZO-MATTER-2026-004", "housing project", "Kalrecovery housing project: 48 units, 46 permanent supportive housing units", "funding approved Apr 2026", "Money records KZO-MONEY-2026-008 and -010."),
]

# ---------------------------------------------------------------- dates
# date_id, record_id, date, kind, source
DATES = [
    ("KZO-DATE-2026-001", M+"024", "2026-09-29", "award approved by the federal agency", "Nov 16, 2026 packet page 65 (Agency Approval: signed 9/29/26 10:20 PM)"),
    ("KZO-DATE-2026-002", M+"024", "2026-11-24", "acceptance deadline", "Nov 16, 2026 video 1:49:21 (City Attorney Leal; the captions say it was an extended deadline). The agenda report says acceptance is due within 45 days of the September 30, 2026 award date."),
]

# ---------------------------------------------------------------- award packages to read conditions from
# money_id, folder, packet file name start
AWARD_PACKAGES = [
    (M+"006", "2026-03-02-business", "H03-cops-hiring-grant--02-"),
    (M+"024", "2026-11-16-business", "G10-public-safety-vehicle-grant--02-"),
]

KEYWORDS = [  # (keyword shown, pattern); found by script, a search aid only
    ("immigration", r"immigra|8 U\.S\.C\.? ?§? ?1373|8 U\.S\.C\.? ?§? ?1644|\balien|harbor"),
    ("DHS", r"Homeland Security|\bDHS\b"),
    ("information sharing", r"sending|receiving|exchang\w* information|share information"),
    ("civil rights", r"civil rights|nondiscrimination|discriminat"),
    ("DEI", r"diversity|equity|\bDEI\b|inclusion"),
    ("gender", r"gender"),
    ("trafficking", r"trafficking"),
    ("lobbying", r"lobbying"),
    ("audit", r"\baudit"),
    ("subawards", r"subaward"),
    ("executive orders", r"executive order"),
    ("law enforcement cooperation", r"federal law enforcement|law-enforcement"),
    ("terms by reference", r"incorporated by reference|incorporated herein by reference"),
]

def read_conditions(money_id, folder, start):
    d = os.path.join(folder_path(folder), "packet")
    files = [f for f in os.listdir(d) if f.startswith(start)]
    if len(files) != 1:
        sys.exit(f"{folder}: expected one file starting {start}, found {files}")
    lines = open(os.path.join(d, files[0]), encoding="utf-8").read().split("\n")
    page, conds = None, []
    cur = None
    for i, ln in enumerate(lines):
        m = re.match(r"--- packet page (\d+) ---", ln)
        if m:
            page = int(m.group(1))
            if cur: cur["pages"].add(page)
            continue
        m = re.match(r"^Condition (\d+)\s*$", ln)
        if m:
            cur = {"n": int(m.group(1)), "page": page, "pages": {page}, "lines": []}
            conds.append(cur)
            continue
        if cur is not None:
            cur["lines"].append(ln)
    rows = []
    for c in conds:
        body = [l for l in c["lines"] if l.strip() and not re.match(r"^\s*Page:? \d+ of \d+\s*$", l.strip())]
        # The opening words of the condition, copied as printed (headings are not always set apart,
        # so no attempt is made to separate a heading from the text).
        lines_ = [l.strip() for l in c["lines"] if l.strip() and not re.match(r"^\s*(Page:? \d+ of \d+|--- packet page \d+ ---)\s*$", l)]
        full = re.sub(r"\s*\u2014\s*", " - ", " ".join(lines_))  # em dashes in the original are written " - " (file rule)
        heading = full if len(full) <= 200 else full[:200].rsplit(" ", 1)[0] + " ..."
        text = " ".join(l.strip() for l in body)
        kws = [k for k, p in KEYWORDS if re.search(p, text, re.I)]
        pages = sorted(p for p in c["pages"] if p is not None)
        pr = f"{pages[0]}-{pages[-1]}" if len(pages) > 1 and pages[0] != pages[-1] else str(pages[0])
        rows.append([money_id, c["n"], heading, folder, files[0], pr, "; ".join(kws)])
    return rows

def write(name, header, rows):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)  # CRLF line endings, like the meeting tables
        w.writerow(header)
        w.writerows(rows)

def check_items():
    """Every appearance must point to a real agenda item."""
    bad = []
    for rid, folder, item, role in APPEAR:
        p = os.path.join(folder_path(folder), "agenda-items.csv")
        items = {r["item"] for r in csv.DictReader(open(p, encoding="utf-8"))}
        if item not in items: bad.append((rid, folder, item))
    ids = {r[0] for r in MONEY}
    for rid, *_ in APPEAR:
        if rid not in ids: bad.append(("no money record", rid))
    orgs = {o[0] for o in ORGS}
    for r in MONEY:
        for o in (r[5], r[6]):
            if o and o not in orgs: bad.append(("no organization", r[0], o))
    if bad: sys.exit(f"problems: {bad}")

def main():
    check_items()
    write("organizations.csv", ["org_id", "name", "kind", "other_names"], ORGS)
    write("money.csv", ["money_id", "government", "kind", "direction", "title", "amount (as printed)", "from_org", "to_org",
                        "program", "award_number", "matter_id", "status", "checked", "notes"],
          [[r[0], GOV] + list(r[1:]) for r in MONEY])
    write("appearances.csv", ["record_id", "government", "board", "folder", "item", "role"],
          [[r[0], GOV, "City Commission", r[1], r[2], r[3]] for r in APPEAR])
    write("matters.csv", ["matter_id", "government", "kind", "title", "status", "notes"],
          [[r[0], GOV] + list(r[1:]) for r in MATTERS])
    write("dates.csv", ["date_id", "record_id", "date", "kind", "source"], DATES)
    conds = []
    for a in AWARD_PACKAGES: conds += read_conditions(*a)
    write("grant-conditions.csv", ["money_id", "condition_number", "opening_words (copied from the award)", "folder", "packet_file", "packet_pages", "keywords found (script, a search aid only)"], conds)
    # tables that are set up but not filled yet
    write("rules.csv", ["rule_id", "government", "kind", "number", "title", "code_sections", "status", "effective_date", "amends_or_repeals", "matter_id", "checked", "notes"], [])
    write("places.csv", ["place_id", "government", "address", "parcel_number", "zoning", "neighborhood", "matter_id", "notes"], [])
    print(f"money {len(MONEY)}, appearances {len(APPEAR)}, matters {len(MATTERS)}, dates {len(DATES)}, organizations {len(ORGS)}, conditions {len(conds)}")

if __name__ == "__main__":
    main()
