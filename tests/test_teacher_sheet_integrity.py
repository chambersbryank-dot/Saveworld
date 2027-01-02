#!/usr/bin/env python3
"""Tests for the teacher-sheet single-source rule and the scientific gate.

Run: python3 -m unittest tests/test_teacher_sheet_integrity.py
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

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
            for src in src_dir.glob("*.html"):
                shutil.copy2(src, td / lang / src.name)
        return td

    def run_gate(self, root, *extra):
        env = os.environ.copy()
        env.setdefault(
            "INTEGRITY_BASELINE_LEDGER",
            str(ROOT / "data/teacher-sheets/corrections-ledger.json"),
        )
        return subprocess.run(
            [sys.executable, str(root / "scripts/teacher_sheet_numbers_check.py"), "--strict",
             "--root", str(root), *extra],
            capture_output=True, text=True, env=env)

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

    def test_closed_mote_correction_regression_fails_strict_gate(self):
        """A closed ledger entry whose wrong pattern reappears is a hard failure.

        MOTE-001 is closed. Planting only the old four-draw claim must fail with
        'regression of a closed correction MOTE-001', even when no answer-spec
        equation is planted beside it.
        """
        td = self._checkout()
        try:
            src = td / "data/teacher-sheets/en/Mote_Marine_Laboratory.json"
            before = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertEqual(before.returncode, 0, before.stdout[-2000:])
            self.assertNotIn("regression of a closed correction MOTE-001", before.stdout)

            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append([
                "Planted closed-correction regression",
                "The spawned set shows variation."
            ])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("regression of a closed correction MOTE-001", after.stdout)
            self.assertIn("[closed-but-present] MOTE-001", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_generate_check_exits_nonzero_when_html_differs(self):
        """teacher_sheet_generate.py --check must fail when a committed edition differs."""
        td = Path(tempfile.mkdtemp(prefix="ts-gen-check-"))
        try:
            for rel in ("scripts", "data", "assets", "docs", "fonts", "images", "img"):
                src = ROOT / rel
                if src.exists():
                    shutil.copytree(src, td / rel, dirs_exist_ok=True)
            for p in ROOT.glob("*.html"):
                shutil.copy2(p, td / p.name)
            for p in ROOT.glob("*.css"):
                shutil.copy2(p, td / p.name)
            for p in ROOT.glob("*.js"):
                shutil.copy2(p, td / p.name)
            before = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_generate.py"),
                 "--check", "--skip-pdf", "--sheet", "Mote_Marine_Laboratory"],
                cwd=td, capture_output=True, text=True)
            self.assertEqual(before.returncode, 0, before.stdout[-1500:] + before.stderr[-800:])

            page = td / "Mote_Marine_Laboratory.html"
            html = page.read_text(encoding="utf-8")
            planted = html.replace("four draws do not have to show it",
                                   "The spawned set shows variation", 1)
            self.assertNotEqual(planted, html)
            page.write_text(planted, encoding="utf-8")
            after = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_generate.py"),
                 "--check", "--skip-pdf", "--sheet", "Mote_Marine_Laboratory"],
                cwd=td, capture_output=True, text=True)
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:] + after.stderr[-800:])
            self.assertIn("differs from source", after.stdout)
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

    def test_planted_stale_hwf_maui_and_annual_rate_fails_strict_gate(self):
        """A corrected Hawaiʻi Wildlife Fund sheet must still fail if Maui or 15 tons/year is planted."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Hawaii_Wildlife_Fund.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append([
                "Planted stale value",
                "154,150 lb on Maui. 450 ÷ 30 = 15 tons a year on average.",
            ])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("HWF-ITEM", after.stdout)
            self.assertTrue("Maui" in after.stdout or "15 tons" in after.stdout, after.stdout[-2000:])
        finally:
            shutil.rmtree(td)

    def test_planted_stale_hwf_source_url_and_diet_claim_fail(self):
        """The HWF gate must fail if the intermediate report URL or exclusive diet claim returns."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Hawaii_Wildlife_Fund.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["sources"][2][2] = "https://www.wildhawaii.org/accomplishments/hwf-2024-impact-report-6-2-25/"
            data["background"][0][1] = (
                "It feeds mainly on sea sponges that live on coral reefs, and it is the only sea turtle that can survive on a diet of mostly sponges."
            )
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("HWF-ITEM", after.stdout)
            self.assertTrue(
                "impact-report" in after.stdout or "sponge-diet" in after.stdout or "direct 2024" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_stale_hwf_approval_on_bumped_version_fails(self):
        """A bumped Hawaiʻi Wildlife Fund edition must fail if Version 2.1 approval is shown as current."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Hawaii_Wildlife_Fund.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data.pop("candidate_status", None)
            data["version"] = "2.4"
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html = td / "Hawaii_Wildlife_Fund.html"
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "Candidate under review. Not cleared or released. December 29, 2026 checklist approval applies to Version 2.1 only.",
                    "Checked against the named sources by SI and approved under the Founder’s release checklist, December 29, 2026.",
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Hawaii_Wildlife_Fund")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("HWF-ITEM", after.stdout)
            self.assertTrue(
                "candidate" in after.stdout.lower() or "Version 2.1" in after.stdout or "checklist approval" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_stale_ocean_cleanup_exact_56_percent_fails_strict_gate(self):
        """A corrected Ocean Cleanup sheet must fail if an exact 56 percent claim is planted."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append([
                "Planted stale value",
                "25 ÷ 45 = 0.556, so about 56 percent of the total catch came in 2025.",
            ])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("56 percent", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_ocean_cleanup_when_figure_and_exit_citations_fail(self):
        """The Ocean Cleanup gate must fail if the unverified 2025 figure or uncited exit model returns."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            for row in data["answers"]:
                if row and str(row[0]).startswith("Exit"):
                    row[1] = row[1].replace(" in 2025 [1].", " in 2025.").replace(" in the patch [2].", " in the patch.")
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html = td / "Ocean_Cleanup.html"
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "removed over 25 million kilograms of trash from aquatic environments",
                    "removed more than 27 million kilograms (27,385,000 kg)",
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertTrue(
                "27,385,000" in after.stdout or "source numbers" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_stale_ocean_cleanup_homepage_figure_fails(self):
        """The Ocean Cleanup gate must fail if 27,385,000 kg returns on the homepage."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            home = td / "index.html"
            home.write_text(
                home.read_text(encoding="utf-8").replace(
                    "over 25M kg",
                    "27M kg (27,385,000 kg)",
                    1,
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("index.html", after.stdout)
            self.assertIn("27,385,000", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_ocean_cleanup_made_up_practice_intro_fails(self):
        """The Ocean Cleanup gate must fail if tasks_intro again says practice numbers are made up."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["tasks_intro"] = (
                'Numbers come from the sources in brackets. Where a task says "practice", '
                "the number is made up for this lesson."
            )
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("made up", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_ocean_cleanup_exact_mass_answer_fails(self):
        """The Ocean Cleanup gate must fail if Task 2.2 again states 36,340 and 59,250 as exact masses."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            for row in data["answers"]:
                if row and row[0] == "Task 2":
                    row[1] = row[1].replace(
                        "so at least 36,340 metric tons of nets, and strictly more than 0.75 × 79,000 = 59,250 metric tons of debris over 5 cm. These are not exact measured masses [2].",
                        "so the nets weigh 36,340 metric tons and the debris over 5 cm weighs 0.75 × 79,000 = 59,250 metric tons [2].",
                    )
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertTrue(
                "exact measured mass" in after.stdout or "mass caveat" in after.stdout,
                after.stdout[-2000:],
            )
        finally:
            shutil.rmtree(td)

    def test_planted_ocean_cleanup_short_27m_stat_fails(self):
        """The Ocean Cleanup gate must fail if the short 27M kg 2025 stat returns."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            home = td / "index.html"
            home.write_text(
                home.read_text(encoding="utf-8").replace("over 25M kg", "27M kg", 1),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertIn("index.html", after.stdout)
            es_home = td / "es/index.html"
            es_home.write_text(
                es_home.read_text(encoding="utf-8").replace("más de 25 M kg", "27 M kg", 1),
                encoding="utf-8",
            )
            after_es = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after_es.returncode, 0, after_es.stdout[-1500:])
            self.assertIn("es/index.html", after_es.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_stale_ocean_cleanup_approval_on_bumped_version_fails(self):
        """A bumped Ocean Cleanup edition must fail if Version 2.1 approval is shown as current."""
        td = self._checkout()
        try:
            before = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertEqual(before.returncode, 0, before.stdout[-2500:])
            src = td / "data/teacher-sheets/en/Ocean_Cleanup.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data.pop("candidate_status", None)
            data["version"] = "2.4"
            src.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            html = td / "Ocean_Cleanup.html"
            html.write_text(
                html.read_text(encoding="utf-8").replace(
                    "Candidate under review. Not cleared or released. December 29, 2026 checklist approval applies to Version 2.1 only.",
                    "Reviewed by the Founder, December 29, 2026. Checked against the named sources by SI and approved under the Founder’s release checklist, December 29, 2026.",
                ),
                encoding="utf-8",
            )
            after = self.run_gate(td, "--sheet", "Ocean_Cleanup")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("TOC-ITEM", after.stdout)
            self.assertTrue(
                "candidate" in after.stdout.lower() or "Version 2.1" in after.stdout or "checklist approval" in after.stdout,
                after.stdout[-2000:],
            )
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


def _literal_from_pattern(pat):
    """Turn a simple ledger regex into a string the pattern should match."""
    s = pat.replace(r"\s*", " ").replace(r"\s+", " ").replace(r"\b", "")
    s = s.replace("[.,]?", ".").replace("[.,]", ".").replace(",?", ",")
    s = re.sub(r"\\(.)", r"\1", s)
    if re.search(r"[\[\]\(\)\|\+\*\?\{\}]", s):
        return None
    return re.sub(r"\s+", " ", s).strip() or None


def plant_text_for_entry(entry):
    """Return a string the entry's wrong_patterns catch, preferring published_wrong."""
    patterns = entry.get("wrong_patterns") or []
    compiled = []
    for p in patterns:
        try:
            compiled.append(re.compile(p, re.I))
        except re.error:
            return None
    derivation = entry.get("derivation") if isinstance(entry.get("derivation"), dict) else {}
    candidates = []
    if derivation.get("published_wrong"):
        candidates.append(str(derivation["published_wrong"]))
    if entry.get("wrong_value"):
        candidates.append(str(entry["wrong_value"]))
    for cand in candidates:
        if any(rx.search(cand) for rx in compiled):
            return cand
    for pat in patterns:
        lit = _literal_from_pattern(pat)
        if lit and any(rx.search(lit) for rx in compiled):
            return lit
    return None


def pattern_catches_plant(entry, plant):
    if not plant:
        return False
    for p in entry.get("wrong_patterns") or []:
        try:
            if re.search(p, plant, re.I):
                return True
        except re.error:
            return False
    return False


def published_wrong_candidates(entry):
    derivation = entry.get("derivation") if isinstance(entry.get("derivation"), dict) else {}
    out = []
    if derivation.get("published_wrong"):
        out.append(str(derivation["published_wrong"]))
    if entry.get("wrong_value"):
        out.append(str(entry["wrong_value"]))
    return out


def patterns_catch_published_wrong(entry):
    """True only when a wrong_pattern matches published_wrong or wrong_value.

    Literalizing the pattern itself does not count: a useless pattern would then
    look useful because it matches its own source text.
    """
    return any(pattern_catches_plant(entry, cand) for cand in published_wrong_candidates(entry))


def _minimal_pdf(text):
    safe = text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    stream = f"BT /F1 12 Tf 72 720 Td ({safe}) Tj ET".encode("latin-1", "replace")
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>",
        b"<< /Length %d >>\nstream\n" % len(stream) + stream + b"\nendstream",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    out = bytearray(b"%PDF-1.1\n")
    offsets = [0]
    for i, obj in enumerate(objects, 1):
        offsets.append(len(out))
        out += f"{i} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref = len(out)
    out += f"xref\n0 {len(objects)+1}\n0000000000 65535 f \n".encode()
    for off in offsets[1:]:
        out += f"{off:010d} 00000 n \n".encode()
    out += f"trailer\n<< /Size {len(objects)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
    return bytes(out)


_PDF_CACHE = {}


def unicode_pdf(text):
    """Print plant text with Chrome so pdftotext can read Latin, Arabic, and Hebrew."""
    if text in _PDF_CACHE:
        return _PDF_CACHE[text]
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        raise AssertionError("Chrome is required to plant readable PDF text")
    td = Path(tempfile.mkdtemp(prefix="ts-plant-pdf-"))
    html_path = td / "plant.html"
    pdf_path = td / "plant.pdf"
    html_path.write_text(
        "<!doctype html><meta charset='utf-8'>"
        "<style>body{font-family:'Noto Sans Hebrew','Noto Sans Arabic','Noto Naskh Arabic',sans-serif;font-size:18px}</style>"
        f"<p>{escape(text)}</p>",
        encoding="utf-8",
    )
    proc = subprocess.Popen(
        [chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--no-first-run",
         f"--user-data-dir={td / 'profile'}", f"--print-to-pdf={pdf_path}", html_path.as_uri()],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.time() + 30
        extracted = ""
        while time.time() < deadline:
            if pdf_path.exists() and pdf_path.stat().st_size > 0:
                extracted = subprocess.run(
                    ["pdftotext", "-layout", str(pdf_path), "-"], capture_output=True
                ).stdout.decode("utf-8", "replace")
                if text[:12] in extracted or text.split()[0] in extracted:
                    break
            time.sleep(0.2)
        else:
            raise AssertionError(f"Chrome PDF did not contain planted text: {extracted[:200]!r}")
    finally:
        proc.kill()
        proc.wait(timeout=10)
    data = pdf_path.read_bytes()
    shutil.rmtree(td, ignore_errors=True)
    _PDF_CACHE[text] = data
    return data


def plant_published_wrong(path, text):
    """Insert plant text into one temporary copy, including PDF and Word editions."""
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            if isinstance(data.get("answers"), list):
                data["answers"].append(["Planted published_wrong", text])
            else:
                data["lead"] = str(data.get("lead", "")) + " " + text
            path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        else:
            path.write_text(path.read_text(encoding="utf-8") + "\n" + text + "\n", encoding="utf-8")
        return
    if suffix in {".html", ".htm"}:
        raw = path.read_text(encoding="utf-8")
        match = re.search(r'<section[^>]*class="[^"]*teacher-box[^"]*"', raw)
        if match:
            end = raw.find("</section>", match.start())
            if end > 0 and "ts-" in raw[match.start():end]:
                raw = raw[:end] + "\n" + text + "\n" + raw[end:]
                path.write_text(raw, encoding="utf-8")
                return
        path.write_text(raw + "\n" + text + "\n", encoding="utf-8")
        return
    if suffix in {".txt", ".csv", ".md"}:
        path.write_text(path.read_text(encoding="utf-8") + "\n" + text + "\n", encoding="utf-8")
        return
    if suffix == ".pdf":
        path.write_bytes(unicode_pdf(text))
        return
    if suffix == ".docx":
        xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            f"<w:body><w:p><w:r><w:t>{escape(text)}</w:t></w:r></w:p></w:body></w:document>"
        )
        with zipfile.ZipFile(path, "w") as z:
            z.writestr("word/document.xml", xml)
        return
    path.write_bytes(path.read_bytes() + b"\n" + text.encode("utf-8") + b"\n")


class GenericLedgerPlantedErrors(unittest.TestCase):
    """One planted-error proof per ledger entry, plus a useless-pattern self-check."""

    def _checkout_for_ledger(self, ledger):
        td = Path(tempfile.mkdtemp(prefix="ts-ledger-plant-"))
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
            if src_dir.exists():
                shutil.copytree(src_dir, td / lang, dirs_exist_ok=True)
        for entry in ledger.get("entries", []):
            for copy in entry.get("copies") or []:
                rel = copy.get("path") or ""
                src = ROOT / rel
                if src.is_file():
                    dest = td / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if not dest.exists():
                        shutil.copy2(src, dest)
        return td

    def run_gate(self, root, *extra):
        env = os.environ.copy()
        env.setdefault(
            "INTEGRITY_BASELINE_LEDGER",
            str(ROOT / "data/teacher-sheets/corrections-ledger.json"),
        )
        return subprocess.run(
            [sys.executable, str(root / "scripts/teacher_sheet_numbers_check.py"), "--strict",
             "--root", str(root), *extra],
            capture_output=True, text=True, env=env)

    def test_useless_pattern_is_caught_by_self_check(self):
        """A pattern that cannot match the published wrong value must be rejected."""
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        mote = next(e for e in ledger["entries"] if e["id"] == "MOTE-001")
        plant = plant_text_for_entry(mote)
        self.assertTrue(pattern_catches_plant(mote, plant), plant)
        self.assertTrue(patterns_catch_published_wrong(mote))
        useless = dict(mote, wrong_patterns=["THIS_PATTERN_WILL_NEVER_MATCH_PUBLISHED_WRONG_ZZZ"])
        self.assertFalse(pattern_catches_plant(useless, plant))
        self.assertFalse(patterns_catch_published_wrong(useless))

        td = self._checkout_for_ledger(ledger)
        try:
            led_path = td / "data/teacher-sheets/corrections-ledger.json"
            data = json.loads(led_path.read_text(encoding="utf-8"))
            for entry in data["entries"]:
                if entry["id"] == "MOTE-001":
                    entry["wrong_patterns"] = ["THIS_PATTERN_WILL_NEVER_MATCH_PUBLISHED_WRONG_ZZZ"]
            led_path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            src = td / "data/teacher-sheets/en/Mote_Marine_Laboratory.json"
            sheet = json.loads(src.read_text(encoding="utf-8"))
            sheet["answers"].append(["Planted published_wrong", plant])
            src.write_text(json.dumps(sheet, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            # The useless pattern hides the planted ledger value. Specs may still fail,
            # but the ledger line must not claim a MOTE-001 wrong-value hit.
            mote_wrong = False
            section = None
            for line in after.stdout.splitlines():
                if line.startswith("[") and "MOTE-001" in line:
                    section = "MOTE-001"
                elif line.startswith("["):
                    section = None
                if section == "MOTE-001" and line.startswith("    WRONG ") and " WRONG in " not in line:
                    mote_wrong = True
            self.assertFalse(mote_wrong, after.stdout[-2000:])
            self.assertNotIn("regression of a closed correction MOTE-001", after.stdout)
        finally:
            shutil.rmtree(td)

    def _copy_paths(self, entry, root):
        from teacher_sheet_numbers_check import expand_brace_path
        paths = []
        for copy in entry.get("copies") or []:
            raw = copy.get("path") or ""
            if not raw or copy.get("ref") or " " in raw:
                continue
            for rel in expand_brace_path(raw):
                if (root / rel).is_file():
                    paths.append(rel)
        return paths

    def _planted_copy_is_detected(self, entry, root, rel, plant):
        from teacher_sheet_numbers_check import Copy, docx_text, html_sheet_text, json_strings, ledger_hits, pdf_text
        path = root / rel
        lang = "en"
        match = re.search(r"/(ar|es|it|fr|he)/", "/" + rel)
        if match:
            lang = match.group(1)
        if rel.endswith(".pdf"):
            text = pdf_text(path)
        elif rel.endswith(".json"):
            text = "\n".join(json_strings(json.loads(path.read_text(encoding="utf-8")), []))
        elif rel.endswith(".html"):
            raw = path.read_text(encoding="utf-8")
            text = html_sheet_text(raw) or raw
        elif rel.endswith(".docx"):
            text = docx_text(path.read_bytes())
        else:
            text = path.read_text(encoding="utf-8", errors="replace")
        copy = Copy(entry["sheet"], "planted", "text", rel, text, lang=lang)
        rows = ledger_hits(entry, [copy])
        self.assertTrue(rows and rows[0]["state"] == "wrong value present", f"{entry['id']} not detected in {rel}")
        self.assertEqual(rows[0]["copy"], rel)

    def test_invalid_wrong_pattern_fails_strict_gate(self):
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        td = self._checkout_for_ledger(ledger)
        try:
            led_path = td / "data/teacher-sheets/corrections-ledger.json"
            data = json.loads(led_path.read_text(encoding="utf-8"))
            for entry in data["entries"]:
                if entry["id"] == "MOTE-001":
                    entry["wrong_patterns"] = ["("]
            led_path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("MOTE-001: invalid wrong_pattern", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_each_ledger_entry_fails_when_published_wrong_is_planted(self):
        """Every ledger entry has a plant. Each copy is planted alone and must be detected."""
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(ledger["entries"]), 1)
        for entry in ledger["entries"]:
            plant = plant_text_for_entry(entry)
            patternless = not (entry.get("wrong_patterns") or [])
            if patternless:
                self.assertTrue(entry.get("fixed_patterns"), f"{entry['id']} has no wrong_patterns or fixed_patterns")
            else:
                self.assertTrue(plant and pattern_catches_plant(entry, plant), f"{entry['id']} has no valid plant")
                if not patterns_catch_published_wrong(entry):
                    self.fail(f"{entry['id']} patterns do not catch published_wrong or wrong_value")
            with self.subTest(entry=entry["id"]):
                td = self._checkout_for_ledger(ledger)
                try:
                    paths = self._copy_paths(entry, td)
                    self.assertTrue(paths, f"{entry['id']} listed no existing copies to plant")
                    if patternless:
                        src = td / "data/teacher-sheets/en" / f"{entry['sheet']}.json"
                        original = src.read_text(encoding="utf-8")
                        removed = original
                        for pat in entry["fixed_patterns"]:
                            removed = re.sub(pat, "FIXED_VALUE_REMOVED", removed, flags=re.I)
                        self.assertNotEqual(removed, original, f"{entry['id']} fixed value was not in the English source")
                        src.write_text(removed, encoding="utf-8")
                        after = self.run_gate(td, "--sheet", entry["sheet"])
                        self.assertNotEqual(after.returncode, 0, after.stdout[-2000:] + after.stderr[-800:])
                        self.assertIn(f"{entry['id']}: fixed value missing from English source", after.stdout)
                        self.assertIn(f"data/teacher-sheets/en/{entry['sheet']}.json", after.stdout)
                        src.write_text(original, encoding="utf-8")
                        baseline = self.run_gate(td, "--sheet", entry["sheet"])
                        self.assertNotIn(f"{entry['id']}: fixed value missing from English source", baseline.stdout)
                        continue
                    for rel in paths:
                        dest = td / rel
                        original = dest.read_bytes()
                        plant_published_wrong(dest, plant)
                        self._planted_copy_is_detected(entry, td, rel, plant)
                        dest.write_bytes(original)
                    # One full gate run proves the strict process fails and names the entry.
                    plant_published_wrong(td / paths[0], plant)
                    after = self.run_gate(td, "--sheet", entry["sheet"])
                    self.assertNotEqual(after.returncode, 0, after.stdout[-2000:] + after.stderr[-800:])
                    self.assertIn(entry["id"], after.stdout)
                    self.assertIn(paths[0], after.stdout)
                    if entry.get("status") == "closed":
                        self.assertIn(f"regression of a closed correction {entry['id']}", after.stdout)
                    else:
                        self.assertIn(f"{entry['id']}: wrong value still present", after.stdout)
                finally:
                    shutil.rmtree(td)


class StrictAllowList(unittest.TestCase):
    def test_allow_list_only_holds_open_ids_and_may_not_grow(self):
        allow = json.loads((ROOT / "data/teacher-sheets/strict-open-allow-list.json").read_text(encoding="utf-8"))
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        status = {e["id"]: e.get("status", "open") for e in ledger["entries"]}
        ids = list(allow["ids"])
        initial = list(allow["initial_ids"])
        self.assertTrue(set(ids).issubset(set(initial)), "allow-list grew beyond the frozen initial_ids")
        for i in ids:
            self.assertEqual(status.get(i), "open", f"{i} is on the allow-list but is not open")
        for closed in ("MOTE-001", "PIPA-002", "AMD-POS-001"):
            self.assertNotIn(closed, ids)
        stale = [row["path"] for row in allow.get("stale_translations") or []]
        initial_stale = [row["path"] for row in allow.get("initial_stale_translations") or []]
        self.assertTrue(set(stale).issubset(set(initial_stale)), "stale allow-list grew beyond the frozen initial paths")
        self.assertEqual(
            set(initial_stale),
            {
                "data/teacher-sheets/es/Billion_Oyster_Project.json",
                "data/teacher-sheets/it/Billion_Oyster_Project.json",
            },
        )
        der = {d["path"]: d for d in json.loads((ROOT / "data/teacher-sheets/derivatives.json").read_text(encoding="utf-8"))["derivatives"]}
        for row in allow.get("stale_translations") or []:
            self.assertEqual(row.get("status"), "STALE", row["path"])
            self.assertEqual(row.get("host_release"), "blocked until refreshed", row["path"])
            self.assertNotEqual(der[row["path"]].get("link_status"), "linked, current", row["path"])
            text = (ROOT / row["path"]).read_text(encoding="utf-8")
            self.assertNotIn("Reviewed edition", text, row["path"])

    def test_citation_match_joins_pdf_hyphen_wraps(self):
        from teacher_sheet_numbers_check import pdf_text
        if not shutil.which("pdftotext"):
            self.skipTest("pdftotext not installed")
        text = pdf_text(ROOT / "assets/teacher-sheets/Papahanaumokuakea-teacher-sheet.pdf")
        hay = " ".join(text.split())
        joined = re.sub(r"-\s+", "-", hay)
        pat = re.compile(r"sanctuaries\.noaa\.gov/news/aug16/president-announced-expansion-of-papahanaumokuakea", re.I)
        self.assertIsNone(pat.search(hay))
        self.assertIsNotNone(pat.search(joined))

    def test_allow_list_does_not_hide_a_closed_regression(self):
        td = Path(tempfile.mkdtemp(prefix="ts-allow-"))
        try:
            for rel in ("scripts", "data/teacher-sheets", "assets/teacher-sheets", "docs/tes"):
                src = ROOT / rel
                if src.exists():
                    shutil.copytree(src, td / rel, dirs_exist_ok=True)
            src = td / "data/teacher-sheets/en/Mote_Marine_Laboratory.json"
            data = json.loads(src.read_text(encoding="utf-8"))
            data["answers"].append(["Planted closed-correction regression", "The spawned set shows variation."])
            src.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            r = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_numbers_check.py"), "--strict",
                 "--allow-open-list", "--root", str(td), "--sheet", "Mote_Marine_Laboratory"],
                capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, r.stdout[-1500:])
            self.assertIn("regression of a closed correction MOTE-001", r.stdout)
        finally:
            shutil.rmtree(td)

    def test_translation_links_match_english_blob_at_last_translation_commit(self):
        import hashlib
        paths = [
            "data/teacher-sheets/ar/Copernicus_Marine.json",
            "data/teacher-sheets/ar/Coral_Reef_Watch.json",
            "data/teacher-sheets/ar/Sargassum_Watch.json",
            "data/teacher-sheets/ar/Webb_2024_YR4.json",
            "data/teacher-sheets/es/Billion_Oyster_Project.json",
            "data/teacher-sheets/es/Global_Fishing_Watch.json",
            "data/teacher-sheets/es/International_Coastal_Cleanup.json",
            "data/teacher-sheets/es/Phytoplankton.json",
            "data/teacher-sheets/it/Billion_Oyster_Project.json",
            "data/teacher-sheets/it/Global_Fishing_Watch.json",
            "data/teacher-sheets/it/International_Coastal_Cleanup.json",
            "data/teacher-sheets/it/Phytoplankton.json",
        ]
        der = json.loads((ROOT / "data/teacher-sheets/derivatives.json").read_text(encoding="utf-8"))
        by_path = {d["path"]: d for d in der["derivatives"]}
        for rel in paths:
            last = subprocess.check_output(["git", "log", "-1", "--format=%H", "--", rel], cwd=ROOT, text=True).strip()
            src = "data/teacher-sheets/en/" + Path(rel).name
            english = subprocess.check_output(["git", "show", f"{last}:{src}"], cwd=ROOT)
            expected = hashlib.sha256(english).hexdigest()
            recorded = by_path[rel].get("translated_from_source_sha256")
            self.assertEqual(recorded, expected, rel)
            current = hashlib.sha256((ROOT / src).read_bytes()).hexdigest()
            stale_bop = rel in (
                "data/teacher-sheets/es/Billion_Oyster_Project.json",
                "data/teacher-sheets/it/Billion_Oyster_Project.json",
            )
            if stale_bop:
                self.assertNotEqual(recorded, current, rel)
            else:
                self.assertEqual(recorded, current, rel)

    def test_planted_missing_translation_link_fails_strict(self):
        td = Path(tempfile.mkdtemp(prefix="ts-deriv-"))
        try:
            for rel in ("scripts", "data/teacher-sheets", "assets/teacher-sheets", "docs/tes"):
                src = ROOT / rel
                if src.exists():
                    shutil.copytree(src, td / rel, dirs_exist_ok=True)
            man = td / "data/teacher-sheets/derivatives.json"
            data = json.loads(man.read_text(encoding="utf-8"))
            for row in data["derivatives"]:
                if row.get("path") == "data/teacher-sheets/es/Argo.json":
                    row["translated_from_source_sha256"] = None
            man.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            argo = td / "data/teacher-sheets/es/Argo.json"
            body = json.loads(argo.read_text(encoding="utf-8"))
            body.pop("translated_from_source_sha256", None)
            argo.write_text(json.dumps(body, ensure_ascii=False, indent=1), encoding="utf-8")
            r = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_numbers_check.py"), "--strict",
                 "--allow-open-list", "--root", str(td), "--sheet", "Argo"],
                capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, r.stdout[-1500:])
            self.assertIn("UNLINKED data/teacher-sheets/es/Argo.json", r.stdout)
        finally:
            shutil.rmtree(td)

    def test_new_stale_translation_not_on_allow_list_fails_strict(self):
        td = Path(tempfile.mkdtemp(prefix="ts-stale-"))
        try:
            for rel in ("scripts", "data/teacher-sheets", "assets/teacher-sheets", "docs/tes"):
                src = ROOT / rel
                if src.exists():
                    shutil.copytree(src, td / rel, dirs_exist_ok=True)
            man = td / "data/teacher-sheets/derivatives.json"
            data = json.loads(man.read_text(encoding="utf-8"))
            for row in data["derivatives"]:
                if row.get("path") == "data/teacher-sheets/es/Argo.json":
                    row["translated_from_source_sha256"] = "0" * 64
                    row["link_status"] = "linked, source changed since translation"
            man.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
            r = subprocess.run(
                [sys.executable, str(td / "scripts/teacher_sheet_numbers_check.py"), "--strict",
                 "--allow-open-list", "--root", str(td), "--sheet", "Argo"],
                capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, r.stdout[-1500:])
            self.assertIn("STALE data/teacher-sheets/es/Argo.json", r.stdout)
        finally:
            shutil.rmtree(td)

    def test_known_stale_bop_translations_do_not_fail_allow_list(self):
        r = subprocess.run(
            [sys.executable, str(ROOT / "scripts/teacher_sheet_numbers_check.py"), "--strict",
             "--allow-open-list", "--sheet", "Billion_Oyster_Project"],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:])
        self.assertIn("STALE data/teacher-sheets/es/Billion_Oyster_Project.json", r.stdout)
        self.assertIn("STALE data/teacher-sheets/it/Billion_Oyster_Project.json", r.stdout)
        self.assertIn("Allow-list: no remaining problems.", r.stdout)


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


