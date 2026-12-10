#!/usr/bin/env python3
"""Dec 9 2026 (Bryan): on Calculus I, in-body textbook references are plain text plus the clickable superscript that jumps to the
numbered Sources entry; the direct link to the book lives only in Sources. This removes every openstax.org anchor before the
Sources section (toolkit "Go deeper in the textbook" lines, the Readings "Course textbook" card, the "Going further" paragraphs
in How to solve it and Units and dimensions, each unit's "Go Deeper" and "Free texts and simulators" readings, Lab B and Lab D),
adds a superscript where the reference had none, and adds the missing Sources entries (OpenStax Precalculus 2e, and
G. Pólya's How to Solve It, cited after his name in How to solve it). Sources are then renumbered in order of first citation.
Idempotent. Usage: python3 scripts/calc1-inbody-nolink.py"""
import html, importlib.util, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT); sys.path.insert(0, str(ROOT / 'scripts'))
spec = importlib.util.spec_from_file_location('fn', ROOT / 'scripts' / 'calc1-footnotes.py')
FN = importlib.util.module_from_spec(spec); spec.loader.exec_module(FN)
LI = re.compile(r'<li id="src-([\w-]+)" class="crs-srcitem">(.*?) <span class="crs-backs">.*?</span></span></li>', re.S)
REF = re.compile(r'<sup class="crs-cite"><a href="#src-([\w-]+)" id="[^"]*" role="doc-noteref" aria-label="[^"]*">[^<]*</a></sup>')

def renumber(lang, s):
    """Same as scripts/calc1-precalc-toolkit.py renumber(): Sources in order of first citation, back-links rebuilt."""
    tr = FN.T[lang]
    a, b = s.index('<ol class="crs-sources-list">'), s.index('</ol>', s.index('<ol class="crs-sources-list">'))
    bodies = {m.group(1): m.group(2) for m in LI.finditer(s[a:b])}
    order, cnt, num = [], {}, {}
    def sub(m):
        k = m.group(1)
        assert k in bodies, k
        if k not in num:
            order.append(k); num[k] = len(order)
        cnt[k] = cnt.get(k, 0) + 1
        n, c = num[k], cnt[k]
        rid = f'ref-{n}' if c == 1 else f'ref-{n}-{c}'
        return f'<sup class="crs-cite"><a href="#src-{n}" id="{rid}" role="doc-noteref" aria-label="{tr["src"].format(n=n)}">{n}</a></sup>'
    head = REF.sub(sub, s[:a]); tail = s[b:]
    assert not REF.search(tail.split('</section>', 1)[0])
    unused = set(bodies) - set(order)
    assert not unused, unused
    lis = []
    for k in order:
        n = num[k]
        # Dec 10 (Bryan): an entry cited more than once labels every back-link (↩¹ ↩² ...), each with its own aria-label.
        backs = [f'<a class="crs-back" href="#ref-{n}" role="doc-backlink" aria-label="{tr["back2"].format(k=1, n=n)}"><span aria-hidden="true">↩<sup>1</sup></span></a>'] if cnt[k] > 1 else [f'<a class="crs-back" href="#ref-{n}" role="doc-backlink" aria-label="{tr["back"].format(n=n)}"><span aria-hidden="true">↩</span></a>']
        for c in range(2, cnt[k] + 1):
            backs.append(f'<a class="crs-back" href="#ref-{n}-{c}" role="doc-backlink" aria-label="{tr["back2"].format(k=c, n=n)}"><span aria-hidden="true">↩<sup>{c}</sup></span></a>')
        lis.append(f'<li id="src-{n}" class="crs-srcitem">{bodies[k]} <span class="crs-backs">{" ".join(backs)}</span></span></li>')
    return head + '<ol class="crs-sources-list">' + '\n' + '\n'.join(lis) + '\n' + tail, len(order), sum(cnt.values())
LANGS = ['en', 'fr', 'es', 'ar', 'he', 'it']
SRC_OPEN = '<section class="sp-hub sp-stick crs-sources"'
ANCH = re.compile(r'<a\b[^>]*href="(https?://[^"]*openstax\.org[^"]*)"[^>]*>(.*?)</a>', re.S)

PRECALC = dict(url='https://openstax.org/details/books/precalculus-2e', authors='Abramson, J., et al.', yr='2021',
               title='Precalculus 2e')
POLYA = {
 'en': 'Pólya, G. (1957). <i>How to solve it: A new aspect of mathematical method</i> (2nd ed.). Princeton University Press.',
 'fr': 'Pólya, G. (1957). <i>How to solve it: A new aspect of mathematical method</i> (2<sup>e</sup> éd.). Princeton University Press.',
 'es': 'Pólya, G. (1957). <i>How to solve it: A new aspect of mathematical method</i> (2.<sup>a</sup> ed.). Princeton University Press.',
 'it': 'Pólya, G. (1957). <i>How to solve it: A new aspect of mathematical method</i> (2<sup>a</sup> ed.). Princeton University Press.',
 'ar': 'Pólya, G. (1957). <i>How to solve it: A new aspect of mathematical method</i> (الطبعة الثانية). Princeton University Press.',
 'he': 'Pólya, G. (1957). <i>How to solve it: A new aspect of mathematical method</i> (מהדורה שנייה). Princeton University Press.',
}
BOOKNOTE = {  # note for linked-only book entries, same wording style as the OpenStax book entry
 'en': 'Linked reference; not reproduced here.', 'fr': 'Proposé en lecture ; rien n’est reproduit ici.',
 'es': 'Enlazado como lectura; no se reproduce aquí.', 'ar': 'مرتبط للقراءة؛ لا يُعاد نشره هنا.',
 'he': 'מקושר לקריאה; לא משוכפל כאן.', 'it': 'Collegato come lettura; non riprodotto qui.',
}
POLYA_NAMES = ['George Pólya', 'جورج بوليا', 'ג׳ורג׳ פוליה']


