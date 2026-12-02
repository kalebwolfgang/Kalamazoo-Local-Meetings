# Notes for Claude: how to process meetings in this repo

Read this before doing any work here. Add to it whenever you learn something new (a trick, a trap, a decision Kaleb made), so the next chat does not have to relearn it. Put each new note under the subject it belongs to, not under a date or batch. Keep it short and practical.

## The goal

A public archive of City of Kalamazoo City Commission meetings, going back to January 2020. Done so far: January 2024 to November 23, 2026 (current as of Nov 30, 2026). `checklist.md` shows what is done and what is left; `meeting-list.csv` lists every meeting expected from January 2024 on.

## How Kaleb wants to work

- You do everything: find the materials, process them, and commit straight to `main`. Kaleb does not upload files by hand anymore.
- Work one meeting date at a time (the Committee of the Whole and the Business Meeting on the same day count as one date), and commit each date on its own. By default, check in after each date and wait for Kaleb to say go on. If Kaleb asks for a batch (for example three months at once), check your own work after each date, keep committing date by date, and send one short check-in at the end.
- Kaleb likes judgment calls that are labeled and explained: make the call, write it down in the notes, and mention it in the check-in. When Kaleb checks a clip and confirms, replace the judgment call with "Kaleb Beiter checked the video on DATE" (Nov 16, 2026 G10: Slaby voted no).
- Honest wording first (Nov 28, 2026): say exactly what the record shows and where it came from. Use counts, not "most" or "many" (for example "7 of 14 speakers were tagged Homelessness"), and say that topic tags are AI-assigned when a note is based on them. Every name in a meeting without minutes says where it came from in `time_note` (the captions, or another meeting's minutes). Do not state a guess as a fact; label it as possible or leave it out.
- Replies: short, plain language, no technical jargon unless Kaleb asks. Never use em dashes, in replies or in any file.
- Ask before changing anything Kaleb did not ask for (README rules, folder layout, tagging rules, topics, audit categories). Small fixes found along the way: mention them and ask.
- If a meeting has no minutes posted yet, process it anyway and say so in `info.txt`, `meeting-list.csv` and the checklist.
- If a tool call is blocked as unsafe, do not look for a way around it. Stop and ask Kaleb.

## Where things come from

Your workspace cannot reach CivicClerk or YouTube directly. Two side routes are set up.

### PDFs (agenda, packet, minutes): the `raw-inputs` branch
- That branch has a GitHub Actions job (`.github/workflows/fetch.yml`) that runs when `requests.csv` on that branch changes. It downloads each file from CivicClerk into `inputs/DATE-TYPE/` (agenda.pdf, packet.pdf, minutes.pdf) and commits them to the branch.
- `requests.csv` columns: `date,type,event,agenda,packet,minutes,video` (CivicClerk file IDs). To fetch more, add rows, commit, push the branch, wait about 2 minutes, then `git fetch origin raw-inputs`.
- The job's push can clash with transcript commits made at the same time ("cannot lock ref"). Rerun it with `gh run rerun ID -R kalebwolfgang/Kalamazoo-Local-Meetings`.
- Files over 95 MB are split into parts with qpdf (`packet-part1-pages-1-268.pdf` and so on). Since Nov 28, 2026 (Kaleb's OK) the job measures each page and groups neighbouring pages into parts under about 90 MB, so a part is only lost if a single page is over the limit; if that happens, Kaleb will download and upload the file. Join the parts before splitting by bookmarks, and say in info.txt that the packet came in parts. Join with `qpdf part1.pdf --pages . part2.pdf -- joined.pdf`, then rebuild the bookmarks with `tools/merge_outline.py OUT.pdf joined.pdf part1.pdf part2.pdf` (each part only points the bookmarks for its own pages). `qpdf --empty` drops the bookmarks that split_packet.py needs.
- PDFs are only kept until a meeting is finished (checklist status "Done"). Kaleb's rule (Nov 28, 2026): once a meeting is fully logged, delete its PDFs from `raw-inputs` and add `inputs/FOLDER/done.txt`; keep PDFs for any meeting that is not finished, including "Done, waiting on minutes". The city hosts the originals, so no other copy is kept. The job skips folders with `done.txt` and files already downloaded. To get a deleted PDF back, remove that folder's `done.txt` and push a change to `requests.csv`.
- The branch was restarted as a single commit on Nov 28 and again on Nov 30, 2026 (Kaleb's OK) so deleted PDFs stop taking space. It can be restarted the same way again, with Kaleb's OK.
- Never put PDFs on `main`. The README says originals are linked, not stored.

### Transcripts: Kaleb's Chrome (Claude in Chrome), pasted into the `raw-inputs` branch
- Do not try to get YouTube captions from GitHub Actions or work around YouTube's bot check. It was blocked as unauthorized access. Captions come from Chrome only.
- Do not pull a whole transcript into the chat. It is far too big. Copy it in the browser and paste it into a GitHub file instead:
  1. Open `https://www.youtube.com/watch?v=VIDEO_ID`. Check `captionTracks` in the watch page HTML first: some videos have no captions.
  2. With JavaScript: pause the video (a click on the video starts it), click `#expand`, click the "Show transcript" button, wait for `transcript-segment-view-model` elements, and build the text as one line per segment: `innerText.split('\n')` gives `[time, spoken time, text]`, so each line is `p[0] + p[1] + p.slice(2).join(' ')`. That matches the format `clean_transcript.py` expects.
  3. Copy: put the text in a textarea in the right sidebar (CSS left 950, top 300) plus a second empty test textarea (top 450). Click the first with the mouse, select all, copy, click the test box, paste, and check in JavaScript that the test box value equals the transcript. Wait 1 second between each click and key press. Calling focus()/select() from JavaScript does not copy, and `navigator.clipboard.writeText` hangs; do not use them. Clicks over the video player start the video instead.
  4. Go to `https://github.com/kalebwolfgang/Kalamazoo-Local-Meetings/new/raw-inputs?filename=inputs/DATE-TYPE/transcript-paste.txt`, wait about 4 seconds, check the page title, click in the editor, paste. Before committing, read the editor content with `document.querySelector('.cm-content').cmTile.view.state.doc` and check its length, line count, first and last lines against what the JavaScript reported (pastes have held a different meeting, and once unrelated text from the clipboard). Then this JavaScript commits: find the button whose text starts with "Commit changes", click it, wait about 1 second, then click the `[role=dialog]` button whose text is exactly "Commit changes".
  5. Check the file size on the branch afterwards.
- A browser_batch cannot go from YouTube to GitHub in one batch. Use one batch per site.
- Never download files to Kaleb's computer (Kaleb, Dec 1, 2026: "dont do that again"). Do not navigate Chrome to a direct file link such as `GetMeetingFileStream(...,plainText=false)`; it starts a download. To read a PDF in Chrome, fetch `plainText=true` with JavaScript, or open the portal's built-in viewer (`.../event/EVENT/files/agenda/FILE`) and look at the page there. To get the PDF itself, use the `raw-inputs` route.

### Which computer (Nov 30, 2026)
- Kaleb works from a Windows PC (Chrome "Browser 1") and a Mac (Chrome "Browser 2"). Both can be connected at once, and the tools default to the last one picked, so run `list_connected_browsers` and `select_browser` for the computer Kaleb says he is on before any browser work.
- Windows: ctrl+a, ctrl+c, ctrl+v. Mac: cmd instead of ctrl.
- Screen sizes differ, so always take a screenshot first and use its coordinates. On the Mac (about 1456x824) the two textareas were clicked at about (1100,350) and (1100,500) and the GitHub editor at about (800,400); with a 1568x764 screenshot frame the textareas were at about (900,290) and (900,410).

### Finding the IDs
- CivicClerk event list: open `https://kalamazoomi.portal.civicclerk.com/` in Chrome and fetch `https://kalamazoomi.api.civicclerk.com/v1/Events?$filter=startDateTime ge ... and categoryName eq 'City Commission'&$orderby=startDateTime` with JavaScript (the category filter catches special meetings whose names do not start with "City Commission"; skip the Election Commission meetings it also returns). Follow `@odata.nextLink`. Each event's `publishedFiles` has the Agenda, Agenda Packet and Minutes file IDs and `publishOn` dates. Results over about 1,000 characters are cut off in the tool output, so store them in `window` and read them in slices.
- PDF link: `https://kalamazoomi.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=ID,plainText=false)`; `plainText=true` gives the text in Chrome. Portal link for info.txt: `https://kalamazoomi.portal.civicclerk.com/event/EVENT/files/agenda/FILE`.
- Videos: the city channel is `https://www.youtube.com/@KalamazooCityTV/streams`. Scroll with JavaScript, then read `aria-label` on `a[href*="watch?v="]` links. Titles look like "February 16, 2026 Committee of the Whole" or "Regular Business Meeting". Some Business Meetings are titled "Kalamazoo City Commission". Special meetings may only be on the Public Media Network channel (the Mar 14, 2026 retreat was).
- CivicClerk goes back to July 2015 (City Commission). The city YouTube channel goes back to November 2015.
- Never guess CivicClerk event numbers. They are in `civicclerk-files.csv`, `meeting-list.csv` and `requests.csv` on `raw-inputs`.

## Steps for one meeting date

Work in a scratch folder (for example `/home/claude/w/DATE/TYPE/`) with `raw/` (copied from the branch) and `out/` (what gets committed). Meeting folders go in `kalamazoo-city/city-commission/YEAR/`. Folder suffixes (and labels in the tools): `business`, `committee-of-the-whole`, `special-committee-of-the-whole`, `special-business`, `oath-of-office` (Business Meeting and Oath of Office Ceremony), `budget-work-session`, `retreat`.

1. **Minutes first.** `tools/prep_meeting.py` runs OCR on the minutes at 300 dpi. Read `minutes-ocr.txt`, then crop the page images and check every name, dollar amount, vote and the handwritten approval date. Write `minutes.txt` by hand in the same format as earlier meetings (header lines starting with `#`, `--- page N ---` with the printed page number, margin headings in [brackets]). See "Minutes" below for text-layer PDFs and action minutes.
2. **Roster, before the transcript.** `tools/update_roster.py DATE "names present" '[new staff as JSON]'`. Name fixes only apply to meetings between `first_seen` and `last_seen`, so if you clean the transcript before moving the dates, no names get fixed. Pass only staff and commissioners (it once moved a public speaker who later became a commissioner), pass existing people in the names list (a JSON row for someone already in the roster adds a duplicate), and check the diff after each run.
3. **Prep.** `tools/prep_meeting.py DIR DATE TYPE VIDEO` makes `agenda.txt` and cleans the transcript. Read the name-fix report for bad fixes.
4. **Packet.** `tools/agenda_titles.py` lists full item titles. `tools/make_slugs.py agenda.txt "G1=short-name,..." > slugs.csv`, then `tools/split_packet.py` (it can take more than 2 minutes on a big packet; run it in the background with `nohup` and check its log). Then run `tools/fix_agenda_row.py out/packet`. Look at every scanned or picture page listed in `index.csv`, and every page with fewer than about 60 words (`tools/low_pages.py`). Type in maps, signature pages and picture pages by hand, and log each one in `packet/corrections.txt`. Delete `needs-review.txt`. See "Packets" below.
5. **Spreadsheets.** Find times by searching the transcript. Then:
   - `tools/write_public_comment.py` (pipe-separated rows on stdin), or `pc()` in `tools/rowhelpers.py`. Names, residency and topics come from the minutes. The order follows the video.
   - `tools/speaker_text.py` to read each comment in full, then `tools/write_topics.py` (or `tags()`) with exact short quotes.
   - `tools/write_agenda_items.py` takes exactly 16 fields per row and stops if a row has more or fewer. Build the rows with `row()` in `tools/rowhelpers.py` instead of typing pipes. (Title `*` takes the full agenda title, `*G11` borrows another item's title for an item moved to the regular agenda.)
   - Commissioner comments: read the section with `tools/cc_segment.py DIR`, then `tools/write_commissioner_comments.py OUTDIR DATE MEETING` (or `cc()`), one line per topic each Commissioner raises: member|topic|time|quote|note, then `tools/finish_cc.py DIR` must print ok. Tag them like public comment. Follow the minutes' list of who spoke; with no minutes, use the names the Mayor calls in the captions and say so in the note; a turn the captions do not name is left out or marked "not confirmed". Write a header-only file when no comments were made. Do not put phone numbers or details of a crime someone suffered into quotes.
   - `tools/finish_tables.py DIR VIDEO topics.csv` must print `ok`. It checks every quote against the transcript, adds the absent count to every vote, fills `outcome_type`, `amounts` and `other_party`, and stops if any speaker has no topic row. `tools/checkq.py` lists quotes it will not find, so you can fix them first.
   - Then `tools/check_turns.py out` must print `ok`. It lists topic quotes that landed outside their speaker's turn (quotes are placed at their first match); lengthen those quotes and rerun finish_tables.
6. **Votes and appointments.** `tools/build_votes.py out` writes attendance.csv and votes.csv; if it stops, settle the vote in `rosters/vote-overrides/FOLDER.json` (format in the script) and say why in the notes. Update `rosters/commission-seats.csv` when the Commission changes. `tools/appointments.py out` writes appointments.csv; read its rows.
7. **info.txt.** `tools/write_info.py` with a notes file (it writes "Scheduled start: 5:00 PM" for every special Business Meeting; fix the line by hand when the agenda gives another time, as on Nov 23, 2026). Notes cover absences, items moved or withdrawn, abstentions, and anything where the video and the minutes differ (the minutes win). Staff record issues go first (see "Audit").
8. **Commit.** `tools/install_meeting.py out DATE TYPE`, add the date to `meeting-list.csv` if it is missing, add its files to `civicclerk-files.csv`, run `tools/link_items.py`, `tools/meeting_fields.py`, `tools/build_checklist.py`, `tools/add_chapters.py DIR` (the chapter list at the top of each transcript), `tools/build_tables.py`, then `python3 tools/check_site.py` (it must say 0 problems), commit, push, and check GitHub. For each `NAME:` line check_site prints, either add the spelling to its group in `rosters/name-variants.csv` or, if they are different people, add the pair to `rosters/name-pairs-checked.csv` (CRLF: append with \r\n, do not run sed over it).
9. **Wrap up.** Delete the meeting's PDFs from `raw-inputs` and add `done.txt` once it is "Done".

Commit as "Claude" and end the message with the session attribution lines. To push from this workspace, the repo must be added with push access first. The repo is `kalebwolfgang/Kalamazoo-Local-Meetings` (capital letters).

## Civil Rights Board (started Dec 1, 2026)

- Kaleb (Dec 1, 2026): backlog the Civil Rights Board as far back as possible (the board started in late 2020), using CivicClerk, the city website's older minutes and agendas, and the city YouTube channel.
- Folders: `kalamazoo-city/civil-rights-board/YEAR/DATE-regular` or `DATE-special`. On `raw-inputs` the input folders are `inputs/DATE-civil-rights-board` and `inputs/DATE-civil-rights-board-special`.
- Every tool works on one board at a time, picked with the `BOARD` environment variable (`BOARD=civil-rights-board`); default is the City Commission. Board settings (folder, roster, seat list, meeting types) are in `tools/boards.py`.
- Rosters: `rosters/kalamazoo-civil-rights-board.csv` (name fixes) and `rosters/civil-rights-board-seats.csv` (voting members only; the DEI Director and the City Commission liaison are ex officio and not seated). Vote counts and attendance use the number of members seated at that meeting, which changes with vacancies. Move `from_meeting` back as older meetings are added.
- Inventory (checked Dec 1, 2026) is in meeting-list.csv: 50 rows from 2020-11-23 to 2026-10-07. 2020 to April 2021 meetings have video only. The city website (Boards and Commissions, Minutes and Agendas page) has agendas and minutes for June 2021 to December 2022; CivicClerk has the rest. Those links are stored as full URLs in the file ID columns, and the download job takes full `https://www.kalamazoocity.org/` links in `requests.csv`. The old iqm2 portal has nothing after 2016.
- Minutes: text-layer PDFs with no document number and no signatures (typed sign-off names). Members are called "Director" in the minutes. Votes are usually "by unanimous vote" with no count: record the count of members present at the time and say so in the notes. A motion that "passed" with no count is a voice vote.
- Em dashes in originals are written as " - " (say so in the minutes.txt header).
- `build_votes.py` needs the installed folder (its name gives the date), so run it after `install_meeting.py`. `tools/finish_board_meeting.sh` runs the steps in order (tables script, checks, install, votes, comments, info.txt, appointments).
- Agenda headings added to `tools/vocab.py`: Hearings, Public comment, Board member comments, Adjournment. A tabled item counts as "postponed".

## Minutes

- Minutes are the official record. When the video and the minutes disagree, follow the minutes and add a note. Do not guess who said something when the captions are unclear.
- Text-layer PDFs (late 2025 on, and many 2024 sets): `tools/min2txt.py` or `tools/minfmt.py` draft minutes.txt, `tools/build_minutes.py` adds the header and document number. Check against the page images: the drafts sometimes join two speakers, or a "Commissioner Questions:" line, into the paragraph before. The text layer can drop a signature, so look at the page image before calling minutes unsigned.
- The `# Source` line in minutes.txt says "PDF with a text layer" or "scanned PDF"; write_info.py keys on the words "text layer", so do not use them for a scanned set.
- Action minutes (Business Meetings Jan 22 to Dec 2, 2024, except Jun 17): a signed summary of motions and votes, with no public comment, staff list, document number or approval date. `tools/action_minutes.py` drafts them. No City Commission agenda approves them, so each is a confirmed "Minutes not finalized" row. Public comment names and residency come from the video, as for meetings with no minutes, and `spoke_about` is "(not in the action minutes)". Action minutes can disagree with the video on votes (Sep 16, 2024 H2): keep the minutes' vote, log a possible "Minutes and video differ" row, and once Kaleb watches the clip and confirms, make it a confirmed "Minutes mistake" row that says Kaleb checked it.
- Minutes stamped DRAFT: process them and say so in the minutes.txt header, info.txt and meeting-list.csv notes. If a later meeting approved them, the approval date is that meeting's date and the posted DRAFT is a staff record issue; otherwise write "not yet (the posted minutes are a DRAFT)". Some carry the Clerk's signature but still say DRAFT; say which.
- Minutes are often inside a later meeting's packet ("Approval of the minutes from the City Commission meetings on ..."), even when CivicClerk never posted them. Search later packets before saying minutes do not exist. If you use a packet copy, say so in the minutes.txt header and info.txt, link the packet it came from, and mark it as a staff record issue. The approval date is the date of that later consent vote (per its minutes, or "on video" if those minutes are not posted).
- Always compare the posted minutes with the copy in the approval packet word by word (`scripts/mincmp2.py` style word diff). They can differ (Jun 16 and Jun 23, 2025: "Sharlae" posted, "Charlae" approved; Jun 17, 2024: the packet copy has an extra document, so later numbers are one higher). Use the posted copy and log the difference. When the Commission approves minutes "with a correction", check that the posted copy has it (on Jul 7 and Sep 2, 2025 it does not).
- Finding approval dates: check each later Business Meeting agenda for "Approval of the minutes" (agenda text with `plainText=true`) and the later `agenda-items.csv` files. Known approvals: Nov 12, 2024 G21 (Dec 4, 11 and 18, 2023 and Jan 2, 2024; copies in that packet, pages 354-391); Jul 15, 2024 G9 (Jun 17, 2024); Apr 7, 2025 G14 (Jan 27, Feb 3, Mar 3 and Mar 17, 2025 Business and the Mar 31 Special); Jul 7, 2025 G8 (May 12 to Jun 23, 2025); Jul 21, 2025 G5 (13 sets back to Jan 27, 2025); many late 2025 sets at early 2026 meetings.
- Page numbering: early 2025 minutes (to Jul 21, 2025) start at page 1; later 2025 minutes run on for the year (Aug 4 starts at 123). Not an issue. Some 2025 minutes reuse page numbers from other meetings (Oct 6 and Oct 20, 2025): log it as a possible staff record issue for each meeting. The Jan 6, 2025 minutes are numbered on from the CoW (Business starts at page 5). Several early 2025 sets have "FEBUARY" in alternate page headers.
- What exists, by period (all checked on CivicClerk):
  - 2024 Business: Jan 2 full minutes (unsigned DRAFT, approved Nov 12, 2024); Jan 22 to Jun 3 action minutes (Jan 22 and Apr 1 are scans, Apr 1 signed by Deputy Clerk Shelby Moss; the rest signed by Scott A. Borling); Jun 17 full minutes (CC-2024-24 and -25, signed DRAFT, approved Jul 15, 2024); Jul 1 full minutes (CC-2024-27, signed DRAFT, never approved); Jul 15 to Dec 2 action minutes (the Sep ones published 2024-12-16); Dec 16 full minutes (CC-2024-50, approved Mar 3, 2025).
  - 2024 Committee of the Whole: Jan 2 full minutes (unsigned DRAFT, approved Nov 12, 2024) and Aug 12 (DRAFT); no other 2024 CoW has minutes, and each is a confirmed "Minutes not posted or approved" row. The Feb 17, 2024 retreat has full DRAFT minutes (CC-2024-07), never approved.
  - 2025: the Jan 6, 2025 minutes are the only final (non-DRAFT) copies in early 2025; mid-2025 minutes are almost all posted only as DRAFTs even though approved.
- Minutes with first names only ("Angela", "Tina", "Jesse", "Ian"): keep them as the minutes give them; note what the captions say, marked not confirmed.

## Videos and transcripts

- Check the content before using a video. Some YouTube entries are not meetings (a "standby for test stream" video on Mar 31, 2025; a 3-minute video titled "January 6, 2024 Committee of the Whole" that holds the start of the Nov 12, 2024 Business Meeting). Note unused ones in info.txt.
- Title mistakes are logged as "Video title mistake" (Jan 6, 2025 titles say 2024; Oct 7, 2024 CoW is titled "Regular Business Meeting").
- No video found: info.txt says "Video: none found ...", there is no transcript.txt, and it is a possible "Video not posted" row (the record does not show whether it was recorded). `finish_tables.py` needs a transcript, so run it with a temporary one-line transcript (and a placeholder quote), then delete it and blank the quote, time and link columns; topic rows then say the topic comes from the minutes (Feb 17, 2024 retreat).
- Video with no captions (Aug 12, 2024 CoW; Feb 19, 2024 Business): transcript.txt holds only the header and a line saying so (check_site.py needs the file when there is a video).
- Two videos for one meeting: name the transcripts by video order, transcript.txt for the main one plus transcript-part1.txt or transcript-part2.txt for the other; clean the second one with clean_transcript.py by hand. Edit info.txt by hand to list both videos and transcripts and say which video the table times use. Items on the other video get a blank time and a note with that video's link and times. Say when part of the meeting is on neither video. A meeting can run over two days (Oct 15, 2025 continued Oct 17): one folder, both videos in info.txt, the second video noted in meeting-list.csv. Nov 12, 2024: use the "(rebroadcast)" videos (the 11-hour live entry has no captions). Dec 9, 2024: transcript.txt is the rebroadcast, transcript-part2.txt the second live video.
- Videos that miss part of a meeting: the Apr 15, 2024 CoW video (and its KZOOTV copy) starts partway through public comment, so the table starts where the video does; the Dec 2, 2024 Business video starts mid roll call. The Public Media Network YouTube channel does not go back to early 2024.
- Captions with almost no punctuation (early 2025 and much of 2024): `clean_transcript.py` falls back to one timestamp per caption line. Say so in info.txt.
- YouTube's new transcripts split into shorter lines, so expect about twice as many blocks as in early 2026.
- Speakers often hide inside another speaker's caption turn (the Mayor's "go ahead" and the new speaker's "my name is" on one line, or a new voice with no name). Read every speaker's full text with `speaker_text.py` and watch for a change of voice, a new name, or "next, please".

## Packets

- Proclamation bookmarks often point at agenda page 1, so `split_packet.py` files the agenda pages as an attachment. `fix_agenda_row.py` fixes this; otherwise delete that file and make the first index.csv row the usual "Agenda (pages 1-N)" row.
- Flat bookmarks ("Item: G1: Title", June 1, 2026): `tools/rebookmark.py` on a working copy, never the original; note it in corrections.txt. A bookmark that points to pages that are not there (a missing download part) stops split_packet.py: split a working copy without that bookmark (pypdf) and say so in corrections.txt.
- The CoW packet is usually the agenda plus page footers. When it is, say "same as the agenda" in info.txt and do not make a packet folder. Every packet folder has a corrections.txt, even if it only says nothing was typed in.
- Typed-in pages: `tools/typein.py PACKET_DIR PAGE TEXTFILE`, logged in corrections.txt. Formats:
  - Map or drawing pages start with `[map or picture page: the software text was not usable, so the readable labels were typed in by hand from the page image. ...]`. Typing the title, legend and main place names is enough; say that small labels and sources are not typed in. Fully blank-text slides use `[picture page: ...]`.
  - Tables the software could not read (for example a page printed sideways) start with `[scanned page printed sideways: ...]`; check that the totals add up and say so.
  - Appraisals and similar scanned reports: the software misses photo captions and loses table columns. Type in the captions and maps, and type tables as rows with `|` between columns (blank cells as -).
- Map summaries (Kaleb, Nov 30, 2026): every map, aerial photo map, site plan, survey or easement drawing and GIS screenshot also gets a line `Summary: ...` right after the page's [bracket] note, saying what the map is (title, who made it, date) and what it shows (where, what is marked or colored, what the legend means). If the page had no bracket note, add `[map page: the summary below was written by hand from the page image; the text after it is from the PDF.]` first. Say only what the page shows; if a map has no legend, say the colors are not explained. Use `tools/add_map_summary.py` (once per file) and log it in corrections.txt ("Map summaries (added ...)"). Pages that are only text on a survey sheet, photos, floor plans and renderings do not get one. Done for the whole archive on Nov 30, 2026.
- Repeated attachments: packets often repeat whole attachments from another meeting when items are postponed or come back (for example Discover Kalamazoo slides Jul 7 and Aug 4, 2025; Jun 3 H3 = Jul 1 H4, 2024; Feb 5 G19/G20 = Feb 19 G8/G7, 2024). Compare page text with page numbers stripped, and scanned pages as images, then copy typed pages and map summaries with `tools/copy_typed_pages.py` (it fixes the "Page N of M" footer). Say in corrections.txt where they were copied from.
- Handwritten sign-in sheets with private home addresses (Apr 21, 2025 H2): type in the headings, not the names and addresses.
- Check that lengths and totals in titles add up (Jun 3, 2024 G9 said 4,192 feet, the G7 total; its own streets add to 2,950).
- Committee of the Whole packets sometimes include the slides; only log "Not posted" when the slides are really missing.
- Helpers: `tools/sheet.py` and `tools/thumbs.py` make contact sheets of page images to look at many pages at once.
- Scanned pages (Kaleb's rule, Nov 30, 2026: read every scanned text page against its image): the software often drops list numbers and letters ("1." becomes "." or "1,"), misreads names, and can silently fix a typo that is in the original. Read each scanned page against its image, put back what was lost, keep the original's own typos, and start the page note with "[scanned page, text read by software, then checked against the page image on DATE ...]". A meeting is not done while any packet page still says "may contain small errors".
- Copying checked text to a repeated page: only when both the page images and the original software text match (word diff of the text at an earlier commit). A low-resolution image check alone missed a changed dollar amount and contract number (Sep 8, 2026 H3 and H4 Exhibit 1).

## Public comment, names and residency

- Names, residency and what each speaker spoke about come from the minutes. The table follows the video order. Minutes often group speakers by topic; if the minutes list one person twice but they spoke once, use one row and explain it in `time_note`.
- Add a `time_note` when a speaker starts partway through someone else's caption line, or when a speaker never says a name on video.
- When there are no minutes (or only action minutes): votes, movers, attendance and speaker names come from the video, and the notes say so. Residency is "City resident" only when the speaker says they live in the city or names a city neighborhood they live in (Westwood counts); "a resident of Kalamazoo" is "not stated". For a speaker who appears in another meeting's minutes, use the minutes' spelling of the name, and their residency when they do not state it on video (say so in `time_note`). If they state a different residency on video, follow the video and note the difference.
- Names heard only in the captions: mark them in `time_note` as not confirmed. A speaker who gives no name is "Unnamed speaker (short description)". Do not guess gender. A speaker's home street address said on video is not recorded; say only that an address in the city was given.
- Residency labels: only "City resident", "Non-resident" or "not stated". Never blank, never lowercase "non-resident". If the minutes give something else (for example "unhoused"), copy it as written.
- An anonymous speaker who says a name on video: keep "Anonymous speaker" as the minutes give it, and put the name in `time_note` as `Name heard on video: "NAME" (captions, not confirmed)`. Do not add it to `name-variants.csv`. Log it as a possible "Minutes and video differ" issue.
- Keep names exactly as the minutes spell them, even when another meeting spells the same person differently. Mention it in the notes.
- A meeting with no public comment still gets `public-comment.csv` and `public-comment-topics.csv`, with headers only.
- Very long public comment (Nov 23, 2026: 100 comments in five hours): split the captions into turns at "next please", read every turn in full, and watch for a new speaker who starts without one. Do not quote personal stories about a family member held by immigration authorities; tag the topic and say so in the note.
- Write notes without he or she for anyone (speakers, commissioners, staff): use the name or role again. check_site.py checks this.

### Names and counting people (Kaleb's rule, Nov 28, 2026)
- No person IDs. Never merge two names into one person, even when they look like the same person (for example "Kaleb", "Caleb" and "Kaleb Beiter").
- When asked about a person, show every possible match, including similar spellings, each with date, meeting, topic and video link. The person asking decides which ones are the same person. Do not imply anyone is someone else.
- Count each anonymous or unnamed speaker as a separate person.
- `rosters/name-variants.csv` lists names that are probably the same person spelled differently in different records, one row per spelling, grouped by `name_group`. It is a search aid, not a merge. When a new spelling shows up, add it to the group (or start a group) and say how sure it is in `note`. When the minutes give only a first name, or the captions give a different name, add the other names (kind "captions only") so a search for the full name still finds the row; mark them not confirmed.
- A row can say a speaker confirmed who they were. Only write this when the person tells us directly. Kaleb has confirmed some from video clips (Doug Lisso and Doug Lesto, Nov 30, 2026: same person, spelling still unconfirmed).
- Staff in the roster: Patsy Moore was Interim City Manager in late 2025 (Malcolm Hankins started 2026-01-05); Steve Vicenzi was CFO by Jun 3, 2024. David Marquardt is Deputy City Manager (captioned "David marwat" on Nov 9, 2026). Check the roster before writing a staff name heard only in the captions. `update_roster.py` can move `first_seen` back for older meetings.
- Spellings from later records used so far: Tobi Hanna-Davies, Shona Espinoza, Charles Hannah, Gwendolyn Hooker, Jeff Messer, K, Alfonso Harris, Chase Platte (captions: Patty, Platty, PTY, clatty), Ray Sweany, Zachary Lassiter, Mattie Jordan-Woods, Beth van den Hombergh, Jane Ghosh, Sarah Van Hyfte (Assistant City Attorney), Ashante Collins (captions: "Ashanta call"; Kaleb confirmed, Nov 30, 2026).

## Tagging and topics

- Count every topic a speaker says something about. Every speaker gets at least one label (Kaleb, Nov 28, 2026: "always keep speakers but just label, if it was short and brief so be it"). A short comment of thanks, an introduction or an announcement is tagged with the subject it is about (thanks for a grant vote is the grant's topic), or Other with a note saying what it was. If the captions are too garbled to tell the topic, use Other with a note saying so. Other always needs a note.
- Include every public comment in full in the topic tags, even very personal remarks (Kaleb, Nov 28, 2026). What the public site lets people search is decided later.
- `topics.csv`: Kaleb asked (Nov 28, 2026) to update it as it becomes clear what comes up often, but do not add topics without Kaleb's OK. On Nov 30, 2026 Kaleb approved Community Events, Food Access, Animal Welfare and Foreign Policy, and 19 Other rows were retagged. Kinds of Other still seen more than once: parking (2), introductions and thanks, personal writings about faith. Bring them up with Kaleb when the counts grow.

## Agenda items, votes and attendance

- Votes always show who was not there (Kaleb, Nov 28, 2026): yes-no, then abstaining, then absent, for example "6-0, 1 absent" or "5-0, 1 abstaining, 1 absent". The Commission has 7 members, so absent = 7 minus (yes + no + abstaining). Someone who left before the vote counts as absent for that vote.
- Consent items share one vote. If someone abstained on some items, the vote is "5-0, 1 abstaining" with a note.
- `vote_at` is the time of the first "yes" in the roll call. `introduced_at` is when the item is read or announced.
- An item added during the meeting with no printed number is listed as "Added". Actions taken after a closed session (for example a labor contract) get their own row, named like `N1a`, with a note.
- `section` must be one of the agenda headings in `tools/vocab.py` (a note in brackets may follow). `outcome_type` is filled by finish_tables.py; outcome wording should match the earlier meetings (for example "Approved", "Adopted", "Postponed to March 18, 2024", "Removed from the agenda").
- `amounts` and `other_party` are pattern-matched from the title (`tools/item_fields.py`); fix them by hand when the title is unusual. `related_items` comes from `tools/link_items.py`; check new links.
- attendance.csv and votes.csv are worked out by `tools/build_votes.py` from `rosters/commission-seats.csv`, the minutes' roll call ("COMMISSIONERS ABSENT:", * means arrived later) or the info.txt notes, and the counts and names in agenda-items.csv. Overrides for votes the counts cannot settle are in `rosters/vote-overrides/`.
- Before Oct 7, 2024 the public could still move consent items (Sep 16, 2024: nine items moved at a member of the public's request). On Nov 12, 2024 the Commission voted 6-1 to end that option and to raise public comment to four minutes.

## Audit: mark every staff record issue

Kaleb treats this collection as an audit of the city's records (decided Nov 28, 2026). Staff sometimes forget or miss things, so mark every one you find.
- Only call something wrong if you can prove it from the records (for example two packet pages are the same image, a date that does not exist, a section number the City Attorney corrected on video). Start that line with `Staff record issue:`.
- If it only looks wrong (an address that does not seem to match, a caption that disagrees with the minutes, a publish date that may be a re-upload), start the line with `Possible staff record issue:` and say why it is only possible.
- Put each one at the top of the Notes in `info.txt`, add it to the `notes` column of the agenda item it belongs to, and add a row to `audit.csv` with `tools/add_audit.py` (meeting_date, meeting, folder, item, status confirmed/possible, category, issue, evidence, checked_on). In `meeting-list.csv` notes, say "See info.txt and audit.csv for staff record issues."
- Categories (in `tools/vocab.py` and readme.md; ask Kaleb before adding one): Minutes not finalized, Minutes not posted or approved, Minutes posting date, Minutes mistake, Minutes and video differ, Agenda mistake, Agenda and minutes mistake, Packet mistake, Packet posting date, Not posted, Video title mistake, Video not posted.
- Who made it and who approved it (Kaleb's rule, Dec 1, 2026): every issue note says who created the document and who approved or used it, from the record (a signature, letterhead, "prepared by", the agenda report). Many packet documents come from outside groups (developers, MDOT, consultants, the County), so say for example "Who made it: Heritage Community of Kalamazoo (signed by ...). Who approved it: the County EDC and County Board; City staff put it in the packet; the City Commission approved it 7-0." If the record does not say who made it, say so. See Sep 8, 2026 G10.
- State what the record shows, with dates and where you checked. Do not guess why it happened. Recheck anything that could have changed (posting status, publish dates) and update `checked_on`.
- Before locking in record issue notes, recheck each one against the page images (OCR the image, not only the text layer) and look for a plain reading that would make it not a mistake (Kaleb, Nov 28, 2026).
- "Filed with the papers" but not in the packet or on CivicClerk: always a possible issue (category "Not posted"), never confirmed. Add: This is only possible: "filed with the papers" may mean the Clerk's paper file, so it is not clear it was meant to be posted online.
- When the video shows a Commissioner reading packet text that the posted packet does not have, and the packet was published on the meeting day, log a possible "Packet posting date" issue (Mar 18, 2024 G5).

Things to look for:
- Minutes not posted on CivicClerk, or posted only as an unsigned DRAFT after the Commission approved them.
- Minutes never put on a later agenda for approval.
- Agendas or packets published on the day of the meeting or after it (`civicclerk-files.csv` and the `*_published` columns of meeting-list.csv; the date may be a later replacement, so say so).
- Packet mistakes: an address or subject that does not match the item, the same drawing used for two items, a wrong section reference, blank pages.
- Slides or documents the minutes say were "filed with the papers" but that are not in the packet or on CivicClerk.
- Minutes mistakes: a mover or seconder that differs from the video, a missing vote or document number, typos in document numbers.

## File rules

- CSV files use Windows line endings (CRLF), except `meeting-list.csv` (LF). The tools already write them that way.
- No em dashes anywhere. No he or she in notes. check_site.py checks both.
- Fixed word lists (sections, outcome types, placeholders, residency, audit categories, minutes status) are in `tools/vocab.py`.
- `tools/build_tables.py` joins every meeting's tables into `combined/YEAR/TABLE.csv` (committed since Nov 30, 2026, Kaleb's OK, so an AI can search the archive without opening every folder). Split by year, and into parts when a file would be over about 450 KB, so GitHub shows it as a table and AI tools read it whole (Kaleb, Nov 30, 2026). Rebuild it before every commit; check_site.py reports it when it is out of date.
- `llms.txt` is a one-page map for AI tools (Kaleb's OK, Nov 30, 2026). Update its coverage dates and "what is missing" list when a batch of meetings is added.
- `columns.csv` explains every column of every table. A new column needs a row there (check_site.py checks).
- `/home/claude/w/` is scratch only; anything worth keeping goes in `tools/`.
- Do not edit a CSV with a plain text replace when the new text has quote marks (it breaks the quoting and build_tables.py fails). Change the scratch tables script and rerun it and finish_tables.py, or use the csv module.

## Open items

- Minutes not posted yet (checked 2026-11-30): Jul 6, Aug 10 (both), Aug 17 (both), Sep 8 (both), Sep 21 Business, Oct 5 Business, Oct 19 (both), Nov 9 (both), Nov 16 (both) and the Nov 23 special meeting, 2026. Sep 21 and Oct 5 CoW minutes are posted only as unsigned DRAFTs. None of these has been on an agenda for approval through Nov 23, 2026.
- Nov 23, 2026 special meeting: 100 public comments, names mostly from the captions. Two general public comment speakers said they were children or high school students; their names are recorded as given (as on Aug 17, 2026) but not their ages. Kaleb decided on Nov 30, 2026 to keep it that way.
- May 18, 2026: both sets of minutes were posted only as unsigned DRAFTs. Replace minutes.txt and the approval date when the approved version is posted. (The CoW had no packet because the whole meeting was a closed session.)
- Posted only as unsigned DRAFTs even though approved: May 18 (both, approved Jun 1), Jun 1 and Jun 15 Business (approved Jul 6), Jul 20 (both, approved Aug 10), 2026.
- Jun 15, 2026 CoW minutes: never posted; the text comes from the July 6, 2026 packet (G19).
- Mar 14, 2026 Planning Retreat: no minutes were ever posted. Video is on the Public Media Network channel. Names come from the video.
- Oct 20, 2025 Business: the appraisal attached to H2 (packet pages 297-366) is the same as the Oct 6 G20 appraisal, but its photo captions, maps and zoning table were not typed in. Kaleb decided on Nov 28, 2026 to leave them as the software read them.
- The scanned pages of the 2025-10-30, 2025-11-17 (both) and 2026-03-16 Business packets were rechecked against the page images on Nov 30, 2026 (Kaleb asked). The same check found lost list numbers, misread names ("Schiack" for Schlack) and silently corrected typos, so scanned pages are worth reading against the image, not only skimming. The Dec 1, 2025 packet (H2, pages 151-162) repeats the Nov 17 G8 purchase agreement; its scanned pages have not been rechecked.
- January to August 2026 were audited on Nov 28, 2026; each new meeting is audited as it is processed.
- Commissioner comments were backfilled for every meeting (Kaleb asked, Nov 30, 2026), except Feb 19, 2024 Business (no captions, action minutes). Rows with names taken from captions or not confirmed say so in the note.
- Jan 2, 2024 H1 (§2-237 pension ordinance): the minutes say "first reading", but on video it was adopted (Kaleb confirmed on Nov 30, 2026). When December 2023 is processed, check whether the first reading was then; if so, update the Jan 2 H1 row (info.txt, agenda-items.csv, audit.csv) to say the minutes are wrong, not out of date. Kaleb wants it flagged as possible until then.

## Next step (updated Dec 1, 2026)

- Civil Rights Board backlog in progress (Kaleb, Dec 1, 2026): Aug 5, 2026 done first as the model; then the rest, newest to oldest, back to Nov 23, 2020.

- Done: January 2024 to November 23, 2026 (all City Commission meetings held through Nov 30, 2026).
- Order Kaleb agreed on Nov 30, 2026:
  1. Done Nov 30, 2026: the City Commission is current. Keep it current: add each new meeting (the next is Dec 7, 2026, with the FY2027 budget vote) and replace "waiting on minutes" rows as minutes are posted.
  2. Add the city's Planning Commission and Civil Rights Board, from January 2024 on. Same CivicClerk portal; first check whether their meetings are on video with captions. Ask Kaleb about folder names before starting (for example `kalamazoo-city/planning-commission/`).
  3. Other municipalities (Kalamazoo County, Portage, Oshtemo and so on).
  Backlog (Kaleb, Dec 1, 2026: hold off for now): read the remaining scanned packet pages against their images in meetings before September 2026 (counted Nov 30, 2026: about 965 pages in 23 meetings from 2024, 679 in 27 from 2025, 562 in 17 from January to August 2026; find them by "may contain small errors").
  Backlog (Kaleb, Dec 1, 2026): add "Who made it" and "Who approved it" to the older issue notes in audit.csv (about 430 rows written before Dec 1, 2026), and to the matching info.txt and agenda-items.csv notes. Only Sep 8, 2026 G10 has it so far.
  4. The older City Commission backlog toward January 2020, in between the other work: October to December 2023 first, in `kalamazoo-city/city-commission/2023/` (new year folder; check that build_checklist.py, build_tables.py and check_site.py pick it up). CivicClerk has the Dec 4, 11 (budget work session) and 18, 2023 meetings; their minutes were approved Nov 12, 2024 (G21; compare with the posted copies word by word).

## Plan for the research site (brainstorm, Nov 28, 2026; nothing built yet)
- Order: collect the data first, design the site later. Scope order: City Commission back to 2020, then other governments, then city boards like the Planning Commission.
- This archive is the one central place for the data. The site (its own site, not PublicSense) will only show what is here. Old site for reference: kalebwolfgang/kalamazoo-local-government (25 governments listed, a calendar page, data stopped Apr 2026).
- The AI part answers only from these records, with source links (video moment, minutes page, packet page) every time. Anything AI-written is labeled as AI. Opinion questions get a short note that this is a research tool for objective questions, then the facts.
- Each AI answer gets a rating ("Was this a good answer?", "Was this what you were looking for?") and a way to report a wrong source.
- Open to anyone if searches cost cents; one site-wide monthly budget pauses it if spending runs over.
- Screener: new agendas, topic alerts, rising topics in public comment, new policies and laws, housing, deadlines and hearings, using transcripts the day after each meeting. Output: a site feed and a weekly digest (recaps, upcoming votes). Public notices only if a reliable source is found.
- Automation of caption copying is not decided. Do not use GitHub Actions for YouTube captions (see above).
- Name not chosen yet.
