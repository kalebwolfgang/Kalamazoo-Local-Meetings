# Kalamazoo Local Meetings

A public archive of Kalamazoo County local government meetings, starting with the Kalamazoo City Commission: transcripts with YouTube timestamps, agendas, minutes, and full agenda packets, stored as plain text and spreadsheet data so they can be searched and compared over time.

Everything here comes from public records. Records are copied, not reworded. The exceptions are labeled: topic tags are assigned by AI, and short notes written by AI while processing (in `info.txt` and the notes columns of the spreadsheets) explain choices, gaps and problems. A file that summarizes says so in its name (for example `digest`).

## How the repo is organized

```
kalamazoo-city/                     <- one folder per government
  city-commission/                  <- one folder per board
    2026/                           <- one folder per year
      2026-01-05-business/          <- one folder per meeting (date first, then type)
        info.txt                    <- date, type, links to video and original documents
        transcript.txt              <- cleaned YouTube transcript with [h:mm:ss] timestamps
        transcript-part1.txt        <- only when a meeting was streamed as two videos (info.txt says which is which)
        agenda.txt                  <- full text of the agenda
        minutes.txt                 <- full text of the minutes (info.txt says if they are approved, a draft, or a copy from a later packet)
        public-comment.csv          <- one row per public comment speaker
        public-comment-topics.csv   <- one row per topic each speaker mentioned, with time and quote
        agenda-items.csv            <- one row per agenda item: outcome, vote, amounts, video times, pages
        attendance.csv              <- one row per Commissioner: present, absent, arrived late or left early
        votes.csv                   <- one row per Commissioner per vote
        appointments.csv            <- one row per board appointment or reappointment
        commissioner-comments.csv   <- one row per topic in commissioner comments
        packet/
          index.csv                 <- every agenda item, its attachments, and original page numbers
          corrections.txt           <- pages typed in or numbers fixed by hand where software could not read them
          G01-short-item-name--01-agenda-report.txt   <- each attachment as its own text file
          G01-short-item-name--02-resolution.txt
          H01-short-item-name--03-fee-schedule.csv    <- tables saved as spreadsheets
rosters/
  commission-seats.csv              <- who held each of the 7 seats, from which meeting to which
  vote-overrides/                   <- hand settings for votes the counts alone cannot settle (one file per meeting)
  kalamazoo-city-commission.csv     <- official names, when each person served, and common transcript misspellings
  name-variants.csv                 <- names that are probably the same person spelled differently in different records (a search aid, not a merge)
  name-pairs-checked.csv            <- similar-looking names that were checked and are different people
llms.txt                            <- a short map of the archive for AI tools and new readers
combined/                           <- every meeting's tables joined into one file per table per year (2025/votes.csv, ...; README.md lists them)
columns.csv                         <- what every column in every table means
topics.csv                          <- the shared topic list used to tag every government's meetings
audit.csv                           <- problems found in the official records, one row per problem
meeting-list.csv                    <- every meeting expected, with file IDs, publish dates, minutes status and times
civicclerk-files.csv                <- every CivicClerk file used, with the date CivicClerk says it was published
checklist.md                        <- what is done and what is left
tools/                              <- the scripts used to process meetings (see tools/README.md)
```

`combined/` joins every meeting's tables into one file per table per year (for example `combined/2025/votes.csv` has every vote by every Commissioner in 2025), so the archive can be searched or counted without opening each meeting folder. Each row has a `folder` column saying which meeting it came from. Files are kept small enough for GitHub to show as a table; a bigger year is split into parts by date. `combined/README.md` lists every file with its dates and row count. The meeting folders are the source; `combined/` is rebuilt from them with `tools/build_tables.py`.

`columns.csv` explains every column in every table: what it means, where it comes from, and the values it can hold.

Future governments go next to `kalamazoo-city/`, for example `kalamazoo-county/`, `portage/`, `oshtemo-township/`.

## Naming rules

