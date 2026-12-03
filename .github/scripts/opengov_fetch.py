"""Save an OpenGov budget book: every page's HTML and pictures, and every OpenGov table
opened all the way down, plus OpenGov's own spreadsheet export of each table.
Usage: python opengov_fetch.py BOOK_URL OUT_DIR [ONLY_PAGES]"""
import json, re, sys, time, os, pathlib, urllib.parse
import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

book, out = sys.argv[1], pathlib.Path(sys.argv[2])
only = set(re.split('[;,]', sys.argv[3])) if len(sys.argv) > 3 and sys.argv[3] else None
shard, shards = (int(x) for x in os.environ.get('SHARD', '0/1').split('/'))
out.mkdir(parents=True, exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (archive of public budget documents)'}
log = open(out / f'log-{shard}.txt', 'a', encoding='utf-8')
def say(*a):
    print(*a); log.write(' '.join(str(x) for x in a) + '\n'); log.flush()

_r = requests.get(book, headers=UA, timeout=60); _r.encoding = 'utf-8'; w = _r.text
(out / 'book.html').write_text(w, encoding='utf-8')
soup = BeautifulSoup(w, 'html.parser')
pages, seen = [], set()
for a in soup.select('a.js-toc-story-link'):
    pid = a.get('data-id'); url = a.get('data-public-url')
    if not url or pid in seen: continue
    seen.add(pid)
    # section = nearest earlier heading-like text in the table of contents
    sec = ''
    for prev in a.find_all_previous(True):
        cls = ' '.join(prev.get('class') or [])
        if re.search(r'(section|group|category|header|title)', cls) and 'toc-story-link' not in cls:
            t = prev.get_text(' ', strip=True)
            if t and len(t) < 80: sec = t; break
    pages.append({'n': len(pages) + 1, 'page_id': pid, 'title': a.get_text(' ', strip=True), 'url': url, 'toc_section_guess': sec})
if not pages:
    # Older books (2024 and before): the table of contents is itself a story page whose links are
    # plain <a href="https://stories.opengov.com/.../published/ID"> under <h3> section headings.
    me = book.split('?')[0].rstrip('/').rsplit('/', 1)[-1]
    for a in soup.select('a[href*="stories.opengov.com"]'):
        url = a['href'].split('?')[0]; pid = url.rstrip('/').rsplit('/', 1)[-1]
        if pid == me or pid in seen or '/published/' not in url: continue
        seen.add(pid)
        h = a.find_previous('h3'); sec = h.get_text(' ', strip=True) if h else ''
        title = a.get_text(' ', strip=True) or '(untitled link in the table of contents)'
        pages.append({'n': len(pages) + 1, 'page_id': pid, 'title': title, 'url': url, 'toc_section_guess': sec})
say('pages', len(pages))

ROWS_JS = r"""() => {
  const t = document.querySelector('table'); if (!t) return null;
  const head = [...t.querySelectorAll('tr')].find(r => r.querySelector('th.header'));
  const cols = head ? [...head.children].map(c => c.innerText.trim()) : [];
  const rows = [...t.querySelectorAll('tr')].filter(r => r.querySelector('th.row-title')).map(r => {
    const th = r.querySelector('th.row-title');
    return {level: +((th.className.match(/indented-(\d+)/) || [0, 0])[1]), label: th.innerText.trim(),
            can_open: !!th.querySelector('.ui-drop-item__icon'), open: r.className.includes('expanded'),
            values: [...r.querySelectorAll('td')].map(c => c.innerText.trim())};
  });
  const foot = [...t.querySelectorAll('tfoot tr')].filter(r => r.querySelector('th')).map(r => ({
    label: r.querySelector('th').innerText.trim(), values: [...r.querySelectorAll('td')].map(c => c.innerText.trim())}));
  const info = document.body.innerText.slice(0, 600);
  return {cols, rows, foot, info};
}"""

OPEN_ONE_JS = r"""(done) => {
  const rs = [...document.querySelectorAll('table tr')].filter(r => r.querySelector('th.row-title'));
  // path key = labels of this row and its open parents
  const stack = [];
  for (const r of rs) {
    const th = r.querySelector('th.row-title');
    const lv = +((th.className.match(/indented-(\d+)/) || [0, 0])[1]);
    stack.length = lv; stack[lv] = th.innerText.trim();
    const key = stack.join(' > ');
    if (th.querySelector('.ui-drop-item__icon') && !r.className.includes('expanded') && !done.includes(key)) {
      th.querySelector('button').dispatchEvent(new MouseEvent('click', {bubbles: true}));
      return key;
    }
  }
  return null;
}"""

GRID_JS = r"""async () => {
  const vp = document.querySelector('.slick-viewport');
  const head = [...document.querySelectorAll('.slick-header-column')].map(h => h.innerText.trim());
  const got = new Map();
  for (let y = 0; y <= vp.scrollHeight + 300; y += 300) {
    vp.scrollTop = y; await new Promise(r => setTimeout(r, 150));
    for (const r of vp.querySelectorAll('.slick-row')) got.set(parseInt(r.style.top || '0'), [...r.querySelectorAll('.slick-cell')].map(c => c.innerText.trim()));
  }
  const rows = [...got.entries()].sort((a, b) => a[0] - b[0]).map(x => x[1]).filter(r => r.some(c => c));
  return {head, rows};
}"""

def wait_table(pg, tries=40):
    last = -1
    for _ in range(tries):
        n = pg.evaluate("() => document.querySelectorAll('table tr').length")
        if n > 1 and n == last: return n
        last = n; time.sleep(0.75)
    return last

def table_url(u):
    return re.sub(r'embed=graph', 'embed=table', u)

with sync_playwright() as p:
    br = p.chromium.launch()
    ctx = br.new_context(accept_downloads=True, viewport={'width': 1600, 'height': 1000}, user_agent=UA['User-Agent'])
    pg = ctx.new_page()
    for page in pages:
        tag = f"{page['n']:02d}"
        if only and tag not in only: continue
        if (page['n'] - 1) % shards != shard: continue
        pdir = out / 'pages' / tag
        pdir.mkdir(parents=True, exist_ok=True)
        rq = requests.get(page['url'], headers=UA, timeout=60); rq.encoding = 'utf-8'; h = rq.text
        (pdir / 'page.html').write_text(h, encoding='utf-8')
        ps = BeautifulSoup(h, 'html.parser')
        imgs = []
        for i, im in enumerate(ps.select('img')):
            src = im.get('src') or ''
            if not src or src.startswith('data:'): continue
            src = urllib.parse.urljoin(page['url'], src)
            ext = (re.search(r'\.(png|jpe?g|gif|svg|webp)', src.lower()) or [None, 'img'])[1]
            fn = f'img-{i+1:02d}.{ext}'
            try:
                for attempt in range(4):
                    try:
                        r = requests.get(src, headers=UA, timeout=120); r.raise_for_status(); break
                    except Exception:
                        if attempt == 3: raise
                        time.sleep(5)
                (pdir / fn).write_bytes(r.content); imgs.append({'file': fn, 'src': src, 'alt': im.get('alt', '')})
            except Exception as e:
                say('IMG FAILED', tag, src, e)
        embeds = []
        for k, fr in enumerate(ps.select('iframe')):
            src = (fr.get('src') or fr.get('data-src') or '').strip()
            e = {'k': k + 1, 'src': src}
            embeds.append(e)
            if 'opengov.com/' in src and 'query=' in src:
                # OpenGov data view (a flat list, for example positions by department)
                e['shown_as'] = 'data table'
                try:
                    e['shown_as'] = 'data chart' if 'embed=graph' in src else 'data table'
                    pg.goto('about:blank'); pg.goto(table_url(src), wait_until='networkidle', timeout=90000)
                    pg.wait_for_selector('text=/Showing [0-9,]+ rows?/', timeout=60000); time.sleep(1.5)
                    e['data_view'] = {'title': pg.title(), 'text': pg.evaluate("() => document.body.innerText")}
                    grid = pg.evaluate(GRID_JS)
                    e['data_view']['cols'] = grid['head']; e['data_view']['rows'] = grid['rows']
                    fn = f'embed-{k+1:02d}-grid.csv'
                    import csv as _csv
                    with open(pdir / fn, 'w', newline='', encoding='utf-8') as f:
                        w_ = _csv.writer(f); w_.writerow(grid['head']); w_.writerows(grid['rows'])
                    e['export_csv'] = fn
                    say('DATA EMBED', tag, k + 1, e['data_view']['title'], 'rows', len(grid['rows']), (re.search(r'Showing [0-9,]+ rows?', e['data_view']['text']) or [''])[0])
                except Exception as ex:
                    e['error'] = str(ex)[:300]; say('EMBED FAILED', tag, k + 1, ex)
                continue
            if 'opengov.com/transparency' not in src:
                say('OTHER EMBED', tag, k + 1, src[:120]); continue
            e['shown_as'] = 'graph' if 'embed=graph' in src else 'table'
            try:
                pg.goto('about:blank')  # a fresh load every time, so an earlier table is never read again
                pg.goto(table_url(src), wait_until='networkidle', timeout=90000)
                pg.wait_for_selector('table th.row-title', timeout=60000)
                wait_table(pg)
                e['title'] = pg.title()
                e['as_shown'] = pg.evaluate(ROWS_JS)
                done, clicks = [], 0
                while clicks < 1500:
                    key = pg.evaluate(OPEN_ONE_JS, done)
                    if not key: break
                    done.append(key); clicks += 1
                    n0 = pg.evaluate("() => document.querySelectorAll('table tr').length")
                    for _ in range(24):
                        time.sleep(0.25)
                        if pg.evaluate("() => document.querySelectorAll('table tr').length") != n0: break
                    time.sleep(0.2)
                e['opened_all'] = pg.evaluate(ROWS_JS)
                e['clicks'] = clicks
                # OpenGov's own spreadsheet export of this view
                try:
                    pg.click('text=Share', timeout=5000)
                    with pg.expect_download(timeout=30000) as dl:
                        pg.click('text=Spreadsheet (.csv)', timeout=5000)
                    fn = f'embed-{k+1:02d}-export.csv'
                    dl.value.save_as(str(pdir / fn)); e['export_csv'] = fn
                except Exception as ex:
                    e['export_error'] = str(ex)[:200]
                say('EMBED', tag, k + 1, e['shown_as'], 'rows shown', len((e['as_shown'] or {}).get('rows', [])),
                    'rows opened', len((e['opened_all'] or {}).get('rows', [])), 'clicks', clicks, 'csv', e.get('export_csv', e.get('export_error')))
            except Exception as ex:
                e['error'] = str(ex)[:300]; say('EMBED FAILED', tag, k + 1, ex)
        page['images'] = imgs; page['embeds'] = embeds
        (pdir / 'page.json').write_text(json.dumps(page, indent=1), encoding='utf-8')
        say('PAGE', tag, page['title'], 'imgs', len(imgs), 'embeds', len(embeds))
    br.close()
if shard == 0: (out / 'pages.json').write_text(json.dumps([{k: v for k, v in pg_.items() if k not in ('embeds', 'images')} for pg_ in pages], indent=1), encoding='utf-8')
say('DONE')
