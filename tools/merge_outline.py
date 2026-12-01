"""merge_outline.py OUT.pdf JOINED.pdf PART1.pdf PART2.pdf [PART3.pdf ...]

Rebuild the bookmarks of a packet that was downloaded in parts and joined.
Each part carries the full bookmark list, but each bookmark only points at a page in the part
that holds it. This takes each bookmark's page from the part where it points, adds the page count
of the earlier parts, and writes JOINED with those bookmarks as OUT (used for the Sep 8, 2026 packet).
Join the parts first with: qpdf part1.pdf --pages . part2.pdf -- joined.pdf
"""
import sys
from pypdf import PdfReader, PdfWriter


def flat(f):
    """List of (depth, title, page index or None) for every bookmark in f."""
    r = PdfReader(f); out = []
    def walk(o, d):
        for x in o:
            if isinstance(x, list): walk(x, d + 1)
            else:
                try: n = r.get_destination_page_number(x)
                except Exception: n = None
                out.append((d, x.title, n))
    walk(r.outline, 0); return out


def main():
    out, joined, parts = sys.argv[1], sys.argv[2], sys.argv[3:]
    L = [flat(p) for p in parts]; off = [0]
    for p in parts[:-1]: off.append(off[-1] + len(PdfReader(p).pages))
    assert all([(a, b) for a, b, _ in x] == [(a, b) for a, b, _ in L[0]] for x in L), 'the parts have different bookmark lists'
    w = PdfWriter(clone_from=joined); w._root_object.pop('/Outlines', None)
    last, last_pg = {}, {}
    for i, (d, t, _) in enumerate(L[0]):
        pg = next((L[k][i][2] + off[k] for k in range(len(parts)) if L[k][i][2] is not None), None)
        parent = last.get(d - 1) if d > 0 else None
        if pg is None: pg = last_pg.get(d - 1, 0) if parent is not None else 0
        last[d] = w.add_outline_item(t, pg, parent=parent); last_pg[d] = pg
    w.write(out); print('ok', len(L[0]), 'bookmarks')


if __name__ == '__main__':
    main()
