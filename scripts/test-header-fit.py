#!/usr/bin/env python3
"""NAV-768-001 / NAV-768-002 / NAV-768-003: the shared header must fit without
brand/control overlap, document overflow, a stale course sticky offset, or a
page-local desktop header in the compact band.

Normal run fails if the 768 px overlap, horizontal overflow, course --spn-h
mismatch, hidden compact toggle, or giant compact header returns.
--plant injects the old 768 px two-row nowrap header and must fail.
--plant-offset injects the stale course 768 px --spn-h !important rule and must
fail specifically on the sticky-offset mismatch.
--plant-local injects only the old page-local desktop header block and must
fail on the hidden toggle and giant header.
"""
from __future__ import annotations

import argparse
import http.server
import os
import re
import socketserver
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)

PAGES = [
    "ar/Teachers.html",
    "he/Teachers.html",
    "ar/Ocean_Cleanup.html",
    "he/Ocean_Cleanup.html",
    "ar/Amazing_Facts.html",
    "he/Amazing_Facts.html",
    "Teachers.html",
    "Ocean_Cleanup.html",
    "fr/Teachers.html",
    "es/Teachers.html",
    "ar/Calculus_I.html",
    "he/Calculus_I.html",
    "fr/Calculus_I.html",
    "index.html",
    "ar/index.html",
    "ar/Undergraduate_Studies.html",
    "he/Undergraduate_Studies.html",
    "fr/From_Classroom_to_Solution.html",
    "ar/Formula_Help.html",
    "ar/Match.html",
    "ar/Myth_vs_Fact.html",
    "ar/Orbits_Guide.html",
    "ar/Solutions.html",
    "ar/Space.html",
    "he/World_Map.html",
]
WIDTHS = [390, 767, 768, 769, 1139, 1140, 1141, 1280]
DESKTOP = 1140
OLD_COURSE_RULE = "@media (min-width:768px){:root{--spn-h:136px!important;--nav-height:136px!important}"
NEW_COURSE_RULE = "@media (min-width:1140px){:root{--spn-h:136px;--nav-height:136px}"

MEASURE = r"""
() => {
  const de = document.documentElement;
  const brandEl = document.querySelector('#topnav .spn-brand');
  const brand = brandEl.getBoundingClientRect();
  const controls = [...document.querySelectorAll('#topnav .spn-ls, #topnav .spn-util a, #topnav .spn-trig, #topnav .spn-cta a, #topnav .spn-toggle')]
    .filter(el => {
      const cs = getComputedStyle(el);
      const r = el.getBoundingClientRect();
      return cs.display !== 'none' && cs.visibility !== 'hidden' && Number(cs.opacity) !== 0 && r.width > 0 && r.height > 0;
    });
  const hits = [];
  const overflowControls = [];
  for (const el of controls) {
    const r = el.getBoundingClientRect();
    const overlap = !(brand.right <= r.left + 0.5 || r.right <= brand.left + 0.5 || brand.bottom <= r.top + 0.5 || r.bottom <= brand.top + 0.5);
    if (overlap) hits.push((el.getAttribute('aria-label') || el.textContent || '').trim().slice(0, 40));
    if (r.right > de.clientWidth + 1 || r.left < -1) {
      overflowControls.push((el.getAttribute('aria-label') || el.textContent || '').trim().slice(0, 40));
    }
  }
  const nav = document.getElementById('topnav');
  return {
    scrollWidth: de.scrollWidth,
    clientWidth: de.clientWidth,
    hits,
    overflowControls,
    toggle: getComputedStyle(document.querySelector('#topnav .spn-toggle')).display,
    headerH: nav.offsetHeight,
    spnH: getComputedStyle(de).getPropertyValue('--spn-h').trim(),
    overflowX: getComputedStyle(de).overflowX,
  };
}
"""

