#!/usr/bin/env python3
"""Weekly-build safety net (Dec 13 2026).

scripts/weekly-sync.sh runs ~100 generators. Many of them still emit the old layout, because pages were refreshed and hand-edited
after the generators were written (a full unguarded run on main changed 2,697 pages and rewrote shared files such as styles.css, site.js
and i18n/*.json). This guard runs inside the weekly build and puts every tracked file back to the committed (HEAD) version unless its path
matches scripts/weekly-allow.txt. So the weekly build can only change what is on that list.

  python3 scripts/weekly-guard.py                  restore everything not allowed (stage name only labels the log line)
  python3 scripts/weekly-guard.py --clean          also delete NEW untracked files that are not allowed (CI only; never on a working box)
  python3 scripts/weekly-guard.py --dry-run        report only
  python3 scripts/weekly-guard.py --stage NAME

Add a path or glob to scripts/weekly-allow.txt only after checking that its generator reproduces the live page (diff the regenerated page
against main, as in NOTES.md > Known hazards). Never list course pages or pages another editor has claimed in NOTES.md.
"""
import subprocess, fnmatch, sys, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True, check=True).stdout

def allowed_patterns():
    out = []
    for l in open('scripts/weekly-allow.txt', encoding='utf8'):
        l = l.split('#', 1)[0].strip()
        if l: out.append(l)
    return out

def is_allowed(path, pats):
    return any(fnmatch.fnmatchcase(path, p) for p in pats)

def kind(p):
    if p.endswith('.html'):
        return 'pages ' + (p.split('/')[0] if '/' in p else 'en')
    return p.split('/')[0] if '/' in p else 'root files'

def main():
    a = sys.argv[1:]
    dry = '--dry-run' in a; clean = '--clean' in a
    stage = a[a.index('--stage') + 1] if '--stage' in a else 'final'
    pats = allowed_patterns()
    changed = [p for p in git('diff', '--name-only', 'HEAD').split('\n') if p]
    changed += [p for p in git('ls-files', '-d').split('\n') if p and p not in changed]
    back = [p for p in changed if not is_allowed(p, pats)]
    kept = [p for p in changed if is_allowed(p, pats)]
    new = [p for p in git('ls-files', '-o', '--exclude-standard').split('\n') if p]
    new_bad = [p for p in new if not is_allowed(p, pats)]
    if not dry:
        for i in range(0, len(back), 200):
            git('checkout', 'HEAD', '--', *back[i:i + 200])
        if clean:
            for p in new_bad:
                try: os.remove(p)
                except OSError: pass
    c = collections.Counter(kind(p) for p in back)
    note = ' (deleted)' if clean and not dry else ' (left in place)' if new_bad else ''
    print('weekly-guard [%s]: put back %d generator-changed files (%s); kept %d allowed change(s)%s; %d new untracked file(s) not allowed%s' % (
        stage, len(back), ', '.join('%s: %d' % kv for kv in c.most_common(8)) or 'none', len(kept), (': ' + ', '.join(kept[:6])) if kept else '', len(new_bad), note))

if __name__ == '__main__':
    main()
