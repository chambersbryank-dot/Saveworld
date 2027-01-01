"""Regression tests for real content changes versus shared chrome; run with python."""
import datetime
import hashlib
import json
import importlib.util
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET

SPEC = importlib.util.spec_from_file_location('sitemap', Path(__file__).with_name('i18n-sitemap.py'))
M = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)
NS = {'s': 'http://www.sitemaps.org/schemas/sitemap/0.9', 'x': 'http://www.w3.org/1999/xhtml'}

def html(text, *, nav='Oceans', version='1', year='2026', title='Course', desc='Lesson', robots='index,follow', extra=''):
    return f'<!doctype html><html><head><title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="{robots}"><link rel="stylesheet" href="styles.css?v={version}">{extra}</head><body><nav id="topnav"><div><a href="hub.html">{nav}</a></div></nav><main><h1>{text}</h1><a href="https://example.com/source">Source</a></main><footer>© {year} Saving Planets</footer></body></html>'

class Signature(unittest.TestCase):
    def sig(self, **kwargs): return M.significant_signature(html('Original', **kwargs).encode())
    def test_global_chrome_ignored(self):
        self.assertEqual(self.sig(), self.sig(nav='Forests Lakes Polar', version='2', year='2027'))
        self.assertEqual(self.sig(version='a'), self.sig(version='xyz'))
        self.assertEqual(self.sig(extra='<script src="site.js?v=20261215a" defer></script>'), self.sig(extra='<script src="site.js?v=20261215b" defer></script>'))
        self.assertNotEqual(self.sig(extra='<script src="lesson.js?v=1"></script>'), self.sig(extra='<script src="lesson.js?v=2"></script>'))
        self.assertNotEqual(self.sig(extra='<script>let speed=1</script>'), self.sig(extra='<script>let speed=2</script>'))
        self.assertEqual(self.sig(extra='<style id="crit">.shared{margin:0}</style>'), self.sig(extra='<style id="crit">.shared{margin:5px}</style>'))
        self.assertEqual(self.sig(extra='<style id="af-gutter">body{padding:0}</style>'), self.sig(extra='<style id="af-gutter">body{padding:5px}</style>'))
    def test_footer_v2_cache_versions_only(self):
        for prefix in ('', '../'):
            old = f'<script src="{prefix}footer-v2.js?v=20261128s" defer></script>'
            new = old.replace('20261128s', '20261230y2027')
            self.assertEqual(self.sig(extra=old), self.sig(extra=new))
            self.assertNotEqual(self.sig(extra=old), self.sig(extra=new.replace('footer-v2.js','page-footer.js')))
            self.assertNotEqual(self.sig(extra=old), self.sig(extra=new.replace('y2027','y2027&amp;mode=lesson')))
        self.assertNotEqual(self.sig(extra='<script>let x=1</script>'),self.sig(extra='<script>let x=2</script>'))

    def test_head_keyword_tags_ignored_but_other_markup_retained(self):
        one = '<meta name="keywords" content="ocean, science"/>'
        duplicate = '<meta content="outdated" name="keywords"/>\n'
        other = "<meta CONTENT='science > math' NAME='KEYWORDS'>"
        self.assertEqual(self.sig(extra=one), self.sig(extra=one+duplicate))
        self.assertEqual(self.sig(extra=one), self.sig(extra=other))
        self.assertEqual(self.sig(extra=one), self.sig(extra=''))
        for fragment in (
            '<meta name="description" content="A">',
            '<meta data-name="keywords" content="A">',
            '<meta name="description" content=\'literal A name="keywords"\'>',
            '<link rel="canonical" href="https://example.com/A">',
            '<link rel="alternate" hreflang="fr" href="https://example.com/A">',
            '<script type="application/ld+json">{"name":"A"}</script>',
            '<script>let x=\'<meta name="keywords" content="A">\'</script>',
            '<!-- <meta name="keywords" content="A"> -->',
            '<title>literal <meta name="keywords" content="A"></title>',
        ):
            self.assertNotEqual(self.sig(extra=fragment),self.sig(extra=fragment.replace('A','B')))
        base=html('Original').replace('</main>',one+'</main>').encode()
        self.assertNotEqual(M.significant_signature(base),M.significant_signature(base.replace(b'ocean, science',b'forest, science')))

    def test_shared_footer_navigation_but_not_source_or_credit_changes(self):
        base=html('Original').replace('</footer>','<p class="footer-links"><a href="Press.html">Press</a></p><p>Photo credit: Example</p></footer>').encode()
        nav=base.replace(b'Press.html',b'Myth_vs_Fact.html').replace(b'>Press<',b'>Myth vs Fact<')
        self.assertEqual(M.significant_signature(base),M.significant_signature(nav))
        self.assertNotEqual(M.significant_signature(base),M.significant_signature(base.replace(b'Photo credit: Example',b'Photo credit: Other')))
        self.assertNotEqual(M.significant_signature(base),M.significant_signature(base.replace(b'example.com/source',b'example.com/other')))
    def test_content_metadata_and_links_retained(self):
        base = html('Original').encode()
        for changed in [html('New').encode(), html('Original',title='Updated').encode(), html('Original',desc='Updated').encode(), html('Original',extra='<script type="application/ld+json">{"name":"A"}</script>').encode(), base.replace(b'example.com/source',b'example.com/other'), base.replace(b'index,follow',b'noindex, follow')]:
            self.assertNotEqual(M.significant_signature(base),M.significant_signature(changed))
    def test_unknown_style_and_ordinary_nav_conservative(self):
        a=html('Original',extra='<style>main {color: red}</style>').encode()
        b=a.replace(b'color: red',b'color: blue')
        self.assertNotEqual(M.significant_signature(a),M.significant_signature(b))
        a=html('Original').replace('id="topnav"','id="course-nav"').encode()
        b=a.replace(b'Oceans',b'Forests')
        self.assertNotEqual(M.significant_signature(a),M.significant_signature(b))

