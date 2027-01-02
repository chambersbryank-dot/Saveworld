"""Source-derived teacher PDF release status (Dec 28, 2026).

An explicit draft or incomplete review must not enter the PDF sitemap. Two
already-listed legacy editions have founder/fact approval but incomplete
curriculum review. Preserve only their exact existing source bytes for this
narrow safeguard; they are not newly approved and any revision needs review.

Jan 2, 2027: a routine build never grants a changed artifact historical
approval. Candidate editions stay ineligible. Hash promotion is a separate,
review-backed transition. First publication, source-check, and substantive
modification dates stay distinct.
"""
import argparse
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

BY_SA = 'https://creativecommons.org/licenses/by-sa/4.0/'
REQUIRED = ('fact_check', 'curriculum', 'founder')
LEGACY_LISTED = {
    'Sargassum_Watch.html': 'f69fc406ff0998cf616357d016ff3e11534747dcf2db7902a544d324628fbd5a',
    'Webb_2024_YR4.html': 'd20c95140cde675a1a5eeb87e8d832ba72fe8f83400449675484e8cfd17aa54d',
}
# Existing artifacts only. New or changed editions must record their verified PDF hash.
EXISTING_BYTES = {
    'Coral_Reef_Watch.html': ('f709fad4bc8f80367bed5711a037352b1ac5f646f3d7e4c4e696115f89e1672d', 'f1b311aa25809b66db4e8e009028929d34fa3f69029f0578290b1a9b535148ce'),
    'Sargassum_Watch.html': (LEGACY_LISTED['Sargassum_Watch.html'], 'c6e23c1a12c90069d16afd38fc9629373f0ad09a2cf39c0dcb90a5b780b97bfc'),
    'Webb_2024_YR4.html': (LEGACY_LISTED['Webb_2024_YR4.html'], '2f8b2d57929a7b751f92a19978e36d6fa8f096959552663d0c982762f7d9df5e'),
}
# Edition metadata is not lesson content. Changing a source-check date must not
# by itself unbind a historical approval or rewrite first-publication dates.
METADATA_KEYS = {
    'review', 'review_history', 'review_required', 'released_pdf_sha256',
    'candidate_status', 'sources_checked', 'date_published', 'date_modified',
    'translated_from_source_sha256', 'translated_from_source_version',
    'reviewed_edition_sha256',
}
LR_BLOCK = re.compile(
    r'<script type="application/ld\+json">(\{(?:(?!</script>).)*?"@type":\s*"LearningResource"(?:(?!</script>).)*?)</script>',
    re.S,
)
LR_DATES = re.compile(
    r'"datePublished":\s*"([^"]+)".*?"dateModified":\s*"([^"]+)"',
    re.S,
)
ROOT = Path(__file__).resolve().parent.parent


def release_state(source):
    """Return reviewed, legacy_in_review, or draft; missing/invalid data fail closed."""
    try:
        raw = Path(source).read_bytes()
        d = json.loads(raw)
        required = tuple(d.get('review_required') or REQUIRED)
        reviews = d.get('review') or {}
        def signed(key):
            row = reviews.get(key) or {}
            return bool(row.get('date') and row.get('who'))
        if ('draft' in str(d.get('version', '')).casefold() or not d.get('version')
                or d.get('license_url') != BY_SA or not all(signed(k) for k in ('fact_check', 'founder'))):
            return 'draft'
        if all(signed(k) for k in required):
            return 'reviewed'
        if LEGACY_LISTED.get(d.get('page')) == hashlib.sha256(raw).hexdigest():
            return 'legacy_in_review'
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return 'draft'


def source_for_pdf(pdf):
    name = Path(pdf).name
    suffix = '-teacher-sheet.pdf'
    if not name.endswith(suffix):
        return None
    return Path('data/teacher-sheets/en') / (name[:-len(suffix)] + '.json')


