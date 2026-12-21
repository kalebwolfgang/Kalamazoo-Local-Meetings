"""Rebuild checklist.md: what has been collected and uploaded for every meeting, and what is still needed.

Reads meeting-list.csv (every meeting we expect, including ones not done yet) and looks
at each meeting folder to see which files are there. Run it after every new day of
meetings is added, so checklist.md always matches the repo.

usage: build_checklist.py            (run from the repo root)
"""
import csv
import os
from collections import Counter
from datetime import date
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import boards

GOALS = {"City Commission": "every City of Kalamazoo City Commission meeting back to January 2020",
         "Civil Rights Board": "every City of Kalamazoo Civil Rights Board meeting since the board started in late 2020",
         "Planning Commission": "every City of Kalamazoo Planning Commission meeting in 2026 (started December 6, 2026)"}
COLS = [
    ("Transcript", "transcript.txt"),
    ("Agenda", "agenda.txt"),
    ("Packet", "packet/index.csv"),
    ("Minutes", "minutes.txt"),
    ("Public comment", "public-comment.csv"),
    ("Agenda items", "agenda-items.csv"),
]
YES, NO, NA = "yes", "**missing**", "n/a"


def folder_path(r):
    return f"{boards.by_name(r['board'])[1]['path']}/{r['date'][:4]}/{r['folder']}" if r["folder"] else ""


def same_as_agenda(path):
    info = f"{path}/info.txt"
    return os.path.exists(info) and "same as the agenda, no attachments" in open(info, encoding="utf-8").read()


all_rows = list(csv.DictReader(open("meeting-list.csv", encoding="utf-8")))
board_names = list(dict.fromkeys(r["board"] for r in all_rows))
sections = []
for bname in board_names:
  rows = [r for r in all_rows if r["board"] == bname]
  lines, status_count, needed = [], Counter(), []
  for r in rows:
      path = folder_path(r)
      label = f"{r['date']} {r['meeting']}"
      held = bool(path) and os.path.isdir(path)  # a meeting with a folder was held, whatever its notes say
      if not held and "Cancelled" in r["notes"]:
          status = "Cancelled"
          cells = [NA] * len(COLS)
      elif not held and r["notes"].startswith("Rescheduled"):
          status = "Rescheduled"
          cells = [NA] * len(COLS)
      elif not path or not os.path.isdir(path):
          status = "Not started"
          cells = [NO] * len(COLS)
          needed.append(f"- {label}: not started" + (f" ({r['notes']})" if r["notes"] else ""))
      else:
          cells = []
          for name, f in COLS:
              if f == "packet/index.csv" and same_as_agenda(path):
                  cells.append("same as agenda")
              elif f == "packet/index.csv" and os.path.exists(f"{path}/info.txt") and "Agenda packet: none posted" in open(f"{path}/info.txt", encoding="utf-8").read():
                  cells.append("none posted")
              elif bname != "City Commission" and f == "minutes.txt" and not os.path.exists(f"{path}/{f}") and os.path.exists(f"{path}/info.txt") and "Minutes: none posted" in open(f"{path}/info.txt", encoding="utf-8").read():
                  cells.append("none posted")
              elif f == "agenda.txt" and not os.path.exists(f"{path}/{f}") and os.path.exists(f"{path}/info.txt") and "Agenda: none posted" in open(f"{path}/info.txt", encoding="utf-8").read():
                  cells.append("none posted")
              elif f == "minutes.txt" and not r["minutes_file_id"] and not os.path.exists(f"{path}/{f}"):
                  cells.append("not posted yet")
              elif f == "transcript.txt" and not r["video_id"] and not os.path.exists(f"{path}/{f}"):
                  cells.append("no video")
              else:
                  cells.append(YES if os.path.exists(f"{path}/{f}") else NO)
          if r["notes"].startswith("Not held yet"):  # agenda and packet added before the meeting (Kaleb, Dec 21, 2026)
              cells = [c if name in ("Agenda", "Packet") else "not held yet" for (name, _), c in zip(COLS, cells)]
          missing = [n for (n, _), c in zip(COLS, cells) if c == NO]
          waiting = [n for (n, _), c in zip(COLS, cells) if c == "not posted yet"]
          if missing:
              status = "Partly done"
              needed.append(f"- {label}: missing {', '.join(missing)}")
          elif r["notes"].startswith("Not held yet"):
              status = "Not held yet"
              needed.append(f"- {label}: meeting not held yet; process it once the video is posted")
          elif waiting:
              status = "Done, waiting on minutes"
              needed.append(f"- {label}: add minutes once the city posts them")
          else:
              status = "Done"
      status_count[status] += 1
      lines.append(f"| {r['date']} | {r['meeting']} | {status} | " + " | ".join(cells) + f" | {r['notes']} |")

  _months = sorted(r["date"][:7] for r in rows)
  _name = lambda ym: date(int(ym[:4]), int(ym[5:7]), 1).strftime("%B %Y")
  first_month, last_month = _name(_months[0]), _name(_months[-1])

  sec = [f"## {bname}", "", f"Goal: {GOALS.get(bname, 'every ' + bname + ' meeting')}. So far the meeting list covers {first_month} to {last_month}.", "", "### Summary", ""]
  for st in ["Done", "Done, waiting on minutes", "Not held yet", "Partly done", "Not started", "Cancelled", "Rescheduled"]:
      if status_count[st]:
          sec.append(f"- {st}: {status_count[st]}")
  sec += ["", "### Still needed", ""] + (needed or ["- Nothing"]) + [
      "",
      "### Every meeting",
      "",
      "| Date | Meeting | Status | " + " | ".join(n for n, _ in COLS) + " | Notes |",
      "|" + "---|" * (len(COLS) + 4),
  ] + lines + [""]
  sections += sec
  print(bname, dict(status_count))

out = [
    "# Checklist",
    "",
    f"What has been collected and uploaded for each meeting, and what is still needed. Rebuilt by `tools/build_checklist.py` from `meeting-list.csv` and the meeting folders. Last rebuilt {date.today().isoformat()}.",
    "",
    "Boards: " + ", ".join(f"[{b}](#{b.lower().replace(' ', '-')})" for b in board_names) + ". Earlier meetings are added to `meeting-list.csv` as we get to them.",
    "",
] + sections
open("checklist.md", "w", encoding="utf-8").write("\n".join(out))
