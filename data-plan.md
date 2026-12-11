# Data plan: how the archive should be organized for AI search

Started December 11, 2026 (Kaleb, in a planning conversation). Nothing here is built yet. This file records what Kaleb decided and what is still open, so the structure can be built the same way for every government. Update it as decisions are made.

## Why

- The archive already holds transcripts, agendas, minutes and full packet text. With years of data across many governments, an AI reading raw text will miss things, misread context or misrepresent them.
- So the plan is: list what the database must be able to answer, then work backward to the fields that answer it. The AI should look facts up in fields, not hunt through transcripts.
- The main users are expected to be government officials (finding what they already did, and what nearby governments did) and residents doing research. It is a low-cost nonprofit tool, not a product.
- For now there is no built-in AI search. People give the archive's link to their own AI with their question. A built-in feature waits until there is funding.

## Rules Kaleb set (December 11, 2026)

1. **Questions first, structure second.** Every field exists because a question needs it.
2. **Cover as much as possible, not only today's questions.** Other people care about things Kaleb does not, and topics change (the ICE grant conditions are today's issue; another condition will be next).
3. **Organize around what governments do, not around topics.** Topics change, actions do not. The building blocks below are the same for every government and every year.
4. **No repeated facts.** Each fact is written once, in one place. Other tables point to it by its ID. Example: a grant is one row in a grants table. The agenda item links to that grant's ID; public comment rows link to the agenda item; a budget line links to the grant's ID. The grant's amount and conditions are not copied into the budget or public comment tables.
5. **One consistent pattern** for every building block (see "The pattern"). Kaleb cares more that it is consistent than that it is perfect.
6. **Itemize, categorize and log. Do not summarize.** Objective facts with sources, no AI-picked highlights.

## The building blocks

Almost every agenda item breaks down into these. Each becomes its own table.

| Block | What it covers | Examples of fields |
|---|---|---|
| Money | grants, contracts, purchases, budget amendments, loans | type, amount, funder or vendor, program, term, match required, conditions |
| Rules | ordinances, resolutions, zoning changes, policies | number, readings, effective date, what it amends or repeals |
| Votes | every motion and how each member voted | already in votes.csv |
| People | officials, staff, appointees | already in rosters/ |
| Places | addresses, parcels, neighborhoods, streets | address, parcel number, zoning district |
| Organizations | vendors, funders, partner agencies, developers | one name per organization, with spelling variants |
| Dates and deadlines | hearings, effective dates, acceptance deadlines, expirations | date, kind, what it belongs to |
| Matters (trackers) | one project, grant, ordinance or issue followed across meetings | first seen, latest status, every meeting that touched it |

Public comment and commissioner comments stay as they are (one row per speaker and one row per topic), and link to agenda items or matters by ID instead of repeating their details.

## The pattern (same for every table)

- One row per thing, with a stable ID (format to decide, for example `KZO-GRANT-2026-014`).
- The same column names in every government's files, so comparing Kalamazoo, Portage and Oshtemo is a filter.
- Every row carries its sources: meeting folder, packet file and packet pages, minutes page, video link.
- Lists (grant conditions, contract terms, deadlines) get one row per entry in their own table, linked by ID, never packed into a notes column.
- Topic tags stay a separate layer that can be redone when categories split (for example housing into three topics), without touching the facts.
- A short index (`llms.txt`) tells an AI which table answers which kind of question.

## Questions the database must answer

Kaleb approved every question below on December 11, 2026. Add new ones as they come up.

Kinds of questions: history ("has the city done this before?"), comparison ("how did Portage handle it?"), tracking ("where is this housing project?"), patterns ("is this routine, changed or new?"), people ("how has this commissioner voted on similar things?").

### Grants
1. Which grants did the city accept this year, from which agencies, and for how much?
2. Which grants came with conditions about immigration, policing or data sharing?
3. Has the city ever turned down a grant, and why?
4. How much grant money went to the police department compared with housing over five years?
5. Which grants need the city to put in matching funds?
6. How many times has the City of Kalamazoo accepted a grant with conditions like the November 2026 Department of Justice immigration conditions, and which other governments accepted similar ones?
7. Which grants have conditions that live somewhere else (incorporated by reference), so the packet does not show them?

### Money beyond grants (approved December 11, 2026)
8. How much has the city paid a given vendor over the years, across every contract?
9. Which contracts were awarded without competitive bidding (sole source, cooperative purchasing)?
10. Which contracts went over their original amount through change orders or amendments?
11. How did a department's budget change from year to year?
12. What did the city spend on outside consultants or lawyers?
13. Which purchases were approved on the consent agenda without discussion?
14. How do fees and rates (water, parking and so on) compare with Portage and Oshtemo?
15. When do major contracts expire or come up for renewal?

