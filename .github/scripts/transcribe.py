#!/usr/bin/env python3
"""Make timestamped transcripts of meeting recordings with faster-whisper (free, open source).

Reads transcribe-requests.csv (columns: source,id,label). For now source is always "archive.org"
and id is the archive.org item identifier (for example PMN2023_05_16_kcounty_board).
For each row without a finished transcript it:
  1. looks up the item's files on archive.org and picks its audio (MP3), or the video if there is no MP3,
  2. downloads it to a temporary folder on the GitHub runner (nothing is kept but the text),
  3. runs faster-whisper on the CPU,
  4. writes transcripts/ID/transcript.txt (one line per segment: [h:mm:ss] text),
     transcripts/ID/transcript.vtt, transcripts/ID/segments.json and transcripts/ID/info.txt.
Rows stop being processed when the time budget runs low, so the job never hits GitHub's 6-hour limit;
the next run picks up where this one stopped.
"""
import csv, json, os, subprocess, sys, tempfile, time, traceback, urllib.request

MODEL = os.environ.get("WHISPER_MODEL", "small")
BUDGET_MIN = float(os.environ.get("BUDGET_MINUTES", "300"))
START = time.time()


def hms(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}"


def vtt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms % 3600000 // 60000:02d}:{ms % 60000 // 1000:02d}.{ms % 1000:03d}"


def pick_file(item):
    req = urllib.request.Request(f"https://archive.org/metadata/{item}", headers={"User-Agent": "kalamazoo-local-meetings transcription job"})
    with urllib.request.urlopen(req, timeout=60) as r:
        meta = json.load(r)
    files = meta.get("files", [])
    for want in (".mp3", ".mp4", ".mpg", ".mpeg"):
        cands = [f for f in files if f["name"].lower().endswith(want)]
        if cands:
            f = max(cands, key=lambda f: int(f.get("size", 0) or 0))
            return f["name"], meta.get("metadata", {}).get("title", "")
    return None, meta.get("metadata", {}).get("title", "")


def transcribe(source, item, label):
    out = os.path.join("transcripts", item)
    if os.path.exists(os.path.join(out, "transcript.txt")):
        return "already done"
    name, title = pick_file(item)
    if not name:
        return "no audio or video file in the item"
    url = f"https://archive.org/download/{item}/{urllib.request.quote(name)}"
    from faster_whisper import WhisperModel
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "source" + os.path.splitext(name)[1])
        subprocess.run(["curl", "-sSfL", "--retry", "3", "-o", src, url], check=True)
        wav = os.path.join(tmp, "audio.wav")  # 16 kHz mono, what Whisper uses
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", wav], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                                   capture_output=True, text=True).stdout.strip() or 0)
        t0 = time.time()
        model = WhisperModel(MODEL, device="cpu", compute_type="int8")
        # Read the 16 kHz mono WAV ourselves (faster-whisper's own reader breaks with newer PyAV versions).
        import numpy as np, wave
        with wave.open(wav, "rb") as w:
            audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        segs, info = model.transcribe(audio, language="en", beam_size=1, vad_filter=True)
        rows = []
        for s in segs:
            rows.append({"start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip()})
        took = time.time() - t0
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "transcript.txt"), "w", encoding="utf-8") as f:
        f.write(f"# {title}\n# Source: archive.org item {item}, file {name} ({url})\n")
        f.write(f"# Transcript made with faster-whisper (model {MODEL}), machine speech-to-text. Check the recording before quoting.\n")
        f.write("# Each line starts with the time the speech starts in the recording.\n#\n")
        for r in rows:
            f.write(f"[{hms(r['start'])}] {r['text']}\n")
    with open(os.path.join(out, "transcript.vtt"), "w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for r in rows:
            f.write(f"{vtt_time(r['start'])} --> {vtt_time(r['end'])}\n{r['text']}\n\n")
    with open(os.path.join(out, "segments.json"), "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False)
    with open(os.path.join(out, "info.txt"), "w", encoding="utf-8") as f:
        f.write(f"item: {item}\nlabel: {label}\ntitle: {title}\nfile: {name}\nurl: {url}\nmodel: {MODEL} (faster-whisper, CPU, int8, beam size 1, VAD on)\n")
        f.write(f"recording length: {hms(dur)}\ntranscribing took: {hms(took)} ({took / max(dur, 1):.2f} x the recording length)\n")
        f.write(f"segments: {len(rows)}\nmade on: {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}\n")
    return f"done: {len(rows)} segments, {hms(dur)} of audio in {hms(took)}"


def main():
    with open("transcribe-requests.csv", newline="", encoding="utf-8") as f:
        reqs = list(csv.DictReader(f))
    log = []
    for r in reqs:
        used = (time.time() - START) / 60
        if used > BUDGET_MIN:
            log.append(f"{r['id']}: stopped, time budget used ({used:.0f} minutes)")
            break
        try:
            log.append(f"{r['id']}: {transcribe(r['source'], r['id'], r.get('label', ''))}")
        except Exception as e:  # keep going with the next row
            log.append(f"{r['id']}: FAILED {e!r}\n" + traceback.format_exc())
        print(log[-1], flush=True)
    with open("transcribe-log.txt", "a", encoding="utf-8") as f:
        f.write(f"--- run {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}\n" + "\n".join(log) + "\n")


if __name__ == "__main__":
    sys.exit(main())
