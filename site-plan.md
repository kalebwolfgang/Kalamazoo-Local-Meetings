# Site Plan

> **First draft (December 12, 2026).** This plan will change as the site gets built. Nothing here is built yet.

The site is a tool for ISAAC and Kalamazoo residents to follow local government on the issues ISAAC works on. It only shows what is in this archive. Anything AI-written is labeled as AI, every entry links to its source, and the site never says whether something is good or bad.

## What is not in the plan

- **Per-meeting summaries are dropped** (Kaleb, December 12, 2026). Writing one for every meeting is too much work. The topic tabs carry the weight instead, with short summaries only for the items that matter to each topic.

## Part 1: Meeting index

A plain, consistent list of every meeting, like the earlier site (`kalebwolfgang/kalamazoo-local-government`).

- One row per meeting: government, board, date, meeting type.
- Links for each: agenda, packet, minutes, video, and the meeting's folder in this archive.
- The same layout for every government and board.

## Part 2: Topic tabs

One tab per issue. Each tab is a dated history of everything related to that issue, newest first, so anyone can see what happened and when.

Each entry has:
- The date, government and meeting (for example, "November 12, 2024, City Commission Business Meeting").
- A short summary of that item only, labeled as AI-written.
- Links to the agenda item, the exact video moment, and the packet pages.

### Housing projects

- One card per housing development, from its first mention to its latest status.
- Every mention and update of that project listed under it (Planning Commission site plans, rezonings, Brownfield plans, tax breaks, loans, votes, public comment).
- Housing projects can show up years before they are built, so the history matters.
- Focus on major new developments, not small ones like a single duplex.

### Anti-racism

- Every item the screener flags under the rules in `screener/anti-racism-rulebook.md`, with full flags and soft flags marked.

### Gun violence prevention

- Every item the screener flags under the rules in `screener/gun-violence-rulebook.md`, with full flags and soft flags marked.

More topic tabs can be added later, each with its own rulebook in `screener/`.

## Part 3: Upcoming tab

A tool that keeps checking CivicClerk and the relevant city web pages for new agendas and packets, runs the screener rules on them, and flags what might be relevant before the meeting happens.

- Example flag: "This might be relevant to anti-racism. The meeting is in 2 days."
- Some items show up with very little notice (for example, the ICE-related grant posted the Friday before a Monday meeting), so the checks need to run often.
- Each flag links to the agenda item and packet pages, and moves to the topic tab history once the meeting happens.
- Flags stay neutral: they say what is coming, not what to do about it.

## Open questions

- How often the upcoming checks should run, and how to do it for $0.
- Where the site is hosted.
- Which governments and boards the upcoming tab watches first.
- Whether flags also go out as a weekly email or digest.
- The site's name.
