#!/usr/bin/env python3
"""Rebuild a course's six Study Guide PDFs ("Download PDF") from the current pages and put them on R2 (Dec 14 2026).

Same PDF as scripts/build-courses.py --pdf makes (the method behind Calculus I, #648): the course page printed by headless
Chrome with every section open and the plain equation lines kept as the selectable text layer. Run by
.github/workflows/study-guide.yml, so no PDF enters the repo and nobody needs the R2 token on their own machine.

For each language it:
  1. prints <lang>/<Page> to /tmp/<stem>_Study_Guide[_lang].pdf;
  2. uploads it to savingplanets-media as courses/<stem>_Study_Guide[_lang].<sha12>.pdf (content-hashed, immutable
     cache header, upload only, size checked);
  3. updates courses/<stem>_Study_Guide[_lang].pdf in assets/data/media-manifest.json;
  4. points the page's Download PDF link at the new address (the old hashed file stays on R2).
Usage: python3 scripts/study-guide-r2.py <Page.html> [--dry-run]   (--dry-run builds the PDFs and prints, no upload)
"""
import hashlib
import json
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BUCKET = 'savingplanets-media'
PUBLIC = 'https://media.savingplanets.com/'
CACHE = 'public, max-age=31536000, immutable'
MANIFEST = 'assets/data/media-manifest.json'
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']


def make_pdf(page, lang):
    """scripts/build-courses.py make_pdf, for one page."""
    stem = page[:-5]
    out = f'/tmp/{stem}_Study_Guide' + ('' if lang == 'en' else '_' + lang) + '.pdf'
    src = page if lang == 'en' else f'{lang}/{page}'
    folder = os.path.dirname(src) or '.'
    tmp = os.path.join(folder, '_pdf_' + page)
    html = open(src, encoding='utf8').read().replace('<details', '<details open')
    html = html.replace('</head>', '<style>@media print{.crs-eqtext{display:block!important;visibility:visible!important}}</style></head>', 1)
    open(tmp, 'w', encoding='utf8').write(html)
    if os.path.exists(out):
        os.remove(out)
    cmd = ['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage', '--no-first-run',
           '--no-pdf-header-footer', f'--print-to-pdf={os.path.abspath(out)}', 'file://' + os.path.abspath(tmp)]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        last = -1
        for _ in range(480):
            if os.path.exists(out):
                size = os.path.getsize(out)
                if size > 2000 and size == last:
                    break
                last = size
            if proc.poll() is not None and os.path.exists(out):
                break
            time.sleep(0.5)
    finally:
        proc.kill()
        proc.wait(timeout=5)
        os.remove(tmp)
    if not os.path.exists(out) or os.path.getsize(out) < 2000:
        raise SystemExit(f'PDF failed for {src}')
    return out


def main():
    page = sys.argv[1]
    dry = '--dry-run' in sys.argv
    from pypdf import PdfReader
    stem = page[:-5] + '_Study_Guide'
    endpoint = os.environ.get('R2_ENDPOINT', '')
    man = json.load(open(MANIFEST, encoding='utf8'))
    for lang in LANGS:
        suf = '' if lang == 'en' else '_' + lang
        path = make_pdf(page, lang)
        data = open(path, 'rb').read()
        sha = hashlib.sha256(data).hexdigest()
        key = f'courses/{stem}{suf}.{sha[:12]}.pdf'
        text = ''.join(p.extract_text() or '' for p in PdfReader(path).pages)
        pages = len(PdfReader(path).pages)
        stale = [w for w in ('could not be retrieved', 'n’a pas pu être récupéré') if w in text]
        print(lang, len(data), 'bytes', pages, 'pages ->', key, ('STALE: ' + ', '.join(stale)) if stale else '')
        if dry:
            continue
        subprocess.run(['aws', 's3', 'cp', path, f's3://{BUCKET}/{key}', '--endpoint-url', endpoint, '--only-show-errors',
                        '--content-type', 'application/pdf', '--cache-control', CACHE], check=True)
        out = subprocess.run(['aws', 's3api', 'head-object', '--bucket', BUCKET, '--key', key, '--endpoint-url', endpoint,
                              '--query', 'ContentLength', '--output', 'text'], check=True, capture_output=True, text=True).stdout.strip()
        assert out == str(len(data)), f'size mismatch for {key}: R2 {out}, local {len(data)}'
        mk = f'courses/{stem}{suf}.pdf'
        old = man.get(mk, {}).get('url')
        man[mk] = {'url': PUBLIC + key, 'key': key, 'bytes': len(data), 'sha256': sha, 'type': 'application/pdf'}
        p = page if lang == 'en' else f'{lang}/{page}'
        s = open(p, encoding='utf8').read()
        if old and s.count(old) >= 1:
            open(p, 'w', encoding='utf8').write(s.replace(old, PUBLIC + key))
        else:  # Dec 15 2026: courses without guide PDFs on the page; the PDF is made on request, the address goes to the requester
            print(f'{p}: no Download PDF link on the page (on-request PDF): {PUBLIC + key}')
    if not dry:
        raw = open(MANIFEST, encoding='utf8').read()
        keys = list(json.loads(raw))
        order = dict(sorted(man.items())) if keys == sorted(keys) else man
        with open(MANIFEST, 'w', encoding='utf8') as f:
            json.dump(order, f, indent=1, ensure_ascii=False)
            if raw.endswith('\n'):
                f.write('\n')


if __name__ == '__main__':
    main()