The other blocks (rules, places, organizations, dates and deadlines, people, votes) get their own question lists next, aiming for about 10 to 15 questions each.

### Officials and staff
16. "I know we did this before, where is it?" Find the exact meeting, item, packet pages and video moment.
17. Who else (which nearby government) has already done this, and how did their vote go?

### Tracking and patterns
18. Where is each housing project now, when was it first mentioned, and which meetings discussed it?
19. Is this item routine (same as every year), changed (for example a bigger rate increase than usual), or new?
20. How has each commissioner voted on similar items?

## How questions are used (December 11, 2026)

The question list will never be complete. It is a test set, not the blueprint: the building blocks are the blueprint, and the questions check that they hold up. When someone asks something the tables cannot answer well, it becomes a new question and maybe a new field. The full packet and transcript text stays in the archive, so a new field can always be pulled out of old records later.

## Order of work for every government (Kaleb, December 11, 2026)

- **Backlog floor: January 2020** for every government (Kaleb, later on December 11, 2026). Older years add little for most users, the records before 2020 are thin, and governments' online records improved from 2020 on. Anything before 2020 is left as is; a specific year or board can be added later if it turns out to matter, and the routine, changed or new labels are then rerun.
- **Not only the main council.** For every government the archive adds the main council or board and its relevant important boards too: at least the Planning Commission, the Brownfield Redevelopment Authority and the Zoning Board of Appeals (they hold the development and housing detail), plus others that matter for a given government. Each deep dive in `research/` lists the boards and what each publishes.
- **Oldest first** (from January 2020). For each government, find the oldest point where its records are consistent and start there, adding year by year toward today. Reason: "routine, changed or new" only means something when each meeting is checked against what came before it.
- **Consistent** means the same for every government: agendas, packets and minutes are all available. Video is a bonus where it exists, since older meetings often have none.
- **Every new meeting is checked against the log so far** (is this item routine, changed or new).
- **The first year has no history**, so its items are labeled "not enough history yet", not "new".
- **Years already logged out of order** (City of Kalamazoo 2023 to 2026) are kept; the routine, changed or new labels are a separate layer and are rerun once the older years are in.
- **One video for two meetings** (Kalamazoo County streams its Committee of the Whole and Board meeting as one live stream with a break): each meeting stays its own record, both point to the same video, each with its own start and end time. Find the split from the call to order and adjournment lines in the captions and the gap in timestamps.
- Research step (first pass done December 11, 2026): `governments.csv` lists all 25 general-purpose governments in Kalamazoo County (the County, 4 cities, 5 villages, 15 townships, 5 of them charter townships) and what each one publishes: agendas, packets, minutes, video, where, the oldest records seen, and whether a transcript is possible. "not checked yet" cells still need a look.
- What the law requires (Michigan Open Meetings Act, MCL 15.269): minutes must be kept for every meeting, with proposed minutes available for public inspection within 8 business days and approved minutes within 5 business days of approval. The act does not require minutes to be posted online, and it does not require agendas, packets or video. So the "consistent" set differs by government; many small townships post only minutes.
- Public Media Network records the City of Kalamazoo, Kalamazoo County, Comstock, Kalamazoo and Oshtemo Charter Townships, the Road Commission and Kalamazoo Public Schools (and at least one Galesburg meeting). Recent meetings are on its TelVue player; older full meetings are on archive.org (Oshtemo back to December 2018, County to 2020). The one older full meeting checked had no caption file, while newer highlight clips do.

## Sources and transcripts (Kaleb, December 11, 2026)

