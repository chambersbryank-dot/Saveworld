#!/usr/bin/env python3
"""Mirror assets/og/ to savingplanets-media/assets/og/ (upload only; never deletes).

Run by .github/workflows/r2-og-sync.yml with the R2 credentials in the environment
(AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, R2_ENDPOINT). Uses the aws CLI that GitHub's runners ship.
1. Lists the objects already under assets/og/ in the bucket (key, size, ETag).
2. Uploads every local file whose MD5 or size differs, or that is missing, with its Content-Type
   and a one-day Cache-Control (page tags carry ?v=<hash>, so a changed card gets a new URL anyway).
3. Lists again and fails if any local file is missing or differs in size or MD5.
"""
import hashlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

BUCKET = 'savingplanets-media'
ROOT = 'assets/og'
ENDPOINT = os.environ['R2_ENDPOINT']
TYPES = {'.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.png': 'image/png',
         '.json': 'application/json; charset=utf-8'}
CACHE = 'public, max-age=86400'


def aws(*args):
    return subprocess.run(['aws', *args, '--endpoint-url', ENDPOINT], check=True,
                          capture_output=True, text=True).stdout


def remote():
    objs, token = {}, None
    while True:
        args = ['s3api', 'list-objects-v2', '--bucket', BUCKET, '--prefix', ROOT + '/', '--output', 'json']
        if token:
            args += ['--continuation-token', token]
        page = json.loads(aws(*args) or '{}')
        for o in page.get('Contents', []):
            objs[o['Key']] = (o['Size'], o['ETag'].strip('"'))
        token = page.get('NextContinuationToken')
        if not token:
            return objs


def local():
    files = {}
    for d, _, fs in os.walk(ROOT):
        for f in fs:
            p = os.path.join(d, f)
            b = open(p, 'rb').read()
            files[p.replace(os.sep, '/')] = (len(b), hashlib.md5(b).hexdigest())
    return files


def main():
    loc, rem = local(), remote()
    todo = sorted(k for k, v in loc.items() if rem.get(k) != v)
    print(f'{len(loc)} local files, {len(rem)} already in R2, {len(todo)} to upload')
    for k in todo:
        if os.path.splitext(k)[1].lower() not in TYPES:
            sys.exit(f'::error::no Content-Type known for {k}')

    def put(k):
        aws('s3api', 'put-object', '--bucket', BUCKET, '--key', k, '--body', k,
            '--content-type', TYPES[os.path.splitext(k)[1].lower()], '--cache-control', CACHE)

    with ThreadPoolExecutor(max_workers=8) as pool:
        for i, _ in enumerate(pool.map(put, todo), 1):
            if i % 250 == 0:
                print(f'  {i}/{len(todo)}')
    rem = remote()
    bad = [k for k, v in loc.items() if rem.get(k) != v]
    if bad:
        print('::error::not mirrored correctly: ' + ', '.join(bad[:20]) + (' ...' if len(bad) > 20 else ''))
        sys.exit(1)
    total = sum(v[0] for v in loc.values())
    print(f'OK: all {len(loc)} files ({total / 1e6:.1f} MB) match in {BUCKET}/{ROOT}/')


if __name__ == '__main__':
    main()
