#!/usr/bin/env python3
"""Dynamics (ENGR 212) translation pass, finishing steps (Dec 22 2026; owner OK on the English, Dec 20 10:13 HST).

    NODE_PATH=/opt/npm-tools/node_modules python3 scripts/tplus.py dynamics
    python3 scripts/dynamics-language-finish.py
    python3 scripts/build-critical.py --only Dynamics.html

tplus.py builds the six pages from the stage A shell (CFG['base'], Dec 16). Then this script:
0. puts the English page and banks back as they are on MAIN_REF: the English was approved there with the #814 review layer.
1. adds the translated review layer of #814 (scripts/courses/dynamics_plus/review/build_i18n.py).
2. re-applies the site-wide passes that ran after the base, as scripts/circuits-language-finish.py does: course keywords
   (#782), top navigation with Future Programs (#798) and hero title line from MAIN_REF; stylesheet versions of
   Calculus I in the same language.
3. writes the textbook line's "Published 2016" in the page's language.
4. translates the English words left in the worked steps of the Toolkit panels shared with Calculus III and Physics I
   (this page only; those approved pages are not touched).
KaTeX: the pages share the English cache (Dynamics.840f995848.json). Its only words are the subscripts out, in and ext, which
the translated text, quiz and cards also use as symbols (v_out, P_in, F_ext).
"""
import importlib.util
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'courses'))
PAGE = 'Dynamics.html'
MAIN_REF = os.environ.get('MAIN_REF', '23f5b8db3d')   # origin/main when the pages were built
LANGS = ['fr', 'es', 'ar', 'it', 'he']
TITLE = re.compile(r'<span class="crs-t-line crs-t-line2">.*?</span>', re.S)
KEYWORDS = re.compile(r'<meta name="keywords" content="[^"]*">')
NAV = re.compile(r'<nav id="topnav">.*?</nav>', re.S)
PUB = re.compile(r'<bdi dir="ltr">(Published \d{4}(?:, revised \d{4})?)</bdi>')


def show(path):
    return subprocess.check_output(['git', 'show', f'{MAIN_REF}:{path}']).decode('utf8')


def T(*x):
    return dict(zip(LANGS, x))


# English text -> per language; on ar and he a formula stays inside <bdi dir="ltr"> and the words sit outside it
def B(s):
    return f'<bdi dir="ltr">{s}</bdi>'