- **What matters most:** 1. agenda packets (the most important records), 2. video transcripts, 3. minutes (the official record of what was decided, a backstop where there is no video, and a check on votes).
- **Transcripts no longer have to come from YouTube.** Other governments use other video platforms, so any way of getting a transcript is fine.
- **Budget: $0.** Plan: free, open-source speech-to-text (Whisper, or the faster `faster-whisper`), run by a GitHub Actions job on GitHub's servers that downloads the audio (for example from archive.org) and saves the transcript to the repo. Nothing runs on Kaleb's computer and nothing is paid. Free public-repo runners are slow and each job is limited to about 6 hours, so thousands of meetings will take weeks to months in the background.
- **Test first:** transcribe one older County meeting from archive.org and compare it with YouTube captions of a similar meeting before scaling up. Name cleanup is still needed either way.
- **Set up December 11, 2026:** the `transcripts` branch holds the job (`.github/workflows/transcribe.yml`, `.github/scripts/transcribe.py`) and `transcribe-requests.csv`. Pushing a new row starts it; output goes to `transcripts/ITEM/` on that branch (one line per segment with its time, plus VTT and JSON). First test: Kalamazoo County Board of Commissioners, May 16, 2023 (archive.org PMN2023_05_16_kcounty_board, 1 hour 55 minutes), chosen because the County's YouTube has the same meeting with automatic captions to compare against. **Result:** done in 10 minutes 35 seconds for 1 hour 55 minutes of audio (about 11 times faster than real time, $0); words match YouTube's captions closely, with punctuation added and fewer fillers; names are still misspelled in both; the quiet opening was worse. Details in the `transcripts` branch README.
- **Order (Kaleb):** finish knowing what exists, government by government (deep dives in `research/`, starting with Kalamazoo County, then the other 23 in the order of `governments.csv` priority), then build the data.

## Fields this calls for (first list)

- **Grants:** funder, program, award number, amount, match amount, department, application date, acceptance meeting and vote, signer (Commission or City Manager), conditions (one row each, in their own words, with packet pages), `terms_by_reference` (yes or no, with where the terms live), status (applied, accepted, declined, rescinded).
- **Contracts and purchases:** vendor, amount, term, method (bid, sole source, cooperative purchasing), department, related grant ID.
- **Rules:** number, first and second reading meetings, vote, effective date, sections amended.
- **Matters:** ID, kind, title, first seen, latest status, every linked item.

## Built so far

- December 11, 2026: the `blocks/` folder and `tools/build_blocks.py`. Money (24 records from the 2026 City Commission, from agenda titles), grant conditions (all 91 numbered conditions of the two 2026 U.S. Department of Justice awards), appearances, matters, organizations and dates are started; rules and places are set up with headers only. Votes and people stay in the tables that already hold them. See `blocks/README.md`.
- Found while building: the 2025 COPS Hiring Program award ($1,250,000) was on the March 2 and April 6, 2026 agendas and removed both times at City Manager Hankins's request (on April 6 Hankins said this means not accepting the grant at this time). Its award package includes Condition 2, "Compliance with 8 U.S.C. § 1373" (immigration status information sharing with DHS; March 2, 2026 packet page 62). So the city has met these conditions twice in 2026: one award not taken, one accepted.
- Next: read each 2026 grant's packet one meeting date at a time (funder, program, match, conditions, terms by reference), then contracts and purchases, then 2025 and earlier.

## What the November 2026 grant check showed (December 11, 2026)

- The $490,000 Department of Justice patrol vehicle grant is fully logged: Conditions 51 and 52 are in the full packet text (November 16, 2026 packet pages 63 to 64; November 23, 2026 packet pages 26 to 27), with both meetings' votes and video times. But the conditions are not a field, so question 6 needs a full-text search. This is the gap the grants table fixes.
- On November 23, 2026 (transcript 0:27:18) the City Attorney said the city accepted three U.S. Department of Transportation grants in 2025 under similar conditions. She did not name them, and no 2025 packet in the archive contains that condition language. Possible matches: the Safe Routes to School grant and the PROTECT grant subrecipient agreement (both October 20, 2025). Likely reasons the terms are missing: terms incorporated by reference, a final award signed after the Commission vote, or terms held in MDOT's pass-through agreement.
- The August 4, 2025 Business Meeting agenda report for the Miller Canfield legal contract (G2) says new immigration requirements "have been included as part of all federal grant programs."

## Decisions (Kaleb approved every suggestion, December 11, 2026)

Kaleb said yes to every question, building block and field above, and asked not to be asked about each one. These were the open questions; each is now settled as below (judgment calls, labeled so they can be changed later).

- **ID format:** government, kind, year, number. Example: `KZO-GRANT-2026-014` (City of Kalamazoo). Other governments get their own short code when they are added (for example Portage, Oshtemo, Kalamazoo County).
- **Order:** build the grants table first, since it answers the live question. Start with 2026, then work backward through 2025, 2024 and 2023. Then contracts and purchases, then rules, then matters. Each new meeting gets these tables filled as it is processed.
- **The three 2025 transportation grants:** worth asking the City Attorney's office which grants were meant, or filing a records request for the full award documents. This is for Kaleb to send; nothing has been sent.
