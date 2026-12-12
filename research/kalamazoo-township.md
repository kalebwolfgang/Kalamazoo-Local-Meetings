# Kalamazoo Charter Township: what is published (deep dive, December 11, 2026; redone twice the same day)

Checked December 11, 2026 on ktwp.org (a ProudCity WordPress site), its media library, Public Media Network's archive.org uploads and PMN's YouTube channels. The second pass read the meeting list pages, one meeting page per year and a few packets, slowly, after a first pass sent too many requests at once and was blocked for a while. Nothing here has been added to the archive yet.

## How the site works

- Each board has a meeting list page (Board of Trustees, Planning Commission, Zoning Board of Appeals, Board of Review, Election Commission, Climate Committee), grouped by year from 2018, with "Agenda", "Packet" and sometimes "Minutes" labels that link to tabs on each meeting's own page. The files themselves are stored at storage.googleapis.com/proudcity/kalamazoomi/.
- The 2018 to 2021 meeting pages were all posted in October 2021, when the site moved to ProudCity.
- The site's media library can be searched (it has 36 files with "minutes" in the name).

## Board of Trustees

Meeting list rows by year (regular meetings, work sessions, special meetings and retreats) and what the list links:

| Year | Rows | Cancelled | Agenda | Packet | Minutes |
|---|---|---|---|---|---|
| 2018 | 24 | 0 | 24 | 0 | 0 |
| 2019 | 23 | 0 | 23 | 0 | 0 |
| 2020 | 24 | 0 | 24 | 0 | 0 |
| 2021 | 24 | 0 | 24 | 1 | 0 |
| 2022 | 39 | 4 | 38 | 27 | 0 |
| 2023 | 41 | 3 | 39 | 32 | 0 |
| 2024 | 38 | 2 | 36 | 22 | 0 |
| 2025 | 51 | 1 | 48 | 1 | 0 |
| 2026 | 55 | 7 | 47 | 3 | 0 |

What one regular meeting page per year actually holds:

| Meeting | Files |
|---|---|
| Jan 8, 2018; Jan 14, 2019; Jan 13, 2020; Jan 11, 2021 | one "Binder" PDF each (the whole packet, under the Agenda tab) |
| Jan 10, 2022 | agenda PDF and board packet PDF |
| Jan 9, 2023; Jan 8, 2024 | agenda (Word file) and packet PDF |
| Jun 23, 2025 | packet PDF only |
| Mar 23, 2026 | agenda (Word file) and packet PDF |

So "Agenda" in the list often means a full packet (the 2018 to 2021 binders, and the 2025 pages).

**Minutes (searched again December 11, 2026, without asking the township):**

