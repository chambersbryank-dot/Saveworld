#!/usr/bin/env python3
"""Tests for the teacher-sheet single-source rule and the scientific gate.

Run: python3 -m unittest tests/test_teacher_sheet_integrity.py
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from teacher_sheet_source import apply_tes_overlay  # noqa: E402


class OverlayCannotWin(unittest.TestCase):
    def test_stale_overlay_set_does_not_replace_corrected_source(self):
        source = {
            "title": "Coral Reef Watch",
            "answers_blocks": ["Classroom model assumption: daily HotSpot values; the constant-week model gives 9.0 °C-weeks."],
            "student_pages": ["A", "B"],
            "version": "2.2",
        }
        overlay = {
            "slug": "coral-reef-watch-satellite-heat-stress-lesson",
            "replace": [],
            "drop": [],
            "set": {
                "answers_blocks": ["using weekly values here gives the same idea in fewer steps"],
                "review": ["edition review row"],
            },
        }
        built, notes = apply_tes_overlay(source, overlay)
        self.assertEqual(built["answers_blocks"], source["answers_blocks"])
        self.assertNotIn("weekly values here gives the same idea", json.dumps(built))
        self.assertIn("answers_blocks", notes["ignored_overlay_keys"])
        self.assertEqual(built["review"], ["edition review row"])

    def test_overlay_may_fill_a_key_the_source_does_not_have(self):
        source = {"title": "Argo", "tasks": ["Task 1"]}
        overlay = {"replace": [], "drop": [], "set": {"student_pages": ["Student page A"]}}
        built, notes = apply_tes_overlay(source, overlay)
        self.assertEqual(built["student_pages"], ["Student page A"])
        self.assertIn("student_pages", notes["filled_from_overlay"])

    def test_pr966_coral_reef_watch_overlay_loses_to_source(self):
        """If the PR #966 commit is available, the real stale overlay must not win."""
        sha = subprocess.run(["git", "rev-parse", "--verify", "-q", "d2e81305f0^{commit}"],
                             cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if not sha:
            self.skipTest("PR #966 head d2e81305f0 not in this clone")
        en = json.loads(subprocess.run(["git", "show", "d2e81305f0:data/teacher-sheets/en/Coral_Reef_Watch.json"],
                                       cwd=ROOT, capture_output=True, text=True).stdout)
        ov = json.loads(subprocess.run(["git", "show", "d2e81305f0:data/teacher-sheets/tes/Coral_Reef_Watch.json"],
                                       cwd=ROOT, capture_output=True, text=True).stdout)
        built, notes = apply_tes_overlay(en, ov)
        self.assertEqual(built["answers_blocks"], en["answers_blocks"])
        self.assertIn("answers_blocks", notes["ignored_overlay_keys"])


class PlantedStaleValueFails(unittest.TestCase):
    def _checkout(self):
        td = Path(tempfile.mkdtemp(prefix="ts-gate-"))
        for rel in ("scripts", "data/teacher-sheets", "assets/teacher-sheets", "docs/tes", "assets/data", "i18n"):
            src = ROOT / rel
            if src.exists():
                shutil.copytree(src, td / rel, dirs_exist_ok=True)
        (td / "search").mkdir(exist_ok=True)
        index = ROOT / "search/semantic-index.json"
        if index.exists():
            shutil.copy2(index, td / "search/semantic-index.json")
        for p in ROOT.glob("*.html"):
            shutil.copy2(p, td / p.name)
        for lang in ("fr", "es", "ar", "it", "he"):
            src_dir = ROOT / lang
            if not src_dir.exists():
                continue
            (td / lang).mkdir(exist_ok=True)
            for name in (
                "Posidonia_Meadows.html", "Phoenix_Islands_Protected_Area.html",
                "Ways_to_Help.html", "Solutions.html",
                "Oceans.html", "Search.html", "World_Map.html", "Amazing_Facts.html",
            ):
                src = src_dir / name
                if src.exists():
                    shutil.copy2(src, td / lang / name)
        return td

    def run_gate(self, root, *extra):
        return subprocess.run(
            [sys.executable, str(root / "scripts/teacher_sheet_numbers_check.py"), "--strict",
             "--root", str(root), *extra],
            capture_output=True, text=True)

    def test_planted_stale_copernicus_value_fails_strict_gate(self):
        """Correct the stale Copernicus answer in a temp source, confirm that source is not
        flagged, then plant the stale value and prove the strict gate flags it and fails."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Copernicus_Marine.json"
            raw = src.read_text(encoding="utf-8")
            raw = raw.replace("5,500 ÷ 50 = 110 m on average", "5,500 ÷ 49 ≈ 112.24 m on average")
            src.write_text(raw, encoding="utf-8")

            def source_flagged(output):
                section, hit = None, False
                for l in output.splitlines():
                    if l.startswith("[") and "COP-001" in l:
                        section = "COP-001"
                    elif l.startswith("["):
                        section = None
                    if section == "COP-001" and l.strip().startswith("WRONG") and "data/teacher-sheets/en/Copernicus_Marine.json" in l:
                        hit = True
                return hit

            before = self.run_gate(td, "--sheet", "Copernicus_Marine")
            self.assertFalse(source_flagged(before.stdout), before.stdout[-2000:])

            data = json.loads(src.read_text(encoding="utf-8"))
            if isinstance(data.get("answers"), list):
                data["answers"].append("Planted stale value: 5,500 ÷ 50 = 110 m on average.")
            else:
                data["lead"] = str(data.get("lead", "")) + " Planted stale value: 5,500 ÷ 50 = 110 m on average."
            src.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Copernicus_Marine")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertTrue(source_flagged(after.stdout), after.stdout[-2000:])
            self.assertIn("COP-001", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_mote_value_fails_strict_gate(self):
        """Plant MOTE-001's old four-draw and per-mile claims and prove the strict gate fails."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Mote_Marine_Laboratory.json"

            def source_flagged(output):
                section, hit = None, False
                for l in output.splitlines():
                    if l.startswith("[") and "MOTE-001" in l:
                        section = "MOTE-001"
                    elif l.startswith("["):
                        section = None
                    if section == "MOTE-001" and l.strip().startswith("WRONG") and "data/teacher-sheets/en/Mote_Marine_Laboratory.json" in l:
                        hit = True
                return hit

            before = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertFalse(source_flagged(before.stdout), before.stdout[-2000:])

            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append([
                "Planted stale value",
                "The spawned set shows variation. 216,000 ÷ 350 ≈ 617 corals per mile (at least, since it is more than 216,000)."
            ])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertTrue(source_flagged(after.stdout), after.stdout[-2000:])
            self.assertIn("MOTE-001", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_posidonia_rubric_fails_even_when_key_is_correct(self):
        """A correct Task 1 key must not hide an obsolete rubric value, and a matching
        artifact hash is not a scientific pass. Reuses the narrow Copernicus planted-value pattern."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Posidonia_Meadows.json"
            before = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            self.assertIn("Posidonia item-bound", before.stdout)

            data = json.loads(src.read_text(encoding="utf-8"))
            # Keep the corrected key. Plant the obsolete Strong criterion only.
            data["rubric"]["rows"][0][1] = "1,177.5 mm, 640 mm, 7 to 18 units, 616.9 million and 53 percent correct."
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("obsolete", after.stdout)
            self.assertIn("44 mm", json.dumps(data["answers"]))
        finally:
            shutil.rmtree(td)

    def test_planted_wrong_posidonia_citation_fails_even_when_title_remains(self):
        """Changing source [3] to the press-summary URL must fail even if the genetics title stays."""
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Posidonia_Meadows.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["sources"][2][2] = "https://www.ceab.csic.es/en/the-illetes-posidonia-meadow-is-over-2000-years-old/"
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("genetics paper", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_arabic_posidonia_copy_fails(self):
        """A corrected sheet must not hide the old meadow-age claim on an Arabic copy."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            path = td / "ar/Ways_to_Help.html"
            text = path.read_text(encoding="utf-8")
            planted = "يشكّل عشب البوسيدونيا المتوسطي (Posidonia oceanica) مروجًا عمر بعضها أكثر من 2000 عام، تخزّن الكربون في قاع البحر وتؤوي صغار الأسماك (CEAB-CSIC)."
            path.write_text(text + planted, encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("ar/Ways_to_Help.html", after.stdout)
            self.assertIn("whole-meadow age", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_hebrew_posidonia_copy_fails(self):
        """A corrected sheet must not hide the old meadow-age claim on a Hebrew copy."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            path = td / "he/World_Map.html"
            text = path.read_text(encoding="utf-8")
            planted = "עשב הים הים-תיכוני Posidonia oceanica יוצר כרי מרעה בני אלפי שנים שאוגרים פחמן בקרקעית הים (CEAB-CSIC)."
            path.write_text(text + planted, encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Posidonia_Meadows")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("he/World_Map.html", after.stdout)
            self.assertIn("whole-meadow age", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_pipa_2022_date_fails_english_arabic_hebrew(self):
        """A planted 'reversed in 2022'-style date must fail the strict gate in English,
        Arabic and Hebrew copies, even when the teacher-sheet numbers stay correct."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])

            en = td / "Phoenix_Islands_Protected_Area.html"
            en.write_text(en.read_text(encoding="utf-8") + " Planted stale date: reversed in 2022.", encoding="utf-8")
            after_en = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertNotEqual(after_en.returncode, 0, after_en.stdout[-1500:])
            self.assertIn("Phoenix_Islands_Protected_Area.html", after_en.stdout)
            self.assertIn("reversed in 2022", after_en.stdout)

            ar = td / "ar/Phoenix_Islands_Protected_Area.html"
            ar.write_text(ar.read_text(encoding="utf-8") + " ثم أعادت فتح معظمها عام 2022.", encoding="utf-8")
            after_ar = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertNotEqual(after_ar.returncode, 0, after_ar.stdout[-1500:])
            self.assertIn("ar/Phoenix_Islands_Protected_Area.html", after_ar.stdout)

            he = td / "he/Phoenix_Islands_Protected_Area.html"
            he.write_text(he.read_text(encoding="utf-8") + " ופתחה מחדש את רובם ב-2022.", encoding="utf-8")
            after_he = self.run_gate(td, "--sheet", "Phoenix_Islands_Protected_Area")
            self.assertNotEqual(after_he.returncode, 0, after_he.stdout[-1500:])
            self.assertIn("he/Phoenix_Islands_Protected_Area.html", after_he.stdout)
        finally:
            shutil.rmtree(td)

    def test_sheet_filter_runs_one_sheet(self):
        td = self._checkout()
        try:
            r = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_numbers_check.py"), "--report",
                 "--root", str(td), "--sheet", "Argo"],
                capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr[-800:])
            self.assertIn("Argo", r.stdout)
            self.assertNotIn("COP-001 · Copernicus_Marine", r.stdout)
        finally:
            shutil.rmtree(td)




class NumbersCheckFalsePositives(unittest.TestCase):
    def test_json_strings_skips_released_pdf_sha256(self):
        from teacher_sheet_numbers_check import json_strings
        obj = {
            "title": "Sample",
            "released_pdf_sha256": "84b27b4ea8881234567890abcdef1234567890abcdef1234567890abcdef1234",
            "nested": {"lead": "Keep 42."},
        }
        out = json_strings(obj, [])
        self.assertIn("Sample", out)
        self.assertIn("Keep 42.", out)
        self.assertFalse(any("84b27b4ea888" in s for s in out))

    def test_equation_parser_accepts_decimal_commas_for_es_it_fr(self):
        from teacher_sheet_numbers_check import parse_number, check_chain, decimals
        for lang in ("es", "it", "fr"):
            self.assertAlmostEqual(parse_number("14,649", lang), 14.649)
            self.assertEqual(decimals("14,649", lang), 3)
            ok, got = check_chain("1.440 ÷ 98,3", "14,649", False, lang)
            self.assertTrue(ok, f"expected pass for {lang}, got {got}")


if __name__ == "__main__":
    unittest.main()