PLANT_CSS = """
@media (min-width:768px){
  #topnav .spn{display:grid !important;grid-template-columns:auto minmax(0,1fr) !important;align-items:center !important}
  #topnav .spn-panel{display:contents !important;position:static !important;opacity:1 !important;visibility:visible !important;transform:none !important}
  #topnav .spn-toggle{display:none !important}
  #topnav .spn-brand{grid-column:1 !important;grid-row:1 !important;white-space:nowrap !important;flex:none !important;max-width:none !important}
  #topnav .spn-util{grid-column:2 !important;grid-row:1 !important;display:flex !important;flex-direction:row !important;flex-wrap:nowrap !important;width:auto !important;max-width:none !important}
  #topnav .spn-lt{display:flex !important;flex-wrap:nowrap !important;width:auto !important}
  #topnav .spn-main{grid-column:1/-1 !important;grid-row:2 !important;display:flex !important;flex-direction:row !important;flex-wrap:nowrap !important}
  #topnav .spn-ls-n{display:none !important}
  #topnav .spn-ls-c{display:inline !important}
}
"""

PLANT_OFFSET_CSS = """
@media (min-width:768px){:root{--spn-h:136px!important;--nav-height:136px!important}}
"""

PLANT_LOCAL_CSS = """
@media (min-width:768px){
#topnav .spn{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:1rem;align-items:center;max-width:1280px;margin:0 auto}
#topnav .spn-panel{display:contents;position:static;opacity:1;visibility:visible;transform:none;max-height:none;overflow:visible;background:transparent;box-shadow:none;padding:0}
#topnav .spn-toggle{display:none}
#topnav .spn-brand{grid-column:1;grid-row:1}
#topnav .spn-util{grid-column:2;grid-row:1;display:flex;flex-direction:row;flex-wrap:nowrap;align-items:center}
#topnav .spn-main{grid-column:1/-1;grid-row:2;display:flex;flex-direction:row;flex-wrap:nowrap;align-items:center;visibility:visible;opacity:1}
#topnav .spn-main>li+li{border-top:0}
#topnav .spn-trig{width:auto}
#topnav .spn-sub{display:block;position:absolute;visibility:hidden}
#topnav .spn-ls-n{display:none}
#topnav .spn-ls-c{display:inline}
}
"""

CSS_FILES = [
    "styles.css",
    "assets/pranjay.css",
    "assets/home-pranjay.css",
    "assets/mobile-fix.css",
]
COMPACT_MIN = 768
COMPACT_MAX = 1139


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve():
    handler = lambda *a, **k: QuietHandler(*a, directory=str(ROOT), **k)
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def launch(p):
    chrome = "/usr/bin/google-chrome"
    if os.path.exists(chrome):
        return p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
    return p.chromium.launch(args=["--no-sandbox"])


def _skip_ws(css, i):
    n = len(css)
    while i < n and css[i].isspace():
        i += 1
    return i


def _read_block(css, i):
    if i >= len(css) or css[i] != "{":
        return "", i
    depth = 0
    start = i
    while i < len(css):
        if css[i] == "{":
            depth += 1
        elif css[i] == "}":
            depth -= 1
            if depth == 0:
                return css[start + 1 : i], i + 1
        i += 1
    return css[start + 1 :], len(css)


def _media_applies_in_compact_band(condition):
    text = condition.lower()
    mins = [int(v) for v in re.findall(r"min-width:\s*(\d+)px", text)]
    maxs = [int(v) for v in re.findall(r"max-width:\s*(\d+)px", text)]
    lo = max(mins) if mins else 0
    hi = min(maxs) if maxs else 10**6
    return not (hi < COMPACT_MIN or lo > COMPACT_MAX)


def _desktop_override(selector, decls):
    sel = re.sub(r"\s+", "", selector)
    dec = re.sub(r"\s+", "", decls).lower()
    if ".spn-toggle" in sel and "display:none" in dec:
        return "desktop toggle hide"
    if ".spn-panel" in sel and "display:contents" in dec:
        return "desktop panel contents"
    if re.search(r"(^|,)(?:html body(?:\.[\w-]+)?)*#topnav\.spn(?![-\w])", sel) and "display:grid" in dec:
        return "desktop grid"
    if ".spn-main" in sel and "display:flex" in dec and (
        "flex-direction:row" in dec or "flex-wrap:nowrap" in dec
    ):
        return "desktop main row"
    return None


