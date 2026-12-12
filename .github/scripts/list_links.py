#!/usr/bin/env python3
"""Expand link-pages.csv (prefix,url) into rows of scan-files.csv.

For each page it downloads the HTML, takes every link to a .pdf, .doc or .docx file, and adds one row per file
(id PREFIX-N, label = section heading and link text, url = absolute link) unless that url is already listed.
"""
import csv, html, os, re, subprocess, urllib.parse

rows = list(csv.DictReader(open("scan-files.csv", newline="", encoding="utf-8"))) if os.path.exists("scan-files.csv") else []
have = {r["url"] for r in rows}
for page in csv.DictReader(open("link-pages.csv", newline="", encoding="utf-8")):
    r = subprocess.run(["curl", "-sSfL", "--retry", "3", "-A", "Mozilla/5.0 (research scan)", page["url"]], capture_output=True)
    if r.returncode:
        print("could not read", page["url"], r.stderr[:200]); continue
    doc = r.stdout.decode("utf-8", "replace")
    b = re.search(r"<base\s[^>]*href=\"([^\"]+)\"", doc, re.I)
    base = urllib.parse.urljoin(page["url"], b.group(1)) if b else page["url"]
    n = sum(1 for x in rows if x["id"].startswith(page["prefix"] + "-"))
    heading = ""
    for m in re.finditer(r"<(h\d|strong|span class=\"doc_folder_title[^\"]*\")[^>]*>(.*?)</|<a\s[^>]*href=\"([^\"]+)\"[^>]*>(.*?)</a>", doc, re.S | re.I):
        if m.group(2) is not None:
            t = html.unescape(re.sub(r"<[^>]+>", " ", m.group(2))).strip()
            if t: heading = re.sub(r"\s+", " ", t)[:60]
            continue
        href, text = m.group(3), html.unescape(re.sub(r"<[^>]+>", " ", m.group(4)))
        if not re.search(r"\.(pdf|docx?)(\?|$)", href, re.I):
            continue
        url = urllib.parse.urljoin(base, html.unescape(href)).replace(" ", "%20")
        if url in have:
            continue
        n += 1; have.add(url)
        rows.append({"id": f"{page['prefix']}-{n}", "label": (heading + " | " + re.sub(r"\s+", " ", text).strip())[:150], "url": url})
with open("scan-files.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "label", "url"]); w.writeheader(); w.writerows(rows)
print(len(rows), "rows")
