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
    self.assertIn(f"FAIL TOC-002: {rel}: {wrong}", failed.stdout)
    p.write_bytes(original)
  restored = self.run_gate("restored")
  self.assertEqual(restored.returncode, 0, restored.stdout + restored.stderr)

 def test_planted_TOC_002_other_languages_and_future_course_fail(self):
  p = self.root / "Future_Course.html"
  for lang, (start, unit) in DISTANCES.items():
   with self.subTest(language=lang):
    p.write_text(f"<p>{start}{unit}</p>", encoding="utf8")
    errors, _ = gate.check(self.root)
    self.assertTrue(any("Future_Course.html" in e for e in errors), errors)
  numeric = [
   "65 milioni di ", "65 million ", "65 millones de ",
   "65 millions de ", "65 مليون ", "٦٥ مليون ", "65 מיליון ",
  ]
  for start in numeric:
   with self.subTest(numeric=start):
    self.assertTrue(gate.violations(start + "k" + "m"))
  encoded = "Sessantacinque milioni di " + "&#99;" + "hilometri"
  self.assertTrue(gate.violations(encoded))
  self.assertTrue(gate.violations("Sessantacinque <b>milioni</b> di " + "chilo" + "metri"))
  self.assertTrue(gate.violations("Ocean Cleanup reported 70 million " + "kilo" + "meters of trash."))
  p.unlink()
  errors, _ = gate.check(self.root)
  self.assertEqual(errors, [])

 def test_legitimate_distances_are_allowed(self):
  p = self.root / "Distance_Lesson.html"
  p.write_text(
   "<p>1,5 milioni di chilometri dalla Terra.</p>"
   "<p>65 km</p><p>The patch covers 1.6 million square kilometers.</p>"
   "<p>The Ocean Cleanup: 57 milioni di chilometri quadrati di oceano.</p>",
   encoding="utf8")
  errors, _ = gate.check(self.root)
  self.assertEqual(errors, [])

 def test_missing_required_files_and_ledger_fail_closed(self):
  for rel in [gate.LEDGER, "it/Amazing_Facts.html", "assets/data/export/facts.ar.csv"]:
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

if __name__ == "__main__":
 unittest.main()