def _scan_css(css, source, media=None):
    errors = []
    i = 0
    n = len(css)
    while i < n:
        i = _skip_ws(css, i)
        if i >= n:
            break
        if css.startswith("/*", i):
            end = css.find("*/", i + 2)
            i = n if end < 0 else end + 2
            continue
        if css[i] == "@":
            brace = css.find("{", i)
            semi = css.find(";", i)
            if brace < 0 or (semi != -1 and semi < brace):
                i = n if semi < 0 else semi + 1
                continue
            at_rule = css[i:brace].strip()
            body, i = _read_block(css, brace)
            if at_rule.lower().startswith("@media"):
                condition = at_rule[6:].strip()
                nested = condition if media is None else f"{media} and {condition}"
                errors.extend(_scan_css(body, source, nested))
            continue
        brace = css.find("{", i)
        if brace < 0:
            break
        selector = css[i:brace].strip()
        decls, i = _read_block(css, brace)
        if media and _media_applies_in_compact_band(media):
            kind = _desktop_override(selector, decls)
            if kind:
                errors.append(
                    f"{source}: {kind} in compact-band media {media!r} selector {selector[:80]!r}"
                )
    return errors


def desktop_band_guard():
    errors = []
    for rel in CSS_FILES:
        path = ROOT / rel
        if path.exists():
            errors.extend(_scan_css(path.read_text(encoding="utf-8"), rel))
    for path in ROOT.rglob("*.css"):
        rel = path.relative_to(ROOT).as_posix()
        if rel in CSS_FILES or rel.startswith("assets/leaflet/"):
            continue
        errors.extend(_scan_css(path.read_text(encoding="utf-8", errors="replace"), rel))
    style_re = re.compile(r"<style\b[^>]*>(.*?)</style>", re.S | re.I)
    for path in ROOT.rglob("*.html"):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith("archive/"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for idx, css in enumerate(style_re.findall(text), 1):
            errors.extend(_scan_css(css, f"{rel} style#{idx}"))
    return errors


def source_guard():
    errors = []
    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith("archive/"):
            continue
        if OLD_COURSE_RULE in text or "--spn-h:136px!important" in text:
            errors.append(f"{rel}: stale course --spn-h 768 px !important rule is still present")
        if 'id="crs-earth-lock"' in text and NEW_COURSE_RULE not in text:
            errors.append(f"{rel}: crs-earth-lock is missing the 1140 px --spn-h rule")
    errors.extend(desktop_band_guard())
    return errors


def offset_error(path, width, state, measurement):
    spn_px = measurement["spnH"].replace("px", "")
    try:
        if abs(float(spn_px) - measurement["headerH"]) > 2:
            return (
                f"{path} {width}px {state}: --spn-h {measurement['spnH']} != header height {measurement['headerH']}"
            )
    except ValueError:
        return f"{path} {width}px {state}: --spn-h is {measurement['spnH']!r}"
    return None


def check_fit(page, path, width, state):
    m = page.evaluate(MEASURE)
    errors = []
    if m["hits"]:
        errors.append(f"{path} {width}px {state}: brand intersects {m['hits']}")
    if m["overflowControls"]:
        errors.append(f"{path} {width}px {state}: controls outside viewport {m['overflowControls']}")
    if m["scrollWidth"] > m["clientWidth"]:
        errors.append(
            f"{path} {width}px {state}: scrollWidth {m['scrollWidth']} > clientWidth {m['clientWidth']}"
        )
    if width < DESKTOP and m["toggle"] == "none":
        errors.append(f"{path} {width}px {state}: compact menu button is hidden")
    if width >= DESKTOP and m["toggle"] != "none":
        errors.append(f"{path} {width}px {state}: desktop menu button is still visible")
    if width < DESKTOP and m["headerH"] > 120:
        errors.append(f"{path} {width}px {state}: giant compact header {m['headerH']}px")
    if width >= DESKTOP and m["headerH"] > 180:
        errors.append(f"{path} {width}px {state}: giant desktop header {m['headerH']}px")
    if state != "cold":
        mismatch = offset_error(path, width, state, m)
        if mismatch:
            errors.append(mismatch)
    return errors, m


def interact(page, path, width):
    errors = []
    toggle = page.locator("#topnav .spn-toggle")
    if width < DESKTOP:
        toggle.click()
        page.wait_for_timeout(250)
        if page.locator("#topnav.spn-open").count() != 1:
            errors.append(f"{path} {width}px: compact menu did not open")
        page.keyboard.press("Escape")
        page.wait_for_timeout(150)
        if page.locator("#topnav.spn-open").count() != 0:
            errors.append(f"{path} {width}px: Escape did not close the compact menu")
        focused = page.evaluate("document.activeElement && document.activeElement.classList.contains('spn-toggle')")
        if not focused:
            errors.append(f"{path} {width}px: Escape did not return focus to the menu button")
        toggle.click()
        page.wait_for_timeout(200)
        lang = page.locator("#topnav .spn-ls").nth(1)
        if lang.count() == 0:
            errors.append(f"{path} {width}px: language switch missing")
        else:
            href = lang.get_attribute("href") or lang.get_attribute("data-href0")
            if not href:
                errors.append(f"{path} {width}px: language switch has no href")
        page.keyboard.press("Escape")
    else:
        trig = page.locator("#topnav .spn-trig").first
        trig.focus()
        page.wait_for_timeout(150)
        expanded = trig.get_attribute("aria-expanded")
        if expanded != "true":
            trig.click()
            page.wait_for_timeout(150)
            expanded = trig.get_attribute("aria-expanded")
        if expanded != "true":
            errors.append(f"{path} {width}px: desktop dropdown did not open")
        page.keyboard.press("Escape")
        page.wait_for_timeout(100)
        if trig.get_attribute("aria-expanded") == "true":
            errors.append(f"{path} {width}px: Escape did not close the desktop dropdown")
    return errors


def run(plant=False, plant_offset=False, plant_local=False):
    from playwright.sync_api import sync_playwright

    missing = [p for p in PAGES if not (ROOT / p).exists()]
    if missing:
        print("FAIL missing pages:", ", ".join(missing))
        return 1

    failures = []
    if not plant and not plant_offset and not plant_local:
        failures.extend(source_guard())

    httpd = serve()
    port = httpd.server_address[1]
    measurements = []
    planted = plant or plant_offset or plant_local
    if plant_local:
        plant_css = PLANT_LOCAL_CSS
    elif plant_offset:
        plant_css = PLANT_OFFSET_CSS
    else:
        plant_css = PLANT_CSS
    try:
        with sync_playwright() as p:
            browser = launch(p)
            for path in PAGES:
                for width in WIDTHS:
                    page = browser.new_page(viewport={"width": width, "height": 900})
                    url = f"http://127.0.0.1:{port}/{path}"
                    page.goto(url, wait_until="domcontentloaded")
                    if planted:
                        page.add_style_tag(content=plant_css)
                    cold_err, cold = check_fit(page, path, width, "cold")
                    failures.extend(cold_err)
                    page.wait_for_load_state("load")
                    page.wait_for_timeout(400)
                    if planted:
                        page.add_style_tag(content=plant_css)
                    settled_err, settled = check_fit(page, path, width, "settled")
                    failures.extend(settled_err)
                    page.evaluate("window.scrollTo(0, 480)")
                    page.wait_for_timeout(200)
                    scrolled_err, scrolled = check_fit(page, path, width, "scrolled")
                    failures.extend(scrolled_err)
                    if not planted and width in (390, 768, 1140, 1280) and path in (
                        "ar/Teachers.html",
                        "he/Teachers.html",
                        "fr/Teachers.html",
                        "ar/Calculus_I.html",
                        "he/Calculus_I.html",
                        "fr/Calculus_I.html",
                        "ar/Undergraduate_Studies.html",
                        "he/Undergraduate_Studies.html",
                        "fr/From_Classroom_to_Solution.html",
                        "he/World_Map.html",
                    ):
                        failures.extend(interact(page, path, width))
                    measurements.append(
                        {
                            "page": path,
                            "width": width,
                            "cold": cold,
                            "settled": settled,
                            "scrolled": scrolled,
                        }
                    )
                    page.close()
            browser.close()
    finally:
        httpd.shutdown()

    print(f"checked {len(PAGES)} pages x {len(WIDTHS)} widths x cold/settled/scrolled")
    for row in measurements:
        s = row["settled"]
        print(
            f"{row['page']:40} {row['width']:5} settled sw={s['scrollWidth']} cw={s['clientWidth']} "
            f"hits={s['hits']} toggle={s['toggle']} h={s['headerH']} spn={s['spnH']}"
        )
    if plant:
        if failures:
            print("PLANTED ERROR DETECTED:")
            for f in failures[:20]:
                print(" ", f)
            print(f"plant failures: {len(failures)}")
            genuine = [f for f in failures if "intersects" in f or "scrollWidth" in f]
            if not genuine:
                print("PLANTED ERROR DID NOT RESTORE OVERLAP OR DOCUMENT OVERFLOW")
                return 2
            return 1
        print("PLANTED ERROR WAS NOT DETECTED")
        return 2
    if plant_offset:
        if failures:
            print("PLANTED OFFSET ERROR DETECTED:")
            for f in failures[:20]:
                print(" ", f)
            print(f"plant-offset failures: {len(failures)}")
            genuine = [f for f in failures if "--spn-h" in f and "header height" in f]
            if not genuine:
                print("PLANTED OFFSET DID NOT RESTORE THE STICKY-OFFSET MISMATCH")
                return 2
            return 1
        print("PLANTED OFFSET ERROR WAS NOT DETECTED")
        return 2
    if plant_local:
        if failures:
            print("PLANTED LOCAL HEADER ERROR DETECTED:")
            for f in failures[:20]:
                print(" ", f)
            print(f"plant-local failures: {len(failures)}")
            hidden = [f for f in failures if "compact menu button is hidden" in f]
            giant = [f for f in failures if "giant compact header" in f]
            if not hidden or not giant:
                print("PLANTED LOCAL HEADER DID NOT HIDE THE TOGGLE AND GROW THE HEADER")
                return 2
            return 1
        print("PLANTED LOCAL HEADER ERROR WAS NOT DETECTED")
        return 2
    if failures:
        print("FAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("PASS: no brand/control intersection, document scrollWidth <= clientWidth, --spn-h matches header height, and compact headers stay compact")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plant", action="store_true", help="inject the old 768 px header and require a failure")
    ap.add_argument(
        "--plant-offset",
        action="store_true",
        help="inject the stale course 768 px --spn-h rule and require a sticky-offset failure",
    )
    ap.add_argument(
        "--plant-local",
        action="store_true",
        help="inject the old page-local 768 px desktop header and require a hidden-toggle/giant-header failure",
    )
    args = ap.parse_args()
    modes = [args.plant, args.plant_offset, args.plant_local]
    if sum(bool(m) for m in modes) > 1:
        print("FAIL: use only one plant mode")
        sys.exit(1)
    rc = run(plant=args.plant, plant_offset=args.plant_offset, plant_local=args.plant_local)
    if args.plant or args.plant_offset or args.plant_local:
        # The planted layout must make the gate fail. Exit 0 only when the defect is caught.
        sys.exit(0 if rc == 1 else 1)
    sys.exit(rc)


if __name__ == "__main__":
    main()
