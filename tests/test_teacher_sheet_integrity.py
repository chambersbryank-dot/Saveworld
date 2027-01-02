#!/usr/bin/env python3
"""Tests for the teacher-sheet single-source rule and the scientific gate.

Run: python3 -m unittest tests/test_teacher_sheet_integrity.py
"""
import json
import os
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

    def test_missing_manifest_fails_strict_gate(self):
        td = self._checkout()
        try:
            (td / "data/teacher-sheets/released-manifest.json").unlink()
            after = self.run_gate(td, "--sheet", "Mote_Marine_Laboratory")
            self.assertNotEqual(after.returncode, 0, after.stdout[-1500:])
            self.assertIn("released-manifest.json not found", after.stdout)
        finally:
            shutil.rmtree(td)


if __name__ == "__main__":
    unittest.main()