class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.cwd=Path.cwd()
        os.chdir(self.root)
        self.git('init','-q');self.git('config','user.name','sitemap test');self.git('config','user.email','sitemap@example.invalid')
        (self.root/'scripts').mkdir();shutil.copy(Path(__file__).resolve().with_name('i18n-sitemap.py'),self.root/'scripts/i18n-sitemap.py');shutil.copy(Path(__file__).resolve().with_name('teacher_sheet_release.py'),self.root/'scripts/teacher_sheet_release.py')
        for l in M.LANGS:
            if l!='en':(self.root/l).mkdir()
        for l in M.LANGS:self.write(M.path(l,'Course.html'),html('Original '+l))
        self.write('index.html',html('Home'))
        self.write('Argo.html',html('Article',robots='noindex, follow'))
        self.write('Redirect.html',html('Moved',extra='<meta http-equiv="refresh" content="0; url=index.html">'))
        self.write('assets/teacher-sheets/Course-teacher-sheet.pdf','%PDF-1.4\noriginal')
        self.write('data/teacher-sheets/en/Course.json',json.dumps({'page':'Course.html','version':'2.1','license_url':'https://creativecommons.org/licenses/by-sa/4.0/','review_required':['fact_check','founder'],'review':{'fact_check':{'date':'August 1, 2026','who':'Founder'},'founder':{'date':'August 1, 2026','who':'Founder'}},'released_pdf_sha256':hashlib.sha256(b'%PDF-1.4\noriginal').hexdigest()}))
        self.write('assets/teacher-sheets/Argo-teacher-sheet.pdf','%PDF-1.4\ndraft')
        self.write('data/teacher-sheets/en/Argo.json',json.dumps({'page':'Argo.html','version':'2.0 (draft)'}))
        self.commit('2026-08-01','original')
        self.original_dates={M.path(l,'Course.html'):'2026-08-01' for l in M.LANGS}
        for l in M.LANGS:self.write(M.path(l,'Course.html'),html('Original '+l,nav='All solutions',version='99',year='2027'))
        self.commit('2026-09-01','global chrome')
        self.write('fr/Course.html',html('Leçon utile',nav='All solutions',version='99',year='2027'))
        self.commit('2026-10-01','localized substance')
        self.original_dates['fr/Course.html']='2026-10-01'
    def tearDown(self):os.chdir(self.cwd);self.tmp.cleanup()
    def git(self,*args,env=None):return subprocess.check_output(['git',*args],text=True,env=env,stderr=subprocess.STDOUT)
    def write(self,p,s):
        path=self.root/p;path.parent.mkdir(parents=True,exist_ok=True);path.write_text(s,encoding='utf8')
    def commit(self,date,subject):
        env=dict(os.environ,GIT_AUTHOR_DATE=date+'T12:00:00Z',GIT_COMMITTER_DATE=date+'T12:00:00Z');self.git('add','.');self.git('commit','-qm',subject,env=env)
    def test_dates(self):
        dates=M.history_dates(list(self.original_dates),'2026-12-28')
        self.assertEqual(dates,self.original_dates)
    def test_global_footer_and_duplicate_keywords_preserve_dates(self):
        # Reproduce the two separate sitewide maintenance commits, then a real
        # lesson edit mixed with a keywords cleanup in the same commit.
        for l in M.LANGS:
            p=M.path(l,'Course.html')
            a=Path(p).read_text(encoding='utf8')
            a=a.replace('</head>', '<meta name="keywords" content="science"><meta content="old" name="keywords">\n</head>')
            a=a.replace('</body>', '<script src="footer-v2.js?v=20261128s"></script></body>')
            self.write(p,a)
        self.commit('2026-10-15','introduce shared footer')
        before=M.history_dates(list(self.original_dates),'2026-12-28')
        self.assertEqual(set(before.values()),{'2026-10-15'})
        for l in M.LANGS:
            p=M.path(l,'Course.html')
            a=Path(p).read_text(encoding='utf8').replace('© 2027','© 2028')
            a=a.replace('20261128s','20261230y2027')
            self.write(p,a)
        self.commit('2026-11-01','copyright and footer cache version')
        for l in M.LANGS:
            p=M.path(l,'Course.html')
            a=Path(p).read_text(encoding='utf8').replace('<meta content="old" name="keywords">\n','')
            if l=='it': a=a.replace('Original it','Esempio corretto')
            self.write(p,a)
        self.commit('2026-11-02','keyword dedup and Italian lesson edit')
        expected=dict(before);expected['it/Course.html']='2026-11-02'
        self.assertEqual(M.history_dates(list(self.original_dates),'2026-12-28'),expected)
        # Dirty, uncommitted cosmetic changes must also leave the date alone.
        a=Path('Course.html').read_text().replace('20261230y2027','another-version').replace('content="science"','content="math"')
        self.write('Course.html',a)
        self.assertEqual(M.history_dates(list(self.original_dates),'2026-12-28'),expected)

    def test_dirty_chrome_only_and_dirty_main(self):
        self.write('Course.html',html('Original en',nav='New nav',version='100',year='2028'))
        self.write('es/Course.html',html('Nuevo ejemplo',nav='All solutions',version='99',year='2027'))
        dates=M.history_dates(list(self.original_dates),'2026-12-28')
        self.assertEqual(dates['Course.html'],'2026-08-01');self.assertEqual(dates['es/Course.html'],'2026-12-28')
    def test_main_sitemap_and_idempotence(self):
        subprocess.check_call(['python',str(self.root/'scripts/i18n-sitemap.py')])
        x={f.name:f.read_bytes() for f in self.root.glob('sitemap*.xml')}
        self.assertEqual(len(x),8) # 6 language sitemaps, PDF sitemap, index
        idx=ET.fromstring(x['sitemap.xml']);self.assertEqual(len(idx.findall('s:sitemap',NS)),7); self.assertEqual(len(idx.findall('s:sitemap/s:lastmod',NS)),0)
        for l in M.LANGS:
            t=ET.fromstring(x[f'sitemap-{l}.xml']);urls={u.find('s:loc',NS).text:u for u in t.findall('s:url',NS)}
            p=M.url(l,'Course.html');u=urls[p];self.assertEqual(u.find('s:lastmod',NS).text,self.original_dates[M.path(l,'Course.html')]);self.assertEqual(len(u.findall('x:link',NS)),7)
            self.assertNotIn(M.url(l,'Argo.html'),urls);self.assertNotIn(M.url(l,'Redirect.html'),urls)
        pdf=ET.fromstring(x['sitemap-teacher-sheets.xml']);self.assertEqual(pdf.find('s:url/s:lastmod',NS).text,'2026-08-01');self.assertEqual([u.text for u in pdf.findall('s:url/s:loc',NS)], [M.SITE+'assets/teacher-sheets/Course-teacher-sheet.pdf'])
        subprocess.check_call(['python',str(self.root/'scripts/i18n-sitemap.py')]);self.assertEqual(x,{f.name:f.read_bytes() for f in self.root.glob('sitemap*.xml')})
    def test_referenced_bank_edit_is_meaningful_only_for_own_locale(self):
        bn='assets/courses/test/u1.en.json'
        self.write('Course.html',html('Original en',nav='All solutions',version='99',year='2027',extra=f'<script type="application/json">{{"bank":"{bn}"}}</script>'))
        self.write(bn,'{"question":"Old","answer":1}')
        self.commit('2026-10-15','course bank reference')
        self.write(bn,'{ "answer": 1, "question": "Old" }')
        self.commit('2026-11-01','bank formatting only')
        self.assertEqual(M.history_dates(['Course.html'],'2026-12-28')['Course.html'],'2026-10-15')
        self.write(bn,'{"question":"New","answer":2}')
        self.commit('2026-12-01','bank substance')
        dates=M.history_dates(['Course.html','fr/Course.html'],'2026-12-28')
        self.assertEqual(dates,{'Course.html':'2026-12-01','fr/Course.html':'2026-10-01'})
    def test_new_url_noindex_transition_and_shallow_bound(self):
        self.write('New.html',html('New resource'));self.commit('2026-11-02','new page')
        self.write('Argo.html',html('Article',robots='index,follow'));self.commit('2026-11-03','approved article')
        self.assertEqual(M.history_dates(['New.html','Argo.html'],'2026-12-28'),{'New.html':'2026-11-02','Argo.html':'2026-11-03'})
        self.assertTrue(M.indexable('Argo.html')); self.assertFalse(M.indexable('Redirect.html'))
        clone=self.root/'shallow';self.git('clone','-q','--depth','1',f'file://{self.root}',str(clone));os.chdir(clone)
        self.assertEqual(M.history_dates(['New.html'],'2026-12-28'),{})
    def test_first_parent_merge_dates_publication_not_branch_date(self):
        branch=self.git('branch','--show-current').strip();self.git('checkout','-qb','topic')
        self.write('Course.html',html('Substantive branch edit',nav='All solutions',version='99',year='2027'))
        self.commit('2026-11-10','edit');self.git('checkout','-q',branch)
        env=dict(os.environ,GIT_AUTHOR_DATE='2026-11-12T12:00:00Z',GIT_COMMITTER_DATE='2026-11-12T12:00:00Z')
        self.git('merge','--no-ff','-qm','publish topic','topic',env=env)
        self.assertEqual(M.history_dates(['Course.html'],'2026-12-28'),{'Course.html':'2026-11-12'})
    def test_draft_and_stale_pdf_never_listed(self):
        self.assertFalse(M.pdf_sitemap_eligible('assets/teacher-sheets/Argo-teacher-sheet.pdf'))
        self.assertTrue(M.pdf_sitemap_eligible('assets/teacher-sheets/Course-teacher-sheet.pdf'))
        self.write('assets/teacher-sheets/Course-teacher-sheet.pdf','%PDF-1.4\nstale or changed')
        self.assertFalse(M.pdf_sitemap_eligible('assets/teacher-sheets/Course-teacher-sheet.pdf'))
        subprocess.check_call(['python',str(self.root/'scripts/i18n-sitemap.py')])
        self.assertFalse((self.root/'sitemap-teacher-sheets.xml').exists())
        self.assertNotIn('sitemap-teacher-sheets.xml',(self.root/'sitemap.xml').read_text())
    def test_unknown_history_never_today(self):
        old=M.MAX_HISTORY_COMMITS;M.MAX_HISTORY_COMMITS=1
        try:
            dates=M.history_dates(['Course.html'],'2026-12-28');self.assertNotIn('Course.html',dates);self.assertEqual(M.stamp(dates.get('Course.html')),'')
        finally: M.MAX_HISTORY_COMMITS=old

if __name__=='__main__':unittest.main()
