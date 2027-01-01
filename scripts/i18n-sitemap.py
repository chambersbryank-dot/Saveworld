"""Rebuild sitemap.xml from the pages on disk (Oct 16 SEO pass; replaces the i18n/pages.txt-only version).
Every indexable page in en, fr, es, ar, it, he gets a <url> with xhtml:link hreflang alternates for exactly the
language versions that exist (+ x-default = English). <lastmod> records the last verified substantive
page change, not shared navigation, shared stylesheet/runtime cache-busting, generated shared critical/layout CSS, copyright-only edits or
head keyword-tag maintenance. Unknown dates are omitted.
Skipped: redirect stubs (meta refresh), robots
noindex pages, 404, and Search Console verification files. index.html is listed at its directory URL. Idempotent;
other generators may still append entries, this one runs last. The Pages deploy workflow runs it before upload
(full git history required)."""
import glob, os, re, subprocess, datetime, hashlib, json
from functools import lru_cache
from contextlib import contextmanager
from teacher_sheet_release import pdf_sitemap_eligible
SITE = 'https://www.savingplanets.com/'; LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
SKIP = re.compile(r'^(?:(?:google|yandex_)[0-9a-f]+|404|offline|GLOBE_Review|Style_Options)\.html$')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
URL_LIMIT, BYTE_LIMIT = 50000, 50 * 1024 * 1024
def url(l, b): return SITE + ('' if l == 'en' else l + '/') + ('' if b == 'index.html' else b)
def path(l, b): return b if l == 'en' else f'{l}/{b}'
def indexable(f):
    if SKIP.match(os.path.basename(f)): return False
    with open(f, encoding='utf8') as source:
        head = source.read().split('</head>')[0]
    if 'http-equiv="refresh"' in head: return False
    m = re.search(r'<meta name="robots" content="([^"]*)"', head) or re.search(r'<meta content="([^"]*)" name="robots"', head)
    return not (m and 'noindex' in m.group(1).replace(' ', '').lower())
def dirty_paths():
    """Path names with uncommitted changes. In porcelain -z, rename target comes first."""
    r = subprocess.run(['git', 'status', '--porcelain', '-z', '--untracked-files=all'], capture_output=True, text=True)
    if r.returncode != 0: return set()
    parts = r.stdout.split('\0')
    out, i = set(), 0
    while i < len(parts):
        rec = parts[i]; i += 1
        if not rec: continue
        status, path_ = rec[:2], rec[3:] if len(rec) >= 3 else rec
        if 'R' in status or 'C' in status:
            if i < len(parts): i += 1  # consume original path
        out.add(path_)
    return out
def commit_date(p):
    """Committer date of the last commit that touched p. Empty when git has no history for it."""
    r = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', p], capture_output=True, text=True)
    line = (r.stdout or '').strip().splitlines()
    return p, line[0] if line and DATE_RE.match(line[0]) else None
# Do not infer that all HTML pages changed because a common navigation or cache version did.
# Preserve everything else (including inline illustrations, visible text, links, metadata,
# JSON-LD and substantive scripts). This conservative comparison may retain a date for an
# unknown cosmetic change, but cannot erase a real content change just to suppress a date.
TOPNAV_RE = re.compile(rb'<nav\b[^>]*\bid\s*=\s*(["\'])topnav\1[^>]*>.*?</nav\s*>', re.I | re.S)
STYLESHEET_RE = re.compile(rb'<link\b[^>]*>', re.I)
# These IDs are generated shared layout/critical CSS, never page lesson content.
SHARED_STYLE_RE = re.compile(rb'<style\b[^>]*\bid\s*=\s*(["\'])(?:crit|af-gutter)\1[^>]*>.*?</style\s*>', re.I | re.S)
REL_STYLESHEET_RE = re.compile(rb'\brel\s*=\s*(["\'])stylesheet\1', re.I)
SCRIPT_TAG_RE = re.compile(rb'<script\b[^>]*>', re.I)
SHARED_SCRIPT_VERSION_RE = re.compile(rb'(\bsrc\s*=\s*["\'](?:\.\./)?(?:site|footer-v2)\.js\?v=)[^"\'&#]+', re.I)
CSS_VERSION_RE = re.compile(rb'(\bhref\s*=\s*["\'][^"\'?#]+\.css\?v=)[^"\'&#]+', re.I)
FOOTER_RE = re.compile(rb'<footer\b[^>]*>.*?</footer\s*>', re.I | re.S)
FOOTER_NAV_RE = re.compile(rb'<p\b[^>]*\bclass\s*=\s*(["\'])footer-links\1[^>]*>.*?</p\s*>', re.I | re.S)
COPYRIGHT_RE = re.compile(rb'(?:\xc2\xa9|&copy;|&#169;)\s*20\d{2}(?=\s+Saving Planets)', re.I)
# Ignore only head meta keywords (including old duplicate tags). They are not
# lesson content. Keep other metadata, link targets, inline scripts and comments
# exact, even if they contain text that looks like a keywords tag.
HEAD_RE = re.compile(rb'<head\b[^>]*>.*?</head\s*>', re.I | re.S)
HEAD_TOKEN_RE = re.compile(
    rb'''<!--.*?-->|<(script|style|title|textarea)\b[^>]*>.*?</\1\s*>|'''
    rb'''<meta\b(?:[^>"']|"[^"]*"|'[^']*')*>[ \t\r\n\f]*''',
    re.I | re.S)
