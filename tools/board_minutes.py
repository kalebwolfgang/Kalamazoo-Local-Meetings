"""board_minutes.py MINUTES.pdf OUT.txt HEADER.txt : minutes.txt for a text-layer PDF from boards other than the
City Commission (for example the Civil Rights Board). Joins wrapped lines into paragraphs, keeps the title block
and the sign-off names as separate lines, marks pages as "--- page N ---" (PDF pages; these minutes have no printed
page numbers), and writes em dashes as " - ". HEADER.txt holds the "# ..." lines (title, status, approval, source).
Always check the result against the page images: the text layer can drop or join lines."""
import re, subprocess, sys
pdf, out, hdr = sys.argv[1:4]
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
parts = [open(hdr, encoding="utf-8").read().rstrip("\n") + "\n"]
KEEP = ("CITY OF KALAMAZOO", "Recording Secretary", "Staff Liaison", "City Commission Liaison")
for p in range(1, n + 1):
    t = subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), pdf, "-"], capture_output=True, text=True).stdout.replace("\f", "")
    paras = []
    for blk in re.split(r"\n\s*\n", t):
        ls = [l.strip() for l in blk.split("\n") if l.strip()]
        ls = [l for l in ls if not re.fullmatch(r"Page \d+ of \d+", l)]
        if not ls: continue
        if any(k in " ".join(ls) for k in KEEP) and len(ls) <= 6 and not any(len(l) > 95 for l in ls):
            paras.append("\n".join(ls)); continue
        s = ""
        for l in ls:  # a line that ends in a hyphen joins the next line without a space ("Vice-" + "Chair")
            s += l if (not s or s.endswith("-")) else " " + l
        paras.append(re.sub(r"\s+", " ", s))
    parts.append(f"--- page {p} ---\n\n" + "\n\n".join(paras) + "\n")
txt = "\n".join(parts).replace("—", " - ")
open(out, "w", encoding="utf-8").write(txt)
print(f"{out}: {n} pages")
