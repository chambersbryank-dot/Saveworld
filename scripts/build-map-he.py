#!/usr/bin/env python3
"""Oct 17: Hebrew World Map data. build-map.py only builds public languages, and he/World_Map.html is made by
i18n-build from the English page (whose data-src is a root-relative path that breaks under he/).
Writes assets/data/map.he.json from map.en.json, translating UI strings, hub/solution names, summaries and
pin labels through i18n/he.json (English kept where no translation exists), then points he/World_Map.html at it.
Run after i18n-build.py he (and after build-map.py, which refreshes map.en.json)."""
import json, os, re
import langs as L10N
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
if not os.path.exists('he/World_Map.html'): raise SystemExit('build-map-he: no he/World_Map.html, skipped')
M = json.load(open('i18n/he.json', encoding='utf8'))
def t(s):
    if not isinstance(s, str): return s
    if s in M: return M[s]
    if '— ' + s in M: return M['— ' + s][2:]
    return s
d = json.load(open('assets/data/map.en.json', encoding='utf8'))
d['lang'] = 'he'
d['ui'] = {k: t(v) for k, v in d['ui'].items()}
d['ui'].update({
    'allcat': 'הכל', 'rivers': 'נהרות', 'lakes': 'אגמים', 'oceans': 'אוקיינוסים', 'land': 'יבשה',
    'polar': 'הקטבים', 'defense': 'הגנה פלנטרית', 'observe': 'תצפית על כדור הארץ', 'weather': 'מזג אוויר בחלל',
    'disposal': 'סילוק פסולת חלל', 'space': 'חלל',
    'byline': 'נוצר על ידי המייסד ו-SI.',
    'zoomIn': 'הגדלה', 'zoomOut': 'הקטנה', 'zoomFit': 'התאמה לכוכב',
    'smallerMap': 'מפה קטנה יותר', 'largerMap': 'מפה גדולה יותר', 'mapControls': 'גודל המפה',
    'earthAlt': 'מפה שטוחה ופוטוריאליסטית של כדור הארץ, NASA Blue Marble Next Generation',
})
for h in d['hubs']: h['n'] = t(h['n'])
for s in d['sols']:
    for k in ('n', 'hn', 's'): s[k] = t(s.get(k))
    ps = s.get('p', []); j = '— ' + '; '.join(p.get('label', '') for p in ps); hj = M.get(j, '')[2:].split('; ')
    for i, p in enumerate(ps): p['label'] = hj[i] if len(hj) == len(ps) and j in M else t(p.get('label'))
for site in d['sites']: site['name'] = t(site['name'])
json.dump(d, open('assets/data/map.he.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
f = 'he/World_Map.html'; h = open(f, encoding='utf8').read()
h2 = re.sub(r'data-src="(?:\.\./)?assets/data/map\.[a-z]+\.json(?:\?v=[^"]*)?', 'data-src="../assets/data/map.he.json?v=20261219rw', h)
h2 = re.sub(r'map\.css\?v=[^"\']+', 'map.css?v=20261219rw', h2)
h2 = re.sub(r'map\.js\?v=[^"\']+', 'map.js?v=20261219rw', h2)
# Oct 20 (daily numbers check): the h1 + JSON-LD name came from i18n-build of the English page, i.e. the previous sync's count and,
# with no exact TM entry, in English ('Our 212 solutions around the world' while the site had 231). Live count + the he template.
n_sol = len(re.findall(r'<article class="card sol-card"', open('Solutions.html', encoding='utf8').read()))
tpl = M.get('Our {n} solutions around the world')
if tpl and n_sol:
    h2 = re.sub(r'Our \d+ solutions around the world', lambda m: tpl.replace('{n}', str(n_sol)), h2)
    h2 = re.sub(r'\d+ הפתרונות שלנו ברחבי העולם', lambda m: tpl.replace('{n}', str(n_sol)), h2)
HE_H1 = 'מפת כדור הארץ והחלל'
HE_NOTE = 'אנחנו בונים תצוגה טובה יותר של המפה הזו בטלפון. בינתיים, הכי נוח לצפות בה ב-iPad או במחשב.'
h2 = h2.replace("We're building a better phone view of this map. For now, it's best viewed on an iPad or computer.", HE_NOTE)
h2 = h2.replace('aria-label="Close"', 'aria-label="סגירה"')
h2 = re.sub(r'<h1 class="wm-title">.*?</h1>', '<h1 class="wm-title">' + HE_H1 + '</h1>', h2, count=1)
if not L10N.HE_PUBLIC: h2 = L10N.ensure_hidden_robots(h2)
if h2 != h: open(f, 'w', encoding='utf8').write(h2)
ui = d['ui']; print('build-map-he: ui', sum(1 for v in ui.values() if re.search('[\u0590-\u05ff]', v)), '/', len(ui),
    'sols', sum(1 for s in d['sols'] if re.search('[\u0590-\u05ff]', s['n'] or '')), '/', len(d['sols']))
