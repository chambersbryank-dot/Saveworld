#!/usr/bin/env python3
"""NAV-768-001: the shared header must fit without brand/control overlap or document overflow.

Normal run fails if the 768 px overlap or horizontal overflow returns.
--plant injects the old 768 px two-row nowrap header and must fail.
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
]
WIDTHS = [390, 767, 768, 769, 1139, 1140, 1141, 1280]
DESKTOP = 1140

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


def run(plant=False):
    from playwright.sync_api import sync_playwright

    missing = [p for p in PAGES if not (ROOT / p).exists()]
    if missing:
        print("FAIL missing pages:", ", ".join(missing))
        return 1

    httpd = serve()
    port = httpd.server_address[1]
    failures = []
    measurements = []
    try:
        with sync_playwright() as p:
            browser = launch(p)
            for path in PAGES:
                for width in WIDTHS:
                    page = browser.new_page(viewport={"width": width, "height": 900})
                    url = f"http://127.0.0.1:{port}/{path}"
                    page.goto(url, wait_until="domcontentloaded")
                    if plant:
                        page.add_style_tag(content=PLANT_CSS)
                    cold_err, cold = check_fit(page, path, width, "cold")
                    failures.extend(cold_err)
                    page.wait_for_load_state("load")
                    page.wait_for_timeout(400)
                    if plant:
                        page.add_style_tag(content=PLANT_CSS)
                    settled_err, settled = check_fit(page, path, width, "settled")
                    failures.extend(settled_err)
                    page.evaluate("window.scrollTo(0, 480)")
                    page.wait_for_timeout(200)
                    scrolled_err, scrolled = check_fit(page, path, width, "scrolled")
                    failures.extend(scrolled_err)
                    measured = page.evaluate(
                        "({h: document.getElementById('topnav').offsetHeight, spn: getComputedStyle(document.documentElement).getPropertyValue('--spn-h').trim()})"
                    )
                    spn_px = measured["spn"].replace("px", "")
                    try:
                        if abs(float(spn_px) - measured["h"]) > 2:
                            failures.append(
                                f"{path} {width}px scrolled: --spn-h {measured['spn']} != header height {measured['h']}"
                            )
                    except ValueError:
                        failures.append(f"{path} {width}px scrolled: --spn-h is {measured['spn']!r}")
                    if not plant and width in (390, 768, 1140, 1280) and path in (
                        "ar/Teachers.html",
                        "he/Teachers.html",
                        "fr/Teachers.html",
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
    if failures:
        print("FAILURES:")
        for f in failures:
            print(" ", f)
        return 1
    print("PASS: no brand/control intersection and document scrollWidth <= clientWidth")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plant", action="store_true", help="inject the old 768 px header and require a failure")
    args = ap.parse_args()
    rc = run(plant=args.plant)
    if args.plant:
        # The planted layout must make the gate fail. Exit 0 only when the defect is caught.
        sys.exit(0 if rc == 1 else 1)
    sys.exit(rc)


if __name__ == "__main__":
    main()
