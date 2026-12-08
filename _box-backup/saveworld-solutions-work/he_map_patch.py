import re, json, sys, importlib.util
sys.argv = ['x', sys.argv[1] if len(sys.argv) > 1 else 'a']
spec = importlib.util.spec_from_file_location('b', 'scripts/batch-1206.py'); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
b.merge_i18n() if False else None
tr = json.load(open('i18n/he.json', encoding='utf8'))
en = open('World_Map.html', encoding='utf8').read()
he = open('he/World_Map.html', encoding='utf8').read()
# strip old New tags in he map
he = re.sub(r'<p class="sol-badges"><span class="status-badge status-new"[^>]*>[^<]*</span></p>', '', he)
hubn = {'forests': 'יערות', 'lakes': 'אגמים', 'ocean': 'אוקיינוס', 'rivers': 'נהרות', 'polar': 'הקטבים'}
for p in b.PAGES:
    if f'href="{p["file"]}"' in he:
        continue
    m = re.search(r'<li data-cat="[^"]+" data-hub="[^"]+"><a href="' + re.escape(p['file']) + r'">.*?</li>', en)
    assert m, p['file']
    li = m.group(0)
    nxt = re.match(r'<li[^>]*>.*?(?:<a href="([^"]+)"|data-url="([^"]+)")', en[m.end():])
    anchor = (nxt.group(1) or nxt.group(2)) if nxt else None
    t = tr.get(p['title'], p['title'])
    st = 'פתרון אפשרי באופק' if p.get('horizon') else 'פעיל עכשיו'
    li = re.sub(r'>[^<]*</a>', '>' + b.E(t) + '</a>', li, count=1)
    li = re.sub(r'(<span class="wm-badge [^"]+">)[^<]*', lambda x: x.group(1) + st, li)
    li = re.sub(r'(<span class="wm-hubn">)[^<]*', lambda x: x.group(1) + hubn[p['hub']], li)
    pos = -1
    if anchor:
        for cand in (f'href="{anchor}"', f'href="../{anchor}"', f'data-url="{anchor}"'):
            pos = he.find(cand)
            if pos > 0:
                break
    assert pos > 0, anchor
    k = he.rfind('<li data-cat', 0, pos)
    he = he[:k] + li + he[k:]
    print('he map +', p['file'], 'before', anchor)
open('he/World_Map.html', 'w', encoding='utf8').write(he)
