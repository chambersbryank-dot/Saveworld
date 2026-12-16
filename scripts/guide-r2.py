#!/usr/bin/env python3
"""Upload a course's Solving Guide PDFs to R2 from GitHub Actions (Dec 14 2026). Used by .github/workflows/course-guide.yml.

Reads the six PDFs that scripts/tplus-solving-guide.py <cid> just built (assets/courses/<Page>_Solving_Guide[_lang].pdf)
and copies each to savingplanets-media under a content-hashed key, courses/<Page>_Solving_Guide[_lang].<sha12>.pdf,
with the same immutable cache header as scripts/r2-upload.py. Upload only: hashed names never overwrite or delete anything.
Each upload is checked (R2 size = local size). Then it writes:
  - scripts/courses/<cid>_plus/guide_urls.json   {lang: [url, pages]}, which the page builders read for the guide card;
  - the matching entries in assets/data/media-manifest.json (same fields and formatting as scripts/r2-upload.py).
Credentials come from the workflow (repo secrets R2_ACCESS_KEY_ID / R2_SECRET_ACCESS_KEY, endpoint in R2_ENDPOINT).
Usage: python3 scripts/guide-r2.py <cid> [--dry-run]"""
import hashlib
import json
import os
import subprocess
import sys

from pypdf import PdfReader

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BUCKET = 'savingplanets-media'
PUBLIC = 'https://media.savingplanets.com/'
CACHE = 'public, max-age=31536000, immutable'
MANIFEST = 'assets/data/media-manifest.json'
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']


def main():
    cid = sys.argv[1]
    dry = '--dry-run' in sys.argv
    sys.argv = [sys.argv[0]]
    import importlib.util
    spec = importlib.util.spec_from_file_location('tsg', os.path.join(ROOT, 'scripts', 'tplus-solving-guide.py'))
    tsg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tsg)
    stem = tsg.COURSES[cid]['page'][:-5] + '_Solving_Guide'
    endpoint = os.environ.get('R2_ENDPOINT', '')
    man = json.load(open(MANIFEST, encoding='utf8'))
    urls = {}
    for lang in LANGS:
        suf = '' if lang == 'en' else '_' + lang
        path = f'assets/courses/{stem}{suf}.pdf'
        data = open(path, 'rb').read()
        sha = hashlib.sha256(data).hexdigest()
        key = f'courses/{stem}{suf}.{sha[:12]}.pdf'
        pages = len(PdfReader(path).pages)
        print(lang, path, len(data), 'bytes', pages, 'pages ->', key)
        if not dry:
            subprocess.run(['aws', 's3', 'cp', path, f's3://{BUCKET}/{key}', '--endpoint-url', endpoint, '--only-show-errors',
                            '--content-type', 'application/pdf', '--cache-control', CACHE], check=True)
            out = subprocess.run(['aws', 's3api', 'head-object', '--bucket', BUCKET, '--key', key, '--endpoint-url', endpoint,
                                  '--query', 'ContentLength', '--output', 'text'], check=True, capture_output=True, text=True).stdout.strip()
            assert out == str(len(data)), f'size mismatch for {key}: R2 {out}, local {len(data)}'
        urls[lang] = [PUBLIC + key, pages]
        man[f'courses/{stem}{suf}.pdf'] = {'url': PUBLIC + key, 'key': key, 'bytes': len(data), 'sha256': sha, 'type': 'application/pdf'}
    if dry:
        return
    with open(f'scripts/courses/{cid}_plus/guide_urls.json', 'w', encoding='utf8') as f:
        json.dump(urls, f, ensure_ascii=False, indent=1)
        f.write('\n')
    with open(MANIFEST, 'w', encoding='utf8') as f:
        json.dump(dict(sorted(man.items())), f, indent=1, ensure_ascii=False)
        f.write('\n')


if __name__ == '__main__':
    main()
