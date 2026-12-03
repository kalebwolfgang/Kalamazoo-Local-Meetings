"""Turn a budget book saved by the raw-inputs OpenGov job into archive files.

Usage: python3 tools/budget_build.py RAW_DIR OUT_DIR BOOK_URL "Budget name"

RAW_DIR  inputs/budgets/FOLDER on the raw-inputs branch (book.html, pages.json, pages/NN/...)
OUT_DIR  kalamazoo-city/budgets/YEAR/KIND

Writes:
  pages/NN-slug.md     every page's text in order, with each OpenGov table typed out in full
                       (every row opened) where it sits on the page, and a [picture ...] line
                       for each picture (descriptions are typed in by hand afterwards)
  tables/NN-K-slug.csv each OpenGov table, one row per line, every level opened
  index.csv            one row per page: section, title, file, link, tables, pictures
  checks.txt           how each table compares with OpenGov's own spreadsheet export
"""
import os
READ_DATE = os.environ.get("READ_DATE", "December 2, 2026")  # date the OpenGov data lists were read
import csv, json, re, sys, pathlib, urllib.parse
from bs4 import BeautifulSoup, NavigableString

raw, out, book_url, name = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3], sys.argv[4]
(out / 'pages').mkdir(parents=True, exist_ok=True)
(out / 'tables').mkdir(parents=True, exist_ok=True)

pages = json.loads((raw / 'pages.json').read_text(encoding='utf-8'))


def slug(t, n=50):
    s = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
    return s[:n].rstrip('-') or 'page'


def clean(t):
    t = t.replace('\u2014', ' - ').replace('\u2013', '-').replace('\xa0', ' ')
    return re.sub(r'[ \t]+', ' ', t).strip()


def num(v):
    v = v.replace('$', '').replace(',', '').strip()
    if v in ('', '-'): return ''
    neg = v.startswith('(') and v.endswith(')')
    v = v.strip('()')
    try:
        f = float(v)
    except ValueError:
        return ''
    f = -f if neg else f
    return str(int(f)) if f == int(f) else str(f)


def md_cell(t):
    return re.sub(r'\s+', ' ', clean(t)).replace('|', '/')


def fix_text(h):
    # pages saved before Dec 2, 2026 were read as Latin-1 instead of UTF-8 ("communityâs")
    try:
        return h.encode('latin-1').decode('utf-8')
    except (UnicodeEncodeError, UnicodeDecodeError):
        return h


def with_paths(rows):
    stack = []
    for r in rows:
        stack[r['level']:] = []
        stack.append(clean(r['label']))
        r['path'] = ' > '.join(stack)
    return rows


book = BeautifulSoup(fix_text((raw / 'book.html').read_text(encoding='utf-8')), 'html.parser')
section_of = {}
sec = ''  # a section can run on into the next column of the table of contents
for col in book.select('.toc-column'):
    for el in col.find_all(recursive=False):
        if 'toc-section-title' in (el.get('class') or []):
            sec = el.get_text(' ', strip=True)
        elif el.get('data-id'):
            section_of[el['data-id']] = sec
# pictures typed in by hand: OUT_DIR/pictures.csv (page, picture, kind, description)
typed = {}
if (out / 'pictures.csv').exists():
    for r in csv.DictReader(open(out / 'pictures.csv', encoding='utf-8')):
        typed[(int(r['page']), int(r['picture']))] = r
PIC_NOTE = {'photo': 'photo, described by hand from the picture', 'map': 'map, described by hand from the picture',
            'chart': 'chart or diagram, its text and numbers typed in by hand from the picture',
            'table': 'table, typed in by hand from the picture', 'picture': 'picture, its text typed in by hand'}

