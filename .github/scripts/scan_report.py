"""scan_report.py REQUESTS.csv OUT.csv : for each row (folder,packet), download the packet PDF to a temporary folder,
list pages that hold an image at least 1000 x 1000 pixels, and write folder,page,width,height,words (words = text layer
words on that page). Folders already in OUT.csv are skipped, so the job can be rerun to finish a long list."""
import csv, os, subprocess, sys, tempfile, urllib.request
req, out = sys.argv[1], sys.argv[2]
os.makedirs(os.path.dirname(out), exist_ok=True)
done = set()
if os.path.exists(out):
    done = {r["folder"] for r in csv.DictReader(open(out))}
new = not os.path.exists(out)
fh = open(out, "a", newline=""); w = csv.writer(fh)
if new: w.writerow(["folder", "page", "width", "height", "words"])
for r in csv.DictReader(open(req)):
    f, pk = r["folder"], r["packet"]
    if f in done or not pk: continue
    url = pk if pk.startswith("http") else f"https://kalamazoomi.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId={pk},plainText=false)"
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "packet.pdf")
        r2 = subprocess.run(["curl", "-sSfL", "--retry", "3", "-o", p, url], capture_output=True, text=True)  # CivicClerk refuses Python's default downloader
        if r2.returncode: w.writerow([f, "ERROR", "", "", r2.stderr.strip()[:80]]); fh.flush(); continue
        lst = subprocess.run(["pdfimages", "-list", p], capture_output=True, text=True).stdout.splitlines()[2:]
        big = {}
        for l in lst:
            x = l.split()
            if len(x) > 4 and x[3].isdigit() and int(x[3]) >= 1000 and int(x[4]) >= 1000:
                pg = int(x[0]); big.setdefault(pg, (x[3], x[4]))
        for pg in sorted(big):
            txt = subprocess.run(["pdftotext", "-f", str(pg), "-l", str(pg), p, "-"], capture_output=True, text=True).stdout
            w.writerow([f, pg, big[pg][0], big[pg][1], len(txt.split())])
        if not big: w.writerow([f, "none", "", "", ""])
        fh.flush()
    print("done", f, len(big), flush=True)
