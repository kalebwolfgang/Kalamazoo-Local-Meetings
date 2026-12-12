#!/usr/bin/env python3
"""Look inside public PDFs on GitHub's servers and report what they hold, without keeping the PDFs.

Reads scan-files.csv (columns: id,url,label). For each row not yet in the report it downloads the PDF to a
temporary folder, reads its text with pdftotext, and writes one row to reports/scan.csv:
  id, label, url, status, pages, pages_with_text, text_chars, minutes_found
minutes_found lists every page that looks like the first page of a set of meeting minutes:
"page N: HEADING | DATE" (a page counts when its first lines name a board and a date, and the page has
roll call words (present / absent) and motion words (motion / moved / support / second)).
Also writes reports/headings/ID.txt with the first lines of each such page, so the call can be checked.
"""
import csv, os, re, subprocess, sys, tempfile, time

DATE = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+(19|20)\d\d"
                  r"|\b\d{1,2}[/-]\d{1,2}[/-](20)?\d\d\b", re.I)
BOARD = re.compile(r"CITY COUNCIL|VILLAGE COUNCIL|CITY COMMISSION|BOARD OF TRUSTEES|TOWNSHIP BOARD|PLANNING COMMISSION|ZONING BOARD OF APPEALS|BROWNFIELD|WORK SESSION|SPECIAL MEETING", re.I)
ROLL = re.compile(r"\b(present|absent)\b", re.I)
MOTION = re.compile(r"\b(motion|moved|supported|support|seconded|second)\b", re.I)
REPORT = "reports/scan.csv"
FIELDS = ["id", "label", "url", "status", "kind", "bytes", "pages", "pages_with_text", "text_chars", "minutes_found", "first_lines"]
BUDGET = float(os.environ.get("BUDGET_MINUTES", "300"))
START = time.time()


def scan(row):
    with tempfile.TemporaryDirectory() as tmp:
        pdf = os.path.join(tmp, "f.pdf")
        r = subprocess.run(["curl", "-sSfL", "--retry", "3", "-A", "Mozilla/5.0 (research scan)", "-o", pdf, row["url"]],
                           capture_output=True, text=True)
        if r.returncode:
            return {"status": "download failed: " + r.stderr.strip()[:120]}
        size = os.path.getsize(pdf)
        with open(pdf, "rb") as fh:
            magic = fh.read(5)
        if magic.startswith(b"PK"):
            import zipfile, html
            try:
                xml = zipfile.ZipFile(pdf).read("word/document.xml").decode("utf-8", "replace")
            except Exception as e:
                return {"status": "ok", "kind": "zip (not a Word file?)", "bytes": size}
            paras = [html.unescape(re.sub(r"<[^>]+>", "", p)) for p in re.split(r"</w:p>", xml)]
            paras = [p.strip() for p in paras if p.strip()]
            txt = "\n".join(paras)
            return {"status": "ok", "kind": "docx", "bytes": size, "text_chars": len(txt),
                    "first_lines": " / ".join(paras[:6])[:300]}
        if not magic.startswith(b"%PDF"):
            return {"status": "ok", "kind": "other: " + magic.decode("latin1"), "bytes": size}
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout
        pages = int((re.search(r"Pages:\s+(\d+)", info) or [0, 0])[1])
        txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
    parts = txt.split("\f")
    with_text = sum(1 for p in parts if len(p.strip()) > 40)
    found, heads = [], []
    for i, p in enumerate(parts, 1):
        lines = [l.strip() for l in p.splitlines() if l.strip()]
        top = " ".join(lines[:12])
        if not lines or not BOARD.search(top):
            continue
        d = DATE.search(top)
        if not d or not ROLL.search(p) or not MOTION.search(p):
            continue
        b = BOARD.search(top).group(0).upper()
        found.append(f"page {i}: {b} | {d.group(0)}")
        heads.append(f"--- page {i}\n" + "\n".join(lines[:8]))
    if heads:
        os.makedirs("reports/headings", exist_ok=True)
        with open(f"reports/headings/{row['id']}.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(heads) + "\n")
    first = [l.strip() for l in (parts[0] if parts else "").splitlines() if l.strip()]
    return {"status": "ok", "kind": "pdf", "bytes": size, "first_lines": " / ".join(first[:6])[:300], "pages": pages, "pages_with_text": with_text, "text_chars": len(txt),
            "minutes_found": "; ".join(found)}


def main():
    done = {}
    if os.path.exists(REPORT):
        with open(REPORT, newline="", encoding="utf-8") as f:
            done = {r["id"]: r for r in csv.DictReader(f)}
    with open("scan-files.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = dict(done)
    for row in rows:
        if row["id"] in done and done[row["id"]]["status"] == "ok":
            continue
        if (time.time() - START) / 60 > BUDGET:
            break
        try:
            res = scan(row)
        except Exception as e:
            res = {"status": f"error {e!r}"[:150]}
        out[row["id"]] = {"id": row["id"], "label": row.get("label", ""), "url": row["url"], **res}
        print(row["id"], res.get("status"), res.get("minutes_found", ""), flush=True)
        time.sleep(1)
    os.makedirs("reports", exist_ok=True)
    order = [r["id"] for r in rows] + [k for k in out if k not in {r["id"] for r in rows}]
    with open(REPORT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        for k in order:
            if k in out:
                w.writerow(out[k])


if __name__ == "__main__":
    sys.exit(main())
