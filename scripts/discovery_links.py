"""Localized static discovery links for the homepage and human-readable sitemap.

Keep the compact footer, XML sitemap and scientific indexing holds unchanged.
These links supplement, rather than replace, the JavaScript footer navigation.
"""
from html.parser import HTMLParser
from pathlib import Path
import re

LABELS = {
    'en': ('Browse the site map', 'Homeschool resources', 'Student questions and answers'),
    'fr': ('Parcourir le plan du site', 'Ressources pour l’instruction en famille', 'Questions et réponses des élèves'),
    'es': ('Explorar el mapa del sitio', 'Recursos para la educación en casa', 'Preguntas y respuestas de estudiantes'),
    'ar': ('تصفّح خريطة الموقع', 'موارد التعليم المنزلي', 'أسئلة الطلاب وإجاباتها'),
    'it': ('Esplora la mappa del sito', 'Risorse per l’istruzione parentale', 'Domande e risposte degli studenti'),
    'he': ('עיון במפת האתר', 'משאבים לחינוך ביתי', 'שאלות ותשובות לתלמידים'),
}
TARGETS = ('Sitemap.html', 'Homeschool.html', 'Student_Questions.html')
SITEMAP_KEYS = tuple(zip(TARGETS[1:], LABELS['en'][1:]))


def translations(lang):
    return dict(zip(LABELS['en'], LABELS[lang]))


def local_link(page, href):
    # These support pages are generated in all six languages by separate
    # builders, not necessarily listed in i18n/pages.txt.
    return page == 'Sitemap.html' and href in TARGETS[1:]


class Anchors(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.current = None
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.current = (dict(attrs).get('href'), [])

    def handle_data(self, data):
        if self.current is not None:
            self.current[1].append(data)

    def handle_endtag(self, tag):
        if tag == 'a' and self.current is not None:
            href, parts = self.current
            self.links.append((href, ' '.join(''.join(parts).split())))
            self.current = None


def labels_errors(page, lang, raw):
    """Check actual static anchors in the existing footer and key-page section."""
    if page == 'index.html':
        region = re.search(r'<p class="footer-links">.*?</p>', raw, re.S)
        required = [(TARGETS[0], LABELS[lang][0])]
    else:
        region = re.search(r'<section class="sm-hub">.*?</section>', raw, re.S)
        required = list(zip(TARGETS[1:], LABELS[lang][1:]))
    if region is None:
        return [f'{lang}/{page}: discovery link container missing']
    links = Anchors(region.group(0)).links
    errors = []
    for href, label in required:
        matches = [text for target, text in links if target == href]
        if matches != [label]:
            errors.append(f'{lang}/{page}: expected one localized static link to {href}')
    return errors


def check(root):
    errors = []
    for lang in LABELS:
        folder = Path(root) if lang == 'en' else Path(root) / lang
        for page in ('index.html', 'Sitemap.html'):
            if not (folder / page).is_file():
                errors.append(f'{lang}/{page}: page missing')
                continue
            errors.extend(labels_errors(page, lang, (folder / page).read_text(encoding='utf-8')))
        for target in TARGETS:
            if not (folder / target).is_file():
                errors.append(f'{lang}/{target}: discovery target missing')
    return errors