class LocalizedEditions(unittest.TestCase):
    """Spanish and Italian editions marked "localized_edition": the finished PDF and Word files, not only their source."""
    ENGLISH = ("At a glance", "Sources and further reading", "Review log", "How this sheet is designed", "Lesson plan:", "Answer Key", "Release check")
    LOCAL = {"es": ("De un vistazo", "Fuentes y lecturas complementarias", "Registro de revisiones", "Clave de respuestas"),
             "it": ("In breve", "Fonti e letture di approfondimento", "Registro delle revisioni", "Chiave delle risposte")}

    def editions(self):
        for lang in ("es", "it"):
            for p in sorted((ROOT / "data/teacher-sheets" / lang).glob("*.json")):
                d = json.loads(p.read_text(encoding="utf-8"))
                if d.get("localized_edition"):
                    yield lang, p.stem, d, ROOT / "docs/tes" / lang / d["slug"]

    def problems(self, lang, text):
        return [f"English heading: {x}" for x in self.ENGLISH if x in text] + [f"missing: {x}" for x in self.LOCAL[lang] if x not in text]

    def test_headings_paper_figures_and_source(self):
        import hashlib
        import re
        import zipfile
        if not shutil.which("pdftotext"):
            self.skipTest("pdftotext not installed")
        seen = 0
        for lang, sheet, d, stem in self.editions():
            with self.subTest(edition=f"{lang}/{sheet}"):
                seen += 1
                text = " ".join(subprocess.run(["pdftotext", "-raw", f"{stem}.pdf", "-"], capture_output=True, text=True).stdout.split())
                self.assertEqual(self.problems(lang, text), [])
                size = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", subprocess.run(["pdfinfo", f"{stem}.pdf"], capture_output=True, text=True).stdout)
                for got, want in ((size[1], 595.3), (size[2], 841.9)):   # Letter is 612 x 792
                    self.assertAlmostEqual(float(got), want, delta=2, msg="PDF is not A4")
                with zipfile.ZipFile(f"{stem}.docx") as z:
                    xml = z.read("word/document.xml").decode("utf-8")
                    media = {hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith("word/media/")}
                w = re.search(r'<w:pgSz[^>]*w:w="(\d+)"', xml)
                self.assertAlmostEqual(int(w[1]), 11909, delta=5, msg="Word file is not A4")
                figs = set(re.findall(r"assets/teacher-sheets/img/[^\"]+\.png", json.dumps(d)))
                for f in figs:
                    self.assertIn(f"/{lang}/", f, "figure is not the localized one")
                    self.assertIn(hashlib.sha256((ROOT / f).read_bytes()).hexdigest(), media, f)
                en = (ROOT / "data/teacher-sheets/en" / f"{sheet}.json").read_bytes()
                self.assertEqual(d["translated_from_source_sha256"], hashlib.sha256(en).hexdigest(), "source changed since translation")
        self.assertGreaterEqual(seen, 2)

    def test_an_english_heading_is_caught(self):
        self.assertTrue(self.problems("es", "De un vistazo Fuentes y lecturas complementarias Registro de revisiones Clave de respuestas Review log"))

    def test_argo_cycle_cites_the_page_that_supports_it(self):
        """about 9 days near 1,000 m is on 'How do floats work', not in the FAQ (reviews of PR #1017)"""
        for lang in ("en", "es", "it"):
            d = json.loads((ROOT / "data/teacher-sheets" / lang / "Argo.json").read_text(encoding="utf-8"))
            sentence = next(x for x in d["background"][1][1].split("]") if " 9 " in x) + "]"
            n = int(sentence[sentence.rindex("[") + 1:-1])
            self.assertEqual(d["sources"][n - 1][2], "https://argo.ucsd.edu/how-do-floats-work/", lang)


