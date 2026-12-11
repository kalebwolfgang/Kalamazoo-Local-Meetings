# transcripts branch

Free machine transcripts of meeting recordings that have no captions (Kaleb, December 11, 2026: $0 budget, nothing runs on his computer).

- Add a row to `transcribe-requests.csv` (source, archive.org item id, label) and push. The `transcribe-recordings` job (`.github/workflows/transcribe.yml`) then runs on GitHub's servers: it downloads the recording's audio from archive.org to a temporary folder, runs faster-whisper (open source, no account, model "small" on the CPU), and saves the text here in `transcripts/ITEM/`. The recording itself is not kept.
- Each transcript line starts with the time in the recording, so any quote can be linked to its moment.
- Each run stops starting new items after about 5 hours (GitHub stops jobs at 6); push again or run the job by hand to continue.
- First test (December 11, 2026): the Kalamazoo County Board of Commissioners meeting of May 16, 2023, to compare with YouTube's automatic captions of the same meeting.

## First test result (December 11, 2026)

- Kalamazoo County Board of Commissioners, May 16, 2023 (Regular Meeting; the archive.org recording is 1 hour 55 minutes): **transcribed in 10 minutes 35 seconds** on GitHub's free machine (about 11 times faster than the recording), 1,092 lines, each with its time. Cost: $0.
- Compared with YouTube's automatic captions of the same day (video g24rfV2omFc, which also holds the Committee of the Whole, so its times are about 3 hours 15 minutes later for the same words):
  - The words match closely (for example a public comment about the Better World Builders housing grant: both have "a grant of 75,000", "seven households on Washington Street in the city of Galesburg").
  - Whisper adds punctuation and sentences and drops the "uh"s, so it reads more easily; YouTube keeps the fillers and has no punctuation.
  - Both misspell names (Whisper: "Dalu", "delude", "stress" for Commissioners DeLeeuw and Strebs; YouTube: "deluke"), so the roster name cleanup is still needed.
  - Whisper did worse on the quiet, off-microphone opening (an invocation: "Calabasas" for Kalamazoo, short garbled lines in the first minute).
- At this speed one free job can do about 25 to 30 meetings of 2 hours before the 5-hour stop, and several jobs can run side by side.
