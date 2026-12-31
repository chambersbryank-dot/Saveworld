#!/usr/bin/env python3
"""Priority 2 SEO & editorial upgrades (Dec 20 2026).

1. Search-intent titles (Topic: Clear Hook | Saving Planets) in all six languages,
   with homepage titles that no longer hard-code a changing solution count.
2. Reconcile stale catalog totals (314 / 305 / 286) to the Solutions directory.
3. Keep hub intros; Upcoming Launches already has ul-bluf in all six languages.
4. Mark English pages that still show a draft / fact-checking-pending teacher-sheet
   banner as noindex, follow. Banners stay on the page.

Writes i18n/seo-meta.json so scripts/seo-fix.py keeps the new titles.
Idempotent. Usage: python3 scripts/seo-priority2.py
"""
from __future__ import annotations

import html
import json
import os
import re
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(ROOT)

LANGS = ["en", "fr", "es", "ar", "it", "he"]
BRAND = " | Saving Planets"
TITLE_MAX = 60
TITLE_MIN = 30
SITE = json.load(open("assets/data/solutions.json", encoding="utf8"))
N = int(SITE["site"]["solutions"])
SOLUTION_URLS = {p["url"] for p in SITE["pages"] if p.get("type") == "solution"}
HUBS = [
    "Earth_Observation.html",
    "Deforestation.html",
    "Lakes.html",
    "Oceans.html",
    "Planetary_Defense.html",
    "Polar.html",
    "Rivers.html",
    "Space.html",
    "Space_Disposal.html",
    "Space_Weather.html",
    "Upcoming_Launches.html",
]
COURSES = [
    "Aerodynamics_I.html",
    "Aerospace_Structures.html",
    "Aircraft_Performance.html",
    "Avionics_Systems_Engineering.html",
    "Calculus_I.html",
    "Calculus_II.html",
    "Calculus_III.html",
    "Capstone_Design.html",
    "Circuits.html",
    "Differential_Equations.html",
    "Dynamics.html",
    "Engineering_Graphics_CAD.html",
    "Flight_Dynamics_Controls.html",
    "Fluid_Mechanics.html",
    "General_Chemistry_I.html",
    "Heat_Transfer.html",
    "Intro_to_Aerospace_Engineering.html",
    "Intro_to_Programming.html",
    "Linear_Algebra.html",
    "Mechanics_of_Materials.html",
    "Numerical_Methods.html",
    "Orbital_Mechanics.html",
    "Physics_I.html",
    "Physics_II.html",
    "Probability_Statistics.html",
    "Propulsion.html",
    "Spacecraft_Design.html",
    "Statics.html",
    "Sustainable_Aviation.html",
    "Thermodynamics.html",
]
HOME_TITLE = {
    "en": "Free STEM Courses, Lessons & Solutions | Saving Planets",
    "fr": "Cours STEM gratuits, leçons et solutions | Saving Planets",
    "es": "Cursos STEM, lecciones y soluciones | Saving Planets",
    "ar": "مقررات STEM مجانية ودروس وحلول | Saving Planets",
    "it": "Corsi STEM gratis, lezioni e soluzioni | Saving Planets",
    "he": "קורסי STEM חינם, שיעורים ופתרונות | Saving Planets",
}
ARGO_TITLE = {
    "en": "Argo Ocean Floats: How They Measure the Sea | Saving Planets",
    "fr": "Flotteurs Argo : mesurer la mer | Saving Planets",
    "es": "Flotadores Argo: cómo miden el mar | Saving Planets",
    "ar": "عوّامات Argo: كيف تقيس البحر | Saving Planets",
    "it": "Galleggianti Argo: come misurano il mare | Saving Planets",
    "he": "מצופי Argo: איך הם מודדים את הים | Saving Planets",
}
DRAFT_RX = re.compile(
    r"Version 2\.0 \((?:pilot )?draft\)|Review by a person: pending|"
    r"\(draft\)|\(brouillon\)|\(borrador\)|\(bozza\)|\(مسودة\)|\(טיוטה\)|"
    r"pilot draft|fact-checking pending|human fact-checking",
    re.I,
)
STALE = (314, 305, 286, 246)
SOL_WORD = re.compile(
    r"solutions?|soluciones?|soluzioni|حلول|حلًا|حلاً|حل|פתרונות|פתרון",
    re.I,
)
TAG = {
    "fr": " · Français",
    "es": " · Español",
    "ar": " · بالعربية",
    "it": " · Italiano",
    "he": " · עברית",
}


def path_of(lang, base):
    return base if lang == "en" else f"{lang}/{base}"


def read(p):
    return open(p, encoding="utf8").read()


def write(p, s):
    old = read(p) if os.path.exists(p) else None
    if old != s:
        open(p, "w", encoding="utf8").write(s)
        return True
    return False