class CopyCoverageAndClosedBaseline(unittest.TestCase):
    def _checkout(self):
        return PlantedStaleValueFails()._checkout()

    def run_gate(self, root, *extra):
        return PlantedStaleValueFails().run_gate(root, *extra)

    def test_unreadable_pdf_fails_strict_gate(self):
        td = self._checkout()
        try:
            pdf = td / "assets/teacher-sheets/Mote_Marine_Laboratory-teacher-sheet.pdf"
            pdf.write_bytes(b"%PDF-1.1\nnot a readable pdf\n")
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:] + after.stderr[-800:])
            self.assertIn("unreadable PDF", after.stdout + after.stderr)
        finally:
            shutil.rmtree(td)

    def test_missing_english_sheet_html_fails_strict_gate(self):
        td = self._checkout()
        try:
            (td / "Mote_Marine_Laboratory.html").unlink()
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("missing required copy Mote_Marine_Laboratory.html", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_planted_closed_phrase_on_localized_topic_page_fails(self):
        td = self._checkout()
        try:
            page = td / "ar/Mote_Marine_Laboratory.html"
            self.assertTrue(page.exists(), "Arabic Mote topic page missing from checkout")
            page.write_text(page.read_text(encoding="utf-8") + "\nThe spawned set shows variation.\n", encoding="utf-8")
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("regression of a closed correction MOTE-001", after.stdout)
            self.assertIn("ar/Mote_Marine_Laboratory.html", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_reopened_or_weakened_closed_correction_fails(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "numbers_check", ROOT / "scripts/teacher_sheet_numbers_check.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        baseline = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        reopened = json.loads(json.dumps(baseline))
        for entry in reopened["entries"]:
            if entry["id"] == "MOTE-001":
                entry["status"] = "open"
        problems = mod.closed_ledger_baseline_problems.__wrapped__ if hasattr(mod.closed_ledger_baseline_problems, "__wrapped__") else None
        # Compare against an explicit baseline file so the temp tree needs no git history.
        td = Path(tempfile.mkdtemp(prefix="ts-baseline-"))
        try:
            base_path = td / "baseline.json"
            base_path.write_text(json.dumps(baseline), encoding="utf-8")
            os_environ = __import__("os").environ
            old = os_environ.get("INTEGRITY_BASELINE_LEDGER")
            os_environ["INTEGRITY_BASELINE_LEDGER"] = str(base_path)
            try:
                bad = mod.closed_ledger_baseline_problems(td, reopened)
                self.assertTrue(any("reopened: MOTE-001" in p for p in bad), bad)
                weakened = json.loads(json.dumps(baseline))
                for entry in weakened["entries"]:
                    if entry["id"] == "MOTE-001":
                        entry["wrong_patterns"] = entry["wrong_patterns"][:1]
                bad = mod.closed_ledger_baseline_problems(td, weakened)
                self.assertTrue(any("patterns weakened: MOTE-001" in p for p in bad), bad)
                removed = json.loads(json.dumps(baseline))
                removed["entries"] = [e for e in removed["entries"] if e["id"] != "MOTE-001"]
                bad = mod.closed_ledger_baseline_problems(td, removed)
                self.assertTrue(any("removed: MOTE-001" in p for p in bad), bad)
                moved = json.loads(json.dumps(baseline))
                for entry in moved["entries"]:
                    if entry["id"] == "MOTE-001":
                        entry["sheet"] = "Argo"
                bad = mod.closed_ledger_baseline_problems(td, moved)
                self.assertTrue(any("sheet changed: MOTE-001" in p for p in bad), bad)
                dropped = json.loads(json.dumps(baseline))
                for entry in dropped["entries"]:
                    if entry["id"] == "MOTE-001":
                        entry["copies"] = entry["copies"][:1]
                bad = mod.closed_ledger_baseline_problems(td, dropped)
                self.assertTrue(any("copies weakened: MOTE-001" in p for p in bad), bad)
                os_environ["INTEGRITY_BASELINE_LEDGER"] = str(td / "missing-baseline.json")
                bad = mod.closed_ledger_baseline_problems(td, baseline)
                self.assertTrue(any("baseline unavailable" in p for p in bad), bad)
            finally:
                if old is None:
                    os_environ.pop("INTEGRITY_BASELINE_LEDGER", None)
                else:
                    os_environ["INTEGRITY_BASELINE_LEDGER"] = old
        finally:
            shutil.rmtree(td)


    def test_translated_closed_phrases_fail_as_regressions(self):
        plants = (
            ("Posidonia_Meadows", "ar/Posidonia_Meadows.html",
             "عمر مرج إيليتس 2,355 سنة وينمو 0.5 مم في السنة", "AMD-POS-001"),
            ("Phoenix_Islands_Protected_Area", "es/Phoenix_Islands_Protected_Area.html",
             "Kiribati reabrió la mayor parte en 2022.", "PIPA-002"),
            ("Mote_Marine_Laboratory", "it/Mote_Marine_Laboratory.html",
             "Il gruppo nato dalla deposizione mostra variazione.", "MOTE-001"),
        )
        for sheet, rel, phrase, entry_id in plants:
            td = self._checkout()
            try:
                page = td / rel
                page.write_text(page.read_text(encoding="utf-8") + "\n" + phrase + "\n", encoding="utf-8")
                after = self.run_gate(td, "--sheet", sheet)
                self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
                self.assertIn(f"regression of a closed correction {entry_id}", after.stdout)
                self.assertIn(rel, after.stdout)
            finally:
                shutil.rmtree(td)

    def test_translated_whales_feed_deep_regression_fails(self):
        plants = (
            ("Whales_Ocean_Gardeners.html", "whales feed deep"),
            ("es/Whales_Ocean_Gardeners.html", "las ballenas se alimentan en profundidad"),
            ("it/Whales_Ocean_Gardeners.html", "le balene si nutrono in profondità"),
            ("fr/Whales_Ocean_Gardeners.html", "les baleines se nourrissent en profondeur"),
            ("ar/Whales_Ocean_Gardeners.html", "تتغذى الحيتان في الأعماق"),
            ("he/Whales_Ocean_Gardeners.html", "לווייתנים ניזונים בעומק"),
        )
        for rel, phrase in plants:
            td = self._checkout()
            try:
                page = td / rel
                page.write_text(page.read_text(encoding="utf-8") + "\n" + phrase + "\n", encoding="utf-8")
                after = self.run_gate(td, "--sheet", "Whales_Ocean_Gardeners")
                self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
                self.assertIn("regression of a closed correction Z8-WHALES-001", after.stdout)
                self.assertIn(rel, after.stdout)
            finally:
                shutil.rmtree(td)

    def test_missing_manifest_fails_strict_gate(self):
        td = self._checkout()
        try:
            (td / "data/teacher-sheets/released-manifest.json").unlink()
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("released-manifest.json not found", after.stdout)
        finally:
            shutil.rmtree(td)

    def test_missing_english_source_is_not_treated_as_linked(self):
        from teacher_sheet_numbers_check import translation_link_state
        td = Path(tempfile.mkdtemp(prefix="ts-missing-en-"))
        try:
            dest = td / "data/teacher-sheets/es"
            dest.mkdir(parents=True)
            (dest / "Argo.json").write_text(json.dumps({
                "translated_from_source_sha256": "abc"
            }), encoding="utf-8")
            unlinked, stale = translation_link_state(td)
            self.assertIn("data/teacher-sheets/es/Argo.json", unlinked)
            self.assertEqual(stale, [])
        finally:
            shutil.rmtree(td)

    def test_allow_list_cannot_grow_past_the_base_branch_list(self):
        from teacher_sheet_numbers_check import apply_open_allow_list
        td = Path(tempfile.mkdtemp(prefix="ts-allow-base-"))
        try:
            src = ROOT / "data/teacher-sheets"
            shutil.copytree(src, td / "data/teacher-sheets")
            base = json.loads((td / "data/teacher-sheets/strict-open-allow-list.json").read_text(encoding="utf-8"))
            base["ids"] = [i for i in base["ids"] if i != "COP-001"]
            base_path = td / "base-allow.json"
            base_path.write_text(json.dumps(base), encoding="utf-8")
            old = os.environ.get("INTEGRITY_BASELINE_ALLOW_LIST")
            os.environ["INTEGRITY_BASELINE_ALLOW_LIST"] = str(base_path)
            try:
                remaining = apply_open_allow_list(td, [])
            finally:
                if old is None:
                    os.environ.pop("INTEGRITY_BASELINE_ALLOW_LIST", None)
                else:
                    os.environ["INTEGRITY_BASELINE_ALLOW_LIST"] = old
            self.assertTrue(any("grew past the base branch" in p and "COP-001" in p for p in remaining), remaining)
        finally:
            shutil.rmtree(td)

    def test_ar_he_teacher_index_loses_ltr_isolation_fails_strict_gate(self):
        """A planted loss of LTR isolation on an English hub title must fail the gate."""
        td = self._checkout()
        try:
            baseline = self.run_gate(td)
            self.assertIn("Pass: every English title in the Arabic and Hebrew teacher-sheet indexes is isolated left-to-right.", baseline.stdout)
            self.assertNotIn("FAIL TS-INDEX-BIDI:", baseline.stdout)
            for lang in ("ar", "he"):
                path = td / lang / "Teachers.html"
                original = path.read_text(encoding="utf-8")
                match = re.search(r"<!-- TS-INDEX:START -->.*?<!-- TS-INDEX:END -->", original, re.S)
                self.assertIsNotNone(match, f"{lang}/Teachers.html is missing the teacher-sheet index")
                block = match.group(0)
                self.assertIn('<bdi dir="ltr">', block, f"{lang} index titles are not isolated")
                planted = block.replace('<bdi dir="ltr">', "", 1).replace("</bdi>", "", 1)
                self.assertNotEqual(planted, block)
                path.write_text(original[:match.start()] + planted + original[match.end():], encoding="utf-8")
                after = self.run_gate(td)
                self.assertNotEqual(after.returncode, 0, after.stdout[-2000:] + after.stderr[-800:])
                self.assertIn("FAIL TS-INDEX-BIDI:", after.stdout)
                self.assertIn(f"{lang}/Teachers.html English title lacks LTR isolation", after.stdout)
                path.write_text(original, encoding="utf-8")
        finally:
            shutil.rmtree(td)

    def test_workflow_runs_strict_on_every_pull_request(self):
        text = (ROOT / ".github/workflows/teacher-sheet-integrity.yml").read_text(encoding="utf-8")
        self.assertNotIn("continue-on-error", text)
        self.assertNotIn("paths:", text)
        self.assertIn("--strict --allow-open-list", text)
        self.assertIn("scripts/quiz-sweep.py", text)

    def test_deleted_recorded_translation_fails_strict_gate(self):
        td = self._checkout()
        try:
            target = td / "data/teacher-sheets/es/Argo.json"
            self.assertTrue(target.exists())
            target.unlink()
            after = self.run_gate(td, "--strict", "--allow-open-list", "--sheet", "Argo")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("MISSING DERIVATIVE data/teacher-sheets/es/Argo.json", after.stdout)
        finally:
            shutil.rmtree(td)


class FrenchHebrewPdfFlags(unittest.TestCase):
    def test_fr_and_he_flags_fail_closed_without_language_json(self):
        """--fr and --he are wired, and a missing language JSON must not build an English PDF."""
        for flag, lang in (("--fr", "fr"), ("--he", "he")):
            r = subprocess.run(
                [sys.executable, str(ROOT / "scripts/teacher-sheet-v2-pdf.py"), flag, "Argo.html"],
                cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn(f"data/teacher-sheets/{lang}/Argo.json", r.stderr + r.stdout)
            self.assertFalse((ROOT / "docs/tes" / lang / "argo-ocean-floats-temperature-profile-lesson.pdf").exists())

    def test_french_and_hebrew_renders_do_not_keep_english_fixed_labels(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("tsv2", ROOT / "scripts/teacher-sheet-v2.py")
        sheet = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sheet)
        pdf_spec = importlib.util.spec_from_file_location("tspdf", ROOT / "scripts/teacher-sheet-v2-pdf.py")
        pdf = importlib.util.module_from_spec(pdf_spec)
        pdf_spec.loader.exec_module(pdf)
        data = json.loads((ROOT / "data/teacher-sheets/es/Argo.json").read_text(encoding="utf-8"))
        banned = ("Name:", "Date:", "Optional hands-on extension", "Lesson plan", "Review log")
        needed = {"fr": ("Nom :", "Date :", "Plan de la leçon"), "he": ("שם:", "תאריך:", "מערך השיעור")}
        for lang in ("fr", "he"):
            rendered = dict(data)
            rendered["lang"] = lang
            rendered["localized_edition"] = True
            html = pdf.doc("Argo.html", rendered, "tes")
            for label in banned:
                self.assertNotIn(label, html, f"{lang} render still has English label {label}")
            for label in needed[lang]:
                self.assertIn(label, html, f"{lang} render is missing {label}")
            self.assertEqual(set(sheet.LBL[lang]), set(sheet.LBL["es"]))

    def test_hebrew_pdf_footer_check_passes_and_fails_when_changed(self):
        try:
            import playwright  # noqa: F401
        except ImportError:
            self.fail("playwright is required to build the Hebrew footer proof")
        src = ROOT / "data/teacher-sheets/es/Argo.json"
        dest_dir = ROOT / "data/teacher-sheets/he"
        dest = dest_dir / "Argo.json"
        raw = src.read_text(encoding="utf-8").replace("es/Argo.html", "he/Argo.html")
        data = json.loads(raw)
        data["lang"] = "he"
        data["localized_edition"] = True
        slug = data["slug"]
        pdf_path = ROOT / "docs/tes/he" / f"{slug}.pdf"
        created_dir = not dest_dir.exists()
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        try:
            built = subprocess.run(
                [sys.executable, str(ROOT / "scripts/teacher-sheet-v2-pdf.py"), "--he", "Argo.html"],
                cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(built.returncode, 0, built.stdout[-1500:] + built.stderr[-1500:])
            self.assertTrue(pdf_path.exists())
            import importlib.util
            spec = importlib.util.spec_from_file_location("tspdf", ROOT / "scripts/teacher-sheet-v2-pdf.py")
            pdf = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(pdf)
            pdf.check_pdf(str(pdf_path), data, "tes")
            with self.assertRaises(SystemExit):
                pdf.check_pdf(str(ROOT / "assets/teacher-sheets/Argo-teacher-sheet.pdf"), data, "tes")
            english = subprocess.run(
                ["pdftotext", "-layout", str(ROOT / "assets/teacher-sheets/Argo-teacher-sheet.pdf"), "-"],
                capture_output=True, text=True, check=True).stdout
            self.assertNotIn("דף למורה", english)
            self.assertNotIn("עמוד", english)
        finally:
            if dest.exists():
                dest.unlink()
            if pdf_path.exists():
                pdf_path.unlink()
            html_path = pdf_path.with_suffix(".html")
            if html_path.exists():
                html_path.unlink()
            if created_dir and dest_dir.exists() and not any(dest_dir.iterdir()):
                dest_dir.rmdir()
            tes_dir = ROOT / "docs/tes/he"
            if tes_dir.exists() and not any(tes_dir.iterdir()):
                tes_dir.rmdir()

    def test_workflow_fails_when_a_requested_language_source_is_missing(self):
        text = (ROOT / ".github/workflows/teacher-sheet-pdf.yml").read_text(encoding="utf-8")
        self.assertNotIn("skip ${lang}", text)
        self.assertIn("Requested ${lang} source is missing", text)
        self.assertIn('git push origin "HEAD:refs/heads/${ref}"', text)


class ReleaseRecordAndGate(unittest.TestCase):
    def test_manifest_records_content_hash_and_null_host_receipts(self):
        man = json.loads((ROOT / "data/teacher-sheets/released-manifest.json").read_text(encoding="utf-8"))
        mote = next(f for f in man["files"] if f["path"] == "assets/teacher-sheets/Mote_Marine_Laboratory-teacher-sheet.pdf")
        self.assertTrue(mote.get("content_sha256"))
        self.assertNotEqual(mote["content_sha256"], mote["sha256"])
        self.assertIsNone(mote.get("lifecycle"))
        self.assertEqual(mote.get("reviewer_gos"), [])
        self.assertTrue(mote.get("hosts"))
        for host in mote["hosts"]:
            self.assertIn("host", host)
            self.assertIn("language", host)
            if host.get("host") == "Zenodo" and host.get("listing_url"):
                self.assertTrue(host.get("hosted_content_hash"))
                self.assertEqual(host.get("status"), "live_verified")
            else:
                self.assertIsNone(host.get("hosted_content_hash"))
                self.assertIsNone(host.get("status"))

    def test_verify_reports_same_content_new_bytes_separately(self):
        from teacher_sheet_manifest import content_sha256
        src = ROOT / "assets/teacher-sheets/Mote_Marine_Laboratory-teacher-sheet.pdf"
        td = Path(tempfile.mkdtemp(prefix="ts-manifest-"))
        try:
            copy = td / "mote.pdf"
            copy.write_bytes(src.read_bytes() + b"\n% planted byte-only change\n")
            self.assertEqual(content_sha256(src), content_sha256(copy))
            self.assertNotEqual(src.read_bytes(), copy.read_bytes())
        finally:
            shutil.rmtree(td)

        # A content change must not be classified as same content.
        other = ROOT / "assets/teacher-sheets/Argo-teacher-sheet.pdf"
        self.assertNotEqual(content_sha256(src), content_sha256(other))

    def test_release_gate_fails_without_two_reviewer_gos(self):
        r = subprocess.run(
            [sys.executable, str(ROOT / "scripts/release_gate.py"),
             "--sheet", "Mote_Marine_Laboratory", "--lang", "en", "--commit", "HEAD"],
            capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0, r.stdout)
        dirty = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True)
        if dirty.stdout.strip():
            self.assertIn("working tree is not clean", r.stdout)
        else:
            self.assertIn("builder readiness report and one independent GO not recorded", r.stdout)

    def test_self_recorded_approvals_do_not_release_open_whales(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("release_gate", ROOT / "scripts/release_gate.py")
        gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gate)
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        whales = next(e for e in ledger["entries"] if e["id"] == "Z8-WHALES-001")
        whales["status"] = "open"
        whales["fixed"] = False
        open_ids = [e["id"] for e in ledger["entries"] if e.get("sheet") == "Whales_Ocean_Gardeners" and e.get("status") == "open"]
        self.assertIn("Z8-WHALES-001", open_ids)
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        same_seat = [
            {"reviewer": "Chief of Staff", "verdict": "GO", "commit": head, "role": "builder"},
            {"reviewer": "Chief of Staff", "verdict": "GO", "commit": head, "role": "independent"},
        ]
        problems = gate.approval_problems(same_seat, head, "assets/teacher-sheets/Whales_Ocean_Gardeners-teacher-sheet.pdf")
        self.assertTrue(any("same seat approved twice" in p for p in problems), problems)
        blocked = gate.open_entry_problems(ledger, "Whales_Ocean_Gardeners")
        self.assertTrue(any("Z8-WHALES-001" in p for p in blocked), blocked)

    def test_jan1_zenodo_receipts_are_recorded_and_survive_regeneration(self):
        import hashlib
        from teacher_sheet_manifest import merge_host_rows, load_receipts
        from teacher_sheet_manifest import content_sha256

        receipts = load_receipts()
        self.assertEqual(len(receipts), 17)
        man = json.loads((ROOT / "data/teacher-sheets/released-manifest.json").read_text(encoding="utf-8"))
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
        by_path = {f["path"]: f for f in man["files"]}
        receipt_blob = (ROOT / "data/teacher-sheets/host-receipts.json").read_bytes()
        for rec in receipts:
            # The Jan 1 receipt is historical evidence. It stays intact even if
            # the current site PDF later changes.
            self.assertRegex(rec.get("md5") or "", r"^[a-f0-9]{32}$", rec["sheet"])
            self.assertRegex(rec.get("sha256") or "", r"^[a-f0-9]{64}$", rec["sheet"])
            self.assertRegex(rec.get("hosted_content_hash") or "", r"^[a-f0-9]{64}$", rec["sheet"])
            self.assertEqual(rec.get("date_checked"), "2027-01-01", rec["sheet"])
            self.assertTrue(rec.get("listing_url"), rec["sheet"])
            row = by_path[rec["path"]]
            zen = next(h for h in row["hosts"] if h.get("host") == "Zenodo" and h.get("language") == "en")
            self.assertEqual(zen.get("listing_url"), rec["listing_url"], rec["sheet"])
            self.assertEqual(zen.get("date_checked"), "2027-01-01", rec["sheet"])
            self.assertEqual(zen.get("hosted_content_hash"), rec.get("hosted_content_hash"), rec["sheet"])
            current = content_sha256(ROOT / rec["path"])
            if current == rec.get("hosted_content_hash"):
                self.assertEqual(zen.get("status"), "live_verified", rec["sheet"])
            else:
                self.assertEqual(zen.get("status"), "redistribution_pending", rec["sheet"])
                self.assertNotEqual(zen.get("status"), "live_verified", rec["sheet"])

            regenerated = merge_host_rows(
                row["sheet"], row["language"], row["path"], ledger, row.get("hosts"), receipts, current
            )
            kept = next(h for h in regenerated if h.get("host") == "Zenodo")
            self.assertEqual(kept.get("listing_url"), rec["listing_url"], rec["sheet"])
            self.assertEqual(kept.get("hosted_content_hash"), rec.get("hosted_content_hash"), rec["sheet"])
            self.assertEqual(kept.get("date_checked"), "2027-01-01", rec["sheet"])

        self.assertEqual((ROOT / "data/teacher-sheets/host-receipts.json").read_bytes(), receipt_blob)

        # Planted drop: ledger-only seeding loses the Argo receipt.
        argo = by_path["assets/teacher-sheets/Argo-teacher-sheet.pdf"]
        dropped = merge_host_rows(argo["sheet"], argo["language"], argo["path"], ledger, [], [])
        zen = next(h for h in dropped if h.get("host") == "Zenodo")
        self.assertIsNone(zen.get("listing_url"))
        self.assertIn("not listed", zen.get("note") or "")

        # Planted mismatch: a changed site artifact keeps the old receipt and is not current.
        rec = next(r for r in receipts if r["sheet"] == "Argo")
        pending = merge_host_rows(
            "Argo", "en", rec["path"], ledger, [], receipts, "0" * 64
        )
        zen = next(h for h in pending if h.get("host") == "Zenodo")
        self.assertEqual(zen.get("hosted_content_hash"), rec["hosted_content_hash"])
        self.assertEqual(zen.get("status"), "redistribution_pending")
        self.assertEqual(hashlib.sha256((ROOT / rec["path"]).read_bytes()).hexdigest(), rec["sha256"])

    def test_website_release_lifecycle_keeps_host_replacement_pending(self):
        """Corrected site artifact can be release-ready while the old host receipt stays pending."""
        import hashlib
        import importlib.util
        from teacher_sheet_manifest import (
            content_sha256, load_receipts, merge_host_rows, receipt_closes_host,
        )

        spec = importlib.util.spec_from_file_location("release_gate", ROOT / "scripts/release_gate.py")
        gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gate)

        pdf = ROOT / "assets/teacher-sheets/Argo-teacher-sheet.pdf"
        current = content_sha256(pdf)
        receipts = load_receipts()
        receipt = next(r for r in receipts if r["sheet"] == "Argo" and r["host"] == "Zenodo")
        receipt_before = json.loads((ROOT / "data/teacher-sheets/host-receipts.json").read_text(encoding="utf-8"))
        ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))

        # A fixed correction may stay open while host replacement is pending.
        pending_ledger = json.loads(json.dumps(ledger))
        argo_entry = next(e for e in pending_ledger["entries"] if e["id"] == "AMD-ARGO-001")
        self.assertEqual(argo_entry.get("fixed"), True)
        self.assertEqual(argo_entry.get("replaced"), False)
        argo_entry["status"] = "open"
        self.assertEqual(gate.open_entry_problems(pending_ledger, "Argo"), [])
        gfw = next(e for e in ledger["entries"] if e["id"] == "AMD-GFW-001")
        self.assertEqual(gfw.get("status"), "open")
        self.assertEqual(gfw.get("fixed"), True)
        self.assertEqual(gfw.get("replaced"), False)
        self.assertEqual(gate.open_entry_problems(ledger, "Global_Fishing_Watch"), [])

        # Plant: an unresolved scientific finding still blocks website release.
        blocked_ledger = json.loads(json.dumps(pending_ledger))
        next(e for e in blocked_ledger["entries"] if e["id"] == "AMD-ARGO-001")["fixed"] = False
        blocked = gate.open_entry_problems(blocked_ledger, "Argo")
        self.assertTrue(any("AMD-ARGO-001" in p for p in blocked), blocked)

        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        gos = [
            {"reviewer": "Chief of Staff", "verdict": "GO", "commit": head, "role": "builder"},
            {"reviewer": "ChatGPT", "verdict": "GO", "commit": head, "role": "independent"},
        ]
        self.assertEqual(gate.approval_problems(gos, head, "assets/teacher-sheets/Argo-teacher-sheet.pdf"), [])

        # Plant: a GO pinned to a different artifact commit does not clear release.
        mismatched = [
            {"reviewer": "Chief of Staff", "verdict": "GO", "commit": "0" * 40, "role": "builder"},
            {"reviewer": "ChatGPT", "verdict": "GO", "commit": head, "role": "independent"},
        ]
        bad_go = gate.approval_problems(mismatched, head, "assets/teacher-sheets/Argo-teacher-sheet.pdf")
        self.assertTrue(any("not pinned" in p for p in bad_go), bad_go)

        # Corrected artifact: old receipt survives, and parity stays pending.
        corrected_hash = "a" * 64
        self.assertNotEqual(corrected_hash, receipt["hosted_content_hash"])
        hosts = merge_host_rows("Argo", "en", receipt["path"], ledger, [], receipts, corrected_hash)
        zen = next(h for h in hosts if h.get("host") == "Zenodo")
        self.assertEqual(zen.get("listing_url"), receipt["listing_url"])
        self.assertEqual(zen.get("hosted_content_hash"), receipt["hosted_content_hash"])
        self.assertEqual(zen.get("date_checked"), "2027-01-01")
        self.assertEqual(zen.get("status"), "redistribution_pending")
        site_row = {
            "path": receipt["path"],
            "content_sha256": corrected_hash,
            "hosts": hosts,
            "lifecycle": "release_ready",
        }
        self.assertEqual(gate.host_parity_problems(site_row), [])

        # Plant: the stale host copy cannot be called current.
        stale = json.loads(json.dumps(site_row))
        next(h for h in stale["hosts"] if h.get("host") == "Zenodo")["status"] = "live_verified"
        stale_problems = gate.host_parity_problems(stale)
        self.assertTrue(any("stale host copy called current" in p for p in stale_problems), stale_problems)

        # Plant: a fake receipt does not close the host, and regeneration does not close it.
        fake = dict(receipt, sha256="b" * 64, md5="c" * 32, hosted_content_hash=corrected_hash, status="live_verified")
        self.assertFalse(receipt_closes_host(fake, pdf.read_bytes(), current))
        self.assertFalse(receipt_closes_host(receipt, pdf.read_bytes() + b"\n% corrected\n", corrected_hash))
        self.assertEqual(zen.get("status"), "redistribution_pending")

        # Only a receipt that matches the current artifact closes that host.
        self.assertTrue(receipt_closes_host(receipt, pdf.read_bytes(), current))
        tes_receipt = dict(receipt, host="Tes")
        self.assertFalse(receipt_closes_host(tes_receipt, pdf.read_bytes(), current))

        receipt_after = json.loads((ROOT / "data/teacher-sheets/host-receipts.json").read_text(encoding="utf-8"))
        self.assertEqual(receipt_after, receipt_before)
        self.assertEqual(hashlib.sha256(pdf.read_bytes()).hexdigest(), receipt["sha256"])

    def test_teachers_hub_uses_correction_label_in_six_languages(self):
        expected = {
            "Teachers.html": "Correction in progress",
            "fr/Teachers.html": "Correction en cours",
            "es/Teachers.html": "Corrección en curso",
            "ar/Teachers.html": "التصحيح جارٍ",
            "it/Teachers.html": "Correzione in corso",
            "he/Teachers.html": "התיקון בעיצומו",
        }
        for path, label in expected.items():
            text = (ROOT / path).read_text(encoding="utf-8")
            self.assertIn(label, text, path)
            self.assertIn("Hawaiian_Monk_Seal_Recovery.html", text)

if __name__ == "__main__":
    unittest.main()
