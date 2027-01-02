#!/usr/bin/env python3
"""NAV-768-001 / NAV-768-002: the shared header must fit without brand/control overlap,
document overflow, or a stale course sticky offset.

Normal run fails if the 768 px overlap, horizontal overflow, or course --spn-h
mismatch returns.
--plant injects the old 768 px two-row nowrap header and must fail.
--plant-offset injects the stale course 768 px --spn-h !important rule and must
fail specifically on the sticky-offset mismatch.
"""
from __future__ import annotations

import argparse
import http.server
import os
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
  for (const el of controls) {
    const r = el.getBoundingClientRect();
    const overlap = !(brand.right <= r.left + 0.5 || r.right <= brand.left + 0.5 || brand.bottom <= r.top + 0.5 || r.bottom <= brand.top + 0.5);
    if (overlap) hits.push((el.getAttribute('aria-label') || el.textContent || '').trim().slice(0, 40));
  }
  const nav = document.getElementById('topnav');
  return {
    scrollWidth: de.scrollWidth,
    clientWidth: de.clientWidth,
    hits,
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


def source_guard():
    errors = []
    lock_files = 0
    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT).as_posix()
        if OLD_COURSE_RULE in text or "--spn-h:136px!important" in text:
            errors.append(f"{rel}: stale course --spn-h 768 px !important rule is still present")
        if 'id="crs-earth-lock"' in text:
            lock_files += 1
            if NEW_COURSE_RULE not in text:
                errors.append(f"{rel}: crs-earth-lock is missing the 1140 px --spn-h rule")
    if lock_files != 192:
        errors.append(f"expected 192 crs-earth-lock copies, found {lock_files}")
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
    if m["scrollWidth"] > m["clientWidth"]:
        errors.append(
            f"{path} {width}px {state}: scrollWidth {m['scrollWidth']} > clientWidth {m['clientWidth']}"
        )
    if width < DESKTOP and m["toggle"] == "none":
        errors.append(f"{path} {width}px {state}: compact menu button is hidden")
    if width >= DESKTOP and m["toggle"] != "none":
        errors.append(f"{path} {width}px {state}: desktop menu button is still visible")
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


def run(plant=False, plant_offset=False):
    from playwright.sync_api import sync_playwright

    missing = [p for p in PAGES if not (ROOT / p).exists()]
    if missing:
        print("FAIL missing pages:", ", ".join(missing))
        return 1

    failures = []
    if not plant and not plant_offset:
        failures.extend(source_guard())

    httpd = serve()
    port = httpd.server_address[1]
    measurements = []
    planted = plant or plant_offset
    plant_css = PLANT_OFFSET_CSS if plant_offset else PLANT_CSS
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
            f"{row['page']:24} {row['width']:5} settled sw={s['scrollWidth']} cw={s['clientWidth']} "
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
    if failures:
        print("FAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("PASS: no brand/control intersection, document scrollWidth <= clientWidth, and --spn-h matches header height")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plant", action="store_true", help="inject the old 768 px header and require a failure")
    ap.add_argument(
        "--plant-offset",
        action="store_true",
        help="inject the stale course 768 px --spn-h rule and require a sticky-offset failure",
    )
    args = ap.parse_args()
    if args.plant and args.plant_offset:
        print("FAIL: use only one plant mode")
        sys.exit(1)
    rc = run(plant=args.plant, plant_offset=args.plant_offset)
    if args.plant or args.plant_offset:
        # The planted layout must make the gate fail. Exit 0 only when the defect is caught.
        sys.exit(0 if rc == 1 else 1)
    sys.exit(rc)


if __name__ == "__main__":
    main()