def pdf_release_state(pdf):
    source = source_for_pdf(pdf)
    if source is None:
        return 'draft'
    try:
        raw = Path(source).read_bytes()
        d = json.loads(raw)
        if d.get('candidate_status'):
            return 'draft'
    except (OSError, ValueError, TypeError, AttributeError):
        return 'draft'
    state = release_state(source)
    if state == 'draft':
        return state
    try:
        raw = source.read_bytes()
        d = json.loads(raw)
        if d.get('page') != Path(pdf).name.removesuffix('-teacher-sheet.pdf') + '.html':
            return 'draft'
        source_hash = hashlib.sha256(raw).hexdigest()
        pdf_hash = hashlib.sha256(Path(pdf).read_bytes()).hexdigest()
        if (source_hash, pdf_hash) == EXISTING_BYTES.get(d['page']):
            return state
        if state == 'reviewed' and d.get('released_pdf_sha256') == pdf_hash:
            if not current_approval_bound(d, _root_for(source)):
                return 'draft'
            return state
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return 'draft'


def pdf_sitemap_eligible(pdf):
    return pdf_release_state(pdf) != 'draft'


def edition_fingerprint(data):
    """Hash lesson content only. Review stamps, hashes, and dates are metadata."""
    payload = {k: v for k, v in data.items() if k not in METADATA_KEYS}
    raw = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(raw.encode('utf-8')).hexdigest()


def _long_date(value):
    if not value:
        return None
    text = str(value).strip()
    for fmt in ('%B %d, %Y', '%Y-%m-%d'):
        try:
            return datetime.strptime(text, fmt).strftime('%B %-d, %Y')
        except ValueError:
            continue
    return None


def load_publication_dates(root=None):
    path = Path(root or ROOT) / 'data/teacher-sheets/publication-dates.json'
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding='utf-8')).get('sheets') or {}


def load_release_bindings(root=None):
    path = Path(root or ROOT) / 'data/teacher-sheets/release-bindings.json'
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding='utf-8')).get('sheets') or {}


def html_jsonld_dates(src):
    """Read dates from the teacher-sheet LearningResource block only.

    The topic-page Article JSON-LD can keep the original dates while the
    LearningResource block has already been reset to a later sources_checked.
    """
    if not src:
        return None, None
    block = LR_BLOCK.search(src)
    if not block:
        return None, None
    match = LR_DATES.search(block.group(1))
    if not match:
        return None, None
    return _long_date(match.group(1)), _long_date(match.group(2))


def sheet_dates(page, data, src=None, root=None):
    """Return (date_published, date_modified) as long-form dates.

    Never infer either date from sources_checked. Prefer explicit source fields,
    then the verified publication-dates record, then dates already published in
    the page JSON-LD. Omit a date rather than inventing one from a recheck.
    """
    stem = Path(page).name.replace('.html', '')
    recorded = load_publication_dates(root).get(stem) or {}
    published = _long_date(data.get('date_published')) or _long_date(recorded.get('date_published'))
    modified = _long_date(data.get('date_modified')) or _long_date(recorded.get('date_modified'))
    html_pub, html_mod = html_jsonld_dates(src)
    return published or html_pub, modified or html_mod


def _root_for(path):
    resolved = Path(path).resolve()
    for parent in resolved.parents:
        if (parent / 'data/teacher-sheets/release-bindings.json').exists():
            return parent
    return ROOT


def current_approval_bound(data, root=None):
    """True only when the current edition fingerprint matches the recorded approval."""
    if data.get('candidate_status'):
        return False
    stem = Path(data.get('page') or '').name.replace('.html', '')
    recorded = (load_release_bindings(root).get(stem) or {}).get('reviewed_edition_sha256')
    if not recorded:
        return False
    return recorded == edition_fingerprint(data)


def sync_released_pdf_sha256(source, pdf):
    """Refuse to rewrite approval evidence during a routine build."""
    return None