- No Board of Trustees minutes are posted as their own files on ktwp.org (none in the media library; the site's "meeting minutes" document page holds only a template "Example PDF").
- **They are inside the next meeting's packet**, under the consent agenda's approval of minutes. One June packet per year was read:

| Packet | Minutes included |
|---|---|
| June 8, 2020 (binder) | May 26, 2020 regular meeting (scanned, with text recognition errors) |
| June 14, 2021 (combined packet) | none: the May 24, 2021 minutes are listed for approval but not included |
| June 12, 2023 | April 3 special, April 10 work session, April 10 regular, May 22 regular (typed) |
| June 10, 2024 | May 3 special, May 13 work session, May 13 regular, May 15 special |
| June 23, 2025 | June 9 work session and June 9 regular (typed; signature lines blank) |
| March 23, 2026 | March 9 work session, March 9 regular, March 16 special (typed; prepared by Superintendent Tracie Moored or Clerk Lisa S. Mackie, attested by Supervisor David Combs) |
| January 8, 2024 | none (no approval of minutes on that agenda) |

  So most Board minutes from 2020 on can be collected from the packets, one meeting later. Gaps: 2021 packets may leave them out (one checked), and minutes approved at a meeting with no posted packet are missing.
- **The old township website (before October 2021)** posted Board minutes at ktwp.org/Portals/16/Board Minutes/YEAR/. The Wayback Machine lists 44 of those files for 2020 (regular meetings, work sessions and special meetings, captured in 2021 and 2024), for example April 13, 2020 and its work session, August 10 and 24, December 14. They were not opened yet: the Wayback Machine started refusing requests during the search. No other years of that folder showed up in the search.
- The same old site also had ZBA minutes in a "Brownfield" folder (January 15 and June 17, 2020).

## Full minutes check (December 11, 2026, third pass)

Every meeting page from 2020 on was read (460 pages, slowly, with no errors), and every PDF on them (359 files) was opened by a GitHub job on the `research-jobs` branch, which looked for pages that start a set of minutes (board name, date, present/absent and motion wording). Hits dated on or after the packet's own meeting were left out unless the file itself is a minutes file, and when a board met twice on one date (work session and regular meeting) the minutes were matched by kind. The meeting-by-meeting result is `research/kalamazoo-township-meetings.csv` (one row per meeting: date, files on the page, where its minutes were found, and the file links).

Meetings held (not cancelled) / meetings with files posted / meetings whose minutes were found online:

| Year | Board of Trustees | Planning Commission | ZBA |
|---|---|---|---|
| 2020 | 24 / 24 / 23 | 12 / 12 / 10 | 7 / 7 / 5 |
| 2021 | 24 / 24 / 17 | 15 / 14 / 5 | 4 / 2 / 0 |
| 2022 | 32 / 31 / 18 | 9 / 8 / 4 | 5 / 2 / 2 |
| 2023 | 37 / 37 / 25 | 13 / 10 / 10 | 9 / 9 / 9 |
| 2024 | 35 / 33 / 14 | 10 / 7 / 7 | 11 / 6 / 3 |
| 2025 | 50 / 44 / 29 | 11 / 11 / 6 | 1 / 1 / 0 |
| 2026 | 48 / 44 / 30 | 11 / 8 / 2 | 6 / 0 / 0 |

Board of Trustees counts include work sessions and special meetings. In all: 432 dated meeting rows, 58 cancelled, minutes found for 219 and not found for 155. Only 12 of the 219 come from a file posted as minutes; the rest are inside a later packet.

What this corrects: the second pass said Planning Commission minutes after 2021 were not online. That was wrong. Most Planning Commission packets from 2022 on carry the last meeting's minutes on page 2; the August 7, 2025 packet, the one read in the second pass, is one of the few that does not.

Limits of this check:
- 42 of the 359 PDFs are mostly scanned pages with no text (Board 2024: 12, Board 2022: 5, Planning Commission 2026: 5, the rest 1 to 3 each). Minutes inside them cannot be seen by the job, so some "not found" meetings may still have minutes there. Reading those pages needs text recognition (OCR).
- Minutes approved at a meeting that has no packet posted are missing (2026 ZBA: no files at all).
- A minutes start with an unusual heading may be missed, and a heading with a misread date may be matched to the wrong meeting. Spot checks of 8 matches were all right.

## Planning Commission

| Year | Rows | Cancelled | Agenda | Packet | Minutes |
|---|---|---|---|---|---|
| 2018 | 14 | 1 | 14 | 0 | 12 |
| 2019 | 13 | 1 | 13 | 0 | 10 |
| 2020 | 13 | 1 | 13 | 0 | 12 |
| 2021 | 15 | 0 | 15 | 0 | 6 |
| 2022 | 14 | 4 | 10 | 5 | 0 |
| 2023 | 12 | 0 | 3 | 8 | 0 |
| 2024 | 12 | 2 | 2 | 6 | 0 |
| 2025 | 13 | 2 | 11 | 2 | 0 |
| 2026 | 14 | 3 | 10 | 2 | 0 |

- Minutes are posted as their own files for 2018 to mid 2021. From 2022 on they are inside the next packet, usually on page 2 (see the full check above). The table above counts only what the meeting list labels.

## Zoning Board of Appeals

| Year | Rows | Cancelled | Agenda | Packet | Minutes |
|---|---|---|---|---|---|
| 2018 | 11 | 6 | 11 | 0 | 4 |
| 2019 | 11 | 4 | 11 | 0 | 6 |
| 2020 | 11 | 4 | 11 | 0 | 6 |
| 2021 | 7 | 3 | 6 | 0 | 0 |
| 2022 | 11 | 4 | 9 | 0 | 0 |
| 2023 | 12 | 3 | 6 | 7 | 0 |
| 2024 | 12 | 1 | 6 | 1 | 1 |
| 2025 | 12 | 11 | 2 | 0 | 0 |
| 2026 | 12 | 6 | 2 | 1 | 0 |

- The ZBA meets rarely (many cancelled months). One later minutes file: April 17, 2023 (approved), posted May 2024.

## Other boards

- No Brownfield, DDA or Corridor Improvement Authority meeting pages were found (0 meetings with "brownfield"). The March 23, 2026 Board packet appoints members to a "Brownfield Authority", KATS and Fence Viewer, so a Brownfield Authority exists (whether the township's own or the County's was not checked); its records are not on ktwp.org.
- Board of Review, Election Commission and Climate Committee have meeting pages (not counted).

## Video

| Source | What | Dates | Transcript |
|---|---|---|---|
| Public Media Network on archive.org | about 190 Township Board recordings, roughly every regular meeting (2019: 17, 2020: 22, 2021: 25, 2022: 23, 2023: 24, 2024: 20, 2025: 17, 2026: 20; some duplicate uploads), plus highlight clips | December 10, 2018 on | captions only on some 2025 items; audio (MP3) on every item, so the Whisper job can transcribe them (tested on a County meeting: about 11 times faster than real time) |
| KZOOTV YouTube (PMN live channel) | 11 Kalamazoo Township streams | 2024 | YouTube automatic captions |
| Public Media Network YouTube (@publicmedianet) | 14 meetings in 2025, 23 in 2026 | 2025 on | YouTube automatic captions |

- Only the Board of Trustees is recorded; no Planning Commission or ZBA recordings were found.

## Starting point (January 2020 floor)

- Board of Trustees: a packet (or binder) for almost every meeting from 2020 on; minutes from the next meeting's packet (most years), plus 2020 minutes listed on the Wayback Machine from the old site. Video for every meeting from 2019 (archive.org), with YouTube captions from 2024.
- Planning Commission: agendas and minutes for 2020 and part of 2021; from 2022, packets that usually carry the last minutes (see the full check).
- ZBA: agendas and a few minutes for 2020; few meetings after.

## Still to check

- Open the 2020 Board minutes on the Wayback Machine once it accepts requests again, and look for other years of the old site's folders.
- Run text recognition on the 42 mostly scanned PDFs to look for hidden minutes.
- Who runs the "Brownfield Authority" the Board appoints to. No township Brownfield records were found online; Kalamazoo County's Brownfield Redevelopment Authority is on the County's CivicClerk portal (2026 on).
