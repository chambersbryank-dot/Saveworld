"""Which lines of the finished English Capstone page and its banks have no translation yet (uses the older translated pages as memory)."""
import json, re, subprocess, sys
from pathlib import Path
sys.argv = ['x', 'sustain', '--missing']
ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / 'scripts/courses'), str(ROOT / 'scripts')]
import tplus_i18n as T
BASE = '94022229cbf3'
git = lambda p: subprocess.run(['git', 'show', f'{BASE}:{p}'], cwd=ROOT, check=True, capture_output=True, text=True).stdout
P = 'Capstone_Design.html'
main = lambda s: s[s.index('<main'):s.index('</main>')]
old, new, tr = main(git(P)), main((ROOT / P).read_text()), main(git('fr/' + P))
cut = lambda s: (s[:(a := s.index('<section id="glossary">'))], s[a:(b := s.index('</section>', a))], s[b:])
T.PAGE_T = {}
seen = {}
for o, n, t in zip(cut(old), cut(new), cut(tr)):
    if 'id="glossary"' in n[:40]:
        for x in re.findall(r'<d[td]>(.*?)</d[td]>', n, re.S):
            T.look(T.plain(x), 'fr')
        continue
    k = n.find('<section class="sp-hub sp-stick crs-sources"')   # the Sources list keeps its English entries; only notes are translated
    T.carry(o, n[:k] if k > 0 else n, t, 'fr')
page = list(T.MISSING.pop('page', {}))
for u in range(1, 11):
    d = json.loads((ROOT / f'assets/courses/capstone/u{u}.en.json').read_text())
    for q in d['quiz']:
        for x in [q['q'], *q['opts'], q['why']]: T.look(T.plain(x), 'fr')
    for c in d['cards']: T.look(T.plain(c['f']), 'fr'); T.look(T.plain(c['b']), 'fr')
bank = [x for x in T.MISSING.pop('page', {}) if x not in set(page)]
out = Path('/tmp/i18n'); out.mkdir(exist_ok=True)
(out / 'page.txt').write_text('\n'.join(page)); (out / 'bank.txt').write_text('\n'.join(bank))
print('page', len(page), sum(map(len, page)), '| banks', len(bank), sum(map(len, bank)))
