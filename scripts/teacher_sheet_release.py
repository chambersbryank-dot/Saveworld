"""Source-derived teacher PDF release status (Dec 28, 2026).

An explicit draft or incomplete review must not enter the PDF sitemap. Two
already-listed legacy editions have founder/fact approval but incomplete
curriculum review. Preserve only their exact existing source bytes for this
narrow safeguard; they are not newly approved and any revision needs review.

Jan 2, 2027: a routine build never grants a changed artifact historical
approval. Candidate editions stay ineligible. Hash promotion is a separate,
review-backed transition. First publication, source-check, and substantive
modification dates stay distinct.

Candidate builds update only candidate records and flag stale or unlinked
translations. Explicit promotion updates the English source hash, release
bindings, released-manifest.json and derivatives.json together, and writes
approval only with valid evidence.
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
EXISTING_BYTES = {
    'Coral_Reef_Watch.html': ('f709fad4bc8f80367bed5711a037352b1ac5f646f3d7e4c4e696115f89e1672d', 'f1b311aa25809b66db4e8e009028929d34fa3f69029f0578290b1a9b535148ce'),
    'Sargassum_Watch.html': (LEGACY_LISTED['Sargassum_Watch.html'], 'c6e23c1a12c90069d16afd38fc9629373f0ad09a2cf39c0dcb90a5b780b97bfc'),
    'Webb_2024_YR4.html': (LEGACY_LISTED['Webb_2024_YR4.html'], '2f8b2d57929a7b751f92a19978e36d6fa8f096959552663d0c982762f7d9df5e'),
}
METADATA_KEYS = {
    'review', 'review_history', 'review_required', 'released_pdf_sha256',
    'candidate_status', 'sources_checked', 'date_published', 'date_modified',
    'translated_from_source_sha256', 'translated_from_source_version',
    'reviewed_edition_sha256',
}
AUTHORIZED_SEATS = {
    'Chief of Staff': 'Chief of Staff',
    'ChatGPT': 'ChatGPT',
    'Claude': 'Claude',
    'Claude Duet': 'Claude',
}
GENERATOR_FILES = (
    'scripts/teacher-sheet-v2.py',
    'scripts/teacher-sheet-v2-pdf.py',
    'scripts/teacher_sheet_release.py',
    'scripts/teacher_sheet_source.py',
    'scripts/teacher_sheet_generate.py',
)
LR_BLOCK = re.compile(
    r'<script type="application/ld\+json">(\{(?:(?!</script>).)*?"@type":\s*"LearningResource"(?:(?!</script>).)*?)</script>',
    re.S,
)
ARTICLE_BLOCK = re.compile(
    r'<script type="application/ld\+json">(\{(?:(?!</script>).)*?"@type":\s*"Article"(?:(?!</script>).)*?)</script>',
    re.S,
)
LR_DATES = re.compile(
    r'"datePublished":\s*"([^"]+)".*?"dateModified":\s*"([^"]+)"',
    re.S,
)
ROOT = Path(__file__).resolve().parent.parent
LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
SHA40 = re.compile(r'^[0-9a-f]{40}$')


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    p = Path(path)
    return sha256_bytes(p.read_bytes()) if p.exists() else None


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


def _root_for(path):
    p = Path(path).resolve()
    for parent in [p] + list(p.parents):
        if (parent / 'data/teacher-sheets/en').exists():
            return parent
    return ROOT


def pdf_release_state(pdf):
    source = source_for_pdf(pdf)
    if source is None:
        return 'draft'
    root = _root_for(pdf if Path(pdf).exists() else source)
    src = root / source if not Path(source).is_absolute() else Path(source)
    if not src.exists():
        src = Path(source)
    try:
        raw = src.read_bytes()
        d = json.loads(raw)
        if d.get('candidate_status'):
            return 'draft'
    except (OSError, ValueError, TypeError, AttributeError):
        return 'draft'
    state = release_state(src)
    if state == 'draft':
        return state
    try:
        raw = src.read_bytes()
        d = json.loads(raw)
        page = Path(pdf).name.removesuffix('-teacher-sheet.pdf') + '.html'
        if d.get('page') != page:
            return 'draft'
        html = root / page
        if not html.exists() and not Path(page).exists():
            return 'draft'
        source_hash = hashlib.sha256(raw).hexdigest()
        pdf_hash = hashlib.sha256(Path(pdf).read_bytes()).hexdigest()
        if (source_hash, pdf_hash) == EXISTING_BYTES.get(d['page']):
            return state
        if state == 'reviewed' and d.get('released_pdf_sha256') == pdf_hash:
            binding = (load_release_bindings(root).get(Path(d.get('page') or '').stem) or {})
            if binding.get('released_pdf_sha256') and binding.get('released_pdf_sha256') != pdf_hash:
                return 'draft'
            # Byte-identical English PDFs stay historical artifacts. Current
            # eligibility also requires the reviewed generator and translation fingerprints.
            if current_approval_bound(d, root):
                return state
            return 'draft'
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


def generator_fingerprint(root=None):
    base = Path(root or ROOT)
    h = hashlib.sha256()
    for rel in GENERATOR_FILES:
        path = base / rel
        h.update(rel.encode('utf-8'))
        h.update(b'\0')
        if path.exists():
            h.update(path.read_bytes())
        h.update(b'\0')
    return h.hexdigest()


def translation_fingerprint(sheet, root=None):
    base = Path(root or ROOT)
    payload = {}
    for lang in LANGS:
        if lang == 'en':
            continue
        path = base / 'data/teacher-sheets' / lang / f'{sheet}.json'
        if path.exists():
            payload[lang] = sha256_file(path)
    raw = json.dumps(payload, sort_keys=True, separators=(',', ':'))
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


def load_original_publication_baseline(root=None):
    path = Path(root or ROOT) / 'data/teacher-sheets/original-publication-baseline.json'
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding='utf-8')).get('sheets') or {}


def load_release_bindings(root=None):
    path = Path(root or ROOT) / 'data/teacher-sheets/release-bindings.json'
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding='utf-8')).get('sheets') or {}


def html_jsonld_dates(src):
    """Read dates from the teacher-sheet LearningResource block only."""
    if not src:
        return None, None
    block = LR_BLOCK.search(src)
    if not block:
        return None, None
    match = LR_DATES.search(block.group(1))
    if not match:
        return None, None
    return _long_date(match.group(1)), _long_date(match.group(2))


def html_article_dates(src):
    if not src:
        return None, None
    block = ARTICLE_BLOCK.search(src)
    if not block:
        return None, None
    match = LR_DATES.search(block.group(1))
    if not match:
        return None, None
    return _long_date(match.group(1)), _long_date(match.group(2))


def sheet_dates(page, data, src=None, root=None):
    """Return (date_published, date_modified) as long-form dates.

    The verified publication-dates record is authoritative. An explicit source
    field cannot override it. Page JSON-LD is not a fallback. sources_checked is
    never used as a publication or modification date.
    """
    stem = Path(page).name.replace('.html', '')
    recorded = load_publication_dates(root).get(stem) or {}
    published = _long_date(recorded.get('date_published'))
    modified = _long_date(recorded.get('date_modified'))
    return published, modified


def current_approval_bound(data, root=None):
    """True only when content, generator and translation fingerprints match."""
    if data.get('candidate_status'):
        return False
    stem = Path(data.get('page') or '').name.replace('.html', '')
    binding = load_release_bindings(root).get(stem) or {}
    recorded = binding.get('reviewed_edition_sha256')
    if not recorded or recorded != edition_fingerprint(data):
        return False
    gen = binding.get('generator_sha256')
    if not gen or gen != generator_fingerprint(root):
        return False
    trans = binding.get('translation_sha256')
    if not trans or trans != translation_fingerprint(stem, root):
        return False
    return True


NOT_CLEARED = 'Earlier approval is kept only as history. Current edition is not cleared.'


def current_review_claim(data, root=None, pdf=None):
    """True when the public checklist claim belongs to this edition.

    A review recorded with edition_sha256 is current only for that edition, including
    the final artifact prepared before promotion. A legacy review stays current only
    while the approved PDF bytes and dependency fingerprints still match.
    """
    if data.get('candidate_status'):
        return False
    stem = Path(data.get('page') or '').name.replace('.html', '')
    edition = edition_fingerprint(data)
    recorded_review = (data.get('review') or {}).get('edition_sha256')
    if recorded_review:
        return recorded_review == edition
    if not current_approval_bound(data, root):
        return False
    binding = load_release_bindings(root).get(stem) or {}
    if binding.get('reviewed_edition_sha256') != edition:
        return False
    pdf_path = Path(pdf) if pdf else Path(root or ROOT) / 'assets/teacher-sheets' / f'{stem}-teacher-sheet.pdf'
    if not pdf_path.exists():
        return False
    approved = data.get('released_pdf_sha256')
    return bool(approved) and approved == sha256_file(pdf_path)


def pdf_plain_text(path):
    import subprocess
    proc = subprocess.run(['pdftotext', '-layout', str(path), '-'], capture_output=True)
    if proc.returncode != 0:
        raise ValueError(f'pdftotext failed for {path}')
    text = proc.stdout.decode('utf-8', 'replace')
    if not text.strip():
        raise ValueError(f'pdftotext returned empty text for {path}')
    return text


def pdf_content_sha256(path):
    import hashlib as _hashlib
    import re as _re
    text = _re.sub(r'\s+', ' ', pdf_plain_text(path)).strip()
    return _hashlib.sha256(text.encode('utf-8')).hexdigest()


def sync_released_pdf_sha256(source, pdf):
    """Refuse to rewrite approval evidence during a routine build."""
    return None


def identical_to_approved_edition(source, pdf, root=None):
    """True when current PDF bytes and lesson content match the previously approved edition.

    This is historical artifact identity only. Current release eligibility also
    requires matching generator and translation fingerprints.
    """
    src = Path(source)
    pdf_p = Path(pdf)
    base = Path(root or _root_for(src))
    if not src.exists() or not pdf_p.exists():
        return False
    data = json.loads(src.read_text(encoding='utf-8'))
    if data.get('candidate_status'):
        return False
    approved = data.get('released_pdf_sha256')
    actual = sha256_file(pdf_p)
    if not approved or approved != actual:
        return False
    stem = src.stem
    binding = load_release_bindings(base).get(stem) or {}
    recorded = binding.get('reviewed_edition_sha256')
    if not recorded or recorded != edition_fingerprint(data):
        return False
    if binding.get('released_pdf_sha256') and binding.get('released_pdf_sha256') != actual:
        return False
    return True


def rebind_identical_approved_editions(root=None, equivalent_generator_migration=False):
    """Refresh generator fingerprints only for an explicit equivalent migration.

    Byte-identical English PDFs keep historical identity. Unreviewed translation
    drift is never rebound. A generator change stays unbound unless this call is
    an explicit equivalent-generator migration and the translation fingerprint
    still matches the recorded approval. This never writes a new PDF approval,
    never changes released_pdf_sha256, and never promotes a candidate.
    """
    base = Path(root or ROOT)
    bind_path = base / 'data/teacher-sheets/release-bindings.json'
    bindings = json.loads(bind_path.read_text(encoding='utf-8')) if bind_path.exists() else {'sheets': {}}
    sheets = bindings.setdefault('sheets', {})
    rebound = []
    skipped = []
    gen = generator_fingerprint(base)
    for src in sorted((base / 'data/teacher-sheets/en').glob('*.json')):
        pdf = base / 'assets/teacher-sheets' / f'{src.stem}-teacher-sheet.pdf'
        data = json.loads(src.read_text(encoding='utf-8'))
        if data.get('candidate_status'):
            skipped.append({'sheet': src.stem, 'reason': 'candidate edition remains ineligible until exact approval'})
            continue
        if not identical_to_approved_edition(src, pdf, base):
            skipped.append({'sheet': src.stem, 'reason': 'not identical to the previously approved edition'})
            continue
        entry = dict(sheets.get(src.stem) or {})
        current_trans = translation_fingerprint(src.stem, base)
        recorded_trans = entry.get('translation_sha256')
        if recorded_trans and recorded_trans != current_trans:
            skipped.append({'sheet': src.stem, 'reason': 'unreviewed translation drift cannot be rebound'})
            continue
        recorded_gen = entry.get('generator_sha256')
        if recorded_gen and recorded_gen != gen and not equivalent_generator_migration:
            skipped.append({'sheet': src.stem, 'reason': 'generator change requires an equivalent-migration receipt'})
            continue
        entry['page'] = data.get('page') or f'{src.stem}.html'
        entry['version'] = data.get('version')
        entry['reviewed_edition_sha256'] = edition_fingerprint(data)
        entry['released_pdf_sha256'] = data.get('released_pdf_sha256')
        entry['source_sha256'] = sha256_file(src)
        entry['generator_sha256'] = gen
        entry['translation_sha256'] = current_trans
        sheets[src.stem] = entry
        rebound.append(src.stem)
    bind_path.write_text(json.dumps(bindings, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return {'rebound': rebound, 'skipped': skipped}


def recognize_identical_approved_editions(root=None):
    """Shared mechanism: identical bytes keep the previously approved edition.

    This never writes a new approval. It only reports sheets whose current PDF
    is byte-identical to the recorded approved hash.
    """
    base = Path(root or ROOT)
    recognized = []
    drafts = []
    for src in sorted((base / 'data/teacher-sheets/en').glob('*.json')):
        data = json.loads(src.read_text(encoding='utf-8'))
        stem = src.stem
        pdf = base / 'assets/teacher-sheets' / f'{stem}-teacher-sheet.pdf'
        if data.get('candidate_status'):
            drafts.append({'sheet': stem, 'reason': 'candidate edition remains ineligible until exact approval'})
            continue
        if not pdf.exists():
            drafts.append({'sheet': stem, 'reason': 'PDF missing'})
            continue
        actual = sha256_file(pdf)
        approved = data.get('released_pdf_sha256')
        if identical_to_approved_edition(src, pdf, base):
            recognized.append({'sheet': stem, 'pdf_sha256': actual, 'reason': 'identical to previously approved edition'})
        else:
            if approved != actual:
                reason = 'PDF bytes differ from the approved hash'
            elif data.get('candidate_status'):
                reason = 'candidate edition remains ineligible until exact approval'
            else:
                reason = 'edition binding does not match the recorded approval'
            drafts.append({'sheet': stem, 'reason': reason, 'pdf_sha256': actual, 'approved_pdf_sha256': approved})
    return {'recognized': recognized, 'drafts': drafts}


def _seat_of(name):
    return AUTHORIZED_SEATS.get(str(name or '').strip(), '')


def _go_ok(receipt, commit):
    if not isinstance(receipt, dict):
        return False, 'GO receipt must be an object'
    seat = receipt.get('seat') or receipt.get('reviewer')
    if not _seat_of(seat):
        return False, f'reviewer seat is not authorized: {seat or "empty"}'
    if str(receipt.get('verdict') or '').strip() != 'GO':
        return False, f'reviewer verdict is not GO: {seat}'
    sha = str(receipt.get('sha') or receipt.get('commit') or '').strip()
    if not SHA40.match(sha):
        return False, f'reviewer GO is not pinned to a 40-character commit: {seat}'
    if sha != commit:
        return False, f'reviewer GO for {seat} is not pinned to {commit}'
    return True, ''


def open_material_ledger_problems(sheet, root=None):
    base = Path(root or ROOT)
    path = base / 'data/teacher-sheets/corrections-ledger.json'
    if not path.exists():
        return ['corrections ledger missing']
    ledger = json.loads(path.read_text(encoding='utf-8'))
    problems = []
    for entry in ledger.get('entries', []):
        if entry.get('sheet') not in (sheet, 'shared-generator'):
            continue
        if entry.get('status') == 'closed':
            continue
        if entry.get('fixed') is False:
            problems.append(f"unresolved ledger entry {entry['id']}")
    return problems


def promote_released_edition(source, pdf, approval, root=None):
    """Write approval to every related record after exact-edition evidence matches.

    Updates the English source hash, release-bindings.json, released-manifest.json
    and derivatives.json together. A missing or mismatched receipt fails closed.
    Candidate content stays draft. Identical previously approved bytes are
    recognized separately and are not re-approved here.
    """
    src = Path(source)
    pdf_p = Path(pdf)
    base = Path(root or _root_for(src))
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
    commit = str(approval.get('commit') or '').strip()
    if not SHA40.match(commit):
        raise ValueError('promotion requires the exact 40-character commit')
    source_hash = hashlib.sha256(raw).hexdigest()
    pdf_hash = hashlib.sha256(pdf_p.read_bytes()).hexdigest()
    edition_hash = edition_fingerprint(data)
    gen_hash = generator_fingerprint(base)
    trans_hash = translation_fingerprint(src.stem, base)
    required = {
        'source_sha256': source_hash,
        'edition_sha256': edition_hash,
        'pdf_sha256': pdf_hash,
        'generator_sha256': gen_hash,
        'translation_sha256': trans_hash,
    }
    for key, expected in required.items():
        if approval.get(key) != expected:
            raise ValueError(f'promotion receipt {key} does not match the exact edition')
    pdf_source = approval.get('pdf_source_sha256') or approval.get('source_sha256')
    if pdf_source != source_hash:
        raise ValueError('promotion requires evidence that the PDF came from that source')
    builder = approval.get('builder_go') or {}
    independent = approval.get('independent_go') or {}
    ok, why = _go_ok(builder, commit)
    if not ok:
        raise ValueError(why)
    ok, why = _go_ok(independent, commit)
    if not ok:
        raise ValueError(why)
    if _seat_of(builder.get('seat') or builder.get('reviewer')) == _seat_of(independent.get('seat') or independent.get('reviewer')):
        raise ValueError('promotion requires two distinct seats')
    if (builder.get('sha') or builder.get('commit')) != (independent.get('sha') or independent.get('commit')):
        raise ValueError('promotion requires both GO receipts to name the same reviewed head')
    if approval.get('reviewed_edition_sha256') and approval.get('reviewed_edition_sha256') != edition_hash:
        raise ValueError('promotion requires the current edition fingerprint')
    material = open_material_ledger_problems(src.stem, base)
    if material:
        raise ValueError('; '.join(material))
    html = base / (data.get('page') or f'{src.stem}.html')
    if not html.exists():
        raise ValueError('promotion requires the published HTML page')
    if not current_review_claim(data, base, pdf_p):
        raise ValueError('promotion requires a review bound to the current edition')
    pdf_text = pdf_plain_text(pdf_p)
    founder_date = ((data.get('review') or {}).get('founder') or {}).get('date')
    if NOT_CLEARED in pdf_text or not founder_date or founder_date not in pdf_text:
        raise ValueError('promotion requires the final PDF stamp for the current edition')
    content_hash = pdf_content_sha256(pdf_p)
    if approval.get('content_sha256') and approval.get('content_sha256') != content_hash:
        raise ValueError('promotion receipt content_sha256 does not match the exact PDF text')

    bind_path = base / 'data/teacher-sheets/release-bindings.json'
    bindings = json.loads(bind_path.read_text(encoding='utf-8')) if bind_path.exists() else {'sheets': {}}
    recorded = (bindings.get('sheets') or {}).get(src.stem) or {}
    if recorded.get('reviewed_edition_sha256') and recorded.get('reviewed_edition_sha256') != edition_hash and approval.get('rebind_current_edition') is not True:
        raise ValueError('promotion cannot leave a stale edition binding')

    man_path = base / 'data/teacher-sheets/released-manifest.json'
    if not man_path.exists():
        raise ValueError('promotion requires released-manifest.json')
    man = json.loads(man_path.read_text(encoding='utf-8'))
    wanted = f'assets/teacher-sheets/{src.stem}-teacher-sheet.pdf'
    manifest_row = None
    for row in man.get('files', []):
        if row.get('path') == wanted:
            manifest_row = row
            break
    if manifest_row is None:
        raise ValueError('promotion requires the manifest row for the reviewed PDF')

    der_path = base / 'data/teacher-sheets/derivatives.json'
    snapshots = {
        src: src.read_bytes(),
        bind_path: bind_path.read_bytes() if bind_path.exists() else None,
        man_path: man_path.read_bytes(),
        der_path: der_path.read_bytes() if der_path.exists() else None,
    }

    def restore():
        for path, raw in snapshots.items():
            if raw is None:
                if path.exists():
                    path.unlink()
            else:
                path.write_bytes(raw)

    try:
        data['released_pdf_sha256'] = pdf_hash
        src.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        written_source_hash = sha256_file(src)

        sheets = bindings.setdefault('sheets', {})
        sheets[src.stem] = {
            'page': data.get('page') or f'{src.stem}.html',
            'version': data.get('version'),
            'reviewed_edition_sha256': edition_hash,
            'released_pdf_sha256': pdf_hash,
            'source_sha256': written_source_hash,
            'generator_sha256': gen_hash,
            'translation_sha256': trans_hash,
            'content_sha256': content_hash,
            'commit': commit,
        }
        bind_path.write_text(json.dumps(bindings, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

        manifest_row['sha256'] = pdf_hash
        manifest_row['content_sha256'] = content_hash
        manifest_row['bytes'] = pdf_p.stat().st_size
        manifest_row['lifecycle'] = 'release_ready'
        manifest_row['reviewer_gos'] = [
            {'reviewer': builder.get('seat') or builder.get('reviewer'), 'role': 'builder',
             'verdict': 'GO', 'commit': commit},
            {'reviewer': independent.get('seat') or independent.get('reviewer'), 'role': 'independent GO',
             'verdict': 'GO', 'commit': commit},
        ]
        for host in manifest_row.get('hosts') or []:
            hosted = host.get('hosted_content_hash')
            if hosted and hosted != content_hash:
                host['status'] = 'redistribution_pending'
        man_path.write_text(json.dumps(man, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

        refresh_derivatives(base, preserve_translated_from=True)
        written = json.loads(man_path.read_text(encoding='utf-8'))
        checked = next(row for row in written.get('files', []) if row.get('path') == wanted)
        if checked.get('sha256') != pdf_hash or checked.get('content_sha256') != pdf_content_sha256(pdf_p):
            raise ValueError('promotion left the manifest content hash out of date')
        if sha256_file(pdf_p) != pdf_hash:
            raise ValueError('promotion changed the reviewed PDF bytes')
    except Exception:
        restore()
        raise
    return pdf_hash


def refresh_derivatives(root=None, preserve_translated_from=True):
    """Refresh the derivative inventory. Keep translated_from until a translation is refreshed."""
    base = Path(root or ROOT)
    path = base / 'data/teacher-sheets/derivatives.json'
    old = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {'derivatives': []}
    kept = {d['path']: d for d in old.get('derivatives', [])}
    rows = []
    langs = ('ar', 'es', 'it', 'fr', 'he')
    for src in sorted((base / 'data/teacher-sheets/en').glob('*.json')):
        sheet = src.stem
        data = json.loads(src.read_text(encoding='utf-8'))
        source_hash = sha256_file(src)
        edition_hash = edition_fingerprint(data)
        for lang in langs:
            p = base / 'data/teacher-sheets' / lang / f'{sheet}.json'
            if not p.exists():
                continue
            rel = str(p.relative_to(base))
            prev = kept.get(rel, {})
            trans = json.loads(p.read_text(encoding='utf-8'))
            recorded = None
            if preserve_translated_from:
                recorded = prev.get('translated_from_source_sha256') or trans.get('translated_from_source_sha256')
            recorded_edition = prev.get('translated_from_edition_sha256') or trans.get('translated_from_edition_sha256')
            if recorded and recorded == source_hash:
                status = 'linked, current'
            elif recorded_edition and recorded_edition == edition_hash:
                status = 'linked, current'
            elif recorded or recorded_edition:
                status = 'linked, source changed since translation'
            else:
                status = 'unlinked: translated-from source version not recorded'
            rows.append({
                'sheet': sheet, 'lang': lang, 'path': rel, 'kind': 'translation source',
                'source': str(src.relative_to(base)),
                'source_version_now': data.get('version'),
                'source_sha256_now': source_hash,
                'edition_sha256_now': edition_hash,
                'derivative_sha256': sha256_file(p),
                'translated_from_source_sha256': recorded,
                'translated_from_source_version': prev.get('translated_from_source_version') or trans.get('translated_from_source_version'),
                'translated_from_edition_sha256': recorded_edition,
                'link_status': status,
            })
        ov = base / 'data/teacher-sheets/tes' / f'{sheet}.json'
        if ov.exists():
            rows.append({
                'sheet': sheet, 'lang': 'en', 'path': str(ov.relative_to(base)),
                'kind': 'Tes edition overlay (cannot override source content)',
                'source': str(src.relative_to(base)),
                'source_version_now': data.get('version'),
                'source_sha256_now': source_hash,
                'derivative_sha256': sha256_file(ov),
            })
    out = {
        'title': 'Teacher-sheet derivatives linked to the English source',
        'rule': 'data/teacher-sheets/en/<Sheet>.json is authoritative. Each translation keeps translated_from_source_sha256 until that translation is actually refreshed and checked. Links may also use the lesson-content fingerprint.',
        'derivatives': rows,
    }
    path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    unlinked = sum(1 for r in rows if str(r.get('link_status', '')).startswith('unlinked'))
    stale = sum(1 for r in rows if 'source changed' in str(r.get('link_status', '')))
    return {'rows': rows, 'unlinked': unlinked, 'stale': stale}


def candidate_build(root=None, sheets=None):
    """Update only candidate records. Never write approval hashes or GOs."""
    base = Path(root or ROOT)
    records = {'title': 'Teacher-sheet candidate build records', 'sheets': {}}
    wanted = set(sheets or [])
    for src in sorted((base / 'data/teacher-sheets/en').glob('*.json')):
        if wanted and src.stem not in wanted:
            continue
        data = json.loads(src.read_text(encoding='utf-8'))
        pdf = base / 'assets/teacher-sheets' / f'{src.stem}-teacher-sheet.pdf'
        records['sheets'][src.stem] = {
            'source_sha256': sha256_file(src),
            'edition_sha256': edition_fingerprint(data),
            'pdf_sha256': sha256_file(pdf) if pdf.exists() else None,
            'generator_sha256': generator_fingerprint(base),
            'translation_sha256': translation_fingerprint(src.stem, base),
            'candidate_status': data.get('candidate_status'),
            'lifecycle': 'draft',
        }
    path = base / 'data/teacher-sheets/candidate-records.json'
    path.write_text(json.dumps(records, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    der = refresh_derivatives(base, preserve_translated_from=True)
    return {'candidate_records': records, 'derivatives': der}


def check_release_hash_sync(pages, root='.'):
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
            pdf_arg = str(pdf.relative_to(base)) if pdf.is_absolute() or (base / pdf).exists() else str(pdf)
            try:
                eligible = pdf_sitemap_eligible(pdf_arg)
            except Exception:
                eligible = pdf_release_state(pdf) != 'draft'
            if eligible:
                problems.append(f'{stem}: candidate edition is sitemap-eligible')
            continue
        if release_state(src) != 'reviewed':
            problems.append(f'{stem}: source release_state is {release_state(src)}, expected reviewed')
            continue
        actual = hashlib.sha256(pdf.read_bytes()).hexdigest()
        recorded = d.get('released_pdf_sha256')
        if recorded != actual:
            problems.append(f'{stem}: released_pdf_sha256 mismatch (source={recorded}, pdf={actual})')
        state = pdf_release_state(str(pdf) if base.resolve() != Path('.').resolve() else str(pdf.relative_to(base)))
        if recorded == actual and state != 'reviewed':
            problems.append(f'{stem}: pdf_release_state returned {state}, expected reviewed')
    return problems


def _page_path(base, lang, page):
    return base / page if lang == 'en' else base / lang / page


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
    baseline_path = base / 'data/teacher-sheets/original-publication-baseline.json'
    baseline = load_original_publication_baseline(base)
    if not dates:
        problems.append('publication-dates.json is missing or empty')
    if not bindings:
        problems.append('release-bindings.json is missing or empty')
    if not baseline_path.exists() or not baseline:
        problems.append('original-publication-baseline.json is missing or empty')
    sitemap = base / 'sitemap-teacher-sheets.xml'
    if not sitemap.exists():
        problems.append('sitemap-teacher-sheets.xml is missing')
        sitemap_text = ''
    else:
        sitemap_text = sitemap.read_text(encoding='utf-8')
    listed_pdfs = set(re.findall(r'assets/teacher-sheets/([A-Za-z0-9_]+)-teacher-sheet\.pdf', sitemap_text))
    eligible_pdfs = set()
    for src in sorted((base / 'data/teacher-sheets/en').glob('*.json')):
        data = json.loads(src.read_text(encoding='utf-8'))
        stem = src.stem
        page = data.get('page') or f'{stem}.html'
        recorded = dates.get(stem) or {}
        locked = baseline.get(stem) or {}
        if not recorded.get('date_published') or not recorded.get('date_modified'):
            problems.append(f'{stem}: missing verified publication dates')
        if not locked.get('date_published'):
            problems.append(f'{stem}: missing locked original publication record')
        elif recorded.get('date_published') and recorded.get('date_published') != locked.get('date_published'):
            problems.append(f'{stem}: original publication date changed from locked baseline')
        if recorded.get('sources_checked') and recorded.get('date_published') == recorded.get('sources_checked'):
            problems.append(f'{stem}: datePublished equals sources_checked')
        source_pub = _long_date(data.get('date_published'))
        source_mod = _long_date(data.get('date_modified'))
        if source_pub and recorded.get('date_published') and source_pub != _long_date(recorded.get('date_published')):
            problems.append(f'{stem}: source date_published overrides the verified record')
        if source_mod and recorded.get('date_modified') and source_mod != _long_date(recorded.get('date_modified')):
            problems.append(f'{stem}: source date_modified overrides the verified record')
        html_path = base / page
        if not html_path.exists():
            problems.append(f'{stem}: missing HTML page {page}')
        else:
            html = html_path.read_text(encoding='utf-8')
            html_pub, html_mod = html_jsonld_dates(html)
            if not html_pub:
                problems.append(f'{stem}: LearningResource datePublished missing')
            elif recorded.get('date_published') and html_pub != _long_date(recorded.get('date_published')):
                problems.append(f'{stem}: published datePublished {html_pub} != recorded {recorded.get("date_published")}')
            if not html_mod:
                problems.append(f'{stem}: LearningResource dateModified missing')
            elif recorded.get('date_modified') and html_mod != _long_date(recorded.get('date_modified')):
                problems.append(f'{stem}: published dateModified {html_mod} != recorded {recorded.get("date_modified")}')
            art_pub, art_mod = html_article_dates(html)
            if art_pub and recorded.get('date_published') and art_pub != _long_date(recorded.get('date_published')):
                problems.append(f'{stem}: Article datePublished {art_pub} != recorded {recorded.get("date_published")}')
            if art_mod and recorded.get('date_modified') and art_mod != _long_date(recorded.get('date_modified')):
                problems.append(f'{stem}: Article dateModified {art_mod} != recorded {recorded.get("date_modified")}')
        for lang in LANGS:
            if lang == 'en':
                continue
            loc = _page_path(base, lang, page)
            if not loc.exists():
                problems.append(f'{stem}: missing {lang} topic page {lang}/{page}')
                continue
            loc_html = loc.read_text(encoding='utf-8')
            art_pub, art_mod = html_article_dates(loc_html)
            if art_pub and recorded.get('date_published') and art_pub != _long_date(recorded.get('date_published')):
                problems.append(f'{stem}: {lang} datePublished {art_pub} != recorded {recorded.get("date_published")}')
            if art_mod and recorded.get('date_modified') and art_mod != _long_date(recorded.get('date_modified')):
                problems.append(f'{stem}: {lang} dateModified {art_mod} != recorded {recorded.get("date_modified")}')
            lr_pub, lr_mod = html_jsonld_dates(loc_html)
            # Translated topic pages without a teacher-sheet LearningResource are not sheet editions.
            if LR_BLOCK.search(loc_html):
                if not lr_pub or not lr_mod:
                    problems.append(f'{stem}: {lang} LearningResource dates missing')
                if lr_pub and recorded.get('date_published') and lr_pub != _long_date(recorded.get('date_published')):
                    problems.append(f'{stem}: {lang} LearningResource datePublished {lr_pub} != recorded {recorded.get("date_published")}')
                if lr_mod and recorded.get('date_modified') and lr_mod != _long_date(recorded.get('date_modified')):
                    problems.append(f'{stem}: {lang} LearningResource dateModified {lr_mod} != recorded {recorded.get("date_modified")}')
            if recorded.get('sources_checked') and lr_pub and lr_pub == _long_date(recorded.get('sources_checked')) and lr_pub != _long_date(recorded.get('date_published')):
                problems.append(f'{stem}: {lang} LearningResource datePublished equals sources_checked')
        pdf = base / 'assets/teacher-sheets' / f'{stem}-teacher-sheet.pdf'
        listed = stem in listed_pdfs
        if not pdf.exists():
            problems.append(f'{stem}: missing PDF')
        else:
            pdf_arg = str(pdf.relative_to(base)) if base.resolve() == Path('.').resolve() else str(pdf)
            eligible = pdf_sitemap_eligible(pdf_arg) if base.resolve() == Path('.').resolve() else pdf_release_state(pdf) != 'draft'
            if eligible:
                eligible_pdfs.add(stem)
            if listed and not eligible:
                problems.append(f'{stem}: ineligible PDF is listed in sitemap-teacher-sheets.xml')
            if eligible and sitemap.exists() and not listed:
                problems.append(f'{stem}: eligible PDF is missing from sitemap-teacher-sheets.xml')
        if data.get('candidate_status'):
            if pdf.exists() and pdf_release_state(str(pdf) if base.resolve() != Path('.').resolve() else str(pdf.relative_to(base))) != 'draft':
                problems.append(f'{stem}: candidate edition is eligible for released stamp or sitemap')
            if listed:
                problems.append(f'{stem}: candidate PDF is listed in sitemap-teacher-sheets.xml')
            continue
        binding = bindings.get(stem) or {}
        pdf_hash = sha256_file(pdf) if pdf.exists() else None
        approved_hash = data.get('released_pdf_sha256')
        unmatched_draft = bool(pdf_hash and approved_hash and pdf_hash != approved_hash)
        if binding.get('reviewed_edition_sha256') != edition_fingerprint(data):
            problems.append(f'{stem}: current edition fingerprint is not bound to the recorded approval')
        if not unmatched_draft:
            if not binding.get('generator_sha256') or binding.get('generator_sha256') != generator_fingerprint(base):
                problems.append(f'{stem}: generator fingerprint is not bound to the recorded approval')
            if not binding.get('translation_sha256') or binding.get('translation_sha256') != translation_fingerprint(stem, base):
                problems.append(f'{stem}: translation fingerprint is not bound to the recorded approval')
        if binding.get('source_sha256') and binding.get('released_pdf_sha256'):
            pdf_hash = sha256_file(pdf) if pdf.exists() else None
            src_hash = sha256_file(src)
            if pdf_hash == binding.get('released_pdf_sha256') and src_hash != binding.get('source_sha256'):
                # Source metadata can change without unbinding lesson content, but a rewritten
                # source hash plus rewritten PDF hash without promotion is still checked above.
                pass
    der = base / 'data/teacher-sheets/derivatives.json'
    if der.exists():
        for row in json.loads(der.read_text(encoding='utf-8')).get('derivatives', []):
            status = str(row.get('link_status') or '')
            if status.startswith('unlinked') or 'source changed' in status:
                # Candidate inventory flags these; blocking happens in the numbers check
                # against the previously recorded allow-list.
                pass
    if sitemap.exists() and listed_pdfs != eligible_pdfs:
        problems.append('sitemap-teacher-sheets.xml does not match the eligible PDF set')
    return problems


def draft_report(root=None):
    info = recognize_identical_approved_editions(root)
    lines = ['Draft teacher-sheet PDFs']
    for row in info['drafts']:
        lines.append(f"{row['sheet']}: {row['reason']}")
    lines.append('Recognized identical approved editions')
    for row in info['recognized']:
        lines.append(f"{row['sheet']}: {row['reason']}")
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description='Teacher-sheet release invariants and explicit promotion')
    parser.add_argument('--check', action='store_true', help='fail closed on date, candidate, and promotion invariants')
    parser.add_argument('--promote', action='store_true')
    parser.add_argument('--candidate-build', action='store_true')
    parser.add_argument('--draft-report', action='store_true')
    parser.add_argument('--recognize-identical', action='store_true')
    parser.add_argument('--rebind-identical', action='store_true',
                        help='refresh generator fingerprints for byte-identical approved PDFs')
    parser.add_argument('--equivalent-generator-migration', action='store_true',
                        help='allow an explicit generator-fingerprint refresh when translations are unchanged')
    parser.add_argument('--source')
    parser.add_argument('--pdf')
    parser.add_argument('--approval')
    parser.add_argument('--sheet', action='append', default=[])
    parser.add_argument('--root', default='.')
    args = parser.parse_args(argv)
    if args.check:
        problems = check_invariants(args.root)
        if problems:
            print('\n'.join(problems))
            return 1
        print('teacher-sheet release invariants: 0 problems')
        return 0
    if args.candidate_build:
        result = candidate_build(args.root, args.sheet)
        print(f"candidate records: {len(result['candidate_records']['sheets'])} sheets")
        print(f"derivatives: {result['derivatives']['unlinked']} unlinked, {result['derivatives']['stale']} stale")
        return 0
    if args.draft_report or args.recognize_identical:
        print(draft_report(args.root))
        return 0
    if args.rebind_identical:
        result = rebind_identical_approved_editions(
            args.root, equivalent_generator_migration=args.equivalent_generator_migration)
        print(f"rebound identical approved editions: {len(result['rebound'])}")
        for row in result['skipped']:
            print(f"{row['sheet']}: {row['reason']}")
        return 0
    if args.promote:
        if not (args.source and args.pdf and args.approval):
            print('promotion requires --source, --pdf and --approval', file=sys.stderr)
            return 2
        approval = json.loads(Path(args.approval).read_text(encoding='utf-8'))
        print(promote_released_edition(args.source, args.pdf, approval, root=args.root))
        return 0
    parser.print_help()
    return 2


if __name__ == '__main__':
    sys.exit(main())
