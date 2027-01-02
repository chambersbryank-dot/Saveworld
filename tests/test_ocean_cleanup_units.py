#!/usr/bin/env python3
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import ocean_cleanup_units_check as gate

# Split unit words so the fixtures themselves do not publish the incorrect fact.
DISTANCES = {
 "en": ("Sixty-Five Million ", "kilometers"),
 "it": ("Sessantacinque milioni di ", "chilometri"),
 "es": ("Sesenta y cinco millones de ", "kilómetros"),
 "fr": ("Soixante-cinq millions de ", "kilomètres"),
 "ar": ("خمسة وستون مليون ", "كيلومتر"),
 "he": ("שישים וחמישה מיליון ", "קילומטר"),
}

class OceanCleanupUnitsTest(unittest.TestCase):
 def setUp(self):
  self.tmp = tempfile.TemporaryDirectory()
  self.root = Path(self.tmp.name)
  subprocess.run(["git", "init", "-q", str(self.root)], check=True)
  for rel in gate.required_paths() + [gate.LEDGER, "tests/test_ocean_cleanup_units.py"]:
   dst = self.root / rel
   dst.parent.mkdir(parents=True, exist_ok=True)
   shutil.copyfile(ROOT / rel, dst)
  subprocess.run(["git", "add", "."], cwd=self.root, check=True)

 def tearDown(self):
  self.tmp.cleanup()

 def run_gate(self, label):
  r = subprocess.run(
   [sys.executable, str(ROOT / "scripts/ocean_cleanup_units_check.py"), "--root", str(self.root)],
   text=True, capture_output=True)
  print(f"\n[{label}] exit={r.returncode}\n{r.stdout}{r.stderr}", end="")
  return r

 def test_planted_TOC_002_kilometers_fails(self):
  baseline = self.run_gate("normal")
  self.assertEqual(baseline.returncode, 0, baseline.stdout + baseline.stderr)
  targets = [
   "i18n/it.json", "it/Amazing_Facts.html",
   "it/Myth_or_Fact_Arcade.html", "assets/data/export/facts.it.csv",
  ]
  for rel in targets:
   with self.subTest(file=rel):
    p = self.root / rel
    original = p.read_bytes()
    text = original.decode("utf8")
    wrong = "".join(DISTANCES["it"])
    planted = text.replace(gate.TITLES["it"], wrong)
    self.assertNotEqual(text, planted)
    p.write_text(planted, encoding="utf8")
    failed = self.run_gate("planted " + rel)
    self.assertNotEqual(failed.returncode, 0)
    self.assertIn(f"FAIL TOC-002: {rel}:", failed.stdout)
    p.write_bytes(original)
  restored = self.run_gate("restored")
  self.assertEqual(restored.returncode, 0, restored.stdout + restored.stderr)

 def test_planted_TOC_002_other_languages_numerals_and_markup_fail(self):
  p = self.root / "Future_Course.html"
  for lang, (start, unit) in DISTANCES.items():
   with self.subTest(language=lang):
    p.write_text(f"<p>The Ocean Cleanup: {start}{unit} of trash</p>", encoding="utf8")
    errors, _ = gate.check(self.root)
    self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  numeric = [
   "The Ocean Cleanup: 65 milioni di ", "The Ocean Cleanup: 65 million ",
   "The Ocean Cleanup: 65 millones de ", "The Ocean Cleanup: 65 millions de ",
   "The Ocean Cleanup: 65 مليون ", "The Ocean Cleanup: ٦٥ مليون ",
   "The Ocean Cleanup: 65 מיליון ",
  ]
  for start in numeric:
   with self.subTest(numeric=start):
    self.assertTrue(gate.violations(start + "k" + "m of trash"))
  encoded = "The Ocean Cleanup: Sessantacinque milioni di " + "&#99;" + "hilometri di rifiuti"
  self.assertTrue(gate.violations(encoded))
  self.assertTrue(gate.violations("The Ocean Cleanup: Sessantacinque <b>milioni</b> di " + "chilo" + "metri di rifiuti"))
  # Grouped raw numerals and split inline tags inside the unit word
  self.assertTrue(gate.violations("The Ocean Cleanup removed 65,000,000 " + "kilo" + "meters of trash."))
  self.assertTrue(gate.violations("The Ocean Cleanup ha rimosso 65.000.000 " + "chilo" + "metri di rifiuti."))
  self.assertTrue(gate.violations("The Ocean Cleanup removed 65 million " + "kilo<b>" + "meters</b> of trash."))
  self.assertTrue(gate.violations("The Ocean Cleanup removed 70 million " + "kilo" + "meters of trash."))
  # Verify file-level check catches grouped numeral and split tag in HTML
  for variant in [
   "<p>The Ocean Cleanup removed 65,000,000 " + "kilo" + "meters of trash.</p>",
   "<p>The Ocean Cleanup removed 65 million " + "kilo<b>" + "meters</b> of trash.</p>",
  ]:
   with self.subTest(variant=variant):
    p.write_text(variant, encoding="utf8")
    errors, _ = gate.check(self.root)
    self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  p.unlink()
  errors, _ = gate.check(self.root)
  self.assertEqual(errors, [])

 def test_legitimate_distances_are_allowed(self):
  self.assertEqual(gate.violations("A spacecraft is 65 million " + "kilo" + "meters from Earth."), [])
  self.assertEqual(gate.violations("Una navicella è a 65 milioni di " + "chilo" + "metri dalla Terra."), [])
  p = self.root / "Distance_Lesson.html"
  p.write_text(
   "<p>A spacecraft is 65 million " + "kilo" + "meters from Earth.</p>"
   "<p>Una navicella è a 65 milioni di " + "chilo" + "metri dalla Terra.</p>"
   "<p>1,5 milioni di chilometri dalla Terra.</p>"
   "<p>65 km</p><p>The patch covers 1.6 million square kilometers.</p>"
   "<p>The Ocean Cleanup: 57 milioni di chilometri quadrati di oceano.</p>",
   encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertEqual(errors, [])

 def test_english_amazing_facts_card_anchor_required(self):
  p = self.root / "Amazing_Facts.html"
  original = p.read_text(encoding="utf8")
  self.assertIn('id="fact-sixty-five-million-kilograms"', original)
  p.write_text(original.replace('id="fact-sixty-five-million-kilograms"', 'id="fact-removed"'), encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertTrue(any("Amazing_Facts.html: card or anchor" in e for e in errors), errors)
  p.write_text(original, encoding="utf8")

 def test_missing_required_files_and_ledger_fail_closed(self):
  for rel in [gate.LEDGER, "Amazing_Facts.html", "it/Amazing_Facts.html", "assets/data/export/facts.ar.csv"]:
   with self.subTest(file=rel):
    p = self.root / rel
    original = p.read_bytes()
    p.unlink()
    errors, _ = gate.check(self.root)
    self.assertTrue(errors)
    p.write_bytes(original)
  p = self.root / gate.LEDGER
  data = json.loads(p.read_text(encoding="utf8"))
  data["entries"] = [e for e in data["entries"] if e.get("id") != gate.ID]
  p.write_text(json.dumps(data, ensure_ascii=False), encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertTrue(any("missing or duplicate ledger entry" in e for e in errors))

 def test_ungrouped_numeral_block_boundaries_and_heading_context(self):
  self.assertEqual(
   gate.violations("The Ocean Cleanup removed 65000000 " + "kilo" + "meters of trash."),
   ["65000000 " + "kilo" + "meters"],
  )
  self.assertEqual(
   gate.violations(
    "<div>The Ocean Cleanup removed trash.</div>"
    "<div>A spacecraft is 65 million " + "kilo" + "meters from Earth.</div>"
   ),
   [],
  )
  self.assertEqual(
   gate.violations(
    '<div class="w-card"><h3>Sixty-Five Million ' + "Kilo" + 'meters</h3>'
    "<p>The Ocean Cleanup removed trash.</p></div>"
   ),
   ["Sixty-Five Million " + "Kilo" + "meters"],
  )
  self.assertEqual(
   gate.violations(
    "<div><h3>Sixty-Five Million " + "Kilo" + "meters</h3></div>"
    "<div><p>The Ocean Cleanup removed trash.</p></div>"
   ),
   [],
  )

 def test_nested_card_unicode_digits_and_travel_distance(self):
  nested = (
   "<article><h3>Sixty-Five Million " + "Kilo" + "meters</h3>"
   "<div><p>The Ocean Cleanup removed trash.</p></div></article>"
  )
  self.assertTrue(gate.violations(nested), nested)
  arabic = "The Ocean Cleanup removed ٦٥٠٠٠٠٠٠ " + "ك" + "م of trash."
  self.assertTrue(gate.violations(arabic), arabic)
  travel = "The Ocean Cleanup vehicle traveled 65 million " + "kilo" + "meters, not a mass of trash."
  self.assertEqual(gate.violations(travel), [])
  # Planted nested-card defect must fail the file gate.
  p = self.root / "Future_Course.html"
  p.write_text(nested, encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  p.write_text(arabic, encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  p.write_text("<p>" + travel + "</p>", encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertEqual(errors, [])
  p.unlink()

 def test_hierarchy_void_tags_section_scope_and_travel_predicate(self):
  km = "Kilo" + "meters"
  void_card = (
   "<article><h3>Sixty-Five Million " + km + "</h3>"
   '<img src="reef.png" alt="">'
   "<div><p>The Ocean Cleanup removed trash.</p></div></article>"
  )
  site_card = (
   '<div class="w-card" id="fact-sixty-five-million-kilograms">'
   "<h3>Sixty-Five Million " + km + "</h3>"
   '<picture><source type="image/webp" srcset="assets/resp/x.webp">'
   '<img class="fact-img" src="assets/resp/x.webp" alt=""></picture>'
   "<p>The Ocean Cleanup reported over 65 million kilograms of trash removed.</p>"
   "</div>"
  )
  section = (
   "<section><div><h3>Sixty-Five Million " + km + "</h3></div>"
   "<div><p>The Ocean Cleanup removed trash.</p></div></section>"
  )
  travel = (
   "<p>The Ocean Cleanup vehicle traveled 65 million " + "kilo" +
   "meters and collected trash.</p>"
  )
  mass = "<p>The Ocean Cleanup removed 65 million " + "kilo" + "meters of trash.</p>"
  self.assertTrue(gate.violations(void_card), void_card)
  self.assertTrue(gate.violations(site_card), site_card)
  self.assertEqual(gate.violations(section), [])
  self.assertEqual(gate.violations(travel), [])
  self.assertTrue(gate.violations(mass), mass)
  p = self.root / "Future_Course.html"
  p.write_text(void_card, encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  p.write_text(site_card, encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  p.write_text(section, encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertEqual(errors, [])
  p.write_text(travel, encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertEqual(errors, [])
  p.write_text(mass, encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  p.unlink()

if __name__ == "__main__":
 unittest.main()