def src_bounds(s):
    a = s.index(SRC_OPEN)
    return a


def sources_by_url(s):
    a = s.index('<ol class="crs-sources-list">'); b = s.index('</ol>', a)
    out = {}
    for m in LI.finditer(s[a:b]):
        for u in re.findall(r'href="(https?://[^"]*openstax\.org[^"]*)"', m.group(2)):
            out.setdefault(u, m.group(1))
    return out


def precalc_entry(lang):
    tr = FN.T[lang]
    return (f'<span class="crs-bib">{FN.ltr(f"{PRECALC["authors"]} ({PRECALC["yr"]}). <i>{PRECALC["title"]}</i>. OpenStax. {FN.A(PRECALC["url"])}")}</span> '
            f'<span class="crs-srcnote">{tr["lic"]}: <a href="{FN.CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
            f'<span lang="en" dir="ltr">Access for free at openstax.org.</span> {tr["osx"]}</span>')


def polya_entry(lang):
    return (f'<span class="crs-bib">{FN.ltr(POLYA[lang])}</span> '
            f'<span class="crs-srcnote">{BOOKNOTE[lang]}</span>')


def cite(key):
    return f'<sup class="crs-cite"><a href="#src-{key}" id="ref-tmp" role="doc-noteref" aria-label="x">0</a></sup>'


def process(lang):
    p = ROOT / ('Calculus_I.html' if lang == 'en' else f'{lang}/Calculus_I.html')
    s = p.read_text(encoding='utf8')
    sa = src_bounds(s)
    body, tail = s[:sa], s[sa:]
    byurl = sources_by_url(s)
    new_lis, added_sup, unlinked, report = [], 0, 0, []

    def key_for(url):
        if url in byurl: return byurl[url]
        if url == PRECALC['url']:
            k = 'new-precalc2e'; byurl[url] = k
            ent = precalc_entry(lang); assert ent.endswith('</span>')
            new_lis.append(f'<li id="src-{k}" class="crs-srcitem">{ent[:-7]} <span class="crs-backs"></span></span></li>')
            return k
        raise SystemExit(f'{lang}: no Sources entry for {url}')

    out, pos = [], 0
    for m in ANCH.finditer(body):
        url = m.group(1); key = key_for(url)
        out.append(body[pos:m.start()]); out.append(m.group(2)); unlinked += 1
        end = m.end()
        # does this reference already carry a superscript before the end of its list item / paragraph?
        li_end = min([x for x in (body.find('</li>', end), body.find('</p>', end)) if x >= 0])
        seg = body[end:li_end]
        if '<sup class="crs-cite">' not in seg:
            out.append(cite(key)); added_sup += 1
        pos = end
        report.append((url, key))
    out.append(body[pos:]); body = ''.join(out)

    # Pólya: superscript after his name in the How to solve it "Going further" paragraph
    polya_added = False
    hs = body.find('<section id="how-to-solve"')
    if hs >= 0 and 'new-polya' not in body:
        he_ = body.find('</section>', hs)
        seg = body[hs:he_]
        for nm in POLYA_NAMES:
            j = seg.find(nm)
            if j >= 0:
                k = j + len(nm)
                # keep a possessive suffix with the name
                mm = re.match(r'(’s|\'s)', seg[k:k + 2])
                if mm: k += len(mm.group(1))
                if not seg[k:k + 40].startswith('<sup class="crs-cite">'):
                    seg = seg[:k] + cite('new-polya') + seg[k:]
                    body = body[:hs] + seg + body[he_:]
                    ent = polya_entry(lang)
                    new_lis.append(f'<li id="src-new-polya" class="crs-srcitem">{ent} <span class="crs-backs"></span></span></li>')
                    polya_added = True
                break
        else:
            raise SystemExit(f'{lang}: Pólya name not found in How to solve it')

    s = body + tail
    if new_lis:
        e = s.index('</ol>', s.index('<ol class="crs-sources-list">'))
        s = s[:e] + '\n'.join(new_lis) + '\n' + s[e:]
    s, nsrc, ncit = renumber(lang, s)
    p.write_text(s, encoding='utf8')
    print(lang, 'unlinked', unlinked, 'superscripts added', added_sup, 'polya cited', polya_added, 'new entries', len(new_lis), '| sources', nsrc, 'citations', ncit)


if __name__ == '__main__':
    for lg in (sys.argv[1:] or LANGS):
        process(lg)
