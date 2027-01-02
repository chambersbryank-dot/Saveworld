"""Source-derived teacher PDF release status (Dec 28, 2026).

An explicit draft or incomplete review must not enter the PDF sitemap. Two
already-listed legacy editions have founder/fact approval but incomplete
curriculum review. Preserve only their exact existing source bytes for this
narrow safeguard; they are not newly approved and any revision needs review.
"""
import hashlib
import json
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
            return state
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return 'draft'


def pdf_sitemap_eligible(pdf):
    return pdf_release_state(pdf) != 'draft'

def sync_released_pdf_sha256(source, pdf):
    """Update released_pdf_sha256 in an English source JSON when the sheet is reviewed (not a candidate)."""
    src = Path(source)
    pdf_p = Path(pdf)
    if not src.exists() or not pdf_p.exists():
        return None
    d = json.loads(src.read_text(encoding='utf-8'))
    if d.get('candidate_status') or release_state(src) != 'reviewed':
        return None
    new_sha = hashlib.sha256(pdf_p.read_bytes()).hexdigest()
    if d.get('released_pdf_sha256') != new_sha:
        d['released_pdf_sha256'] = new_sha
        src.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return new_sha


def check_release_hash_sync(pages, root='.'):
    """Return problem messages for any reviewed English sheet whose built site PDF falls back to draft."""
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
            continue
        if release_state(src) != 'reviewed':
            problems.append(f'{stem}: source release_state is {release_state(src)}, expected reviewed')
            continue
        actual = hashlib.sha256(pdf.read_bytes()).hexdigest()
        recorded = d.get('released_pdf_sha256')
        if recorded != actual:
            problems.append(f'{stem}: released_pdf_sha256 mismatch (source={recorded}, pdf={actual})')
        # Also verify pdf_release_state directly when running from repo root
        if base.resolve() == Path('.').resolve() and pdf_release_state(pdf) != 'reviewed':
            problems.append(f'{stem}: pdf_release_state returned {pdf_release_state(pdf)}, expected reviewed')
    return problems