lines_out = []
index = []
checks = []
for p in pages:
    tag = f"{p['n']:02d}"
    pdir = raw / 'pages' / tag
    meta = json.loads((pdir / 'page.json').read_text(encoding='utf-8'))
    html = BeautifulSoup(fix_text((pdir / 'page.html').read_text(encoding='utf-8')), 'html.parser')
    for t in html(['script', 'style', 'head', 'noscript']):
        t.decompose()
    for a in html.select('a.facebook-share, a.twitter-share'):
        a.decompose()
    sec = section_of.get(p['page_id'], p.get('toc_section_guess', ''))
    link = f"{book_url}?currentPageId={p['page_id']}"
    # Older books (2024 and before) link each page as its own story (.../kalamazoocity/published/ID)
    if book_url.split('/published/')[0].rstrip('/').count('/') == 3 and p.get('url'):
        link = p['url']
    fname = f"{tag}-{slug(p['title'])}.md"
    embeds = {e['k']: e for e in meta.get('embeds', [])}
    images = {im['src']: im for im in meta.get('images', [])}
    body = []
    last_heading = p['title']
    k_iframe = 0
    n_tables = 0
    n_pics = 0

    def emit_embed(e):
        global n_tables
        n_tables += 1
        tno = f"{p['n']}.{n_tables}"
        title = last_heading
        opened = (e.get('opened_all') or {})
        shown = (e.get('as_shown') or {})
        if not opened.get('rows'):
            body.append(f"### Table {tno}: {title}\n\n[OpenGov table: could not be read ({e.get('error') or e.get('export_error') or 'no rows'}). Link: {e.get('src','')}]\n")
            checks.append(f"{tag} table {tno}: NOT READ {e.get('error','')}")
            return
        cols = [clean(c) for c in opened['cols'][1:]]
        rows = with_paths([dict(r) for r in opened['rows']])
        foot = [dict(r, level='', path=clean(r['label']), total_from='table') for r in (opened.get('foot') or [])]
        ex_ = e.get('export_csv')
        if not foot and ex_ and (pdir / ex_).exists():
            # the footer lines (Total, and on some tables Revenues Less Expenses) follow the last blank line of the export
            erows = list(csv.reader(open(pdir / ex_, encoding='utf-8-sig')))
            blanks = [i for i, er in enumerate(erows) if not any(c.strip() for c in er)]
            for er in (erows[blanks[-1] + 1:] if blanks else []):
                if er and er[0].strip():
                    vals = [v.strip() for v in er[len(er) - len(cols):]]
                    foot.append({'label': er[0].strip(), 'values': vals, 'level': '', 'path': er[0].strip(), 'total_from': 'export'})
        for r in foot:
            r['shown'] = 'yes (line at the foot of the table)' + ('' if r['total_from'] == 'table' else "; numbers from OpenGov's export of the same table")
        shown_paths = {r['path'] for r in with_paths([dict(r) for r in shown.get('rows', [])])}
        tfile = f"{tag}-{n_tables}-{slug(title, 40)}.csv"
        with open(out / 'tables' / tfile, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\r\n')
            w.writerow(['page', 'page_title', 'table', 'table_title', 'row', 'level', 'path', 'line', 'shown_when_page_opens'] + cols)
            for r in rows:
                r['shown'] = 'yes' if r['path'] in shown_paths else 'no'
            for i, r in enumerate(rows + foot, 1):
                w.writerow([p['n'], clean(p['title']), tno, title, i, r['level'], r['path'], clean(r['label']),
                            r['shown']] + [clean(v) for v in r['values']])
                for c, v in zip(cols, r['values']):
                    lines_out.append([p['n'], clean(p['title']), tno, title, i, r['level'], r['path'], clean(r['label']), c, clean(v), num(v), link, f'tables/{tfile}'])
        kind = 'chart' if e.get('shown_as') == 'graph' else 'table'
        if body and body[-1].lstrip('#').strip() == title:
            body.pop()
        body.append(f"### Table {tno}: {title}\n")
        note = (f"[OpenGov {kind}. Shown on the page as a {kind}" + (" (the numbers behind the chart are below)" if kind == 'chart' else '') +
                f". When the page opens it shows {len(shown.get('rows', []))} lines; with every line opened it has {len(rows)}. "
                f"All {len(rows)} are below; Level 0 is the top level" + (", then the line(s) at the foot of the table" if foot else '') + f". Full table: tables/{tfile}]")
        body.append(note + '\n')
        body.append('| Level | Line | Shown when page opens | ' + ' | '.join(cols) + ' |')
        body.append('|' + '---|' * (3 + len(cols)))
        for r in rows + foot:
            body.append(f"| {r['level']} | {md_cell(r['label'])} | {r['shown']} | " + ' | '.join(md_cell(v) for v in r['values']) + ' |')
        body.append('')
        # compare with OpenGov's own export
        ex = e.get('export_csv')
        if ex and (pdir / ex).exists():
            erows = list(csv.reader(open(pdir / ex, encoding='utf-8-sig')))
            vals = set()
            for er in erows:
                for v in er:
                    n_ = num(v)
                    if n_: vals.add(n_)
            ours = {num(v) for r in rows + foot for v in r['values'] if num(v)}
            missing = ours - vals
            extra = vals - ours
            checks.append(f"{tag} table {tno}: {len(rows)} lines; numbers in the table but not in OpenGov's export: {len(missing)}; numbers in the export but not in the table: {len(extra)}"
                          + (f" (in the table only: {', '.join(str(x) for x in sorted(missing)[:6])}; in the export only: {', '.join(str(x) for x in sorted(extra)[:6])})" if missing or extra else ''))
        else:
            checks.append(f"{tag} table {tno}: {len(rows)} lines; no OpenGov export to compare ({e.get('export_error', 'missing')})")

    def emit_data(e):
        global n_tables
        n_tables += 1
        tno = f"{p['n']}.{n_tables}"
        title = last_heading
        if body and body[-1].lstrip('#').strip() == title:
            body.pop()
        body.append(f"### Table {tno}: {title}\n")
        ex = e.get('export_csv')
        grid = []
        if ex and (pdir / ex).exists():
            grid = [r for r in csv.reader(open(pdir / ex, encoding='utf-8-sig')) if any(c.strip() for c in r)]
        if not grid:
            body.append(f"[OpenGov data list ({(e.get('data_view') or {}).get('title', '')}): could not be read ({e.get('error') or e.get('export_error') or 'no rows'}). Link: {e.get('src','')}]\n")
            checks.append(f"{tag} table {tno}: data list NOT READ")
            return
        cols, rows = [clean(c) for c in grid[0]], grid[1:]
        tfile = f"{tag}-{n_tables}-{slug(title, 40)}.csv"
        with open(out / 'tables' / tfile, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator='\r\n')
            w.writerow(['page', 'page_title', 'table', 'table_title', 'row'] + cols)
            for i, r in enumerate(rows, 1):
                w.writerow([p['n'], clean(p['title']), tno, title, i] + [clean(v) for v in r])
        dt = (e.get('data_view') or {}).get('title', '')
        shown = ' Shown on the page as a chart; the numbers behind it are below.' if e.get('shown_as') == 'data chart' else ''
        body.append(f"[OpenGov data list \"{clean(dt)}\".{shown} {len(rows)} rows, all shown below (every row read from the list on {READ_DATE}). Full table: tables/{tfile}]\n")
        body.append('| ' + ' | '.join(md_cell(c) for c in cols) + ' |')
        body.append('|' + '---|' * len(cols))
        for r in rows:
            body.append('| ' + ' | '.join(md_cell(v) for v in r) + ' |')
            label = ' / '.join(clean(v) for v in r if not num(v))
            for c, v in zip(cols, r):
                if num(v) and not re.fullmatch(r'(19|20)\d\d', clean(v)):
                    lines_out.append([p['n'], clean(p['title']), tno, title, '', '', label, label, c, clean(v), num(v), link, f'tables/{tfile}'])
        body.append('')
        dtext = (e.get('data_view') or {}).get('text', '')
        m = re.search(r'Showing ([0-9,]+) rows?', dtext)
        checks.append(f"{tag} table {tno}: data list, {len(rows)} rows exported" + (f"; the page says it shows {m.group(1)}" if m else ''))

    def pic_line(n, im, alt):
        t = typed.get((p['n'], n))
        f = im['file'] if im else 'not saved'
        a = f'; alt text: "{alt}"' if alt else ''
        if not t:
            return f"[picture {n}: {f}{a}; description not typed in yet]\n"
        return f"[picture {n}: {f}{a}; {PIC_NOTE.get(t['kind'], t['kind'])}]\n{t['description']}\n"

    def walk(node):
        global last_heading, k_iframe, n_pics
        for el in node.children:
            if isinstance(el, NavigableString):
                continue
            nm = el.name
            if nm in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
                t = clean(el.get_text(' ', strip=True))
                if t:
                    body.append('#' * (int(nm[1]) + 1) + ' ' + t + '\n')
                    last_heading = t
                for f in el.find_all('iframe'):
                    pass
            elif nm == 'iframe':
                k_iframe += 1
                e = embeds.get(k_iframe, {'src': el.get('src', '')})
                if e.get('shown_as') in ('data table', 'data chart'):
                    emit_data(e)
                elif 'opengov.com/transparency' in (e.get('src') or ''):
                    emit_embed(e)
                else:
                    body.append(f"[Embedded item from another site: {e.get('src','')}]\n")
            elif nm == 'img':
                src = urllib.parse.urljoin(p['url'], el.get('src') or '')
                im = images.get(src)
                n_pics += 1
                alt = clean(el.get('alt') or '')
                body.append(pic_line(n_pics, im, alt))
            elif nm == 'table':
                trs = el.find_all('tr')
                grid = [[md_cell(c.get_text(' ', strip=True)) for c in tr.find_all(['td', 'th'])] for tr in trs]
                grid = [g for g in grid if any(g)]
                if grid:
                    wdt = max(len(g) for g in grid)
                    grid = [g + [''] * (wdt - len(g)) for g in grid]
                    body.append('| ' + ' | '.join(grid[0]) + ' |')
                    body.append('|' + '---|' * wdt)
                    for g in grid[1:]:
                        body.append('| ' + ' | '.join(g) + ' |')
                    body.append('')
                for im in el.find_all('img'):
                    walk_one_img(im)
            elif nm in ('p', 'li', 'blockquote', 'figcaption'):
                if el.find(['iframe', 'img', 'table', 'ul', 'ol']):
                    walk(el)
                    continue
                t = el.get_text(' ', strip=True)
                parts = []
                for a in el.find_all('a'):
                    href = a.get('href') or ''
                    if href.startswith('http') and 'stories.opengov.com' not in href:
                        parts.append(f"{clean(a.get_text(' ', strip=True))} ({href})")
                t = clean(t)
                if t:
                    prefix = '- ' if nm == 'li' else ''
                    body.append(prefix + t + ('  [links: ' + '; '.join(parts) + ']' if parts else '') + ('\n' if nm != 'li' else ''))
            elif nm in ('div', 'a', 'span', 'strong', 'em', 'b', 'i', 'u', 'section', 'article', 'main', 'header', 'footer', 'figure') and \
                    not el.find(['p', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'iframe', 'img', 'table', 'div', 'ul', 'ol', 'blockquote']):
                t = clean(el.get_text(' ', strip=True))
                if t and t != 'Powered by OpenGov':
                    body.append(t + '\n')
            else:
                walk(el)

    def walk_one_img(el):
        global n_pics
        src = urllib.parse.urljoin(p['url'], el.get('src') or '')
        im = images.get(src)
        n_pics += 1
        body.append(pic_line(n_pics, im, clean(el.get('alt') or '')))

    root = html.body or html
    walk(root)
    text = '\n'.join(body)
    text = re.sub(r'\n{3,}', '\n\n', text).replace('Powered by OpenGov', '').rstrip() + '\n'
    head = (f"# {clean(p['title'])}\n# Budget: {name}\n# Section: {sec}\n# Page {p['n']} of {len(pages)} in the book's table of contents\n"
            f"# Link: {link}\n# Source: OpenGov budget book page, saved by the raw-inputs download job; every table was opened to the lowest level OpenGov offers.\n\n")
    (out / 'pages' / fname).write_text(head + text, encoding='utf-8')
    index.append([p['n'], sec, clean(p['title']), f'pages/{fname}', link, n_tables, n_pics])

with open(out / 'index.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\r\n')
    w.writerow(['page', 'section', 'title', 'file', 'link', 'tables', 'pictures'])
    w.writerows(index)
(out / 'checks.txt').write_text('\n'.join(checks) + '\n', encoding='utf-8')
print('pages', len(index), 'tables', sum(r[5] for r in index), 'pictures', sum(r[6] for r in index), 'number cells', len(lines_out))
