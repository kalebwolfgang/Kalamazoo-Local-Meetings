# Paused work: December 2026 City Commission meetings (paused Dec 20, 2026)

Kaleb asked (Dec 20, 2026) to add the December 2026 meetings: Dec 7 (Committee of the Whole and Business Meeting, held), Dec 14 (cancelled), Dec 21 (not yet held when paused). Work stopped partway through the Dec 7 first pass. Nothing for December 2026 is on main yet.

This branch holds the scratch work (no PDFs). Copy `scratch/` back to `/home/claude/w/2026-12-07/` and `repo-changes/` over the repo to resume. The PDFs are on `raw-inputs` (`inputs/2026-12-07-business`, `inputs/2026-12-07-committee-of-the-whole`): copy them into each meeting's `raw/` again; for the Business packet join part1 and part2 (qpdf, then tools/merge_outline.py) into `raw/packet.pdf`.

## Dec 7 Committee of the Whole (scratch/cow)
- tables.py, notes.txt and audit.py are done and checked (1 speaker, 4 agenda items, no commissioner comments, no packet folder). Ready to install with finish_cc_meeting.sh (no minutes).

## Dec 7 Business Meeting (scratch/bus)
- Done: transcript, tables.py and pcdata.py (23 speakers; finish_tables.py and check_turns.py printed ok), roster update and vote override file (repo-changes/), packet split into out/packet with every scanned page checked against its image, typed pages, map summaries, H7 exhibits typed (pages 584-590), notes on picture pages, packet/corrections.txt written, needs-review.txt deleted, the six bad fee-table CSVs removed.
- Still to do:
  1. out/packet/index.csv was emptied by mistake. Rebuild it: run tools/split_packet.py on raw/packet.pdf into a temporary folder (not out/packet, so the typed pages are kept), take its index.csv, run tools/fix_agenda_row.py on it if needed, and blank the table_file column (no CSV tables are kept).
  2. Write audit.py from audit_notes.txt (each row with who made it and who approved it; see notes.txt for the confirmed and possible ones). Also log: Business H6/H7 slides and I1 handout not posted (possible "Not posted"); "Minutes not posted or approved" (confirmed); agenda G3 and G4 title slips; G21 "Comission" three times (page 100), page 159 footer printed over "Page 23 of 280", "Quiana Decker" (page 160, the roster has Qianna).
  3. Install both meetings (finish_cc_meeting.sh, cc_wrap.sh), add meeting-list.csv rows (Dec 7 CoW, Dec 7 Business, and a Dec 14, 2026 "Cancelled" row: CivicClerk event 2581, notice 5671 by City Clerk Scott Borling posted 12/8/2026 10:15 AM, "CANCELLED due to the lack of agenda items"; the Commission also voted 6-0 on Dec 7 to cancel it), civicclerk-files.csv, build_tables.py, check_site.py (0 problems), self-audit, commit, push.
  4. Check in with Kaleb (judgment calls: H8 Slaby "Now" read as no; H4 mover unclear; Dec 14 labeled Committee of the Whole; Eastern reading of CivicClerk times), then the second-pass audit.
- Keep the Dec 7 PDFs on raw-inputs (no minutes yet).

## Dec 21, 2026
- CoW event 2578 (agenda 5718, packet 5719), Business event 2565 (agenda 5724, packet 5725). Not held when paused; process after the video is posted.
