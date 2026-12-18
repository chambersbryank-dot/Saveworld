"""Walk a sheet's English Tes data and list the strings to translate (path, text). Same walk is used to write back."""
import json, re, sys
SKIP_KEYS = {'src', 'url', 'page', 'slug', 'license_url', 'version', 'review_required', 'extension_required', 'plan_minutes', 'cls', 'lang'}
def walk(o, path=()):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in SKIP_KEYS: continue
            yield from walk(v, path + (k,))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            top = path[0] if path else ''
            if top == 'sources' and len(path) == 2 and i != 3: continue      # title, publisher, url stay as published
            if top == 'alignment' and len(path) == 2 and i in (0, 1): continue  # code and official English wording
            if top == 'site_links' and len(path) == 2 and i == 1: continue
            if top == 'words' and len(path) == 2 and i == 2: continue
            yield from walk(v, path + (i,))
    elif isinstance(o, str):
        t = o.strip()
        if not t or re.fullmatch(r'[\[\]\d\s,.:%×=+\-−–/()°]+', t): return
        yield path, o
def get(o, path):
    for p in path: o = o[p]
    return o
def put(o, path, v):
    for p in path[:-1]: o = o[p]
    o[path[-1]] = v
if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf8'))
    for i, (p, s) in enumerate(walk(d)): print(f'{i}\t{s}')
