# Combined tables

Every meeting's tables joined into one file per table per year, so the archive can be searched or counted
without opening each meeting folder. Each row starts with `folder`, the meeting folder it came from; the other
columns are the same as in that meeting's own table (see `columns.csv` at the top of the repo).
A year is split into parts by meeting date when one file would be too big for GitHub to show as a table.
These files are rebuilt from the meeting folders with `tools/build_tables.py`; the meeting folders are the source.

## agenda-items

Every agenda item: outcome, vote, movers, amounts, video times, pages.

| File | Meetings from | to | Rows |
|---|---|---|---|
| [2020/agenda-items-part1.csv](2020/agenda-items-part1.csv) | 2020-01-06 | 2020-10-26 | 394 |
| [2020/agenda-items-part2.csv](2020/agenda-items-part2.csv) | 2020-11-02 | 2020-12-23 | 104 |
| [2021/agenda-items-part1.csv](2021/agenda-items-part1.csv) | 2021-01-04 | 2021-08-10 | 397 |
| [2021/agenda-items-part2.csv](2021/agenda-items-part2.csv) | 2021-08-16 | 2021-10-06 | 345 |
| [2022/agenda-items.csv](2022/agenda-items.csv) | 2022-01-05 | 2022-12-07 | 103 |
| [2023/agenda-items.csv](2023/agenda-items.csv) | 2023-12-04 | 2023-12-06 | 138 |
| [2024/agenda-items.csv](2024/agenda-items.csv) | 2024-01-02 | 2024-12-04 | 603 |
| [2025/agenda-items.csv](2025/agenda-items.csv) | 2025-01-06 | 2025-12-03 | 614 |
| [2026/agenda-items-part1.csv](2026/agenda-items-part1.csv) | 2026-01-05 | 2026-11-05 | 689 |
| [2026/agenda-items-part2.csv](2026/agenda-items-part2.csv) | 2026-12-03 | 2026-12-03 | 14 |

## public-comment

Every public comment speaker.

| File | Meetings from | to | Rows |
|---|---|---|---|
| [2020/public-comment-part1.csv](2020/public-comment-part1.csv) | 2020-01-06 | 2020-09-08 | 541 |
| [2020/public-comment-part2.csv](2020/public-comment-part2.csv) | 2020-09-21 | 2020-12-23 | 68 |
| [2021/public-comment.csv](2021/public-comment.csv) | 2021-01-04 | 2021-10-06 | 390 |
| [2022/public-comment.csv](2022/public-comment.csv) | 2022-01-05 | 2022-12-07 | 21 |
| [2023/public-comment.csv](2023/public-comment.csv) | 2023-12-04 | 2023-12-06 | 43 |
| [2024/public-comment.csv](2024/public-comment.csv) | 2024-01-02 | 2024-12-04 | 372 |
| [2025/public-comment.csv](2025/public-comment.csv) | 2025-01-06 | 2025-12-03 | 385 |
| [2026/public-comment.csv](2026/public-comment.csv) | 2026-01-05 | 2026-12-03 | 726 |

## public-comment-topics

Every topic each public comment speaker mentioned, with time and quote.

| File | Meetings from | to | Rows |
|---|---|---|---|
| [2020/public-comment-topics.csv](2020/public-comment-topics.csv) | 2020-01-06 | 2020-12-23 | 1134 |
| [2021/public-comment-topics.csv](2021/public-comment-topics.csv) | 2021-01-04 | 2021-10-06 | 920 |
| [2022/public-comment-topics.csv](2022/public-comment-topics.csv) | 2022-01-05 | 2022-12-07 | 25 |
| [2023/public-comment-topics.csv](2023/public-comment-topics.csv) | 2023-12-04 | 2023-12-06 | 67 |
| [2024/public-comment-topics.csv](2024/public-comment-topics.csv) | 2024-01-02 | 2024-12-04 | 928 |
| [2025/public-comment-topics.csv](2025/public-comment-topics.csv) | 2025-01-06 | 2025-12-03 | 1020 |
| [2026/public-comment-topics-part1.csv](2026/public-comment-topics-part1.csv) | 2026-01-05 | 2026-07-20 | 1528 |
| [2026/public-comment-topics-part2.csv](2026/public-comment-topics-part2.csv) | 2026-08-10 | 2026-12-03 | 825 |