META_ATTRIBUTE_RE = re.compile(
    rb'''\s+([^\s=/<>"']+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'<>='`]+)))?''',
    re.I)


def normalize_head_keywords(match):
    def token(m):
        tag = m.group()
        if not re.match(rb'<meta\b', tag, re.I):
            return tag
        names = [next((v.lower() for v in a[1:] if v), b'')
                 for a in META_ATTRIBUTE_RE.findall(tag[5:])
                 if a[0].lower() == b'name']
        return b'' if names == [b'keywords'] else tag
    return HEAD_TOKEN_RE.sub(token, match.group())


MAX_HISTORY_COMMITS = 500
COURSE_BANK_RE = re.compile(rb'assets/courses/[a-z0-9_-]+/u[0-9]+\.(?:en|fr|es|ar|it|he)\.json')


def significant_signature(raw):
    """Exact bytes except known common, non-content changes; do not strip body text."""
    # Require the one known shared nav, and decline to normalize unexpected nested markup.
    matches = list(TOPNAV_RE.finditer(raw))
    if len(matches) == 1 and not re.search(rb'<nav\b', matches[0].group()[1:], re.I):
        raw = TOPNAV_RE.sub(b'<nav id="topnav"></nav>', raw, count=1)
    def stylesheet(m):
        tag = m.group()
        return CSS_VERSION_RE.sub(rb'\1VERSION', tag) if REL_STYLESHEET_RE.search(tag) else tag
    raw = STYLESHEET_RE.sub(stylesheet, raw)
    # The shared site.js and footer-v2.js runtimes are cache-busted sitewide.
    # Do not normalize page-specific script URLs or inline lesson code.
    raw = SCRIPT_TAG_RE.sub(lambda m: SHARED_SCRIPT_VERSION_RE.sub(rb'\1VERSION', m.group()), raw)
    raw = HEAD_RE.sub(normalize_head_keywords, raw, count=1)
    raw = SHARED_STYLE_RE.sub(lambda m: m.group().split(b'>', 1)[0] + b'></style>', raw)
    # Only the explicit shared footer-links navigation is non-page content;
    # leave individual source/credit/rights sections and all other footer prose intact.
    raw = FOOTER_RE.sub(lambda m: COPYRIGHT_RE.sub(b'COPYRIGHT-YEAR', FOOTER_NAV_RE.sub(b'<p class="footer-links"></p>', m.group())), raw)
    return hashlib.sha256(raw).digest()


@contextmanager
def git_blob_reader():
    """One git process; compare raw historical blobs without spawning thousands of git show calls."""
    proc = subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    def read_blob(ref):
        proc.stdin.write(ref.encode('utf-8') + b'\n')
        proc.stdin.flush()
        head = proc.stdout.readline().split()
        if len(head) == 2 and head[1] == b'missing': return None
        if len(head) != 3 or head[1] != b'blob':
            raise RuntimeError('Unexpected git cat-file result for ' + ref)
        size = int(head[2]); data = proc.stdout.read(size)
        if len(data) != size or proc.stdout.read(1) != b'\n':
            raise RuntimeError('Short git cat-file result for ' + ref)
        return data
    try:
        yield read_blob
    finally:
        proc.stdin.close()
        proc.stdout.close()
        if proc.wait() != 0:
            raise RuntimeError('git cat-file failed')