TOOLKIT = {
    '(4.0, 4.0) m/s, magnitude 5.7 m/s': T('(4.0 ; 4.0) m/s, norme 5.7 m/s', '(4.0; 4.0) m/s, módulo 5.7 m/s', B('(4.0, 4.0) m/s') + '، والمقدار ' + B('5.7 m/s'),
                                           '(4.0; 4.0) m/s, modulo 5.7 m/s', B('(4.0, 4.0) m/s') + ', הגודל ' + B('5.7 m/s')),
    'T − 2a = 8 and T + 3a = 12': T('T − 2a = 8 et T + 3a = 12', 'T − 2a = 8 y T + 3a = 12', B('T − 2a = 8') + ' و' + B('T + 3a = 12'),
                                    'T − 2a = 8 e T + 3a = 12', B('T − 2a = 8') + ' ו־' + B('T + 3a = 12')),
    'a = 0.8, then T = 8 + 2 × 0.8 = 9.6': T('a = 0.8, puis T = 8 + 2 × 0.8 = 9.6', 'a = 0.8, y luego T = 8 + 2 × 0.8 = 9.6',
                                             B('a = 0.8') + '، ثم ' + B('T = 8 + 2 × 0.8 = 9.6'), 'a = 0.8, poi T = 8 + 2 × 0.8 = 9.6',
                                             B('a = 0.8') + ', ואז ' + B('T = 8 + 2 × 0.8 = 9.6')),
    '3x = 9, so x = 3 and y = 1': T('3x = 9, donc x = 3 et y = 1', '3x = 9, así que x = 3 e y = 1', B('3x = 9') + '، إذن ' + B('x = 3') + ' و' + B('y = 1'),
                                    '3x = 9, quindi x = 3 e y = 1', B('3x = 9') + ', לכן ' + B('x = 3') + ' ו־' + B('y = 1')),
    'v(0) = 2 gives C = 2': T('v(0) = 2 donne C = 2', 'v(0) = 2 da C = 2', B('v(0) = 2') + ' يعطي ' + B('C = 2'), 'v(0) = 2 dà C = 2', B('v(0) = 2') + ' נותן ' + B('C = 2')),
    'Along: 98.1 × sin 20° = 33.6 N. Perpendicular: 98.1 × cos 20° = 92.2 N': T(
        'Le long du plan&nbsp;: 98.1 × sin 20° = 33.6 N. Perpendiculairement&nbsp;: 98.1 × cos 20° = 92.2 N',
        'A lo largo: 98.1 × sin 20° = 33.6 N. Perpendicular: 98.1 × cos 20° = 92.2 N',
        'على امتداد السطح: ' + B('98.1 × sin 20° = 33.6 N') + '. عموديًا عليه: ' + B('98.1 × cos 20° = 92.2 N'),
        'Lungo il piano: 98.1 × sin 20° = 33.6 N. Perpendicolare: 98.1 × cos 20° = 92.2 N',
        'לאורך המישור: ' + B('98.1 × sin 20° = 33.6 N') + '. בניצב לו: ' + B('98.1 × cos 20° = 92.2 N')),
    '1.57 rad and 18.8 rad/s': T('1.57 rad et 18.8 rad/s', '1.57 rad y 18.8 rad/s', B('1.57 rad') + ' و' + B('18.8 rad/s'), '1.57 rad e 18.8 rad/s', B('1.57 rad') + ' ו־' + B('18.8 rad/s')),
    '(T + 3a) − (T − 2a) = 12 − 8, so 5a = 4': T('(T + 3a) − (T − 2a) = 12 − 8, donc 5a = 4', '(T + 3a) − (T − 2a) = 12 − 8, así que 5a = 4',
                                                B('(T + 3a) − (T − 2a) = 12 − 8') + '، إذن ' + B('5a = 4'), '(T + 3a) − (T − 2a) = 12 − 8, quindi 5a = 4',
                                                B('(T + 3a) − (T − 2a) = 12 − 8') + ', לכן ' + B('5a = 4')),
    '(x − 2)(x − 3) = 0, so x = 2 or x = 3': T('(x − 2)(x − 3) = 0, donc x = 2 ou x = 3', '(x − 2)(x − 3) = 0, así que x = 2 o x = 3',
                                               B('(x − 2)(x − 3) = 0') + '، إذن ' + B('x = 2') + ' أو ' + B('x = 3'), '(x − 2)(x − 3) = 0, quindi x = 2 o x = 3',
                                               B('(x − 2)(x − 3) = 0') + ', לכן ' + B('x = 2') + ' או ' + B('x = 3')),
    '1/4 = (R/r)², so r/R = 2': T('1/4 = (R/r)², donc r/R = 2', '1/4 = (R/r)², así que r/R = 2', B('1/4 = (R/r)²') + '، إذن ' + B('r/R = 2'),
                                  '1/4 = (R/r)², quindi r/R = 2', B('1/4 = (R/r)²') + ', לכן ' + B('r/R = 2')),
    'At t = 2 s: v = −3 m/s, a = 0': T('À t = 2 s&nbsp;: v = −3 m/s, a = 0', 'En t = 2 s: v = −3 m/s, a = 0', 'عند ' + B('t = 2 s') + ': ' + B('v = −3 m/s, a = 0'),
                                       'A t = 2 s: v = −3 m/s, a = 0', 'ב־' + B('t = 2 s') + ': ' + B('v = −3 m/s, a = 0')),
    't = 3.04 s  or  t = −1.00 s': T('t = 3.04 s ou t = −1.00 s', 't = 3.04 s o t = −1.00 s', B('t = 3.04 s') + ' أو ' + B('t = −1.00 s'),
                                     't = 3.04 s o t = −1.00 s', B('t = 3.04 s') + ' או ' + B('t = −1.00 s')),
    'v = 2t − 6 = 0 at t = 3 s': T('v = 2t − 6 = 0 à t = 3 s', 'v = 2t − 6 = 0 en t = 3 s', B('v = 2t − 6 = 0') + ' عند ' + B('t = 3 s'),
                                   'v = 2t − 6 = 0 a t = 3 s', B('v = 2t − 6 = 0') + ' ב־' + B('t = 3 s')),
    'P ∝ area ∝ r²': T('P ∝ aire ∝ r²', 'P ∝ área ∝ r²', B('P') + ' ∝ المساحة ∝ ' + B('r²'), 'P ∝ area ∝ r²', B('P') + ' ∝ השטח ∝ ' + B('r²')),
}


def main():
    subprocess.check_call(['git', 'checkout', '-q', MAIN_REF, '--', PAGE] + [f'assets/courses/dynamics/u{n}.en.json' for n in range(1, 11)])
    subprocess.check_call([sys.executable, 'scripts/courses/dynamics_plus/review/build_i18n.py'])
    spec = importlib.util.spec_from_file_location('shell_data', os.path.join(ROOT, 'scripts', 'course-shell-data.py'))
    shell = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(shell)
    for l in LANGS:
        path = f'{l}/{PAGE}'
        s, live, calc1 = open(path, encoding='utf8').read(), show(path), show(f'{l}/Calculus_I.html')
        kw = KEYWORDS.search(live).group(0)
        s, k = KEYWORDS.subn(lambda m: kw, s)
        assert k == 1, (l, 'keywords', k)
        for rx in (NAV, TITLE):
            assert len(rx.findall(s)) == 1 and len(rx.findall(live)) == 1, (l, rx.pattern)
            s = rx.sub(lambda m: rx.search(live).group(0), s)
        for css in ('courses.css', 'mobile-fix.css'):
            v = re.search(rf'assets/{re.escape(css)}\?v=(\w+)', calc1).group(1)
            s = re.sub(rf'(assets/{re.escape(css)}\?v=)\w+', lambda m: m.group(1) + v, s)
        s, k = PUB.subn(lambda m: shell.published_text(m.group(1), l), s)
        assert k == 1, (l, 'Published', k)
        for en, loc in TOOLKIT.items():
            rx = re.compile(r'(>\s*)(?:<bdi dir="ltr">)?' + re.escape(en).replace(':', '(?:&nbsp;)?:') + r'(?:</bdi>)?(\.?<)')
            s, k = rx.subn(lambda m: m.group(1) + loc[l] + m.group(2), s)
            assert k >= 1, (l, en)
        open(path, 'w', encoding='utf8').write(s)
        print(l, 'finished')


if __name__ == '__main__':
    main()
