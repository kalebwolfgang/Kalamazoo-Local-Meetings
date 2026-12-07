"""vocab.py : the fixed word lists the tables use, in one place. check_site.py checks every table against them.
To add a value, add it here and to readme.md in the same commit (and ask Kaleb first for audit categories and topics)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from item_fields import OUTCOME_TYPES
# agenda-items.csv section: the agenda heading; a note in brackets may follow, e.g. "Consent agenda (moved to the regular agenda)"
SECTIONS = ["Call to order/roll call", "Opening ceremony", "Proclamation", "Remarks and recognitions", "Adoption of agenda",
            "Approval of minutes", "Communications", "Before the public hearing", "Public hearing", "Consent agenda",
            "Regular agenda", "Reports and legislation", "Unfinished business", "New business", "Policy items",
            "Special agenda items", "Discussion topics/action items", "Work session", "Committee of the Whole",
            "Report of the Board of Canvassers", "Commissioner comments", "Closed session", "Adjournment sine die",
            "Hearings", "Public comment", "Board member comments", "Adjournment",  # these four: Civil Rights Board agendas
            "Reports"]  # Planning Commission agendas (G. REPORTS)
# public-comment.csv "spoke_about (from minutes)" when the minutes do not give one
SPOKE_PLACEHOLDERS = ["(no minutes posted)", "(not in the action minutes)"]
RESIDENCY = ["City resident", "Non-resident", "not stated"]  # other values only when the minutes say so (for example "unhoused")
AUDIT_STATUS = ["confirmed", "possible"]
AUDIT_CATEGORIES = ["Minutes not finalized", "Minutes not posted or approved", "Minutes posting date", "Minutes mistake",
                    "Minutes and video differ", "Agenda mistake", "Agenda and minutes mistake", "Packet mistake",
                    "Packet posting date", "Not posted", "Video title mistake", "Video not posted",
                    "Budget mistake", "CIP list mistake"]  # the last two are for kalamazoo-city/budgets/ (Kaleb, Dec 3, 2026)
MINUTES_STATUS = ["official", "DRAFT", "unsigned", "action minutes", "packet copy only", "not posted"]
CAPTIONS = ["yes", "no", "no video"]
ATTENDANCE = ["present", "absent", "arrived late", "left early", "left and returned"]
VOTES = ["yes", "no", "abstain", "absent"]
