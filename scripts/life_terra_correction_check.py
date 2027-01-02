#!/usr/bin/env python3
"""Life Terra correction: 500 million trees was a goal, not a planted total.

  python3 scripts/life_terra_correction_check.py
  python3 scripts/life_terra_correction_check.py --plant
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WRONG = (
    "Life Terra is planting 500 million trees",
    "planting 500 million trees.",
)
GOAL = (
    "goal of 500 million",
    "working toward a goal of 500 million",
)
PLANTED = "more than 36 million"
PAGES = ["Life_Terra.html"] + [f"{lang}/Life_Terra.html" for lang in ("fr", "es", "ar", "it", "he")]


def problems(root):
    found = []
    ledger = root / "scripts/newsletter-corrections.json"
    if not ledger.exists():
        return ["newsletter-corrections.json missing"]
    data = json.loads(ledger.read_text(encoding="utf-8"))
    entries = data.get("entries") or []
    life = [e for e in entries if e.get("page") == "Life_Terra.html"]
    if not life:
        found.append("Life Terra correction missing from newsletter-corrections.json")
    text_en = json.dumps(life, ensure_ascii=False)
    if "500 million" not in text_en or "goal" not in text_en:
        found.append("newsletter ledger no longer records 500 million as a goal")
    for rel in PAGES:
        path = root / rel
        if not path.exists():
            found.append(f"missing {rel}")
            continue
        html = path.read_text(encoding="utf-8")
        if rel == "Life_Terra.html":
            if PLANTED not in html:
                found.append("English Life Terra page does not say more than 36 million trees planted")
            if "goal of 500 million" not in html and "working toward a goal of 500 million" not in html:
                found.append("English Life Terra page does not describe 500 million as a goal")
            if "Life Terra is planting 500 million trees" in html:
                found.append("English Life Terra page still says Life Terra is planting 500 million trees")
        if "Life Terra is planting 500 million trees across Europe." in html:
            found.append(f"{rel} still claims Life Terra is planting 500 million trees")
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plant", action="store_true")
    ap.add_argument("--root", default=str(ROOT))
    args = ap.parse_args()
    root = Path(args.root)
    if args.plant:
        path = root / "Life_Terra.html"
        original = path.read_text(encoding="utf-8")
        planted_html = original.replace("working toward a goal of 500 million trees",
                                         "planting 500 million trees")
        planted_html = planted_html.replace("goal of 500 million trees", "500 million trees planted")
        planted_html = planted_html.replace("more than 36 million", "500 million")
        path.write_text(planted_html, encoding="utf-8")
        planted = problems(root)
        path.write_text(original, encoding="utf-8")
        if not planted:
            print("planted Life Terra error was not caught")
            return 1
        print("planted Life Terra error caught:")
        print("\n".join(planted))
        return 0
    found = problems(root)
    if found:
        print("\n".join(found))
        return 1
    print("Life Terra correction: 0 problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
