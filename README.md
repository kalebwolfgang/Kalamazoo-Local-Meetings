# transcripts branch

Free machine transcripts of meeting recordings that have no captions (Kaleb, December 11, 2026: $0 budget, nothing runs on his computer).

- Add a row to `transcribe-requests.csv` (source, archive.org item id, label) and push. The `transcribe-recordings` job (`.github/workflows/transcribe.yml`) then runs on GitHub's servers: it downloads the recording's audio from archive.org to a temporary folder, runs faster-whisper (open source, no account, model "small" on the CPU), and saves the text here in `transcripts/ITEM/`. The recording itself is not kept.
- Each transcript line starts with the time in the recording, so any quote can be linked to its moment.
- Each run stops starting new items after about 5 hours (GitHub stops jobs at 6); push again or run the job by hand to continue.
- First test (December 11, 2026): the Kalamazoo County Board of Commissioners meeting of May 16, 2023, to compare with YouTube's automatic captions of the same meeting.