- Meeting folders: `YYYY-MM-DD-type`, where type is `business`, `committee-of-the-whole`, `special-business`, `special-committee-of-the-whole`, `budget-work-session`, `oath-of-office` (a Business Meeting with an Oath of Office Ceremony), or `retreat`.
- If two meetings of the same type happen on one day, add `-2`.
- Packet files all sit in one `packet` folder. Each name starts with the agenda letter and number, like `G01` or `H02`, then a short item name, then `--` and the attachment. They sort in agenda order.
- All names are lowercase with dashes, no spaces.

## What each file contains

**transcript.txt**
Taken from YouTube's automatic captions. Cleaned for format only:
- The text is split into short blocks. Each block starts with a line like `--- 1:46:13 | https://www.youtube.com/watch?v=VIDEO_ID&t=6373s` that links to that moment in the video.
- Every sentence is marked with the time it starts, like `[1:46:15]`. Times are accurate to within a few seconds, because YouTube only marks when each caption line begins.
- Broken lines are joined into full sentences.
- Names are corrected only when a title comes before them (for example "Clerk Bowling" becomes "Clerk Borling"), using the roster file.
- Sounds like `[snorts]` are removed.
- Words are never reworded. Automatic captions contain errors, so always check the video before quoting.
- The top of the file has a chapter list, like YouTube chapters: the time each agenda item, public comment period and commissioner comments start, with a link to that moment. The times come from the meeting's spreadsheets, so they are as close as the captions allow.

Some meetings were streamed as two videos. The second transcript is saved as `transcript-part1.txt` or `transcript-part2.txt` (numbered by video order), or by date when a meeting continued on another day. `info.txt` lists both videos and says which one the spreadsheet times use.

**agenda.txt and minutes.txt**
Full text. Minutes are often scanned, so the text was read by software and checked by hand for names, numbers, and votes. The minutes are the official record. Some posted minutes are unsigned drafts, and some were found only inside a later meeting's packet; the top of `minutes.txt` and the meeting's `info.txt` say which. When no minutes have been posted, there is no `minutes.txt`.

