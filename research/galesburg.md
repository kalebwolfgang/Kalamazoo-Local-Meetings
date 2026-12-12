# City of Galesburg: what is published (deep dive, December 11, 2026; redone the same night)

Checked December 11, 2026 on galesburgcity.org, the city's two YouTube channels, its Facebook page, Public Media Network's archive.org uploads, PMN's YouTube and TelVue players and KZOOTV. Every agenda, packet and minutes file linked on the City Council and Planning Commission pages was downloaded and opened by a GitHub job on the `research-jobs` branch (439 files, all opened; the job reports file type, pages, whether the pages have text, and the first lines). The meeting-by-meeting result for the City Council is `research/galesburg-council-meetings.csv`. Nothing here has been added to the archive yet.

Correction to the first pass: files on cms7files.revize.com/galesburg belong to Galesburg, Illinois (55 West Tompkins Street). Galesburg, Michigan's links on galesburgcity.org lead to webgen1files.revize.com/citygalesburg_mi.

## City Council records

The "City Council Minutes and Agendas" page has year folders (2008 to 2026). Meetings from 2020 on (regular, special and workshop), with what is posted:

| Year | Meetings | Agenda posted | Full packet posted | Minutes posted | Minutes format | Video found |
|---|---|---|---|---|---|---|
| 2020 | 13 | 0 | 0 | 13 | PDF with text | 2 |
| 2021 | 17 | 0 | 0 | 17 | PDF with text | 8 |
| 2022 | 18 | 0 | 0 | 15 | scanned PDF, no text (15) | 17 |
| 2023 | 15 | 13 | 4 | 15 | 2 scanned PDFs, 5 PDFs with text, 8 Word files (most named draft) | 13 |
| 2024 | 13 | 13 | 0 | 13 | Word files named "(draft)" | 12 |
| 2025 | 16 | 16 | 7 (July on) | 16 | Word files named "(draft)" (15) and one PDF named draft | 0 |
| 2026 | 14 | 14 | 14 | 13 | Word files named "(draft)" | 5 |

- Meetings with no minutes posted: February 7, 2022, April 11, 2022 (special) and June 27, 2022 (special), all three known only from PMN recordings; December 7, 2026 (just held).
- 2023 meetings with no agenda: March 6 and August 7. An agenda labeled "August 17, 2023" is posted (a scan the job could not read); there was no August 17 meeting in the minutes or video, so it is probably the August 7 agenda with a wrong label (possible, not confirmed).
- Agendas are one or two pages; packets (2023 and from July 2025) are scans with no text (16 to 158 pages), so they need text recognition.
- From late 2023 on, minutes are posted as Word files with "(draft)" in the file name, even for meetings long since approved. The text inside does not say draft.
- Link and date problems found by opening the files:
  - "October 11, 2021" opens the minutes of an October 11, 2012 special meeting (no 2021 meeting on that date).
  - "March 3, 2020" opens minutes dated March 2, 2020; "February 9, 2023" opens minutes dated February 6, 2023; a 2026 agenda is labeled "June 1, 2025".
  - The September 13, 2021 minutes header says "SEPTEMBER 13, 2012".
  - Two link labels have impossible years ("January 5, 2105", "January 7, 2103") on older pages.

## How meetings were streamed (from the minutes and agendas)

- 2020 to early 2021: minutes say the meetings were "broadcast on the City's YouTube Channel" (some also Facebook, some held by teleconference or Zoom).
- Late 2021: "broadcast on Public Media Network Channel 187 and on their website".
- 2023 to 2024: agendas say "Watch Live at: https://www.publicmedianet.org/pmn-community-live".
- January 2025 to August 2026: agendas say "Watch Live at: City of Galesburg Facebook page".
- From September 2026: agendas say "City of Galesburg YouTube channel - @CityofGalesburg".

## Video found

| Source | What | Transcript |
|---|---|---|
| Old city YouTube channel (@cityofgalesburg1005, 65 videos) | 3 council meetings: July 6, 2020, November 9, 2020, February 1, 2021; also 2020 candidate videos and 2021 to 2022 short updates | YouTube automatic captions on all 3 |
| Public Media Network on archive.org | 51 council meeting items for 49 meetings, August 2, 2021 to December 2, 2024 (2021: 7, 2022: 17, 2023: 13, 2024: 12), plus a 2022 State of the City and a 2022 candidate forum | MP3 audio, so speech-to-text can be run |
| City YouTube (@CityofGalesburg) | 5 live streams: August 10, September 14, October 5, November 9, December 7, 2026 (and a Mayor Forum) | YouTube automatic captions |
| City Facebook page | no past live videos kept ("No videos to show"); only short clips | none |

- PMN archive.org item names and titles disagree on 8 meetings (for example item "PMN2022_08_01" is titled August 8, 2022; three 2024 items are titled 2023); the CSV notes each one.
- No video found for: most of 2020 and early 2021 (streamed on YouTube but not kept), all of 2025 and January to July 2026 (streamed on Facebook but not kept), November 11, 2024, and 6 other meetings listed in the CSV.
- PMN's TelVue player has no Galesburg series now, and KZOOTV has no Galesburg streams.

## Planning Commission

Planning Commission page, all files opened:

- 2024: 8 sets of minutes (7 Word files, 1 scanned PDF), no agendas.
- 2025: 8 minutes, agendas for 5 meetings. Two links open the wrong document: "March 2025 Agenda" opens the April 20, 2025 agenda, and "April 2025 Minutes" opens the June 16, 2025 minutes (so no March 17 agenda or April minutes can be opened).
- 2026: 10 meetings (January 19 to November 16); agendas for 9, minutes for 8 (no minutes for May 18 or June 15).
- Annual reports for 2022 to 2025 (the 2024 one has text; the others are scans).
- Nothing before 2024 except the 2022 and 2023 annual reports.

## Other boards

- ZBA, Parks & Recreation Board and Downtown Development Authority pages have only applications or plans, no agendas or minutes.

## Starting point (January 2020 floor)

- City Council: minutes for every meeting from 2020 except three 2022 meetings; agendas from 2023; full packets for 2026 and part of 2023 and 2025; video for 57 of 106 meetings (2020 to 2026).
- Planning Commission: from 2024.

## Still to check

- Text recognition for the scanned 2022 minutes and the packets.
- Whether the Facebook live streams of 2025 to 2026 survive anywhere else.
