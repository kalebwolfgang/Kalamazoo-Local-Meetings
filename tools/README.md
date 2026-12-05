# Tools

The scripts used to turn a meeting's raw materials into the files in this repo. They are kept here so every meeting is processed the same way, even if the work is picked up later or by someone else.

They need Python 3 with `pypdf` and `pdfplumber`, plus the `pdftotext`, `pdftoppm` (Poppler) and `tesseract` programs.

## What goes in

For each meeting:
- The YouTube video link
- The transcript, copied from YouTube's "Show transcript" panel
- The agenda, agenda packet, and minutes PDFs

## Steps for one meeting

**1. Transcript**
`clean_transcript.py` cleans the copied transcript: removes the doubled timestamps, joins lines into sentences, timestamps every sentence, starts each block with a video link, and fixes names from the roster (only when a title comes first and the meeting date is inside that person's roster dates). It never rewords anything. Its report lists every name fix so they can be checked.

**2. Agenda**
Text taken straight from the agenda PDF, with page markers.

**3. Minutes**
Minutes are usually scanned, so the text is read with `tesseract` at 300 dpi, then checked by hand against the page images for every name, number, and vote. Margin headings go in [brackets]. Page markers match the original.

**4. Agenda packet**
`split_packet.py` splits the packet into one text file per attachment using the PDF's own bookmarks, marks every page, reads scanned pages with software, and saves budget and fee tables as CSV. Budget tables are read twice and their totals are checked, and anything that disagrees goes into `needs-review.txt`.

Each line in `needs-review.txt` is checked against the page image. Confirmed errors are listed in a fixes file and applied with `apply_corrections.py`, which also writes `corrections.txt`. Fee table CSVs that do not line up cleanly are fixed by hand or removed. `needs-review.txt` is deleted before uploading.

**5. Roster check**
Names in the minutes' roll call and staff list are compared with the roster. New people are added, `last_seen` is moved forward, and new misspellings found in the transcript are added.

**6. Spreadsheets**
- `agenda-items.csv` is written from the minutes (outcomes, votes, movers) and the transcript (times). When no minutes have been posted, outcomes, votes and movers come from the video, and the notes say so.
- `public-comment.csv` is written from the minutes (names, residency, what they spoke about) and the transcript (start times). When no minutes have been posted, names and residency come from the video, and `time_note` says where each name comes from.
- `speaker_text.py` prints each speaker's full comment, so every topic they mention can be tagged in `public-comment-topics.csv` with an exact quote.
- `finish_tables.py` then checks everything: every topic is in `topics.csv`, every quote appears word for word in the transcript, and all times, links, and categories are filled in. It stops with an error if anything fails.

**7. Votes, attendance, appointments and links**
- `build_votes.py MEETING_DIR` writes attendance.csv and votes.csv from the roll call, the vote counts and the names in agenda-items.csv. It stops and lists any vote it cannot settle; put the setting in `rosters/vote-overrides/FOLDER.json`.
- `appointments.py MEETING_DIR` writes appointments.csv from the agenda item titles.
- `write_commissioner_comments.py OUTDIR DATE MEETING` writes commissioner-comments.csv (one line per topic: member|topic|time|quote|note).
- `cc_segment.py MEETING_DIR [TRANSCRIPT] [N]` prints the minutes' commissioner comments section and the matching stretch of the transcript, to read before writing the rows. The start can land on an earlier mention of "commissioner comments"; if the text does not look like the comment period, search the transcript for the last mention.
- `finish_cc.py MEETING_DIR [TRANSCRIPT]` checks and fills commissioner-comments.csv: members must be in attendance.csv (or sworn in that day at an Oath of Office meeting), topics in topics.csv, Other needs a note, and each quote must be found word for word (it also looks in the other transcript-*.txt files and links that video). It sets the time to the match nearest the time given, fills categories and links, and sorts the rows. Prints ok.
- `link_items.py` refreshes `related_items` in every agenda-items.csv (run after the meeting is installed).

**8. info.txt and upload**
`info.txt` lists the meeting details, links, and files. The meeting files go in the meeting folder (`install_meeting.py`), and the packet files go in its `packet` folder. Then add the CivicClerk files to `civicclerk-files.csv`, run `meeting_fields.py`, `build_checklist.py` and `check_site.py` (it must say 0 problems).

## Judgment calls

These steps involve judgment and are labeled as AI-assigned where they appear:
- Topic tags. A topic counts when a speaker says something about it. A greeting alone is not a topic, but every speaker gets at least one label: a short comment is tagged with what it was about, or Other with a note.
- Speaker start times, when a caption line holds the end of one speaker and the start of the next.

## Helper scripts

Smaller scripts that make each step faster. `CLAUDE.md` in the repo root explains the full order of work.

Preparing a meeting:
- `prep_meeting.py`: makes agenda.txt, cleans the transcript, and reads the minutes with tesseract
- `update_roster.py`: moves `first_seen` and `last_seen` for people at a meeting and adds new people
- `minfmt.py`, `min2txt.py minutes.pdf`: draft minutes text from a minutes PDF that has a text layer
- `action_minutes.py minutes.pdf`: drafts minutes text for 2024 "Action Minutes"
- `build_minutes.py`: puts a minutes draft together with its header and document number

Packet:
- `bookmarks.py`, `agenda_titles.py` and `make_slugs.py`: bookmarks, full agenda item titles, and the item list for `split_packet.py`
- `rebookmark.py IN OUT`: rewrites flat "Item: G1: Title" bookmarks into the usual layout
- `fix_agenda_row.py`: fixes the packet index when bookmarks put the agenda pages under an opening item
- `low_pages.py PDF`: lists pages with little text (maps, drawings and scans hide there)
- `sheet.py` and `thumbs.py`: contact sheets and small thumbnails of page images, for checking many pages at once
- `typein.py PACKET_DIR PAGE TEXTFILE`: replaces one packet page's text with text typed in by hand
- `pagefix.py PACKET_DIR PAGE NOTE 'old=>new' ...`: fixes software misreadings on one scanned page and marks it checked against its image
- `cmp_packet_pages.py NEW.pdf OLD.pdf FIRST LAST OFFSET`: lists pages of a repeated attachment whose text differs from an earlier packet (run before copy_typed_pages.py)
- `resummarize.py PACKET_DIR SUMMARIES.json`: replaces existing map summary lines
- `add_map_summary.py`: adds the "Summary:" line to map pages
- `copy_typed_pages.py`: copies typed-in pages and map summaries to a later packet that repeats the same attachment

Spreadsheets:
- `write_public_comment.py`, `write_topics.py`, `write_agenda_items.py`: write the three spreadsheets from simple lists; `rowhelpers.py` does the same from a short Python script
- `checkq.py MEETING_DIR`: lists topic quotes that are not found in the transcript
- `check_turns.py MEETING_DIR`: lists topic quotes that landed outside their speaker's turn
- `item_fields.py`: works out `outcome_type`, `amounts` and `other_party` (used by `finish_tables.py`)

Whole archive:
- `write_info.py` and `extra_files.py`: write info.txt and its list of files
- `mincmp.py POSTED.pdf PACKET_COPY.txt`: word-by-word comparison of posted minutes with the copy in an approval packet
- `finish_cc_meeting.sh` and `cc_wrap.sh`: the City Commission versions of finish_board_meeting.sh and board_wrap.sh (install, info.txt, votes, comments, appointments; then audit rows, list notes, links, checklist and chapters)
- `add_audit.py ROWS.py`: adds rows to audit.csv
- `meeting_fields.py`: fills the meeting-level columns of meeting-list.csv
- `build_checklist.py`: rebuilds checklist.md from meeting-list.csv
- `check_site.py`: checks the whole archive before a commit
- `vocab.py`: the fixed word lists (sections, outcome types, audit categories and so on) that `check_site.py` checks against
- `build_tables.py`: joins every meeting's tables into one file per table per year in `combined/YEAR/`, split into parts when a file would be over about 450 KB, and writes `combined/README.md` listing them (committed; run it before every commit, and check_site.py reports when it is out of date)
- `add_chapters.py MEETING_DIR ...`: writes a chapter list (time, agenda item or part, link) at the top of each transcript, from agenda-items.csv, public-comment.csv and commissioner-comments.csv. It replaces the old list, so run it again after the tables change. check_site.py reports a transcript.txt with captions but no chapter list.
