#!/usr/bin/env python3
"""Film posters and facts for course films (Dec 15 2026, owner OK). Run by .github/workflows/film-posters.yml.

    python3 scripts/film-posters.py ID [ID ...]      (needs open internet: GitHub Actions, not the agent sandbox)

For each YouTube ID:
  * reads the title (YouTube oEmbed), and the length and upload date (YouTube Data API v3, if the repo secret
    YOUTUBE_API_KEY is set; otherwise they are left empty and reported, never guessed);
  * downloads the video's own thumbnail (hqdefault, 480×360) and saves it as a WebP in _posters/<ID>.webp
    (the workflow uploads it to R2 at courses/posters/<ID>.webp; _posters/ is never committed);
  * adds the poster to assets/data/media-manifest.json (url, key, bytes, sha256, type, width, height);
  * records the facts in scripts/courses/film_meta.json: {ID: {title, seconds, length, upload_date, channel, read}}.

Nothing is guessed: a fact that can't be read is left empty and named in the run summary.
"""
import datetime
import hashlib
import html as html_mod
import io
import json
import os
import re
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


def facts(vid):
    """Title from YouTube's public oEmbed; length and upload date from the official YouTube Data API v3 when the repo
    secret YOUTUBE_API_KEY is set. YouTube asks GitHub's machines to sign in on its watch pages, and that check is not
    worked around: without the key, length and upload date stay empty (None) and the run says so."""
    o = json.loads(get(f'https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={vid}&format=json'))
    f = {'title': o['title'], 'channel': o.get('author_name', ''), 'seconds': None, 'upload_date': None, 'source': 'oEmbed'}
    key = os.environ.get('YOUTUBE_API_KEY')
    if key:
        d = json.loads(get(f'https://www.googleapis.com/youtube/v3/videos?part=snippet,contentDetails&id={vid}&key={key}'))
        it = d['items'][0]
        m = re.fullmatch(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', it['contentDetails']['duration'])
        dd, h, mi, se = (int(x or 0) for x in m.groups())
        f.update(title=it['snippet']['title'], seconds=((dd * 24 + h) * 60 + mi) * 60 + se,
                 upload_date=it['snippet']['publishedAt'][:10], source='YouTube Data API')
    return f


def length(s):
    if s is None:
        return None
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
        f = facts(vid)
        data = poster(vid)
        key = f'courses/posters/{vid}.webp'
        man[key] = {'url': f'https://media.savingplanets.com/{key}', 'key': key, 'bytes': len(data),
                    'sha256': hashlib.sha256(data).hexdigest(), 'type': 'image/webp', 'width': 480, 'height': 360}
        src = f.pop('source')
        old = meta.get(vid, {})
        for k in ('seconds', 'upload_date'):  # keep facts already filled in by hand when the API is not available
            if f[k] is None and old.get(k) is not None:
                f[k] = old[k]
        meta[vid] = dict(f, length=length(f['seconds']), read=f'{today} ({src})')
        need = [k for k in ('seconds', 'upload_date') if f[k] is None]
        print(f'- {vid}: "{f["title"]}", length {length(f["seconds"]) or "NOT READ"}, uploaded {f["upload_date"] or "NOT READ"}, '
              f'poster {len(data)} bytes' + (f' (needs {" and ".join(need)}: add the YOUTUBE_API_KEY secret, or fill them in scripts/courses/film_meta.json)' if need else ''))
    out = json.dumps(man, ensure_ascii=False, indent=1) + ('\n' if raw.endswith('\n') else '')
    open(MANIFEST, 'w', encoding='utf8').write(out)
    json.dump(dict(sorted(meta.items())), open(META, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    open(META, 'a', encoding='utf8').write('\n')


if __name__ == '__main__':
    main(sys.argv[1:])