def promote_released_edition(source, pdf, approval):
    """Write released_pdf_sha256 only after exact-edition review receipts match.

    approval must name the source hash, edition fingerprint, PDF hash, builder GO
    and independent GO. A missing or mismatched receipt fails closed.
    """
    src = Path(source)
    pdf_p = Path(pdf)
    if not src.exists() or not pdf_p.exists():
        raise ValueError('promotion requires the exact source and PDF')
    if not isinstance(approval, dict):
        raise ValueError('promotion requires an approval receipt')
    raw = src.read_bytes()
    data = json.loads(raw)
    if data.get('candidate_status'):
        raise ValueError('candidate editions are ineligible for release promotion')
    if release_state(src) != 'reviewed':
        raise ValueError('promotion requires a reviewed source')
    source_hash = hashlib.sha256(raw).hexdigest()
    pdf_hash = hashlib.sha256(pdf_p.read_bytes()).hexdigest()
    edition_hash = edition_fingerprint(data)
    required = {
        'source_sha256': source_hash,
        'edition_sha256': edition_hash,
        'pdf_sha256': pdf_hash,
    }
    for key, expected in required.items():
        if approval.get(key) != expected:
            raise ValueError(f'promotion receipt {key} does not match the exact edition')
    builder = approval.get('builder_go') or {}
    independent = approval.get('independent_go') or {}
    if not (builder.get('seat') and builder.get('sha') and independent.get('seat') and independent.get('sha')):
        raise ValueError('promotion requires builder and independent GO receipts')
    if builder.get('seat') == independent.get('seat'):
        raise ValueError('promotion requires two distinct seats')
    if builder.get('sha') != independent.get('sha'):
        raise ValueError('promotion requires both GO receipts to name the same reviewed head')
    if approval.get('reviewed_edition_sha256') != edition_hash:
        raise ValueError('promotion requires the current edition fingerprint')
    root = _root_for(src)
    bindings_path = root / 'data/teacher-sheets/release-bindings.json'
    bindings = json.loads(bindings_path.read_text(encoding='utf-8'))
    stem = src.stem
    recorded = (bindings.get('sheets') or {}).get(stem) or {}
    if recorded.get('reviewed_edition_sha256') != edition_hash and approval.get('rebind_current_edition') is not True:
        raise ValueError('promotion cannot leave a stale edition binding')
    data['released_pdf_sha256'] = pdf_hash
    src.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    sheets = bindings.setdefault('sheets', {})
    entry = dict(sheets.get(stem) or {})
    entry['page'] = data.get('page') or f'{stem}.html'
    entry['version'] = data.get('version')
    entry['reviewed_edition_sha256'] = edition_hash
    entry['released_pdf_sha256'] = pdf_hash
    sheets[stem] = entry
    bindings_path.write_text(json.dumps(bindings, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return pdf_hash


def check_release_hash_sync(pages, root='.'):
    """Return problems for reviewed sheets whose PDF is not the approved artifact.

    Candidates are ineligible and must not be treated as reviewed. This checker
    never repairs a hash.
    """
    base = Path(root)
    problems = []
    for page in pages:
        stem = page[:-5] if page.endswith('.html') else page
        src = base / 'data/teacher-sheets/en' / f'{stem}.json'
        pdf = base / 'assets/teacher-sheets' / f'{stem}-teacher-sheet.pdf'
        if not src.exists() or not pdf.exists():
            problems.append(f'{stem}: missing source or PDF')
            continue
        d = json.loads(src.read_text(encoding='utf-8'))
        if d.get('candidate_status'):
            if base.resolve() == Path('.').resolve() and pdf_sitemap_eligible(pdf):
                problems.append(f'{stem}: candidate edition is sitemap-eligible')
            continue
        if release_state(src) != 'reviewed':
            problems.append(f'{stem}: source release_state is {release_state(src)}, expected reviewed')
            continue
        actual = hashlib.sha256(pdf.read_bytes()).hexdigest()
        recorded = d.get('released_pdf_sha256')
        if recorded != actual:
            problems.append(f'{stem}: released_pdf_sha256 mismatch (source={recorded}, pdf={actual})')
        if base.resolve() == Path('.').resolve() and pdf_release_state(pdf) != 'reviewed':
            problems.append(f'{stem}: pdf_release_state returned {pdf_release_state(pdf)}, expected reviewed')
    return problems


def check_invariants(root='.'):
    """Fail-closed checks for dates, candidate eligibility, and build/promotion split."""
    base = Path(root)
    problems = []
    generator = (base / 'scripts/teacher-sheet-v2.py').read_text(encoding='utf-8')
    pdf_builder = (base / 'scripts/teacher-sheet-v2-pdf.py').read_text(encoding='utf-8')
    if "d.get('date_published') or d['sources_checked']" in generator or 'd.get("date_published") or d["sources_checked"]' in generator:
        problems.append('generator infers datePublished from sources_checked')
    if "d.get('date_modified') or d['sources_checked']" in generator or 'd.get("date_modified") or d["sources_checked"]' in generator:
        problems.append('generator infers dateModified from sources_checked')
    if 'sync_released_pdf_sha256' in pdf_builder:
        problems.append('routine PDF build still calls sync_released_pdf_sha256')
    dates = load_publication_dates(base)
    bindings = load_release_bindings(base)
    if not dates:
        problems.append('publication-dates.json is missing or empty')
    if not bindings:
        problems.append('release-bindings.json is missing or empty')
    for src in sorted((base / 'data/teacher-sheets/en').glob('*.json')):
        data = json.loads(src.read_text(encoding='utf-8'))
        stem = src.stem
        page = data.get('page') or f'{stem}.html'
        recorded = dates.get(stem) or {}
        if not recorded.get('date_published') or not recorded.get('date_modified'):
            problems.append(f'{stem}: missing verified publication dates')
        html_path = base / page
        if html_path.exists():
            html_pub, html_mod = html_jsonld_dates(html_path.read_text(encoding='utf-8'))
            if html_pub and recorded.get('date_published') and html_pub != _long_date(recorded.get('date_published')):
                problems.append(f'{stem}: published datePublished {html_pub} != recorded {recorded.get("date_published")}')
            if html_mod and recorded.get('date_modified') and html_mod != _long_date(recorded.get('date_modified')):
                problems.append(f'{stem}: published dateModified {html_mod} != recorded {recorded.get("date_modified")}')
        pdf = base / 'assets/teacher-sheets' / f'{stem}-teacher-sheet.pdf'
        sitemap = base / 'sitemap-teacher-sheets.xml'
        listed = sitemap.exists() and f'{stem}-teacher-sheet.pdf' in sitemap.read_text(encoding='utf-8')
        if pdf.exists():
            pdf_arg = str(pdf.relative_to(base)) if base.resolve() == Path('.').resolve() else str(pdf)
            eligible = pdf_sitemap_eligible(pdf_arg) if base.resolve() == Path('.').resolve() else pdf_release_state(pdf) != 'draft'
            if listed and not eligible:
                problems.append(f'{stem}: ineligible PDF is listed in sitemap-teacher-sheets.xml')
        if data.get('candidate_status'):
            if pdf.exists() and base.resolve() == Path('.').resolve() and pdf_sitemap_eligible(str(pdf.relative_to(base)) if base.resolve() == Path('.').resolve() else pdf):
                problems.append(f'{stem}: candidate edition is eligible for released stamp or sitemap')
            if listed:
                problems.append(f'{stem}: candidate PDF is listed in sitemap-teacher-sheets.xml')
            continue
        binding = bindings.get(stem) or {}
        if binding.get('reviewed_edition_sha256') != edition_fingerprint(data):
            problems.append(f'{stem}: current edition fingerprint is not bound to the recorded approval')
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description='Teacher-sheet release invariants and explicit promotion')
    parser.add_argument('--check', action='store_true', help='fail closed on date, candidate, and promotion invariants')
    parser.add_argument('--promote', action='store_true')
    parser.add_argument('--source')
    parser.add_argument('--pdf')
    parser.add_argument('--approval')
    parser.add_argument('--root', default='.')
    args = parser.parse_args(argv)
    if args.check:
        problems = check_invariants(args.root)
        if problems:
            print('\n'.join(problems))
            return 1
        print('teacher-sheet release invariants: 0 problems')
        return 0
    if args.promote:
        if not (args.source and args.pdf and args.approval):
            print('promotion requires --source, --pdf and --approval', file=sys.stderr)
            return 2
        approval = json.loads(Path(args.approval).read_text(encoding='utf-8'))
        print(promote_released_edition(args.source, args.pdf, approval))
        return 0
    parser.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
