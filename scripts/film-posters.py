#!/usr/bin/env python3
"""Film posters and facts for course films (Dec 15 2026, owner OK). Run by .github/workflows/film-posters.yml.

    python3 scripts/film-posters.py ID [ID ...]      (needs open internet: GitHub Actions, not the agent sandbox)

For each YouTube ID:
  * reads the title, length and upload date as YouTube shows them (yt-dlp; if YouTube refuses it, the watch page's own data);
  * downloads the video's own thumbnail (hqdefault, 480×360) and saves it as a WebP in _posters/<ID>.webp
    (the workflow uploads it to R2 at courses/posters/<ID>.webp; _posters/ is never committed);
  * adds the poster to assets/data/media-manifest.json (url, key, bytes, sha256, type, width, height);
  * records the facts in scripts/courses/film_meta.json: {ID: {title, seconds, length, upload_date, channel, read}}.

Stops with a clear message if any fact can't be read, so nothing is guessed.
"""
import datetime
import hashlib
import html as html_mod
import io
import json
import os
import re
import subprocess
import sys
import urllib.request

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, 'assets', 'data', 'media-manifest.json')
META = os.path.join(ROOT, 'scripts', 'courses', 'film_meta.json')
OUT = os.path.join(ROOT, '_posters')
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36',
      'Accept-Language': 'en-US,en;q=0.9'}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def facts_ytdlp(vid):
    r = subprocess.run(['yt-dlp', '--skip-download', '--dump-json', '--no-warnings', f'https://www.youtube.com/watch?v={vid}'],
                       capture_output=True, text=True, timeout=180)
    if r.returncode:
        raise RuntimeError(r.stderr.strip()[-300:])
    d = json.loads(r.stdout)
    up = d.get('upload_date')  # YYYYMMDD
    return {'title': d['title'], 'seconds': int(d['duration']), 'upload_date': f'{up[:4]}-{up[4:6]}-{up[6:]}',
            'channel': d.get('channel') or d.get('uploader') or ''}


def facts_page(vid):
    html = get(f'https://www.youtube.com/watch?v={vid}&hl=en').decode('utf8', 'replace')
    secs = re.search(r'"lengthSeconds":"(\d+)"', html)
    date = re.search(r'"(?:uploadDate|publishDate)":"(\d{4}-\d{2}-\d{2})', html)
    title = re.search(r'<meta name="title" content="([^"]*)"', html) or re.search(r'<meta property="og:title" content="([^"]*)"', html)
    chan = re.search(r'"ownerChannelName":"((?:[^"\\]|\\.)*)"', html)
    if not (secs and date and title):
        raise RuntimeError('watch page has no player data (YouTube may have asked for a sign-in)')
    return {'title': html_mod.unescape(title.group(1)), 'seconds': int(secs.group(1)), 'upload_date': date.group(1),
            'channel': json.loads(f'"{chan.group(1)}"') if chan else ''}


def length(s):
    return f'{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}' if s >= 3600 else f'{s // 60}:{s % 60:02d}'


def poster(vid):
    img = Image.open(io.BytesIO(get(f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg'))).convert('RGB')
    if img.size != (480, 360):
        img = img.resize((480, 360), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, 'WEBP', quality=80, method=6)
    data = buf.getvalue()
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, f'{vid}.webp'), 'wb').write(data)
    return data


def main(ids):
    for vid in ids:
        if not re.fullmatch(r'[A-Za-z0-9_-]{11}', vid):
            sys.exit(f'not a YouTube ID: {vid!r}')
    raw = open(MANIFEST, encoding='utf8').read()
    man = json.loads(raw)
    meta = json.load(open(META, encoding='utf8')) if os.path.exists(META) else {}
    today = datetime.date.today().isoformat()
    for vid in ids:
        try:
            f = facts_ytdlp(vid)
            how = 'yt-dlp'
        except Exception as e:  # noqa: BLE001
            print(f'{vid}: yt-dlp failed ({e}); trying the watch page')
            f = facts_page(vid)
            how = 'watch page'
        data = poster(vid)
        key = f'courses/posters/{vid}.webp'
        man[key] = {'url': f'https://media.savingplanets.com/{key}', 'key': key, 'bytes': len(data),
                    'sha256': hashlib.sha256(data).hexdigest(), 'type': 'image/webp', 'width': 480, 'height': 360}
        meta[vid] = dict(f, length=length(f['seconds']), read=f'{today} ({how})')
        print(f'{vid}: {f["title"]!r}, {length(f["seconds"])}, uploaded {f["upload_date"]}, poster {len(data)} bytes')
    out = json.dumps(man, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else '')
    open(MANIFEST, 'w', encoding='utf8').write(out)
    json.dump(dict(sorted(meta.items())), open(META, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    open(META, 'a', encoding='utf8').write('\n')


if __name__ == '__main__':
    main(sys.argv[1:])
