# Notes for Claude: how to process meetings in this repo

Read this before doing any work here. Add to it whenever you learn something new (a trick, a trap, a decision Kaleb made), so the next chat does not have to relearn it. Keep it short and practical.

## The goal

A public archive of City of Kalamazoo City Commission meetings, going back to January 2020. Done so far: January to September 2026, all of 2025, and July to December 2024 (backlog). `checklist.md` shows what is done and what is left.

## How Kaleb wants to work

- You do everything: find the materials, process them, and commit straight to `main`. He does not upload files by hand anymore.
- Work one meeting date at a time (the Committee of the Whole and the Business Meeting on the same day count as one date), and commit each date on its own. By default, check in after each date and wait for him to say go on. If he asks for a batch (on Nov 28, 2026 he asked for all of June to August at once), check your own work after each date, keep committing date by date, and send one short check-in at the end.
- He likes judgment calls that are labeled and explained: make the call, write it down in the notes, and tell him about it in the check-in.
- Honest wording first (Nov 28, 2026): say exactly what the record shows and where it came from. Use counts, not "most" or "many" (for example "7 of 14 speakers were tagged Homelessness"), and say that topic tags are AI-assigned when a note is based on them. Every name in a meeting without minutes says where it came from in `time_note` (the captions, or an earlier meeting's minutes). Do not state a guess as a fact; label it as possible or leave it out.
- Replies: short, plain language, no technical jargon unless he asks. Never use em dashes, in replies or in any file.
- Ask before changing anything he did not ask for (README rules, folder layout, tagging rules). Small fixes found along the way: mention them and ask.
- If a meeting has no minutes posted yet, process it anyway and say so in `info.txt`, `meeting-list.csv` and the checklist.

## Where things come from

Your workspace cannot reach CivicClerk or YouTube directly. Two side routes are set up:

**1. PDFs (agenda, packet, minutes): the `raw-inputs` branch.**
- That branch has a GitHub Actions job (`.github/workflows/fetch.yml`) that runs when `requests.csv` on that branch changes. It downloads each file from CivicClerk into `inputs/DATE-TYPE/` (agenda.pdf, packet.pdf, minutes.pdf) and commits them to the branch.
- `requests.csv` columns: `date,type,event,agenda,packet,minutes,video` (CivicClerk file IDs). To fetch more, add rows, commit, push the branch, wait about 2 minutes, then `git fetch origin raw-inputs`.
- Files over 95 MB are split into parts by the job (see the backlog notes below). Since Nov 28, 2026 (Kaleb's OK) the job measures each page and groups neighbouring pages into parts under about 90 MB, so a part is only lost if a single page is over the limit; if that happens, Kaleb will download and upload the file himself.
- PDFs are only kept until a meeting is finished (checklist status "Done"). Kaleb's rule (Nov 28, 2026): once a meeting is fully logged, delete its PDFs from `raw-inputs` and add `inputs/FOLDER/done.txt`; keep PDFs for any meeting that is not finished, including "Done, waiting on minutes". The city hosts the originals, so no other copy is kept. The job skips folders with `done.txt` and files already downloaded. To get a deleted PDF back, remove that folder's `done.txt` and push a change to `requests.csv`.
- On Nov 28, 2026 the branch was restarted as a single commit so the deleted PDFs stop taking space. If its history grows large again, it can be restarted the same way (with Kaleb's OK). It was restarted again on Nov 30, 2026 after all packets were re-fetched for the map summary pass and deleted (Kaleb's OK).
- Never put PDFs on `main`. The README says originals are linked, not stored.
- Do not try to get YouTube captions from GitHub Actions or work around YouTube's bot check. It was blocked as unauthorized access. Captions come from Chrome only.

**2. Transcripts: Kaleb's Chrome (Claude in Chrome), pasted into the `raw-inputs` branch.**
Do not pull a whole transcript into the chat. It is far too big. Copy it in the browser and paste it into a GitHub file instead:
1. Open `https://www.youtube.com/watch?v=VIDEO_ID`.
2. With JavaScript: pause the video, click `#expand`, click the "Show transcript" button, wait for `transcript-segment-view-model` elements, and build the text as one line per segment: `innerText.split('\n')` gives `[time, spoken time, text]`, so each line is `p[0] + p[1] + p.slice(2).join(' ')`. That matches the format `clean_transcript.py` expects.
3. Put the text in a temporary `<textarea>`, focus it, select it, then press `ctrl+c` with the keyboard action. (`navigator.clipboard.writeText` hangs. Do not use it.)
4. Go to `https://github.com/kalebwolfgang/Kalamazoo-Local-Meetings/new/raw-inputs?filename=inputs/DATE-TYPE/transcript-paste.txt`, click in the editor, press `ctrl+v`, then commit. This JavaScript clicks both buttons (wait about 2 seconds after loading and after pasting first): find the button whose text starts with "Commit changes", click it, wait about 1 second, then click the `[role=dialog]` button whose text is exactly "Commit changes".
5. Check the file size on the branch afterwards.

**Which computer (Nov 30, 2026):** Kaleb works from a Windows PC (Chrome "Browser 1") and a Mac (Chrome "Browser 2"). Both can be connected at once, and the tools default to the last one picked, so run `list_connected_browsers` and `select_browser` for the computer he says he is on before any browser work. On Windows use ctrl for copy and paste; on the Mac use cmd. Screen sizes differ, so always take a screenshot first and use its coordinates.

**On Kaleb's Mac (Nov 30, 2026):** the same steps work with cmd instead of ctrl (cmd+a, cmd+c, cmd+v). The screen there is about 1456x824: the two test textareas at CSS left 950, top 300 and 450 are clicked at about (1100,350) and (1100,500), and the GitHub editor at about (800,400). Wait 1 second between each click and key press; without the waits the copy sometimes came up empty. Captions can be missing on a video (Aug 12, 2024 CoW): check `captionTracks` in the watch page HTML before copying. Take a screenshot first and use its frame: in the Apr to Jun 2024 batch the screenshot frame was 1568x764, where the two textareas were at about (900,290) and (900,410), not (1100,350) and (1100,500).

**Finding the IDs**
- CivicClerk event list: open `https://kalamazoomi.portal.civicclerk.com/` in Chrome and fetch `https://kalamazoomi.api.civicclerk.com/v1/Events?$filter=startDateTime ge ... and startswith(eventName,'City Commission')&$orderby=startDateTime` with JavaScript. Follow `@odata.nextLink`. Each event's `publishedFiles` has the Agenda, Agenda Packet and Minutes file IDs.
- PDF link: `https://kalamazoomi.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=ID,plainText=false)`. Portal link for info.txt: `https://kalamazoomi.portal.civicclerk.com/event/EVENT/files/agenda/FILE`.
- Videos: the city channel is `https://www.youtube.com/@KalamazooCityTV/streams`. Scroll with JavaScript, then read `aria-label` on `a[href*="watch?v="]` links. Titles look like "February 16, 2026 Committee of the Whole" or "Regular Business Meeting". Some Business Meetings are titled "Kalamazoo City Commission". Special meetings may only be on the Public Media Network channel (the Mar 14, 2026 retreat was).
- `meeting-list.csv` already has the IDs for January to September 2026. It does not have the CivicClerk event numbers that info.txt links need. Take those from `requests.csv` on the `raw-inputs` branch. Never guess them.

## Steps for one meeting date

Work in a scratch folder (for example `/home/claude/w/DATE/TYPE/`) with `raw/` (copied from the branch) and `out/` (what gets committed).

1. **Minutes first.** `tools/prep_meeting.py` runs OCR on the minutes at 300 dpi. Read `minutes-ocr.txt`, then crop the page images and check every name, dollar amount, vote and the handwritten approval date. Write `minutes.txt` by hand in the same format as earlier meetings (`--- page N ---` with the printed page number, margin headings in [brackets]).
2. **Roster, before the transcript.** `tools/update_roster.py DATE "names present" '[new staff as JSON]'`. Name fixes only apply to meetings between `first_seen` and `last_seen`, so if you clean the transcript before moving `last_seen` forward, no names get fixed.
3. **Prep.** `tools/prep_meeting.py DIR DATE TYPE VIDEO` makes `agenda.txt` and cleans the transcript. Read the name-fix report for bad fixes.
4. **Packet.** `tools/agenda_titles.py` lists full item titles. `tools/make_slugs.py agenda.txt "G1=short-name,..." > slugs.csv`, then `tools/split_packet.py`. Then run `tools/fix_agenda_row.py out/packet`, because proclamation bookmarks point at page 1 and the splitter wrongly files the agenda pages under B4. Look at every scanned or picture page listed in `index.csv`, and also every page with fewer than about 60 words (`pdftotext -f N -l N`): survey drawings and maps often have a text layer with only a few labels. Type in maps, signature pages and picture pages by hand, and log each one in `packet/corrections.txt`. Delete `needs-review.txt`.
5. **Spreadsheets.** Find times by searching the transcript. Then:
   - `tools/write_public_comment.py` (pipe-separated rows on stdin). Names, residency and topics come from the minutes. The order follows the video. Add a `time_note` when a speaker starts partway through someone else's caption line, or when a speaker never says their name on video.
   - `tools/speaker_text.py` to read each comment in full, then `tools/write_topics.py` with exact short quotes.
   - `tools/write_agenda_items.py` takes exactly 16 fields per row and stops if a row has more or fewer. Build the rows with a short Python `row()` helper instead of typing pipes. (Title `*` takes the full agenda title, `*G11` borrows another item's title for an item moved to the regular agenda.)
   - `tools/finish_tables.py` must print `ok`. It checks every quote against the transcript, adds the absent count to every vote, and stops if any speaker has no topic row.
   - Then `tools/check_turns.py out` must print `ok`. It lists topic quotes that landed outside their speaker's turn; lengthen those quotes and rerun finish_tables.
6. **info.txt.** `tools/write_info.py` with a notes file. Notes cover absences, items moved or withdrawn, abstentions, and anything where the video and the minutes differ (the minutes win).
7. **Commit.** Copy `out/` into the meeting folder, add the date to `meeting-list.csv` if it is missing, run `tools/build_checklist.py`, then `python3 tools/check_site.py` (it must say 0 problems), commit, push, and check GitHub. For each `NAME:` line it prints, either add the spelling to its group in `rosters/name-variants.csv` or, if they are different people, add the pair to `rosters/name-pairs-checked.csv`.

## Audit: mark every staff record issue

Kaleb treats this collection as an audit of the city's records (decided Nov 28, 2026). Staff sometimes forget or miss things, so mark every one you find.
- Only call something wrong if you can prove it from the records (for example two packet pages are the same image, a date that does not exist, a section number the City Attorney corrected on video). Start that line with `Staff record issue:`.
- If it only looks wrong (an address that does not seem to match, a caption that disagrees with the minutes, a publish date that may be a re-upload), start the line with `Possible staff record issue:` and say why it is only possible.
- Put each one at the top of the Notes in `info.txt`, add it to the `notes` column of the agenda item it belongs to, and add a row to `audit.csv` (repo root: meeting_date, meeting, folder, item, status confirmed/possible, category, issue, evidence, checked_on). In `meeting-list.csv` notes, say "See info.txt and audit.csv for staff record issues."
- State what the record shows, with dates and where you checked. Do not guess why it happened. Recheck anything that could have changed (posting status, publish dates) and update `checked_on`.

Things to look for:
- Minutes not posted on CivicClerk, or posted only as an unsigned DRAFT after the Commission approved them.
- Minutes never put on a later agenda for approval. Check each later Business Meeting agenda for "Approval of the minutes". Agenda text can be read in Chrome with `GetMeetingFileStream(fileId=ID,plainText=true)`.
- Packets posted on the day of the meeting or after it (use `publishOn` from the CivicClerk Events API; it may show a later replacement date, so say so).
- Packet mistakes: an address or subject that does not match the item, the same drawing used for two items, a wrong section reference, blank pages.
- Slides or documents the minutes say were "filed with the papers" but that are not in the packet or on CivicClerk.
- Minutes mistakes: a mover or seconder that differs from the video, a missing vote or document number, typos in document numbers.

## Rules and judgment calls already decided

- Minutes are the official record. When the video and the minutes disagree, follow the minutes and add a note. Do not guess who said something when the captions are unclear.
- Minutes are often inside a later meeting's packet ("Approval of the minutes from the City Commission meetings on ..."), even when CivicClerk never posted them. Search later packets before saying minutes do not exist. If you use a packet copy, say so in the minutes.txt header and info.txt, link the packet it came from, and mark it as a staff record issue. The approval date is the date of that later consent vote (per its minutes, or "on video" if those minutes are not posted).
- When there are no minutes: votes, movers, attendance and speaker names come from the video, and the notes say so. Residency is "City resident" only when the speaker says they live in the city or names a city neighborhood they live in; "a resident of Kalamazoo" is "not stated". For a speaker who appears in earlier 2026 minutes, use the minutes' spelling of the name, and their residency when they do not state it on video (say so in `time_note`). If they state a different residency on video, follow the video and note the difference.
- Names heard only in the captions: mark them in `time_note` as not confirmed. A speaker who gives no name is "Unnamed speaker (short description)". Do not guess gender.
- An item added during the meeting with no printed number is listed as "Added".
- `vote_at` is the time of the first "yes" in the roll call. `introduced_at` is when the item is read or announced.
- Consent items share one vote. If someone abstained on some items, the vote is "5-0, 1 abstaining" with a note.
- Votes always show who was not there (Kaleb, Nov 28, 2026): yes-no, then abstaining, then absent, for example "6-0, 1 absent" or "5-0, 1 abstaining, 1 absent". The Commission has 7 members, so absent = 7 minus (yes + no + abstaining). Someone who left before the vote counts as absent for that vote.
- Tagging: count every topic a speaker says something about. Every speaker gets at least one label (Kaleb, Nov 28, 2026: "always keep speakers but just label, if it was short and brief so be it"). A short comment of thanks, an introduction or an announcement is tagged with the subject it is about (thanks for a grant vote is the grant's topic), or Other with a note saying what it was. If the captions are too garbled to tell the topic, use Other with a note saying so. Other always needs a note.
- Keep names exactly as the minutes spell them, even when another meeting spells the same person differently. Mention it in the notes.
- The CoW packet is usually the agenda plus page footers. When it is, say "same as the agenda" in info.txt and do not make a packet folder.
- Residency labels: use only "City resident", "Non-resident" or "not stated". Never leave it blank, and never use lowercase "non-resident". If the minutes give something else (for example "unhoused"), copy it as written.
- No speaker is left without a topic row (see Tagging). On Nov 28, 2026 the 10 speakers who had none were labeled (Apr 21 and Jun 2, 2025; Apr 6, Jun 1, Jul 20 both, Aug 10, 2026).
- Minutes often group general public comment speakers by topic. The table still follows the video order. If the minutes list one person twice but they spoke once, use one row and explain it in `time_note`.
- A meeting with no public comment still gets `public-comment.csv` and `public-comment-topics.csv`, with headers only.
- Actions taken after a closed session (for example a labor contract) get their own row, named like `N1a`, with a note.
- Typed-in tables that the software could not read (for example a page printed sideways) start with `[scanned page printed sideways: ...]`; check that the totals add up and say so.
- Typed-in map or drawing pages start with `[map or picture page: the software text was not usable, so the readable labels were typed in by hand from the page image. ...]`. Fully blank-text slides use `[picture page: ...]`.
- CSV files use Windows line endings (CRLF), like the rest of the repo. `finish_tables.py` and `fix_agenda_row.py` already write them that way.

## Helper tools added Nov 28, 2026

- `tools/sheet.py PDF OUTPREFIX pages...` makes contact sheets (8 page images each) so you can look at many packet pages at once.
- `tools/typein.py PACKET_DIR PAGE TEXTFILE` replaces one packet page's text in whichever .txt file holds it. Log every use in `corrections.txt`.
- `tools/checkq.py MEETING_OUT_DIR` lists topic quotes that `finish_tables.py` will not find, so you can fix them first.
- `tools/minfmt.py minutes.pdf` drafts minutes.txt from a minutes PDF that has a text layer (margin headings in brackets). Still check it against the page images.
- `tools/rebookmark.py IN OUT` fixes packets whose bookmarks are flat ("Item: G1: Title" with no section or Agenda Report bookmarks; the June 1, 2026 packet). Split the fixed working copy, never change the original, and note it in corrections.txt.

- `tools/check_site.py` (added Nov 28, 2026, Kaleb's OK) checks the whole archive: CRLF, em dashes, missing files and links, votes that do not add up to 7, unlabeled speakers, info.txt and audit.csv out of step, and speaker names that look like new spellings of someone already in the archive.

## Other traps

- Speakers often hide inside another speaker's caption turn (the Mayor's "go ahead" and the new speaker's "my name is" on one line, or a new voice with no name). Read every speaker's full text with `speaker_text.py` and watch for a change of voice, a new name, or "next, please".
- `split_packet.py` can take more than 2 minutes on a big packet. Run it in the background with `nohup` and check its log.
- A browser_batch cannot go from YouTube to GitHub in one batch. Use one batch per site.
- To push from this workspace, the repo must be added with push access first.

- The repo moved to `kalebwolfgang/Kalamazoo-Local-Meetings` (capital letters). Use that URL.
- Commit as "Claude" and end the message with the session attribution lines.
- YouTube's new transcripts split into shorter lines, so expect about twice as many blocks as in January.
- If a tool call is blocked as unsafe, do not look for a way around it. Stop and ask Kaleb.

## Backlog work (2025 and earlier), added Nov 28, 2026

- Kaleb moved to the backlog on Nov 28, 2026, starting with October to December 2025, working back from December. 2025 folders go in `kalamazoo-city/city-commission/2025/`.
- CivicClerk goes back to July 2015 (City Commission). The city YouTube channel goes back to November 2015. Filter the Events API with `categoryName eq 'City Commission'` to catch special meetings whose names do not start with "City Commission".
- New meeting types (folder suffix, label in the tools): `special-committee-of-the-whole`, `special-business`, `oath-of-office` (Business Meeting and Oath of Office Ceremony), `budget-work-session`.
- `update_roster.py` now also moves `first_seen` back for older meetings. Patsy Moore was Interim City Manager in late 2025 (Hankins started 2026-01-05).
- Before a ctrl+v paste into GitHub, check the copy worked: on Nov 28 one paste held a different meeting left on the clipboard. After pasting, compare the file's first and last lines and line count with what the JavaScript reported.
- Many 2025 minutes were approved at early 2026 meetings; find the approval date in the 2026 `agenda-items.csv` files ("Approval of the minutes").
- Minutes PDFs from late 2025 have a text layer. `tools/min2txt.py minutes.pdf` drafts minutes.txt with paragraphs joined and margin headings in [brackets]. Check it against the page images: it sometimes joins two speakers or a "Commissioner Questions:" line into the paragraph before.
- Map pages: typing the title, legend and main place names is enough; say in the page note that small labels and sources are not typed in.
- Map summaries (Kaleb, Nov 30, 2026): every map, aerial photo map, site plan, survey or easement drawing and GIS screenshot also gets a line `Summary: ...` right after the page's [bracket] note, saying what the map is (title, who made it, date) and what it shows (where, what is marked or colored, what the legend means). If the page had no bracket note, add `[map page: the summary below was written by hand from the page image; the text after it is from the PDF.]` first. Say only what the page shows; if a map has no legend, say the colors are not explained. Log it in corrections.txt ("Map summaries (added ...)"). Done for the whole archive on Nov 30, 2026 (507 pages in 52 meetings). Pages that are only text on a survey sheet, photos, floor plans and renderings do not get one.
- Big packets: the raw-inputs download job now splits any PDF over 95 MB into parts with qpdf (`packet-part1-pages-1-268.pdf` and so on). Join the parts before splitting by bookmarks, and say in info.txt that the packet came in parts.
- A meeting can run over two days with two videos (Oct 15, 2025 continued Oct 17). Keep it as one folder, list both videos in info.txt, and note the second video in meeting-list.csv.
- Some 2025 minutes reuse page numbers from other meetings (Oct 6 and Oct 20, 2025). Log it as a possible staff record issue for each meeting.
- If a proclamation bookmark points at agenda page 1, `split_packet.py` treats the agenda pages as its attachment. Delete that file and make the first index.csv row the usual "Agenda (pages 1-N)" row.
- Appraisals and similar scanned reports: the software misses photo captions and loses table columns. Type in the captions and maps, and type tables as rows with `|` between columns (blank cells as -).

## Open items

- Sep 8, 2026 Business Meeting packet is over 100 MB. The download job saves it in two parts on raw-inputs (pages 1-268 and 269-536); it still needs processing.
- Oct 20, 2025 Business: the appraisal attached to H2 (packet pages 297-366) is the same as the Oct 6 G20 appraisal, but its photo captions, maps and zoning table were not typed in. Kaleb decided on Nov 28, 2026 to leave them as the software read them.
- May 18, 2026: both sets of minutes were posted only as unsigned DRAFTs. Replace minutes.txt and the approval date when the approved version is posted. (The CoW had no packet because the whole meeting was a closed session.)
- Minutes stamped DRAFT: process them and say so in the minutes.txt header, info.txt and meeting-list.csv notes. If a later meeting approved them, the approval date is that meeting's date and the posted DRAFT is a staff record issue; otherwise write "not yet (the posted minutes are a DRAFT)".
- Minutes not posted yet (checked 2026-11-28): Jul 6, Aug 10 (both), Aug 17 (both), Sep 8 (both), Sep 21 Business. None of these has been on a Business Meeting agenda for approval through Nov 16, 2026.
- Jun 15 CoW minutes: never posted; the text comes from the July 6, 2026 packet (G19). Those pages were saved on `raw-inputs` as `inputs/2026-06-15-committee-of-the-whole/minutes-from-2026-07-06-packet.pdf` (deleted Nov 28, 2026 after processing; the text is in minutes.txt).
- Posted only as unsigned DRAFTs even though approved: May 18 (both, approved Jun 1), Jun 1 and Jun 15 Business (approved Jul 6), Jul 20 (both, approved Aug 10).
- January to August 2026 were all audited on Nov 28, 2026. September 2026 on still needs it as each meeting is processed.
- Mar 14, 2026 Planning Retreat: no minutes were ever posted. Video is on the Public Media Network channel. Names in it come from the video.
- Before 2026: no meeting list yet. Check how far back CivicClerk goes and where older records live.

## Topics list
- Kaleb (Nov 28, 2026): update `topics.csv` as more data comes in and it is clear what comes up often. Kinds of Other seen more than once so far (25 Other tags on Nov 28, 2026): community event announcements (5), pets and animal welfare (3), parking (2), food assistance (2), foreign policy (2). Bring these up with Kaleb when the counts grow; do not add topics without his OK.

## Names and counting people (Kaleb's rule, Nov 28, 2026)
- No person IDs. Never merge two names into one person, even when they look like the same person (for example "Kaleb", "Caleb" and "Kaleb Beiter"). Each meeting keeps the name exactly as its minutes give it.
- When asked about a person, show every possible match, including similar spellings (Kaleb, Caleb, Kaleb Beiter, Caleb Leonard), each with date, meeting, topic and video link. The person asking decides which ones are the same person. Do not imply anyone is someone else.
- Count each anonymous or unnamed speaker as a separate person. Never add up "Anonymous speaker" rows as one speaker.
- Spelling variants (Kaleb's rule, Nov 28, 2026): `rosters/name-variants.csv` lists names that are probably the same person spelled differently in different records (minutes, or captions when there are no minutes), one row per spelling, grouped by `name_group`. It is a search aid like the commissioners' wrong spellings in the roster, not a merge: each meeting still keeps its own spelling. When asked about a person, search every spelling in their group and show each result with the spelling that record uses. When a new spelling shows up, add it to the group (or start a group) and say how sure it is in `note`.
- A row can say a speaker confirmed who they were (for example "Kaleb Beiter confirmed on 2026-11-28 that this speaker was him."). Only write this when the person tells us directly.

## Plan for the research site (brainstorm, Nov 28, 2026; nothing built yet)
- Order: collect the data first, design the site later. Scope order: City Commission back to 2020, then other governments, then city boards like the Planning Commission.
- This archive is the one central place for the data. The site (its own site, not PublicSense) will only show what is here. Old site for reference: kalebwolfgang/kalamazoo-local-government (25 governments listed, a calendar page, data stopped Apr 2026).
- The AI part answers only from these records, with source links (video moment, minutes page, packet page) every time. Anything AI-written is labeled as AI. Opinion questions get a short note that this is a research tool for objective questions, then the facts.
- Each AI answer gets a rating ("Was this a good answer?", "Was this what you were looking for?") and a way to report a wrong source.
- Open to anyone if searches cost cents; one site-wide monthly budget pauses it if spending runs over.
- Screener: new agendas, topic alerts, rising topics in public comment, new policies and laws, housing, deadlines and hearings, using transcripts the day after each meeting. Output: a site feed and a weekly digest (recaps, upcoming votes). Public notices only if a reliable source is found.
- Automation of caption copying is not decided. Do not use GitHub Actions for YouTube captions (see above).
- Name not chosen yet.

## Next step (updated Nov 28, 2026)
- July to September 2025 is done (11 meetings, plus the cancelled Jul 21 and Sep 2 Committees of the Whole).
- April to June 2025 is done (13 meetings).
- January to March 2025 is done (14 meetings, including the Mar 8 retreat with no video and the Mar 31 Special Business Meeting). All of 2025 is now done.
- October to December 2024 is done (12 meetings plus the cancelled Dec 16 CoW), Nov 29, 2026.
- July to September 2024 is done (12 meetings), Nov 30, 2026.
- April to June 2024 is done (11 meetings; no Committee of the Whole on May 20), Nov 30, 2026.
- January to March 2024 is done (13 meetings, including the Feb 17 retreat with no video), Nov 30, 2026. All of 2024 is now done.
- Next backlog batch: October to December 2023. 2023 folders go in `kalamazoo-city/city-commission/2023/` (new year folder; check that build_checklist.py and check_site.py pick it up). Then keep going back about three months at a time toward Jan 2020. For approval dates: the Nov 12, 2024 consent item G21 approved the Dec 4, Dec 11 and Dec 18, 2023 minutes (copies in that packet, pages 354-391, which also hold the Jan 2, 2024 minutes; compare them with the posted copies word by word). Search the late 2023 and 2024 agendas (plainText=true) for other approvals. Also check whether the §2-237 pension ordinance was offered for first reading in December 2023: the Jan 2, 2024 minutes say "first reading", but on video it was adopted (Kaleb confirmed on Nov 30, 2026). If December 2023 has the first reading, update the Jan 2 H1 row (info.txt, agenda-items.csv, audit.csv) to say the minutes are wrong, not out of date; Kaleb wants it flagged as possible until then.
- The September 2026 meetings are not the focus right now; leave them until Kaleb asks.

## Decided after the flag recheck (Nov 28, 2026)
- "Filed with the papers" but not in the packet or on CivicClerk: always a `Possible staff record issue` (category "Not posted"), never confirmed, because it may mean the Clerk's paper file. Add: This is only possible: "filed with the papers" may mean the Clerk's paper file, so it is not clear it was meant to be posted online. (All 45 earlier rows were changed on Nov 28, 2026.)
- An anonymous speaker who says a name on video: keep "Anonymous speaker" as the minutes give it, and put the name in `time_note` as `Name heard on video: "NAME" (captions, not confirmed)`. Do not add it to `name-variants.csv`. Log it as a possible "Minutes and video differ" issue. Only two so far (Jan 26, 2026 third speaker; Sep 15, 2025 13th speaker), after a caption scan of every anonymous row.

## Learned in the Jan to Mar 2025 batch (Nov 28, 2026)
- Captions on early 2025 videos have almost no punctuation. `clean_transcript.py` now falls back to one timestamp per caption line when fewer than 5% of lines have punctuation. Say so in info.txt.
- The download job's push can clash with transcript commits made at the same time ("cannot lock ref"). Rerun it with `gh run rerun ID -R kalebwolfgang/Kalamazoo-Local-Meetings`.
- Some YouTube entries are not meetings: a "standby for test stream" video (Mar 31, 2025) and a 3-minute video titled "January 6, 2024 Committee of the Whole" that holds the start of the Nov 12, 2024 Business Meeting. Check the content before using a video, and note unused ones in info.txt.
- YouTube titles for Jan 6, 2025 say 2024. Logged as "Video title mistake" in audit.csv (Kaleb approved this category on Nov 28, 2026).
- No video found for a meeting: flag it as a possible staff record issue ("Video not posted"), since the record does not show whether it was recorded (Kaleb, Nov 28, 2026).
- Kaleb (Nov 28, 2026): include every public comment in full in the topic tags, even very personal remarks. What the public site lets people search is decided later.
- Kaleb (Nov 28, 2026): when the minutes give only a first name, or the captions give a different name, add the other names to `rosters/name-variants.csv` (kind "captions only" for names heard only in captions) so a search for the full name still finds the row. Mark them not confirmed.
- Before locking in record issue notes, recheck each one against the page images (OCR the image, not only the text layer) and look for a plain reading that would make it not a mistake (Kaleb asked for this on Nov 28, 2026).
- A meeting with no video (Mar 8, 2025 retreat): no transcript.txt, info.txt says "Video: none found ...", and `check_site.py` accepts that. `finish_tables.py` needs a transcript, so run it with a temporary empty one and delete it after.
- Early 2025 minutes: the Jan 6, 2025 minutes are the only final (non-DRAFT) copies in this batch; they are numbered on from the CoW (Business starts at page 5). Several sets have "FEBUARY" in alternate page headers.
- Minutes with first names only ("Angela", "Tina", "Jesse", "Ian"): keep them as the minutes give them; note what the captions say, marked not confirmed.

## Learned in the Jul to Sep 2025 batch (Nov 28, 2026)
- Clipboard: putting the transcript in a textarea and calling focus()/select() from JavaScript did NOT copy (the paste held an old link). What works: make the textarea at CSS left 100, top 100 (300x100) plus a second empty test textarea at top 250; click the first one with the mouse (screenshot coordinates about 230,130), press ctrl+a, ctrl+c, click the test box (about 230,270), press ctrl+v, and check in JavaScript that the test box value equals the transcript before going to GitHub. Pause the video first; a click on the video starts it.
- Mid-2025 minutes are almost all posted only as DRAFTs even though the Commission approved them. Some carry the Clerk's signature but still say DRAFT; say which in the minutes.txt header.
- When the Commission approves minutes "with a correction", check that the posted copy has it. On Jul 7 and Sep 2, 2025 it does not; log it with the "Minutes not finalized" row.
- The July 7 and July 21, 2025 minutes are numbered from page 1; later 2025 minutes run on for the year (Aug 4 starts at 123). Not an issue: early 2025 minutes all start at page 1.
- Minutes approval for earlier 2025 meetings: the July 21, 2025 consent item G5 approved 13 sets of minutes back to January 27, 2025, and the July 7, 2025 item G8 approved May 12 to June 23, 2025. Use those when filling in approval dates for the next batch.
- The CivicClerk filter categoryName eq 'City Commission' also returns an Election Commission meeting (Aug 28, 2025). Skip it.
- Some packets include the same scanned slides as another meeting (Discover Kalamazoo indoor sports slides: Jul 7 pages 86-106 and Aug 4 pages 53-73). Compare page images before typing them in again, and say in corrections.txt where the typed pages were copied from.
- Committee of the Whole packets sometimes include the slides (Aug 4, Aug 18, Jul 7, 2025). Only log "Not posted" when the slides are really missing.

## Learned in the Apr to Jun 2025 batch (Nov 28, 2026)
- Clipboard copy in Chrome: put the two test textareas in the right sidebar (CSS left 950, top 300 and 450), click about (1100,350), ctrl+a, ctrl+c, click about (1100,500), ctrl+v, and wait a second between steps. Over the video player the clicks start the video instead. In the GitHub editor, wait about 4 seconds, check the page title, then click about (800,400) before ctrl+v.
- Two-video meetings (Apr 7 CoW and Business, Jun 23 Special): name the transcripts by video order, transcript.txt for the main one plus transcript-part1.txt or transcript-part2.txt for the other; clean the second one with clean_transcript.py by hand. Edit info.txt by hand to list both videos and both transcripts, and say which video the table times use. Items on the other video get a blank time and a note with that video's link and times. Say when part of the meeting is on neither video.
- Same attachments in several packets: Jun 16 CoW and Jun 23 Special; May 19 rezoning and Jun 2; Jun 2 Business proposals. Compare text or page images and copy typed pages with the page offset; say so in corrections.txt.
- The posted minutes can differ from the copy the Commission approved (Jun 16 CoW and Jun 23: "Sharlae" posted, "Charlae" in the approval packet). Compare each posted set with the later packet copy (scripts/mincmp2.py style word diff) and log any difference.
- April to June 2025 minutes are numbered from page 1 (like Jul 7 and Jul 21), so page numbering from 1 is normal for early 2025. Kaleb agreed on Nov 28, 2026 to drop the "possible" page-number flags for Jul 7 and Jul 21; they were removed.
- update_roster.py once moved Drew Duncan (a 2025 public speaker, later a commissioner) back to 2025-05-19. Pass only staff and commissioners, and check the diff after each run.
- A packet bookmark that points to pages that are not there (a missing download part) stops split_packet.py. Make a working copy without that bookmark (pypdf), split that, and say so in corrections.txt.
- The Apr 7, 2025 Business packet (G14) holds the minutes of the Jan 27, Feb 3, Mar 3 and Mar 17, 2025 Business Meetings and the Mar 31, 2025 Special Business Meeting; the Jul 21, 2025 packet (G5) holds many early 2025 minutes. Use them in the Jan to Mar 2025 batch.
- Handwritten sign-in sheets with private home addresses (Apr 21 Business H2, pages 505-506): headings typed in, names and addresses not typed in. Kaleb approved this and the other Apr to Jun judgment calls on Nov 28, 2026.
- info.txt now says where minutes.txt came from: "from the PDF's text layer" or "scanned original" (write_info.py reads the `# Source` line in minutes.txt).


## Learned in the Oct to Dec 2024 batch (Nov 29, 2026)
- Business minutes for Oct 7 to Dec 2, 2024 are only "Action Minutes": a signed summary of motions and votes, with no public comment, staff list, document number or approval date. No City Commission agenda from Oct 7, 2024 to Nov 23, 2026 (113 agendas, checked with plainText=true) approves them, so each is a confirmed "Minutes not finalized" row. Public comment names and residency come from the video, as for meetings with no minutes. Dec 16, 2024 has full minutes (CC-2024-50, approved Mar 3, 2025).
- Committee of the Whole minutes for 2024 were never posted (most 2024 CoWs on CivicClerk have none); each is a confirmed "Minutes not posted or approved" row.
- The text layer of the action minutes drops the Clerk's signature: always look at the page image before calling minutes unsigned. `/home/claude/w/bin` scripts are scratch only; the action minutes were turned into minutes.txt with a small reflow script (inline headings in capitals, page 1 has no printed number).
- Videos: Oct 7, 2024 CoW is titled "Regular Business Meeting" (Video title mistake). Nov 12, 2024: use the "(rebroadcast)" videos; the 11-hour live entry has no captions. Dec 9, 2024: two live videos with a 6-minute gap, plus a rebroadcast covering the start and the gap; transcript.txt is the rebroadcast and transcript-part2.txt the second live video. Dec 2, 2024 Business video starts mid roll call.
- clean_transcript.py: its "no punctuation" fallback used to count decimal points ($23.5) as punctuation, so the Dec 9, 2024 budget transcript came out as 2 giant paragraphs (a scratch copy was used, noted in its info.txt). Fixed in the tool on Nov 29, 2026 (Kaleb's OK).
- finish_tables.py places each quote at its first match in the transcript (no time hint), so short quotes can land in another speaker's turn. `tools/check_turns.py` (added Nov 29, 2026, Kaleb's OK) catches this; the whole archive passed it on Nov 29, 2026.
- Speakers with no minutes but a name in later minutes use the minutes spelling, with the caption spelling in time_note (Tobi Hanna-Davies, Shona Espinoza, Charles Hannah, Gwendolyn Hooker, Jeff Messer, K, Alfonso Harris, Chase Platte). Chase Platte (Dec 16, 2024 minutes) appears in captions as Patty, Platty, PTY, clatty.
- Nov 12, 2024: the Commission voted 6-1 to end the public's option to remove consent items and to raise public comment to four minutes (logged as "Added").
- update_roster.py with a JSON row for someone already in the roster adds a duplicate. Pass existing people in the names list instead.

## Learned in the Jul to Sep 2024 batch (Nov 30, 2026)
- Minutes: Jul 1, 2024 Business has full minutes (CC-2024-27) posted only as a signed DRAFT; Jul 15 to Sep 16 Business have only action minutes (Sep ones published 2024-12-16), none ever approved. Aug 12 CoW has DRAFT minutes; the other 2024 CoWs in this batch have none. Before Oct 7, 2024 the public could still move consent items (Sep 16: nine items moved at a member of the public's request).
- Action minutes can disagree with the video on votes (Sep 16 H2: minutes say 6-0, Hoffman votes no on video). Keep the minutes' vote in the table and log a possible "Minutes and video differ" row; Kaleb watches the clip, and once he confirms it becomes a confirmed "Minutes mistake" row that says he checked it (done for Sep 16 H2 on Nov 30, 2026).
- Aug 12, 2024 CoW video has no captions: transcript.txt holds only the header and a line saying so (check_site.py needs the file when there is a video).
- Spellings from later minutes for 2024 speakers and staff: Ray Sweany, Zachary Lassiter, Mattie Jordan-Woods, Beth van den Hombergh (Planning Commission draft minutes in the Aug 19 and Sep 3 packets), Jane Ghosh (Discover Kalamazoo), Sarah Van Hyfte (Assistant City Attorney).
- Write notes without he or she for anyone (speakers, commissioners, staff): use the name or role again.

## Learned in the Apr to Jun 2024 batch (Nov 30, 2026)
- Business minutes Apr 1 to Jun 3, 2024 are action minutes, never approved (Apr 1 is a scan signed by Deputy Clerk Shelby Moss; the rest have a text layer signed by Scott A. Borling). Jun 17 has full minutes (CC-2024-24 and CC-2024-25), approved Jul 15, 2024 (G9) but posted only as signed DRAFTs. The CoWs of Apr 1, Apr 15, May 13 and Jun 3 have no minutes. For a scanned set, do not write "text layer" in the minutes.txt `# Source` line: write_info.py keys on those words.
- The Jul 15, 2024 packet copy of the Jun 17 Business minutes is a later version than the posted copy (an extra document 2024-25-05, so later numbers are one higher, and wording changes). The posted copy and its numbers are used, and the difference is logged. Always compare posted minutes with the approval-packet copy word by word.
- The Apr 15, 2024 CoW video (and its KZOOTV copy) starts partway through public comment; speakers before that are only in the minutes (none posted), so the table starts where the video does.
- Packets can repeat whole attachments from a later meeting (Jun 3 H3 = Jul 1 H4, pages 86-131 vs 112-155). Compare page text with the page numbers stripped and copy the typed pages and map summaries across, changing the page numbers.
- Check that lengths and totals in resolution titles add up (Jun 3 G9 said 4,192 feet, the G7 total; its own streets add to 2,950).
- update_roster.py can move staff first_seen back (Steve Vicenzi was CFO by Jun 3, 2024). name-pairs-checked.csv uses CRLF: append with \r\n and do not run sed over it.

## Learned in the Jan to Mar 2024 batch (Nov 30, 2026)
- Minutes: Jan 2 (both) are full minutes posted as unsigned DRAFTs, approved Nov 12, 2024 (G21). Jan 22 to Mar 18 Business are action minutes, never approved (Jan 22 is a scan). The Feb 17 retreat has full DRAFT minutes (CC-2024-07), never approved. No CoW from Jan 22 to Mar 18 has minutes.
- Feb 17, 2024 retreat: no video on the City or Public Media Network channels (PMN's YouTube does not go back that far). With public speakers but no video, topic rows have a blank quote and time and a note saying the topic comes from the minutes; finish_tables.py needs a quote, so run it with a temporary one-line transcript and a placeholder quote, then blank the quote, time and link columns.
- Feb 19, 2024 Business video has no captions and the action minutes have no public comment, so its public comment files have headers only.
- Clipboard: one paste committed unrelated text from Kaleb's Mac clipboard to raw-inputs. Before committing a GitHub paste, read the editor content with `document.querySelector('.cm-content').cmTile.view.state.doc` and check its length and line count.
- Packets repeat attachments across meetings when items are postponed or come back (Feb 5 G19/G20 = Feb 19 G8/G7; Feb 19 H1/H2 = Mar 4 F1/F2; Mar 4 G8 = Mar 18 G19). Compare scanned pages as images too, and copy typed pages and map summaries with the page numbers changed (including the "Page N of M" footer).
- When the video shows a Commissioner reading packet text that the posted packet does not have, and the packet was published on the meeting day, log a possible "Packet posting date" issue (Mar 18, 2024 G5).
- A speaker's home street address said on video is not recorded; say only that an address in the city was given.
- Mar 18, 2024 CoW speaker "Doug Lesto" and Apr 15, 2024 "Doug Lisso" are grouped in name-variants.csv (captions only); Kaleb confirmed on Nov 30, 2026 from both clips that they are the same person (spelling still unconfirmed). Westwood is treated as a city neighborhood, as in the Apr 15 row.
