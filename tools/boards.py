"""boards.py : settings for each board in the archive, in one place.

The tools work on one board at a time. Pick it with the BOARD environment variable
(default: city-commission), for example:  BOARD=civil-rights-board python3 tools/prep_meeting.py ...

Each board has its own folder, name roster (for transcript name fixes), seat list (who sat on the board
at each meeting, used for attendance, votes and the absent count), meeting types and usual location.
"""
import csv, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BOARDS = {
    "city-commission": dict(
        government="City of Kalamazoo", board="City Commission", path="kalamazoo-city/city-commission",
        roster="rosters/kalamazoo-city-commission.csv", seats="rosters/commission-seats.csv",
        member_word="Commissioner",
        location="City Commission Chambers, City Hall, 241 West South Street",
        types={"committee-of-the-whole": ("Committee of the Whole", "5:00 PM"),
               "business": ("Business Meeting", "7:00 PM"),
               "retreat": ("Planning Retreat", ""),
               "special-committee-of-the-whole": ("Special Committee of the Whole", ""),
               "special-business": ("Special Business Meeting", "5:00 PM"),
               "oath-of-office": ("Business Meeting and Oath of Office Ceremony", "5:00 PM"),
               "budget-work-session": ("Budget Work Session", "5:00 PM"),
               "special-work-session": ("Special Work Session", ""),  # Kaleb, Dec 12, 2026 (2020 work sessions)
               "neighborhood-meeting": ("Neighborhood Meeting", "6:00 PM")},  # Kaleb, Dec 12, 2026 (2020 neighborhood meetings)
        order=["committee-of-the-whole", "special-committee-of-the-whole", "retreat", "budget-work-session", "special-work-session", "neighborhood-meeting",
               "oath-of-office", "special-business", "business"],
    ),
    "civil-rights-board": dict(
        government="City of Kalamazoo", board="Civil Rights Board", path="kalamazoo-city/civil-rights-board",
        roster="rosters/kalamazoo-civil-rights-board.csv", seats="rosters/civil-rights-board-seats.csv",
        member_word="Board member",
        location="City Commission Chambers, City Hall, 241 West South Street",
        # Start times changed over the years (7:00 PM in 2021 to mid 2023, 5:00 PM from August 2023);
        # write_info.py takes the time printed on the agenda through the SCHED environment variable.
        types={"regular": ("Regular Meeting", ""), "special": ("Special Meeting", "")},
        order=["special", "regular"],
    ),
    "planning-commission": dict(
        government="City of Kalamazoo", board="Planning Commission", path="kalamazoo-city/planning-commission",
        roster="rosters/kalamazoo-planning-commission.csv", seats="rosters/planning-commission-seats.csv",
        member_word="Planning Commissioner",
        location="City Commission Chambers, City Hall, 241 West South Street",
        # Regular meetings are at 7:00 PM (Feb 5, 2026 agenda); write_info.py takes the printed time through SCHED.
        types={"regular": ("Regular Meeting", "7:00 PM"), "special": ("Special Meeting", "")},
        order=["special", "regular"],
    ),
}


def key_name():
    k = os.environ.get("BOARD", "city-commission")
    assert k in BOARDS, f"BOARD={k!r} is not in tools/boards.py ({', '.join(BOARDS)})"
    return k


def current():
    return BOARDS[key_name()]


def by_name(board_name):
    """The settings for a board by its display name (the 'board' column of the tables)."""
    for k, b in BOARDS.items():
        if b["board"] == board_name: return k, b
    raise KeyError(board_name)


def by_folder(path):
    """The settings for the board a meeting folder sits in (kalamazoo-city/BOARD/YEAR/FOLDER)."""
    parts = os.path.normpath(path).split(os.sep)
    for k, b in BOARDS.items():
        if b["path"].split("/")[-1] in parts: return k, b
    return "city-commission", BOARDS["city-commission"]


def label(typ, b=None):
    return (b or current())["types"][typ][0]


def type_for_label(label_text, b=None):
    for t, (l, _) in (b or current())["types"].items():
        if l == label_text: return t
    raise KeyError(label_text)


def sort_key(folder, b=None):
    order = (b or current())["order"]
    t = re.sub(r"-\d+$", "", folder[11:])
    return (folder[:10], order.index(t) if t in order else 99, folder)


def seats(folder, b=None):
    """Rows of the board's seat list for the members who sat on the board at this meeting folder."""
    b = b or current()
    out = []
    for r in csv.DictReader(open(os.path.join(ROOT, b["seats"]), encoding="utf-8")):
        if sort_key(r["from_meeting"], b) <= sort_key(folder, b) and (not r["to_meeting"] or sort_key(folder, b) <= sort_key(r["to_meeting"], b)):
            out.append(r)
    return out


def size(folder, b=None):
    """How many members sat on the board at this meeting (7 for the City Commission; vacancies make it smaller for other boards)."""
    return len(seats(folder, b))