## commissioner-comments

Every topic each Commissioner raised in commissioner comments, with time and quote.

| File | Meetings from | to | Rows |
|---|---|---|---|
| [2020/commissioner-comments.csv](2020/commissioner-comments.csv) | 2020-01-06 | 2020-12-23 | 500 |
| [2021/commissioner-comments.csv](2021/commissioner-comments.csv) | 2021-01-04 | 2021-10-06 | 531 |
| [2022/commissioner-comments.csv](2022/commissioner-comments.csv) | 2022-01-05 | 2022-12-07 | 22 |
| [2023/commissioner-comments.csv](2023/commissioner-comments.csv) | 2023-12-04 | 2023-12-06 | 47 |
| [2024/commissioner-comments.csv](2024/commissioner-comments.csv) | 2024-01-02 | 2024-12-04 | 336 |
| [2025/commissioner-comments.csv](2025/commissioner-comments.csv) | 2025-01-06 | 2025-12-03 | 381 |
| [2026/commissioner-comments.csv](2026/commissioner-comments.csv) | 2026-01-05 | 2026-12-03 | 442 |

## votes

Every Commissioner's vote on every item.

| File | Meetings from | to | Rows |
|---|---|---|---|
| [2020/votes.csv](2020/votes.csv) | 2020-01-06 | 2020-12-23 | 2436 |
| [2021/votes.csv](2021/votes.csv) | 2021-01-04 | 2021-10-06 | 2690 |
| [2022/votes.csv](2022/votes.csv) | 2022-01-05 | 2022-12-07 | 127 |
| [2023/votes.csv](2023/votes.csv) | 2023-12-04 | 2023-12-06 | 340 |
| [2024/votes.csv](2024/votes.csv) | 2024-01-02 | 2024-12-04 | 3100 |
| [2025/votes.csv](2025/votes.csv) | 2025-01-06 | 2025-12-03 | 2905 |
| [2026/votes.csv](2026/votes.csv) | 2026-01-05 | 2026-12-03 | 3023 |

## attendance

Every Commissioner at every meeting: present, absent, late or left early.

| File | Meetings from | to | Rows |
|---|---|---|---|
| [2020/attendance.csv](2020/attendance.csv) | 2020-01-06 | 2020-12-23 | 217 |
| [2021/attendance.csv](2021/attendance.csv) | 2021-01-04 | 2021-10-06 | 401 |
| [2022/attendance.csv](2022/attendance.csv) | 2022-01-05 | 2022-12-07 | 42 |
| [2023/attendance.csv](2023/attendance.csv) | 2023-12-04 | 2023-12-06 | 67 |
| [2024/attendance.csv](2024/attendance.csv) | 2024-01-02 | 2024-12-04 | 361 |
| [2025/attendance.csv](2025/attendance.csv) | 2025-01-06 | 2025-12-03 | 391 |
| [2026/attendance.csv](2026/attendance.csv) | 2026-01-05 | 2026-12-03 | 417 |

## appointments

Every board appointment or reappointment.

| File | Meetings from | to | Rows |
|---|---|---|---|
| [2020/appointments.csv](2020/appointments.csv) | 2020-01-06 | 2020-12-23 | 64 |
| [2021/appointments.csv](2021/appointments.csv) | 2021-01-04 | 2021-10-06 | 69 |
| [2022/appointments.csv](2022/appointments.csv) | 2022-01-05 | 2022-12-07 | 0 |
| [2023/appointments.csv](2023/appointments.csv) | 2023-12-04 | 2023-12-06 | 4 |
| [2024/appointments.csv](2024/appointments.csv) | 2024-01-02 | 2024-12-04 | 44 |
| [2025/appointments.csv](2025/appointments.csv) | 2025-01-06 | 2025-12-03 | 65 |
| [2026/appointments.csv](2026/appointments.csv) | 2026-01-05 | 2026-12-03 | 41 |