**packet/**
The full agenda packet, split into one file per attachment, all in one folder. Nothing is left out; blank pages are marked as blank. Pages that were scanned images are marked `[scanned page, text read by software]` because they may contain small errors. Pages the software could not read at all (maps, drawings, some tables) were typed in by hand, are marked at the top, and are listed in `corrections.txt`. Tables are saved as `.csv`.

**public-comment.csv**
One row per speaker, in the order they spoke. The speaker's name, residency, affiliation, and what they spoke about are copied from the minutes, because the minutes are the official record. When no minutes have been posted, names and residency come from the video instead, `spoke_about` says "(no minutes posted)", and `time_note` says where each name comes from (the captions, or an earlier meeting's minutes). Names heard only in the captions may be misspelled. Speakers who gave no name are listed as "Unnamed speaker" with a short description. "Anonymous speaker" is used only when the minutes say so; if a name is heard on video, `time_note` gives it as not confirmed. Each unnamed or anonymous speaker counts as a separate person.

Some 2024 meetings have only "Action Minutes": a signed summary of the motions and votes with no public comment. For those, names and residency come from the video and `spoke_about` says "(not in the action minutes)". The video time comes from the transcript. `comment_period` says whether it was general public comment or comment on a specific agenda item.

**agenda-items.csv**
One row per agenda item: the outcome, the vote count (yes-no, then how many abstained and how many were absent, for example "5-0, 1 abstaining, 1 absent"; the Commission has 7 members), who voted no, who made and seconded the motion, the resolution number, the video time when the item was introduced and when the vote was taken, the minutes page, and the packet pages. When no minutes have been posted, the outcome, vote and movers come from the video, and the meeting's `info.txt` says so.

Other columns:
- `outcome_type` puts the outcome in one of a few groups for counting: approved, adopted, denied, first reading, postponed, removed, withdrawn, no action, not recorded.
- `section` is the agenda heading the item sits under (the list is in `tools/vocab.py`).
- `amounts` and `other_party` are taken from the item title by a script (dollar amounts, and the company or agency named after words like "agreement with" or "purchase from"). They are a search aid; check the title and packet.
- `related_items` links an item to the same matter at another meeting (a postponed item and where it came back, a first reading and its adoption). The links are worked out by matching titles, so check them.

**attendance.csv and votes.csv**
Worked out from the records already in the folder: who held each seat (`rosters/commission-seats.csv`), who was absent or arrived late (the minutes' roll call, or the notes when there are no minutes), and each vote count and the names of anyone who voted no or abstained. A member who was absent or had not yet arrived is "absent" for that vote. Voice votes are listed with a note. When the counts alone cannot settle a vote, the setting used is in `rosters/vote-overrides/` and the `note` column says so.

**appointments.csv**
One row per person appointed or reappointed to a board or commission, taken from the agenda item titles: the person, the board, the role and term when the title gives them, and whether the item was approved.

**commissioner-comments.csv**
One row per topic a Commissioner raises during commissioner comments, with the time and exact words, tagged like public comment. Every meeting has this file except the February 19, 2024 Business Meeting (its video has no captions and its action minutes do not list commissioner comments). A meeting where no comments were made has a file with headers only. Where there is no video, rows come from the minutes, with no quote or time. Where no minutes were posted, the speaker names come from the captions and the note says so; names the captions do not give are marked "not confirmed". Topics are AI-assigned.

**Topics and categories**
`topics.csv` is the one shared list used for every government, so meetings can be compared. Each topic belongs to a broader category (for example, Policing is in Public Safety and Justice). A few topics belong to two categories, like Streets and Traffic Safety, which is in both Transportation and Public Safety and Justice.

Tagging rules:
- **Every topic that was mentioned gets counted.** There is no limit and no "main" topic. If a speaker talks about 15 things, all 15 count.
- A topic counts when the speaker says something about it.
- When a meeting has no video (the February 17, 2024 retreat), topics come from the minutes, and the quote, time and link are left blank. Every speaker gets at least one label: a short comment (thanks, an introduction, an announcement) is tagged with what it was about, or Other with a note saying what it was.
- Public comment topics come from what was actually said in the transcript, not only from the short summary in the minutes, because the minutes often leave topics out.
- `categories` is filled in automatically from the topics, so a row can fall under many categories.
- When a topic is Other, a note says what it is. Other is reviewed regularly. If the same kind keeps showing up, it becomes a new topic.

**public-comment-topics.csv**
One row per topic per speaker. Every row has the time the topic was first mentioned, a video link to that moment, and the exact words from the transcript as proof. This is the file to count from.

Tags are a judgment call made by AI, so they are labeled that way. The notes columns (`other_notes`, `time_note`, `notes`) and the descriptions of unnamed speakers are also written by AI while processing. Everything else in these spreadsheets is copied from the minutes, the agenda, the packet, the transcript, or the video.

Counting rules:
- "How often did X come up at public comment" counts the speakers who mentioned X.
- "Most talked about" ranks topics by how many speakers mentioned them.
- Counts are of speakers or agenda items, not of every time a word was said.

**meeting-list.csv**
One row per meeting expected, including cancelled ones and ones not processed yet. Besides the CivicClerk file IDs and the video ID it gives the CivicClerk event number; the dates CivicClerk shows the agenda, packet and minutes as published (a replaced file shows its replacement date); `minutes_status` (official, DRAFT, unsigned, action minutes, packet copy only, or not posted); `minutes_approved_on` (a date, "not approved" when no later agenda approves them, "not yet", or "not recorded" when later minutes that could show an approval are missing); `captions` (yes, no, or no video); and the start and end times from the minutes.

**info.txt**
The meeting date, type, and links to the YouTube video and the original PDFs, plus notes about anything unusual: absences, agenda changes, where the video and the minutes disagree, and staff record issues.

**audit.csv**
This archive also works as an audit of the city's records. Each row is one problem found while processing a meeting, such as minutes that were never posted or a packet page that belongs to a different item. `status` is "confirmed" when the records prove it, or "possible" when it only looks wrong; the `issue` text says why. `category` is one of: Minutes not finalized, Minutes not posted or approved, Minutes posting date, Minutes mistake, Minutes and video differ, Agenda mistake, Agenda and minutes mistake, Packet mistake, Packet posting date, Not posted (documents the minutes say were filed but are not online; always "possible"), Video title mistake, Video not posted, Budget mistake (a budget book), CIP list mistake (a Capital Improvement Program list PDF). Budget rows have `folder` set to the budget folder (for example `budgets/2025/adopted`), `meeting` set to the document (for example "2025 Adopted Budget"), `item` set to the page, and `meeting_date` set to the City Commission meeting where the budget was adopted (for a proposed budget, the meeting where it was first presented). The `evidence` column says where it was checked, and `checked_on` gives the date. The same problems are listed at the top of the notes in each meeting's `info.txt`.

## Rosters

Each board has a roster file listing officials and staff who appear in its meetings, spelled the way the minutes spell them.
- `first_seen` and `last_seen` are the first and last meeting dates in this archive where the person appears in that role. Name fixes only apply to meetings inside those dates, so people from different years are never mixed up.
- When someone's role changes (for example, Commissioner to Mayor), they get a new row instead of the old row being changed.
- Every new meeting is checked against the roster. New people are added, and missing people are flagged.
- Public commenters are not in the roster. Their names come from each meeting's minutes, or from the video when no minutes have been posted.

`name-variants.csv` lists names that are probably the same person spelled differently in different records (for example "Charlae Davis" and "Sharlae Davis"), one row per spelling, grouped under `name_group`. It is there so a search for one spelling finds the others. It does not merge anyone: each meeting keeps the spelling its own record uses, and the `note` column says when a match is less certain. Nobody is assigned an ID, and only the person themselves can confirm who they are.

## How to cite

Every fact should point to the most specific place it came from. Use these formats:

| Source | Cite it as | Example |
|---|---|---|
| Transcript | Meeting, then the time with a video link | Business Meeting, Jan 5, 2026, [4:06:21](https://www.youtube.com/watch?v=upL1eEYIMCE&t=14781s) |
| Minutes | Meeting, then the page | Minutes, Jan 5, 2026 Business Meeting, p. 8 |
| Agenda | Meeting, then the agenda item | Agenda item H2, Jan 5, 2026 Business Meeting |
| Agenda packet | Meeting, then the packet pages | Jan 5, 2026 packet, pp. 153-154 (staff report, item H2) |
| Packet table | The packet page from the `packet_page` column | Jan 5, 2026 packet, p. 83 (2026 Expenditure Summary by Activity) |

Rules:
- Never cite a whole packet or a whole meeting when a page or a time is available.
- Packet page numbers match the "Page X of Y" printed on the original PDF, so readers can open the PDF and jump straight there.
- Each packet text file marks every page with `--- packet page N ---`. Minutes and agendas mark pages the same way, using the original page numbers.
- To turn a transcript time into a link, convert it to seconds and add `&t=SECONDSs` to the video link (1:02:03 = 3723 seconds).
- If something comes from a page marked `[scanned page, text read by software]`, check the original page before quoting numbers.

## Original PDFs

Original PDFs are not stored on the main branch because they are too large. Copies are downloaded to this repo's `raw-inputs` branch only while a meeting is being processed, and are deleted once it is finished. They are working copies, not a backup. Each `info.txt` links to the official copy on the city's CivicClerk portal, which is the source for every document.

## Accuracy

The goal is under 1% chance of misinformation. Every fact should be traceable to a timestamp in the video or a page in an original document. Automatic captions, software-read scans, and AI-assigned tags and notes can contain errors, so check the original before relying on a detail. If you find an error, open an Issue with the file name and what is wrong.
