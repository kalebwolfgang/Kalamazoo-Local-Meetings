# Building blocks

Tables that pull the facts out of the meeting records, one row per thing, so a question can be answered by filtering a table instead of reading transcripts and packets. The plan behind them is in [data-plan.md](../data-plan.md). Column meanings are in [columns.csv](../columns.csv).

Every file is built by `tools/build_blocks.py` (run it from the repo root). Each fact is written in one place only: the outcome, vote, video times and packet pages of an agenda item stay in that meeting's `agenda-items.csv`, and these tables point to it by folder and item number.

| File | One row per | Status (Dec 11, 2026) |
|---|---|---|
| money.csv | grant, donation, loan or similar money record | City Commission 2026, filled from agenda titles; the two U.S. Department of Justice awards read from the packet for their conditions |
| grant-conditions.csv | numbered condition in a grant award | the two U.S. Department of Justice awards of 2026 (91 conditions) |
| appearances.csv | meeting item where a record came up | matches money.csv |
| matters.csv | grant, project or issue followed across meetings | 4 matters |
| organizations.csv | funder, vendor, agency or partner | 22 organizations |
| dates.csv | deadline or key date | 2 dates |
| rules.csv | ordinance, resolution, zoning change or policy | set up, not filled |
| places.csv | address or parcel | set up, not filled |

Votes and people already have their own tables: each meeting's `votes.csv` and `attendance.csv`, and the files in `rosters/`.

IDs: government code, kind, year first seen, number (for example `KZO-MONEY-2026-024`). KZO is the City of Kalamazoo.

Em dashes in copied text are written as " - " (no em dashes in any file).

The `checked` column of money.csv says how far each row has been read. "title only" rows come from the agenda title; funder, program, match and conditions still need the packet.
