# research-jobs branch

Jobs that look inside public documents on GitHub's servers, for the research in `research/` on main. No PDFs are kept: each file is downloaded to a temporary folder, read, and only a short report is saved.

- `scan-files.csv` (id, url, label): the files to look at. Pushing a change to it starts the `scan-pdfs` job (`.github/workflows/scan-pdfs.yml`, `.github/scripts/scan_pdfs.py`).
- `reports/scan.csv`: one row per file: pages, pages with text, characters of text, and every page that looks like the first page of a set of meeting minutes (board, date). Rows already scanned are skipped on the next run.
- `reports/headings/ID.txt`: the first lines of each page counted as minutes, so the call can be checked by eye.

First use (December 11, 2026): every agenda and packet PDF attached to a Kalamazoo Charter Township meeting from 2020 on (Board of Trustees, Planning Commission, Zoning Board of Appeals), to map exactly which minutes are published inside which packet.