def bank_signature(raw):
    """Quiz and flashcard banks are substantive content; ignore JSON whitespace/key order."""
    try:
        raw = json.dumps(json.loads(raw), sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf8')
    except (ValueError, TypeError):
        pass  # Include malformed/unexpected content changes rather than hiding them.
    return hashlib.sha256(raw).digest()


def explicit_banks(page_paths):
    """Only actual existing language-specific unit JSON explicitly referenced by a page."""
    dependencies = {}
    for p in page_paths:
        with open(p, 'rb') as f: refs = set(COURSE_BANK_RE.findall(f.read()))
        refs = {x.decode('ascii') for x in refs if os.path.isfile(x.decode('ascii'))}
        if refs: dependencies[p] = refs
    return dependencies


def history_dates(paths, today):
    """Date the first substantively different version on mainline history.

    Stream raw tree changes from first-parent history: a shared update can change
    thousands of files, but each old/new Git object only needs hashing once. Cap
    the scan; if an older date is beyond the known history, omit it. Never date
    a shallow boundary as the page's creation.
    """
    shallow = subprocess.run(['git', 'rev-parse', '--is-shallow-repository'], capture_output=True, text=True, check=True)
    boundaries = set()
    if shallow.stdout.strip() == 'true':
        msg = 'i18n-sitemap: checkout is shallow; lastmod needs full history (checkout fetch-depth: 0)'
        if os.environ.get('GITHUB_ACTIONS'): raise SystemExit(msg)
        print(msg)
        shallow_path = subprocess.check_output(['git', 'rev-parse', '--git-path', 'shallow'], text=True).strip()
        if os.path.exists(shallow_path):
            with open(shallow_path, encoding='utf8') as sf:
                boundaries = set(sf.read().split())
    dependencies = explicit_banks(paths)
    remaining = set(paths) | set().union(*dependencies.values()); dates = {}
    # A dirty generated HTML file only earns today's date if substantive bytes changed.
    dirty = dirty_paths() & remaining
    with git_blob_reader() as read_blob:
        @lru_cache(maxsize=16384)
        def sig(ref, is_html):
            raw = read_blob(ref)
            return (significant_signature(raw) if is_html else bank_signature(raw)) if raw is not None else None
        for p in sorted(dirty):
            is_html = p.endswith('.html')
            before = sig('HEAD:' + p, is_html)
            with open(p, 'rb') as f:
                after = (significant_signature if is_html else bank_signature)(f.read())
            if before is None or before != after:
                dates[p] = today; remaining.remove(p)
        patterns = [':(glob)*.html'] + [f':(glob){l}/*.html' for l in LANGS if l != 'en']
        if dependencies: patterns.append(':(glob)assets/courses/*/u*.*.json')
        cmd = ['git', '-c', 'core.quotePath=false', 'log', '--first-parent', '--raw', '--no-abbrev',
               '--no-renames', f'--max-count={MAX_HISTORY_COMMITS}', '--format=@@%H %cs', '--'] + patterns
        history = subprocess.Popen(cmd, stdout=subprocess.PIPE, text=True, encoding='utf8')
        stopped = False
        try:
            commit, date = '', ''
            for line in history.stdout:
                if line.startswith('@@'):
                    commit, date = line[2:].strip().split(' ', 1)
                    continue
                if not line.startswith(':') or '\t' not in line: continue
                info, p = line.rstrip('\n').split('\t', 1)
                if p not in remaining: continue
                fields = info[1:].split()
                if len(fields) != 5 or not DATE_RE.fullmatch(date) or date > today:
                    remaining.remove(p); continue
                oldsha, newsha, kind = fields[2:5]
                if not any(c != '0' for c in newsha): continue
                if commit in boundaries:
                    remaining.remove(p)  # Older origin unknown; never invent a date.
                elif not any(c != '0' for c in oldsha):
                    if kind == 'A': dates[p] = date
                    remaining.remove(p)
                elif oldsha != newsha:
                    is_html = p.endswith('.html')
                    oldsig, newsig = sig(oldsha, is_html), sig(newsha, is_html)
                    if oldsig is None or newsig is None:
                        remaining.remove(p)
                    elif oldsig != newsig:
                        dates[p] = date; remaining.remove(p)
                if not remaining:
                    stopped = True; history.terminate(); break
        finally:
            history.stdout.close()
            rc = history.wait()
            if rc != 0 and not stopped:
                raise RuntimeError('git log failed for content dates')
    # A known bank edit is meaningful to the page even if its HTML did not change.
    for p, refs in dependencies.items():
        latest = max((dates[r] for r in refs if r in dates), default='')
        if latest > dates.get(p, ''): dates[p] = latest
    page_dates = {p: dates[p] for p in paths if p in dates}
    print(f'i18n-sitemap: verified page dates {len(page_dates)}/{len(paths)}; {len(paths)-len(page_dates)} omitted')
    return page_dates


def stamp(date):
    return f'<lastmod>{date}</lastmod>' if date and DATE_RE.fullmatch(date) else ''


def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    today = datetime.date.today().isoformat()
    have = {}
    page_paths = []
    for l in LANGS:
        files = [f for f in glob.glob(path(l, '*.html')) if indexable(f)]
        have[l] = {os.path.basename(f) for f in files}
        page_paths.extend(files)
    try:
        dates = history_dates(page_paths, today)
    except SystemExit:
        raise
    except Exception as e:
        print('i18n-sitemap: git lastmod failed:', e)
        if os.environ.get('GITHUB_ACTIONS'): raise
        dates = {}
    bases = sorted(set().union(*have.values()), key=lambda b: (b != 'index.html', b.lower()))
    rows = []
    for l in LANGS:
        for b in bases:
            if b not in have[l]: continue
            ls = [x for x in LANGS if b in have[x]]
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{url(x, b)}"/>' for x in ls)
            if 'en' in ls: alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("en", b)}"/>'
            rows.append((l, f'  <url><loc>{url(l, b)}</loc>{alts}{stamp(dates.get(path(l, b)))}</url>\n'))
    # One sitemap per language, plus a sitemap index at sitemap.xml.
    # Google: https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps
    # Bing reads the same sitemap index and lastmod: https://www.bing.com/webmasters/help/sitemaps-3b5cf6ed
    head = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    index = ['<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n']
    n = 0
    for l in LANGS:
        body = ''.join(row for lang, row in rows if lang == l)
        name = f'sitemap-{l}.xml'
        doc = head + body + '</urlset>\n'
        raw = doc.encode('utf-8')
        nloc = body.count('<loc>')
        if nloc > URL_LIMIT or len(raw) > BYTE_LIMIT:
            raise SystemExit(f'i18n-sitemap: {name} exceeds sitemap limits ({nloc} urls, {len(raw)} bytes)')
        old = open(name, encoding='utf8').read() if os.path.exists(name) else ''
        if doc != old: open(name, 'w', encoding='utf8').write(doc)
        # Index lastmod describes modification of the child XML, not the newest page.
        # Deployment does not persist a trustworthy child generation timestamp.
        index.append(f'  <sitemap><loc>{SITE}{name}</loc></sitemap>\n')
        n += nloc
        print(f'  {name} {nloc} urls')
    # Teacher PDFs are separate URLs. Include only eligible releases, not publicly reachable drafts.
    # Direct PDF links remain available for review. Exclusion here alone does not prohibit indexing.
    all_pdfs = sorted(glob.glob('assets/teacher-sheets/*.pdf'))
    pdfs = [f for f in all_pdfs if pdf_sitemap_eligible(f)]
    print(f'  teacher PDFs: {len(pdfs)} listed, {len(all_pdfs)-len(pdfs)} draft/unverified excluded')
    if pdfs:
        st = subprocess.run(['git', 'status', '--porcelain', '--', 'assets/teacher-sheets'], capture_output=True, text=True).stdout
        dirty_pdf = {ln[3:].strip() for ln in st.splitlines()}
        body, last = '', '0000-00-00'
        for f in pdfs:
            d = today if f in dirty_pdf else commit_date(f)[1]
            if d and d <= today: last = max(last, d)
            body += f'  <url><loc>{SITE}{f}</loc>{stamp(d if d and d <= today else None)}</url>\n'
        name = 'sitemap-teacher-sheets.xml'
        doc = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + '</urlset>\n'
        old = open(name, encoding='utf8').read() if os.path.exists(name) else ''
        if doc != old: open(name, 'w', encoding='utf8').write(doc)
        index.append(f'  <sitemap><loc>{SITE}{name}</loc></sitemap>\n')
        print(f'  {name} {len(pdfs)} PDFs lastmod {last}')
    elif os.path.exists('sitemap-teacher-sheets.xml'):
        os.remove('sitemap-teacher-sheets.xml')
    index.append('</sitemapindex>\n')
    idx = ''.join(index)
    old = open('sitemap.xml', encoding='utf8').read() if os.path.exists('sitemap.xml') else ''
    if idx != old: open('sitemap.xml', 'w', encoding='utf8').write(idx)
    print(f'i18n-sitemap: {n} URLs in {len(LANGS)} language sitemaps')


if __name__ == '__main__':
    main()