def unescape(s):
    return html.unescape(s or "")


def esc_text(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def esc_attr(s):
    return esc_text(s).replace('"', "&quot;")


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    return re.sub(r"\s+", " ", unescape(s)).strip()


def title_of(raw):
    m = re.search(r"<title>(.*?)</title>", raw, re.S)
    return unescape(re.sub(r"\s+", " ", m.group(1))).strip() if m else ""


def h1_of(raw):
    m = re.search(r"<h1\b[^>]*>(.*?)</h1>", raw, re.S)
    return strip_tags(m.group(1)) if m else ""


def desc_of(raw):
    m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', raw, re.I)
    if not m:
        m = re.search(r'<meta\s+content="([^"]*)"\s+name="description"', raw, re.I)
    return unescape(m.group(1)).strip() if m else ""


def core_title(t):
    t = re.sub(r"\s+", " ", t).strip()
    if t.endswith(BRAND):
        t = t[: -len(BRAND)].strip()
    t = re.sub(r"\s+[–—-]\s+(Forests|Oceans|Ocean|Lakes|Rivers|Space|Polar|Forêts|Océans|Bosques|Oceani).*$", "", t)
    return t.strip(" –-|")


DANGLING = {
    "a", "an", "the", "of", "in", "on", "to", "for", "and", "or", "with", "from", "by",
    "des", "de", "du", "la", "le", "les", "un", "une", "et", "en", "à", "au", "aux",
    "del", "el", "los", "las", "y", "con", "por", "para",
    "di", "il", "lo", "gli", "e", "da", "dans", "nel", "nella", "sul", "sulla",
    "dans", "chez", "dont", "que", "qui",
    "من", "في", "على", "و", "ال",
    "של", "את", "על", "עם", "ו",
}


def first_clause(text):
    text = re.sub(r"\s+", " ", text or "").strip()
    if not text:
        return ""
    return re.split(r"(?<=[.!?؟。])\s+", text, maxsplit=1)[0].strip(" .")


def hook_from(desc, topic, budget):
    clause = first_clause(desc)
    if not clause or budget < 12:
        return ""
    low_topic = topic.lower()
    if clause.lower().startswith(low_topic):
        clause = clause[len(topic) :].lstrip(" :,-–—")
    clause = re.sub(
        r"^(Free self-study|A free|This page lists|This page|Live)\s+",
        "",
        clause,
        flags=re.I,
    )
    # Prefer a complete clause, then a complete comma phrase. Do not cut mid-sentence.
    candidates = [clause]
    if "," in clause:
        candidates.append(clause.split(",", 1)[0])
    out = ""
    for cand in candidates:
        cand = cand.strip(" ,;:.")
        if 12 <= len(cand) <= budget:
            out = cand
            break
    if not out:
        return ""
    topic_bits = [w.lower() for w in re.findall(r"[A-Za-zÀ-ÿ\u0590-\u05FF\u0600-\u06FF]{5,}", topic)]
    if any(bit in out.lower() for bit in topic_bits):
        return ""
    # A hook that stops on a proper-name fragment is a cut-off sentence.
    last = out.split()[-1].strip(".,;:()\"'")
    if last[:1].isupper() and last.lower() not in {"nasa", "noaa", "esa", "isro", "jaxa"}:
        return ""
    if out.endswith(("'s", "’s", "–", "-", "—")):
        return ""
    if out[0].isalpha():
        out = out[0].upper() + out[1:]
    return out


def fit_title(topic, hook, lang, used):
    topic = re.sub(r"\s+", " ", topic).strip(" –-|")
    hook = re.sub(r"\s+", " ", hook or "").strip(" –-|")
    candidates = []
    if hook and hook.lower() not in topic.lower():
        candidates.append(f"{topic}: {hook}{BRAND}")
        candidates.append(f"{topic}: {hook}")
    candidates.append(f"{topic}{BRAND}")
    candidates.append(topic)
    chosen = None
    for c in candidates:
        if TITLE_MIN <= len(c) <= TITLE_MAX:
            chosen = c
            break
    if not chosen:
        # Shorten the hook, then the topic, until the branded form fits.
        base = topic
        if hook:
            short_hook = hook
            while short_hook and len(f"{base}: {short_hook}{BRAND}") > TITLE_MAX:
                short_hook = short_hook.rsplit(" ", 1)[0] if " " in short_hook else ""
            if short_hook and len(f"{base}: {short_hook}{BRAND}") <= TITLE_MAX:
                chosen = f"{base}: {short_hook}{BRAND}"
        if not chosen:
            while base and len(base + BRAND) > TITLE_MAX:
                base = base.rsplit(" ", 1)[0] if " " in base else base[: TITLE_MAX - len(BRAND)]
            chosen = (base + BRAND) if len(base) >= 12 else (base or topic)[:TITLE_MAX]
    if len(chosen) < TITLE_MIN:
        pad = chosen + BRAND if not chosen.endswith(BRAND) else chosen
        if len(pad) <= TITLE_MAX:
            chosen = pad
    # Keep titles unique inside one language.
    n = 2
    original = chosen
    while chosen in used:
        suffix = f" ({n})"
        stem = original
        if stem.endswith(BRAND):
            stem = stem[: -len(BRAND)]
        room = TITLE_MAX - len(BRAND) - len(suffix)
        chosen = stem[:room].rstrip(" :,-") + suffix + BRAND
        n += 1
    used.add(chosen)
    return chosen


def set_title(raw, title):
    t_text = esc_text(title)
    t_attr = esc_attr(title)
    raw = re.sub(r"<title>.*?</title>", f"<title>{t_text}</title>", raw, count=1, flags=re.S)
    raw = re.sub(
        r'(<meta\s+property="og:title"\s+content=")[^"]*"',
        lambda m: m.group(1) + t_attr + '"',
        raw,
        count=1,
    )
    raw = re.sub(
        r'(<meta\s+content="[^"]*"\s+property="og:title")',
        lambda m: f'<meta content="{t_attr}" property="og:title"',
        raw,
        count=1,
    )
    raw = re.sub(
        r'(<meta\s+name="twitter:title"\s+content=")[^"]*"',
        lambda m: m.group(1) + t_attr + '"',
        raw,
        count=1,
    )
    raw = re.sub(
        r'(<meta\s+content="[^"]*"\s+name="twitter:title")',
        lambda m: f'<meta content="{t_attr}" name="twitter:title"',
        raw,
        count=1,
    )
    return raw


def set_robots(raw, content):
    if re.search(r'<meta\s+name="robots"', raw, re.I):
        return re.sub(
            r'<meta\s+name="robots"\s+content="[^"]*"\s*/?>',
            f'<meta name="robots" content="{content}">',
            raw,
            count=1,
            flags=re.I,
        )
    return raw.replace("<head>", f'<head>\n<meta name="robots" content="{content}">', 1)


def has_draft_banner(raw):
    # Only the teacher-sheet status line counts as the public draft banner.
    metas = re.findall(r'<p class="ts-meta">(.*?)</p>', raw, re.S)
    blob = " ".join(strip_tags(m) for m in metas)
    if blob and DRAFT_RX.search(blob):
        return True
    return False


def replace_stale_counts(raw):
    """Replace stale catalog totals that sit next to a solution word or in the impact strip."""

    def repl_num(m):
        n = int(m.group(1))
        return str(N) if n in STALE else m.group(1)

    raw = re.sub(
        r'(class="imp-num">)(\d{2,4})(</span>\s*<span class="imp-label">[^<]*(?:solution|solucion|soluzion|حلول|حلًا|פתרון))',
        lambda m: m.group(1) + (str(N) if int(m.group(2)) in STALE else m.group(2)) + m.group(3),
        raw,
        flags=re.I,
    )
    raw = re.sub(
        r'(class="sol-n">)(\d{2,4})(<)',
        lambda m: m.group(1) + (str(N) if int(m.group(2)) in STALE else m.group(2)) + m.group(3),
        raw,
    )

    def near_sol(m):
        n = int(m.group(1))
        if n not in STALE:
            return m.group(0)
        window = m.group(0)
        if SOL_WORD.search(window):
            return window.replace(m.group(1), str(N), 1)
        return window

    raw = re.sub(
        r"(?<![\d,.])(314|305|286|246)(?!\d)(?!\.\d)(.{0,48})",
        near_sol,
        raw,
    )
    return raw


def course_topic(h1, title):
    src = h1 or core_title(title)
    src = re.sub(r"^Single-variable\s+", "", src)
    return src


def build_title(lang, base, raw, used):
    if base == "index.html":
        t = HOME_TITLE[lang]
        used.add(t)
        return t
    if base == "Argo.html":
        t = ARGO_TITLE[lang]
        used.add(t)
        return t
    current = title_of(raw)
    core = core_title(current)
    # Courses and hubs already carry a clear search name. Solution pages that
    # are still a bare name get a Topic: Hook title from the page description.
    if base in COURSES or base in HUBS or base not in SOLUTION_URLS:
        if TITLE_MIN <= len(current) <= TITLE_MAX and current not in used:
            used.add(current)
            return current
    if ": " in core and TITLE_MIN <= len(current) <= TITLE_MAX and current not in used:
        used.add(current)
        return current
    topic = h1_of(raw) or core
    topic = re.sub(r"\s+[–—-]\s+.*$", "", topic).strip() or core
    suffix = BRAND
    budget = TITLE_MAX - len(topic) - 2 - len(suffix)
    if budget < 12:
        suffix = ""
        budget = TITLE_MAX - len(topic) - 2
    hook = hook_from(desc_of(raw), topic, budget)
    if hook:
        cand = f"{topic}: {hook}{suffix}"
        if TITLE_MIN <= len(cand) <= TITLE_MAX and cand not in used:
            used.add(cand)
            return cand
    if TITLE_MIN <= len(current) <= TITLE_MAX and current not in used:
        used.add(current)
        return current
    return fit_title(topic, hook, lang, used)


def update_seo_meta(meta, base, lang, title):
    core = title[: -len(BRAND)] if title.endswith(BRAND) else title
    entry = meta.setdefault(base, {}).setdefault(lang, {})
    entry["title"] = core


def i18n_counts():
    """Keep translation memory from putting stale catalog totals back on rebuild."""
    changed = 0
    for lang in ["fr", "es", "ar", "it", "he"]:
        p = f"i18n/{lang}.json"
        raw = read(p)
        new = raw
        for stale in STALE:
            new = re.sub(
                rf"(?<![\d,.]){stale}(?!\d)(?!\.\d)",
                lambda m, s=raw: str(N) if SOL_WORD.search(s[max(0, m.start() - 60) : m.end() + 60]) else m.group(0),
                new,
            )
        if new != raw:
            write(p, new)
            changed += 1
    return changed


def main():
    meta = json.load(open("i18n/seo-meta.json", encoding="utf8"))
    used = {lang: set() for lang in LANGS}
    title_changes = 0
    count_changes = 0
    noindex_pages = []
    pages_touched = 0

    targets = set(SOLUTION_URLS) | set(COURSES) | set(HUBS) | {
        "index.html",
        "Solutions.html",
        "Amazing_Facts.html",
        "Top_Ten.html",
        "Match.html",
        "Search.html",
        "About.html",
        "Teachers.html",
        "World_Map.html",
    }

    # First pass: reserve hand-written titles so generated ones cannot collide.
    for lang in LANGS:
        used[lang].add(HOME_TITLE[lang])
        used[lang].add(ARGO_TITLE[lang])

    for lang in LANGS:
        folder = "." if lang == "en" else lang
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".html"):
                continue
            if re.match(r"(?:google|yandex_)[0-9a-f]+\.html$", name):
                continue
            p = name if lang == "en" else f"{lang}/{name}"
            raw = read(p)
            if 'http-equiv="refresh"' in raw[:2000] or "<title>" not in raw:
                continue
            orig = raw
            if name in targets or name in SOLUTION_URLS or name in COURSES:
                new_title = build_title(lang, name, raw, used[lang])
                if new_title != title_of(raw):
                    raw = set_title(raw, new_title)
                    title_changes += 1
                update_seo_meta(meta, name, lang, new_title)
            raw2 = replace_stale_counts(raw)
            if raw2 != raw:
                count_changes += 1
                raw = raw2
            if has_draft_banner(raw):
                raw = set_robots(raw, "noindex, follow")
                noindex_pages.append(p)
            if raw != orig:
                write(p, raw)
                pages_touched += 1

    json.dump(meta, open("i18n/seo-meta.json", "w", encoding="utf8"), ensure_ascii=False, indent=2)
    open("i18n/seo-meta.json", "a", encoding="utf8").write("\n")
    i18n_n = i18n_counts()

    # Hub intro check (no rewrite when already substantive).
    thin = []
    for lang in LANGS:
        for hub in HUBS:
            p = path_of(lang, hub)
            raw = read(p)
            bluf = re.search(r'<p class="(?:hub-bluf|ul-bluf)">(.*?)</p>', raw, re.S)
            text = strip_tags(bluf.group(1)) if bluf else ""
            if len(text) < 80:
                thin.append(f"{p} ({len(text)})")

    report = {
        "canonical_solutions": N,
        "pages_touched": pages_touched,
        "title_changes": title_changes,
        "count_pages": count_changes,
        "i18n_files": i18n_n,
        "noindex": noindex_pages,
        "thin_hubs": thin,
        "home_titles": HOME_TITLE,
        "argo_titles": ARGO_TITLE,
    }
    json.dump(report, open("/tmp/seo-priority2-report.json", "w", encoding="utf8"), ensure_ascii=False, indent=2)
    print(json.dumps({k: report[k] for k in report if k not in ("home_titles", "argo_titles")}, ensure_ascii=False, indent=2))
    if thin:
        raise SystemExit("thin hub intros: " + ", ".join(thin))


if __name__ == "__main__":
    main()
