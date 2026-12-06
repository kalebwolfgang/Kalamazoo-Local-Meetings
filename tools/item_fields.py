"""Fields worked out from an agenda item's own wording, so every meeting gets them the same way.
Used by finish_tables.py (for new meetings) and check_site.py.

- amounts(title): every dollar amount written in the title, as written, joined with "; ".
- other_party(title): the company, agency or person the City is dealing with, when the title names one
  ("agreement with X", "purchase ... from X", "grant ... from X", "award ... to X"). Copied from the title;
  it is blank when the title names no one. It is worked out by pattern, so check odd ones.
- outcome_type(outcome): one word or phrase from OUTCOME_TYPES for counting.
"""
import re
# The number must end in a digit, so a comma after it ("$588,062, extend") is not taken in;
# a misprint such as "$171,00.00" is still copied whole, as printed.
AMT = re.compile(r"\$\s?\d(?:[\d,]*\d)?(?:\.\d+)?(?:\s(?:million|billion))?")
def amounts(title):
    return "; ".join(dict.fromkeys(a.replace("$ ", "$") for a in AMT.findall(title)))

STOP = r"(?=,| in support| to (?:the )?[a-z]| due to | though | in the total amount| between the | and (?:approval|authoriz|adoption|acceptance|a budget|the City|to )| for | in the amount| in an amount| in amounts| not to exceed| to (?:provide|purchase|perform|complete|design|construct|serve|support|conduct|replace|repair|install|fund|administer|operate|manage|continue|extend|allow|develop|create|update|assist|cover|renew)\b| through | at a cost| at \d| under | regarding | related to | on behalf| as the | as a | as part| effective | from \w+ \d| beginning | ending | over \d| totaling| up to | of \$|(?<!\bU\.S)(?<!\b[A-Z])(?<!\bInc)(?<!\bCo)(?<!\bLtd)(?<!\bCorp)(?<!\bL\.L\.C)\. |\.$|;|$)"
PATS = [
    r"(?i:\b(?:agreements?|contracts?|leases?|licenses?|amendments?|extensions?|supplementals?|change orders?|memorand(?:um|a) of understanding|MOU|easements?|renewals?|partnership|arrangement|addendum)\b)[^;:]{0,120}?(?<!accordance )\bwith (?:the )?(.+?)" + STOP,
    r"\b(?:purchases?|acquisition|buy|lease replacement)\b[^;:]{0,160}?(?<!and )\bfrom (?:the )?(.+?)" + STOP,
    r"\b(?:grants?|award|funding|donation|gift)\b[^;:]{0,160}?(?<!and )\bfrom (?:the )?(.+?)" + STOP,
    r"\b(?:award(?:ing)?|awarded)\b[^;:]{0,80}?\bto (?:the )?(.+?)" + STOP,
    # Added Dec 6, 2026 (Kaleb's OK): "sole source purchase with X", "Grant/Award from X" with a capital letter,
    # "sale of ... to X" and "loan ... to X".
    r"(?i:\b(?:purchases?|procurement)\b)[^;:]{0,80}?(?<!accordance )\bwith (?:the )?(.+?)" + STOP,
    r"(?i:\b(?:grants?|awards?|funding|donation|gift)\b)[^;:]{0,160}?(?<!and )\bfrom (?:the )?(.+?)" + STOP,
    r"(?i:\bsale of\b)[^;:]{0,120}?\bto (?:the )?(.+?)" + STOP,
    r"(?i:\bloans?\b)[^;:]{0,120}?\bto (?:the )?(.+?)" + STOP,
]
EGLE = "Michigan Department of Environment, Great Lakes, and Energy"
def other_party(title):
    t = " ".join(title.split())
    for p in PATS:
        m = re.search(p, t)
        if m:
            s = m.group(1).strip(" .")
            if re.search(r" to [A-Z]", s): continue  # a place range ("from Lover's Lane to Portage Street"), not a party
            if s == "Michigan Department of Environment" and EGLE in t: s = EGLE  # the comma in the name stops the match
            if 3 <= len(s) <= 90 and not re.match(r"(?i)(the City\b|City of Kalamazoo\b|an amount|a term\b|funds\b|a |an |bidding)", s):
                return s
    return ""

OUTCOME_TYPES = ["approved", "adopted", "denied", "first reading", "postponed", "removed", "withdrawn", "no action", "not recorded"]
def outcome_type(o):
    s = o.lower()
    if s.startswith("not recorded"): return "not recorded"
    if s.startswith("denied") or "motion failed" in s or s.startswith("failed"): return "denied"
    if s.startswith(("postponed", "pulled", "not taken up", "tabled")): return "postponed"
    if s.startswith("removed"): return "removed"
    if "withdrawn" in s and ("no action" in s or "made and then withdrawn" in s): return "withdrawn"
    if "first reading" in s: return "first reading"
    if s.startswith(("adopted", "hearing held; ordinance", "hearing held; resolution", "hearing held; ordinance and")): return "adopted"
    if s.startswith(("approved", "accepted", "authorized", "motion approved", "public hearing held; action plan")): return "approved"
    return "no action"
